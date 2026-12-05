# Encryption and key management

Encryption and key management — the MongoDB C Driver library.

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\document`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| MongoDB C Driver | [Help](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L915) | BSON document construction plus MongoDB client APIs. |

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

- [`db\document\mongoc_auto_encryption_opts_set_key_expiration`](../../docs/core_catalog/bindings/db.lm2#L3185)
- [`db\document\mongoc_auto_encryption_opts_set_keyvault_client`](../../docs/core_catalog/bindings/db.lm2#L6380)
- [`db\document\mongoc_auto_encryption_opts_set_keyvault_client_pool`](../../docs/core_catalog/bindings/db.lm2#L6527)
- [`db\document\mongoc_auto_encryption_opts_set_keyvault_namespace`](../../docs/core_catalog/bindings/db.lm2#L6392)
- [`db\document\mongoc_auto_encryption_opts_set_kms_providers`](../../docs/core_catalog/bindings/db.lm2#L6500)
- [`db\document\mongoc_client_encryption_add_key_alt_name`](../../docs/core_catalog/bindings/db.lm2#L4623)
- [`db\document\mongoc_client_encryption_create_datakey`](../../docs/core_catalog/bindings/db.lm2#L4655)
- [`db\document\mongoc_client_encryption_datakey_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L6253)
- [`db\document\mongoc_client_encryption_datakey_opts_new`](../../docs/core_catalog/bindings/db.lm2#L3284)
- [`db\document\mongoc_client_encryption_datakey_opts_set_keyaltnames`](../../docs/core_catalog/bindings/db.lm2#L2995)
- [`db\document\mongoc_client_encryption_datakey_opts_set_keymaterial`](../../docs/core_catalog/bindings/db.lm2#L2983)
- [`db\document\mongoc_client_encryption_datakey_opts_set_masterkey`](../../docs/core_catalog/bindings/db.lm2#L6516)
- [`db\document\mongoc_client_encryption_delete_key`](../../docs/core_catalog/bindings/db.lm2#L4641)
- [`db\document\mongoc_client_encryption_encrypt_opts_set_keyaltname`](../../docs/core_catalog/bindings/db.lm2#L6467)
- [`db\document\mongoc_client_encryption_encrypt_opts_set_keyid`](../../docs/core_catalog/bindings/db.lm2#L6478)
- [`db\document\mongoc_client_encryption_get_key`](../../docs/core_catalog/bindings/db.lm2#L4609)
- [`db\document\mongoc_client_encryption_get_key_by_alt_name`](../../docs/core_catalog/bindings/db.lm2#L4596)
- [`db\document\mongoc_client_encryption_get_keys`](../../docs/core_catalog/bindings/db.lm2#L4554)
- [`db\document\mongoc_client_encryption_opts_set_key_expiration`](../../docs/core_catalog/bindings/db.lm2#L3174)
- [`db\document\mongoc_client_encryption_opts_set_keyvault_client`](../../docs/core_catalog/bindings/db.lm2#L6489)
- [`db\document\mongoc_client_encryption_opts_set_keyvault_namespace`](../../docs/core_catalog/bindings/db.lm2#L6397)
- [`db\document\mongoc_client_encryption_opts_set_kms_providers`](../../docs/core_catalog/bindings/db.lm2#L6505)
- [`db\document\mongoc_client_encryption_remove_key_alt_name`](../../docs/core_catalog/bindings/db.lm2#L4628)
- [`db\document\mongoc_client_encryption_rewrap_many_datakey`](../../docs/core_catalog/bindings/db.lm2#L4583)
- [`db\document\mongoc_client_encryption_rewrap_many_datakey_result_destroy`](../../docs/core_catalog/bindings/db.lm2#L7070)
- [`db\document\mongoc_client_encryption_rewrap_many_datakey_result_get_bulk_write_result`](../../docs/core_catalog/bindings/db.lm2#L7075)
- [`db\document\mongoc_client_encryption_rewrap_many_datakey_result_new`](../../docs/core_catalog/bindings/db.lm2#L3344)

### Automatic field encryption

| Arguments | Meaning and use |
| --- | --- |
| `client`, `pool`, `database`, `enc` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opts` | Credential-request settings, a token and its lifetime. Audience/resource identifies the service for which the token is requested. |
| `kms_provider` | A key ID/alternative names and KMS settings. A name array is accompanied by its element count; keyvault_client accesses the key vault. |
| `schema_map`, `encrypted_fields_map`, `tls_opts`, `extra`, `in_options`, `opt_out_options`, `bypass_auto_encryption`, `bypass_query_analysis` | Encrypted-field schemas, TLS settings and additional options. bypass flags control automatic encryption and query analysis. |

- [`db\document\mongoc_auto_encryption_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L6248)
- [`db\document\mongoc_auto_encryption_opts_new`](../../docs/core_catalog/bindings/db.lm2#L3234)
- [`db\document\mongoc_auto_encryption_opts_set_bypass_auto_encryption`](../../docs/core_catalog/bindings/db.lm2#L1158)
- [`db\document\mongoc_auto_encryption_opts_set_bypass_query_analysis`](../../docs/core_catalog/bindings/db.lm2#L1169)
- [`db\document\mongoc_auto_encryption_opts_set_encrypted_fields_map`](../../docs/core_catalog/bindings/db.lm2#L6408)
- [`db\document\mongoc_auto_encryption_opts_set_extra`](../../docs/core_catalog/bindings/db.lm2#L6430)
- [`db\document\mongoc_auto_encryption_opts_set_schema_map`](../../docs/core_catalog/bindings/db.lm2#L6598)
- [`db\document\mongoc_auto_encryption_opts_set_tls_opts`](../../docs/core_catalog/bindings/db.lm2#L6691)
- [`db\document\mongoc_client_enable_auto_encryption`](../../docs/core_catalog/bindings/db.lm2#L4453)
- [`db\document\mongoc_client_encryption_create_encrypted_collection`](../../docs/core_catalog/bindings/db.lm2#L5502)
- [`db\document\mongoc_client_pool_enable_auto_encryption`](../../docs/core_catalog/bindings/db.lm2#L6882)

### Explicit encryption and decryption

| Arguments | Meaning and use |
| --- | --- |
| `client_encryption` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opts` | Credential-request settings, a token and its lifetime. Audience/resource identifies the service for which the token is requested. |
| `value`, `ciphertext`, `expr`, `expr_out`, `algorithm`, `query_type`, `contention_factor` | Plaintext, ciphertext or a query expression. algorithm/query_type selects encryption behavior; expr_out receives the transformed expression. |
| `range_opts`, `str_min_query_length`, `str_max_query_length`, `case_sensitive`, `diacritic_sensitive`, `str_max_length`, `text_opts`, `string_opts` | Range/string-search settings: bounds, precision, sparsity and permitted lengths. Case and diacritic flags control string comparison. |

- [`db\document\mongoc_client_encryption_decrypt`](../../docs/core_catalog/bindings/db.lm2#L4543)
- [`db\document\mongoc_client_encryption_encrypt`](../../docs/core_catalog/bindings/db.lm2#L4669)
- [`db\document\mongoc_client_encryption_encrypt_expression`](../../docs/core_catalog/bindings/db.lm2#L4568)
- [`db\document\mongoc_client_encryption_encrypt_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L6258)
- [`db\document\mongoc_client_encryption_encrypt_opts_new`](../../docs/core_catalog/bindings/db.lm2#L3289)
- [`db\document\mongoc_client_encryption_encrypt_opts_set_algorithm`](../../docs/core_catalog/bindings/db.lm2#L6369)
- [`db\document\mongoc_client_encryption_encrypt_opts_set_contention_factor`](../../docs/core_catalog/bindings/db.lm2#L1698)
- [`db\document\mongoc_client_encryption_encrypt_opts_set_query_type`](../../docs/core_catalog/bindings/db.lm2#L6554)
- [`db\document\mongoc_client_encryption_encrypt_opts_set_range_opts`](../../docs/core_catalog/bindings/db.lm2#L6565)
- [`db\document\mongoc_client_encryption_encrypt_opts_set_string_opts`](../../docs/core_catalog/bindings/db.lm2#L6657)
- [`db\document\mongoc_client_encryption_encrypt_opts_set_text_opts`](../../docs/core_catalog/bindings/db.lm2#L6668)
- [`db\document\mongoc_client_encryption_encrypt_range_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L6892)
- [`db\document\mongoc_client_encryption_encrypt_range_opts_new`](../../docs/core_catalog/bindings/db.lm2#L3294)
- [`db\document\mongoc_client_encryption_encrypt_range_opts_set_max`](../../docs/core_catalog/bindings/db.lm2#L6903)
- [`db\document\mongoc_client_encryption_encrypt_range_opts_set_min`](../../docs/core_catalog/bindings/db.lm2#L6914)
- [`db\document\mongoc_client_encryption_encrypt_range_opts_set_precision`](../../docs/core_catalog/bindings/db.lm2#L1463)
- [`db\document\mongoc_client_encryption_encrypt_range_opts_set_sparsity`](../../docs/core_catalog/bindings/db.lm2#L1720)
- [`db\document\mongoc_client_encryption_encrypt_range_opts_set_trim_factor`](../../docs/core_catalog/bindings/db.lm2#L1474)
- [`db\document\mongoc_client_encryption_encrypt_string_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L8151)
- [`db\document\mongoc_client_encryption_encrypt_string_opts_new`](../../docs/core_catalog/bindings/db.lm2#L3299)
- [`db\document\mongoc_client_encryption_encrypt_string_opts_set_case_sensitive`](../../docs/core_catalog/bindings/db.lm2#L1180)
- [`db\document\mongoc_client_encryption_encrypt_string_opts_set_diacritic_sensitive`](../../docs/core_catalog/bindings/db.lm2#L1207)
- [`db\document\mongoc_client_encryption_encrypt_string_opts_set_prefix`](../../docs/core_catalog/bindings/db.lm2#L6538)
- [`db\document\mongoc_client_encryption_encrypt_string_opts_set_substring`](../../docs/core_catalog/bindings/db.lm2#L6641)
- [`db\document\mongoc_client_encryption_encrypt_string_opts_set_suffix`](../../docs/core_catalog/bindings/db.lm2#L6609)
- [`db\document\mongoc_client_encryption_encrypt_string_prefix_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L3758)
- [`db\document\mongoc_client_encryption_encrypt_string_prefix_opts_new`](../../docs/core_catalog/bindings/db.lm2#L3304)
- [`db\document\mongoc_client_encryption_encrypt_string_prefix_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/db.lm2#L1380)
- [`db\document\mongoc_client_encryption_encrypt_string_prefix_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/db.lm2#L1416)
- [`db\document\mongoc_client_encryption_encrypt_string_substring_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L3763)
- [`db\document\mongoc_client_encryption_encrypt_string_substring_opts_new`](../../docs/core_catalog/bindings/db.lm2#L3309)
- [`db\document\mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_length`](../../docs/core_catalog/bindings/db.lm2#L1364)
- [`db\document\mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/db.lm2#L1385)
- [`db\document\mongoc_client_encryption_encrypt_string_substring_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/db.lm2#L1421)
- [`db\document\mongoc_client_encryption_encrypt_string_suffix_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L3768)
- [`db\document\mongoc_client_encryption_encrypt_string_suffix_opts_new`](../../docs/core_catalog/bindings/db.lm2#L3314)
- [`db\document\mongoc_client_encryption_encrypt_string_suffix_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/db.lm2#L1390)
- [`db\document\mongoc_client_encryption_encrypt_string_suffix_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/db.lm2#L1426)
- [`db\document\mongoc_client_encryption_encrypt_text_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L8156)
- [`db\document\mongoc_client_encryption_encrypt_text_opts_new`](../../docs/core_catalog/bindings/db.lm2#L3319)
- [`db\document\mongoc_client_encryption_encrypt_text_opts_set_case_sensitive`](../../docs/core_catalog/bindings/db.lm2#L1185)
- [`db\document\mongoc_client_encryption_encrypt_text_opts_set_diacritic_sensitive`](../../docs/core_catalog/bindings/db.lm2#L1212)
- [`db\document\mongoc_client_encryption_encrypt_text_opts_set_prefix`](../../docs/core_catalog/bindings/db.lm2#L6543)
- [`db\document\mongoc_client_encryption_encrypt_text_opts_set_substring`](../../docs/core_catalog/bindings/db.lm2#L6646)
- [`db\document\mongoc_client_encryption_encrypt_text_opts_set_suffix`](../../docs/core_catalog/bindings/db.lm2#L6614)
- [`db\document\mongoc_client_encryption_encrypt_text_prefix_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L3773)
- [`db\document\mongoc_client_encryption_encrypt_text_prefix_opts_new`](../../docs/core_catalog/bindings/db.lm2#L3324)
- [`db\document\mongoc_client_encryption_encrypt_text_prefix_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/db.lm2#L1395)
- [`db\document\mongoc_client_encryption_encrypt_text_prefix_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/db.lm2#L1431)
- [`db\document\mongoc_client_encryption_encrypt_text_substring_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L3778)
- [`db\document\mongoc_client_encryption_encrypt_text_substring_opts_new`](../../docs/core_catalog/bindings/db.lm2#L3329)
- [`db\document\mongoc_client_encryption_encrypt_text_substring_opts_set_str_max_length`](../../docs/core_catalog/bindings/db.lm2#L1369)
- [`db\document\mongoc_client_encryption_encrypt_text_substring_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/db.lm2#L1400)
- [`db\document\mongoc_client_encryption_encrypt_text_substring_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/db.lm2#L1436)
- [`db\document\mongoc_client_encryption_encrypt_text_suffix_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L3783)
- [`db\document\mongoc_client_encryption_encrypt_text_suffix_opts_new`](../../docs/core_catalog/bindings/db.lm2#L3334)
- [`db\document\mongoc_client_encryption_encrypt_text_suffix_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/db.lm2#L1405)
- [`db\document\mongoc_client_encryption_encrypt_text_suffix_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/db.lm2#L1441)

### Encryption context and options

| Arguments | Meaning and use |
| --- | --- |
| `client`, `client_encryption`, `enc` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opts` | Credential-request settings, a token and its lifetime. Audience/resource identifies the service for which the token is requested. |
| `tls_opts` | Encrypted-field schemas, TLS settings and additional options. bypass flags control automatic encryption and query analysis. |

- [`db\document\mongoc_client_encryption_destroy`](../../docs/core_catalog/bindings/db.lm2#L4530)
- [`db\document\mongoc_client_encryption_get_crypt_shared_version`](../../docs/core_catalog/bindings/db.lm2#L5485)
- [`db\document\mongoc_client_encryption_new`](../../docs/core_catalog/bindings/db.lm2#L6419)
- [`db\document\mongoc_client_encryption_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L6263)
- [`db\document\mongoc_client_encryption_opts_new`](../../docs/core_catalog/bindings/db.lm2#L3339)
- [`db\document\mongoc_client_encryption_opts_set_tls_opts`](../../docs/core_catalog/bindings/db.lm2#L6696)
- [`db\document\mongoc_client_get_crypt_shared_version`](../../docs/core_catalog/bindings/db.lm2#L4212)

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)
