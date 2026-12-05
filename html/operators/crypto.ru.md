# Криптография

Криптография — библиотеки Apache APR-util, libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md)

Группа: `crypto`.

Криптографические операции разделены по задаче: защитить содержимое, проверить подлинность, согласовать ключ или получить ключ из пароля. В каждой группе сначала выбирают алгоритм и его размеры, затем подготавливают ключи и рабочее состояние; чувствительные буферы очищают после использования.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_libsodium.lm3) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_mbedtls.lm3) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |

## Связанные группы

- [Сертификаты](crypto-certificate.ru.md) — `crypto\certificate`.

## Операции по назначению

| Раздел | Операций |
| --- | ---: |
| [Пароли и получение ключей](crypto--passwords.ru.md) | 191 |
| [Согласование ключей](crypto--key-exchange.ru.md) | 93 |
| [Асимметричное шифрование и ключи](crypto--public-key.ru.md) | 101 |
| [Симметричные шифры](crypto--symmetric.ru.md) | 223 |
| [Аутентифицированное шифрование](crypto--aead.ru.md) | 166 |
| [Проверка подлинности сообщений](crypto--mac.ru.md) | 99 |
| [Криптографические хеши](crypto--hashing.ru.md) | 195 |
| [Цифровые подписи](crypto--signatures.ru.md) | 143 |
| [Эллиптические кривые](crypto--elliptic-curves.ru.md) | 74 |
| [Кодирование и разбор](crypto--encoding.ru.md) | 67 |
| [Память и очистка секретов](crypto--memory.ru.md) | 47 |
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

Источник энтропии подготавливает генератор, который выдаёт случайные байты или значения нужного диапазона.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

- `crypto\mbedtls_ctr_drbg_free` — Вернуть CTR_DRBG в состояние сразу после начального вызова `mbedtls_ctr_drbg_init()`.

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

- `crypto\mbedtls_ctr_drbg_init` — Инициализировать контекст CTR_DRBG для последующего вызова `mbedtls_ctr_drbg_seed()` или `mbedtls_ctr_drbg_free()`.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

- `crypto\mbedtls_ctr_drbg_random`
- `crypto\mbedtls_ctr_drbg_random_with_add` — Обновить CTR_DRBG дополнительными данными и сгенерировать случайные данные.
- `crypto\mbedtls_ctr_drbg_reseed` — Повторно заполнить CTR_DRBG данными из источника энтропии.
- `crypto\mbedtls_ctr_drbg_seed`
- `crypto\mbedtls_ctr_drbg_self_test` — Выполнить самопроверку CTR_DRBG.
- `crypto\mbedtls_ctr_drbg_update` — Обновить состояние контекста CTR_DRBG.
- `crypto\mbedtls_ctr_drbg_update_seed_file` — Прочитать и обновить файл начального значения генератора.
- `crypto\mbedtls_ctr_drbg_write_seed_file` — Записать файл начального значения генератора.
- `crypto\mbedtls_platform_entropy_poll` — Callback платформы для получения энтропии.
- `crypto\mbedtls_psa_inject_entropy` — Записать начальное значение энтропии генератора случайных чисел в защищённое хранилище.
- `crypto\psa_generate_random`
- `crypto\psa_random_deplete` — Потребовать обновления начального состояния генератора PSA при следующем использовании.
- `crypto\psa_random_reseed`

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

- `crypto\mbedtls_ctr_drbg_set_entropy_len` — Задать объём энтропии при каждом начальном или повторном заполнении генератора.
- `crypto\mbedtls_ctr_drbg_set_nonce_len` — Задать объём энтропии для nonce при начальном заполнении генератора.
- `crypto\mbedtls_ctr_drbg_set_prediction_resistance` — Включить или выключить защиту от предсказания значений генератора.
- `crypto\mbedtls_ctr_drbg_set_reseed_interval` — Задать интервал повторного заполнения генератора энтропией.
- `crypto\psa_random_set_prediction_resistance` — Включить или выключить устойчивость генератора PSA к предсказанию.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `crypto\mbedtls_psa_external_get_random` — Получить случайные данные от внешнего платформенного генератора.
- `crypto\mbedtls_psa_get_random`

<a id="purpose-keys"></a>
## Хранение и параметры ключей

Атрибуты ключа задают алгоритм, размер, разрешённые применения и время жизни; импорт и экспорт работают с его представлением.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `crypto\apr_crypto_get_block_key_modes` — Получить таблицу режимов ключей: имя режима сопоставлено указателю `apr_crypto_block_key_mode_t`.
- `crypto\apr_crypto_get_block_key_types` — Получить таблицу типов ключей: имя типа сопоставлено указателю `apr_crypto_block_key_type_t`.
- `crypto\mbedtls_oid_get_extended_key_usage` — Получить описание по OID `Extended Key Usage`.
- `crypto\mbedtls_psa_get_stats` — Получить статистику ресурсов хранилища ключей PSA.
- `crypto\mbedtls_psa_platform_get_builtin_key` — Получить расположение и номер слота встроенного ключа средствами платформы.
- `crypto\mbedtls_svc_key_id_is_null` — Проверить, является ли идентификатор ключа нулевым.
- `crypto\psa_get_key_algorithm` — Получить политику использования алгоритма из атрибутов ключа.
- `crypto\psa_get_key_attributes` — Получить атрибуты ключа.
- `crypto\psa_get_key_bits` — Получить размер ключа из его атрибутов.
- `crypto\psa_get_key_domain_parameters`
- `crypto\psa_get_key_enrollment_algorithm` — Получить политику алгоритма регистрации из атрибутов ключа.
- `crypto\psa_get_key_id` — Получить идентификатор ключа из его атрибутов.
- `crypto\psa_get_key_lifetime` — Получить срок существования ключа из его атрибутов.
- `crypto\psa_get_key_slot_number` — Получить номер слота, в котором хранится ключ.
- `crypto\psa_get_key_type` — Получить тип ключа из его атрибутов.
- `crypto\psa_get_key_usage_flags` — Получить флаги использования из атрибутов ключа.
- `crypto\psa_key_handle_is_null` — Проверить, является ли дескриптор нулевым.
- `crypto\psa_key_id_is_builtin` — Проверить, входит ли идентификатор в диапазон встроенных ключей.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

- `crypto\apr_crypto_key` — Создать ключ из секрета или парольной фразы.
- `crypto\mbedtls_key_owner_id_equal` — Сравнить два идентификатора владельцев ключей.
- `crypto\mbedtls_psa_register_se_key` — Зарегистрировать ключ, уже находящийся в защищённом элементе.
- `crypto\mbedtls_svc_key_id_equal` — Сравнить два идентификатора ключей.
- `crypto\mbedtls_svc_key_id_make` — Инициализировать идентификатор ключа во время выполнения.
- `crypto\psa_clear_key_slot_number` — Удалить атрибут номера слота из структуры атрибутов ключа.
- `crypto\psa_copy_key` — Скопировать ключ.
- `crypto\psa_export_key` — Экспортировать ключ в двоичном формате.
- `crypto\psa_export_public_key` — Экспортировать открытый ключ или открытую часть пары ключей в двоичном формате.
- `crypto\psa_extend_key_usage_flags`
- `crypto\psa_generate_key` — Создать ключ или пару ключей.
- `crypto\psa_generate_key_custom` — Создать ключ или пару ключей с пользовательскими параметрами генерации.
- `crypto\psa_generate_key_ext`
- `crypto\psa_import_key` — Импортировать ключ в двоичном формате.
- `crypto\psa_open_key` — Открыть дескриптор существующего постоянного ключа.
- `crypto\psa_purge_key` — Удалить из памяти ненужные копии ключевого материала.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

- `crypto\mbedtls_set_key_owner_id` — Задать идентификатор владельца ключа.
- `crypto\psa_set_key_algorithm` — Задать разрешённый для ключа алгоритм.
- `crypto\psa_set_key_bits` — Задать размер ключа.
- `crypto\psa_set_key_domain_parameters`
- `crypto\psa_set_key_enrollment_algorithm` — Задать алгоритм регистрации ключа.
- `crypto\psa_set_key_id` — Задать постоянное хранение ключа и его идентификатор.
- `crypto\psa_set_key_lifetime` — Задать расположение постоянного ключа.
- `crypto\psa_set_key_slot_number` — Выбрать номер слота хранения ключа.
- `crypto\psa_set_key_type` — Задать тип ключа.
- `crypto\psa_set_key_usage_flags` — Задать флаги использования ключа.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

- `crypto\psa_close_key` — Закрыть дескриптор ключа.
- `crypto\psa_destroy_key`

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

- `crypto\psa_key_attributes_init`
- `crypto\psa_key_policy_init`
- `crypto\psa_reset_key_attributes` — Вернуть структуру атрибутов ключа в начальное состояние.

<a id="purpose-encapsulation"></a>
## Инкапсуляция ключей

Encapsulation получает общий секрет и передаваемое сообщение; decapsulation восстанавливает секрет по этому сообщению и закрытому ключу.

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

- `crypto\crypto_kem_ciphertextbytes`
- `crypto\crypto_kem_dec`
- `crypto\crypto_kem_enc`
- `crypto\crypto_kem_keypair`
- `crypto\crypto_kem_mlkem768_ciphertextbytes`
- `crypto\crypto_kem_mlkem768_dec`
- `crypto\crypto_kem_mlkem768_enc`
- `crypto\crypto_kem_mlkem768_enc_deterministic`
- `crypto\crypto_kem_mlkem768_keypair`
- `crypto\crypto_kem_mlkem768_publickeybytes`
- `crypto\crypto_kem_mlkem768_secretkeybytes`
- `crypto\crypto_kem_mlkem768_seed_keypair`
- `crypto\crypto_kem_mlkem768_seedbytes`
- `crypto\crypto_kem_mlkem768_sharedsecretbytes`
- `crypto\crypto_kem_primitive`
- `crypto\crypto_kem_publickeybytes`
- `crypto\crypto_kem_secretkeybytes`
- `crypto\crypto_kem_seed_keypair`
- `crypto\crypto_kem_seedbytes`
- `crypto\crypto_kem_sharedsecretbytes`
- `crypto\crypto_kem_xwing_ciphertextbytes`
- `crypto\crypto_kem_xwing_dec`
- `crypto\crypto_kem_xwing_enc`
- `crypto\crypto_kem_xwing_enc_deterministic`
- `crypto\crypto_kem_xwing_keypair`
- `crypto\crypto_kem_xwing_publickeybytes`
- `crypto\crypto_kem_xwing_secretkeybytes`
- `crypto\crypto_kem_xwing_seed_keypair`
- `crypto\crypto_kem_xwing_seedbytes`
- `crypto\crypto_kem_xwing_sharedsecretbytes`

<a id="purpose-key-wrap"></a>
## Упаковка ключей

Key wrapping защищает материал ключа для хранения или передачи под другим ключом.

- `crypto\mbedtls_nist_kw_free` — Освободить и очистить контекст обёртывания ключей и вложенный контекст шифра.
- `crypto\mbedtls_nist_kw_init` — Инициализировать контекст обёртывания ключей для последующего вызова `mbedtls_nist_kw_setkey()` или `mbedtls_nist_kw_free()`.
- `crypto\mbedtls_nist_kw_self_test` — Выполнить самопроверку обёртывания ключей.
- `crypto\mbedtls_nist_kw_setkey` — Инициализировать контекст обёртывания ключей в `ctx` и задать ключ шифрования.
- `crypto\mbedtls_nist_kw_unwrap` — Расшифровать буфер при снятии обёртки ключа.
- `crypto\mbedtls_nist_kw_wrap` — Зашифровать буфер при обёртывании ключа.

<a id="purpose-big-integers"></a>
## Многословная арифметика

Большие числа хранятся несколькими машинными словами; функции выполняют арифметику, сравнение и преобразование представления.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

- `crypto\mbedtls_mpi_add_abs` — Сложить модули MPI: `X = \|A\| + \|B\|`.
- `crypto\mbedtls_mpi_add_int` — Сложить MPI и целое число с учётом знака: `X = A + b`.
- `crypto\mbedtls_mpi_add_mpi` — Сложить MPI с учётом знака: `X = A + B`.
- `crypto\mbedtls_mpi_bitlen` — Получить число битов до старшего единичного бита включительно.
- `crypto\mbedtls_mpi_cmp_abs` — Сравнить модули двух MPI.
- `crypto\mbedtls_mpi_cmp_int` — Сравнить MPI с целым числом.
- `crypto\mbedtls_mpi_cmp_mpi`
- `crypto\mbedtls_mpi_copy` — Скопировать MPI.
- `crypto\mbedtls_mpi_div_int` — Разделить MPI на целое число с остатком: `A = Q * b + R`.
- `crypto\mbedtls_mpi_div_mpi` — Разделить одно MPI на другое с остатком: `A = Q * B + R`.
- `crypto\mbedtls_mpi_exp_mod` — Вычислить степень по модулю: `X = A^E mod N`.
- `crypto\mbedtls_mpi_fill_random` — Заполнить MPI заданным числом случайных байтов.
- `crypto\mbedtls_mpi_gcd` — Вычислить наибольший общий делитель: `G = gcd(A,B)`.
- `crypto\mbedtls_mpi_gen_prime` — Сгенерировать простое число.
- `crypto\mbedtls_mpi_grow` — Увеличить MPI до заданного числа машинных слов.
- `crypto\mbedtls_mpi_inv_mod` — Вычислить обратное по модулю: `X = A⁻¹ mod N`.
- `crypto\mbedtls_mpi_lsb` — Получить число нулевых битов перед младшим единичным битом.
- `crypto\mbedtls_mpi_lt_mpi_ct` — Проверить, меньше ли одно MPI другого, с постоянным временем выполнения.
- `crypto\mbedtls_mpi_mod_int` — Вычислить остаток от деления MPI на целое число: `r = A mod b`.
- `crypto\mbedtls_mpi_mod_mpi` — Вычислить остаток от деления MPI по модулю.
- `crypto\mbedtls_mpi_mul_int` — Умножить MPI на беззнаковое целое число: `X = A * b`.
- `crypto\mbedtls_mpi_mul_mpi` — Умножить два MPI: `X = A * B`.
- `crypto\mbedtls_mpi_random` — Сгенерировать равномерное случайное число в заданном диапазоне.
- `crypto\mbedtls_mpi_read_binary` — Прочитать MPI из беззнаковых двоичных данных в порядке big-endian.
- `crypto\mbedtls_mpi_read_binary_le` — Прочитать `X` из беззнаковых двоичных данных в порядке little-endian.
- `crypto\mbedtls_mpi_read_file` — Прочитать MPI из строки открытого файла.
- `crypto\mbedtls_mpi_read_string` — Прочитать MPI из строки ASCII.
- `crypto\mbedtls_mpi_safe_cond_swap` — Условно обменять MPI, не раскрывая, выполнилось ли условие.
- `crypto\mbedtls_mpi_self_test`
- `crypto\mbedtls_mpi_shift_l` — Сдвинуть MPI влево: `X <<= count`.
- `crypto\mbedtls_mpi_shift_r` — Сдвинуть MPI вправо: `X >>= count`.
- `crypto\mbedtls_mpi_shrink` — Уменьшить MPI, сохранив не менее заданного числа машинных разрядов.
- `crypto\mbedtls_mpi_sub_abs` — Вычесть модули MPI: `X = \|A\| - \|B\|`.
- `crypto\mbedtls_mpi_sub_int` — Вычесть целое число из MPI с учётом знака: `X = A - b`.
- `crypto\mbedtls_mpi_sub_mpi` — Вычесть MPI с учётом знака: `X = A - B`.
- `crypto\mbedtls_mpi_swap` — Обменять содержимое двух MPI.
- `crypto\mbedtls_mpi_write_binary` — Записать `X` как беззнаковые двоичные данные в порядке big-endian.
- `crypto\mbedtls_mpi_write_binary_le` — Записать `X` как беззнаковые двоичные данные в порядке little-endian.
- `crypto\mbedtls_mpi_write_file` — Записать MPI в открытый файл.
- `crypto\mbedtls_mpi_write_string` — Преобразовать MPI в строку ASCII.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

- `crypto\mbedtls_mpi_free` — Освободить компоненты контекста MPI.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `crypto\mbedtls_mpi_get_bit` — Получить указанный бит MPI.
- `crypto\mbedtls_mpi_is_prime_ext`
- `crypto\mbedtls_mpi_size` — Получить полный размер значения MPI в байтах.

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

- `crypto\mbedtls_mpi_init` — Инициализировать контекст MPI.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

- `crypto\mbedtls_mpi_lset` — Записать целое значение в MPI.
- `crypto\mbedtls_mpi_set_bit` — Изменить заданный бит MPI.

<a id="purpose-session-identity"></a>
## Идентификаторы защищённого сеанса

Эти операции связывают идентификаторы и параметры с конкретным защищённым обменом.

- `crypto\char` — Получить буфер идентификатора сеанса.

[Все группы операторов](../operators.ru.md)
