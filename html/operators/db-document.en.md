# Document databases

Document databases — the libbson, MongoDB C Driver and utf8proc libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\document`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libbson, MongoDB C Driver and utf8proc | [Help](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L915) | BSON document construction plus MongoDB client APIs. |

## Operations by purpose

| Section | Operations |
| --- | ---: |
| [Clients, servers and connection options](db-document--connection.en.md) | 89 |
| [Collections, queries and indexes](db-document--collections.en.md) | 73 |
| [Bulk updates](db-document--bulk.en.md) | 114 |
| [Sessions, transactions and guarantees](db-document--transactions.en.md) | 99 |
| [Encryption and key management](db-document--encryption.en.md) | 103 |
| [Monitoring and diagnostics](db-document--monitoring.en.md) | 136 |
| [Protocol and network streams](db-document--protocol.en.md) | 115 |

## Contents

- [Credentials and access tokens](#purpose-authentication)
- [Databases](#purpose-databases)
- [Documents and values](#purpose-values)
- [Cursors and change streams](#purpose-cursor)
- [Streaming file storage](#purpose-files)
- [Unicode and text normalization](#purpose-unicode)
- [Initialization and resources](#purpose-runtime)

<a id="purpose-authentication"></a>
## Credentials and access tokens

An authentication callback receives request parameters and supplies credentials. OIDC, GCP and Azure have separate token objects, expiration information and cleanup operations.

| Arguments | Meaning and use |
| --- | --- |
| `client`, `pool` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error`, `out` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `params`, `req`, `cred`, `opts`, `token`, `access_token`, `token_resource`, `metadata_path` | Credential-request settings, a token and its lifetime. Audience/resource identifies the service for which the token is requested. |
| `callback`, `fn`, `opt_port`, `opt_extra_headers`, `userdata`, `user_data`, `opt_host`, `opt_imds_host` | A credential-acquisition callback, its user data and token-service request settings. |

- [`db\document\gcp_access_token_destroy`](../../docs/core_catalog/bindings/db.lm2#L8136) — Destroy and zero-fill GCP service account token
- [`db\document\gcp_access_token_from_gcp_server`](../../docs/core_catalog/bindings/db.lm2#L2528) — Attempt to obtain a new GCP service account token from a GCP metadata server.
- [`db\document\gcp_access_token_try_parse_from_json`](../../docs/core_catalog/bindings/db.lm2#L2542) — Try to parse a GCP access token from the metadata server JSON response
- [`db\document\gcp_request_destroy`](../../docs/core_catalog/bindings/db.lm2#L7055) — Destroy an GCP request created with gcp_request_init()
- [`db\document\gcp_request_init`](../../docs/core_catalog/bindings/db.lm2#L2801) — Initialize a new GCP HTTP request
- [`db\document\mcd_azure_access_token_destroy`](../../docs/core_catalog/bindings/db.lm2#L8141) — Destroy and zero-fill an access token object
- [`db\document\mcd_azure_access_token_from_imds`](../../docs/core_catalog/bindings/db.lm2#L2866) — Attempt to obtain a new OAuth2 access token from an Azure IMDS HTTP server.
- [`db\document\mcd_azure_access_token_try_init_from_json_str`](../../docs/core_catalog/bindings/db.lm2#L2547) — Try to parse an Azure access token from an IMDS metadata JSON response
- [`db\document\mcd_azure_imds_request_destroy`](../../docs/core_catalog/bindings/db.lm2#L7060) — Destroy an IMDS request created with mcd_azure_imds_request_init()
- [`db\document\mcd_azure_imds_request_init`](../../docs/core_catalog/bindings/db.lm2#L2882) — Initialize a new IMDS HTTP request
- [`db\document\mongoc_auto_encryption_opts_set_kms_credential_provider_callback`](../../docs/core_catalog/bindings/db.lm2#L1969)
- [`db\document\mongoc_client_encryption_opts_set_kms_credential_provider_callback`](../../docs/core_catalog/bindings/db.lm2#L1974)
- [`db\document\mongoc_client_pool_set_oidc_callback`](../../docs/core_catalog/bindings/db.lm2#L6818)
- [`db\document\mongoc_client_set_oidc_callback`](../../docs/core_catalog/bindings/db.lm2#L4276)
- [`db\document\mongoc_oidc_callback_destroy`](../../docs/core_catalog/bindings/db.lm2#L4166)
- [`db\document\mongoc_oidc_callback_get_fn`](../../docs/core_catalog/bindings/db.lm2#L4171)
- [`db\document\mongoc_oidc_callback_get_user_data`](../../docs/core_catalog/bindings/db.lm2#L4176)
- [`db\document\mongoc_oidc_callback_new`](../../docs/core_catalog/bindings/db.lm2#L3440)
- [`db\document\mongoc_oidc_callback_new_with_user_data`](../../docs/core_catalog/bindings/db.lm2#L1012)
- [`db\document\mongoc_oidc_callback_params_cancel_with_timeout`](../../docs/core_catalog/bindings/db.lm2#L6744)
- [`db\document\mongoc_oidc_callback_params_get_timeout`](../../docs/core_catalog/bindings/db.lm2#L6749)
- [`db\document\mongoc_oidc_callback_params_get_user_data`](../../docs/core_catalog/bindings/db.lm2#L6754)
- [`db\document\mongoc_oidc_callback_params_get_username`](../../docs/core_catalog/bindings/db.lm2#L6759)
- [`db\document\mongoc_oidc_callback_params_get_version`](../../docs/core_catalog/bindings/db.lm2#L6764)
- [`db\document\mongoc_oidc_callback_set_user_data`](../../docs/core_catalog/bindings/db.lm2#L4187)
- [`db\document\mongoc_oidc_credential_destroy`](../../docs/core_catalog/bindings/db.lm2#L5012)
- [`db\document\mongoc_oidc_credential_get_access_token`](../../docs/core_catalog/bindings/db.lm2#L5017)
- [`db\document\mongoc_oidc_credential_get_expires_in`](../../docs/core_catalog/bindings/db.lm2#L5022)
- [`db\document\mongoc_oidc_credential_new`](../../docs/core_catalog/bindings/db.lm2#L3708)
- [`db\document\mongoc_oidc_credential_new_with_expires_in`](../../docs/core_catalog/bindings/db.lm2#L1676)
- [`db\document\mongoc_uri_get_credentials`](../../docs/core_catalog/bindings/db.lm2#L8206)

<a id="purpose-databases"></a>
## Databases

Obtain a database object from a client by name. Use it for commands, collection discovery and metadata; destroying the client-side object is separate from dropping the server-side database.

| Arguments | Meaning and use |
| --- | --- |
| `database`, `client`, `db` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error`, `reply` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `uri`, `username`, `name`, `password` | A database/collection name or connection address and settings. URI methods read or change an option; fallback is used when that value is absent. |
| `command`, `pipeline` | A BSON command, pipeline, selection condition or new data. For multiple documents, n_documents specifies the array length. |
| `opts`, `read_prefs` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |

- [`db\document\mongoc_client_find_databases`](../../docs/core_catalog/bindings/db.lm2#L4380)
- [`db\document\mongoc_client_find_databases_with_opts`](../../docs/core_catalog/bindings/db.lm2#L4431)
- [`db\document\mongoc_client_get_database`](../../docs/core_catalog/bindings/db.lm2#L4407)
- [`db\document\mongoc_client_get_database_names`](../../docs/core_catalog/bindings/db.lm2#L4385)
- [`db\document\mongoc_client_get_database_names_with_opts`](../../docs/core_catalog/bindings/db.lm2#L4458)
- [`db\document\mongoc_client_get_default_database`](../../docs/core_catalog/bindings/db.lm2#L4217)
- [`db\document\mongoc_database_add_user`](../../docs/core_catalog/bindings/db.lm2#L5354)
- [`db\document\mongoc_database_command_simple`](../../docs/core_catalog/bindings/db.lm2#L5225)
- [`db\document\mongoc_database_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5201)
- [`db\document\mongoc_database_copy`](../../docs/core_catalog/bindings/db.lm2#L5147)
- [`db\document\mongoc_database_destroy`](../../docs/core_catalog/bindings/db.lm2#L5152)
- [`db\document\mongoc_database_drop`](../../docs/core_catalog/bindings/db.lm2#L5236)
- [`db\document\mongoc_database_drop_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5300)
- [`db\document\mongoc_database_get_name`](../../docs/core_catalog/bindings/db.lm2#L5157)
- [`db\document\mongoc_database_read_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5206)
- [`db\document\mongoc_database_read_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5211)
- [`db\document\mongoc_database_remove_all_users`](../../docs/core_catalog/bindings/db.lm2#L5241)
- [`db\document\mongoc_database_remove_user`](../../docs/core_catalog/bindings/db.lm2#L5339)
- [`db\document\mongoc_database_watch`](../../docs/core_catalog/bindings/db.lm2#L5390)
- [`db\document\mongoc_database_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5186)
- [`db\document\mongoc_uri_get_database`](../../docs/core_catalog/bindings/db.lm2#L8211)
- [`db\document\mongoc_uri_set_database`](../../docs/core_catalog/bindings/db.lm2#L8287)

<a id="purpose-values"></a>
## Documents and values

BCON builds BSON from a sequence of field descriptions. Nested documents and arrays have their own boundaries, while helper checks identify the types of supplied values.

| Arguments | Meaning and use |
| --- | --- |
| `_t`, `bson`, `ctx`, `varargs`, `opt`, `val`, `va`, `ap` | BCON takes a document, construction context and a sequence of markers and values. Each marker determines how to read the next argument; ctx retains nesting. |

- [`db\document\bcon_append`](../../docs/core_catalog/bindings/db.lm2#L1314)
- [`db\document\bcon_append_ctx`](../../docs/core_catalog/bindings/db.lm2#L2412)
- [`db\document\bcon_append_ctx_init`](../../docs/core_catalog/bindings/db.lm2#L5032)
- [`db\document\bcon_append_ctx_va`](../../docs/core_catalog/bindings/db.lm2#L3830)
- [`db\document\bcon_ensure_bool`](../../docs/core_catalog/bindings/db.lm2#L921)
- [`db\document\bcon_ensure_bool_ptr`](../../docs/core_catalog/bindings/db.lm2#L3618)
- [`db\document\bcon_ensure_bson_iter_ptr`](../../docs/core_catalog/bindings/db.lm2#L3623)
- [`db\document\bcon_ensure_bson_ptr`](../../docs/core_catalog/bindings/db.lm2#L3628)
- [`db\document\bcon_ensure_bson_type`](../../docs/core_catalog/bindings/db.lm2#L3451)
- [`db\document\bcon_ensure_const_bson_iter_ptr`](../../docs/core_catalog/bindings/db.lm2#L3633)
- [`db\document\bcon_ensure_const_bson_ptr`](../../docs/core_catalog/bindings/db.lm2#L3638)
- [`db\document\bcon_ensure_const_char_ptr`](../../docs/core_catalog/bindings/db.lm2#L3643)
- [`db\document\bcon_ensure_const_char_ptr_ptr`](../../docs/core_catalog/bindings/db.lm2#L3648)
- [`db\document\bcon_ensure_const_decimal128_ptr`](../../docs/core_catalog/bindings/db.lm2#L3653)
- [`db\document\bcon_ensure_const_oid_ptr`](../../docs/core_catalog/bindings/db.lm2#L3658)
- [`db\document\bcon_ensure_const_oid_ptr_ptr`](../../docs/core_catalog/bindings/db.lm2#L3663)
- [`db\document\bcon_ensure_const_uint8_ptr`](../../docs/core_catalog/bindings/db.lm2#L3668)
- [`db\document\bcon_ensure_const_uint8_ptr_ptr`](../../docs/core_catalog/bindings/db.lm2#L3673)
- [`db\document\bcon_ensure_double`](../../docs/core_catalog/bindings/db.lm2#L8585)
- [`db\document\bcon_ensure_double_ptr`](../../docs/core_catalog/bindings/db.lm2#L3678)
- [`db\document\bcon_ensure_int32`](../../docs/core_catalog/bindings/db.lm2#L942)
- [`db\document\bcon_ensure_int32_ptr`](../../docs/core_catalog/bindings/db.lm2#L3683)
- [`db\document\bcon_ensure_int64`](../../docs/core_catalog/bindings/db.lm2#L953)
- [`db\document\bcon_ensure_int64_ptr`](../../docs/core_catalog/bindings/db.lm2#L3688)
- [`db\document\bcon_ensure_subtype`](../../docs/core_catalog/bindings/db.lm2#L3456)
- [`db\document\bcon_ensure_subtype_ptr`](../../docs/core_catalog/bindings/db.lm2#L3693)
- [`db\document\bcon_ensure_uint32`](../../docs/core_catalog/bindings/db.lm2#L8575)
- [`db\document\bcon_ensure_uint32_ptr`](../../docs/core_catalog/bindings/db.lm2#L3698)
- [`db\document\bcon_extract`](../../docs/core_catalog/bindings/db.lm2#L1319)
- [`db\document\bcon_extract_ctx`](../../docs/core_catalog/bindings/db.lm2#L2417)
- [`db\document\bcon_extract_ctx_init`](../../docs/core_catalog/bindings/db.lm2#L5037)
- [`db\document\bcon_extract_ctx_va`](../../docs/core_catalog/bindings/db.lm2#L3818)
- [`db\document\bcon_extract_va`](../../docs/core_catalog/bindings/db.lm2#L2422)
- [`db\document\bcon_new`](../../docs/core_catalog/bindings/db.lm2#L1330)
- [`db\document\mongoc_optional_set_value`](../../docs/core_catalog/bindings/db.lm2#L1136)
- [`db\document\mongoc_optional_value`](../../docs/core_catalog/bindings/db.lm2#L6238)

<a id="purpose-cursor"></a>
## Cursors and change streams

A cursor yields result documents one at a time. A change stream yields change events and a resume token. Cursor identifiers inside wire messages are a separate protocol representation.

| Arguments | Meaning and use |
| --- | --- |
| `cursor`, `rpc`, `client` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `reply` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `cursor_id`, `server_id`, `cursor_ids`, `number_of_cursor_ids`, `batch_size`, `limit`, `max_await_time_ms` | Cursor/server identifiers and read limits: batch size, total limit and wait time in milliseconds. cursor_ids is accompanied by its element count. |
| `arg1`, `arg2`, `bson`, `reply`, `opts` | In mongoc_change_stream_next, arg1 is the change stream and arg2 receives the next BSON document reference. mongoc_cursor_next names these roles cursor and bson; the reading object retains document ownership. |

- [`db\document\mcd_rpc_op_get_more_get_cursor_id`](../../docs/core_catalog/bindings/db.lm2#L7155)
- [`db\document\mcd_rpc_op_get_more_set_cursor_id`](../../docs/core_catalog/bindings/db.lm2#L1742)
- [`db\document\mcd_rpc_op_kill_cursors_get_cursor_ids`](../../docs/core_catalog/bindings/db.lm2#L7190)
- [`db\document\mcd_rpc_op_kill_cursors_get_number_of_cursor_ids`](../../docs/core_catalog/bindings/db.lm2#L7195)
- [`db\document\mcd_rpc_op_kill_cursors_set_cursor_ids`](../../docs/core_catalog/bindings/db.lm2#L2435)
- [`db\document\mcd_rpc_op_reply_get_cursor_id`](../../docs/core_catalog/bindings/db.lm2#L7245)
- [`db\document\mcd_rpc_op_reply_set_cursor_id`](../../docs/core_catalog/bindings/db.lm2#L1747)
- [`db\document\mongoc_change_stream_destroy`](../../docs/core_catalog/bindings/db.lm2#L3748)
- [`db\document\mongoc_change_stream_get_resume_token`](../../docs/core_catalog/bindings/db.lm2#L3753)
- [`db\document\mongoc_change_stream_next`](../../docs/core_catalog/bindings/db.lm2#L3794)
- [`db\document\mongoc_cursor_clone`](../../docs/core_catalog/bindings/db.lm2#L5047)
- [`db\document\mongoc_cursor_current`](../../docs/core_catalog/bindings/db.lm2#L5052)
- [`db\document\mongoc_cursor_destroy`](../../docs/core_catalog/bindings/db.lm2#L5057)
- [`db\document\mongoc_cursor_get_batch_size`](../../docs/core_catalog/bindings/db.lm2#L5062)
- [`db\document\mongoc_cursor_get_hint`](../../docs/core_catalog/bindings/db.lm2#L5067)
- [`db\document\mongoc_cursor_get_host`](../../docs/core_catalog/bindings/db.lm2#L5137)
- [`db\document\mongoc_cursor_get_id`](../../docs/core_catalog/bindings/db.lm2#L5072)
- [`db\document\mongoc_cursor_get_limit`](../../docs/core_catalog/bindings/db.lm2#L5077)
- [`db\document\mongoc_cursor_get_max_await_time_ms`](../../docs/core_catalog/bindings/db.lm2#L5082)
- [`db\document\mongoc_cursor_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L5087)
- [`db\document\mongoc_cursor_more`](../../docs/core_catalog/bindings/db.lm2#L5092)
- [`db\document\mongoc_cursor_new_from_command_reply_with_opts`](../../docs/core_catalog/bindings/db.lm2#L4509)
- [`db\document\mongoc_cursor_next`](../../docs/core_catalog/bindings/db.lm2#L5103)
- [`db\document\mongoc_cursor_set_batch_size`](../../docs/core_catalog/bindings/db.lm2#L3041)
- [`db\document\mongoc_cursor_set_hint`](../../docs/core_catalog/bindings/db.lm2#L3063)
- [`db\document\mongoc_cursor_set_limit`](../../docs/core_catalog/bindings/db.lm2#L1687)
- [`db\document\mongoc_cursor_set_max_await_time_ms`](../../docs/core_catalog/bindings/db.lm2#L3052)
- [`db\document\mongoc_cursor_set_server_id`](../../docs/core_catalog/bindings/db.lm2#L3068)

<a id="purpose-files"></a>
## Streaming file storage

GridFS stores file chunks in MongoDB collections. Upload and download streams transfer bytes, while file objects expose names, sizes and metadata; complete streams and release objects explicitly.

| Arguments | Meaning and use |
| --- | --- |
| `file`, `gridfs`, `bucket`, `db`, `stream`, `client` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opts`, `file_id`, `filename`, `filter`, `opt`, `source`, `iov`, `iovcnt` | A file identifier/name, GridFS filter or transfer source/destination. iov is an array of buffers, and iovcnt is its length. |
| `timeout_msec`, `min_bytes`, `delta`, `whence` | Wait limit in milliseconds and minimum read size. delta and whence specify a file-position change. |

- [`db\document\mongoc_client_get_gridfs`](../../docs/core_catalog/bindings/db.lm2#L4313)
- [`db\document\mongoc_gridfs_bucket_abort_upload`](../../docs/core_catalog/bindings/db.lm2#L8023)
- [`db\document\mongoc_gridfs_bucket_delete_by_id`](../../docs/core_catalog/bindings/db.lm2#L3865)
- [`db\document\mongoc_gridfs_bucket_destroy`](../../docs/core_catalog/bindings/db.lm2#L3840)
- [`db\document\mongoc_gridfs_bucket_download_to_stream`](../../docs/core_catalog/bindings/db.lm2#L3853)
- [`db\document\mongoc_gridfs_bucket_find`](../../docs/core_catalog/bindings/db.lm2#L3940)
- [`db\document\mongoc_gridfs_bucket_new`](../../docs/core_catalog/bindings/db.lm2#L5378)
- [`db\document\mongoc_gridfs_bucket_open_download_stream`](../../docs/core_catalog/bindings/db.lm2#L3870)
- [`db\document\mongoc_gridfs_bucket_open_upload_stream`](../../docs/core_catalog/bindings/db.lm2#L3913)
- [`db\document\mongoc_gridfs_bucket_open_upload_stream_with_id`](../../docs/core_catalog/bindings/db.lm2#L3884)
- [`db\document\mongoc_gridfs_bucket_upload_from_stream`](../../docs/core_catalog/bindings/db.lm2#L3928)
- [`db\document\mongoc_gridfs_bucket_upload_from_stream_with_id`](../../docs/core_catalog/bindings/db.lm2#L3899)
- [`db\document\mongoc_gridfs_create_file`](../../docs/core_catalog/bindings/db.lm2#L6098)
- [`db\document\mongoc_gridfs_create_file_from_stream`](../../docs/core_catalog/bindings/db.lm2#L6110)
- [`db\document\mongoc_gridfs_destroy`](../../docs/core_catalog/bindings/db.lm2#L6024)
- [`db\document\mongoc_gridfs_drop`](../../docs/core_catalog/bindings/db.lm2#L6045)
- [`db\document\mongoc_gridfs_file_destroy`](../../docs/core_catalog/bindings/db.lm2#L5889)
- [`db\document\mongoc_gridfs_file_get_aliases`](../../docs/core_catalog/bindings/db.lm2#L5894)
- [`db\document\mongoc_gridfs_file_get_chunk_size`](../../docs/core_catalog/bindings/db.lm2#L5899)
- [`db\document\mongoc_gridfs_file_get_content_type`](../../docs/core_catalog/bindings/db.lm2#L5904)
- [`db\document\mongoc_gridfs_file_get_filename`](../../docs/core_catalog/bindings/db.lm2#L5909)
- [`db\document\mongoc_gridfs_file_get_id`](../../docs/core_catalog/bindings/db.lm2#L5914)
- [`db\document\mongoc_gridfs_file_get_length`](../../docs/core_catalog/bindings/db.lm2#L5919)
- [`db\document\mongoc_gridfs_file_get_md5`](../../docs/core_catalog/bindings/db.lm2#L5924)
- [`db\document\mongoc_gridfs_file_get_metadata`](../../docs/core_catalog/bindings/db.lm2#L5929)
- [`db\document\mongoc_gridfs_file_get_upload_date`](../../docs/core_catalog/bindings/db.lm2#L5934)
- [`db\document\mongoc_gridfs_file_list_destroy`](../../docs/core_catalog/bindings/db.lm2#L6166)
- [`db\document\mongoc_gridfs_file_list_next`](../../docs/core_catalog/bindings/db.lm2#L6171)
- [`db\document\mongoc_gridfs_file_readv`](../../docs/core_catalog/bindings/db.lm2#L2785)
- [`db\document\mongoc_gridfs_file_remove`](../../docs/core_catalog/bindings/db.lm2#L5981)
- [`db\document\mongoc_gridfs_file_save`](../../docs/core_catalog/bindings/db.lm2#L5939)
- [`db\document\mongoc_gridfs_file_seek`](../../docs/core_catalog/bindings/db.lm2#L1782)
- [`db\document\mongoc_gridfs_file_set_aliases`](../../docs/core_catalog/bindings/db.lm2#L5960)
- [`db\document\mongoc_gridfs_file_set_content_type`](../../docs/core_catalog/bindings/db.lm2#L6004)
- [`db\document\mongoc_gridfs_file_set_filename`](../../docs/core_catalog/bindings/db.lm2#L6009)
- [`db\document\mongoc_gridfs_file_set_id`](../../docs/core_catalog/bindings/db.lm2#L5993)
- [`db\document\mongoc_gridfs_file_set_md5`](../../docs/core_catalog/bindings/db.lm2#L6014)
- [`db\document\mongoc_gridfs_file_set_metadata`](../../docs/core_catalog/bindings/db.lm2#L5965)
- [`db\document\mongoc_gridfs_file_tell`](../../docs/core_catalog/bindings/db.lm2#L5944)
- [`db\document\mongoc_gridfs_file_writev`](../../docs/core_catalog/bindings/db.lm2#L2682)
- [`db\document\mongoc_gridfs_find_one_by_filename`](../../docs/core_catalog/bindings/db.lm2#L6057)
- [`db\document\mongoc_gridfs_find_one_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6087)
- [`db\document\mongoc_gridfs_find_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6074)
- [`db\document\mongoc_gridfs_get_chunks`](../../docs/core_catalog/bindings/db.lm2#L6029)
- [`db\document\mongoc_gridfs_get_files`](../../docs/core_catalog/bindings/db.lm2#L6034)
- [`db\document\mongoc_gridfs_remove_by_filename`](../../docs/core_catalog/bindings/db.lm2#L6062)
- [`db\document\mongoc_stream_gridfs_new`](../../docs/core_catalog/bindings/db.lm2#L5949)

<a id="purpose-unicode"></a>
## Unicode and text normalization

utf8proc decodes UTF-8, classifies code points and normalizes text. NFC and NFD differ in composition; NFKC and NFKD additionally apply compatibility mappings.

| Arguments | Meaning and use |
| --- | --- |
| `str`, `strlen`, `buffer`, `bufsize`, `length`, `dst`, `dstptr` | Input text with its length and storage for converted text/code points. utf8proc UTF-8 lengths count bytes; UTF-32 buffer lengths count code points. |
| `codepoint`, `options`, `c`, `codepoint1`, `codepoint2`, `custom_func`, `custom_data`, `state` | Code points, conversion flags and boundary-detection state. custom_func receives a code point and custom_data for a custom mapping. |

- [`db\document\utf8proc_NFC`](../../docs/core_catalog/bindings/db.lm2#L7993)
- [`db\document\utf8proc_NFD`](../../docs/core_catalog/bindings/db.lm2#L7998)
- [`db\document\utf8proc_NFKC`](../../docs/core_catalog/bindings/db.lm2#L8003) — NFKC normalization (UTF8PROC_COMPOSE and UTF8PROC_COMPAT).
- [`db\document\utf8proc_NFKC_Casefold`](../../docs/core_catalog/bindings/db.lm2#L8008) — NFKC_Casefold normalization (UTF8PROC_COMPOSE and UTF8PROC_COMPAT and UTF8PROC_CASEFOLD and UTF8PROC_IGNORE).
- [`db\document\utf8proc_NFKD`](../../docs/core_catalog/bindings/db.lm2#L8013) — NFKD normalization (UTF8PROC_DECOMPOSE and UTF8PROC_COMPAT).
- [`db\document\utf8proc_category`](../../docs/core_catalog/bindings/db.lm2#L3506)
- [`db\document\utf8proc_category_string`](../../docs/core_catalog/bindings/db.lm2#L3511)
- [`db\document\utf8proc_charwidth`](../../docs/core_catalog/bindings/db.lm2#L3516) — Given a codepoint, return a character width analogous to `wcwidth(codepoint)`, except that a width of 0 is returned for non-printable codepoints instead of -1 as in `wcwidth`.
- [`db\document\utf8proc_charwidth_ambiguous`](../../docs/core_catalog/bindings/db.lm2#L3521) — Given a codepoint, return whether it has East Asian width class A (Ambiguous)
- [`db\document\utf8proc_codepoint_valid`](../../docs/core_catalog/bindings/db.lm2#L3526) — Check if a codepoint is valid (regardless of whether it has been assigned a value by the current Unicode standard).
- [`db\document\utf8proc_decompose`](../../docs/core_catalog/bindings/db.lm2#L2223) — The same as utf8proc_decompose_char(), but acts on a whole UTF-8 string and orders the decomposed sequences correctly.
- [`db\document\utf8proc_decompose_char`](../../docs/core_catalog/bindings/db.lm2#L1077) — Decompose a codepoint into an array of codepoints.
- [`db\document\utf8proc_decompose_custom`](../../docs/core_catalog/bindings/db.lm2#L2165) — The same as utf8proc_decompose(), but also takes a `custom_func` mapping function that is called on each codepoint in `str` before any other transformations (along with a `custom_data` pointer that is passed through to `custom_func`).
- [`db\document\utf8proc_encode_char`](../../docs/core_catalog/bindings/db.lm2#L1048) — Encodes the codepoint as an UTF-8 string in the byte array pointed to by `dst`.
- [`db\document\utf8proc_errmsg`](../../docs/core_catalog/bindings/db.lm2#L3562)
- [`db\document\utf8proc_get_property`](../../docs/core_catalog/bindings/db.lm2#L3531) — Look up the properties for a given codepoint.
- [`db\document\utf8proc_grapheme_break`](../../docs/core_catalog/bindings/db.lm2#L3542) — Same as utf8proc_grapheme_break_stateful(), except without support for the Unicode 9 additions to the algorithm.
- [`db\document\utf8proc_grapheme_break_stateful`](../../docs/core_catalog/bindings/db.lm2#L1036) — Given a pair of consecutive codepoints, return whether a grapheme break is permitted between them (as defined by the extended grapheme clusters in UAX#29).
- [`db\document\utf8proc_islower`](../../docs/core_catalog/bindings/db.lm2#L3476) — Given a codepoint `c`, return `1` if the codepoint corresponds to a lower-case character and `0` otherwise.
- [`db\document\utf8proc_isupper`](../../docs/core_catalog/bindings/db.lm2#L3481) — Given a codepoint `c`, return `1` if the codepoint corresponds to an upper-case character and `0` otherwise.
- [`db\document\utf8proc_iterate`](../../docs/core_catalog/bindings/db.lm2#L2361) — Reads a single codepoint from the UTF-8 sequence being pointed to by `str`.
- [`db\document\utf8proc_map`](../../docs/core_catalog/bindings/db.lm2#L2208) — Maps the given UTF-8 string pointed to by `str` to a new UTF-8 string, allocated dynamically by `malloc` and returned via `dstptr`.
- [`db\document\utf8proc_map_custom`](../../docs/core_catalog/bindings/db.lm2#L2239) — Like utf8proc_map(), but also takes a `custom_func` mapping function that is called on each codepoint in `str` before any other transformations (along with a `custom_data` pointer that is passed through to `custom_func`).
- [`db\document\utf8proc_normalize_utf32`](../../docs/core_catalog/bindings/db.lm2#L2295) — Normalizes the sequence of `length` codepoints pointed to by `buffer` in-place (i.e., the result is also stored in `buffer`).
- [`db\document\utf8proc_reencode`](../../docs/core_catalog/bindings/db.lm2#L2300) — Reencodes the sequence of `length` codepoints pointed to by `buffer` UTF-8 data in-place (i.e., the result is also stored in `buffer`).
- [`db\document\utf8proc_tolower`](../../docs/core_catalog/bindings/db.lm2#L3486) — Given a codepoint `c`, return the codepoint of the corresponding lower-case character, if any; otherwise (if there is no lower-case variant, or if `c` is not a valid codepoint) return `c`.
- [`db\document\utf8proc_totitle`](../../docs/core_catalog/bindings/db.lm2#L3491) — Given a codepoint `c`, return the codepoint of the corresponding title-case character, if any; otherwise (if there is no title-case variant, or if `c` is not a valid codepoint) return `c`.
- [`db\document\utf8proc_toupper`](../../docs/core_catalog/bindings/db.lm2#L3496) — Given a codepoint `c`, return the codepoint of the corresponding upper-case character, if any; otherwise (if there is no upper-case variant, or if `c` is not a valid codepoint) return `c`.
- [`db\document\utf8proc_unicode_version`](../../docs/core_catalog/bindings/db.lm2#L3424)
- [`db\document\utf8proc_version`](../../docs/core_catalog/bindings/db.lm2#L3429)

<a id="purpose-runtime"></a>
## Initialization and resources

Initialization and cleanup apply to the driver as a whole. Version queries inspect the driver, while optional-value helpers store a value separately from its presence flag.

| Arguments | Meaning and use |
| --- | --- |
| `opt`, `buf`, `num`, `source`, `copy`, `required_major`, `required_minor`, `required_micro` | An optional object and copied value, random-data buffer or version triple to check. usec specifies a microsecond interval. |

- [`db\document\mongoc_check_version`](../../docs/core_catalog/bindings/db.lm2#L988)
- [`db\document\mongoc_cleanup`](../../docs/core_catalog/bindings/db.lm2#L3279)
- [`db\document\mongoc_get_major_version`](../../docs/core_catalog/bindings/db.lm2#L3354)
- [`db\document\mongoc_get_micro_version`](../../docs/core_catalog/bindings/db.lm2#L3359)
- [`db\document\mongoc_get_minor_version`](../../docs/core_catalog/bindings/db.lm2#L3364)
- [`db\document\mongoc_get_version`](../../docs/core_catalog/bindings/db.lm2#L3369)
- [`db\document\mongoc_init`](../../docs/core_catalog/bindings/db.lm2#L3374)
- [`db\document\mongoc_optional_copy`](../../docs/core_catalog/bindings/db.lm2#L7983)
- [`db\document\mongoc_optional_init`](../../docs/core_catalog/bindings/db.lm2#L6228)
- [`db\document\mongoc_optional_is_set`](../../docs/core_catalog/bindings/db.lm2#L6233)
- [`db\document\mongoc_rand_add`](../../docs/core_catalog/bindings/db.lm2#L1807)
- [`db\document\mongoc_rand_seed`](../../docs/core_catalog/bindings/db.lm2#L1794)
- [`db\document\mongoc_usleep_default_impl`](../../docs/core_catalog/bindings/db.lm2#L1000)

[All operator groups](../operators.en.md)
