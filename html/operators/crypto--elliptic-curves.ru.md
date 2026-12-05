# Эллиптические кривые

Эллиптические кривые — библиотеки libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `crypto`.

Операции над кривыми работают с точками, скалярами и параметрами группы. Перед вычислением загружают выбранную группу и проверяют входные точки; отдельные функции преобразуют ключи и точки в байтовую запись и обратно.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L2226) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L10650) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Monocypher | [Справка](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L26054) | Шифрование, хеширование, обмен ключами и цифровые подписи. |

<a id="purpose-elliptic-curves"></a>
## Эллиптические кривые

### Ristretto255

Функции работают с кодированными точками и скалярами группы Ristretto255.

| Аргументы | Назначение и применение |
| --- | --- |
| `p`, `q`, `r` | Кодированные точки Ristretto255 имеют 32 байта; add/sub читает `p`/`q` и записывает `r`, is_valid_point проверяет `p`. |
| `x`, `y`, `z`, `s`, `comp`, `recip`, `neg` | Скаляр — 32 байта; reduce получает 64 байта и записывает 32. Арифметические функции и функции одного скаляра используют отдельный выходной буфер. |

- [`crypto\crypto_core_ristretto255_add`](../../docs/core_catalog/bindings/crypto.lm2#L27603)
- [`crypto\crypto_core_ristretto255_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L27604)
- [`crypto\crypto_core_ristretto255_is_valid_point`](../../docs/core_catalog/bindings/crypto.lm2#L27607)
- [`crypto\crypto_core_ristretto255_nonreducedscalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27608)
- [`crypto\crypto_core_ristretto255_random`](../../docs/core_catalog/bindings/crypto.lm2#L27609)
- [`crypto\crypto_core_ristretto255_scalar_add`](../../docs/core_catalog/bindings/crypto.lm2#L27610)
- [`crypto\crypto_core_ristretto255_scalar_complement`](../../docs/core_catalog/bindings/crypto.lm2#L27611)
- [`crypto\crypto_core_ristretto255_scalar_invert`](../../docs/core_catalog/bindings/crypto.lm2#L27612)
- [`crypto\crypto_core_ristretto255_scalar_mul`](../../docs/core_catalog/bindings/crypto.lm2#L27613)
- [`crypto\crypto_core_ristretto255_scalar_negate`](../../docs/core_catalog/bindings/crypto.lm2#L27614)
- [`crypto\crypto_core_ristretto255_scalar_random`](../../docs/core_catalog/bindings/crypto.lm2#L27615)
- [`crypto\crypto_core_ristretto255_scalar_reduce`](../../docs/core_catalog/bindings/crypto.lm2#L27616)
- [`crypto\crypto_core_ristretto255_scalar_sub`](../../docs/core_catalog/bindings/crypto.lm2#L27617)
- [`crypto\crypto_core_ristretto255_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27618)
- [`crypto\crypto_core_ristretto255_sub`](../../docs/core_catalog/bindings/crypto.lm2#L27619)
- [`crypto\crypto_core_ristretto255_from_hash`](../../docs/core_catalog/bindings/crypto.lm2#L27605)
- [`crypto\crypto_core_ristretto255_hashbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27606)

### Группы, точки и ключи кривых

Загрузите параметры группы, подготовьте точку или ключ и используйте согласованное представление.

| Аргументы | Назначение и применение |
| --- | --- |
| `grp`, `grp_id`, `grpid`, `curve`, `family`, `bits`, `id`, `name`, `tls_id` | Группа задаёт параметры кривой; она выбирается внутренним `id`, именем или TLS `id`. `bits` задаёт разрядность выбранного представления. |
| `P`, `Q`, `R`, `G`, `x`, `y`, `m`, `n`, `d` | ECP операции читают точки и скаляры и записывают результат `R`. `x`/`y` — координаты точки; `d` — секретный скаляр, `m`/`n` — множители. |
| `key`, `pub`, `prv`, `secret_key`, `seed` | Keypair хранит закрытую/открытую части; `seed` задаёт воспроизводимое создание ключевого материала Monocypher. |
| `hidden`, `curve`, `tweak` | Elligator преобразует скрытые байты в точку `curve` либо ищет скрытое представление; `tweak` выбирает вариант обратного отображения. |
| `buf`, `buflen`, `ilen`, `olen`, `format` | Read/write передаёт кодированную точку или group через буфер байтов; `format` выбирает представление, `olen` получает записанную длину. |
| `rs_ctx`, `ops`, `max_ops`, `f_rng`, `p_rng` | Restart context и operation limit сохраняют вычисление между вызовами; RNG передаётся со своим состоянием. |
| `pt`, `ctx`, `dst`, `src`, `radix`, `len`, `blen` | `pt` — точка для чтения, записи, проверки или освобождения; `ctx` — состояние возобновления. Копирование группы читает `src` и изменяет `dst`. `radix` задаёт основание строк координат; `len` ограничивает чтение TLS-представления, `blen` — ёмкость записи, в байтах. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto\crypto_elligator_key_pair`](../../docs/core_catalog/bindings/crypto.lm2#L27650)
- [`crypto\crypto_elligator_map`](../../docs/core_catalog/bindings/crypto.lm2#L27651)
- [`crypto\crypto_elligator_rev`](../../docs/core_catalog/bindings/crypto.lm2#L27652)
- [`crypto\mbedtls_ecc_group_from_psa`](../../docs/core_catalog/bindings/crypto.lm2#L28359)
- [`crypto\mbedtls_ecc_group_to_psa`](../../docs/core_catalog/bindings/crypto.lm2#L28360) — Преобразовать идентификатор кривой ECC из формата Mbed TLS в PSA.
- [`crypto\mbedtls_ecp_check_budget`](../../docs/core_catalog/bindings/crypto.lm2#L28406)
- [`crypto\mbedtls_ecp_check_privkey`](../../docs/core_catalog/bindings/crypto.lm2#L28407)
- [`crypto\mbedtls_ecp_check_pub_priv`](../../docs/core_catalog/bindings/crypto.lm2#L28408)
- [`crypto\mbedtls_ecp_check_pubkey`](../../docs/core_catalog/bindings/crypto.lm2#L28409) — Проверить, является ли точка допустимым открытым ключом на этой кривой.
- [`crypto\mbedtls_ecp_copy`](../../docs/core_catalog/bindings/crypto.lm2#L28410) — Скопировать содержимое точки `Q` в точку `P`.
- [`crypto\mbedtls_ecp_curve_info_from_grp_id`](../../docs/core_catalog/bindings/crypto.lm2#L28411) — Получить сведения о кривой по внутреннему идентификатору группы.
- [`crypto\mbedtls_ecp_curve_info_from_name`](../../docs/core_catalog/bindings/crypto.lm2#L28412) — Получить сведения о кривой по её читаемому имени.
- [`crypto\mbedtls_ecp_curve_info_from_tls_id`](../../docs/core_catalog/bindings/crypto.lm2#L28413) — Получить сведения о кривой по значению TLS `NamedCurve`.
- [`crypto\mbedtls_ecp_curve_list`](../../docs/core_catalog/bindings/crypto.lm2#L28414) — Получить сведения `mbedtls_ecp_curve_info()` обо всех поддерживаемых кривых.
- [`crypto\mbedtls_ecp_export`](../../docs/core_catalog/bindings/crypto.lm2#L28415)
- [`crypto\mbedtls_ecp_gen_key`](../../docs/core_catalog/bindings/crypto.lm2#L28416) — Создать ключ ECP.
- [`crypto\mbedtls_ecp_gen_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L28417) — Создать пару ключей ECP.
- [`crypto\mbedtls_ecp_gen_keypair_base`](../../docs/core_catalog/bindings/crypto.lm2#L28418) — Создать пару ключей с заданной базовой точкой.
- [`crypto\mbedtls_ecp_gen_privkey`](../../docs/core_catalog/bindings/crypto.lm2#L28419)
- [`crypto\mbedtls_ecp_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L28420)
- [`crypto\mbedtls_ecp_group_a_is_minus_3`](../../docs/core_catalog/bindings/crypto.lm2#L28421) — Проверить, равен ли параметр кривой `A` значению `-3`.
- [`crypto\mbedtls_ecp_group_copy`](../../docs/core_catalog/bindings/crypto.lm2#L28422) — Скопировать содержимое группы `src` в группу `dst`.
- [`crypto\mbedtls_ecp_group_free`](../../docs/core_catalog/bindings/crypto.lm2#L28423) — Освободить компоненты группы ECP.
- [`crypto\mbedtls_ecp_group_init`](../../docs/core_catalog/bindings/crypto.lm2#L28424) — Инициализировать контекст группы ECP без загрузки параметров области.
- [`crypto\mbedtls_ecp_group_load`](../../docs/core_catalog/bindings/crypto.lm2#L28425) — Подготовить контекст группы ECP из стандартного набора параметров области.
- [`crypto\mbedtls_ecp_grp_id_list`](../../docs/core_catalog/bindings/crypto.lm2#L28426) — Получить внутренние идентификаторы групп всех поддерживаемых кривых в порядке предпочтения.
- [`crypto\mbedtls_ecp_is_zero`](../../docs/core_catalog/bindings/crypto.lm2#L28427) — Проверить, является ли точка бесконечно удалённой.
- [`crypto\mbedtls_ecp_keypair_calc_public`](../../docs/core_catalog/bindings/crypto.lm2#L28428)
- [`crypto\mbedtls_ecp_keypair_free`](../../docs/core_catalog/bindings/crypto.lm2#L28429) — Освободить компоненты пары ключей.
- [`crypto\mbedtls_ecp_keypair_get_group_id`](../../docs/core_catalog/bindings/crypto.lm2#L28430) — Получить группу, которой принадлежит пара ключей.
- [`crypto\mbedtls_ecp_keypair_init`](../../docs/core_catalog/bindings/crypto.lm2#L28431) — Инициализировать пару ключей в недействительном состоянии.
- [`crypto\mbedtls_ecp_mul`](../../docs/core_catalog/bindings/crypto.lm2#L28432) — Умножить точку на целое число: `R = m * P`.
- [`crypto\mbedtls_ecp_mul_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L28433) — Вычислить `R = m * P` для точки и целого множителя с возможностью приостановить и возобновить операцию.
- [`crypto\mbedtls_ecp_muladd`](../../docs/core_catalog/bindings/crypto.lm2#L28434) — Вычислить линейную комбинацию двух точек с целыми коэффициентами: `R = m * P + n * Q`.
- [`crypto\mbedtls_ecp_muladd_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L28435) — Вычислить `R = m * P + n * Q` для двух точек с возможностью приостановить и возобновить операцию.
- [`crypto\mbedtls_ecp_point_cmp`](../../docs/core_catalog/bindings/crypto.lm2#L28436) — Сравнить две точки.
- [`crypto\mbedtls_ecp_point_free`](../../docs/core_catalog/bindings/crypto.lm2#L28437) — Освободить компоненты точки.
- [`crypto\mbedtls_ecp_point_init`](../../docs/core_catalog/bindings/crypto.lm2#L28438) — Инициализировать точку нулевым значением.
- [`crypto\mbedtls_ecp_point_read_binary`](../../docs/core_catalog/bindings/crypto.lm2#L28439) — Импортировать точку из беззнакового двоичного представления.
- [`crypto\mbedtls_ecp_point_read_string`](../../docs/core_catalog/bindings/crypto.lm2#L28440) — Импортировать ненулевую точку из двух строк ASCII.
- [`crypto\mbedtls_ecp_point_write_binary`](../../docs/core_catalog/bindings/crypto.lm2#L28441) — Экспортировать точку в беззнаковое двоичное представление.
- [`crypto\mbedtls_ecp_read_key`](../../docs/core_catalog/bindings/crypto.lm2#L28442)
- [`crypto\mbedtls_ecp_restart_free`](../../docs/core_catalog/bindings/crypto.lm2#L28443) — Освободить компоненты контекста возобновления.
- [`crypto\mbedtls_ecp_restart_init`](../../docs/core_catalog/bindings/crypto.lm2#L28444) — Инициализировать контекст возобновления операции.
- [`crypto\mbedtls_ecp_restart_is_enabled`](../../docs/core_catalog/bindings/crypto.lm2#L28445) — Проверить, разрешено ли возобновление: `max_ops != 0`.
- [`crypto\mbedtls_ecp_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L28446) — Выполнить самопроверку ECP.
- [`crypto\mbedtls_ecp_set_max_ops`](../../docs/core_catalog/bindings/crypto.lm2#L28447) — Задать максимальное число базовых операций, выполняемых подряд.
- [`crypto\mbedtls_ecp_set_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L28448)
- [`crypto\mbedtls_ecp_set_zero`](../../docs/core_catalog/bindings/crypto.lm2#L28449) — Установить точку в бесконечно удалённую позицию.
- [`crypto\mbedtls_ecp_tls_read_group`](../../docs/core_catalog/bindings/crypto.lm2#L28450) — Подготовить контекст группы ECP из записи TLS `ECParameters` по RFC 4492, раздел 5.4.
- [`crypto\mbedtls_ecp_tls_read_group_id`](../../docs/core_catalog/bindings/crypto.lm2#L28451) — Извлечь идентификатор группы эллиптической кривой из записи TLS `ECParameters` по RFC 4492, раздел 5.4.
- [`crypto\mbedtls_ecp_tls_read_point`](../../docs/core_catalog/bindings/crypto.lm2#L28452) — Импортировать точку из записи TLS `ECPoint`.
- [`crypto\mbedtls_ecp_tls_write_group`](../../docs/core_catalog/bindings/crypto.lm2#L28453) — Экспортировать эллиптическую кривую в запись TLS `ECParameters` по RFC 4492, раздел 5.4.
- [`crypto\mbedtls_ecp_tls_write_point`](../../docs/core_catalog/bindings/crypto.lm2#L28454) — Экспортировать точку в запись TLS `ECPoint` по RFC 4492, раздел 5.4.
- [`crypto\mbedtls_ecp_write_key`](../../docs/core_catalog/bindings/crypto.lm2#L28455)
- [`crypto\mbedtls_ecp_write_key_ext`](../../docs/core_catalog/bindings/crypto.lm2#L28456)
- [`crypto\mbedtls_ecp_write_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L28457) — Экспортировать открытый ключ эллиптической кривой.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
