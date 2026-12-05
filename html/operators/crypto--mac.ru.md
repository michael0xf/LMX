# Проверка подлинности сообщений

Проверка подлинности сообщений — библиотеки libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `crypto`.

MAC — проверяемый код подлинности сообщения, вычисленный с секретным ключом. Одна сторона получает код, другая проверяет его для тех же данных. Для большого сообщения используют последовательность init, update и final; verify выполняет проверку готового кода.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_libsodium.lm3) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_mbedtls.lm3) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Monocypher | [Справка](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_monocypher.lm3) | Шифрование, хеширование, обмен ключами и цифровые подписи. |

<a id="purpose-mac"></a>
## Проверка подлинности сообщений

### Общий MAC-контекст

Контекст удерживает алгоритм и ключ между последовательными частями сообщения.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `operation`, `cipher_info`, `alg` | Context/`operation` хранит вычисление `mac`; `cipher_info` или PSA `alg` выбирает схему. |
| `k`, `key`, `key_len`, `keylen`, `keybits` | `key` задаёт секрет `mac`; длины в байтах относятся к байтам ключа, `keybits` — к числу битов. В PSA `key` является ID ключа. |
| `in`, `inlen`, `input`, `in_len`, `ilen`, `input_length` | Входные байты сообщения и их длина; update добавляет очередную часть. |
| `out`, `h`, `output`, `output_len`, `mac`, `mac_size`, `mac_length` | Compute/final пишет `mac`; verify читает ожидаемый `mac`. `mac_size` — ёмкость, `mac_length` — фактическая либо проверяемая длина по форме вызова. |
| `iv`, `iv_len`, `ad`, `ad_len`, `olen`, `tag_len` | Cipher_auth encrypt/decrypt получает `iv` и дополнительные аутентифицируемые данные; `output` принимает преобразованные байты вместе с tag выбранной длины. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto\crypto_auth`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6448)
- [`crypto\crypto_auth_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3908)
- [`crypto\crypto_auth_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3968)
- [`crypto\crypto_auth_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6712)
- [`crypto\crypto_auth_primitive`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6724)
- [`crypto\crypto_auth_verify`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6735)
- [`crypto\mbedtls_aes_cmac_prf_128`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9448) — Вычислить псевдослучайную функцию AES-CMAC-PRF-128 по RFC 4615 для протокола обмена ключами IKE.
- [`crypto\mbedtls_cipher_auth_decrypt_ext`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10915) — Выполнить шифрование или расшифрование с проверкой подлинности (AEAD/NIST_KW).
- [`crypto\mbedtls_cipher_auth_encrypt_ext`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10937) — Выполнить шифрование или расшифрование с проверкой подлинности (AEAD/NIST_KW).
- [`crypto\mbedtls_cipher_cmac`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10973) — Полностью вычислить CMAC входного буфера с заданным ключом.
- [`crypto\mbedtls_cipher_cmac_finish`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10990) — Завершить вычисление CMAC и записать результат в выходной буфер.
- [`crypto\mbedtls_cipher_cmac_reset`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11003) — Начать новое вычисление CMAC с ключом предыдущей операции.
- [`crypto\mbedtls_cipher_cmac_starts`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11015) — Задать ключ CMAC и подготовить новое вычисление для проверки подлинности входных данных.
- [`crypto\mbedtls_cipher_cmac_update`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11029) — Передать буфер в текущее вычисление CMAC.
- [`crypto\mbedtls_cmac_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9186) — Выполнить самопроверку CMAC.
- [`crypto\psa_mac_abort`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22694) — Прервать операцию MAC.
- [`crypto\psa_mac_compute`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22706) — Вычислить код аутентификации сообщения MAC.
- [`crypto\psa_mac_operation_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22724)
- [`crypto\psa_mac_update`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22764) — Добавить фрагмент сообщения к последовательному вычислению MAC.
- [`crypto\psa_mac_verify`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22778) — Вычислить MAC сообщения и сравнить с эталонным значением.
- [`crypto\psa_mac_verify_finish`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22795) — Завершить вычисление MAC и сравнить с ожидаемым значением.
- [`crypto\psa_mac_verify_setup`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22809) — Подготовить поэтапную проверку MAC.

### HMAC

HMAC связывает ключ с выбранной хеш-функцией и поддерживает однократное или потоковое вычисление.

| Аргументы | Назначение и применение |
| --- | --- |
| `state`, `ctx`, `md_info` | HMAC `state` сохраняется между init/starts, update и final/finish; `md_info` выбирает hash. HMAC-DRBG использует отдельный тип `ctx` для генерации. |
| `k`, `key`, `keylen`, `in`, `inlen`, `input`, `ilen` | HMAC получает ключ и байты сообщения с длинами; keygen заполняет ключ. |
| `out`, `h`, `output`, `out_len`, `output_len` | HMAC final пишет MAC, verify читает `h`. DRBG random пишет запрошенное число случайных байтов в `output`. |
| `f_entropy`, `p_entropy`, `p_rng`, `additional`, `add_len`, `custom`, `len`, `data`, `data_len` | DRBG получает entropy callback с состоянием, необязательные дополнительные данные, буферы персонализации и seed. |
| `resistance`, `interval`, `path`, `verbose` | Prediction `resistance` выбирает reseed перед генерацией; `interval` — число запросов до reseed. `path` выбирает файл seed, `verbose` включает вывод результатов самопроверки. |
| `oid`, `md_hmac` | `oid` — входной ASN.1 OID HMAC; `md_hmac` получает идентификатор соответствующего алгоритма хеширования. |

- [`crypto\crypto_auth_hmacsha256`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6463)
- [`crypto\crypto_auth_hmacsha256_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3914)
- [`crypto\crypto_auth_hmacsha256_final`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6478)
- [`crypto\crypto_auth_hmacsha256_init`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6491)
- [`crypto\crypto_auth_hmacsha256_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3920)
- [`crypto\crypto_auth_hmacsha256_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6505)
- [`crypto\crypto_auth_hmacsha256_statebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3926)
- [`crypto\crypto_auth_hmacsha256_update`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6517)
- [`crypto\crypto_auth_hmacsha256_verify`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6531)
- [`crypto\crypto_auth_hmacsha512`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6546)
- [`crypto\crypto_auth_hmacsha512256`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6561)
- [`crypto\crypto_auth_hmacsha512256_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3932)
- [`crypto\crypto_auth_hmacsha512256_final`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6576)
- [`crypto\crypto_auth_hmacsha512256_init`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6589)
- [`crypto\crypto_auth_hmacsha512256_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3938)
- [`crypto\crypto_auth_hmacsha512256_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6603)
- [`crypto\crypto_auth_hmacsha512256_statebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3944)
- [`crypto\crypto_auth_hmacsha512256_update`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6615)
- [`crypto\crypto_auth_hmacsha512256_verify`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6629)
- [`crypto\crypto_auth_hmacsha512_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3950)
- [`crypto\crypto_auth_hmacsha512_final`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6644)
- [`crypto\crypto_auth_hmacsha512_init`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6657)
- [`crypto\crypto_auth_hmacsha512_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3956)
- [`crypto\crypto_auth_hmacsha512_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6671)
- [`crypto\crypto_auth_hmacsha512_statebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3962)
- [`crypto\crypto_auth_hmacsha512_update`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6683)
- [`crypto\crypto_auth_hmacsha512_verify`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6697)
- [`crypto\mbedtls_hmac_drbg_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13825) — Вернуть HMAC_DRBG в состояние сразу после начального вызова `mbedtls_hmac_drbg_init()`.
- [`crypto\mbedtls_hmac_drbg_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13837)
- [`crypto\mbedtls_hmac_drbg_random`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13849)
- [`crypto\mbedtls_hmac_drbg_random_with_add`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13863) — Обновить HMAC_DRBG дополнительными данными и сгенерировать случайные данные.
- [`crypto\mbedtls_hmac_drbg_reseed`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13879) — Повторно заполнить HMAC_DRBG данными из источника энтропии.
- [`crypto\mbedtls_hmac_drbg_seed`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13893)
- [`crypto\mbedtls_hmac_drbg_seed_buf`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13910)
- [`crypto\mbedtls_hmac_drbg_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9270) — Выполнить самопроверку HMAC_DRBG.
- [`crypto\mbedtls_hmac_drbg_set_entropy_len`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13925) — Задать объём энтропии при каждом начальном или повторном заполнении генератора.
- [`crypto\mbedtls_hmac_drbg_set_prediction_resistance`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13938) — Включить или выключить защиту от предсказания значений генератора.
- [`crypto\mbedtls_hmac_drbg_set_reseed_interval`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13951) — Задать интервал повторного заполнения генератора энтропией.
- [`crypto\mbedtls_hmac_drbg_update`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13964) — Обновить состояние контекста HMAC_DRBG.
- [`crypto\mbedtls_hmac_drbg_update_seed_file`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13978) — Прочитать и обновить файл начального значения генератора.
- [`crypto\mbedtls_hmac_drbg_write_seed_file`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13991) — Записать файл начального значения генератора.
- [`crypto\mbedtls_md_hmac`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14470) — Полностью вычислить HMAC входного буфера с заданным ключом.
- [`crypto\mbedtls_md_hmac_finish`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14487) — Завершить вычисление HMAC и записать результат в выходной буфер.
- [`crypto\mbedtls_md_hmac_reset`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14500) — Подготовить вычисление HMAC нового сообщения с ключом предыдущей операции.
- [`crypto\mbedtls_md_hmac_starts`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14512) — Задать ключ HMAC и подготовить проверку подлинности нового сообщения.
- [`crypto\mbedtls_md_hmac_update`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14526) — Передать буфер в текущее вычисление HMAC.
- [`crypto\mbedtls_oid_get_md_hmac`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15732) — Получить `md_type` по OID алгоритма HMAC.

### Poly1305 и одноразовые коды

Создание кода и его проверка используют ключ и точную последовательность байтов сообщения.

| Аргументы | Назначение и применение |
| --- | --- |
| `k`, `key` | Poly1305 получает 32-байтовый одноразовый ключ; один такой ключ относится к одному сообщению. |
| `in`, `inlen`, `message`, `message_size`, `input`, `ilen` | Байты сообщения и их длина; update добавляет очередную часть того же сообщения. |
| `out`, `h`, `mac` | Результат Poly1305 — 16 байтов. Final/finish пишет `mac`, verify читает ожидаемый `h`. |
| `state`, `ctx`, `verbose` | Состояние хранит обработанные части до завершения; `verbose` включает вывод результатов самопроверки. |

- [`crypto\crypto_onetimeauth`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8937)
- [`crypto\crypto_onetimeauth_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4748)
- [`crypto\crypto_onetimeauth_final`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8952)
- [`crypto\crypto_onetimeauth_init`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8965)
- [`crypto\crypto_onetimeauth_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4754)
- [`crypto\crypto_onetimeauth_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8978)
- [`crypto\crypto_onetimeauth_poly1305`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8990)
- [`crypto\crypto_onetimeauth_poly1305_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4760)
- [`crypto\crypto_onetimeauth_poly1305_final`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9005)
- [`crypto\crypto_onetimeauth_poly1305_init`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9018)
- [`crypto\crypto_onetimeauth_poly1305_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4766)
- [`crypto\crypto_onetimeauth_poly1305_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9031)
- [`crypto\crypto_onetimeauth_poly1305_statebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4772)
- [`crypto\crypto_onetimeauth_poly1305_update`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9043)
- [`crypto\crypto_onetimeauth_poly1305_verify`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9057)
- [`crypto\crypto_onetimeauth_primitive`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9072)
- [`crypto\crypto_onetimeauth_statebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4778)
- [`crypto\crypto_onetimeauth_update`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9083)
- [`crypto\crypto_onetimeauth_verify`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9097)
- [`crypto\crypto_poly1305`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L1063)
- [`crypto\crypto_poly1305_final`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L1078)
- [`crypto\crypto_poly1305_init`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L1091)
- [`crypto\crypto_poly1305_update`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L1104)
- [`crypto\mbedtls_poly1305_finish`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16989) — Вычислить код подлинности сообщения (MAC) Poly1305.
- [`crypto\mbedtls_poly1305_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17002) — Освободить и очистить заданный контекст Poly1305.
- [`crypto\mbedtls_poly1305_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17014) — Инициализировать заданный контекст Poly1305.
- [`crypto\mbedtls_poly1305_mac`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17026) — Вычислить MAC Poly1305 входного буфера с заданным ключом.
- [`crypto\mbedtls_poly1305_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9346) — Выполнить самопроверку Poly1305.
- [`crypto\mbedtls_poly1305_starts`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17041) — Задать одноразовый ключ проверки подлинности.
- [`crypto\mbedtls_poly1305_update`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17054) — Передать входной буфер в текущее вычисление Poly1305.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
