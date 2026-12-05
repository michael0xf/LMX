# Документные базы данных

Документные базы данных — библиотеки libbson, MongoDB C Driver и utf8proc.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\document`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libbson, MongoDB C Driver и utf8proc | [Справка](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L1008) | Построение BSON-документов и клиентский API MongoDB. |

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

Обработчик аутентификации получает параметры запроса и возвращает учётные данные. OIDC, GCP и Azure имеют отдельные объекты токенов, сроки действия и операции освобождения.

| Аргументы | Назначение и использование |
| --- | --- |
| `client`, `pool` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error`, `out` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `params`, `req`, `cred`, `opts`, `token`, `access_token`, `token_resource`, `metadata_path` | Параметры запроса удостоверений, токен и его срок действия. Audience/resource выбирает сервис, для которого запрашивается токен. |
| `callback`, `fn`, `opt_port`, `opt_extra_headers`, `userdata`, `user_data`, `opt_host`, `opt_imds_host` | Обработчик получения удостоверений, его пользовательские данные и параметры обращения к сервису токенов. |

- [`db\document\gcp_access_token_destroy`](../../docs/core_catalog/bindings/db.lm2#L18510) — Удалить токен сервисной учётной записи GCP и обнулить его память.
- [`db\document\gcp_access_token_from_gcp_server`](../../docs/core_catalog/bindings/db.lm2#L18511) — Попытаться получить новый токен сервисной учётной записи GCP у сервера метаданных GCP.
- [`db\document\gcp_access_token_try_parse_from_json`](../../docs/core_catalog/bindings/db.lm2#L18512) — Попытаться прочитать токен доступа GCP из JSON-ответа сервера метаданных.
- [`db\document\gcp_request_destroy`](../../docs/core_catalog/bindings/db.lm2#L18514) — Удалить запрос GCP, созданный через `gcp_request_init()`.
- [`db\document\gcp_request_init`](../../docs/core_catalog/bindings/db.lm2#L18515) — Инициализировать новый HTTP-запрос GCP.
- [`db\document\mcd_azure_access_token_destroy`](../../docs/core_catalog/bindings/db.lm2#L18516) — Удалить объект токена доступа и обнулить его память.
- [`db\document\mcd_azure_access_token_from_imds`](../../docs/core_catalog/bindings/db.lm2#L18517) — Попытаться получить новый токен доступа OAuth2 у HTTP-сервера Azure IMDS.
- [`db\document\mcd_azure_access_token_try_init_from_json_str`](../../docs/core_catalog/bindings/db.lm2#L18518) — Попытаться прочитать токен доступа Azure из JSON-ответа сервера метаданных IMDS.
- [`db\document\mcd_azure_imds_request_destroy`](../../docs/core_catalog/bindings/db.lm2#L18519) — Удалить запрос IMDS, созданный через `mcd_azure_imds_request_init()`.
- [`db\document\mcd_azure_imds_request_init`](../../docs/core_catalog/bindings/db.lm2#L18520) — Инициализировать новый HTTP-запрос IMDS.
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
## Базы данных

Объект базы получают у клиента по имени. Через него выполняют команды, находят коллекции и читают метаданные; освобождение клиентского объекта базы отделено от удаления базы на сервере.

| Аргументы | Назначение и использование |
| --- | --- |
| `database`, `client`, `db` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error`, `reply` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `uri`, `username`, `name`, `password` | Имя базы/коллекции либо адрес и параметры подключения. URI-методы читают или меняют отдельную option; fallback возвращается при отсутствии значения. |
| `command`, `pipeline` | BSON-описание команды, pipeline, условия выбора или новых данных. Для нескольких документов n_documents задаёт число элементов массива. |
| `opts`, `read_prefs` | Опции выполнения и правила чтения/подтверждения записи. Передают готовый документ опций или подготовленный объект read/write concern нужной операции. |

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
## Документы и значения

BCON строит BSON из последовательности описаний полей. Вложенные документы и массивы оформляются собственными границами, а вспомогательные проверки уточняют тип передаваемого значения.

| Аргументы | Назначение и использование |
| --- | --- |
| `_t`, `bson`, `ctx`, `varargs`, `opt`, `val`, `va`, `ap` | BCON получает документ, контекст построения и последовательность маркеров с их значениями. Маркер определяет, как читать следующий аргумент; ctx сохраняет вложенность. |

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
## Курсоры и change streams

Курсор последовательно выдаёт документы результата. Change stream выдаёт события изменений и токен продолжения. Идентификаторы курсоров в сетевых сообщениях — отдельное представление протокола.

| Аргументы | Назначение и использование |
| --- | --- |
| `cursor`, `rpc`, `client` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `reply` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `cursor_id`, `server_id`, `cursor_ids`, `number_of_cursor_ids`, `batch_size`, `limit`, `max_await_time_ms` | Идентификаторы курсора/сервера и пределы чтения: размер порции, общий limit и время ожидания в миллисекундах. Массив cursor_ids сопровождается числом элементов. |
| `arg1`, `arg2`, `bson`, `reply`, `opts` | В mongoc_change_stream_next arg1 — change stream, arg2 — место для ссылки на следующий BSON-документ. В mongoc_cursor_next эти же роли называются cursor и bson; документ остаётся во владении читающего объекта. |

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
## Потоковое хранение файлов

GridFS хранит файл частями в коллекциях MongoDB. Потоки загрузки и выгрузки передают байты, а объект файла содержит имя, размер и метаданные; завершение потока и освобождение объекта выполняются явно.

| Аргументы | Назначение и использование |
| --- | --- |
| `file`, `gridfs`, `bucket`, `db`, `stream`, `client` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `opts`, `file_id`, `filename`, `filter`, `opt`, `source`, `iov`, `iovcnt` | Идентификатор и имя файла, фильтр GridFS либо источник/назначение передачи. iov содержит массив буферов, iovcnt задаёт его длину. |
| `timeout_msec`, `min_bytes`, `delta`, `whence` | Предел ожидания в миллисекундах и минимальный объём чтения. delta вместе с whence задаёт перемещение позиции файла. |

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
## Unicode и нормализация текста

utf8proc декодирует UTF-8, классифицирует кодовые точки и выполняет нормализацию. NFC и NFD различаются композицией, NFKC и NFKD дополнительно учитывают совместимость символов.

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `strlen`, `buffer`, `bufsize`, `length`, `dst`, `dstptr` | Входной текст с длиной и место для преобразованного текста/кодовых точек. В utf8proc длины UTF-8 измеряются в байтах, буфер UTF-32 — числом кодовых точек. |
| `codepoint`, `options`, `c`, `codepoint1`, `codepoint2`, `custom_func`, `custom_data`, `state` | Кодовые точки, флаги преобразования и состояние поиска границ. custom_func получает кодовую точку и custom_data для пользовательского преобразования. |

- [`db\document\utf8proc_NFC`](../../docs/core_catalog/bindings/db.lm2#L19381)
- [`db\document\utf8proc_NFD`](../../docs/core_catalog/bindings/db.lm2#L19382)
- [`db\document\utf8proc_NFKC`](../../docs/core_catalog/bindings/db.lm2#L19383) — Нормализовать в NFKC: `UTF8PROC_COMPOSE` и `UTF8PROC_COMPAT`.
- [`db\document\utf8proc_NFKC_Casefold`](../../docs/core_catalog/bindings/db.lm2#L19384) — Нормализовать в NFKC_Casefold: `UTF8PROC_COMPOSE`, `UTF8PROC_COMPAT`, `UTF8PROC_CASEFOLD` и `UTF8PROC_IGNORE`.
- [`db\document\utf8proc_NFKD`](../../docs/core_catalog/bindings/db.lm2#L19385) — Нормализовать в NFKD: `UTF8PROC_DECOMPOSE` и `UTF8PROC_COMPAT`.
- [`db\document\utf8proc_category`](../../docs/core_catalog/bindings/db.lm2#L19386)
- [`db\document\utf8proc_category_string`](../../docs/core_catalog/bindings/db.lm2#L19387)
- [`db\document\utf8proc_charwidth`](../../docs/core_catalog/bindings/db.lm2#L19388) — Получить ширину символа по кодовой точке, как `wcwidth`, но вернуть `0` для непечатаемых символов вместо `-1`.
- [`db\document\utf8proc_charwidth_ambiguous`](../../docs/core_catalog/bindings/db.lm2#L19389) — Проверить, относится ли кодовая точка к классу восточноазиатской ширины `A` (неоднозначная ширина).
- [`db\document\utf8proc_codepoint_valid`](../../docs/core_catalog/bindings/db.lm2#L19390) — Проверить допустимость кодовой точки независимо от того, назначено ли ей значение в текущем стандарте Unicode.
- [`db\document\utf8proc_decompose`](../../docs/core_catalog/bindings/db.lm2#L19391) — Разложить всю строку UTF-8, как `utf8proc_decompose_char()`, правильно упорядочив полученные последовательности.
- [`db\document\utf8proc_decompose_char`](../../docs/core_catalog/bindings/db.lm2#L19392) — Разложить кодовую точку в массив кодовых точек.
- [`db\document\utf8proc_decompose_custom`](../../docs/core_catalog/bindings/db.lm2#L19393) — Выполнить `utf8proc_decompose()`, предварительно вызвав `custom_func` для каждой кодовой точки `str` с указателем `custom_data`.
- [`db\document\utf8proc_encode_char`](../../docs/core_catalog/bindings/db.lm2#L19394) — Закодировать кодовую точку в UTF-8 в массиве байтов по адресу `dst`.
- [`db\document\utf8proc_errmsg`](../../docs/core_catalog/bindings/db.lm2#L19395)
- [`db\document\utf8proc_get_property`](../../docs/core_catalog/bindings/db.lm2#L19396) — Получить свойства заданной кодовой точки.
- [`db\document\utf8proc_grapheme_break`](../../docs/core_catalog/bindings/db.lm2#L19397) — Проверить границу графемы, как `utf8proc_grapheme_break_stateful()`, без дополнений алгоритма из Unicode 9.
- [`db\document\utf8proc_grapheme_break_stateful`](../../docs/core_catalog/bindings/db.lm2#L19398) — Проверить, допустима ли граница графемы между двумя последовательными кодовыми точками по UAX#29.
- [`db\document\utf8proc_islower`](../../docs/core_catalog/bindings/db.lm2#L19399) — Вернуть `1`, если кодовая точка `c` соответствует строчной букве, иначе `0`.
- [`db\document\utf8proc_isupper`](../../docs/core_catalog/bindings/db.lm2#L19400) — Вернуть `1`, если кодовая точка `c` соответствует прописной букве, иначе `0`.
- [`db\document\utf8proc_iterate`](../../docs/core_catalog/bindings/db.lm2#L19401) — Прочитать одну кодовую точку из последовательности UTF-8 по адресу `str`.
- [`db\document\utf8proc_map`](../../docs/core_catalog/bindings/db.lm2#L19402) — Преобразовать строку UTF-8 `str` в новую строку UTF-8; выделить её через `malloc` и вернуть через `dstptr`.
- [`db\document\utf8proc_map_custom`](../../docs/core_catalog/bindings/db.lm2#L19403) — Выполнить `utf8proc_map()`, предварительно вызвав `custom_func` для каждой кодовой точки `str` с указателем `custom_data`.
- [`db\document\utf8proc_normalize_utf32`](../../docs/core_catalog/bindings/db.lm2#L19404) — Нормализовать `length` кодовых точек в `buffer`, сохранив результат в том же буфере.
- [`db\document\utf8proc_reencode`](../../docs/core_catalog/bindings/db.lm2#L19405) — Перекодировать `length` кодовых точек в UTF-8, сохранив результат в том же `buffer`.
- [`db\document\utf8proc_tolower`](../../docs/core_catalog/bindings/db.lm2#L19406) — Получить строчный вариант кодовой точки `c`; если его нет или кодовая точка недопустима, вернуть `c`.
- [`db\document\utf8proc_totitle`](../../docs/core_catalog/bindings/db.lm2#L19407) — Получить титульный вариант кодовой точки `c`; если его нет или кодовая точка недопустима, вернуть `c`.
- [`db\document\utf8proc_toupper`](../../docs/core_catalog/bindings/db.lm2#L19408) — Получить прописной вариант кодовой точки `c`; если его нет или кодовая точка недопустима, вернуть `c`.
- [`db\document\utf8proc_unicode_version`](../../docs/core_catalog/bindings/db.lm2#L19409)
- [`db\document\utf8proc_version`](../../docs/core_catalog/bindings/db.lm2#L19410)

<a id="purpose-runtime"></a>
## Инициализация и ресурсы

Инициализация и завершение относятся к драйверу целиком. Запросы версии читают его сведения, а вспомогательные объекты optional хранят отдельно значение и признак его присутствия.

| Аргументы | Назначение и использование |
| --- | --- |
| `opt`, `buf`, `num`, `source`, `copy`, `required_major`, `required_minor`, `required_micro` | Optional-объект и копируемое значение, буфер случайных данных либо проверяемая тройка версии. usec задаёт интервал в микросекундах. |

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

[Все группы операторов](../operators.ru.md)
