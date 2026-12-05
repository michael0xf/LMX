# Документные базы данных

Документные базы данных — библиотеки libbson, MongoDB C Driver и utf8proc.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\document`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libbson, MongoDB C Driver и utf8proc | [Справка](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3) | Построение BSON-документов и клиентский API MongoDB. |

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

- [`db\document\gcp_access_token_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16009) — Удалить токен сервисной учётной записи GCP и обнулить его память.
- [`db\document\gcp_access_token_from_gcp_server`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16021) — Попытаться получить новый токен сервисной учётной записи GCP у сервера метаданных GCP.
- [`db\document\gcp_access_token_try_parse_from_json`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16037) — Попытаться прочитать токен доступа GCP из JSON-ответа сервера метаданных.
- [`db\document\gcp_request_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16067) — Удалить запрос GCP, созданный через `gcp_request_init()`.
- [`db\document\gcp_request_init`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16079) — Инициализировать новый HTTP-запрос GCP.
- [`db\document\mcd_azure_access_token_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16096) — Удалить объект токена доступа и обнулить его память.
- [`db\document\mcd_azure_access_token_from_imds`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16108) — Попытаться получить новый токен доступа OAuth2 у HTTP-сервера Azure IMDS.
- [`db\document\mcd_azure_access_token_try_init_from_json_str`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16127) — Попытаться прочитать токен доступа Azure из JSON-ответа сервера метаданных IMDS.
- [`db\document\mcd_azure_imds_request_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16142) — Удалить запрос IMDS, созданный через `mcd_azure_imds_request_init()`.
- [`db\document\mcd_azure_imds_request_init`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16154) — Инициализировать новый HTTP-запрос IMDS.
- [`db\document\mongoc_auto_encryption_opts_set_kms_credential_provider_callback`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18531)
- [`db\document\mongoc_client_encryption_opts_set_kms_credential_provider_callback`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21067)
- [`db\document\mongoc_client_pool_set_oidc_callback`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21564)
- [`db\document\mongoc_client_set_oidc_callback`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21968)
- [`db\document\mongoc_oidc_callback_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24404)
- [`db\document\mongoc_oidc_callback_get_fn`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24416)
- [`db\document\mongoc_oidc_callback_get_user_data`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24428)
- [`db\document\mongoc_oidc_callback_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24440)
- [`db\document\mongoc_oidc_callback_new_with_user_data`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24452)
- [`db\document\mongoc_oidc_callback_params_cancel_with_timeout`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24465)
- [`db\document\mongoc_oidc_callback_params_get_timeout`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24477)
- [`db\document\mongoc_oidc_callback_params_get_user_data`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24489)
- [`db\document\mongoc_oidc_callback_params_get_username`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24501)
- [`db\document\mongoc_oidc_callback_params_get_version`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24513)
- [`db\document\mongoc_oidc_callback_set_user_data`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24525)
- [`db\document\mongoc_oidc_credential_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24538)
- [`db\document\mongoc_oidc_credential_get_access_token`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24550)
- [`db\document\mongoc_oidc_credential_get_expires_in`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24562)
- [`db\document\mongoc_oidc_credential_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24574)
- [`db\document\mongoc_oidc_credential_new_with_expires_in`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24586)
- [`db\document\mongoc_uri_get_credentials`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26466)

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

- [`db\document\mongoc_client_find_databases`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21175)
- [`db\document\mongoc_client_find_databases_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21188)
- [`db\document\mongoc_client_get_database`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21227)
- [`db\document\mongoc_client_get_database_names`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21240)
- [`db\document\mongoc_client_get_database_names_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21253)
- [`db\document\mongoc_client_get_default_database`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21267)
- [`db\document\mongoc_database_add_user`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23016)
- [`db\document\mongoc_database_command_simple`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23048)
- [`db\document\mongoc_database_command_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23064)
- [`db\document\mongoc_database_copy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23081)
- [`db\document\mongoc_database_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23108)
- [`db\document\mongoc_database_drop`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23120)
- [`db\document\mongoc_database_drop_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23133)
- [`db\document\mongoc_database_get_name`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23187)
- [`db\document\mongoc_database_read_command_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23249)
- [`db\document\mongoc_database_read_write_command_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23266)
- [`db\document\mongoc_database_remove_all_users`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23283)
- [`db\document\mongoc_database_remove_user`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23296)
- [`db\document\mongoc_database_watch`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23349)
- [`db\document\mongoc_database_write_command_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23363)
- [`db\document\mongoc_uri_get_database`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26478)
- [`db\document\mongoc_uri_set_database`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26866)

<a id="purpose-values"></a>
## Документы и значения

BCON строит BSON из последовательности описаний полей. Вложенные документы и массивы оформляются собственными границами, а вспомогательные проверки уточняют тип передаваемого значения.

| Аргументы | Назначение и использование |
| --- | --- |
| `_t`, `bson`, `ctx`, `varargs`, `opt`, `val`, `va`, `ap` | BCON получает документ, контекст построения и последовательность маркеров с их значениями. Маркер определяет, как читать следующий аргумент; ctx сохраняет вложенность. |

- [`db\document\bcon_append`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11333)
- [`db\document\bcon_append_ctx`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11346)
- [`db\document\bcon_append_ctx_init`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11360)
- [`db\document\bcon_append_ctx_va`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11372)
- [`db\document\bcon_ensure_bool`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11386)
- [`db\document\bcon_ensure_bool_ptr`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11398)
- [`db\document\bcon_ensure_bson_iter_ptr`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11410)
- [`db\document\bcon_ensure_bson_ptr`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11422)
- [`db\document\bcon_ensure_bson_type`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11434)
- [`db\document\bcon_ensure_const_bson_iter_ptr`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11446)
- [`db\document\bcon_ensure_const_bson_ptr`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11458)
- [`db\document\bcon_ensure_const_char_ptr`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11470)
- [`db\document\bcon_ensure_const_char_ptr_ptr`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11482)
- [`db\document\bcon_ensure_const_decimal128_ptr`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11494)
- [`db\document\bcon_ensure_const_oid_ptr`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11506)
- [`db\document\bcon_ensure_const_oid_ptr_ptr`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11518)
- [`db\document\bcon_ensure_const_uint8_ptr`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11530)
- [`db\document\bcon_ensure_const_uint8_ptr_ptr`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11542)
- [`db\document\bcon_ensure_double`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11315)
- [`db\document\bcon_ensure_double_ptr`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11554)
- [`db\document\bcon_ensure_int32`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11566)
- [`db\document\bcon_ensure_int32_ptr`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11578)
- [`db\document\bcon_ensure_int64`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11590)
- [`db\document\bcon_ensure_int64_ptr`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11602)
- [`db\document\bcon_ensure_subtype`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11614)
- [`db\document\bcon_ensure_subtype_ptr`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11626)
- [`db\document\bcon_ensure_uint32`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11638)
- [`db\document\bcon_ensure_uint32_ptr`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11650)
- [`db\document\bcon_extract`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11662)
- [`db\document\bcon_extract_ctx`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11675)
- [`db\document\bcon_extract_ctx_init`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11689)
- [`db\document\bcon_extract_ctx_va`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11701)
- [`db\document\bcon_extract_va`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11715)
- [`db\document\bcon_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11729)
- [`db\document\mongoc_optional_set_value`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24636)
- [`db\document\mongoc_optional_value`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24649)

<a id="purpose-cursor"></a>
## Курсоры и change streams

Курсор последовательно выдаёт документы результата. Change stream выдаёт события изменений и токен продолжения. Идентификаторы курсоров в сетевых сообщениях — отдельное представление протокола.

| Аргументы | Назначение и использование |
| --- | --- |
| `cursor`, `rpc`, `client` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `reply` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `cursor_id`, `server_id`, `cursor_ids`, `number_of_cursor_ids`, `batch_size`, `limit`, `max_await_time_ms` | Идентификаторы курсора/сервера и пределы чтения: размер порции, общий limit и время ожидания в миллисекундах. Массив cursor_ids сопровождается числом элементов. |
| `arg1`, `arg2`, `bson`, `reply`, `opts` | В mongoc_change_stream_next arg1 — change stream, arg2 — место для ссылки на следующий BSON-документ. В mongoc_cursor_next эти же роли называются cursor и bson; документ остаётся во владении читающего объекта. |

- [`db\document\mcd_rpc_op_get_more_get_cursor_id`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16623)
- [`db\document\mcd_rpc_op_get_more_set_cursor_id`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16659)
- [`db\document\mcd_rpc_op_kill_cursors_get_cursor_ids`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16786)
- [`db\document\mcd_rpc_op_kill_cursors_get_number_of_cursor_ids`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16798)
- [`db\document\mcd_rpc_op_kill_cursors_set_cursor_ids`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16810)
- [`db\document\mcd_rpc_op_reply_get_cursor_id`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17198)
- [`db\document\mcd_rpc_op_reply_set_cursor_id`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17270)
- [`db\document\mongoc_change_stream_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19854)
- [`db\document\mongoc_change_stream_get_resume_token`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19880)
- [`db\document\mongoc_change_stream_next`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19892)
- [`db\document\mongoc_cursor_clone`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22764)
- [`db\document\mongoc_cursor_current`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22776)
- [`db\document\mongoc_cursor_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22788)
- [`db\document\mongoc_cursor_get_batch_size`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22827)
- [`db\document\mongoc_cursor_get_hint`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22839)
- [`db\document\mongoc_cursor_get_host`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22851)
- [`db\document\mongoc_cursor_get_id`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22864)
- [`db\document\mongoc_cursor_get_limit`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22876)
- [`db\document\mongoc_cursor_get_max_await_time_ms`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22888)
- [`db\document\mongoc_cursor_get_server_id`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22900)
- [`db\document\mongoc_cursor_more`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22912)
- [`db\document\mongoc_cursor_new_from_command_reply_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22924)
- [`db\document\mongoc_cursor_next`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22938)
- [`db\document\mongoc_cursor_set_batch_size`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22951)
- [`db\document\mongoc_cursor_set_hint`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22964)
- [`db\document\mongoc_cursor_set_limit`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22977)
- [`db\document\mongoc_cursor_set_max_await_time_ms`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22990)
- [`db\document\mongoc_cursor_set_server_id`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23003)

<a id="purpose-files"></a>
## Потоковое хранение файлов

GridFS хранит файл частями в коллекциях MongoDB. Потоки загрузки и выгрузки передают байты, а объект файла содержит имя, размер и метаданные; завершение потока и освобождение объекта выполняются явно.

| Аргументы | Назначение и использование |
| --- | --- |
| `file`, `gridfs`, `bucket`, `db`, `stream`, `client` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `opts`, `file_id`, `filename`, `filter`, `opt`, `source`, `iov`, `iovcnt` | Идентификатор и имя файла, фильтр GridFS либо источник/назначение передачи. iov содержит массив буферов, iovcnt задаёт его длину. |
| `timeout_msec`, `min_bytes`, `delta`, `whence` | Предел ожидания в миллисекундах и минимальный объём чтения. delta вместе с whence задаёт перемещение позиции файла. |

- [`db\document\mongoc_client_get_gridfs`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21279)
- [`db\document\mongoc_gridfs_bucket_abort_upload`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23638)
- [`db\document\mongoc_gridfs_bucket_delete_by_id`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23650)
- [`db\document\mongoc_gridfs_bucket_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23664)
- [`db\document\mongoc_gridfs_bucket_download_to_stream`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23676)
- [`db\document\mongoc_gridfs_bucket_find`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23691)
- [`db\document\mongoc_gridfs_bucket_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23705)
- [`db\document\mongoc_gridfs_bucket_open_download_stream`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23720)
- [`db\document\mongoc_gridfs_bucket_open_upload_stream`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23734)
- [`db\document\mongoc_gridfs_bucket_open_upload_stream_with_id`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23750)
- [`db\document\mongoc_gridfs_bucket_upload_from_stream`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23779)
- [`db\document\mongoc_gridfs_bucket_upload_from_stream_with_id`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23796)
- [`db\document\mongoc_gridfs_create_file`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23813)
- [`db\document\mongoc_gridfs_create_file_from_stream`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23826)
- [`db\document\mongoc_gridfs_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23840)
- [`db\document\mongoc_gridfs_drop`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23852)
- [`db\document\mongoc_gridfs_file_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23865)
- [`db\document\mongoc_gridfs_file_get_aliases`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23890)
- [`db\document\mongoc_gridfs_file_get_chunk_size`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23902)
- [`db\document\mongoc_gridfs_file_get_content_type`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23914)
- [`db\document\mongoc_gridfs_file_get_filename`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23926)
- [`db\document\mongoc_gridfs_file_get_id`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23938)
- [`db\document\mongoc_gridfs_file_get_length`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23950)
- [`db\document\mongoc_gridfs_file_get_md5`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23962)
- [`db\document\mongoc_gridfs_file_get_metadata`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23974)
- [`db\document\mongoc_gridfs_file_get_upload_date`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23986)
- [`db\document\mongoc_gridfs_file_list_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23998)
- [`db\document\mongoc_gridfs_file_list_next`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24023)
- [`db\document\mongoc_gridfs_file_readv`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24035)
- [`db\document\mongoc_gridfs_file_remove`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24051)
- [`db\document\mongoc_gridfs_file_save`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24064)
- [`db\document\mongoc_gridfs_file_seek`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24076)
- [`db\document\mongoc_gridfs_file_set_aliases`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24090)
- [`db\document\mongoc_gridfs_file_set_content_type`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24103)
- [`db\document\mongoc_gridfs_file_set_filename`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24116)
- [`db\document\mongoc_gridfs_file_set_id`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24129)
- [`db\document\mongoc_gridfs_file_set_md5`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24143)
- [`db\document\mongoc_gridfs_file_set_metadata`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24156)
- [`db\document\mongoc_gridfs_file_tell`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24169)
- [`db\document\mongoc_gridfs_file_writev`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24181)
- [`db\document\mongoc_gridfs_find_one_by_filename`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24196)
- [`db\document\mongoc_gridfs_find_one_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24210)
- [`db\document\mongoc_gridfs_find_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24225)
- [`db\document\mongoc_gridfs_get_chunks`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24239)
- [`db\document\mongoc_gridfs_get_files`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24251)
- [`db\document\mongoc_gridfs_remove_by_filename`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24263)
- [`db\document\mongoc_stream_gridfs_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25718)

<a id="purpose-unicode"></a>
## Unicode и нормализация текста

utf8proc декодирует UTF-8, классифицирует кодовые точки и выполняет нормализацию. NFC и NFD различаются композицией, NFKC и NFKD дополнительно учитывают совместимость символов.

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `strlen`, `buffer`, `bufsize`, `length`, `dst`, `dstptr` | Входной текст с длиной и место для преобразованного текста/кодовых точек. В utf8proc длины UTF-8 измеряются в байтах, буфер UTF-32 — числом кодовых точек. |
| `codepoint`, `options`, `c`, `codepoint1`, `codepoint2`, `custom_func`, `custom_data`, `state` | Кодовые точки, флаги преобразования и состояние поиска границ. custom_func получает кодовую точку и custom_data для пользовательского преобразования. |

- [`db\document\utf8proc_NFC`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27297)
- [`db\document\utf8proc_NFD`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27309)
- [`db\document\utf8proc_NFKC`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27321) — Нормализовать в NFKC: `UTF8PROC_COMPOSE` и `UTF8PROC_COMPAT`.
- [`db\document\utf8proc_NFKC_Casefold`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27333) — Нормализовать в NFKC_Casefold: `UTF8PROC_COMPOSE`, `UTF8PROC_COMPAT`, `UTF8PROC_CASEFOLD` и `UTF8PROC_IGNORE`.
- [`db\document\utf8proc_NFKD`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27345) — Нормализовать в NFKD: `UTF8PROC_DECOMPOSE` и `UTF8PROC_COMPAT`.
- [`db\document\utf8proc_category`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27357)
- [`db\document\utf8proc_category_string`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27369)
- [`db\document\utf8proc_charwidth`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27381) — Получить ширину символа по кодовой точке, как `wcwidth`, но вернуть `0` для непечатаемых символов вместо `-1`.
- [`db\document\utf8proc_charwidth_ambiguous`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27393) — Проверить, относится ли кодовая точка к классу восточноазиатской ширины `A` (неоднозначная ширина).
- [`db\document\utf8proc_codepoint_valid`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27405) — Проверить допустимость кодовой точки независимо от того, назначено ли ей значение в текущем стандарте Unicode.
- [`db\document\utf8proc_decompose`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27417) — Разложить всю строку UTF-8, как `utf8proc_decompose_char()`, правильно упорядочив полученные последовательности.
- [`db\document\utf8proc_decompose_char`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27433) — Разложить кодовую точку в массив кодовых точек.
- [`db\document\utf8proc_decompose_custom`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27449) — Выполнить `utf8proc_decompose()`, предварительно вызвав `custom_func` для каждой кодовой точки `str` с указателем `custom_data`.
- [`db\document\utf8proc_encode_char`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27467) — Закодировать кодовую точку в UTF-8 в массиве байтов по адресу `dst`.
- [`db\document\utf8proc_errmsg`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27480)
- [`db\document\utf8proc_get_property`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27492) — Получить свойства заданной кодовой точки.
- [`db\document\utf8proc_grapheme_break`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27504) — Проверить границу графемы, как `utf8proc_grapheme_break_stateful()`, без дополнений алгоритма из Unicode 9.
- [`db\document\utf8proc_grapheme_break_stateful`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27517) — Проверить, допустима ли граница графемы между двумя последовательными кодовыми точками по UAX#29.
- [`db\document\utf8proc_islower`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27531) — Вернуть `1`, если кодовая точка `c` соответствует строчной букве, иначе `0`.
- [`db\document\utf8proc_isupper`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27543) — Вернуть `1`, если кодовая точка `c` соответствует прописной букве, иначе `0`.
- [`db\document\utf8proc_iterate`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27555) — Прочитать одну кодовую точку из последовательности UTF-8 по адресу `str`.
- [`db\document\utf8proc_map`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27569) — Преобразовать строку UTF-8 `str` в новую строку UTF-8; выделить её через `malloc` и вернуть через `dstptr`.
- [`db\document\utf8proc_map_custom`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27584) — Выполнить `utf8proc_map()`, предварительно вызвав `custom_func` для каждой кодовой точки `str` с указателем `custom_data`.
- [`db\document\utf8proc_normalize_utf32`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27601) — Нормализовать `length` кодовых точек в `buffer`, сохранив результат в том же буфере.
- [`db\document\utf8proc_reencode`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27615) — Перекодировать `length` кодовых точек в UTF-8, сохранив результат в том же `buffer`.
- [`db\document\utf8proc_tolower`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27629) — Получить строчный вариант кодовой точки `c`; если его нет или кодовая точка недопустима, вернуть `c`.
- [`db\document\utf8proc_totitle`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27641) — Получить титульный вариант кодовой точки `c`; если его нет или кодовая точка недопустима, вернуть `c`.
- [`db\document\utf8proc_toupper`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27653) — Получить прописной вариант кодовой точки `c`; если его нет или кодовая точка недопустима, вернуть `c`.
- [`db\document\utf8proc_unicode_version`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27665)
- [`db\document\utf8proc_version`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27676)

<a id="purpose-runtime"></a>
## Инициализация и ресурсы

Инициализация и завершение относятся к драйверу целиком. Запросы версии читают его сведения, а вспомогательные объекты optional хранят отдельно значение и признак его присутствия.

| Аргументы | Назначение и использование |
| --- | --- |
| `opt`, `buf`, `num`, `source`, `copy`, `required_major`, `required_minor`, `required_micro` | Optional-объект и копируемое значение, буфер случайных данных либо проверяемая тройка версии. usec задаёт интервал в микросекундах. |

- [`db\document\mongoc_check_version`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19905)
- [`db\document\mongoc_cleanup`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19919)
- [`db\document\mongoc_get_major_version`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23594)
- [`db\document\mongoc_get_micro_version`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23605)
- [`db\document\mongoc_get_minor_version`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23616)
- [`db\document\mongoc_get_version`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23627)
- [`db\document\mongoc_init`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24316)
- [`db\document\mongoc_optional_copy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24599)
- [`db\document\mongoc_optional_init`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24612)
- [`db\document\mongoc_optional_is_set`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24624)
- [`db\document\mongoc_rand_add`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24661)
- [`db\document\mongoc_rand_seed`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24675)
- [`db\document\mongoc_usleep_default_impl`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27038)

[Все группы операторов](../operators.ru.md)
