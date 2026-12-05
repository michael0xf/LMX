# Клиенты, серверы и параметры соединения

Клиенты, серверы и параметры соединения — библиотека MongoDB C Driver.

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)

Группа: `db\document`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| MongoDB C Driver | [Справка](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3) | Построение BSON-документов и клиентский API MongoDB. |

<a id="purpose-connection"></a>
## Клиенты, серверы и параметры соединения

URI задаёт адреса и параметры подключения. На его основе создают клиент или пул клиентов; описание сервера позволяет узнать выбранный узел и его свойства.

### URI и параметры подключения

- `db\document\mongoc_uri_copy`
- `db\document\mongoc_uri_destroy`
- `db\document\mongoc_uri_get_appname`
- `db\document\mongoc_uri_get_auth_mechanism`
- `db\document\mongoc_uri_get_auth_source`
- `db\document\mongoc_uri_get_compressors`
- `db\document\mongoc_uri_get_hosts`
- `db\document\mongoc_uri_get_mechanism_properties`
- `db\document\mongoc_uri_get_option_as_bool`
- `db\document\mongoc_uri_get_option_as_int32`
- `db\document\mongoc_uri_get_option_as_int64`
- `db\document\mongoc_uri_get_option_as_utf8`
- `db\document\mongoc_uri_get_options`
- `db\document\mongoc_uri_get_password`
- `db\document\mongoc_uri_get_replica_set`
- `db\document\mongoc_uri_get_srv_hostname`
- `db\document\mongoc_uri_get_srv_service_name`
- `db\document\mongoc_uri_get_string`
- `db\document\mongoc_uri_get_tls`
- `db\document\mongoc_uri_get_username`
- `db\document\mongoc_uri_has_option`
- `db\document\mongoc_uri_new`
- `db\document\mongoc_uri_new_for_host_port`
- `db\document\mongoc_uri_option_is_bool`
- `db\document\mongoc_uri_option_is_int32`
- `db\document\mongoc_uri_option_is_int64`
- `db\document\mongoc_uri_option_is_utf8`
- `db\document\mongoc_uri_set_appname`
- `db\document\mongoc_uri_set_auth_mechanism`
- `db\document\mongoc_uri_set_auth_source`
- `db\document\mongoc_uri_set_compressors`
- `db\document\mongoc_uri_set_mechanism_properties`
- `db\document\mongoc_uri_set_option_as_bool`
- `db\document\mongoc_uri_set_option_as_int32`
- `db\document\mongoc_uri_set_option_as_int64`
- `db\document\mongoc_uri_set_option_as_utf8`
- `db\document\mongoc_uri_set_password`
- `db\document\mongoc_uri_set_username`
- `db\document\mongoc_uri_unescape`

### Пул клиентов

- `db\document\mongoc_client_pool_append_metadata`
- `db\document\mongoc_client_pool_destroy`
- `db\document\mongoc_client_pool_max_size`
- `db\document\mongoc_client_pool_new`
- `db\document\mongoc_client_pool_pop`
- `db\document\mongoc_client_pool_push`
- `db\document\mongoc_client_pool_set_appname`
- `db\document\mongoc_client_pool_set_server_api`
- `db\document\mongoc_client_pool_set_ssl_opts`
- `db\document\mongoc_client_pool_try_pop`

### Клиенты и выполнение команд

- `db\document\mongoc_client_append_metadata`
- `db\document\mongoc_client_command_simple`
- `db\document\mongoc_client_command_simple_with_server_id`
- `db\document\mongoc_client_command_with_opts`
- `db\document\mongoc_client_destroy`
- `db\document\mongoc_client_get_server_description`
- `db\document\mongoc_client_get_server_descriptions`
- `db\document\mongoc_client_get_uri`
- `db\document\mongoc_client_new`
- `db\document\mongoc_client_new_from_uri`
- `db\document\mongoc_client_read_command_with_opts`
- `db\document\mongoc_client_read_write_command_with_opts`
- `db\document\mongoc_client_reset`
- `db\document\mongoc_client_select_server`
- `db\document\mongoc_client_set_appname`
- `db\document\mongoc_client_set_server_api`
- `db\document\mongoc_client_set_ssl_opts`
- `db\document\mongoc_client_set_usleep_impl` — Задать функцию ожидания во время сканирования.
- `db\document\mongoc_client_watch`
- `db\document\mongoc_client_write_command_with_opts`

### Серверы, топология и идентификация

- `db\document\gcp_identity_token_from_gcp_server` — Получить токен идентификации с сервера GCP аналогично `gcp_access_token_from_gcp_server`.
- `db\document\mongoc_server_api_copy`
- `db\document\mongoc_server_api_destroy`
- `db\document\mongoc_server_api_get_strict`
- `db\document\mongoc_server_api_get_version`
- `db\document\mongoc_server_api_new`
- `db\document\mongoc_server_api_strict`
- `db\document\mongoc_server_api_version_from_string`
- `db\document\mongoc_server_api_version_to_string`
- `db\document\mongoc_server_description_compressor_id`
- `db\document\mongoc_server_description_destroy`
- `db\document\mongoc_server_description_hello_response`
- `db\document\mongoc_server_description_host`
- `db\document\mongoc_server_description_id`
- `db\document\mongoc_server_description_last_update_time`
- `db\document\mongoc_server_description_new_copy`
- `db\document\mongoc_server_description_round_trip_time`
- `db\document\mongoc_server_description_type`
- `db\document\mongoc_server_descriptions_destroy_all`
- `db\document\mongoc_ssl_opt_get_default`

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)
