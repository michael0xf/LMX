# Encryption and key management

Encryption and key management — the MongoDB C Driver library.

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\document`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| MongoDB C Driver | [Help](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Adapters](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3) | BSON document construction plus MongoDB client APIs. |

<a id="purpose-encryption"></a>
## Encryption and key management

Client-side encryption requires a key vault, KMS providers and field-processing rules. Attach automatic encryption to a client; use a separate encryption object for explicit operations.

### Keys and the key vault

| Arguments | Meaning and use |
| --- | --- |
| `client_encryption`, `coll`, `db`, `client`, `pool` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error`, `result`, `reply` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opts`, `expiration` | Credential-request settings, a token and its lifetime. Audience/resource identifies the service for which the token is requested. |
| `keyid`, `keyaltname`, `key_doc`, `kms_providers`, `keyaltnames`, `keyaltnames_count`, `masterkey`, `master_key` | A key ID/alternative names and KMS settings. A name array is accompanied by its element count; keyvault_client accesses the key vault. |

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

### Automatic field encryption

| Arguments | Meaning and use |
| --- | --- |
| `client`, `pool`, `database`, `enc` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opts` | Credential-request settings, a token and its lifetime. Audience/resource identifies the service for which the token is requested. |
| `kms_provider` | A key ID/alternative names and KMS settings. A name array is accompanied by its element count; keyvault_client accesses the key vault. |
| `schema_map`, `encrypted_fields_map`, `tls_opts`, `extra`, `in_options`, `opt_out_options`, `bypass_auto_encryption`, `bypass_query_analysis` | Encrypted-field schemas, TLS settings and additional options. bypass flags control automatic encryption and query analysis. |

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

### Explicit encryption and decryption

| Arguments | Meaning and use |
| --- | --- |
| `client_encryption` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opts` | Credential-request settings, a token and its lifetime. Audience/resource identifies the service for which the token is requested. |
| `value`, `ciphertext`, `expr`, `expr_out`, `algorithm`, `query_type`, `contention_factor` | Plaintext, ciphertext or a query expression. algorithm/query_type selects encryption behavior; expr_out receives the transformed expression. |
| `range_opts`, `str_min_query_length`, `str_max_query_length`, `case_sensitive`, `diacritic_sensitive`, `str_max_length`, `text_opts`, `string_opts` | Range/string-search settings: bounds, precision, sparsity and permitted lengths. Case and diacritic flags control string comparison. |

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

### Encryption context and options

| Arguments | Meaning and use |
| --- | --- |
| `client`, `client_encryption`, `enc` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opts` | Credential-request settings, a token and its lifetime. Audience/resource identifies the service for which the token is requested. |
| `tls_opts` | Encrypted-field schemas, TLS settings and additional options. bypass flags control automatic encryption and query analysis. |

- [`db\document\mongoc_client_encryption_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20181)
- [`db\document\mongoc_client_encryption_get_crypt_shared_version`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20936)
- [`db\document\mongoc_client_encryption_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20991)
- [`db\document\mongoc_client_encryption_opts_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21004)
- [`db\document\mongoc_client_encryption_opts_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21016)
- [`db\document\mongoc_client_encryption_opts_set_tls_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21094)
- [`db\document\mongoc_client_get_crypt_shared_version`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21215)

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)
