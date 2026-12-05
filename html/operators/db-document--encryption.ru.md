# Шифрование и управление ключами

Шифрование и управление ключами — библиотека MongoDB C Driver.

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\document`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| MongoDB C Driver | [Справка](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L1008) | Построение BSON-документов и клиентский API MongoDB. |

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

- [`db\document\mongoc_auto_encryption_opts_set_key_expiration`](../../docs/core_catalog/bindings/db.lm2#L18706)
- [`db\document\mongoc_auto_encryption_opts_set_keyvault_client`](../../docs/core_catalog/bindings/db.lm2#L18707)
- [`db\document\mongoc_auto_encryption_opts_set_keyvault_client_pool`](../../docs/core_catalog/bindings/db.lm2#L18708)
- [`db\document\mongoc_auto_encryption_opts_set_keyvault_namespace`](../../docs/core_catalog/bindings/db.lm2#L18709)
- [`db\document\mongoc_auto_encryption_opts_set_kms_providers`](../../docs/core_catalog/bindings/db.lm2#L18711)
- [`db\document\mongoc_client_encryption_add_key_alt_name`](../../docs/core_catalog/bindings/db.lm2#L18825)
- [`db\document\mongoc_client_encryption_create_datakey`](../../docs/core_catalog/bindings/db.lm2#L18826)
- [`db\document\mongoc_client_encryption_datakey_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L18828)
- [`db\document\mongoc_client_encryption_datakey_opts_new`](../../docs/core_catalog/bindings/db.lm2#L18829)
- [`db\document\mongoc_client_encryption_datakey_opts_set_keyaltnames`](../../docs/core_catalog/bindings/db.lm2#L18830)
- [`db\document\mongoc_client_encryption_datakey_opts_set_keymaterial`](../../docs/core_catalog/bindings/db.lm2#L18831)
- [`db\document\mongoc_client_encryption_datakey_opts_set_masterkey`](../../docs/core_catalog/bindings/db.lm2#L18832)
- [`db\document\mongoc_client_encryption_delete_key`](../../docs/core_catalog/bindings/db.lm2#L18834)
- [`db\document\mongoc_client_encryption_encrypt_opts_set_keyaltname`](../../docs/core_catalog/bindings/db.lm2#L18842)
- [`db\document\mongoc_client_encryption_encrypt_opts_set_keyid`](../../docs/core_catalog/bindings/db.lm2#L18843)
- [`db\document\mongoc_client_encryption_get_key`](../../docs/core_catalog/bindings/db.lm2#L18896)
- [`db\document\mongoc_client_encryption_get_key_by_alt_name`](../../docs/core_catalog/bindings/db.lm2#L18897)
- [`db\document\mongoc_client_encryption_get_keys`](../../docs/core_catalog/bindings/db.lm2#L18898)
- [`db\document\mongoc_client_encryption_opts_set_key_expiration`](../../docs/core_catalog/bindings/db.lm2#L18902)
- [`db\document\mongoc_client_encryption_opts_set_keyvault_client`](../../docs/core_catalog/bindings/db.lm2#L18903)
- [`db\document\mongoc_client_encryption_opts_set_keyvault_namespace`](../../docs/core_catalog/bindings/db.lm2#L18904)
- [`db\document\mongoc_client_encryption_opts_set_kms_providers`](../../docs/core_catalog/bindings/db.lm2#L18906)
- [`db\document\mongoc_client_encryption_remove_key_alt_name`](../../docs/core_catalog/bindings/db.lm2#L18908)
- [`db\document\mongoc_client_encryption_rewrap_many_datakey`](../../docs/core_catalog/bindings/db.lm2#L18909)
- [`db\document\mongoc_client_encryption_rewrap_many_datakey_result_destroy`](../../docs/core_catalog/bindings/db.lm2#L18910)
- [`db\document\mongoc_client_encryption_rewrap_many_datakey_result_get_bulk_write_result`](../../docs/core_catalog/bindings/db.lm2#L18911)
- [`db\document\mongoc_client_encryption_rewrap_many_datakey_result_new`](../../docs/core_catalog/bindings/db.lm2#L18912)

### Автоматическое шифрование полей

| Аргументы | Назначение и использование |
| --- | --- |
| `client`, `pool`, `database`, `enc` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `opts` | Параметры запроса удостоверений, токен и его срок действия. Audience/resource выбирает сервис, для которого запрашивается токен. |
| `kms_provider` | Идентификатор/альтернативные имена ключа и настройки KMS. Массив имён сопровождается числом элементов; keyvault_client обращается к хранилищу ключей. |
| `schema_map`, `encrypted_fields_map`, `tls_opts`, `extra`, `in_options`, `opt_out_options`, `bypass_auto_encryption`, `bypass_query_analysis` | Схемы защищаемых полей, параметры TLS и дополнительные настройки. bypass-флаги выбирают участие автоматического шифрования и анализа запросов. |

- [`db\document\mongoc_auto_encryption_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L18700)
- [`db\document\mongoc_auto_encryption_opts_new`](../../docs/core_catalog/bindings/db.lm2#L18701)
- [`db\document\mongoc_auto_encryption_opts_set_bypass_auto_encryption`](../../docs/core_catalog/bindings/db.lm2#L18702)
- [`db\document\mongoc_auto_encryption_opts_set_bypass_query_analysis`](../../docs/core_catalog/bindings/db.lm2#L18703)
- [`db\document\mongoc_auto_encryption_opts_set_encrypted_fields_map`](../../docs/core_catalog/bindings/db.lm2#L18704)
- [`db\document\mongoc_auto_encryption_opts_set_extra`](../../docs/core_catalog/bindings/db.lm2#L18705)
- [`db\document\mongoc_auto_encryption_opts_set_schema_map`](../../docs/core_catalog/bindings/db.lm2#L18712)
- [`db\document\mongoc_auto_encryption_opts_set_tls_opts`](../../docs/core_catalog/bindings/db.lm2#L18713)
- [`db\document\mongoc_client_enable_auto_encryption`](../../docs/core_catalog/bindings/db.lm2#L18824)
- [`db\document\mongoc_client_encryption_create_encrypted_collection`](../../docs/core_catalog/bindings/db.lm2#L18827)
- [`db\document\mongoc_client_pool_enable_auto_encryption`](../../docs/core_catalog/bindings/db.lm2#L18934)

### Явное шифрование и расшифровка

| Аргументы | Назначение и использование |
| --- | --- |
| `client_encryption` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `opts` | Параметры запроса удостоверений, токен и его срок действия. Audience/resource выбирает сервис, для которого запрашивается токен. |
| `value`, `ciphertext`, `expr`, `expr_out`, `algorithm`, `query_type`, `contention_factor` | Открытое значение, шифротекст или выражение запроса. Выбранные algorithm/query_type задают способ шифрования; expr_out принимает преобразованное выражение. |
| `range_opts`, `str_min_query_length`, `str_max_query_length`, `case_sensitive`, `diacritic_sensitive`, `str_max_length`, `text_opts`, `string_opts` | Параметры диапазона или поиска по строке: границы, точность, разреженность и допустимые длины. Флаги регистра и диакритики задают сравнение строк. |

- [`db\document\mongoc_client_encryption_decrypt`](../../docs/core_catalog/bindings/db.lm2#L18833)
- [`db\document\mongoc_client_encryption_encrypt`](../../docs/core_catalog/bindings/db.lm2#L18836)
- [`db\document\mongoc_client_encryption_encrypt_expression`](../../docs/core_catalog/bindings/db.lm2#L18837)
- [`db\document\mongoc_client_encryption_encrypt_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L18838)
- [`db\document\mongoc_client_encryption_encrypt_opts_new`](../../docs/core_catalog/bindings/db.lm2#L18839)
- [`db\document\mongoc_client_encryption_encrypt_opts_set_algorithm`](../../docs/core_catalog/bindings/db.lm2#L18840)
- [`db\document\mongoc_client_encryption_encrypt_opts_set_contention_factor`](../../docs/core_catalog/bindings/db.lm2#L18841)
- [`db\document\mongoc_client_encryption_encrypt_opts_set_query_type`](../../docs/core_catalog/bindings/db.lm2#L18844)
- [`db\document\mongoc_client_encryption_encrypt_opts_set_range_opts`](../../docs/core_catalog/bindings/db.lm2#L18845)
- [`db\document\mongoc_client_encryption_encrypt_opts_set_string_opts`](../../docs/core_catalog/bindings/db.lm2#L18846)
- [`db\document\mongoc_client_encryption_encrypt_opts_set_text_opts`](../../docs/core_catalog/bindings/db.lm2#L18847)
- [`db\document\mongoc_client_encryption_encrypt_range_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L18848)
- [`db\document\mongoc_client_encryption_encrypt_range_opts_new`](../../docs/core_catalog/bindings/db.lm2#L18849)
- [`db\document\mongoc_client_encryption_encrypt_range_opts_set_max`](../../docs/core_catalog/bindings/db.lm2#L18850)
- [`db\document\mongoc_client_encryption_encrypt_range_opts_set_min`](../../docs/core_catalog/bindings/db.lm2#L18851)
- [`db\document\mongoc_client_encryption_encrypt_range_opts_set_precision`](../../docs/core_catalog/bindings/db.lm2#L18852)
- [`db\document\mongoc_client_encryption_encrypt_range_opts_set_sparsity`](../../docs/core_catalog/bindings/db.lm2#L18853)
- [`db\document\mongoc_client_encryption_encrypt_range_opts_set_trim_factor`](../../docs/core_catalog/bindings/db.lm2#L18854)
- [`db\document\mongoc_client_encryption_encrypt_string_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L18855)
- [`db\document\mongoc_client_encryption_encrypt_string_opts_new`](../../docs/core_catalog/bindings/db.lm2#L18856)
- [`db\document\mongoc_client_encryption_encrypt_string_opts_set_case_sensitive`](../../docs/core_catalog/bindings/db.lm2#L18857)
- [`db\document\mongoc_client_encryption_encrypt_string_opts_set_diacritic_sensitive`](../../docs/core_catalog/bindings/db.lm2#L18858)
- [`db\document\mongoc_client_encryption_encrypt_string_opts_set_prefix`](../../docs/core_catalog/bindings/db.lm2#L18859)
- [`db\document\mongoc_client_encryption_encrypt_string_opts_set_substring`](../../docs/core_catalog/bindings/db.lm2#L18860)
- [`db\document\mongoc_client_encryption_encrypt_string_opts_set_suffix`](../../docs/core_catalog/bindings/db.lm2#L18861)
- [`db\document\mongoc_client_encryption_encrypt_string_prefix_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L18862)
- [`db\document\mongoc_client_encryption_encrypt_string_prefix_opts_new`](../../docs/core_catalog/bindings/db.lm2#L18863)
- [`db\document\mongoc_client_encryption_encrypt_string_prefix_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/db.lm2#L18864)
- [`db\document\mongoc_client_encryption_encrypt_string_prefix_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/db.lm2#L18865)
- [`db\document\mongoc_client_encryption_encrypt_string_substring_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L18866)
- [`db\document\mongoc_client_encryption_encrypt_string_substring_opts_new`](../../docs/core_catalog/bindings/db.lm2#L18867)
- [`db\document\mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_length`](../../docs/core_catalog/bindings/db.lm2#L18868)
- [`db\document\mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/db.lm2#L18869)
- [`db\document\mongoc_client_encryption_encrypt_string_substring_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/db.lm2#L18870)
- [`db\document\mongoc_client_encryption_encrypt_string_suffix_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L18871)
- [`db\document\mongoc_client_encryption_encrypt_string_suffix_opts_new`](../../docs/core_catalog/bindings/db.lm2#L18872)
- [`db\document\mongoc_client_encryption_encrypt_string_suffix_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/db.lm2#L18873)
- [`db\document\mongoc_client_encryption_encrypt_string_suffix_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/db.lm2#L18874)
- [`db\document\mongoc_client_encryption_encrypt_text_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L18875)
- [`db\document\mongoc_client_encryption_encrypt_text_opts_new`](../../docs/core_catalog/bindings/db.lm2#L18876)
- [`db\document\mongoc_client_encryption_encrypt_text_opts_set_case_sensitive`](../../docs/core_catalog/bindings/db.lm2#L18877)
- [`db\document\mongoc_client_encryption_encrypt_text_opts_set_diacritic_sensitive`](../../docs/core_catalog/bindings/db.lm2#L18878)
- [`db\document\mongoc_client_encryption_encrypt_text_opts_set_prefix`](../../docs/core_catalog/bindings/db.lm2#L18879)
- [`db\document\mongoc_client_encryption_encrypt_text_opts_set_substring`](../../docs/core_catalog/bindings/db.lm2#L18880)
- [`db\document\mongoc_client_encryption_encrypt_text_opts_set_suffix`](../../docs/core_catalog/bindings/db.lm2#L18881)
- [`db\document\mongoc_client_encryption_encrypt_text_prefix_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L18882)
- [`db\document\mongoc_client_encryption_encrypt_text_prefix_opts_new`](../../docs/core_catalog/bindings/db.lm2#L18883)
- [`db\document\mongoc_client_encryption_encrypt_text_prefix_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/db.lm2#L18884)
- [`db\document\mongoc_client_encryption_encrypt_text_prefix_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/db.lm2#L18885)
- [`db\document\mongoc_client_encryption_encrypt_text_substring_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L18886)
- [`db\document\mongoc_client_encryption_encrypt_text_substring_opts_new`](../../docs/core_catalog/bindings/db.lm2#L18887)
- [`db\document\mongoc_client_encryption_encrypt_text_substring_opts_set_str_max_length`](../../docs/core_catalog/bindings/db.lm2#L18888)
- [`db\document\mongoc_client_encryption_encrypt_text_substring_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/db.lm2#L18889)
- [`db\document\mongoc_client_encryption_encrypt_text_substring_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/db.lm2#L18890)
- [`db\document\mongoc_client_encryption_encrypt_text_suffix_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L18891)
- [`db\document\mongoc_client_encryption_encrypt_text_suffix_opts_new`](../../docs/core_catalog/bindings/db.lm2#L18892)
- [`db\document\mongoc_client_encryption_encrypt_text_suffix_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/db.lm2#L18893)
- [`db\document\mongoc_client_encryption_encrypt_text_suffix_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/db.lm2#L18894)

### Контекст и параметры шифрования

| Аргументы | Назначение и использование |
| --- | --- |
| `client`, `client_encryption`, `enc` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `opts` | Параметры запроса удостоверений, токен и его срок действия. Audience/resource выбирает сервис, для которого запрашивается токен. |
| `tls_opts` | Схемы защищаемых полей, параметры TLS и дополнительные настройки. bypass-флаги выбирают участие автоматического шифрования и анализа запросов. |

- [`db\document\mongoc_client_encryption_destroy`](../../docs/core_catalog/bindings/db.lm2#L18835)
- [`db\document\mongoc_client_encryption_get_crypt_shared_version`](../../docs/core_catalog/bindings/db.lm2#L18895)
- [`db\document\mongoc_client_encryption_new`](../../docs/core_catalog/bindings/db.lm2#L18899)
- [`db\document\mongoc_client_encryption_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L18900)
- [`db\document\mongoc_client_encryption_opts_new`](../../docs/core_catalog/bindings/db.lm2#L18901)
- [`db\document\mongoc_client_encryption_opts_set_tls_opts`](../../docs/core_catalog/bindings/db.lm2#L18907)
- [`db\document\mongoc_client_get_crypt_shared_version`](../../docs/core_catalog/bindings/db.lm2#L18916)

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)
