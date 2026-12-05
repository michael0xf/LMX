# Encryption and key management

Encryption and key management — the MongoDB C Driver library.

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)

Group: `db\document`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| MongoDB C Driver | [Help](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Adapters](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3) | BSON document construction plus MongoDB client APIs. |

<a id="purpose-encryption"></a>
## Encryption and key management

Client-side encryption requires a key vault, KMS providers and field-processing rules. Attach automatic encryption to a client; use a separate encryption object for explicit operations.

### Keys and the key vault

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

### Automatic field encryption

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

### Explicit encryption and decryption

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

### Encryption context and options

- `db\document\mongoc_client_encryption_destroy`
- `db\document\mongoc_client_encryption_get_crypt_shared_version`
- `db\document\mongoc_client_encryption_new`
- `db\document\mongoc_client_encryption_opts_destroy`
- `db\document\mongoc_client_encryption_opts_new`
- `db\document\mongoc_client_encryption_opts_set_tls_opts`
- `db\document\mongoc_client_get_crypt_shared_version`

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)
