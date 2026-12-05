# Криптография

Криптография — библиотеки Apache APR-util, libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

`ctx` — CTR-DRBG context, который free очищает и освобождает.

- [`crypto\mbedtls_ctr_drbg_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11482) — Вернуть CTR_DRBG в состояние сразу после начального вызова `mbedtls_ctr_drbg_init()`.

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

`ctx` — выделенное место под CTR-DRBG context; init подготавливает его к последующему seed.

- [`crypto\mbedtls_ctr_drbg_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11494) — Инициализировать контекст CTR_DRBG для последующего вызова `mbedtls_ctr_drbg_seed()` или `mbedtls_ctr_drbg_free()`.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `p_rng`, `f_entropy`, `p_entropy` | CTR-DRBG хранит состояние в `ctx`; entropy callback вызывается с `p_entropy`. Random использует этот context как `p_rng`. |
| `output`, `output_len`, `output_size`, `olen` | Выходной буфер принимает случайные байты. Длина/ёмкость задаётся в байтах; `olen` принимает фактически полученное количество. |
| `additional`, `add_len`, `custom`, `len`, `seed`, `seed_size`, `perso`, `perso_size`, `data` | Дополнительные данные, `seed` и данные персонализации передаются отдельными буферами и длинами в байтах. |
| `path`, `verbose` | `path` выбирает файл `seed`; `verbose` включает вывод результатов самопроверки. |

- [`crypto\mbedtls_ctr_drbg_random`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11506)
- [`crypto\mbedtls_ctr_drbg_random_with_add`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11520) — Обновить CTR_DRBG дополнительными данными и сгенерировать случайные данные.
- [`crypto\mbedtls_ctr_drbg_reseed`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11536) — Повторно заполнить CTR_DRBG данными из источника энтропии.
- [`crypto\mbedtls_ctr_drbg_seed`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11550)
- [`crypto\mbedtls_ctr_drbg_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9194) — Выполнить самопроверку CTR_DRBG.
- [`crypto\mbedtls_ctr_drbg_update`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11618) — Обновить состояние контекста CTR_DRBG.
- [`crypto\mbedtls_ctr_drbg_update_seed_file`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11632) — Прочитать и обновить файл начального значения генератора.
- [`crypto\mbedtls_ctr_drbg_write_seed_file`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11645) — Записать файл начального значения генератора.
- [`crypto\mbedtls_platform_entropy_poll`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16758) — Callback платформы для получения энтропии.
- [`crypto\mbedtls_psa_inject_entropy`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17109) — Записать начальное значение энтропии генератора случайных чисел в защищённое хранилище.
- [`crypto\psa_generate_random`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22138)
- [`crypto\psa_random_deplete`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23092) — Потребовать обновления начального состояния генератора PSA при следующем использовании.
- [`crypto\psa_random_reseed`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23103)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `len` | Context выбирает CTR-DRBG; `len` задаёт длину entropy или nonce в байтах для соответствующего setter. |
| `resistance`, `enabled`, `interval` | Prediction `resistance` включает reseed перед генерацией; `interval` задаёт число запросов между автоматическими reseed. |

- [`crypto\mbedtls_ctr_drbg_set_entropy_len`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11566) — Задать объём энтропии при каждом начальном или повторном заполнении генератора.
- [`crypto\mbedtls_ctr_drbg_set_nonce_len`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11579) — Задать объём энтропии для nonce при начальном заполнении генератора.
- [`crypto\mbedtls_ctr_drbg_set_prediction_resistance`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11592) — Включить или выключить защиту от предсказания значений генератора.
- [`crypto\mbedtls_ctr_drbg_set_reseed_interval`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11605) — Задать интервал повторного заполнения генератора энтропией.
- [`crypto\psa_random_set_prediction_resistance`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23116) — Включить или выключить устойчивость генератора PSA к предсказанию.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `context`, `p_rng` | Состояние источника случайных байтов, требуемое соответствующим callback-интерфейсом PSA/Mbed TLS. |
| `output`, `output_size`, `output_length` | Буфер для случайных байтов, его ёмкость и выходной указатель фактически записанной длины. |

- [`crypto\mbedtls_psa_external_get_random`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17068) — Получить случайные данные от внешнего платформенного генератора.
- [`crypto\mbedtls_psa_get_random`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17083)

<a id="purpose-keys"></a>
## Хранение и параметры ключей

Атрибуты ключа задают алгоритм, размер, разрешённые применения и время жизни; импорт и экспорт работают с его представлением.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `attributes`, `key`, `key_id`, `handle` | `attributes` хранит метаданные ключа; ID ключа/`handle` выбирает ключ, чьи свойства запрашиваются. |
| `data`, `data_size`, `data_length`, `lifetime`, `slot_number` | Выходы получают параметры группы или сведения о хранилище ключа. `data_size` — ёмкость в байтах, `data_length` — записанная длина. |
| `f`, `modes`, `types`, `oid`, `desc`, `stats` | APR crypto context `f` определяет доступные `modes`/`types`; `oid` преобразуется в описание `desc`. `stats` принимает статистику PSA. |

- [`crypto\apr_crypto_get_block_key_modes`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3919) — Получить таблицу режимов ключей: имя режима сопоставлено указателю `apr_crypto_block_key_mode_t`.
- [`crypto\apr_crypto_get_block_key_types`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3932) — Получить таблицу типов ключей: имя типа сопоставлено указателю `apr_crypto_block_key_type_t`.
- [`crypto\mbedtls_oid_get_extended_key_usage`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15706) — Получить описание по OID `Extended Key Usage`.
- [`crypto\mbedtls_psa_get_stats`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17097) — Получить статистику ресурсов хранилища ключей PSA.
- [`crypto\mbedtls_psa_platform_get_builtin_key`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17122) — Получить расположение и номер слота встроенного ключа средствами платформы.
- [`crypto\mbedtls_svc_key_id_is_null`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20296) — Проверить, является ли идентификатор ключа нулевым.
- [`crypto\psa_get_key_algorithm`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22151) — Получить политику использования алгоритма из атрибутов ключа.
- [`crypto\psa_get_key_attributes`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22163) — Получить атрибуты ключа.
- [`crypto\psa_get_key_bits`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22176) — Получить размер ключа из его атрибутов.
- [`crypto\psa_get_key_domain_parameters`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22188)
- [`crypto\psa_get_key_enrollment_algorithm`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22203) — Получить политику алгоритма регистрации из атрибутов ключа.
- [`crypto\psa_get_key_id`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22215) — Получить идентификатор ключа из его атрибутов.
- [`crypto\psa_get_key_lifetime`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22227) — Получить срок существования ключа из его атрибутов.
- [`crypto\psa_get_key_slot_number`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22239) — Получить номер слота, в котором хранится ключ.
- [`crypto\psa_get_key_type`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22252) — Получить тип ключа из его атрибутов.
- [`crypto\psa_get_key_usage_flags`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22264) — Получить флаги использования из атрибутов ключа.
- [`crypto\psa_key_handle_is_null`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22659) — Проверить, является ли дескриптор нулевым.
- [`crypto\psa_key_id_is_builtin`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22671) — Проверить, входит ли идентификатор в диапазон встроенных ключей.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `attributes`, `key`, `key_id`, `source_key`, `target_key`, `handle` | `attributes` задаёт новый или импортируемый ключ. `source_key` — исходный ID; `target_key`/`key`/`handle` принимает созданный ID там, где параметр является выходным указателем. |
| `data`, `data_size`, `data_length` | Import читает байты ключа; export заполняет буфер с `data_size` байтов и сообщает `data_length`. |
| `custom`, `custom_data`, `custom_data_length`, `params`, `params_data_length` | Дополнительные параметры generation передаются в формате выбранного алгоритма с отдельной длиной в байтах. |
| `id1`, `id2`, `unused`, `usage_flags` | ID сравниваются как идентификаторы ключа/владельца; `usage_flags` задаёт разрешённые операции. |
| APR: `key`, `rec`, `f`, `p` | `rec` описывает создаваемый ключ, `f` выбирает crypto context, `p` — pool; `key` принимает объект APR `key`. |

- [`crypto\apr_crypto_key`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3973) — Создать ключ из секрета или парольной фразы.
- [`crypto\mbedtls_key_owner_id_equal`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14097) — Сравнить два идентификатора владельцев ключей.
- [`crypto\mbedtls_psa_register_se_key`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17136) — Зарегистрировать ключ, уже находящийся в защищённом элементе.
- [`crypto\mbedtls_svc_key_id_equal`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20283) — Сравнить два идентификатора ключей.
- [`crypto\mbedtls_svc_key_id_make`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20308) — Инициализировать идентификатор ключа во время выполнения.
- [`crypto\psa_clear_key_slot_number`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21894) — Удалить атрибут номера слота из структуры атрибутов ключа.
- [`crypto\psa_copy_key`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21918) — Скопировать ключ.
- [`crypto\psa_export_key`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22052) — Экспортировать ключ в двоичном формате.
- [`crypto\psa_export_public_key`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22067) — Экспортировать открытый ключ или открытую часть пары ключей в двоичном формате.
- [`crypto\psa_extend_key_usage_flags`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22082)
- [`crypto\psa_generate_key`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22094) — Создать ключ или пару ключей.
- [`crypto\psa_generate_key_custom`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22107) — Создать ключ или пару ключей с пользовательскими параметрами генерации.
- [`crypto\psa_generate_key_ext`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22123)
- [`crypto\psa_import_key`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22401) — Импортировать ключ в двоичном формате.
- [`crypto\psa_open_key`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22823) — Открыть дескриптор существующего постоянного ключа.
- [`crypto\psa_purge_key`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23080) — Удалить из памяти ненужные копии ключевого материала.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `attributes`, `key`, `owner` | Объект `attributes` получает свойства PSA `key`; `owner` задаёт владельца service ID ключа. |
| `alg`, `alg2`, `bits`, `type`, `usage_flags` | Алгоритмы, разрядность ключа в битах, тип и разрешённые операции задаются соответствующими PSA constants. |
| `lifetime`, `slot_number`, `data`, `data_length` | `lifetime`/slot выбирают хранилище; параметры группы передаются буфером с длиной в байтах. |

- [`crypto\mbedtls_set_key_owner_id`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17773) — Задать идентификатор владельца ключа.
- [`crypto\psa_set_key_algorithm`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23171) — Задать разрешённый для ключа алгоритм.
- [`crypto\psa_set_key_bits`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23184) — Задать размер ключа.
- [`crypto\psa_set_key_domain_parameters`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23197)
- [`crypto\psa_set_key_enrollment_algorithm`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23212) — Задать алгоритм регистрации ключа.
- [`crypto\psa_set_key_id`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23225) — Задать постоянное хранение ключа и его идентификатор.
- [`crypto\psa_set_key_lifetime`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23238) — Задать расположение постоянного ключа.
- [`crypto\psa_set_key_slot_number`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23251) — Выбрать номер слота хранения ключа.
- [`crypto\psa_set_key_type`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23264) — Задать тип ключа.
- [`crypto\psa_set_key_usage_flags`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23277) — Задать флаги использования ключа.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`handle` закрывается через `psa_close_key`; `key` уничтожается через `psa_destroy_key`. Это разные операции над `handle` и самим ключом.

- [`crypto\psa_close_key`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21906) — Закрыть дескриптор ключа.
- [`crypto\psa_destroy_key`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22040)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

Init-функции не принимают аргументов и возвращают пустое значение `attributes`/policy. `attributes` в reset — изменяемый объект, чьи свойства сбрасываются.

- [`crypto\psa_key_attributes_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22439)
- [`crypto\psa_key_policy_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22683)
- [`crypto\psa_reset_key_attributes`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23159) — Вернуть структуру атрибутов ключа в начальное состояние.

<a id="purpose-encapsulation"></a>
## Инкапсуляция ключей

Encapsulation получает общий секрет и передаваемое сообщение; decapsulation восстанавливает секрет по этому сообщению и закрытому ключу.

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `pk`, `sk` | Keypair записывает открытый/секретный ключ; encapsulate читает `pk`, decapsulate читает `sk`. |
| `ct`, `ss` | Encapsulate записывает ciphertext `ct` и общий секрет `ss`; decapsulate читает `ct` и восстанавливает `ss`. |
| `seed` | `seed` задаёт детерминированное создание пары или encapsulation; его размер зависит от выбранного варианта и операции. |
| publickeybytes / secretkeybytes / ciphertextbytes / sharedsecretbytes / seedbytes | Эти запросы вызываются без аргументов и возвращают число байтов для своего семейства. |

- [`crypto\crypto_kem_ciphertextbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4634)
- [`crypto\crypto_kem_dec`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8661)
- [`crypto\crypto_kem_enc`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8675)
- [`crypto\crypto_kem_keypair`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8689)
- [`crypto\crypto_kem_mlkem768_ciphertextbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4640)
- [`crypto\crypto_kem_mlkem768_dec`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8702)
- [`crypto\crypto_kem_mlkem768_enc`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8716)
- [`crypto\crypto_kem_mlkem768_enc_deterministic`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8730)
- [`crypto\crypto_kem_mlkem768_keypair`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8745)
- [`crypto\crypto_kem_mlkem768_publickeybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4646)
- [`crypto\crypto_kem_mlkem768_secretkeybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4652)
- [`crypto\crypto_kem_mlkem768_seed_keypair`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8758)
- [`crypto\crypto_kem_mlkem768_seedbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4658)
- [`crypto\crypto_kem_mlkem768_sharedsecretbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4664)
- [`crypto\crypto_kem_primitive`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8772)
- [`crypto\crypto_kem_publickeybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4670)
- [`crypto\crypto_kem_secretkeybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4676)
- [`crypto\crypto_kem_seed_keypair`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8783)
- [`crypto\crypto_kem_seedbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4682)
- [`crypto\crypto_kem_sharedsecretbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4688)
- [`crypto\crypto_kem_xwing_ciphertextbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4694)
- [`crypto\crypto_kem_xwing_dec`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8797)
- [`crypto\crypto_kem_xwing_enc`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8811)
- [`crypto\crypto_kem_xwing_enc_deterministic`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8825)
- [`crypto\crypto_kem_xwing_keypair`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8840)
- [`crypto\crypto_kem_xwing_publickeybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4700)
- [`crypto\crypto_kem_xwing_secretkeybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4706)
- [`crypto\crypto_kem_xwing_seed_keypair`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8853)
- [`crypto\crypto_kem_xwing_seedbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4712)
- [`crypto\crypto_kem_xwing_sharedsecretbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4718)

<a id="purpose-key-wrap"></a>
## Упаковка ключей

Key wrapping защищает материал ключа для хранения или передачи под другим ключом.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `cipher`, `key`, `keybits`, `is_wrap` | NIST-KW context подготавливается ключом упаковки; `keybits` — биты, `is_wrap` выбирает подготовку для wrap или unwrap. |
| `mode`, `input`, `in_len` | `mode` выбирает KW либо KWP; `input` содержит упаковываемые или распаковываемые байты, `in_len` — их число. |
| `output`, `out_size`, `out_len` | Выходной буфер имеет `out_size` байтов; `out_len` принимает длину полученного ключевого материала или упаковки. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto\mbedtls_nist_kw_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15551) — Освободить и очистить контекст обёртывания ключей и вложенный контекст шифра.
- [`crypto\mbedtls_nist_kw_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15563) — Инициализировать контекст обёртывания ключей для последующего вызова `mbedtls_nist_kw_setkey()` или `mbedtls_nist_kw_free()`.
- [`crypto\mbedtls_nist_kw_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9330) — Выполнить самопроверку обёртывания ключей.
- [`crypto\mbedtls_nist_kw_setkey`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15575) — Инициализировать контекст обёртывания ключей в `ctx` и задать ключ шифрования.
- [`crypto\mbedtls_nist_kw_unwrap`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15591) — Расшифровать буфер при снятии обёртки ключа.
- [`crypto\mbedtls_nist_kw_wrap`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15609) — Зашифровать буфер при обёртывании ключа.

<a id="purpose-big-integers"></a>
## Многословная арифметика

Большие числа хранятся несколькими машинными словами; функции выполняют арифметику, сравнение и преобразование представления.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `X`, `A`, `B`, `Y`, `b`, `z`, `G`, `min` | MPI-объекты и целочисленные операнды. `X`/`G` принимает результат соответствующей арифметической операции; copy использует отдельные `X` и `Y`. |
| `Q`, `R`, `E`, `N`, `prec_RR` | Div записывает частное `Q` и остаток R; exp_mod получает показатель `E`, модуль `N` и необязательный кеш `prec_RR`. |
| `buf`, `buflen`, `olen`, `s`, `radix`, `fin` | Двоичное представление передаётся байтами; string/file использует `radix` 2…16. `olen` принимает требуемую/записанную длину строкового результата. |
| `size`, `nblimbs`, `nbits`, `f_rng`, `p_rng`, `flags` | `size` для binary/random — байты, `nbits` — биты, `nblimbs` — число внутренних limbs. Генерация передаёт RNG вместе с состоянием. |
| `swap`, `r`, `ret`, `verbose` | `swap` управляет conditional `swap`; r/`ret` принимает результат отдельных проверок, `verbose` включает вывод результатов самопроверки. |
| `count`, `p`, `fout` | `count` — число битов сдвига MPI. В `write_file` строка `p` задаёт префикс, `fout` — поток вывода; при `fout = NULL` используется стандартный вывод. |

- [`crypto\mbedtls_mpi_add_abs`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14715) — Сложить модули MPI: `X = \|A\| + \|B\|`.
- [`crypto\mbedtls_mpi_add_int`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14729) — Сложить MPI и целое число с учётом знака: `X = A + b`.
- [`crypto\mbedtls_mpi_add_mpi`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14743) — Сложить MPI с учётом знака: `X = A + B`.
- [`crypto\mbedtls_mpi_bitlen`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14757) — Получить число битов до старшего единичного бита включительно.
- [`crypto\mbedtls_mpi_cmp_abs`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14769) — Сравнить модули двух MPI.
- [`crypto\mbedtls_mpi_cmp_int`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14782) — Сравнить MPI с целым числом.
- [`crypto\mbedtls_mpi_cmp_mpi`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14795)
- [`crypto\mbedtls_mpi_copy`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14808) — Скопировать MPI.
- [`crypto\mbedtls_mpi_div_int`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14821) — Разделить MPI на целое число с остатком: `A = Q * b + R`.
- [`crypto\mbedtls_mpi_div_mpi`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14836) — Разделить одно MPI на другое с остатком: `A = Q * B + R`.
- [`crypto\mbedtls_mpi_exp_mod`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14851) — Вычислить степень по модулю: `X = A^E mod N`.
- [`crypto\mbedtls_mpi_fill_random`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14867) — Заполнить MPI заданным числом случайных байтов.
- [`crypto\mbedtls_mpi_gcd`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14894) — Вычислить наибольший общий делитель: `G = gcd(A,B)`.
- [`crypto\mbedtls_mpi_gen_prime`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14908) — Сгенерировать простое число.
- [`crypto\mbedtls_mpi_grow`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14937) — Увеличить MPI до заданного числа машинных слов.
- [`crypto\mbedtls_mpi_inv_mod`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14962) — Вычислить обратное по модулю: `X = A⁻¹ mod N`.
- [`crypto\mbedtls_mpi_lsb`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14991) — Получить число нулевых битов перед младшим единичным битом.
- [`crypto\mbedtls_mpi_lt_mpi_ct`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15016) — Проверить, меньше ли одно MPI другого, с постоянным временем выполнения.
- [`crypto\mbedtls_mpi_mod_int`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15030) — Вычислить остаток от деления MPI на целое число: `r = A mod b`.
- [`crypto\mbedtls_mpi_mod_mpi`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15044) — Вычислить остаток от деления MPI по модулю.
- [`crypto\mbedtls_mpi_mul_int`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15058) — Умножить MPI на беззнаковое целое число: `X = A * b`.
- [`crypto\mbedtls_mpi_mul_mpi`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15072) — Умножить два MPI: `X = A * B`.
- [`crypto\mbedtls_mpi_random`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15086) — Сгенерировать равномерное случайное число в заданном диапазоне.
- [`crypto\mbedtls_mpi_read_binary`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15102) — Прочитать MPI из беззнаковых двоичных данных в порядке big-endian.
- [`crypto\mbedtls_mpi_read_binary_le`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15116) — Прочитать `X` из беззнаковых двоичных данных в порядке little-endian.
- [`crypto\mbedtls_mpi_read_file`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15130) — Прочитать MPI из строки открытого файла.
- [`crypto\mbedtls_mpi_read_string`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15144) — Прочитать MPI из строки ASCII.
- [`crypto\mbedtls_mpi_safe_cond_swap`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15172) — Условно обменять MPI, не раскрывая, выполнилось ли условие.
- [`crypto\mbedtls_mpi_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9322)
- [`crypto\mbedtls_mpi_shift_l`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15200) — Сдвинуть MPI влево: `X <<= count`.
- [`crypto\mbedtls_mpi_shift_r`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15213) — Сдвинуть MPI вправо: `X >>= count`.
- [`crypto\mbedtls_mpi_shrink`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15226) — Уменьшить MPI, сохранив не менее заданного числа машинных разрядов.
- [`crypto\mbedtls_mpi_sub_abs`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15251) — Вычесть модули MPI: `X = \|A\| - \|B\|`.
- [`crypto\mbedtls_mpi_sub_int`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15265) — Вычесть целое число из MPI с учётом знака: `X = A - b`.
- [`crypto\mbedtls_mpi_sub_mpi`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15279) — Вычесть MPI с учётом знака: `X = A - B`.
- [`crypto\mbedtls_mpi_swap`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15293) — Обменять содержимое двух MPI.
- [`crypto\mbedtls_mpi_write_binary`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15306) — Записать `X` как беззнаковые двоичные данные в порядке big-endian.
- [`crypto\mbedtls_mpi_write_binary_le`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15320) — Записать `X` как беззнаковые двоичные данные в порядке little-endian.
- [`crypto\mbedtls_mpi_write_file`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15334) — Записать MPI в открытый файл.
- [`crypto\mbedtls_mpi_write_string`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15349) — Преобразовать MPI в строку ASCII.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`X` — MPI-объект, память которого освобождается `mbedtls_mpi_free`.

- [`crypto\mbedtls_mpi_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14882) — Освободить компоненты контекста MPI.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `X`, `pos` | `X` — проверяемое целое; get_bit возвращает бит с номером `pos`, size — размер двоичного представления в байтах. |
| `rounds`, `f_rng`, `p_rng` | Проверка простоты использует заданное число раундов и RNG с его состоянием. |

- [`crypto\mbedtls_mpi_get_bit`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14924) — Получить указанный бит MPI.
- [`crypto\mbedtls_mpi_is_prime_ext`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14976)
- [`crypto\mbedtls_mpi_size`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15239) — Получить полный размер значения MPI в байтах.

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

`X` — выделенное место под MPI-объект; init подготавливает пустое целое.

- [`crypto\mbedtls_mpi_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14950) — Инициализировать контекст MPI.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `X`, `z` | Lset записывает целочисленное значение `z` в MPI `X`. |
| `pos`, `val` | `set_bit` задаёт бит `X` с номером `pos`; `val` равен 0 или 1. |

- [`crypto\mbedtls_mpi_lset`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15003) — Записать целое значение в MPI.
- [`crypto\mbedtls_mpi_set_bit`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15186) — Изменить заданный бит MPI.

<a id="purpose-session-identity"></a>
## Идентификаторы защищённого сеанса

Эти операции связывают идентификаторы и параметры с конкретным защищённым обменом.

`session` — mbedtls_ssl_session, из которого запрашивается буфер `session` ID.

- [`crypto\char`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9436) — Получить буфер идентификатора сеанса.

[Все группы операторов](../operators.ru.md)
