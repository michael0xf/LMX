# Эллиптические кривые

Эллиптические кривые — библиотеки libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Группа: `crypto`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_libsodium.lm3) | [Каталог](../../docs/core_catalog/catalog/base_libsodium.lmx) |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_mbedtls.lm3) | [Каталог](../../docs/core_catalog/catalog/base_mbedtls.lmx) |
| Monocypher | [Справка](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_monocypher.lm3) | [Каталог](../../docs/core_catalog/catalog/systems_monocypher.lmx) |

<a id="purpose-elliptic-curves"></a>
## Эллиптические кривые

- [`crypto\crypto_core_keccak1600_extract_bytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L297)
- [`crypto\crypto_core_keccak1600_init`](../../docs/core_catalog/catalog/base_libsodium.lmx#L298)
- [`crypto\crypto_core_keccak1600_permute_12`](../../docs/core_catalog/catalog/base_libsodium.lmx#L299)
- [`crypto\crypto_core_keccak1600_permute_24`](../../docs/core_catalog/catalog/base_libsodium.lmx#L300)
- [`crypto\crypto_core_keccak1600_statebytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L301)
- [`crypto\crypto_core_keccak1600_xor_bytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L302)
- [`crypto\crypto_core_ristretto255_add`](../../docs/core_catalog/catalog/base_libsodium.lmx#L303)
- [`crypto\crypto_core_ristretto255_bytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L304)
- [`crypto\crypto_core_ristretto255_is_valid_point`](../../docs/core_catalog/catalog/base_libsodium.lmx#L307)
- [`crypto\crypto_core_ristretto255_nonreducedscalarbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L308)
- [`crypto\crypto_core_ristretto255_random`](../../docs/core_catalog/catalog/base_libsodium.lmx#L309)
- [`crypto\crypto_core_ristretto255_scalar_add`](../../docs/core_catalog/catalog/base_libsodium.lmx#L310)
- [`crypto\crypto_core_ristretto255_scalar_complement`](../../docs/core_catalog/catalog/base_libsodium.lmx#L311)
- [`crypto\crypto_core_ristretto255_scalar_invert`](../../docs/core_catalog/catalog/base_libsodium.lmx#L312)
- [`crypto\crypto_core_ristretto255_scalar_mul`](../../docs/core_catalog/catalog/base_libsodium.lmx#L313)
- [`crypto\crypto_core_ristretto255_scalar_negate`](../../docs/core_catalog/catalog/base_libsodium.lmx#L314)
- [`crypto\crypto_core_ristretto255_scalar_random`](../../docs/core_catalog/catalog/base_libsodium.lmx#L315)
- [`crypto\crypto_core_ristretto255_scalar_reduce`](../../docs/core_catalog/catalog/base_libsodium.lmx#L316)
- [`crypto\crypto_core_ristretto255_scalar_sub`](../../docs/core_catalog/catalog/base_libsodium.lmx#L317)
- [`crypto\crypto_core_ristretto255_scalarbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L318)
- [`crypto\crypto_core_ristretto255_sub`](../../docs/core_catalog/catalog/base_libsodium.lmx#L319)
- [`crypto\crypto_elligator_key_pair`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L78)
- [`crypto\crypto_elligator_map`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L79)
- [`crypto\crypto_elligator_rev`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L80)
- [`crypto\mbedtls_ecc_group_from_psa`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L566)
- [`crypto\mbedtls_ecc_group_to_psa`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L567) — Преобразовать идентификатор кривой ECC из формата Mbed TLS в PSA.
- [`crypto\mbedtls_ecp_check_budget`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L613)
- [`crypto\mbedtls_ecp_check_privkey`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L614)
- [`crypto\mbedtls_ecp_check_pub_priv`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L615)
- [`crypto\mbedtls_ecp_check_pubkey`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L616) — Проверить, является ли точка допустимым открытым ключом на этой кривой.
- [`crypto\mbedtls_ecp_copy`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L617) — Скопировать содержимое точки `Q` в точку `P`.
- [`crypto\mbedtls_ecp_curve_info_from_grp_id`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L618) — Получить сведения о кривой по внутреннему идентификатору группы.
- [`crypto\mbedtls_ecp_curve_info_from_name`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L619) — Получить сведения о кривой по её читаемому имени.
- [`crypto\mbedtls_ecp_curve_info_from_tls_id`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L620) — Получить сведения о кривой по значению TLS `NamedCurve`.
- [`crypto\mbedtls_ecp_curve_list`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L621) — Получить сведения `mbedtls_ecp_curve_info()` обо всех поддерживаемых кривых.
- [`crypto\mbedtls_ecp_export`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L622)
- [`crypto\mbedtls_ecp_gen_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L623) — Создать ключ ECP.
- [`crypto\mbedtls_ecp_gen_keypair`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L624) — Создать пару ключей ECP.
- [`crypto\mbedtls_ecp_gen_keypair_base`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L625) — Создать пару ключей с заданной базовой точкой.
- [`crypto\mbedtls_ecp_gen_privkey`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L626)
- [`crypto\mbedtls_ecp_get_type`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L627)
- [`crypto\mbedtls_ecp_group_a_is_minus_3`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L628) — Проверить, равен ли параметр кривой `A` значению `-3`.
- [`crypto\mbedtls_ecp_group_copy`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L629) — Скопировать содержимое группы `src` в группу `dst`.
- [`crypto\mbedtls_ecp_group_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L630) — Освободить компоненты группы ECP.
- [`crypto\mbedtls_ecp_group_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L631) — Инициализировать контекст группы ECP без загрузки параметров области.
- [`crypto\mbedtls_ecp_group_load`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L632) — Подготовить контекст группы ECP из стандартного набора параметров области.
- [`crypto\mbedtls_ecp_grp_id_list`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L633) — Получить внутренние идентификаторы групп всех поддерживаемых кривых в порядке предпочтения.
- [`crypto\mbedtls_ecp_is_zero`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L634) — Проверить, является ли точка бесконечно удалённой.
- [`crypto\mbedtls_ecp_keypair_calc_public`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L635)
- [`crypto\mbedtls_ecp_keypair_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L636) — Освободить компоненты пары ключей.
- [`crypto\mbedtls_ecp_keypair_get_group_id`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L637) — Получить группу, которой принадлежит пара ключей.
- [`crypto\mbedtls_ecp_keypair_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L638) — Инициализировать пару ключей в недействительном состоянии.
- [`crypto\mbedtls_ecp_mul`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L639) — Умножить точку на целое число: `R = m * P`.
- [`crypto\mbedtls_ecp_mul_restartable`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L640) — Вычислить `R = m * P` для точки и целого множителя с возможностью приостановить и возобновить операцию.
- [`crypto\mbedtls_ecp_muladd`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L641) — Вычислить линейную комбинацию двух точек с целыми коэффициентами: `R = m * P + n * Q`.
- [`crypto\mbedtls_ecp_muladd_restartable`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L642) — Вычислить `R = m * P + n * Q` для двух точек с возможностью приостановить и возобновить операцию.
- [`crypto\mbedtls_ecp_point_cmp`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L643) — Сравнить две точки.
- [`crypto\mbedtls_ecp_point_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L644) — Освободить компоненты точки.
- [`crypto\mbedtls_ecp_point_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L645) — Инициализировать точку нулевым значением.
- [`crypto\mbedtls_ecp_point_read_binary`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L646) — Импортировать точку из беззнакового двоичного представления.
- [`crypto\mbedtls_ecp_point_read_string`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L647) — Импортировать ненулевую точку из двух строк ASCII.
- [`crypto\mbedtls_ecp_point_write_binary`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L648) — Экспортировать точку в беззнаковое двоичное представление.
- [`crypto\mbedtls_ecp_read_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L649)
- [`crypto\mbedtls_ecp_restart_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L650) — Освободить компоненты контекста возобновления.
- [`crypto\mbedtls_ecp_restart_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L651) — Инициализировать контекст возобновления операции.
- [`crypto\mbedtls_ecp_restart_is_enabled`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L652) — Проверить, разрешено ли возобновление: `max_ops != 0`.
- [`crypto\mbedtls_ecp_self_test`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L653) — Выполнить самопроверку ECP.
- [`crypto\mbedtls_ecp_set_max_ops`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L654) — Задать максимальное число базовых операций, выполняемых подряд.
- [`crypto\mbedtls_ecp_set_public_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L655)
- [`crypto\mbedtls_ecp_set_zero`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L656) — Установить точку в бесконечно удалённую позицию.
- [`crypto\mbedtls_ecp_tls_read_group`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L657) — Подготовить контекст группы ECP из записи TLS `ECParameters` по RFC 4492, раздел 5.4.
- [`crypto\mbedtls_ecp_tls_read_group_id`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L658) — Извлечь идентификатор группы эллиптической кривой из записи TLS `ECParameters` по RFC 4492, раздел 5.4.
- [`crypto\mbedtls_ecp_tls_read_point`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L659) — Импортировать точку из записи TLS `ECPoint`.
- [`crypto\mbedtls_ecp_tls_write_group`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L660) — Экспортировать эллиптическую кривую в запись TLS `ECParameters` по RFC 4492, раздел 5.4.
- [`crypto\mbedtls_ecp_tls_write_point`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L661) — Экспортировать точку в запись TLS `ECPoint` по RFC 4492, раздел 5.4.
- [`crypto\mbedtls_ecp_write_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L662)
- [`crypto\mbedtls_ecp_write_key_ext`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L663)
- [`crypto\mbedtls_ecp_write_public_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L664) — Экспортировать открытый ключ эллиптической кривой.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
