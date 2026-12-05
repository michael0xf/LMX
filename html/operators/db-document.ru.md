# Документные базы данных

Документные базы данных — библиотеки libbson, MongoDB C Driver и utf8proc.

[Все группы операторов](../operators.ru.md)

Группа: `db\document`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| libbson, MongoDB C Driver и utf8proc | [Справка](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3) | [Каталог](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx) |

## Операции по назначению

| Раздел | Операций |
| --- | ---: |
| [Клиенты, серверы и параметры соединения](db-document--connection.ru.md) | 89 |
| [Коллекции, запросы и индексы](db-document--collections.ru.md) | 73 |
| [Пакетные изменения](db-document--bulk.ru.md) | 114 |
| [Сессии, транзакции и гарантии](db-document--transactions.ru.md) | 99 |
| [Шифрование и управление ключами](db-document--encryption.ru.md) | 103 |
| [Наблюдение и диагностика](db-document--monitoring.ru.md) | 136 |
| [Протокол и сетевые потоки](db-document--protocol.ru.md) | 115 |

## Содержание

- [Удостоверения и токены доступа](#purpose-authentication)
- [Базы данных](#purpose-databases)
- [Документы и значения](#purpose-values)
- [Курсоры и change streams](#purpose-cursor)
- [Потоковое хранение файлов](#purpose-files)
- [Unicode и нормализация текста](#purpose-unicode)
- [Инициализация и ресурсы](#purpose-runtime)

<a id="purpose-authentication"></a>
## Удостоверения и токены доступа

- [`db\document\gcp_access_token_destroy`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1399) — Удалить токен сервисной учётной записи GCP и обнулить его память.
- [`db\document\gcp_access_token_from_gcp_server`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1400) — Попытаться получить новый токен сервисной учётной записи GCP у сервера метаданных GCP.
- [`db\document\gcp_access_token_try_parse_from_json`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1401) — Попытаться прочитать токен доступа GCP из JSON-ответа сервера метаданных.
- [`db\document\gcp_request_destroy`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1403) — Удалить запрос GCP, созданный через `gcp_request_init()`.
- [`db\document\gcp_request_init`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1404) — Инициализировать новый HTTP-запрос GCP.
- [`db\document\mcd_azure_access_token_destroy`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1425) — Удалить объект токена доступа и обнулить его память.
- [`db\document\mcd_azure_access_token_from_imds`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1426) — Попытаться получить новый токен доступа OAuth2 у HTTP-сервера Azure IMDS.
- [`db\document\mcd_azure_access_token_try_init_from_json_str`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1427) — Попытаться прочитать токен доступа Azure из JSON-ответа сервера метаданных IMDS.
- [`db\document\mcd_azure_imds_request_destroy`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1428) — Удалить запрос IMDS, созданный через `mcd_azure_imds_request_init()`.
- [`db\document\mcd_azure_imds_request_init`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1429) — Инициализировать новый HTTP-запрос IMDS.
- [`db\document\mongoc_auto_encryption_opts_set_kms_credential_provider_callback`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1660)
- [`db\document\mongoc_client_encryption_opts_set_kms_credential_provider_callback`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1858)
- [`db\document\mongoc_client_pool_set_oidc_callback`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1898)
- [`db\document\mongoc_client_set_oidc_callback`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1929)
- [`db\document\mongoc_oidc_callback_destroy`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2207)
- [`db\document\mongoc_oidc_callback_get_fn`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2209)
- [`db\document\mongoc_oidc_callback_get_user_data`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2210)
- [`db\document\mongoc_oidc_callback_new`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2211)
- [`db\document\mongoc_oidc_callback_new_with_user_data`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2212)
- [`db\document\mongoc_oidc_callback_params_cancel_with_timeout`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2213)
- [`db\document\mongoc_oidc_callback_params_get_timeout`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2216)
- [`db\document\mongoc_oidc_callback_params_get_user_data`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2217)
- [`db\document\mongoc_oidc_callback_params_get_username`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2218)
- [`db\document\mongoc_oidc_callback_params_get_version`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2219)
- [`db\document\mongoc_oidc_callback_set_user_data`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2227)
- [`db\document\mongoc_oidc_credential_destroy`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2232)
- [`db\document\mongoc_oidc_credential_get_access_token`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2233)
- [`db\document\mongoc_oidc_credential_get_expires_in`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2234)
- [`db\document\mongoc_oidc_credential_new`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2235)
- [`db\document\mongoc_oidc_credential_new_with_expires_in`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2236)
- [`db\document\mongoc_uri_get_credentials`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2564)

<a id="purpose-databases"></a>
## Базы данных

- [`db\document\mongoc_client_find_databases`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1866)
- [`db\document\mongoc_client_find_databases_with_opts`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1867)
- [`db\document\mongoc_client_get_database`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1870)
- [`db\document\mongoc_client_get_database_names`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1871)
- [`db\document\mongoc_client_get_database_names_with_opts`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1872)
- [`db\document\mongoc_client_get_default_database`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1873)
- [`db\document\mongoc_database_add_user`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2067)
- [`db\document\mongoc_database_command_simple`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2069)
- [`db\document\mongoc_database_command_with_opts`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2070)
- [`db\document\mongoc_database_copy`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2071)
- [`db\document\mongoc_database_destroy`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2073)
- [`db\document\mongoc_database_drop`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2074)
- [`db\document\mongoc_database_drop_with_opts`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2075)
- [`db\document\mongoc_database_get_name`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2079)
- [`db\document\mongoc_database_read_command_with_opts`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2084)
- [`db\document\mongoc_database_read_write_command_with_opts`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2085)
- [`db\document\mongoc_database_remove_all_users`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2086)
- [`db\document\mongoc_database_remove_user`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2087)
- [`db\document\mongoc_database_watch`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2091)
- [`db\document\mongoc_database_write_command_with_opts`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2092)
- [`db\document\mongoc_uri_get_database`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2565)
- [`db\document\mongoc_uri_set_database`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2599)

<a id="purpose-values"></a>
## Документы и значения

- [`db\document\bcon_append`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1017)
- [`db\document\bcon_append_ctx`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1018)
- [`db\document\bcon_append_ctx_init`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1019)
- [`db\document\bcon_append_ctx_va`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1020)
- [`db\document\bcon_ensure_bool`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1021)
- [`db\document\bcon_ensure_bool_ptr`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1022)
- [`db\document\bcon_ensure_bson_iter_ptr`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1023)
- [`db\document\bcon_ensure_bson_ptr`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1024)
- [`db\document\bcon_ensure_bson_type`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1025)
- [`db\document\bcon_ensure_const_bson_iter_ptr`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1026)
- [`db\document\bcon_ensure_const_bson_ptr`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1027)
- [`db\document\bcon_ensure_const_char_ptr`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1028)
- [`db\document\bcon_ensure_const_char_ptr_ptr`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1029)
- [`db\document\bcon_ensure_const_decimal128_ptr`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1030)
- [`db\document\bcon_ensure_const_oid_ptr`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1031)
- [`db\document\bcon_ensure_const_oid_ptr_ptr`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1032)
- [`db\document\bcon_ensure_const_uint8_ptr`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1033)
- [`db\document\bcon_ensure_const_uint8_ptr_ptr`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1034)
- [`db\document\bcon_ensure_double`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1035)
- [`db\document\bcon_ensure_double_ptr`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1036)
- [`db\document\bcon_ensure_int32`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1037)
- [`db\document\bcon_ensure_int32_ptr`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1038)
- [`db\document\bcon_ensure_int64`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1039)
- [`db\document\bcon_ensure_int64_ptr`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1040)
- [`db\document\bcon_ensure_subtype`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1041)
- [`db\document\bcon_ensure_subtype_ptr`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1042)
- [`db\document\bcon_ensure_uint32`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1043)
- [`db\document\bcon_ensure_uint32_ptr`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1044)
- [`db\document\bcon_extract`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1045)
- [`db\document\bcon_extract_ctx`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1046)
- [`db\document\bcon_extract_ctx_init`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1047)
- [`db\document\bcon_extract_ctx_va`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1048)
- [`db\document\bcon_extract_va`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1049)
- [`db\document\bcon_new`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1050)
- [`db\document\mongoc_optional_set_value`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2248)
- [`db\document\mongoc_optional_value`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2249)

<a id="purpose-cursor"></a>
## Курсоры и change streams

- [`db\document\mcd_rpc_op_get_more_get_cursor_id`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1473)
- [`db\document\mcd_rpc_op_get_more_set_cursor_id`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1476)
- [`db\document\mcd_rpc_op_kill_cursors_get_cursor_ids`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1486)
- [`db\document\mcd_rpc_op_kill_cursors_get_number_of_cursor_ids`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1487)
- [`db\document\mcd_rpc_op_kill_cursors_set_cursor_ids`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1488)
- [`db\document\mcd_rpc_op_reply_get_cursor_id`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1518)
- [`db\document\mcd_rpc_op_reply_set_cursor_id`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1524)
- [`db\document\mongoc_change_stream_destroy`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1762)
- [`db\document\mongoc_change_stream_get_resume_token`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1764)
- [`db\document\mongoc_change_stream_next`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1765)
- [`db\document\mongoc_cursor_clone`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2047)
- [`db\document\mongoc_cursor_current`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2048)
- [`db\document\mongoc_cursor_destroy`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2049)
- [`db\document\mongoc_cursor_get_batch_size`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2052)
- [`db\document\mongoc_cursor_get_hint`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2053)
- [`db\document\mongoc_cursor_get_host`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2054)
- [`db\document\mongoc_cursor_get_id`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2055)
- [`db\document\mongoc_cursor_get_limit`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2056)
- [`db\document\mongoc_cursor_get_max_await_time_ms`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2057)
- [`db\document\mongoc_cursor_get_server_id`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2058)
- [`db\document\mongoc_cursor_more`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2059)
- [`db\document\mongoc_cursor_new_from_command_reply_with_opts`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2060)
- [`db\document\mongoc_cursor_next`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2061)
- [`db\document\mongoc_cursor_set_batch_size`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2062)
- [`db\document\mongoc_cursor_set_hint`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2063)
- [`db\document\mongoc_cursor_set_limit`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2064)
- [`db\document\mongoc_cursor_set_max_await_time_ms`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2065)
- [`db\document\mongoc_cursor_set_server_id`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2066)

<a id="purpose-files"></a>
## Потоковое хранение файлов

- [`db\document\mongoc_client_get_gridfs`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1874)
- [`db\document\mongoc_gridfs_bucket_abort_upload`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2125)
- [`db\document\mongoc_gridfs_bucket_delete_by_id`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2126)
- [`db\document\mongoc_gridfs_bucket_destroy`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2127)
- [`db\document\mongoc_gridfs_bucket_download_to_stream`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2128)
- [`db\document\mongoc_gridfs_bucket_find`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2129)
- [`db\document\mongoc_gridfs_bucket_new`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2130)
- [`db\document\mongoc_gridfs_bucket_open_download_stream`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2131)
- [`db\document\mongoc_gridfs_bucket_open_upload_stream`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2132)
- [`db\document\mongoc_gridfs_bucket_open_upload_stream_with_id`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2133)
- [`db\document\mongoc_gridfs_bucket_upload_from_stream`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2135)
- [`db\document\mongoc_gridfs_bucket_upload_from_stream_with_id`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2136)
- [`db\document\mongoc_gridfs_create_file`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2137)
- [`db\document\mongoc_gridfs_create_file_from_stream`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2138)
- [`db\document\mongoc_gridfs_destroy`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2139)
- [`db\document\mongoc_gridfs_drop`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2140)
- [`db\document\mongoc_gridfs_file_destroy`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2141)
- [`db\document\mongoc_gridfs_file_get_aliases`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2143)
- [`db\document\mongoc_gridfs_file_get_chunk_size`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2144)
- [`db\document\mongoc_gridfs_file_get_content_type`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2145)
- [`db\document\mongoc_gridfs_file_get_filename`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2146)
- [`db\document\mongoc_gridfs_file_get_id`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2147)
- [`db\document\mongoc_gridfs_file_get_length`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2148)
- [`db\document\mongoc_gridfs_file_get_md5`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2149)
- [`db\document\mongoc_gridfs_file_get_metadata`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2150)
- [`db\document\mongoc_gridfs_file_get_upload_date`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2151)
- [`db\document\mongoc_gridfs_file_list_destroy`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2152)
- [`db\document\mongoc_gridfs_file_list_next`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2154)
- [`db\document\mongoc_gridfs_file_readv`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2155)
- [`db\document\mongoc_gridfs_file_remove`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2156)
- [`db\document\mongoc_gridfs_file_save`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2157)
- [`db\document\mongoc_gridfs_file_seek`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2158)
- [`db\document\mongoc_gridfs_file_set_aliases`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2159)
- [`db\document\mongoc_gridfs_file_set_content_type`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2160)
- [`db\document\mongoc_gridfs_file_set_filename`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2161)
- [`db\document\mongoc_gridfs_file_set_id`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2162)
- [`db\document\mongoc_gridfs_file_set_md5`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2163)
- [`db\document\mongoc_gridfs_file_set_metadata`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2164)
- [`db\document\mongoc_gridfs_file_tell`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2165)
- [`db\document\mongoc_gridfs_file_writev`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2166)
- [`db\document\mongoc_gridfs_find_one_by_filename`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2167)
- [`db\document\mongoc_gridfs_find_one_with_opts`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2168)
- [`db\document\mongoc_gridfs_find_with_opts`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2169)
- [`db\document\mongoc_gridfs_get_chunks`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2170)
- [`db\document\mongoc_gridfs_get_files`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2171)
- [`db\document\mongoc_gridfs_remove_by_filename`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2172)
- [`db\document\mongoc_stream_gridfs_new`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2414)

<a id="purpose-unicode"></a>
## Unicode и нормализация текста

- [`db\document\utf8proc_NFC`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2645)
- [`db\document\utf8proc_NFD`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2646)
- [`db\document\utf8proc_NFKC`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2647) — Нормализовать в NFKC: `UTF8PROC_COMPOSE` и `UTF8PROC_COMPAT`.
- [`db\document\utf8proc_NFKC_Casefold`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2648) — Нормализовать в NFKC_Casefold: `UTF8PROC_COMPOSE`, `UTF8PROC_COMPAT`, `UTF8PROC_CASEFOLD` и `UTF8PROC_IGNORE`.
- [`db\document\utf8proc_NFKD`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2649) — Нормализовать в NFKD: `UTF8PROC_DECOMPOSE` и `UTF8PROC_COMPAT`.
- [`db\document\utf8proc_category`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2650)
- [`db\document\utf8proc_category_string`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2651)
- [`db\document\utf8proc_charwidth`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2652) — Получить ширину символа по кодовой точке, как `wcwidth`, но вернуть `0` для непечатаемых символов вместо `-1`.
- [`db\document\utf8proc_charwidth_ambiguous`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2653) — Проверить, относится ли кодовая точка к классу восточноазиатской ширины `A` (неоднозначная ширина).
- [`db\document\utf8proc_codepoint_valid`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2654) — Проверить допустимость кодовой точки независимо от того, назначено ли ей значение в текущем стандарте Unicode.
- [`db\document\utf8proc_decompose`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2656) — Разложить всю строку UTF-8, как `utf8proc_decompose_char()`, правильно упорядочив полученные последовательности.
- [`db\document\utf8proc_decompose_char`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2657) — Разложить кодовую точку в массив кодовых точек.
- [`db\document\utf8proc_decompose_custom`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2658) — Выполнить `utf8proc_decompose()`, предварительно вызвав `custom_func` для каждой кодовой точки `str` с указателем `custom_data`.
- [`db\document\utf8proc_encode_char`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2659) — Закодировать кодовую точку в UTF-8 в массиве байтов по адресу `dst`.
- [`db\document\utf8proc_errmsg`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2660)
- [`db\document\utf8proc_get_property`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2661) — Получить свойства заданной кодовой точки.
- [`db\document\utf8proc_grapheme_break`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2662) — Проверить границу графемы, как `utf8proc_grapheme_break_stateful()`, без дополнений алгоритма из Unicode 9.
- [`db\document\utf8proc_grapheme_break_stateful`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2663) — Проверить, допустима ли граница графемы между двумя последовательными кодовыми точками по UAX#29.
- [`db\document\utf8proc_islower`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2664) — Вернуть `1`, если кодовая точка `c` соответствует строчной букве, иначе `0`.
- [`db\document\utf8proc_isupper`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2665) — Вернуть `1`, если кодовая точка `c` соответствует прописной букве, иначе `0`.
- [`db\document\utf8proc_iterate`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2666) — Прочитать одну кодовую точку из последовательности UTF-8 по адресу `str`.
- [`db\document\utf8proc_map`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2667) — Преобразовать строку UTF-8 `str` в новую строку UTF-8; выделить её через `malloc` и вернуть через `dstptr`.
- [`db\document\utf8proc_map_custom`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2668) — Выполнить `utf8proc_map()`, предварительно вызвав `custom_func` для каждой кодовой точки `str` с указателем `custom_data`.
- [`db\document\utf8proc_normalize_utf32`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2669) — Нормализовать `length` кодовых точек в `buffer`, сохранив результат в том же буфере.
- [`db\document\utf8proc_reencode`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2670) — Перекодировать `length` кодовых точек в UTF-8, сохранив результат в том же `buffer`.
- [`db\document\utf8proc_tolower`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2671) — Получить строчный вариант кодовой точки `c`; если его нет или кодовая точка недопустима, вернуть `c`.
- [`db\document\utf8proc_totitle`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2672) — Получить титульный вариант кодовой точки `c`; если его нет или кодовая точка недопустима, вернуть `c`.
- [`db\document\utf8proc_toupper`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2673) — Получить прописной вариант кодовой точки `c`; если его нет или кодовая точка недопустима, вернуть `c`.
- [`db\document\utf8proc_unicode_version`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2674)
- [`db\document\utf8proc_version`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2675)

<a id="purpose-runtime"></a>
## Инициализация и ресурсы

- [`db\document\mongoc_check_version`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1766)
- [`db\document\mongoc_cleanup`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1767)
- [`db\document\mongoc_get_major_version`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2121)
- [`db\document\mongoc_get_micro_version`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2122)
- [`db\document\mongoc_get_minor_version`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2123)
- [`db\document\mongoc_get_version`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2124)
- [`db\document\mongoc_init`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2176)
- [`db\document\mongoc_optional_copy`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2245)
- [`db\document\mongoc_optional_init`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2246)
- [`db\document\mongoc_optional_is_set`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2247)
- [`db\document\mongoc_rand_add`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2251)
- [`db\document\mongoc_rand_seed`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2252)
- [`db\document\mongoc_usleep_default_impl`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L2615)

[Все группы операторов](../operators.ru.md)
