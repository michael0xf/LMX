# Криптография

Криптография — библиотеки Apache APR-util, libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md)

Группа: `crypto`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_libsodium.lm3) | [Каталог](../../docs/core_catalog/catalog/base_libsodium.lmx) |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_mbedtls.lm3) | [Каталог](../../docs/core_catalog/catalog/base_mbedtls.lmx) |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx) |

## Связанные группы

- [Сертификаты](crypto-certificate.ru.md) — `crypto\certificate`.

## Операции по назначению

| Раздел | Операций |
| --- | ---: |
| [Пароли и получение ключей](crypto--passwords.ru.md) | 191 |
| [Согласование ключей](crypto--key-exchange.ru.md) | 93 |
| [Асимметричное шифрование и ключи](crypto--public-key.ru.md) | 101 |
| [Симметричные шифры](crypto--symmetric.ru.md) | 216 |
| [Аутентифицированное шифрование](crypto--aead.ru.md) | 166 |
| [Проверка подлинности сообщений](crypto--mac.ru.md) | 99 |
| [Криптографические хеши](crypto--hashing.ru.md) | 197 |
| [Цифровые подписи](crypto--signatures.ru.md) | 137 |
| [Эллиптические кривые](crypto--elliptic-curves.ru.md) | 78 |
| [Кодирование и разбор](crypto--encoding.ru.md) | 67 |
| [Память и очистка секретов](crypto--memory.ru.md) | 54 |
| [Настройка и диагностика](crypto--configuration.ru.md) | 56 |

## Содержание

- [Энтропия и случайные значения](#purpose-randomness)
- [Хранение и параметры ключей](#purpose-keys)
- [Инкапсуляция ключей](#purpose-encapsulation)
- [Упаковка ключей](#purpose-key-wrap)
- [Многословная арифметика](#purpose-big-integers)
- [Идентификаторы защищённого сеанса](#purpose-session-identity)

<a id="purpose-randomness"></a>
## Энтропия и случайные значения

- [`crypto\mbedtls_ctr_drbg_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L517) — Вернуть CTR_DRBG в состояние сразу после начального вызова `mbedtls_ctr_drbg_init()`.
- [`crypto\mbedtls_ctr_drbg_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L518) — Инициализировать контекст CTR_DRBG для последующего вызова `mbedtls_ctr_drbg_seed()` или `mbedtls_ctr_drbg_free()`.
- [`crypto\mbedtls_ctr_drbg_random`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L519)
- [`crypto\mbedtls_ctr_drbg_random_with_add`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L520) — Обновить CTR_DRBG дополнительными данными и сгенерировать случайные данные.
- [`crypto\mbedtls_ctr_drbg_reseed`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L521) — Повторно заполнить CTR_DRBG данными из источника энтропии.
- [`crypto\mbedtls_ctr_drbg_seed`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L522)
- [`crypto\mbedtls_ctr_drbg_self_test`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L523) — Выполнить самопроверку CTR_DRBG.
- [`crypto\mbedtls_ctr_drbg_set_entropy_len`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L524) — Задать объём энтропии при каждом начальном или повторном заполнении генератора.
- [`crypto\mbedtls_ctr_drbg_set_nonce_len`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L525) — Задать объём энтропии для nonce при начальном заполнении генератора.
- [`crypto\mbedtls_ctr_drbg_set_prediction_resistance`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L526) — Включить или выключить защиту от предсказания значений генератора.
- [`crypto\mbedtls_ctr_drbg_set_reseed_interval`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L527) — Задать интервал повторного заполнения генератора энтропией.
- [`crypto\mbedtls_ctr_drbg_update`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L528) — Обновить состояние контекста CTR_DRBG.
- [`crypto\mbedtls_ctr_drbg_update_seed_file`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L530) — Прочитать и обновить файл начального значения генератора.
- [`crypto\mbedtls_ctr_drbg_write_seed_file`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L531) — Записать файл начального значения генератора.
- [`crypto\mbedtls_platform_entropy_poll`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L933) — Callback платформы для получения энтропии.
- [`crypto\mbedtls_psa_external_get_random`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L960) — Получить случайные данные от внешнего платформенного генератора.
- [`crypto\mbedtls_psa_get_random`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L961)
- [`crypto\mbedtls_psa_inject_entropy`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L963) — Записать начальное значение энтропии генератора случайных чисел в защищённое хранилище.
- [`crypto\psa_generate_random`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1411)
- [`crypto\psa_random_deplete`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1483) — Потребовать обновления начального состояния генератора PSA при следующем использовании.
- [`crypto\psa_random_reseed`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1484)
- [`crypto\psa_random_set_prediction_resistance`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1485) — Включить или выключить устойчивость генератора PSA к предсказанию.

<a id="purpose-keys"></a>
## Хранение и параметры ключей

- [`crypto\apr_crypto_get_block_key_modes`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L230) — Получить таблицу режимов ключей: имя режима сопоставлено указателю `apr_crypto_block_key_mode_t`.
- [`crypto\apr_crypto_get_block_key_types`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L231) — Получить таблицу типов ключей: имя типа сопоставлено указателю `apr_crypto_block_key_type_t`.
- [`crypto\apr_crypto_key`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L234) — Создать ключ из секрета или парольной фразы.
- [`crypto\mbedtls_key_owner_id_equal`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L718) — Сравнить два идентификатора владельцев ключей.
- [`crypto\mbedtls_oid_get_extended_key_usage`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L858) — Получить описание по OID `Extended Key Usage`.
- [`crypto\mbedtls_psa_get_stats`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L962) — Получить статистику ресурсов хранилища ключей PSA.
- [`crypto\mbedtls_psa_platform_get_builtin_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L964) — Получить расположение и номер слота встроенного ключа средствами платформы.
- [`crypto\mbedtls_psa_register_se_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L965) — Зарегистрировать ключ, уже находящийся в защищённом элементе.
- [`crypto\mbedtls_set_key_owner_id`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1013) — Задать идентификатор владельца ключа.
- [`crypto\mbedtls_svc_key_id_equal`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1240) — Сравнить два идентификатора ключей.
- [`crypto\mbedtls_svc_key_id_is_null`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1241) — Проверить, является ли идентификатор ключа нулевым.
- [`crypto\mbedtls_svc_key_id_make`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1242) — Инициализировать идентификатор ключа во время выполнения.
- [`crypto\psa_clear_key_slot_number`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1363) — Удалить атрибут номера слота из структуры атрибутов ключа.
- [`crypto\psa_close_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1364) — Закрыть дескриптор ключа.
- [`crypto\psa_copy_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1365) — Скопировать ключ.
- [`crypto\psa_destroy_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1374)
- [`crypto\psa_export_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1405) — Экспортировать ключ в двоичном формате.
- [`crypto\psa_export_public_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1406) — Экспортировать открытый ключ или открытую часть пары ключей в двоичном формате.
- [`crypto\psa_extend_key_usage_flags`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1407)
- [`crypto\psa_generate_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1408) — Создать ключ или пару ключей.
- [`crypto\psa_generate_key_custom`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1409) — Создать ключ или пару ключей с пользовательскими параметрами генерации.
- [`crypto\psa_generate_key_ext`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1410)
- [`crypto\psa_get_key_algorithm`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1412) — Получить политику использования алгоритма из атрибутов ключа.
- [`crypto\psa_get_key_attributes`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1413) — Получить атрибуты ключа.
- [`crypto\psa_get_key_bits`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1414) — Получить размер ключа из его атрибутов.
- [`crypto\psa_get_key_domain_parameters`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1415)
- [`crypto\psa_get_key_enrollment_algorithm`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1416) — Получить политику алгоритма регистрации из атрибутов ключа.
- [`crypto\psa_get_key_id`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1417) — Получить идентификатор ключа из его атрибутов.
- [`crypto\psa_get_key_lifetime`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1418) — Получить срок существования ключа из его атрибутов.
- [`crypto\psa_get_key_slot_number`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1419) — Получить номер слота, в котором хранится ключ.
- [`crypto\psa_get_key_type`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1420) — Получить тип ключа из его атрибутов.
- [`crypto\psa_get_key_usage_flags`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1421) — Получить флаги использования из атрибутов ключа.
- [`crypto\psa_import_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1431) — Импортировать ключ в двоичном формате.
- [`crypto\psa_key_attributes_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1434)
- [`crypto\psa_key_handle_is_null`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1450) — Проверить, является ли дескриптор нулевым.
- [`crypto\psa_key_id_is_builtin`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1451) — Проверить, входит ли идентификатор в диапазон встроенных ключей.
- [`crypto\psa_key_policy_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1452)
- [`crypto\psa_open_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1462) — Открыть дескриптор существующего постоянного ключа.
- [`crypto\psa_purge_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1482) — Удалить из памяти ненужные копии ключевого материала.
- [`crypto\psa_reset_key_attributes`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1488) — Вернуть структуру атрибутов ключа в начальное состояние.
- [`crypto\psa_set_key_algorithm`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1489) — Задать разрешённый для ключа алгоритм.
- [`crypto\psa_set_key_bits`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1490) — Задать размер ключа.
- [`crypto\psa_set_key_domain_parameters`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1491)
- [`crypto\psa_set_key_enrollment_algorithm`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1492) — Задать алгоритм регистрации ключа.
- [`crypto\psa_set_key_id`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1493) — Задать постоянное хранение ключа и его идентификатор.
- [`crypto\psa_set_key_lifetime`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1494) — Задать расположение постоянного ключа.
- [`crypto\psa_set_key_slot_number`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1495) — Выбрать номер слота хранения ключа.
- [`crypto\psa_set_key_type`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1496) — Задать тип ключа.
- [`crypto\psa_set_key_usage_flags`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1497) — Задать флаги использования ключа.

<a id="purpose-encapsulation"></a>
## Инкапсуляция ключей

- [`crypto\crypto_kem_ciphertextbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L447)
- [`crypto\crypto_kem_dec`](../../docs/core_catalog/catalog/base_libsodium.lmx#L448)
- [`crypto\crypto_kem_enc`](../../docs/core_catalog/catalog/base_libsodium.lmx#L449)
- [`crypto\crypto_kem_keypair`](../../docs/core_catalog/catalog/base_libsodium.lmx#L450)
- [`crypto\crypto_kem_mlkem768_ciphertextbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L451)
- [`crypto\crypto_kem_mlkem768_dec`](../../docs/core_catalog/catalog/base_libsodium.lmx#L452)
- [`crypto\crypto_kem_mlkem768_enc`](../../docs/core_catalog/catalog/base_libsodium.lmx#L453)
- [`crypto\crypto_kem_mlkem768_enc_deterministic`](../../docs/core_catalog/catalog/base_libsodium.lmx#L454)
- [`crypto\crypto_kem_mlkem768_keypair`](../../docs/core_catalog/catalog/base_libsodium.lmx#L455)
- [`crypto\crypto_kem_mlkem768_publickeybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L456)
- [`crypto\crypto_kem_mlkem768_secretkeybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L457)
- [`crypto\crypto_kem_mlkem768_seed_keypair`](../../docs/core_catalog/catalog/base_libsodium.lmx#L458)
- [`crypto\crypto_kem_mlkem768_seedbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L459)
- [`crypto\crypto_kem_mlkem768_sharedsecretbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L460)
- [`crypto\crypto_kem_primitive`](../../docs/core_catalog/catalog/base_libsodium.lmx#L461)
- [`crypto\crypto_kem_publickeybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L462)
- [`crypto\crypto_kem_secretkeybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L463)
- [`crypto\crypto_kem_seed_keypair`](../../docs/core_catalog/catalog/base_libsodium.lmx#L464)
- [`crypto\crypto_kem_seedbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L465)
- [`crypto\crypto_kem_sharedsecretbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L466)
- [`crypto\crypto_kem_xwing_ciphertextbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L467)
- [`crypto\crypto_kem_xwing_dec`](../../docs/core_catalog/catalog/base_libsodium.lmx#L468)
- [`crypto\crypto_kem_xwing_enc`](../../docs/core_catalog/catalog/base_libsodium.lmx#L469)
- [`crypto\crypto_kem_xwing_enc_deterministic`](../../docs/core_catalog/catalog/base_libsodium.lmx#L470)
- [`crypto\crypto_kem_xwing_keypair`](../../docs/core_catalog/catalog/base_libsodium.lmx#L471)
- [`crypto\crypto_kem_xwing_publickeybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L472)
- [`crypto\crypto_kem_xwing_secretkeybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L473)
- [`crypto\crypto_kem_xwing_seed_keypair`](../../docs/core_catalog/catalog/base_libsodium.lmx#L474)
- [`crypto\crypto_kem_xwing_seedbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L475)
- [`crypto\crypto_kem_xwing_sharedsecretbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L476)

<a id="purpose-key-wrap"></a>
## Упаковка ключей

- [`crypto\mbedtls_nist_kw_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L842) — Освободить и очистить контекст обёртывания ключей и вложенный контекст шифра.
- [`crypto\mbedtls_nist_kw_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L843) — Инициализировать контекст обёртывания ключей для последующего вызова `mbedtls_nist_kw_setkey()` или `mbedtls_nist_kw_free()`.
- [`crypto\mbedtls_nist_kw_self_test`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L844) — Выполнить самопроверку обёртывания ключей.
- [`crypto\mbedtls_nist_kw_setkey`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L845) — Инициализировать контекст обёртывания ключей в `ctx` и задать ключ шифрования.
- [`crypto\mbedtls_nist_kw_unwrap`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L846) — Расшифровать буфер при снятии обёртки ключа.
- [`crypto\mbedtls_nist_kw_wrap`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L847) — Зашифровать буфер при обёртывании ключа.

<a id="purpose-big-integers"></a>
## Многословная арифметика

- [`crypto\mbedtls_mpi_add_abs`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L776) — Сложить модули MPI: `X = \|A\| + \|B\|`.
- [`crypto\mbedtls_mpi_add_int`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L777) — Сложить MPI и целое число с учётом знака: `X = A + b`.
- [`crypto\mbedtls_mpi_add_mpi`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L778) — Сложить MPI с учётом знака: `X = A + B`.
- [`crypto\mbedtls_mpi_bitlen`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L779) — Получить число битов до старшего единичного бита включительно.
- [`crypto\mbedtls_mpi_cmp_abs`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L780) — Сравнить модули двух MPI.
- [`crypto\mbedtls_mpi_cmp_int`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L781) — Сравнить MPI с целым числом.
- [`crypto\mbedtls_mpi_cmp_mpi`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L782)
- [`crypto\mbedtls_mpi_copy`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L783) — Скопировать MPI.
- [`crypto\mbedtls_mpi_div_int`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L784) — Разделить MPI на целое число с остатком: `A = Q * b + R`.
- [`crypto\mbedtls_mpi_div_mpi`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L785) — Разделить одно MPI на другое с остатком: `A = Q * B + R`.
- [`crypto\mbedtls_mpi_exp_mod`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L786) — Вычислить степень по модулю: `X = A^E mod N`.
- [`crypto\mbedtls_mpi_fill_random`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L787) — Заполнить MPI заданным числом случайных байтов.
- [`crypto\mbedtls_mpi_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L788) — Освободить компоненты контекста MPI.
- [`crypto\mbedtls_mpi_gcd`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L789) — Вычислить наибольший общий делитель: `G = gcd(A,B)`.
- [`crypto\mbedtls_mpi_gen_prime`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L790) — Сгенерировать простое число.
- [`crypto\mbedtls_mpi_get_bit`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L791) — Получить указанный бит MPI.
- [`crypto\mbedtls_mpi_grow`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L792) — Увеличить MPI до заданного числа машинных слов.
- [`crypto\mbedtls_mpi_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L793) — Инициализировать контекст MPI.
- [`crypto\mbedtls_mpi_inv_mod`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L794) — Вычислить обратное по модулю: `X = A⁻¹ mod N`.
- [`crypto\mbedtls_mpi_is_prime_ext`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L795)
- [`crypto\mbedtls_mpi_lsb`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L796) — Получить число нулевых битов перед младшим единичным битом.
- [`crypto\mbedtls_mpi_lset`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L797) — Записать целое значение в MPI.
- [`crypto\mbedtls_mpi_lt_mpi_ct`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L798) — Проверить, меньше ли одно MPI другого, с постоянным временем выполнения.
- [`crypto\mbedtls_mpi_mod_int`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L799) — Вычислить остаток от деления MPI на целое число: `r = A mod b`.
- [`crypto\mbedtls_mpi_mod_mpi`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L800) — Вычислить остаток от деления MPI по модулю.
- [`crypto\mbedtls_mpi_mul_int`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L801) — Умножить MPI на беззнаковое целое число: `X = A * b`.
- [`crypto\mbedtls_mpi_mul_mpi`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L802) — Умножить два MPI: `X = A * B`.
- [`crypto\mbedtls_mpi_random`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L803) — Сгенерировать равномерное случайное число в заданном диапазоне.
- [`crypto\mbedtls_mpi_read_binary`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L804) — Прочитать MPI из беззнаковых двоичных данных в порядке big-endian.
- [`crypto\mbedtls_mpi_read_binary_le`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L805) — Прочитать `X` из беззнаковых двоичных данных в порядке little-endian.
- [`crypto\mbedtls_mpi_read_file`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L806) — Прочитать MPI из строки открытого файла.
- [`crypto\mbedtls_mpi_read_string`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L807) — Прочитать MPI из строки ASCII.
- [`crypto\mbedtls_mpi_safe_cond_swap`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L809) — Условно обменять MPI, не раскрывая, выполнилось ли условие.
- [`crypto\mbedtls_mpi_self_test`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L810)
- [`crypto\mbedtls_mpi_set_bit`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L811) — Изменить заданный бит MPI.
- [`crypto\mbedtls_mpi_shift_l`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L812) — Сдвинуть MPI влево: `X <<= count`.
- [`crypto\mbedtls_mpi_shift_r`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L813) — Сдвинуть MPI вправо: `X >>= count`.
- [`crypto\mbedtls_mpi_shrink`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L814) — Уменьшить MPI, сохранив не менее заданного числа машинных разрядов.
- [`crypto\mbedtls_mpi_size`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L815) — Получить полный размер значения MPI в байтах.
- [`crypto\mbedtls_mpi_sub_abs`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L816) — Вычесть модули MPI: `X = \|A\| - \|B\|`.
- [`crypto\mbedtls_mpi_sub_int`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L817) — Вычесть целое число из MPI с учётом знака: `X = A - b`.
- [`crypto\mbedtls_mpi_sub_mpi`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L818) — Вычесть MPI с учётом знака: `X = A - B`.
- [`crypto\mbedtls_mpi_swap`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L819) — Обменять содержимое двух MPI.
- [`crypto\mbedtls_mpi_write_binary`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L820) — Записать `X` как беззнаковые двоичные данные в порядке big-endian.
- [`crypto\mbedtls_mpi_write_binary_le`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L821) — Записать `X` как беззнаковые двоичные данные в порядке little-endian.
- [`crypto\mbedtls_mpi_write_file`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L822) — Записать MPI в открытый файл.
- [`crypto\mbedtls_mpi_write_string`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L823) — Преобразовать MPI в строку ASCII.

<a id="purpose-session-identity"></a>
## Идентификаторы защищённого сеанса

- [`crypto\char`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L368) — Получить буфер идентификатора сеанса.

[Все группы операторов](../operators.ru.md)
