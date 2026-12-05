# Пароли и получение ключей

Пароли и получение ключей — библиотеки Apache APR-util, libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `crypto`.

Пароль обрабатывают функцией получения ключа с солью и явно выбранными затратами памяти и времени. Сохранённое представление хеша проверяют соответствующей функцией verify. KDF от готового ключа решает отдельную задачу: получает ключи для разных контекстов.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L2226) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L10650) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L105) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| Monocypher | [Справка](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L26054) | Шифрование, хеширование, обмен ключами и цифровые подписи. |

<a id="purpose-passwords"></a>
## Пароли и получение ключей

### Хеширование и проверка пароля

Выберите соль и затраты вычисления; сохранённую строковую форму проверяют вместе с записанными в ней параметрами.

| Аргументы | Назначение и применение |
| --- | --- |
| `pass`, `passLen`, `passwd`, `passwdlen` | Пароль и его длина в байтах; NUL в конце строки в длину не входит. |
| `salt`, `saltLen`, `iterations`, `opslimit`, `memlimit`, `alg` | `salt` и параметры сохраняются для повторения вычисления. `iterations`/`opslimit` задают работу, `memlimit` — байты памяти, `alg` — конкретный вариант хеш пароля. |
| `out`, `outlen`, `str` | `out` принимает `outlen` байтов производного ключа. `str` принимает кодированный hash либо передаёт сохранённый hash в verify/needs_rehash. |
| APR: `key`, `ivSize`, `type`, `mode`, `doPad`, `f`, `p` | Passphrase создаёт `key` в pool `p` через crypto context `f`; `type`/`mode`/`doPad` выбирают шифр и padding. `ivSize` принимает требуемую длину IV. |

- [`crypto\crypto_passphrase`](../../docs/core_catalog/bindings/crypto.lm2#L27832) — Создать ключ из парольной фразы.
- [`crypto\crypto_pwhash`](../../docs/core_catalog/bindings/crypto.lm2#L27837)
- [`crypto\crypto_pwhash_alg_default`](../../docs/core_catalog/bindings/crypto.lm2#L27840)
- [`crypto\crypto_pwhash_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L27885)
- [`crypto\crypto_pwhash_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L27886)
- [`crypto\crypto_pwhash_memlimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L27887)
- [`crypto\crypto_pwhash_memlimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L27888)
- [`crypto\crypto_pwhash_memlimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L27889)
- [`crypto\crypto_pwhash_memlimit_moderate`](../../docs/core_catalog/bindings/crypto.lm2#L27890)
- [`crypto\crypto_pwhash_memlimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L27891)
- [`crypto\crypto_pwhash_opslimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L27892)
- [`crypto\crypto_pwhash_opslimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L27893)
- [`crypto\crypto_pwhash_opslimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L27894)
- [`crypto\crypto_pwhash_opslimit_moderate`](../../docs/core_catalog/bindings/crypto.lm2#L27895)
- [`crypto\crypto_pwhash_opslimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L27896)
- [`crypto\crypto_pwhash_passwd_max`](../../docs/core_catalog/bindings/crypto.lm2#L27897)
- [`crypto\crypto_pwhash_passwd_min`](../../docs/core_catalog/bindings/crypto.lm2#L27898)
- [`crypto\crypto_pwhash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L27899)
- [`crypto\crypto_pwhash_saltbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27900)
- [`crypto\crypto_pwhash_str`](../../docs/core_catalog/bindings/crypto.lm2#L27921)
- [`crypto\crypto_pwhash_str_alg`](../../docs/core_catalog/bindings/crypto.lm2#L27922)
- [`crypto\crypto_pwhash_str_needs_rehash`](../../docs/core_catalog/bindings/crypto.lm2#L27923)
- [`crypto\crypto_pwhash_str_verify`](../../docs/core_catalog/bindings/crypto.lm2#L27924)
- [`crypto\crypto_pwhash_strbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27925)
- [`crypto\crypto_pwhash_strprefix`](../../docs/core_catalog/bindings/crypto.lm2#L27926)

### Argon2

Вход включает пароль, соль и параметры памяти и вычислений выбранного варианта Argon2.

| Аргументы | Назначение и применение |
| --- | --- |
| Monocypher: `inputs`, `extras` | `inputs` содержит pass/`salt` и их размеры; `extras` — необязательный ключ и дополнительные аутентифицируемые данные с размерами. `crypto_argon2_no_extras` задаёт пустые `extras`. |
| `config`, `work_area` | `config` выбирает Argon2d/i/id, nb_blocks, nb_passes и nb_lanes. Nb_blocks ≥ 8 × nb_lanes, nb_passes ≥ 1; `work_area` вмещает nb_blocks блоков по 1024 байта. |
| Libsodium: `passwd`, `passwdlen`, `salt`, `opslimit`, `memlimit`, `alg` | Пароль передаётся с длиной в байтах; `opslimit` и `memlimit` задают вычислительную стоимость и память в байтах. `alg` выбирает вариант Argon2. |
| `hash`, `hash_size`, `out`, `outlen`, `str` | `hash`/`out` принимает двоичный результат заданной длины; `str` используется для кодированного хеш пароля и его проверки. |

- [`crypto\crypto_argon2`](../../docs/core_catalog/bindings/crypto.lm2#L27450)
- [`crypto\crypto_pwhash_alg_argon2i13`](../../docs/core_catalog/bindings/crypto.lm2#L27838)
- [`crypto\crypto_pwhash_alg_argon2id13`](../../docs/core_catalog/bindings/crypto.lm2#L27839)
- [`crypto\crypto_pwhash_argon2i`](../../docs/core_catalog/bindings/crypto.lm2#L27841)
- [`crypto\crypto_pwhash_argon2i_alg_argon2i13`](../../docs/core_catalog/bindings/crypto.lm2#L27842)
- [`crypto\crypto_pwhash_argon2i_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L27843)
- [`crypto\crypto_pwhash_argon2i_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L27844)
- [`crypto\crypto_pwhash_argon2i_memlimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L27845)
- [`crypto\crypto_pwhash_argon2i_memlimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L27846)
- [`crypto\crypto_pwhash_argon2i_memlimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L27847)
- [`crypto\crypto_pwhash_argon2i_memlimit_moderate`](../../docs/core_catalog/bindings/crypto.lm2#L27848)
- [`crypto\crypto_pwhash_argon2i_memlimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L27849)
- [`crypto\crypto_pwhash_argon2i_opslimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L27850)
- [`crypto\crypto_pwhash_argon2i_opslimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L27851)
- [`crypto\crypto_pwhash_argon2i_opslimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L27852)
- [`crypto\crypto_pwhash_argon2i_opslimit_moderate`](../../docs/core_catalog/bindings/crypto.lm2#L27853)
- [`crypto\crypto_pwhash_argon2i_opslimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L27854)
- [`crypto\crypto_pwhash_argon2i_passwd_max`](../../docs/core_catalog/bindings/crypto.lm2#L27855)
- [`crypto\crypto_pwhash_argon2i_passwd_min`](../../docs/core_catalog/bindings/crypto.lm2#L27856)
- [`crypto\crypto_pwhash_argon2i_saltbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27857)
- [`crypto\crypto_pwhash_argon2i_str`](../../docs/core_catalog/bindings/crypto.lm2#L27858)
- [`crypto\crypto_pwhash_argon2i_str_needs_rehash`](../../docs/core_catalog/bindings/crypto.lm2#L27859)
- [`crypto\crypto_pwhash_argon2i_str_verify`](../../docs/core_catalog/bindings/crypto.lm2#L27860)
- [`crypto\crypto_pwhash_argon2i_strbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27861)
- [`crypto\crypto_pwhash_argon2i_strprefix`](../../docs/core_catalog/bindings/crypto.lm2#L27862)
- [`crypto\crypto_pwhash_argon2id`](../../docs/core_catalog/bindings/crypto.lm2#L27863)
- [`crypto\crypto_pwhash_argon2id_alg_argon2id13`](../../docs/core_catalog/bindings/crypto.lm2#L27864)
- [`crypto\crypto_pwhash_argon2id_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L27865)
- [`crypto\crypto_pwhash_argon2id_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L27866)
- [`crypto\crypto_pwhash_argon2id_memlimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L27867)
- [`crypto\crypto_pwhash_argon2id_memlimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L27868)
- [`crypto\crypto_pwhash_argon2id_memlimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L27869)
- [`crypto\crypto_pwhash_argon2id_memlimit_moderate`](../../docs/core_catalog/bindings/crypto.lm2#L27870)
- [`crypto\crypto_pwhash_argon2id_memlimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L27871)
- [`crypto\crypto_pwhash_argon2id_opslimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L27872)
- [`crypto\crypto_pwhash_argon2id_opslimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L27873)
- [`crypto\crypto_pwhash_argon2id_opslimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L27874)
- [`crypto\crypto_pwhash_argon2id_opslimit_moderate`](../../docs/core_catalog/bindings/crypto.lm2#L27875)
- [`crypto\crypto_pwhash_argon2id_opslimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L27876)
- [`crypto\crypto_pwhash_argon2id_passwd_max`](../../docs/core_catalog/bindings/crypto.lm2#L27877)
- [`crypto\crypto_pwhash_argon2id_passwd_min`](../../docs/core_catalog/bindings/crypto.lm2#L27878)
- [`crypto\crypto_pwhash_argon2id_saltbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27879)
- [`crypto\crypto_pwhash_argon2id_str`](../../docs/core_catalog/bindings/crypto.lm2#L27880)
- [`crypto\crypto_pwhash_argon2id_str_needs_rehash`](../../docs/core_catalog/bindings/crypto.lm2#L27881)
- [`crypto\crypto_pwhash_argon2id_str_verify`](../../docs/core_catalog/bindings/crypto.lm2#L27882)
- [`crypto\crypto_pwhash_argon2id_strbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27883)
- [`crypto\crypto_pwhash_argon2id_strprefix`](../../docs/core_catalog/bindings/crypto.lm2#L27884)

### Ключи из готового ключевого материала

Получение дочерних ключей связывает исходный ключ с контекстом, идентификатором или дополнительными данными выбранной KDF.

| Аргументы | Назначение и применение |
| --- | --- |
| `key`, `k`, `subkey`, `subkey_len`, `subkey_id`, `ctx` | Libsodium KDF получает основной ключ, числовой `subkey` ID и фиксированный context; `subkey` принимает `subkey_len` байтов. Keygen заполняет основной ключ. |
| PSA: `operation`, `alg`, `capacity`, `step` | `operation` хранит derivation; `alg` выбирает алгоритм, `step` — роль следующего входа. `capacity` ограничивает число выводимых байтов. |
| `data`, `data_length`, `value`, `private_key`, `peer_key`, `peer_key_length` | Входом выбранного `step` служат байты, целое значение либо материал `key` agreement. Private `key` задаётся ID, peer `key` — буфером. |
| `output`, `output_length`, `attributes`, `expected`, `expected_length` | `output` получает производные байты; output_key создаёт `key` по `attributes`. Verify сравнивает derivation с `expected` заданной длины. |
| `custom`, `custom_data`, `custom_data_length`, `params`, `params_data_length` | Дополнительные параметры создания производного ключа. Форма custom читает описание `custom` и отдельные байты `custom_data`; форма ext читает `params`, а `params_data_length` задаёт длину `params->data` в байтах. |

- [`crypto\crypto_kdf_blake2b_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L27739)
- [`crypto\crypto_kdf_blake2b_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L27740)
- [`crypto\crypto_kdf_blake2b_contextbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27741)
- [`crypto\crypto_kdf_blake2b_derive_from_key`](../../docs/core_catalog/bindings/crypto.lm2#L27742)
- [`crypto\crypto_kdf_blake2b_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L27743)
- [`crypto\crypto_kdf_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L27744)
- [`crypto\crypto_kdf_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L27745)
- [`crypto\crypto_kdf_contextbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27746)
- [`crypto\crypto_kdf_derive_from_key`](../../docs/core_catalog/bindings/crypto.lm2#L27747)
- [`crypto\crypto_kdf_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L27768)
- [`crypto\crypto_kdf_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L27769)
- [`crypto\crypto_kdf_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L27770)
- [`crypto\psa_key_derivation_abort`](../../docs/core_catalog/bindings/crypto.lm2#L28884) — Прервать выработку ключа.
- [`crypto\psa_key_derivation_get_capacity`](../../docs/core_catalog/bindings/crypto.lm2#L28885) — Получить текущий доступный объём вывода операции выработки ключа.
- [`crypto\psa_key_derivation_input_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L28886) — Передать входные данные для выработки или согласования ключа.
- [`crypto\psa_key_derivation_input_integer`](../../docs/core_catalog/bindings/crypto.lm2#L28887) — Передать числовое значение для выработки или согласования ключа.
- [`crypto\psa_key_derivation_input_key`](../../docs/core_catalog/bindings/crypto.lm2#L28888) — Передать ключ как входные данные для выработки ключа.
- [`crypto\psa_key_derivation_key_agreement`](../../docs/core_catalog/bindings/crypto.lm2#L28889)
- [`crypto\psa_key_derivation_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L28890)
- [`crypto\psa_key_derivation_output_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L28891) — Получить выходные байты операции выработки ключа.
- [`crypto\psa_key_derivation_output_key`](../../docs/core_catalog/bindings/crypto.lm2#L28892) — Получить ключ из текущей операции выработки ключа.
- [`crypto\psa_key_derivation_output_key_custom`](../../docs/core_catalog/bindings/crypto.lm2#L28893) — Получить ключ из текущей операции выработки с пользовательскими параметрами создания.
- [`crypto\psa_key_derivation_output_key_ext`](../../docs/core_catalog/bindings/crypto.lm2#L28894)
- [`crypto\psa_key_derivation_set_capacity`](../../docs/core_catalog/bindings/crypto.lm2#L28895) — Задать максимальный объём вывода операции выработки ключа.
- [`crypto\psa_key_derivation_setup`](../../docs/core_catalog/bindings/crypto.lm2#L28896) — Подготовить операцию выработки ключа.
- [`crypto\psa_key_derivation_verify_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L28897) — Сравнить результат выработки ключа с ожидаемым значением.
- [`crypto\psa_key_derivation_verify_key`](../../docs/core_catalog/bindings/crypto.lm2#L28898) — Сравнить результат выработки ключа с ожидаемым значением в объекте ключа.

### HKDF: извлечение и расширение

Extract получает промежуточный ключ, expand строит выход требуемой длины с заданным info.

| Аргументы | Назначение и применение |
| --- | --- |
| `ikm`, `ikm_len`, `ikm_size`, `salt`, `salt_len`, `salt_size` | Extract получает исходный материал ключа и `salt`; размеры задаются в байтах. |
| `prk`, `prk_len`, `prk_size` | `prk` — выход extract и вход expand; его размер должен соответствовать выбранному хешу. |
| `info`, `info_len`, `info_size`, `ctx`, `ctx_len` | Context/`info` разделяет назначения производных ключей; это строка байтов с явной длиной. |
| `okm`, `okm_len`, `okm_size`, `out`, `out_len` | Выходной материал ключа и требуемая длина. Для Mbed TLS HKDF длина не превышает 255 × размер hash. |
| `md`, `state` | `md` выбирает hash в Mbed TLS; `state` хранит промежуточный extract в пошаговом API. |

- [`crypto\crypto_kdf_hkdf_sha256_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L27748)
- [`crypto\crypto_kdf_hkdf_sha256_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L27749)
- [`crypto\crypto_kdf_hkdf_sha256_expand`](../../docs/core_catalog/bindings/crypto.lm2#L27750)
- [`crypto\crypto_kdf_hkdf_sha256_extract`](../../docs/core_catalog/bindings/crypto.lm2#L27751)
- [`crypto\crypto_kdf_hkdf_sha256_extract_final`](../../docs/core_catalog/bindings/crypto.lm2#L27752)
- [`crypto\crypto_kdf_hkdf_sha256_extract_init`](../../docs/core_catalog/bindings/crypto.lm2#L27753)
- [`crypto\crypto_kdf_hkdf_sha256_extract_update`](../../docs/core_catalog/bindings/crypto.lm2#L27754)
- [`crypto\crypto_kdf_hkdf_sha256_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L27755)
- [`crypto\crypto_kdf_hkdf_sha256_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L27756)
- [`crypto\crypto_kdf_hkdf_sha256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L27757)
- [`crypto\crypto_kdf_hkdf_sha512_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L27758)
- [`crypto\crypto_kdf_hkdf_sha512_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L27759)
- [`crypto\crypto_kdf_hkdf_sha512_expand`](../../docs/core_catalog/bindings/crypto.lm2#L27760)
- [`crypto\crypto_kdf_hkdf_sha512_extract`](../../docs/core_catalog/bindings/crypto.lm2#L27761)
- [`crypto\crypto_kdf_hkdf_sha512_extract_final`](../../docs/core_catalog/bindings/crypto.lm2#L27762)
- [`crypto\crypto_kdf_hkdf_sha512_extract_init`](../../docs/core_catalog/bindings/crypto.lm2#L27763)
- [`crypto\crypto_kdf_hkdf_sha512_extract_update`](../../docs/core_catalog/bindings/crypto.lm2#L27764)
- [`crypto\crypto_kdf_hkdf_sha512_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L27765)
- [`crypto\crypto_kdf_hkdf_sha512_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L27766)
- [`crypto\crypto_kdf_hkdf_sha512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L27767)
- [`crypto\crypto_sha512_hkdf`](../../docs/core_catalog/bindings/crypto.lm2#L27994)
- [`crypto\crypto_sha512_hkdf_expand`](../../docs/core_catalog/bindings/crypto.lm2#L27995)
- [`crypto\mbedtls_hkdf`](../../docs/core_catalog/bindings/crypto.lm2#L28471) — Выработать ключ с помощью HKDF — извлечения и расширения на основе HMAC.
- [`crypto\mbedtls_hkdf_expand`](../../docs/core_catalog/bindings/crypto.lm2#L28472) — Развернуть `prk` в дополнительные псевдослучайные ключи HKDF.
- [`crypto\mbedtls_hkdf_extract`](../../docs/core_catalog/bindings/crypto.lm2#L28473) — Извлечь из ключевого материала `ikm` псевдослучайный ключ `prk` фиксированной длины.

### scrypt

Параметры памяти и числа вычислений определяют стоимость получения ключа из пароля.

| Аргументы | Назначение и применение |
| --- | --- |
| `passwd`, `passwdlen`, `salt`, `saltlen` | Пароль и `salt` передаются байтами; явные длины задаются отдельно. |
| `N`, `r`, `p`, `opslimit`, `memlimit` | В scrypt `N` задаёт вычислительную стоимость, `r` — размер блока, `p` — степень параллелизма. В высокоуровневом API `opslimit` ограничивает вычислительную работу, `memlimit` — память в байтах. |
| `out`, `outlen`, `buf`, `buflen`, `str` | `out`/`buf` принимает производные байты; `str` хранит кодированный хеш пароля для verify/needs_rehash. |

- [`crypto\crypto_pwhash_scryptsalsa208sha256`](../../docs/core_catalog/bindings/crypto.lm2#L27901)
- [`crypto\crypto_pwhash_scryptsalsa208sha256_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L27902)
- [`crypto\crypto_pwhash_scryptsalsa208sha256_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L27903)
- [`crypto\crypto_pwhash_scryptsalsa208sha256_ll`](../../docs/core_catalog/bindings/crypto.lm2#L27904)
- [`crypto\crypto_pwhash_scryptsalsa208sha256_memlimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L27905)
- [`crypto\crypto_pwhash_scryptsalsa208sha256_memlimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L27906)
- [`crypto\crypto_pwhash_scryptsalsa208sha256_memlimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L27907)
- [`crypto\crypto_pwhash_scryptsalsa208sha256_memlimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L27908)
- [`crypto\crypto_pwhash_scryptsalsa208sha256_opslimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L27909)
- [`crypto\crypto_pwhash_scryptsalsa208sha256_opslimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L27910)
- [`crypto\crypto_pwhash_scryptsalsa208sha256_opslimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L27911)
- [`crypto\crypto_pwhash_scryptsalsa208sha256_opslimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L27912)
- [`crypto\crypto_pwhash_scryptsalsa208sha256_passwd_max`](../../docs/core_catalog/bindings/crypto.lm2#L27913)
- [`crypto\crypto_pwhash_scryptsalsa208sha256_passwd_min`](../../docs/core_catalog/bindings/crypto.lm2#L27914)
- [`crypto\crypto_pwhash_scryptsalsa208sha256_saltbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27915)
- [`crypto\crypto_pwhash_scryptsalsa208sha256_str`](../../docs/core_catalog/bindings/crypto.lm2#L27916)
- [`crypto\crypto_pwhash_scryptsalsa208sha256_str_needs_rehash`](../../docs/core_catalog/bindings/crypto.lm2#L27917)
- [`crypto\crypto_pwhash_scryptsalsa208sha256_str_verify`](../../docs/core_catalog/bindings/crypto.lm2#L27918)
- [`crypto\crypto_pwhash_scryptsalsa208sha256_strbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27919)
- [`crypto\crypto_pwhash_scryptsalsa208sha256_strprefix`](../../docs/core_catalog/bindings/crypto.lm2#L27920)

### Обмен ключами на основе пароля

Состояние PAKE связывает пароль, роли сторон и очередность входных и выходных сообщений.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `operation`, `inputs`, `cipher_suite`, `role` | J-PAKE/PSA context хранит ход обмена; cipher suite и `role` задают параметры и сторону участника. |
| `secret`, `password_len`, `user_id`, `user_id_len`, `user_id_size`, `peer_id`, `peer_id_len`, `peer_id_size` | Пароль и идентификаторы сторон задаются буферами с длинами в байтах. |
| `buf`, `len`, `olen`, `buffer`, `buffer_size`, `buffer_length`, `step` | Read/`input` читает очередной шаг обмена; write/`output` записывает его в буфер и сообщает длину. `step` выбирает вид передаваемой части PSA PAKE. |
| `hash`, `curve`, `point_format`, `algorithm`, `primitive`, `f_rng`, `p_rng` | `hash`/`curve` и формат точки согласуются у обеих сторон; RNG передаётся вместе со своим состоянием. |
| `password`, `peer_id_length`, `peer_len`, `user_len`, `input_length`, `output_size`, `output_length` | `password` в `set_password_key` — ID ключа с паролем. `peer_len`/`user_len` и `peer_id_length` получают длины идентификаторов. `input_length` — число входных байтов шага, `output_size` — ёмкость его выходного буфера, `output_length` — записанное число байтов. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto\mbedtls_ecjpake_check`](../../docs/core_catalog/bindings/crypto.lm2#L28394) — Проверить готовность контекста ECJPAKE к работе.
- [`crypto\mbedtls_ecjpake_derive_secret`](../../docs/core_catalog/bindings/crypto.lm2#L28395) — Вычислить общий секрет, соответствующий TLS Pre-Master Secret.
- [`crypto\mbedtls_ecjpake_free`](../../docs/core_catalog/bindings/crypto.lm2#L28396) — Очистить контекст ECJPAKE и освободить вложенные структуры данных.
- [`crypto\mbedtls_ecjpake_init`](../../docs/core_catalog/bindings/crypto.lm2#L28397) — Инициализировать контекст ECJPAKE.
- [`crypto\mbedtls_ecjpake_read_round_one`](../../docs/core_catalog/bindings/crypto.lm2#L28398) — Прочитать и обработать сообщение первого раунда; для TLS — содержимое расширения `ClientHello` или `ServerHello` без байтов типа и длины.
- [`crypto\mbedtls_ecjpake_read_round_two`](../../docs/core_catalog/bindings/crypto.lm2#L28399) — Прочитать и обработать сообщение второго раунда; для TLS — содержимое `ClientKeyExchange` или `ServerKeyExchange`.
- [`crypto\mbedtls_ecjpake_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L28400)
- [`crypto\mbedtls_ecjpake_set_point_format`](../../docs/core_catalog/bindings/crypto.lm2#L28401) — Задать формат точки для последующего чтения и записи.
- [`crypto\mbedtls_ecjpake_setup`](../../docs/core_catalog/bindings/crypto.lm2#L28402) — Подготовить контекст ECJPAKE к работе.
- [`crypto\mbedtls_ecjpake_write_round_one`](../../docs/core_catalog/bindings/crypto.lm2#L28403) — Сформировать сообщение первого раунда: содержимое расширения TLS Client/ServerHello без типа и длины расширения.
- [`crypto\mbedtls_ecjpake_write_round_two`](../../docs/core_catalog/bindings/crypto.lm2#L28404) — Сформировать сообщение второго раунда: содержимое TLS Client/ServerKeyExchange.
- [`crypto\mbedtls_ecjpake_write_shared_key`](../../docs/core_catalog/bindings/crypto.lm2#L28405) — Записать общий ключевой материал для передачи функции выработки ключа по RFC 8236.
- [`crypto\psa_crypto_driver_pake_get_cipher_suite`](../../docs/core_catalog/bindings/crypto.lm2#L28845) — Получить набор шифров из входных данных.
- [`crypto\psa_crypto_driver_pake_get_password`](../../docs/core_catalog/bindings/crypto.lm2#L28846) — Получить пароль из входных данных.
- [`crypto\psa_crypto_driver_pake_get_password_len`](../../docs/core_catalog/bindings/crypto.lm2#L28847) — Получить длину пароля в байтах из входных данных.
- [`crypto\psa_crypto_driver_pake_get_peer`](../../docs/core_catalog/bindings/crypto.lm2#L28848) — Получить идентификатор другой стороны из входных данных.
- [`crypto\psa_crypto_driver_pake_get_peer_len`](../../docs/core_catalog/bindings/crypto.lm2#L28849) — Получить длину идентификатора другой стороны в байтах.
- [`crypto\psa_crypto_driver_pake_get_user`](../../docs/core_catalog/bindings/crypto.lm2#L28850) — Получить идентификатор пользователя из входных данных.
- [`crypto\psa_crypto_driver_pake_get_user_len`](../../docs/core_catalog/bindings/crypto.lm2#L28851) — Получить длину идентификатора пользователя в байтах.
- [`crypto\psa_pake_abort`](../../docs/core_catalog/bindings/crypto.lm2#L28912) — Прервать операцию PAKE.
- [`crypto\psa_pake_cipher_suite_init`](../../docs/core_catalog/bindings/crypto.lm2#L28913)
- [`crypto\psa_pake_cs_get_algorithm`](../../docs/core_catalog/bindings/crypto.lm2#L28914) — Получить алгоритм PAKE из набора шифров PAKE.
- [`crypto\psa_pake_cs_get_bits`](../../docs/core_catalog/bindings/crypto.lm2#L28915) — Получить размер примитива в битах из набора шифров PAKE.
- [`crypto\psa_pake_cs_get_family`](../../docs/core_catalog/bindings/crypto.lm2#L28916) — Получить семейство PAKE из набора шифров PAKE.
- [`crypto\psa_pake_cs_get_hash`](../../docs/core_catalog/bindings/crypto.lm2#L28917) — Получить хеш-алгоритм из набора шифров PAKE.
- [`crypto\psa_pake_cs_get_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L28918) — Получить примитив из набора шифров PAKE.
- [`crypto\psa_pake_cs_set_algorithm`](../../docs/core_catalog/bindings/crypto.lm2#L28919) — Задать алгоритм PAKE набора шифров.
- [`crypto\psa_pake_cs_set_hash`](../../docs/core_catalog/bindings/crypto.lm2#L28920) — Задать алгоритм хеширования набора шифров PAKE.
- [`crypto\psa_pake_cs_set_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L28921) — Задать примитив набора шифров PAKE.
- [`crypto\psa_pake_get_implicit_key`](../../docs/core_catalog/bindings/crypto.lm2#L28922) — Получить неявно подтверждённый общий секрет PAKE.
- [`crypto\psa_pake_input`](../../docs/core_catalog/bindings/crypto.lm2#L28923) — Передать входные данные для шага обмена ключами с аутентификацией по паролю.
- [`crypto\psa_pake_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L28924)
- [`crypto\psa_pake_output`](../../docs/core_catalog/bindings/crypto.lm2#L28925) — Получить выходные данные шага обмена ключами с парольной аутентификацией.
- [`crypto\psa_pake_set_password_key`](../../docs/core_catalog/bindings/crypto.lm2#L28926) — Задать пароль для обмена ключами с аутентификацией по паролю через идентификатор ключа.
- [`crypto\psa_pake_set_peer`](../../docs/core_catalog/bindings/crypto.lm2#L28927) — Задать идентификатор другой стороны обмена ключами с аутентификацией по паролю.
- [`crypto\psa_pake_set_role`](../../docs/core_catalog/bindings/crypto.lm2#L28928) — Задать роль приложения при обмене ключами с аутентификацией по паролю.
- [`crypto\psa_pake_set_user`](../../docs/core_catalog/bindings/crypto.lm2#L28929) — Задать идентификатор пользователя при обмене ключами с аутентификацией по паролю.
- [`crypto\psa_pake_setup`](../../docs/core_catalog/bindings/crypto.lm2#L28930) — Задать параметры сеанса обмена ключами с аутентификацией по паролю.

### PKCS и PBKDF2

Эти семейства получают ключевой материал по параметрам соответствующего формата и функции получения ключа.

| Аргументы | Назначение и применение |
| --- | --- |
| `password`, `plen`, `pwd`, `pwdlen`, `salt`, `saltlen`, `slen` | Пароль и `salt` с длинами в байтах используются PBKDF2 или PKCS derivation. |
| `iterations`, `iteration_count`, `key_length`, `id` | `iterations` задаёт число повторов, `key_length` — длину результата в байтах; PKCS#12 `id` выбирает derivation key, IV или MAC. |
| `ctx`, `mbedtls_md`, `md_type`, `md_alg`, `cipher_alg`, `cipher_type`, `mode` | Описание hash/cipher и `mode` выбирает алгоритмы PKCS/PBKDF; `ctx` хранит HMAC context там, где его требует функция. |
| `oid`, `pbe_params`, `data`, `datalen`, `len`, `output`, `output_size`, `output_len` | PBE получает параметры алгоритма и входные байты; `output` имеет заданную ёмкость, `output_len` принимает записанную длину. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto\mbedtls_oid_get_pkcs12_pbe_alg`](../../docs/core_catalog/bindings/crypto.lm2#L28620) — Получить `md_type` и `cipher_type` по OID алгоритма PKCS#12 PBE.
- [`crypto\mbedtls_pkcs12_derivation`](../../docs/core_catalog/bindings/crypto.lm2#L28669) — Получить по PKCS#12 псевдослучайные биты заданного назначения из пароля и соли.
- [`crypto\mbedtls_pkcs12_pbe`](../../docs/core_catalog/bindings/crypto.lm2#L28670)
- [`crypto\mbedtls_pkcs12_pbe_ext`](../../docs/core_catalog/bindings/crypto.lm2#L28671) — Зашифровать или расшифровать данные по паролю с помощью PKCS12 PBE на основе шифра и `mbedtls_md`.
- [`crypto\mbedtls_pkcs5_pbes2`](../../docs/core_catalog/bindings/crypto.lm2#L28672)
- [`crypto\mbedtls_pkcs5_pbes2_ext`](../../docs/core_catalog/bindings/crypto.lm2#L28673) — Выполнить PBES2 по PKCS#5.
- [`crypto\mbedtls_pkcs5_pbkdf2_hmac`](../../docs/core_catalog/bindings/crypto.lm2#L28674)
- [`crypto\mbedtls_pkcs5_pbkdf2_hmac_ext`](../../docs/core_catalog/bindings/crypto.lm2#L28675) — Выполнить PBKDF2 по PKCS#5 с HMAC без отдельного контекста HMAC.
- [`crypto\mbedtls_pkcs5_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L28676)

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
