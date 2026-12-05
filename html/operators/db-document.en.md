# Document databases

Document databases — the libbson, MongoDB C Driver and utf8proc libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\document`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libbson, MongoDB C Driver and utf8proc | [Help](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L1008) | BSON document construction plus MongoDB client APIs. |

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

- [`db\document\gcp_access_token_destroy`](../../docs/core_catalog/bindings/db.lm2#L18510) — Destroy and zero-fill GCP service account token
- [`db\document\gcp_access_token_from_gcp_server`](../../docs/core_catalog/bindings/db.lm2#L18511) — Attempt to obtain a new GCP service account token from a GCP metadata server.
- [`db\document\gcp_access_token_try_parse_from_json`](../../docs/core_catalog/bindings/db.lm2#L18512) — Try to parse a GCP access token from the metadata server JSON response
- [`db\document\gcp_request_destroy`](../../docs/core_catalog/bindings/db.lm2#L18514) — Destroy an GCP request created with gcp_request_init()
- [`db\document\gcp_request_init`](../../docs/core_catalog/bindings/db.lm2#L18515) — Initialize a new GCP HTTP request
- [`db\document\mcd_azure_access_token_destroy`](../../docs/core_catalog/bindings/db.lm2#L18516) — Destroy and zero-fill an access token object
- [`db\document\mcd_azure_access_token_from_imds`](../../docs/core_catalog/bindings/db.lm2#L18517) — Attempt to obtain a new OAuth2 access token from an Azure IMDS HTTP server.
- [`db\document\mcd_azure_access_token_try_init_from_json_str`](../../docs/core_catalog/bindings/db.lm2#L18518) — Try to parse an Azure access token from an IMDS metadata JSON response
- [`db\document\mcd_azure_imds_request_destroy`](../../docs/core_catalog/bindings/db.lm2#L18519) — Destroy an IMDS request created with mcd_azure_imds_request_init()
- [`db\document\mcd_azure_imds_request_init`](../../docs/core_catalog/bindings/db.lm2#L18520) — Initialize a new IMDS HTTP request
- [`db\document\mongoc_auto_encryption_opts_set_kms_credential_provider_callback`](../../docs/core_catalog/bindings/db.lm2#L18710)
- [`db\document\mongoc_client_encryption_opts_set_kms_credential_provider_callback`](../../docs/core_catalog/bindings/db.lm2#L18905)
- [`db\document\mongoc_client_pool_set_oidc_callback`](../../docs/core_catalog/bindings/db.lm2#L18943)
- [`db\document\mongoc_client_set_oidc_callback`](../../docs/core_catalog/bindings/db.lm2#L18973)
- [`db\document\mongoc_oidc_callback_destroy`](../../docs/core_catalog/bindings/db.lm2#L19152)
- [`db\document\mongoc_oidc_callback_get_fn`](../../docs/core_catalog/bindings/db.lm2#L19153)
- [`db\document\mongoc_oidc_callback_get_user_data`](../../docs/core_catalog/bindings/db.lm2#L19154)
- [`db\document\mongoc_oidc_callback_new`](../../docs/core_catalog/bindings/db.lm2#L19155)
- [`db\document\mongoc_oidc_callback_new_with_user_data`](../../docs/core_catalog/bindings/db.lm2#L19156)
- [`db\document\mongoc_oidc_callback_params_cancel_with_timeout`](../../docs/core_catalog/bindings/db.lm2#L19157)
- [`db\document\mongoc_oidc_callback_params_get_timeout`](../../docs/core_catalog/bindings/db.lm2#L19158)
- [`db\document\mongoc_oidc_callback_params_get_user_data`](../../docs/core_catalog/bindings/db.lm2#L19159)
- [`db\document\mongoc_oidc_callback_params_get_username`](../../docs/core_catalog/bindings/db.lm2#L19160)
- [`db\document\mongoc_oidc_callback_params_get_version`](../../docs/core_catalog/bindings/db.lm2#L19161)
- [`db\document\mongoc_oidc_callback_set_user_data`](../../docs/core_catalog/bindings/db.lm2#L19162)
- [`db\document\mongoc_oidc_credential_destroy`](../../docs/core_catalog/bindings/db.lm2#L19163)
- [`db\document\mongoc_oidc_credential_get_access_token`](../../docs/core_catalog/bindings/db.lm2#L19164)
- [`db\document\mongoc_oidc_credential_get_expires_in`](../../docs/core_catalog/bindings/db.lm2#L19165)
- [`db\document\mongoc_oidc_credential_new`](../../docs/core_catalog/bindings/db.lm2#L19166)
- [`db\document\mongoc_oidc_credential_new_with_expires_in`](../../docs/core_catalog/bindings/db.lm2#L19167)
- [`db\document\mongoc_uri_get_credentials`](../../docs/core_catalog/bindings/db.lm2#L19315)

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

- [`db\document\mongoc_client_find_databases`](../../docs/core_catalog/bindings/db.lm2#L18913)
- [`db\document\mongoc_client_find_databases_with_opts`](../../docs/core_catalog/bindings/db.lm2#L18914)
- [`db\document\mongoc_client_get_database`](../../docs/core_catalog/bindings/db.lm2#L18917)
- [`db\document\mongoc_client_get_database_names`](../../docs/core_catalog/bindings/db.lm2#L18918)
- [`db\document\mongoc_client_get_database_names_with_opts`](../../docs/core_catalog/bindings/db.lm2#L18919)
- [`db\document\mongoc_client_get_default_database`](../../docs/core_catalog/bindings/db.lm2#L18920)
- [`db\document\mongoc_database_add_user`](../../docs/core_catalog/bindings/db.lm2#L19047)
- [`db\document\mongoc_database_command_simple`](../../docs/core_catalog/bindings/db.lm2#L19049)
- [`db\document\mongoc_database_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L19050)
- [`db\document\mongoc_database_copy`](../../docs/core_catalog/bindings/db.lm2#L19051)
- [`db\document\mongoc_database_destroy`](../../docs/core_catalog/bindings/db.lm2#L19053)
- [`db\document\mongoc_database_drop`](../../docs/core_catalog/bindings/db.lm2#L19054)
- [`db\document\mongoc_database_drop_with_opts`](../../docs/core_catalog/bindings/db.lm2#L19055)
- [`db\document\mongoc_database_get_name`](../../docs/core_catalog/bindings/db.lm2#L19059)
- [`db\document\mongoc_database_read_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L19064)
- [`db\document\mongoc_database_read_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L19065)
- [`db\document\mongoc_database_remove_all_users`](../../docs/core_catalog/bindings/db.lm2#L19066)
- [`db\document\mongoc_database_remove_user`](../../docs/core_catalog/bindings/db.lm2#L19067)
- [`db\document\mongoc_database_watch`](../../docs/core_catalog/bindings/db.lm2#L19071)
- [`db\document\mongoc_database_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L19072)
- [`db\document\mongoc_uri_get_database`](../../docs/core_catalog/bindings/db.lm2#L19316)
- [`db\document\mongoc_uri_set_database`](../../docs/core_catalog/bindings/db.lm2#L19347)

<a id="purpose-values"></a>
## Documents and values

BCON builds BSON from a sequence of field descriptions. Nested documents and arrays have their own boundaries, while helper checks identify the types of supplied values.

| Arguments | Meaning and use |
| --- | --- |
| `_t`, `bson`, `ctx`, `varargs`, `opt`, `val`, `va`, `ap` | BCON takes a document, construction context and a sequence of markers and values. Each marker determines how to read the next argument; ctx retains nesting. |

- [`db\document\bcon_append`](../../docs/core_catalog/bindings/db.lm2#L18476)
- [`db\document\bcon_append_ctx`](../../docs/core_catalog/bindings/db.lm2#L18477)
- [`db\document\bcon_append_ctx_init`](../../docs/core_catalog/bindings/db.lm2#L18478)
- [`db\document\bcon_append_ctx_va`](../../docs/core_catalog/bindings/db.lm2#L18479)
- [`db\document\bcon_ensure_bool`](../../docs/core_catalog/bindings/db.lm2#L18480)
- [`db\document\bcon_ensure_bool_ptr`](../../docs/core_catalog/bindings/db.lm2#L18481)
- [`db\document\bcon_ensure_bson_iter_ptr`](../../docs/core_catalog/bindings/db.lm2#L18482)
- [`db\document\bcon_ensure_bson_ptr`](../../docs/core_catalog/bindings/db.lm2#L18483)
- [`db\document\bcon_ensure_bson_type`](../../docs/core_catalog/bindings/db.lm2#L18484)
- [`db\document\bcon_ensure_const_bson_iter_ptr`](../../docs/core_catalog/bindings/db.lm2#L18485)
- [`db\document\bcon_ensure_const_bson_ptr`](../../docs/core_catalog/bindings/db.lm2#L18486)
- [`db\document\bcon_ensure_const_char_ptr`](../../docs/core_catalog/bindings/db.lm2#L18487)
- [`db\document\bcon_ensure_const_char_ptr_ptr`](../../docs/core_catalog/bindings/db.lm2#L18488)
- [`db\document\bcon_ensure_const_decimal128_ptr`](../../docs/core_catalog/bindings/db.lm2#L18489)
- [`db\document\bcon_ensure_const_oid_ptr`](../../docs/core_catalog/bindings/db.lm2#L18490)
- [`db\document\bcon_ensure_const_oid_ptr_ptr`](../../docs/core_catalog/bindings/db.lm2#L18491)
- [`db\document\bcon_ensure_const_uint8_ptr`](../../docs/core_catalog/bindings/db.lm2#L18492)
- [`db\document\bcon_ensure_const_uint8_ptr_ptr`](../../docs/core_catalog/bindings/db.lm2#L18493)
- [`db\document\bcon_ensure_double`](../../docs/core_catalog/bindings/db.lm2#L18494)
- [`db\document\bcon_ensure_double_ptr`](../../docs/core_catalog/bindings/db.lm2#L18495)
- [`db\document\bcon_ensure_int32`](../../docs/core_catalog/bindings/db.lm2#L18496)
- [`db\document\bcon_ensure_int32_ptr`](../../docs/core_catalog/bindings/db.lm2#L18497)
- [`db\document\bcon_ensure_int64`](../../docs/core_catalog/bindings/db.lm2#L18498)
- [`db\document\bcon_ensure_int64_ptr`](../../docs/core_catalog/bindings/db.lm2#L18499)
- [`db\document\bcon_ensure_subtype`](../../docs/core_catalog/bindings/db.lm2#L18500)
- [`db\document\bcon_ensure_subtype_ptr`](../../docs/core_catalog/bindings/db.lm2#L18501)
- [`db\document\bcon_ensure_uint32`](../../docs/core_catalog/bindings/db.lm2#L18502)
- [`db\document\bcon_ensure_uint32_ptr`](../../docs/core_catalog/bindings/db.lm2#L18503)
- [`db\document\bcon_extract`](../../docs/core_catalog/bindings/db.lm2#L18504)
- [`db\document\bcon_extract_ctx`](../../docs/core_catalog/bindings/db.lm2#L18505)
- [`db\document\bcon_extract_ctx_init`](../../docs/core_catalog/bindings/db.lm2#L18506)
- [`db\document\bcon_extract_ctx_va`](../../docs/core_catalog/bindings/db.lm2#L18507)
- [`db\document\bcon_extract_va`](../../docs/core_catalog/bindings/db.lm2#L18508)
- [`db\document\bcon_new`](../../docs/core_catalog/bindings/db.lm2#L18509)
- [`db\document\mongoc_optional_set_value`](../../docs/core_catalog/bindings/db.lm2#L19171)
- [`db\document\mongoc_optional_value`](../../docs/core_catalog/bindings/db.lm2#L19172)

<a id="purpose-cursor"></a>
## Cursors and change streams

A cursor yields result documents one at a time. A change stream yields change events and a resume token. Cursor identifiers inside wire messages are a separate protocol representation.

| Arguments | Meaning and use |
| --- | --- |
| `cursor`, `rpc`, `client` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `reply` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `cursor_id`, `server_id`, `cursor_ids`, `number_of_cursor_ids`, `batch_size`, `limit`, `max_await_time_ms` | Cursor/server identifiers and read limits: batch size, total limit and wait time in milliseconds. cursor_ids is accompanied by its element count. |
| `arg1`, `arg2`, `bson`, `reply`, `opts` | In mongoc_change_stream_next, arg1 is the change stream and arg2 receives the next BSON document reference. mongoc_cursor_next names these roles cursor and bson; the reading object retains document ownership. |

- [`db\document\mcd_rpc_op_get_more_get_cursor_id`](../../docs/core_catalog/bindings/db.lm2#L18557)
- [`db\document\mcd_rpc_op_get_more_set_cursor_id`](../../docs/core_catalog/bindings/db.lm2#L18560)
- [`db\document\mcd_rpc_op_kill_cursors_get_cursor_ids`](../../docs/core_catalog/bindings/db.lm2#L18570)
- [`db\document\mcd_rpc_op_kill_cursors_get_number_of_cursor_ids`](../../docs/core_catalog/bindings/db.lm2#L18571)
- [`db\document\mcd_rpc_op_kill_cursors_set_cursor_ids`](../../docs/core_catalog/bindings/db.lm2#L18572)
- [`db\document\mcd_rpc_op_reply_get_cursor_id`](../../docs/core_catalog/bindings/db.lm2#L18602)
- [`db\document\mcd_rpc_op_reply_set_cursor_id`](../../docs/core_catalog/bindings/db.lm2#L18608)
- [`db\document\mongoc_change_stream_destroy`](../../docs/core_catalog/bindings/db.lm2#L18812)
- [`db\document\mongoc_change_stream_get_resume_token`](../../docs/core_catalog/bindings/db.lm2#L18814)
- [`db\document\mongoc_change_stream_next`](../../docs/core_catalog/bindings/db.lm2#L18815)
- [`db\document\mongoc_cursor_clone`](../../docs/core_catalog/bindings/db.lm2#L19027)
- [`db\document\mongoc_cursor_current`](../../docs/core_catalog/bindings/db.lm2#L19028)
- [`db\document\mongoc_cursor_destroy`](../../docs/core_catalog/bindings/db.lm2#L19029)
- [`db\document\mongoc_cursor_get_batch_size`](../../docs/core_catalog/bindings/db.lm2#L19032)
- [`db\document\mongoc_cursor_get_hint`](../../docs/core_catalog/bindings/db.lm2#L19033)
- [`db\document\mongoc_cursor_get_host`](../../docs/core_catalog/bindings/db.lm2#L19034)
- [`db\document\mongoc_cursor_get_id`](../../docs/core_catalog/bindings/db.lm2#L19035)
- [`db\document\mongoc_cursor_get_limit`](../../docs/core_catalog/bindings/db.lm2#L19036)
- [`db\document\mongoc_cursor_get_max_await_time_ms`](../../docs/core_catalog/bindings/db.lm2#L19037)
- [`db\document\mongoc_cursor_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L19038)
- [`db\document\mongoc_cursor_more`](../../docs/core_catalog/bindings/db.lm2#L19039)
- [`db\document\mongoc_cursor_new_from_command_reply_with_opts`](../../docs/core_catalog/bindings/db.lm2#L19040)
- [`db\document\mongoc_cursor_next`](../../docs/core_catalog/bindings/db.lm2#L19041)
- [`db\document\mongoc_cursor_set_batch_size`](../../docs/core_catalog/bindings/db.lm2#L19042)
- [`db\document\mongoc_cursor_set_hint`](../../docs/core_catalog/bindings/db.lm2#L19043)
- [`db\document\mongoc_cursor_set_limit`](../../docs/core_catalog/bindings/db.lm2#L19044)
- [`db\document\mongoc_cursor_set_max_await_time_ms`](../../docs/core_catalog/bindings/db.lm2#L19045)
- [`db\document\mongoc_cursor_set_server_id`](../../docs/core_catalog/bindings/db.lm2#L19046)

<a id="purpose-files"></a>
## Streaming file storage

GridFS stores file chunks in MongoDB collections. Upload and download streams transfer bytes, while file objects expose names, sizes and metadata; complete streams and release objects explicitly.

| Arguments | Meaning and use |
| --- | --- |
| `file`, `gridfs`, `bucket`, `db`, `stream`, `client` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opts`, `file_id`, `filename`, `filter`, `opt`, `source`, `iov`, `iovcnt` | A file identifier/name, GridFS filter or transfer source/destination. iov is an array of buffers, and iovcnt is its length. |
| `timeout_msec`, `min_bytes`, `delta`, `whence` | Wait limit in milliseconds and minimum read size. delta and whence specify a file-position change. |

- [`db\document\mongoc_client_get_gridfs`](../../docs/core_catalog/bindings/db.lm2#L18921)
- [`db\document\mongoc_gridfs_bucket_abort_upload`](../../docs/core_catalog/bindings/db.lm2#L19094)
- [`db\document\mongoc_gridfs_bucket_delete_by_id`](../../docs/core_catalog/bindings/db.lm2#L19095)
- [`db\document\mongoc_gridfs_bucket_destroy`](../../docs/core_catalog/bindings/db.lm2#L19096)
- [`db\document\mongoc_gridfs_bucket_download_to_stream`](../../docs/core_catalog/bindings/db.lm2#L19097)
- [`db\document\mongoc_gridfs_bucket_find`](../../docs/core_catalog/bindings/db.lm2#L19098)
- [`db\document\mongoc_gridfs_bucket_new`](../../docs/core_catalog/bindings/db.lm2#L19099)
- [`db\document\mongoc_gridfs_bucket_open_download_stream`](../../docs/core_catalog/bindings/db.lm2#L19100)
- [`db\document\mongoc_gridfs_bucket_open_upload_stream`](../../docs/core_catalog/bindings/db.lm2#L19101)
- [`db\document\mongoc_gridfs_bucket_open_upload_stream_with_id`](../../docs/core_catalog/bindings/db.lm2#L19102)
- [`db\document\mongoc_gridfs_bucket_upload_from_stream`](../../docs/core_catalog/bindings/db.lm2#L19104)
- [`db\document\mongoc_gridfs_bucket_upload_from_stream_with_id`](../../docs/core_catalog/bindings/db.lm2#L19105)
- [`db\document\mongoc_gridfs_create_file`](../../docs/core_catalog/bindings/db.lm2#L19106)
- [`db\document\mongoc_gridfs_create_file_from_stream`](../../docs/core_catalog/bindings/db.lm2#L19107)
- [`db\document\mongoc_gridfs_destroy`](../../docs/core_catalog/bindings/db.lm2#L19108)
- [`db\document\mongoc_gridfs_drop`](../../docs/core_catalog/bindings/db.lm2#L19109)
- [`db\document\mongoc_gridfs_file_destroy`](../../docs/core_catalog/bindings/db.lm2#L19110)
- [`db\document\mongoc_gridfs_file_get_aliases`](../../docs/core_catalog/bindings/db.lm2#L19112)
- [`db\document\mongoc_gridfs_file_get_chunk_size`](../../docs/core_catalog/bindings/db.lm2#L19113)
- [`db\document\mongoc_gridfs_file_get_content_type`](../../docs/core_catalog/bindings/db.lm2#L19114)
- [`db\document\mongoc_gridfs_file_get_filename`](../../docs/core_catalog/bindings/db.lm2#L19115)
- [`db\document\mongoc_gridfs_file_get_id`](../../docs/core_catalog/bindings/db.lm2#L19116)
- [`db\document\mongoc_gridfs_file_get_length`](../../docs/core_catalog/bindings/db.lm2#L19117)
- [`db\document\mongoc_gridfs_file_get_md5`](../../docs/core_catalog/bindings/db.lm2#L19118)
- [`db\document\mongoc_gridfs_file_get_metadata`](../../docs/core_catalog/bindings/db.lm2#L19119)
- [`db\document\mongoc_gridfs_file_get_upload_date`](../../docs/core_catalog/bindings/db.lm2#L19120)
- [`db\document\mongoc_gridfs_file_list_destroy`](../../docs/core_catalog/bindings/db.lm2#L19121)
- [`db\document\mongoc_gridfs_file_list_next`](../../docs/core_catalog/bindings/db.lm2#L19123)
- [`db\document\mongoc_gridfs_file_readv`](../../docs/core_catalog/bindings/db.lm2#L19124)
- [`db\document\mongoc_gridfs_file_remove`](../../docs/core_catalog/bindings/db.lm2#L19125)
- [`db\document\mongoc_gridfs_file_save`](../../docs/core_catalog/bindings/db.lm2#L19126)
- [`db\document\mongoc_gridfs_file_seek`](../../docs/core_catalog/bindings/db.lm2#L19127)
- [`db\document\mongoc_gridfs_file_set_aliases`](../../docs/core_catalog/bindings/db.lm2#L19128)
- [`db\document\mongoc_gridfs_file_set_content_type`](../../docs/core_catalog/bindings/db.lm2#L19129)
- [`db\document\mongoc_gridfs_file_set_filename`](../../docs/core_catalog/bindings/db.lm2#L19130)
- [`db\document\mongoc_gridfs_file_set_id`](../../docs/core_catalog/bindings/db.lm2#L19131)
- [`db\document\mongoc_gridfs_file_set_md5`](../../docs/core_catalog/bindings/db.lm2#L19132)
- [`db\document\mongoc_gridfs_file_set_metadata`](../../docs/core_catalog/bindings/db.lm2#L19133)
- [`db\document\mongoc_gridfs_file_tell`](../../docs/core_catalog/bindings/db.lm2#L19134)
- [`db\document\mongoc_gridfs_file_writev`](../../docs/core_catalog/bindings/db.lm2#L19135)
- [`db\document\mongoc_gridfs_find_one_by_filename`](../../docs/core_catalog/bindings/db.lm2#L19136)
- [`db\document\mongoc_gridfs_find_one_with_opts`](../../docs/core_catalog/bindings/db.lm2#L19137)
- [`db\document\mongoc_gridfs_find_with_opts`](../../docs/core_catalog/bindings/db.lm2#L19138)
- [`db\document\mongoc_gridfs_get_chunks`](../../docs/core_catalog/bindings/db.lm2#L19139)
- [`db\document\mongoc_gridfs_get_files`](../../docs/core_catalog/bindings/db.lm2#L19140)
- [`db\document\mongoc_gridfs_remove_by_filename`](../../docs/core_catalog/bindings/db.lm2#L19141)
- [`db\document\mongoc_stream_gridfs_new`](../../docs/core_catalog/bindings/db.lm2#L19257)

<a id="purpose-unicode"></a>
## Unicode and text normalization

utf8proc decodes UTF-8, classifies code points and normalizes text. NFC and NFD differ in composition; NFKC and NFKD additionally apply compatibility mappings.

| Arguments | Meaning and use |
| --- | --- |
| `str`, `strlen`, `buffer`, `bufsize`, `length`, `dst`, `dstptr` | Input text with its length and storage for converted text/code points. utf8proc UTF-8 lengths count bytes; UTF-32 buffer lengths count code points. |
| `codepoint`, `options`, `c`, `codepoint1`, `codepoint2`, `custom_func`, `custom_data`, `state` | Code points, conversion flags and boundary-detection state. custom_func receives a code point and custom_data for a custom mapping. |

- [`db\document\utf8proc_NFC`](../../docs/core_catalog/bindings/db.lm2#L19381)
- [`db\document\utf8proc_NFD`](../../docs/core_catalog/bindings/db.lm2#L19382)
- [`db\document\utf8proc_NFKC`](../../docs/core_catalog/bindings/db.lm2#L19383) — NFKC normalization (UTF8PROC_COMPOSE and UTF8PROC_COMPAT).
- [`db\document\utf8proc_NFKC_Casefold`](../../docs/core_catalog/bindings/db.lm2#L19384) — NFKC_Casefold normalization (UTF8PROC_COMPOSE and UTF8PROC_COMPAT and UTF8PROC_CASEFOLD and UTF8PROC_IGNORE).
- [`db\document\utf8proc_NFKD`](../../docs/core_catalog/bindings/db.lm2#L19385) — NFKD normalization (UTF8PROC_DECOMPOSE and UTF8PROC_COMPAT).
- [`db\document\utf8proc_category`](../../docs/core_catalog/bindings/db.lm2#L19386)
- [`db\document\utf8proc_category_string`](../../docs/core_catalog/bindings/db.lm2#L19387)
- [`db\document\utf8proc_charwidth`](../../docs/core_catalog/bindings/db.lm2#L19388) — Given a codepoint, return a character width analogous to `wcwidth(codepoint)`, except that a width of 0 is returned for non-printable codepoints instead of -1 as in `wcwidth`.
- [`db\document\utf8proc_charwidth_ambiguous`](../../docs/core_catalog/bindings/db.lm2#L19389) — Given a codepoint, return whether it has East Asian width class A (Ambiguous)
- [`db\document\utf8proc_codepoint_valid`](../../docs/core_catalog/bindings/db.lm2#L19390) — Check if a codepoint is valid (regardless of whether it has been assigned a value by the current Unicode standard).
- [`db\document\utf8proc_decompose`](../../docs/core_catalog/bindings/db.lm2#L19391) — The same as utf8proc_decompose_char(), but acts on a whole UTF-8 string and orders the decomposed sequences correctly.
- [`db\document\utf8proc_decompose_char`](../../docs/core_catalog/bindings/db.lm2#L19392) — Decompose a codepoint into an array of codepoints.
- [`db\document\utf8proc_decompose_custom`](../../docs/core_catalog/bindings/db.lm2#L19393) — The same as utf8proc_decompose(), but also takes a `custom_func` mapping function that is called on each codepoint in `str` before any other transformations (along with a `custom_data` pointer that is passed through to `custom_func`).
- [`db\document\utf8proc_encode_char`](../../docs/core_catalog/bindings/db.lm2#L19394) — Encodes the codepoint as an UTF-8 string in the byte array pointed to by `dst`.
- [`db\document\utf8proc_errmsg`](../../docs/core_catalog/bindings/db.lm2#L19395)
- [`db\document\utf8proc_get_property`](../../docs/core_catalog/bindings/db.lm2#L19396) — Look up the properties for a given codepoint.
- [`db\document\utf8proc_grapheme_break`](../../docs/core_catalog/bindings/db.lm2#L19397) — Same as utf8proc_grapheme_break_stateful(), except without support for the Unicode 9 additions to the algorithm.
- [`db\document\utf8proc_grapheme_break_stateful`](../../docs/core_catalog/bindings/db.lm2#L19398) — Given a pair of consecutive codepoints, return whether a grapheme break is permitted between them (as defined by the extended grapheme clusters in UAX#29).
- [`db\document\utf8proc_islower`](../../docs/core_catalog/bindings/db.lm2#L19399) — Given a codepoint `c`, return `1` if the codepoint corresponds to a lower-case character and `0` otherwise.
- [`db\document\utf8proc_isupper`](../../docs/core_catalog/bindings/db.lm2#L19400) — Given a codepoint `c`, return `1` if the codepoint corresponds to an upper-case character and `0` otherwise.
- [`db\document\utf8proc_iterate`](../../docs/core_catalog/bindings/db.lm2#L19401) — Reads a single codepoint from the UTF-8 sequence being pointed to by `str`.
- [`db\document\utf8proc_map`](../../docs/core_catalog/bindings/db.lm2#L19402) — Maps the given UTF-8 string pointed to by `str` to a new UTF-8 string, allocated dynamically by `malloc` and returned via `dstptr`.
- [`db\document\utf8proc_map_custom`](../../docs/core_catalog/bindings/db.lm2#L19403) — Like utf8proc_map(), but also takes a `custom_func` mapping function that is called on each codepoint in `str` before any other transformations (along with a `custom_data` pointer that is passed through to `custom_func`).
- [`db\document\utf8proc_normalize_utf32`](../../docs/core_catalog/bindings/db.lm2#L19404) — Normalizes the sequence of `length` codepoints pointed to by `buffer` in-place (i.e., the result is also stored in `buffer`).
- [`db\document\utf8proc_reencode`](../../docs/core_catalog/bindings/db.lm2#L19405) — Reencodes the sequence of `length` codepoints pointed to by `buffer` UTF-8 data in-place (i.e., the result is also stored in `buffer`).
- [`db\document\utf8proc_tolower`](../../docs/core_catalog/bindings/db.lm2#L19406) — Given a codepoint `c`, return the codepoint of the corresponding lower-case character, if any; otherwise (if there is no lower-case variant, or if `c` is not a valid codepoint) return `c`.
- [`db\document\utf8proc_totitle`](../../docs/core_catalog/bindings/db.lm2#L19407) — Given a codepoint `c`, return the codepoint of the corresponding title-case character, if any; otherwise (if there is no title-case variant, or if `c` is not a valid codepoint) return `c`.
- [`db\document\utf8proc_toupper`](../../docs/core_catalog/bindings/db.lm2#L19408) — Given a codepoint `c`, return the codepoint of the corresponding upper-case character, if any; otherwise (if there is no upper-case variant, or if `c` is not a valid codepoint) return `c`.
- [`db\document\utf8proc_unicode_version`](../../docs/core_catalog/bindings/db.lm2#L19409)
- [`db\document\utf8proc_version`](../../docs/core_catalog/bindings/db.lm2#L19410)

<a id="purpose-runtime"></a>
## Initialization and resources

Initialization and cleanup apply to the driver as a whole. Version queries inspect the driver, while optional-value helpers store a value separately from its presence flag.

| Arguments | Meaning and use |
| --- | --- |
| `opt`, `buf`, `num`, `source`, `copy`, `required_major`, `required_minor`, `required_micro` | An optional object and copied value, random-data buffer or version triple to check. usec specifies a microsecond interval. |

- [`db\document\mongoc_check_version`](../../docs/core_catalog/bindings/db.lm2#L18816)
- [`db\document\mongoc_cleanup`](../../docs/core_catalog/bindings/db.lm2#L18817)
- [`db\document\mongoc_get_major_version`](../../docs/core_catalog/bindings/db.lm2#L19090)
- [`db\document\mongoc_get_micro_version`](../../docs/core_catalog/bindings/db.lm2#L19091)
- [`db\document\mongoc_get_minor_version`](../../docs/core_catalog/bindings/db.lm2#L19092)
- [`db\document\mongoc_get_version`](../../docs/core_catalog/bindings/db.lm2#L19093)
- [`db\document\mongoc_init`](../../docs/core_catalog/bindings/db.lm2#L19145)
- [`db\document\mongoc_optional_copy`](../../docs/core_catalog/bindings/db.lm2#L19168)
- [`db\document\mongoc_optional_init`](../../docs/core_catalog/bindings/db.lm2#L19169)
- [`db\document\mongoc_optional_is_set`](../../docs/core_catalog/bindings/db.lm2#L19170)
- [`db\document\mongoc_rand_add`](../../docs/core_catalog/bindings/db.lm2#L19173)
- [`db\document\mongoc_rand_seed`](../../docs/core_catalog/bindings/db.lm2#L19174)
- [`db\document\mongoc_usleep_default_impl`](../../docs/core_catalog/bindings/db.lm2#L19360)

[All operator groups](../operators.en.md)
