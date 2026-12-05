# Document databases

Document databases — the libbson, MongoDB C Driver and utf8proc libraries.

[All operator groups](../operators.en.md)

Group: `db\document`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libbson, MongoDB C Driver and utf8proc | [Help](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Adapters](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3) | BSON document construction plus MongoDB client APIs. |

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

- `db\document\gcp_access_token_destroy` — Destroy and zero-fill GCP service account token
- `db\document\gcp_access_token_from_gcp_server` — Attempt to obtain a new GCP service account token from a GCP metadata server.
- `db\document\gcp_access_token_try_parse_from_json` — Try to parse a GCP access token from the metadata server JSON response
- `db\document\gcp_request_destroy` — Destroy an GCP request created with gcp_request_init()
- `db\document\gcp_request_init` — Initialize a new GCP HTTP request
- `db\document\mcd_azure_access_token_destroy` — Destroy and zero-fill an access token object
- `db\document\mcd_azure_access_token_from_imds` — Attempt to obtain a new OAuth2 access token from an Azure IMDS HTTP server.
- `db\document\mcd_azure_access_token_try_init_from_json_str` — Try to parse an Azure access token from an IMDS metadata JSON response
- `db\document\mcd_azure_imds_request_destroy` — Destroy an IMDS request created with mcd_azure_imds_request_init()
- `db\document\mcd_azure_imds_request_init` — Initialize a new IMDS HTTP request
- `db\document\mongoc_auto_encryption_opts_set_kms_credential_provider_callback`
- `db\document\mongoc_client_encryption_opts_set_kms_credential_provider_callback`
- `db\document\mongoc_client_pool_set_oidc_callback`
- `db\document\mongoc_client_set_oidc_callback`
- `db\document\mongoc_oidc_callback_destroy`
- `db\document\mongoc_oidc_callback_get_fn`
- `db\document\mongoc_oidc_callback_get_user_data`
- `db\document\mongoc_oidc_callback_new`
- `db\document\mongoc_oidc_callback_new_with_user_data`
- `db\document\mongoc_oidc_callback_params_cancel_with_timeout`
- `db\document\mongoc_oidc_callback_params_get_timeout`
- `db\document\mongoc_oidc_callback_params_get_user_data`
- `db\document\mongoc_oidc_callback_params_get_username`
- `db\document\mongoc_oidc_callback_params_get_version`
- `db\document\mongoc_oidc_callback_set_user_data`
- `db\document\mongoc_oidc_credential_destroy`
- `db\document\mongoc_oidc_credential_get_access_token`
- `db\document\mongoc_oidc_credential_get_expires_in`
- `db\document\mongoc_oidc_credential_new`
- `db\document\mongoc_oidc_credential_new_with_expires_in`
- `db\document\mongoc_uri_get_credentials`

<a id="purpose-databases"></a>
## Databases

Obtain a database object from a client by name. Use it for commands, collection discovery and metadata; destroying the client-side object is separate from dropping the server-side database.

- `db\document\mongoc_client_find_databases`
- `db\document\mongoc_client_find_databases_with_opts`
- `db\document\mongoc_client_get_database`
- `db\document\mongoc_client_get_database_names`
- `db\document\mongoc_client_get_database_names_with_opts`
- `db\document\mongoc_client_get_default_database`
- `db\document\mongoc_database_add_user`
- `db\document\mongoc_database_command_simple`
- `db\document\mongoc_database_command_with_opts`
- `db\document\mongoc_database_copy`
- `db\document\mongoc_database_destroy`
- `db\document\mongoc_database_drop`
- `db\document\mongoc_database_drop_with_opts`
- `db\document\mongoc_database_get_name`
- `db\document\mongoc_database_read_command_with_opts`
- `db\document\mongoc_database_read_write_command_with_opts`
- `db\document\mongoc_database_remove_all_users`
- `db\document\mongoc_database_remove_user`
- `db\document\mongoc_database_watch`
- `db\document\mongoc_database_write_command_with_opts`
- `db\document\mongoc_uri_get_database`
- `db\document\mongoc_uri_set_database`

<a id="purpose-values"></a>
## Documents and values

BCON builds BSON from a sequence of field descriptions. Nested documents and arrays have their own boundaries, while helper checks identify the types of supplied values.

- `db\document\bcon_append`
- `db\document\bcon_append_ctx`
- `db\document\bcon_append_ctx_init`
- `db\document\bcon_append_ctx_va`
- `db\document\bcon_ensure_bool`
- `db\document\bcon_ensure_bool_ptr`
- `db\document\bcon_ensure_bson_iter_ptr`
- `db\document\bcon_ensure_bson_ptr`
- `db\document\bcon_ensure_bson_type`
- `db\document\bcon_ensure_const_bson_iter_ptr`
- `db\document\bcon_ensure_const_bson_ptr`
- `db\document\bcon_ensure_const_char_ptr`
- `db\document\bcon_ensure_const_char_ptr_ptr`
- `db\document\bcon_ensure_const_decimal128_ptr`
- `db\document\bcon_ensure_const_oid_ptr`
- `db\document\bcon_ensure_const_oid_ptr_ptr`
- `db\document\bcon_ensure_const_uint8_ptr`
- `db\document\bcon_ensure_const_uint8_ptr_ptr`
- `db\document\bcon_ensure_double`
- `db\document\bcon_ensure_double_ptr`
- `db\document\bcon_ensure_int32`
- `db\document\bcon_ensure_int32_ptr`
- `db\document\bcon_ensure_int64`
- `db\document\bcon_ensure_int64_ptr`
- `db\document\bcon_ensure_subtype`
- `db\document\bcon_ensure_subtype_ptr`
- `db\document\bcon_ensure_uint32`
- `db\document\bcon_ensure_uint32_ptr`
- `db\document\bcon_extract`
- `db\document\bcon_extract_ctx`
- `db\document\bcon_extract_ctx_init`
- `db\document\bcon_extract_ctx_va`
- `db\document\bcon_extract_va`
- `db\document\bcon_new`
- `db\document\mongoc_optional_set_value`
- `db\document\mongoc_optional_value`

<a id="purpose-cursor"></a>
## Cursors and change streams

A cursor yields result documents one at a time. A change stream yields change events and a resume token. Cursor identifiers inside wire messages are a separate protocol representation.

- `db\document\mcd_rpc_op_get_more_get_cursor_id`
- `db\document\mcd_rpc_op_get_more_set_cursor_id`
- `db\document\mcd_rpc_op_kill_cursors_get_cursor_ids`
- `db\document\mcd_rpc_op_kill_cursors_get_number_of_cursor_ids`
- `db\document\mcd_rpc_op_kill_cursors_set_cursor_ids`
- `db\document\mcd_rpc_op_reply_get_cursor_id`
- `db\document\mcd_rpc_op_reply_set_cursor_id`
- `db\document\mongoc_change_stream_destroy`
- `db\document\mongoc_change_stream_get_resume_token`
- `db\document\mongoc_change_stream_next`
- `db\document\mongoc_cursor_clone`
- `db\document\mongoc_cursor_current`
- `db\document\mongoc_cursor_destroy`
- `db\document\mongoc_cursor_get_batch_size`
- `db\document\mongoc_cursor_get_hint`
- `db\document\mongoc_cursor_get_host`
- `db\document\mongoc_cursor_get_id`
- `db\document\mongoc_cursor_get_limit`
- `db\document\mongoc_cursor_get_max_await_time_ms`
- `db\document\mongoc_cursor_get_server_id`
- `db\document\mongoc_cursor_more`
- `db\document\mongoc_cursor_new_from_command_reply_with_opts`
- `db\document\mongoc_cursor_next`
- `db\document\mongoc_cursor_set_batch_size`
- `db\document\mongoc_cursor_set_hint`
- `db\document\mongoc_cursor_set_limit`
- `db\document\mongoc_cursor_set_max_await_time_ms`
- `db\document\mongoc_cursor_set_server_id`

<a id="purpose-files"></a>
## Streaming file storage

GridFS stores file chunks in MongoDB collections. Upload and download streams transfer bytes, while file objects expose names, sizes and metadata; complete streams and release objects explicitly.

- `db\document\mongoc_client_get_gridfs`
- `db\document\mongoc_gridfs_bucket_abort_upload`
- `db\document\mongoc_gridfs_bucket_delete_by_id`
- `db\document\mongoc_gridfs_bucket_destroy`
- `db\document\mongoc_gridfs_bucket_download_to_stream`
- `db\document\mongoc_gridfs_bucket_find`
- `db\document\mongoc_gridfs_bucket_new`
- `db\document\mongoc_gridfs_bucket_open_download_stream`
- `db\document\mongoc_gridfs_bucket_open_upload_stream`
- `db\document\mongoc_gridfs_bucket_open_upload_stream_with_id`
- `db\document\mongoc_gridfs_bucket_upload_from_stream`
- `db\document\mongoc_gridfs_bucket_upload_from_stream_with_id`
- `db\document\mongoc_gridfs_create_file`
- `db\document\mongoc_gridfs_create_file_from_stream`
- `db\document\mongoc_gridfs_destroy`
- `db\document\mongoc_gridfs_drop`
- `db\document\mongoc_gridfs_file_destroy`
- `db\document\mongoc_gridfs_file_get_aliases`
- `db\document\mongoc_gridfs_file_get_chunk_size`
- `db\document\mongoc_gridfs_file_get_content_type`
- `db\document\mongoc_gridfs_file_get_filename`
- `db\document\mongoc_gridfs_file_get_id`
- `db\document\mongoc_gridfs_file_get_length`
- `db\document\mongoc_gridfs_file_get_md5`
- `db\document\mongoc_gridfs_file_get_metadata`
- `db\document\mongoc_gridfs_file_get_upload_date`
- `db\document\mongoc_gridfs_file_list_destroy`
- `db\document\mongoc_gridfs_file_list_next`
- `db\document\mongoc_gridfs_file_readv`
- `db\document\mongoc_gridfs_file_remove`
- `db\document\mongoc_gridfs_file_save`
- `db\document\mongoc_gridfs_file_seek`
- `db\document\mongoc_gridfs_file_set_aliases`
- `db\document\mongoc_gridfs_file_set_content_type`
- `db\document\mongoc_gridfs_file_set_filename`
- `db\document\mongoc_gridfs_file_set_id`
- `db\document\mongoc_gridfs_file_set_md5`
- `db\document\mongoc_gridfs_file_set_metadata`
- `db\document\mongoc_gridfs_file_tell`
- `db\document\mongoc_gridfs_file_writev`
- `db\document\mongoc_gridfs_find_one_by_filename`
- `db\document\mongoc_gridfs_find_one_with_opts`
- `db\document\mongoc_gridfs_find_with_opts`
- `db\document\mongoc_gridfs_get_chunks`
- `db\document\mongoc_gridfs_get_files`
- `db\document\mongoc_gridfs_remove_by_filename`
- `db\document\mongoc_stream_gridfs_new`

<a id="purpose-unicode"></a>
## Unicode and text normalization

utf8proc decodes UTF-8, classifies code points and normalizes text. NFC and NFD differ in composition; NFKC and NFKD additionally apply compatibility mappings.

- `db\document\utf8proc_NFC`
- `db\document\utf8proc_NFD`
- `db\document\utf8proc_NFKC` — NFKC normalization (UTF8PROC_COMPOSE and UTF8PROC_COMPAT).
- `db\document\utf8proc_NFKC_Casefold` — NFKC_Casefold normalization (UTF8PROC_COMPOSE and UTF8PROC_COMPAT and UTF8PROC_CASEFOLD and UTF8PROC_IGNORE).
- `db\document\utf8proc_NFKD` — NFKD normalization (UTF8PROC_DECOMPOSE and UTF8PROC_COMPAT).
- `db\document\utf8proc_category`
- `db\document\utf8proc_category_string`
- `db\document\utf8proc_charwidth` — Given a codepoint, return a character width analogous to `wcwidth(codepoint)`, except that a width of 0 is returned for non-printable codepoints instead of -1 as in `wcwidth`.
- `db\document\utf8proc_charwidth_ambiguous` — Given a codepoint, return whether it has East Asian width class A (Ambiguous)
- `db\document\utf8proc_codepoint_valid` — Check if a codepoint is valid (regardless of whether it has been assigned a value by the current Unicode standard).
- `db\document\utf8proc_decompose` — The same as utf8proc_decompose_char(), but acts on a whole UTF-8 string and orders the decomposed sequences correctly.
- `db\document\utf8proc_decompose_char` — Decompose a codepoint into an array of codepoints.
- `db\document\utf8proc_decompose_custom` — The same as utf8proc_decompose(), but also takes a `custom_func` mapping function that is called on each codepoint in `str` before any other transformations (along with a `custom_data` pointer that is passed through to `custom_func`).
- `db\document\utf8proc_encode_char` — Encodes the codepoint as an UTF-8 string in the byte array pointed to by `dst`.
- `db\document\utf8proc_errmsg`
- `db\document\utf8proc_get_property` — Look up the properties for a given codepoint.
- `db\document\utf8proc_grapheme_break` — Same as utf8proc_grapheme_break_stateful(), except without support for the Unicode 9 additions to the algorithm.
- `db\document\utf8proc_grapheme_break_stateful` — Given a pair of consecutive codepoints, return whether a grapheme break is permitted between them (as defined by the extended grapheme clusters in UAX#29).
- `db\document\utf8proc_islower` — Given a codepoint `c`, return `1` if the codepoint corresponds to a lower-case character and `0` otherwise.
- `db\document\utf8proc_isupper` — Given a codepoint `c`, return `1` if the codepoint corresponds to an upper-case character and `0` otherwise.
- `db\document\utf8proc_iterate` — Reads a single codepoint from the UTF-8 sequence being pointed to by `str`.
- `db\document\utf8proc_map` — Maps the given UTF-8 string pointed to by `str` to a new UTF-8 string, allocated dynamically by `malloc` and returned via `dstptr`.
- `db\document\utf8proc_map_custom` — Like utf8proc_map(), but also takes a `custom_func` mapping function that is called on each codepoint in `str` before any other transformations (along with a `custom_data` pointer that is passed through to `custom_func`).
- `db\document\utf8proc_normalize_utf32` — Normalizes the sequence of `length` codepoints pointed to by `buffer` in-place (i.e., the result is also stored in `buffer`).
- `db\document\utf8proc_reencode` — Reencodes the sequence of `length` codepoints pointed to by `buffer` UTF-8 data in-place (i.e., the result is also stored in `buffer`).
- `db\document\utf8proc_tolower` — Given a codepoint `c`, return the codepoint of the corresponding lower-case character, if any; otherwise (if there is no lower-case variant, or if `c` is not a valid codepoint) return `c`.
- `db\document\utf8proc_totitle` — Given a codepoint `c`, return the codepoint of the corresponding title-case character, if any; otherwise (if there is no title-case variant, or if `c` is not a valid codepoint) return `c`.
- `db\document\utf8proc_toupper` — Given a codepoint `c`, return the codepoint of the corresponding upper-case character, if any; otherwise (if there is no upper-case variant, or if `c` is not a valid codepoint) return `c`.
- `db\document\utf8proc_unicode_version`
- `db\document\utf8proc_version`

<a id="purpose-runtime"></a>
## Initialization and resources

Initialization and cleanup apply to the driver as a whole. Version queries inspect the driver, while optional-value helpers store a value separately from its presence flag.

- `db\document\mongoc_check_version`
- `db\document\mongoc_cleanup`
- `db\document\mongoc_get_major_version`
- `db\document\mongoc_get_micro_version`
- `db\document\mongoc_get_minor_version`
- `db\document\mongoc_get_version`
- `db\document\mongoc_init`
- `db\document\mongoc_optional_copy`
- `db\document\mongoc_optional_init`
- `db\document\mongoc_optional_is_set`
- `db\document\mongoc_rand_add`
- `db\document\mongoc_rand_seed`
- `db\document\mongoc_usleep_default_impl`

[All operator groups](../operators.en.md)
