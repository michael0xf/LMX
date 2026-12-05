# Шифрование и управление ключами

Шифрование и управление ключами — библиотека MongoDB C Driver.

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)

Группа: `db\document`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| MongoDB C Driver | [Справка](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3) | Построение BSON-документов и клиентский API MongoDB. |

<a id="purpose-encryption"></a>
## Шифрование и управление ключами

Для шифрования на стороне клиента задают хранилище ключей, поставщиков KMS и правила обработки полей. Автоматическое шифрование подключают к клиенту; явное выполняют через отдельный объект шифрования.

### Ключи и хранилище ключей

- `db\document\mongoc_auto_encryption_opts_set_key_expiration`
- `db\document\mongoc_auto_encryption_opts_set_keyvault_client`
- `db\document\mongoc_auto_encryption_opts_set_keyvault_client_pool`
- `db\document\mongoc_auto_encryption_opts_set_keyvault_namespace`
- `db\document\mongoc_auto_encryption_opts_set_kms_providers`
- `db\document\mongoc_client_encryption_add_key_alt_name`
- `db\document\mongoc_client_encryption_create_datakey`
- `db\document\mongoc_client_encryption_datakey_opts_destroy`
- `db\document\mongoc_client_encryption_datakey_opts_new`
- `db\document\mongoc_client_encryption_datakey_opts_set_keyaltnames`
- `db\document\mongoc_client_encryption_datakey_opts_set_keymaterial`
- `db\document\mongoc_client_encryption_datakey_opts_set_masterkey`
- `db\document\mongoc_client_encryption_delete_key`
- `db\document\mongoc_client_encryption_encrypt_opts_set_keyaltname`
- `db\document\mongoc_client_encryption_encrypt_opts_set_keyid`
- `db\document\mongoc_client_encryption_get_key`
- `db\document\mongoc_client_encryption_get_key_by_alt_name`
- `db\document\mongoc_client_encryption_get_keys`
- `db\document\mongoc_client_encryption_opts_set_key_expiration`
- `db\document\mongoc_client_encryption_opts_set_keyvault_client`
- `db\document\mongoc_client_encryption_opts_set_keyvault_namespace`
- `db\document\mongoc_client_encryption_opts_set_kms_providers`
- `db\document\mongoc_client_encryption_remove_key_alt_name`
- `db\document\mongoc_client_encryption_rewrap_many_datakey`
- `db\document\mongoc_client_encryption_rewrap_many_datakey_result_destroy`
- `db\document\mongoc_client_encryption_rewrap_many_datakey_result_get_bulk_write_result`
- `db\document\mongoc_client_encryption_rewrap_many_datakey_result_new`

### Автоматическое шифрование полей

- `db\document\mongoc_auto_encryption_opts_destroy`
- `db\document\mongoc_auto_encryption_opts_new`
- `db\document\mongoc_auto_encryption_opts_set_bypass_auto_encryption`
- `db\document\mongoc_auto_encryption_opts_set_bypass_query_analysis`
- `db\document\mongoc_auto_encryption_opts_set_encrypted_fields_map`
- `db\document\mongoc_auto_encryption_opts_set_extra`
- `db\document\mongoc_auto_encryption_opts_set_schema_map`
- `db\document\mongoc_auto_encryption_opts_set_tls_opts`
- `db\document\mongoc_client_enable_auto_encryption`
- `db\document\mongoc_client_encryption_create_encrypted_collection`
- `db\document\mongoc_client_pool_enable_auto_encryption`

### Явное шифрование и расшифровка

- `db\document\mongoc_client_encryption_decrypt`
- `db\document\mongoc_client_encryption_encrypt`
- `db\document\mongoc_client_encryption_encrypt_expression`
- `db\document\mongoc_client_encryption_encrypt_opts_destroy`
- `db\document\mongoc_client_encryption_encrypt_opts_new`
- `db\document\mongoc_client_encryption_encrypt_opts_set_algorithm`
- `db\document\mongoc_client_encryption_encrypt_opts_set_contention_factor`
- `db\document\mongoc_client_encryption_encrypt_opts_set_query_type`
- `db\document\mongoc_client_encryption_encrypt_opts_set_range_opts`
- `db\document\mongoc_client_encryption_encrypt_opts_set_string_opts`
- `db\document\mongoc_client_encryption_encrypt_opts_set_text_opts`
- `db\document\mongoc_client_encryption_encrypt_range_opts_destroy`
- `db\document\mongoc_client_encryption_encrypt_range_opts_new`
- `db\document\mongoc_client_encryption_encrypt_range_opts_set_max`
- `db\document\mongoc_client_encryption_encrypt_range_opts_set_min`
- `db\document\mongoc_client_encryption_encrypt_range_opts_set_precision`
- `db\document\mongoc_client_encryption_encrypt_range_opts_set_sparsity`
- `db\document\mongoc_client_encryption_encrypt_range_opts_set_trim_factor`
- `db\document\mongoc_client_encryption_encrypt_string_opts_destroy`
- `db\document\mongoc_client_encryption_encrypt_string_opts_new`
- `db\document\mongoc_client_encryption_encrypt_string_opts_set_case_sensitive`
- `db\document\mongoc_client_encryption_encrypt_string_opts_set_diacritic_sensitive`
- `db\document\mongoc_client_encryption_encrypt_string_opts_set_prefix`
- `db\document\mongoc_client_encryption_encrypt_string_opts_set_substring`
- `db\document\mongoc_client_encryption_encrypt_string_opts_set_suffix`
- `db\document\mongoc_client_encryption_encrypt_string_prefix_opts_destroy`
- `db\document\mongoc_client_encryption_encrypt_string_prefix_opts_new`
- `db\document\mongoc_client_encryption_encrypt_string_prefix_opts_set_str_max_query_length`
- `db\document\mongoc_client_encryption_encrypt_string_prefix_opts_set_str_min_query_length`
- `db\document\mongoc_client_encryption_encrypt_string_substring_opts_destroy`
- `db\document\mongoc_client_encryption_encrypt_string_substring_opts_new`
- `db\document\mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_length`
- `db\document\mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_query_length`
- `db\document\mongoc_client_encryption_encrypt_string_substring_opts_set_str_min_query_length`
- `db\document\mongoc_client_encryption_encrypt_string_suffix_opts_destroy`
- `db\document\mongoc_client_encryption_encrypt_string_suffix_opts_new`
- `db\document\mongoc_client_encryption_encrypt_string_suffix_opts_set_str_max_query_length`
- `db\document\mongoc_client_encryption_encrypt_string_suffix_opts_set_str_min_query_length`
- `db\document\mongoc_client_encryption_encrypt_text_opts_destroy`
- `db\document\mongoc_client_encryption_encrypt_text_opts_new`
- `db\document\mongoc_client_encryption_encrypt_text_opts_set_case_sensitive`
- `db\document\mongoc_client_encryption_encrypt_text_opts_set_diacritic_sensitive`
- `db\document\mongoc_client_encryption_encrypt_text_opts_set_prefix`
- `db\document\mongoc_client_encryption_encrypt_text_opts_set_substring`
- `db\document\mongoc_client_encryption_encrypt_text_opts_set_suffix`
- `db\document\mongoc_client_encryption_encrypt_text_prefix_opts_destroy`
- `db\document\mongoc_client_encryption_encrypt_text_prefix_opts_new`
- `db\document\mongoc_client_encryption_encrypt_text_prefix_opts_set_str_max_query_length`
- `db\document\mongoc_client_encryption_encrypt_text_prefix_opts_set_str_min_query_length`
- `db\document\mongoc_client_encryption_encrypt_text_substring_opts_destroy`
- `db\document\mongoc_client_encryption_encrypt_text_substring_opts_new`
- `db\document\mongoc_client_encryption_encrypt_text_substring_opts_set_str_max_length`
- `db\document\mongoc_client_encryption_encrypt_text_substring_opts_set_str_max_query_length`
- `db\document\mongoc_client_encryption_encrypt_text_substring_opts_set_str_min_query_length`
- `db\document\mongoc_client_encryption_encrypt_text_suffix_opts_destroy`
- `db\document\mongoc_client_encryption_encrypt_text_suffix_opts_new`
- `db\document\mongoc_client_encryption_encrypt_text_suffix_opts_set_str_max_query_length`
- `db\document\mongoc_client_encryption_encrypt_text_suffix_opts_set_str_min_query_length`

### Контекст и параметры шифрования

- `db\document\mongoc_client_encryption_destroy`
- `db\document\mongoc_client_encryption_get_crypt_shared_version`
- `db\document\mongoc_client_encryption_new`
- `db\document\mongoc_client_encryption_opts_destroy`
- `db\document\mongoc_client_encryption_opts_new`
- `db\document\mongoc_client_encryption_opts_set_tls_opts`
- `db\document\mongoc_client_get_crypt_shared_version`

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)
