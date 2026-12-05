# Документные базы данных

Документные базы данных — библиотеки libbson, MongoDB C Driver и utf8proc.

[Все группы операторов](../operators.ru.md)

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

- `db\document\gcp_access_token_destroy` — Удалить токен сервисной учётной записи GCP и обнулить его память.
- `db\document\gcp_access_token_from_gcp_server` — Попытаться получить новый токен сервисной учётной записи GCP у сервера метаданных GCP.
- `db\document\gcp_access_token_try_parse_from_json` — Попытаться прочитать токен доступа GCP из JSON-ответа сервера метаданных.
- `db\document\gcp_request_destroy` — Удалить запрос GCP, созданный через `gcp_request_init()`.
- `db\document\gcp_request_init` — Инициализировать новый HTTP-запрос GCP.
- `db\document\mcd_azure_access_token_destroy` — Удалить объект токена доступа и обнулить его память.
- `db\document\mcd_azure_access_token_from_imds` — Попытаться получить новый токен доступа OAuth2 у HTTP-сервера Azure IMDS.
- `db\document\mcd_azure_access_token_try_init_from_json_str` — Попытаться прочитать токен доступа Azure из JSON-ответа сервера метаданных IMDS.
- `db\document\mcd_azure_imds_request_destroy` — Удалить запрос IMDS, созданный через `mcd_azure_imds_request_init()`.
- `db\document\mcd_azure_imds_request_init` — Инициализировать новый HTTP-запрос IMDS.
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
## Базы данных

Объект базы получают у клиента по имени. Через него выполняют команды, находят коллекции и читают метаданные; освобождение клиентского объекта базы отделено от удаления базы на сервере.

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
## Документы и значения

BCON строит BSON из последовательности описаний полей. Вложенные документы и массивы оформляются собственными границами, а вспомогательные проверки уточняют тип передаваемого значения.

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
## Курсоры и change streams

Курсор последовательно выдаёт документы результата. Change stream выдаёт события изменений и токен продолжения. Идентификаторы курсоров в сетевых сообщениях — отдельное представление протокола.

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
## Потоковое хранение файлов

GridFS хранит файл частями в коллекциях MongoDB. Потоки загрузки и выгрузки передают байты, а объект файла содержит имя, размер и метаданные; завершение потока и освобождение объекта выполняются явно.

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
## Unicode и нормализация текста

utf8proc декодирует UTF-8, классифицирует кодовые точки и выполняет нормализацию. NFC и NFD различаются композицией, NFKC и NFKD дополнительно учитывают совместимость символов.

- `db\document\utf8proc_NFC`
- `db\document\utf8proc_NFD`
- `db\document\utf8proc_NFKC` — Нормализовать в NFKC: `UTF8PROC_COMPOSE` и `UTF8PROC_COMPAT`.
- `db\document\utf8proc_NFKC_Casefold` — Нормализовать в NFKC_Casefold: `UTF8PROC_COMPOSE`, `UTF8PROC_COMPAT`, `UTF8PROC_CASEFOLD` и `UTF8PROC_IGNORE`.
- `db\document\utf8proc_NFKD` — Нормализовать в NFKD: `UTF8PROC_DECOMPOSE` и `UTF8PROC_COMPAT`.
- `db\document\utf8proc_category`
- `db\document\utf8proc_category_string`
- `db\document\utf8proc_charwidth` — Получить ширину символа по кодовой точке, как `wcwidth`, но вернуть `0` для непечатаемых символов вместо `-1`.
- `db\document\utf8proc_charwidth_ambiguous` — Проверить, относится ли кодовая точка к классу восточноазиатской ширины `A` (неоднозначная ширина).
- `db\document\utf8proc_codepoint_valid` — Проверить допустимость кодовой точки независимо от того, назначено ли ей значение в текущем стандарте Unicode.
- `db\document\utf8proc_decompose` — Разложить всю строку UTF-8, как `utf8proc_decompose_char()`, правильно упорядочив полученные последовательности.
- `db\document\utf8proc_decompose_char` — Разложить кодовую точку в массив кодовых точек.
- `db\document\utf8proc_decompose_custom` — Выполнить `utf8proc_decompose()`, предварительно вызвав `custom_func` для каждой кодовой точки `str` с указателем `custom_data`.
- `db\document\utf8proc_encode_char` — Закодировать кодовую точку в UTF-8 в массиве байтов по адресу `dst`.
- `db\document\utf8proc_errmsg`
- `db\document\utf8proc_get_property` — Получить свойства заданной кодовой точки.
- `db\document\utf8proc_grapheme_break` — Проверить границу графемы, как `utf8proc_grapheme_break_stateful()`, без дополнений алгоритма из Unicode 9.
- `db\document\utf8proc_grapheme_break_stateful` — Проверить, допустима ли граница графемы между двумя последовательными кодовыми точками по UAX#29.
- `db\document\utf8proc_islower` — Вернуть `1`, если кодовая точка `c` соответствует строчной букве, иначе `0`.
- `db\document\utf8proc_isupper` — Вернуть `1`, если кодовая точка `c` соответствует прописной букве, иначе `0`.
- `db\document\utf8proc_iterate` — Прочитать одну кодовую точку из последовательности UTF-8 по адресу `str`.
- `db\document\utf8proc_map` — Преобразовать строку UTF-8 `str` в новую строку UTF-8; выделить её через `malloc` и вернуть через `dstptr`.
- `db\document\utf8proc_map_custom` — Выполнить `utf8proc_map()`, предварительно вызвав `custom_func` для каждой кодовой точки `str` с указателем `custom_data`.
- `db\document\utf8proc_normalize_utf32` — Нормализовать `length` кодовых точек в `buffer`, сохранив результат в том же буфере.
- `db\document\utf8proc_reencode` — Перекодировать `length` кодовых точек в UTF-8, сохранив результат в том же `buffer`.
- `db\document\utf8proc_tolower` — Получить строчный вариант кодовой точки `c`; если его нет или кодовая точка недопустима, вернуть `c`.
- `db\document\utf8proc_totitle` — Получить титульный вариант кодовой точки `c`; если его нет или кодовая точка недопустима, вернуть `c`.
- `db\document\utf8proc_toupper` — Получить прописной вариант кодовой точки `c`; если его нет или кодовая точка недопустима, вернуть `c`.
- `db\document\utf8proc_unicode_version`
- `db\document\utf8proc_version`

<a id="purpose-runtime"></a>
## Инициализация и ресурсы

Инициализация и завершение относятся к драйверу целиком. Запросы версии читают его сведения, а вспомогательные объекты optional хранят отдельно значение и признак его присутствия.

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

[Все группы операторов](../operators.ru.md)
