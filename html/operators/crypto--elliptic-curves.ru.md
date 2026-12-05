# Эллиптические кривые

Эллиптические кривые — библиотеки libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Группа: `crypto`.

Операции над кривыми работают с точками, скалярами и параметрами группы. Перед вычислением загружают выбранную группу и проверяют входные точки; отдельные функции преобразуют ключи и точки в байтовую запись и обратно.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_libsodium.lm3) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_mbedtls.lm3) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Monocypher | [Справка](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_monocypher.lm3) | Шифрование, хеширование, обмен ключами и цифровые подписи. |

<a id="purpose-elliptic-curves"></a>
## Эллиптические кривые

### Ristretto255

Функции работают с кодированными точками и скалярами группы Ristretto255.

- `crypto\crypto_core_ristretto255_add`
- `crypto\crypto_core_ristretto255_bytes`
- `crypto\crypto_core_ristretto255_is_valid_point`
- `crypto\crypto_core_ristretto255_nonreducedscalarbytes`
- `crypto\crypto_core_ristretto255_random`
- `crypto\crypto_core_ristretto255_scalar_add`
- `crypto\crypto_core_ristretto255_scalar_complement`
- `crypto\crypto_core_ristretto255_scalar_invert`
- `crypto\crypto_core_ristretto255_scalar_mul`
- `crypto\crypto_core_ristretto255_scalar_negate`
- `crypto\crypto_core_ristretto255_scalar_random`
- `crypto\crypto_core_ristretto255_scalar_reduce`
- `crypto\crypto_core_ristretto255_scalar_sub`
- `crypto\crypto_core_ristretto255_scalarbytes`
- `crypto\crypto_core_ristretto255_sub`
- `crypto\crypto_core_ristretto255_from_hash`
- `crypto\crypto_core_ristretto255_hashbytes`

### Группы, точки и ключи кривых

Загрузите параметры группы, подготовьте точку или ключ и используйте согласованное представление.

- `crypto\crypto_elligator_key_pair`
- `crypto\crypto_elligator_map`
- `crypto\crypto_elligator_rev`
- `crypto\mbedtls_ecc_group_from_psa`
- `crypto\mbedtls_ecc_group_to_psa` — Преобразовать идентификатор кривой ECC из формата Mbed TLS в PSA.
- `crypto\mbedtls_ecp_check_budget`
- `crypto\mbedtls_ecp_check_privkey`
- `crypto\mbedtls_ecp_check_pub_priv`
- `crypto\mbedtls_ecp_check_pubkey` — Проверить, является ли точка допустимым открытым ключом на этой кривой.
- `crypto\mbedtls_ecp_copy` — Скопировать содержимое точки `Q` в точку `P`.
- `crypto\mbedtls_ecp_curve_info_from_grp_id` — Получить сведения о кривой по внутреннему идентификатору группы.
- `crypto\mbedtls_ecp_curve_info_from_name` — Получить сведения о кривой по её читаемому имени.
- `crypto\mbedtls_ecp_curve_info_from_tls_id` — Получить сведения о кривой по значению TLS `NamedCurve`.
- `crypto\mbedtls_ecp_curve_list` — Получить сведения `mbedtls_ecp_curve_info()` обо всех поддерживаемых кривых.
- `crypto\mbedtls_ecp_export`
- `crypto\mbedtls_ecp_gen_key` — Создать ключ ECP.
- `crypto\mbedtls_ecp_gen_keypair` — Создать пару ключей ECP.
- `crypto\mbedtls_ecp_gen_keypair_base` — Создать пару ключей с заданной базовой точкой.
- `crypto\mbedtls_ecp_gen_privkey`
- `crypto\mbedtls_ecp_get_type`
- `crypto\mbedtls_ecp_group_a_is_minus_3` — Проверить, равен ли параметр кривой `A` значению `-3`.
- `crypto\mbedtls_ecp_group_copy` — Скопировать содержимое группы `src` в группу `dst`.
- `crypto\mbedtls_ecp_group_free` — Освободить компоненты группы ECP.
- `crypto\mbedtls_ecp_group_init` — Инициализировать контекст группы ECP без загрузки параметров области.
- `crypto\mbedtls_ecp_group_load` — Подготовить контекст группы ECP из стандартного набора параметров области.
- `crypto\mbedtls_ecp_grp_id_list` — Получить внутренние идентификаторы групп всех поддерживаемых кривых в порядке предпочтения.
- `crypto\mbedtls_ecp_is_zero` — Проверить, является ли точка бесконечно удалённой.
- `crypto\mbedtls_ecp_keypair_calc_public`
- `crypto\mbedtls_ecp_keypair_free` — Освободить компоненты пары ключей.
- `crypto\mbedtls_ecp_keypair_get_group_id` — Получить группу, которой принадлежит пара ключей.
- `crypto\mbedtls_ecp_keypair_init` — Инициализировать пару ключей в недействительном состоянии.
- `crypto\mbedtls_ecp_mul` — Умножить точку на целое число: `R = m * P`.
- `crypto\mbedtls_ecp_mul_restartable` — Вычислить `R = m * P` для точки и целого множителя с возможностью приостановить и возобновить операцию.
- `crypto\mbedtls_ecp_muladd` — Вычислить линейную комбинацию двух точек с целыми коэффициентами: `R = m * P + n * Q`.
- `crypto\mbedtls_ecp_muladd_restartable` — Вычислить `R = m * P + n * Q` для двух точек с возможностью приостановить и возобновить операцию.
- `crypto\mbedtls_ecp_point_cmp` — Сравнить две точки.
- `crypto\mbedtls_ecp_point_free` — Освободить компоненты точки.
- `crypto\mbedtls_ecp_point_init` — Инициализировать точку нулевым значением.
- `crypto\mbedtls_ecp_point_read_binary` — Импортировать точку из беззнакового двоичного представления.
- `crypto\mbedtls_ecp_point_read_string` — Импортировать ненулевую точку из двух строк ASCII.
- `crypto\mbedtls_ecp_point_write_binary` — Экспортировать точку в беззнаковое двоичное представление.
- `crypto\mbedtls_ecp_read_key`
- `crypto\mbedtls_ecp_restart_free` — Освободить компоненты контекста возобновления.
- `crypto\mbedtls_ecp_restart_init` — Инициализировать контекст возобновления операции.
- `crypto\mbedtls_ecp_restart_is_enabled` — Проверить, разрешено ли возобновление: `max_ops != 0`.
- `crypto\mbedtls_ecp_self_test` — Выполнить самопроверку ECP.
- `crypto\mbedtls_ecp_set_max_ops` — Задать максимальное число базовых операций, выполняемых подряд.
- `crypto\mbedtls_ecp_set_public_key`
- `crypto\mbedtls_ecp_set_zero` — Установить точку в бесконечно удалённую позицию.
- `crypto\mbedtls_ecp_tls_read_group` — Подготовить контекст группы ECP из записи TLS `ECParameters` по RFC 4492, раздел 5.4.
- `crypto\mbedtls_ecp_tls_read_group_id` — Извлечь идентификатор группы эллиптической кривой из записи TLS `ECParameters` по RFC 4492, раздел 5.4.
- `crypto\mbedtls_ecp_tls_read_point` — Импортировать точку из записи TLS `ECPoint`.
- `crypto\mbedtls_ecp_tls_write_group` — Экспортировать эллиптическую кривую в запись TLS `ECParameters` по RFC 4492, раздел 5.4.
- `crypto\mbedtls_ecp_tls_write_point` — Экспортировать точку в запись TLS `ECPoint` по RFC 4492, раздел 5.4.
- `crypto\mbedtls_ecp_write_key`
- `crypto\mbedtls_ecp_write_key_ext`
- `crypto\mbedtls_ecp_write_public_key` — Экспортировать открытый ключ эллиптической кривой.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
