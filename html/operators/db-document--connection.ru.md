# Клиенты, серверы и параметры соединения

Клиенты, серверы и параметры соединения — библиотека MongoDB C Driver.

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\document`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| MongoDB C Driver | [Справка](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L915) | Построение BSON-документов и клиентский API MongoDB. |

<a id="purpose-connection"></a>
## Клиенты, серверы и параметры соединения

URI задаёт адреса и параметры подключения. На его основе создают клиент или пул клиентов; описание сервера позволяет узнать выбранный узел и его свойства.

### URI и параметры подключения

| Аргументы | Назначение и использование |
| --- | --- |
| `uri`, `option`, `value`, `key`, `fallback`, `uri_string`, `hostname`, `port` | Имя базы/коллекции либо адрес и параметры подключения. URI-методы читают или меняют отдельную option; fallback возвращается при отсутствии значения. |

- [`db\document\mongoc_uri_copy`](../../docs/core_catalog/bindings/db.lm2#L8176)
- [`db\document\mongoc_uri_destroy`](../../docs/core_catalog/bindings/db.lm2#L8181)
- [`db\document\mongoc_uri_get_appname`](../../docs/core_catalog/bindings/db.lm2#L8186)
- [`db\document\mongoc_uri_get_auth_mechanism`](../../docs/core_catalog/bindings/db.lm2#L8191)
- [`db\document\mongoc_uri_get_auth_source`](../../docs/core_catalog/bindings/db.lm2#L8196)
- [`db\document\mongoc_uri_get_compressors`](../../docs/core_catalog/bindings/db.lm2#L8201)
- [`db\document\mongoc_uri_get_hosts`](../../docs/core_catalog/bindings/db.lm2#L8216)
- [`db\document\mongoc_uri_get_mechanism_properties`](../../docs/core_catalog/bindings/db.lm2#L8371)
- [`db\document\mongoc_uri_get_option_as_bool`](../../docs/core_catalog/bindings/db.lm2#L2387)
- [`db\document\mongoc_uri_get_option_as_int32`](../../docs/core_catalog/bindings/db.lm2#L2447)
- [`db\document\mongoc_uri_get_option_as_int64`](../../docs/core_catalog/bindings/db.lm2#L2501)
- [`db\document\mongoc_uri_get_option_as_utf8`](../../docs/core_catalog/bindings/db.lm2#L8326)
- [`db\document\mongoc_uri_get_options`](../../docs/core_catalog/bindings/db.lm2#L8221)
- [`db\document\mongoc_uri_get_password`](../../docs/core_catalog/bindings/db.lm2#L8226)
- [`db\document\mongoc_uri_get_replica_set`](../../docs/core_catalog/bindings/db.lm2#L8241)
- [`db\document\mongoc_uri_get_srv_hostname`](../../docs/core_catalog/bindings/db.lm2#L8251)
- [`db\document\mongoc_uri_get_srv_service_name`](../../docs/core_catalog/bindings/db.lm2#L8256)
- [`db\document\mongoc_uri_get_string`](../../docs/core_catalog/bindings/db.lm2#L8261)
- [`db\document\mongoc_uri_get_tls`](../../docs/core_catalog/bindings/db.lm2#L8266)
- [`db\document\mongoc_uri_get_username`](../../docs/core_catalog/bindings/db.lm2#L8271)
- [`db\document\mongoc_uri_has_option`](../../docs/core_catalog/bindings/db.lm2#L8314)
- [`db\document\mongoc_uri_new`](../../docs/core_catalog/bindings/db.lm2#L8455)
- [`db\document\mongoc_uri_new_for_host_port`](../../docs/core_catalog/bindings/db.lm2#L3007)
- [`db\document\mongoc_uri_option_is_bool`](../../docs/core_catalog/bindings/db.lm2#L6120)
- [`db\document\mongoc_uri_option_is_int32`](../../docs/core_catalog/bindings/db.lm2#L6125)
- [`db\document\mongoc_uri_option_is_int64`](../../docs/core_catalog/bindings/db.lm2#L6130)
- [`db\document\mongoc_uri_option_is_utf8`](../../docs/core_catalog/bindings/db.lm2#L6135)
- [`db\document\mongoc_uri_set_appname`](../../docs/core_catalog/bindings/db.lm2#L8409)
- [`db\document\mongoc_uri_set_auth_mechanism`](../../docs/core_catalog/bindings/db.lm2#L8414)
- [`db\document\mongoc_uri_set_auth_source`](../../docs/core_catalog/bindings/db.lm2#L8419)
- [`db\document\mongoc_uri_set_compressors`](../../docs/core_catalog/bindings/db.lm2#L8424)
- [`db\document\mongoc_uri_set_mechanism_properties`](../../docs/core_catalog/bindings/db.lm2#L8376)
- [`db\document\mongoc_uri_set_option_as_bool`](../../docs/core_catalog/bindings/db.lm2#L2399)
- [`db\document\mongoc_uri_set_option_as_int32`](../../docs/core_catalog/bindings/db.lm2#L2459)
- [`db\document\mongoc_uri_set_option_as_int64`](../../docs/core_catalog/bindings/db.lm2#L2513)
- [`db\document\mongoc_uri_set_option_as_utf8`](../../docs/core_catalog/bindings/db.lm2#L8338)
- [`db\document\mongoc_uri_set_password`](../../docs/core_catalog/bindings/db.lm2#L8349)
- [`db\document\mongoc_uri_set_username`](../../docs/core_catalog/bindings/db.lm2#L8398)
- [`db\document\mongoc_uri_unescape`](../../docs/core_catalog/bindings/db.lm2#L5537)

### Пул клиентов

| Аргументы | Назначение и использование |
| --- | --- |
| `pool`, `client` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `uri`, `name` | Имя базы/коллекции либо адрес и параметры подключения. URI-методы читают или меняют отдельную option; fallback возвращается при отсутствии значения. |
| `opts` | Опции выполнения и правила чтения/подтверждения записи. Передают готовый документ опций или подготовленный объект read/write concern нужной операции. |
| `max_pool_size`, `appname`, `api`, `name`, `version`, `platform` | Предел пула, имя приложения, версия Server API и сведения о клиентском драйвере. Пользовательский обработчик ожидания получает своё user_data. |

- [`db\document\mongoc_client_pool_append_metadata`](../../docs/core_catalog/bindings/db.lm2#L6854)
- [`db\document\mongoc_client_pool_destroy`](../../docs/core_catalog/bindings/db.lm2#L6774)
- [`db\document\mongoc_client_pool_max_size`](../../docs/core_catalog/bindings/db.lm2#L3090)
- [`db\document\mongoc_client_pool_new`](../../docs/core_catalog/bindings/db.lm2#L8171)
- [`db\document\mongoc_client_pool_pop`](../../docs/core_catalog/bindings/db.lm2#L6779)
- [`db\document\mongoc_client_pool_push`](../../docs/core_catalog/bindings/db.lm2#L6841)
- [`db\document\mongoc_client_pool_set_appname`](../../docs/core_catalog/bindings/db.lm2#L6807)
- [`db\document\mongoc_client_pool_set_server_api`](../../docs/core_catalog/bindings/db.lm2#L6796)
- [`db\document\mongoc_client_pool_set_ssl_opts`](../../docs/core_catalog/bindings/db.lm2#L6865)
- [`db\document\mongoc_client_pool_try_pop`](../../docs/core_catalog/bindings/db.lm2#L6784)

### Клиенты и выполнение команд

| Аргументы | Назначение и использование |
| --- | --- |
| `client` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error`, `reply` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `db_name`, `uri`, `uri_string`, `name` | Имя базы/коллекции либо адрес и параметры подключения. URI-методы читают или меняют отдельную option; fallback возвращается при отсутствии значения. |
| `command`, `pipeline` | BSON-описание команды, pipeline, условия выбора или новых данных. Для нескольких документов n_documents задаёт число элементов массива. |
| `opts`, `read_prefs` | Опции выполнения и правила чтения/подтверждения записи. Передают готовый документ опций или подготовленный объект read/write concern нужной операции. |
| `appname`, `api`, `name`, `version`, `platform`, `n`, `usleep_func`, `user_data` | Предел пула, имя приложения, версия Server API и сведения о клиентском драйвере. Пользовательский обработчик ожидания получает своё user_data. |

- [`db\document\mongoc_client_append_metadata`](../../docs/core_catalog/bindings/db.lm2#L4420)
- [`db\document\mongoc_client_command_simple`](../../docs/core_catalog/bindings/db.lm2#L4369)
- [`db\document\mongoc_client_command_simple_with_server_id`](../../docs/core_catalog/bindings/db.lm2#L2970)
- [`db\document\mongoc_client_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L4344)
- [`db\document\mongoc_client_destroy`](../../docs/core_catalog/bindings/db.lm2#L4207)
- [`db\document\mongoc_client_get_server_description`](../../docs/core_catalog/bindings/db.lm2#L3030)
- [`db\document\mongoc_client_get_server_descriptions`](../../docs/core_catalog/bindings/db.lm2#L4396)
- [`db\document\mongoc_client_get_uri`](../../docs/core_catalog/bindings/db.lm2#L4232)
- [`db\document\mongoc_client_new`](../../docs/core_catalog/bindings/db.lm2#L8450)
- [`db\document\mongoc_client_new_from_uri`](../../docs/core_catalog/bindings/db.lm2#L8166)
- [`db\document\mongoc_client_read_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L4349)
- [`db\document\mongoc_client_read_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L4354)
- [`db\document\mongoc_client_reset`](../../docs/core_catalog/bindings/db.lm2#L4242)
- [`db\document\mongoc_client_select_server`](../../docs/core_catalog/bindings/db.lm2#L1302)
- [`db\document\mongoc_client_set_appname`](../../docs/core_catalog/bindings/db.lm2#L4265)
- [`db\document\mongoc_client_set_server_api`](../../docs/core_catalog/bindings/db.lm2#L4254)
- [`db\document\mongoc_client_set_ssl_opts`](../../docs/core_catalog/bindings/db.lm2#L4436)
- [`db\document\mongoc_client_set_usleep_impl`](../../docs/core_catalog/bindings/db.lm2#L1957) — Задать функцию ожидания во время сканирования.
- [`db\document\mongoc_client_watch`](../../docs/core_catalog/bindings/db.lm2#L4475)
- [`db\document\mongoc_client_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L4328)

### Серверы, топология и идентификация

| Аргументы | Назначение и использование |
| --- | --- |
| `out`, `error` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `opt_timer` | Обработчик получения удостоверений, его пользовательские данные и параметры обращения к сервису токенов. |
| `description`, `api`, `version`, `sds`, `strict`, `n` | Описание сервера или настройка Server API; массив описаний сопровождается числом элементов, strict включает строгий режим API. |

- [`db\document\gcp_identity_token_from_gcp_server`](../../docs/core_catalog/bindings/db.lm2#L2925) — Получить токен идентификации с сервера GCP аналогично `gcp_access_token_from_gcp_server`.
- [`db\document\mongoc_server_api_copy`](../../docs/core_catalog/bindings/db.lm2#L3718)
- [`db\document\mongoc_server_api_destroy`](../../docs/core_catalog/bindings/db.lm2#L3723)
- [`db\document\mongoc_server_api_get_strict`](../../docs/core_catalog/bindings/db.lm2#L3733)
- [`db\document\mongoc_server_api_get_version`](../../docs/core_catalog/bindings/db.lm2#L3738)
- [`db\document\mongoc_server_api_new`](../../docs/core_catalog/bindings/db.lm2#L3602)
- [`db\document\mongoc_server_api_strict`](../../docs/core_catalog/bindings/db.lm2#L1114)
- [`db\document\mongoc_server_api_version_from_string`](../../docs/core_catalog/bindings/db.lm2#L8477)
- [`db\document\mongoc_server_api_version_to_string`](../../docs/core_catalog/bindings/db.lm2#L3607)
- [`db\document\mongoc_server_description_compressor_id`](../../docs/core_catalog/bindings/db.lm2#L5413)
- [`db\document\mongoc_server_description_destroy`](../../docs/core_catalog/bindings/db.lm2#L5418)
- [`db\document\mongoc_server_description_hello_response`](../../docs/core_catalog/bindings/db.lm2#L5423)
- [`db\document\mongoc_server_description_host`](../../docs/core_catalog/bindings/db.lm2#L5428)
- [`db\document\mongoc_server_description_id`](../../docs/core_catalog/bindings/db.lm2#L5433)
- [`db\document\mongoc_server_description_last_update_time`](../../docs/core_catalog/bindings/db.lm2#L5438)
- [`db\document\mongoc_server_description_new_copy`](../../docs/core_catalog/bindings/db.lm2#L5443)
- [`db\document\mongoc_server_description_round_trip_time`](../../docs/core_catalog/bindings/db.lm2#L5448)
- [`db\document\mongoc_server_description_type`](../../docs/core_catalog/bindings/db.lm2#L5453)
- [`db\document\mongoc_server_descriptions_destroy_all`](../../docs/core_catalog/bindings/db.lm2#L2111)
- [`db\document\mongoc_ssl_opt_get_default`](../../docs/core_catalog/bindings/db.lm2#L3404)

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)
