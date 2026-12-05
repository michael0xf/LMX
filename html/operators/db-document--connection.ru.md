# Клиенты, серверы и параметры соединения

Клиенты, серверы и параметры соединения — библиотека MongoDB C Driver.

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\document`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| MongoDB C Driver | [Справка](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3) | Построение BSON-документов и клиентский API MongoDB. |

<a id="purpose-connection"></a>
## Клиенты, серверы и параметры соединения

URI задаёт адреса и параметры подключения. На его основе создают клиент или пул клиентов; описание сервера позволяет узнать выбранный узел и его свойства.

### URI и параметры подключения

| Аргументы | Назначение и использование |
| --- | --- |
| `uri`, `option`, `value`, `key`, `fallback`, `uri_string`, `hostname`, `port` | Имя базы/коллекции либо адрес и параметры подключения. URI-методы читают или меняют отдельную option; fallback возвращается при отсутствии значения. |

- [`db\document\mongoc_uri_copy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26394)
- [`db\document\mongoc_uri_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26406)
- [`db\document\mongoc_uri_get_appname`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26418)
- [`db\document\mongoc_uri_get_auth_mechanism`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26430)
- [`db\document\mongoc_uri_get_auth_source`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26442)
- [`db\document\mongoc_uri_get_compressors`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26454)
- [`db\document\mongoc_uri_get_hosts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26490)
- [`db\document\mongoc_uri_get_mechanism_properties`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26502)
- [`db\document\mongoc_uri_get_option_as_bool`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26515)
- [`db\document\mongoc_uri_get_option_as_int32`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26529)
- [`db\document\mongoc_uri_get_option_as_int64`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26543)
- [`db\document\mongoc_uri_get_option_as_utf8`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26557)
- [`db\document\mongoc_uri_get_options`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26571)
- [`db\document\mongoc_uri_get_password`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26583)
- [`db\document\mongoc_uri_get_replica_set`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26619)
- [`db\document\mongoc_uri_get_srv_hostname`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26643)
- [`db\document\mongoc_uri_get_srv_service_name`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26655)
- [`db\document\mongoc_uri_get_string`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26667)
- [`db\document\mongoc_uri_get_tls`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26679)
- [`db\document\mongoc_uri_get_username`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26691)
- [`db\document\mongoc_uri_has_option`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26715)
- [`db\document\mongoc_uri_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26728)
- [`db\document\mongoc_uri_new_for_host_port`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26740)
- [`db\document\mongoc_uri_option_is_bool`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26766)
- [`db\document\mongoc_uri_option_is_int32`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26778)
- [`db\document\mongoc_uri_option_is_int64`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26790)
- [`db\document\mongoc_uri_option_is_utf8`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26802)
- [`db\document\mongoc_uri_set_appname`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26814)
- [`db\document\mongoc_uri_set_auth_mechanism`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26827)
- [`db\document\mongoc_uri_set_auth_source`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26840)
- [`db\document\mongoc_uri_set_compressors`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26853)
- [`db\document\mongoc_uri_set_mechanism_properties`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26879)
- [`db\document\mongoc_uri_set_option_as_bool`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26892)
- [`db\document\mongoc_uri_set_option_as_int32`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26906)
- [`db\document\mongoc_uri_set_option_as_int64`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26920)
- [`db\document\mongoc_uri_set_option_as_utf8`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26934)
- [`db\document\mongoc_uri_set_password`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26948)
- [`db\document\mongoc_uri_set_username`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27000)
- [`db\document\mongoc_uri_unescape`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27026)

### Пул клиентов

| Аргументы | Назначение и использование |
| --- | --- |
| `pool`, `client` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `uri`, `name` | Имя базы/коллекции либо адрес и параметры подключения. URI-методы читают или меняют отдельную option; fallback возвращается при отсутствии значения. |
| `opts` | Опции выполнения и правила чтения/подтверждения записи. Передают готовый документ опций или подготовленный объект read/write concern нужной операции. |
| `max_pool_size`, `appname`, `api`, `name`, `version`, `platform` | Предел пула, имя приложения, версия Server API и сведения о клиентском драйвере. Пользовательский обработчик ожидания получает своё user_data. |

- [`db\document\mongoc_client_pool_append_metadata`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21420)
- [`db\document\mongoc_client_pool_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21435)
- [`db\document\mongoc_client_pool_max_size`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21461)
- [`db\document\mongoc_client_pool_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21474)
- [`db\document\mongoc_client_pool_pop`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21499)
- [`db\document\mongoc_client_pool_push`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21511)
- [`db\document\mongoc_client_pool_set_appname`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21538)
- [`db\document\mongoc_client_pool_set_server_api`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21577)
- [`db\document\mongoc_client_pool_set_ssl_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21591)
- [`db\document\mongoc_client_pool_try_pop`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21617)

### Клиенты и выполнение команд

| Аргументы | Назначение и использование |
| --- | --- |
| `client` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error`, `reply` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `db_name`, `uri`, `uri_string`, `name` | Имя базы/коллекции либо адрес и параметры подключения. URI-методы читают или меняют отдельную option; fallback возвращается при отсутствии значения. |
| `command`, `pipeline` | BSON-описание команды, pipeline, условия выбора или новых данных. Для нескольких документов n_documents задаёт число элементов массива. |
| `opts`, `read_prefs` | Опции выполнения и правила чтения/подтверждения записи. Передают готовый документ опций или подготовленный объект read/write concern нужной операции. |
| `appname`, `api`, `name`, `version`, `platform`, `n`, `usleep_func`, `user_data` | Предел пула, имя приложения, версия Server API и сведения о клиентском драйвере. Пользовательский обработчик ожидания получает своё user_data. |

- [`db\document\mongoc_client_append_metadata`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19930)
- [`db\document\mongoc_client_command_simple`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19957)
- [`db\document\mongoc_client_command_simple_with_server_id`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19974)
- [`db\document\mongoc_client_command_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19992)
- [`db\document\mongoc_client_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L20010)
- [`db\document\mongoc_client_get_server_description`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21333)
- [`db\document\mongoc_client_get_server_descriptions`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21346)
- [`db\document\mongoc_client_get_uri`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21359)
- [`db\document\mongoc_client_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21383)
- [`db\document\mongoc_client_new_from_uri`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21395)
- [`db\document\mongoc_client_read_command_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21629)
- [`db\document\mongoc_client_read_write_command_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21647)
- [`db\document\mongoc_client_reset`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21665)
- [`db\document\mongoc_client_select_server`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21677)
- [`db\document\mongoc_client_set_appname`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21942)
- [`db\document\mongoc_client_set_server_api`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22007)
- [`db\document\mongoc_client_set_ssl_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22034)
- [`db\document\mongoc_client_set_usleep_impl`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22074) — Задать функцию ожидания во время сканирования.
- [`db\document\mongoc_client_watch`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22115)
- [`db\document\mongoc_client_write_command_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22129)

### Серверы, топология и идентификация

| Аргументы | Назначение и использование |
| --- | --- |
| `out`, `error` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `opt_timer` | Обработчик получения удостоверений, его пользовательские данные и параметры обращения к сервису токенов. |
| `description`, `api`, `version`, `sds`, `strict`, `n` | Описание сервера или настройка Server API; массив описаний сопровождается числом элементов, strict включает строгий режим API. |

- [`db\document\gcp_identity_token_from_gcp_server`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16052) — Получить токен идентификации с сервера GCP аналогично `gcp_access_token_from_gcp_server`.
- [`db\document\mongoc_server_api_copy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24945)
- [`db\document\mongoc_server_api_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24970)
- [`db\document\mongoc_server_api_get_strict`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24994)
- [`db\document\mongoc_server_api_get_version`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25006)
- [`db\document\mongoc_server_api_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25018)
- [`db\document\mongoc_server_api_strict`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25030)
- [`db\document\mongoc_server_api_version_from_string`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25043)
- [`db\document\mongoc_server_api_version_to_string`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25056)
- [`db\document\mongoc_server_description_compressor_id`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25068)
- [`db\document\mongoc_server_description_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25080)
- [`db\document\mongoc_server_description_hello_response`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25092)
- [`db\document\mongoc_server_description_host`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25104)
- [`db\document\mongoc_server_description_id`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25116)
- [`db\document\mongoc_server_description_last_update_time`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25128)
- [`db\document\mongoc_server_description_new_copy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25140)
- [`db\document\mongoc_server_description_round_trip_time`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25152)
- [`db\document\mongoc_server_description_type`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25164)
- [`db\document\mongoc_server_descriptions_destroy_all`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25176)
- [`db\document\mongoc_ssl_opt_get_default`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25572)

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)
