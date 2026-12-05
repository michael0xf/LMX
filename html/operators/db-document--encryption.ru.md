# Шифрование и управление ключами

Шифрование и управление ключами — библиотека MongoDB C Driver.

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\document`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| MongoDB C Driver | [Справка](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3) | Построение BSON-документов и клиентский API MongoDB. |

<a id="purpose-encryption"></a>
## Шифрование и управление ключами

Для шифрования на стороне клиента задают хранилище ключей, поставщиков KMS и правила обработки полей. Автоматическое шифрование подключают к клиенту; явное выполняют через отдельный объект шифрования.

### Ключи и хранилище ключей

| Аргументы | Назначение и использование |
| --- | --- |
| `client_encryption`, `coll`, `db`, `client`, `pool` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error`, `result`, `reply` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `opts`, `expiration` | Параметры запроса удостоверений, токен и его срок действия. Audience/resource выбирает сервис, для которого запрашивается токен. |
| `keyid`, `keyaltname`, `key_doc`, `kms_providers`, `keyaltnames`, `keyaltnames_count`, `masterkey`, `master_key` | Идентификатор/альтернативные имена ключа и настройки KMS. Массив имён сопровождается числом элементов; keyvault_client обращается к хранилищу ключей. |

- [`db\document\mongoc_auto_encryption_opts_set_key_expiration`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18478)
- [`db\document\mongoc_auto_encryption_opts_set_keyvault_client`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18491)
- [`db\document\mongoc_auto_encryption_opts_set_keyvault_client_pool`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18504)
- [`db\document\mongoc_auto_encryption_opts_set_keyvault_namespace`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18517)
- [`db\document\mongoc_auto_encryption_opts_set_kms_providers`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18545)
- [`db\document\mongoc_client_encryption_add_key_alt_name`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20036)
- [`db\document\mongoc_client_encryption_create_datakey`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20052)
- [`db\document\mongoc_client_encryption_datakey_opts_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20087)
- [`db\document\mongoc_client_encryption_datakey_opts_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20099)
- [`db\document\mongoc_client_encryption_datakey_opts_set_keyaltnames`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20110)
- [`db\document\mongoc_client_encryption_datakey_opts_set_keymaterial`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20124)
- [`db\document\mongoc_client_encryption_datakey_opts_set_masterkey`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20138)
- [`db\document\mongoc_client_encryption_delete_key`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20166)
- [`db\document\mongoc_client_encryption_encrypt_opts_set_keyaltname`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20274)
- [`db\document\mongoc_client_encryption_encrypt_opts_set_keyid`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20287)
- [`db\document\mongoc_client_encryption_get_key`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20948)
- [`db\document\mongoc_client_encryption_get_key_by_alt_name`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20963)
- [`db\document\mongoc_client_encryption_get_keys`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20978)
- [`db\document\mongoc_client_encryption_opts_set_key_expiration`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21027)
- [`db\document\mongoc_client_encryption_opts_set_keyvault_client`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21040)
- [`db\document\mongoc_client_encryption_opts_set_keyvault_namespace`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21053)
- [`db\document\mongoc_client_encryption_opts_set_kms_providers`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21081)
- [`db\document\mongoc_client_encryption_remove_key_alt_name`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21107)
- [`db\document\mongoc_client_encryption_rewrap_many_datakey`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21123)
- [`db\document\mongoc_client_encryption_rewrap_many_datakey_result_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21140)
- [`db\document\mongoc_client_encryption_rewrap_many_datakey_result_get_bulk_write_result`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21152)
- [`db\document\mongoc_client_encryption_rewrap_many_datakey_result_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21164)

### Автоматическое шифрование полей

| Аргументы | Назначение и использование |
| --- | --- |
| `client`, `pool`, `database`, `enc` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `opts` | Параметры запроса удостоверений, токен и его срок действия. Audience/resource выбирает сервис, для которого запрашивается токен. |
| `kms_provider` | Идентификатор/альтернативные имена ключа и настройки KMS. Массив имён сопровождается числом элементов; keyvault_client обращается к хранилищу ключей. |
| `schema_map`, `encrypted_fields_map`, `tls_opts`, `extra`, `in_options`, `opt_out_options`, `bypass_auto_encryption`, `bypass_query_analysis` | Схемы защищаемых полей, параметры TLS и дополнительные настройки. bypass-флаги выбирают участие автоматического шифрования и анализа запросов. |

- [`db\document\mongoc_auto_encryption_opts_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18403)
- [`db\document\mongoc_auto_encryption_opts_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18415)
- [`db\document\mongoc_auto_encryption_opts_set_bypass_auto_encryption`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18426)
- [`db\document\mongoc_auto_encryption_opts_set_bypass_query_analysis`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18439)
- [`db\document\mongoc_auto_encryption_opts_set_encrypted_fields_map`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18452)
- [`db\document\mongoc_auto_encryption_opts_set_extra`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18465)
- [`db\document\mongoc_auto_encryption_opts_set_schema_map`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18558)
- [`db\document\mongoc_auto_encryption_opts_set_tls_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18571)
- [`db\document\mongoc_client_enable_auto_encryption`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20022)
- [`db\document\mongoc_client_encryption_create_encrypted_collection`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20068)
- [`db\document\mongoc_client_pool_enable_auto_encryption`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21447)

### Явное шифрование и расшифровка

| Аргументы | Назначение и использование |
| --- | --- |
| `client_encryption` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `opts` | Параметры запроса удостоверений, токен и его срок действия. Audience/resource выбирает сервис, для которого запрашивается токен. |
| `value`, `ciphertext`, `expr`, `expr_out`, `algorithm`, `query_type`, `contention_factor` | Открытое значение, шифротекст или выражение запроса. Выбранные algorithm/query_type задают способ шифрования; expr_out принимает преобразованное выражение. |
| `range_opts`, `str_min_query_length`, `str_max_query_length`, `case_sensitive`, `diacritic_sensitive`, `str_max_length`, `text_opts`, `string_opts` | Параметры диапазона или поиска по строке: границы, точность, разреженность и допустимые длины. Флаги регистра и диакритики задают сравнение строк. |

- [`db\document\mongoc_client_encryption_decrypt`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20151)
- [`db\document\mongoc_client_encryption_encrypt`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20193)
- [`db\document\mongoc_client_encryption_encrypt_expression`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20209)
- [`db\document\mongoc_client_encryption_encrypt_opts_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20225)
- [`db\document\mongoc_client_encryption_encrypt_opts_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20237)
- [`db\document\mongoc_client_encryption_encrypt_opts_set_algorithm`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20248)
- [`db\document\mongoc_client_encryption_encrypt_opts_set_contention_factor`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20261)
- [`db\document\mongoc_client_encryption_encrypt_opts_set_query_type`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20300)
- [`db\document\mongoc_client_encryption_encrypt_opts_set_range_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20313)
- [`db\document\mongoc_client_encryption_encrypt_opts_set_string_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20326)
- [`db\document\mongoc_client_encryption_encrypt_opts_set_text_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20339)
- [`db\document\mongoc_client_encryption_encrypt_range_opts_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20352)
- [`db\document\mongoc_client_encryption_encrypt_range_opts_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20364)
- [`db\document\mongoc_client_encryption_encrypt_range_opts_set_max`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20375)
- [`db\document\mongoc_client_encryption_encrypt_range_opts_set_min`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20388)
- [`db\document\mongoc_client_encryption_encrypt_range_opts_set_precision`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20401)
- [`db\document\mongoc_client_encryption_encrypt_range_opts_set_sparsity`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20414)
- [`db\document\mongoc_client_encryption_encrypt_range_opts_set_trim_factor`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20427)
- [`db\document\mongoc_client_encryption_encrypt_string_opts_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20440)
- [`db\document\mongoc_client_encryption_encrypt_string_opts_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20452)
- [`db\document\mongoc_client_encryption_encrypt_string_opts_set_case_sensitive`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20463)
- [`db\document\mongoc_client_encryption_encrypt_string_opts_set_diacritic_sensitive`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20476)
- [`db\document\mongoc_client_encryption_encrypt_string_opts_set_prefix`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20489)
- [`db\document\mongoc_client_encryption_encrypt_string_opts_set_substring`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20502)
- [`db\document\mongoc_client_encryption_encrypt_string_opts_set_suffix`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20515)
- [`db\document\mongoc_client_encryption_encrypt_string_prefix_opts_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20528)
- [`db\document\mongoc_client_encryption_encrypt_string_prefix_opts_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20540)
- [`db\document\mongoc_client_encryption_encrypt_string_prefix_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20551)
- [`db\document\mongoc_client_encryption_encrypt_string_prefix_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20564)
- [`db\document\mongoc_client_encryption_encrypt_string_substring_opts_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20577)
- [`db\document\mongoc_client_encryption_encrypt_string_substring_opts_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20589)
- [`db\document\mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_length`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20600)
- [`db\document\mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20613)
- [`db\document\mongoc_client_encryption_encrypt_string_substring_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20626)
- [`db\document\mongoc_client_encryption_encrypt_string_suffix_opts_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20639)
- [`db\document\mongoc_client_encryption_encrypt_string_suffix_opts_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20651)
- [`db\document\mongoc_client_encryption_encrypt_string_suffix_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20662)
- [`db\document\mongoc_client_encryption_encrypt_string_suffix_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20675)
- [`db\document\mongoc_client_encryption_encrypt_text_opts_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20688)
- [`db\document\mongoc_client_encryption_encrypt_text_opts_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20700)
- [`db\document\mongoc_client_encryption_encrypt_text_opts_set_case_sensitive`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20711)
- [`db\document\mongoc_client_encryption_encrypt_text_opts_set_diacritic_sensitive`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20724)
- [`db\document\mongoc_client_encryption_encrypt_text_opts_set_prefix`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20737)
- [`db\document\mongoc_client_encryption_encrypt_text_opts_set_substring`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20750)
- [`db\document\mongoc_client_encryption_encrypt_text_opts_set_suffix`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20763)
- [`db\document\mongoc_client_encryption_encrypt_text_prefix_opts_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20776)
- [`db\document\mongoc_client_encryption_encrypt_text_prefix_opts_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20788)
- [`db\document\mongoc_client_encryption_encrypt_text_prefix_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20799)
- [`db\document\mongoc_client_encryption_encrypt_text_prefix_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20812)
- [`db\document\mongoc_client_encryption_encrypt_text_substring_opts_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20825)
- [`db\document\mongoc_client_encryption_encrypt_text_substring_opts_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20837)
- [`db\document\mongoc_client_encryption_encrypt_text_substring_opts_set_str_max_length`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20848)
- [`db\document\mongoc_client_encryption_encrypt_text_substring_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20861)
- [`db\document\mongoc_client_encryption_encrypt_text_substring_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20874)
- [`db\document\mongoc_client_encryption_encrypt_text_suffix_opts_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20887)
- [`db\document\mongoc_client_encryption_encrypt_text_suffix_opts_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20899)
- [`db\document\mongoc_client_encryption_encrypt_text_suffix_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20910)
- [`db\document\mongoc_client_encryption_encrypt_text_suffix_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20923)

### Контекст и параметры шифрования

| Аргументы | Назначение и использование |
| --- | --- |
| `client`, `client_encryption`, `enc` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `opts` | Параметры запроса удостоверений, токен и его срок действия. Audience/resource выбирает сервис, для которого запрашивается токен. |
| `tls_opts` | Схемы защищаемых полей, параметры TLS и дополнительные настройки. bypass-флаги выбирают участие автоматического шифрования и анализа запросов. |

- [`db\document\mongoc_client_encryption_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20181)
- [`db\document\mongoc_client_encryption_get_crypt_shared_version`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20936)
- [`db\document\mongoc_client_encryption_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20991)
- [`db\document\mongoc_client_encryption_opts_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21004)
- [`db\document\mongoc_client_encryption_opts_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21016)
- [`db\document\mongoc_client_encryption_opts_set_tls_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21094)
- [`db\document\mongoc_client_get_crypt_shared_version`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21215)

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)
