# Клиенты, серверы и параметры соединения

Клиенты, серверы и параметры соединения — библиотека MongoDB C Driver.

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\document`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| MongoDB C Driver | [Справка](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L1008) | Построение BSON-документов и клиентский API MongoDB. |

<a id="purpose-connection"></a>
## Клиенты, серверы и параметры соединения

URI задаёт адреса и параметры подключения. На его основе создают клиент или пул клиентов; описание сервера позволяет узнать выбранный узел и его свойства.

### URI и параметры подключения

| Аргументы | Назначение и использование |
| --- | --- |
| `uri`, `option`, `value`, `key`, `fallback`, `uri_string`, `hostname`, `port` | Имя базы/коллекции либо адрес и параметры подключения. URI-методы читают или меняют отдельную option; fallback возвращается при отсутствии значения. |

- [`db\document\mongoc_uri_copy`](../../docs/core_catalog/bindings/db.lm2#L19309)
- [`db\document\mongoc_uri_destroy`](../../docs/core_catalog/bindings/db.lm2#L19310)
- [`db\document\mongoc_uri_get_appname`](../../docs/core_catalog/bindings/db.lm2#L19311)
- [`db\document\mongoc_uri_get_auth_mechanism`](../../docs/core_catalog/bindings/db.lm2#L19312)
- [`db\document\mongoc_uri_get_auth_source`](../../docs/core_catalog/bindings/db.lm2#L19313)
- [`db\document\mongoc_uri_get_compressors`](../../docs/core_catalog/bindings/db.lm2#L19314)
- [`db\document\mongoc_uri_get_hosts`](../../docs/core_catalog/bindings/db.lm2#L19317)
- [`db\document\mongoc_uri_get_mechanism_properties`](../../docs/core_catalog/bindings/db.lm2#L19318)
- [`db\document\mongoc_uri_get_option_as_bool`](../../docs/core_catalog/bindings/db.lm2#L19319)
- [`db\document\mongoc_uri_get_option_as_int32`](../../docs/core_catalog/bindings/db.lm2#L19320)
- [`db\document\mongoc_uri_get_option_as_int64`](../../docs/core_catalog/bindings/db.lm2#L19321)
- [`db\document\mongoc_uri_get_option_as_utf8`](../../docs/core_catalog/bindings/db.lm2#L19322)
- [`db\document\mongoc_uri_get_options`](../../docs/core_catalog/bindings/db.lm2#L19323)
- [`db\document\mongoc_uri_get_password`](../../docs/core_catalog/bindings/db.lm2#L19324)
- [`db\document\mongoc_uri_get_replica_set`](../../docs/core_catalog/bindings/db.lm2#L19327)
- [`db\document\mongoc_uri_get_srv_hostname`](../../docs/core_catalog/bindings/db.lm2#L19329)
- [`db\document\mongoc_uri_get_srv_service_name`](../../docs/core_catalog/bindings/db.lm2#L19330)
- [`db\document\mongoc_uri_get_string`](../../docs/core_catalog/bindings/db.lm2#L19331)
- [`db\document\mongoc_uri_get_tls`](../../docs/core_catalog/bindings/db.lm2#L19332)
- [`db\document\mongoc_uri_get_username`](../../docs/core_catalog/bindings/db.lm2#L19333)
- [`db\document\mongoc_uri_has_option`](../../docs/core_catalog/bindings/db.lm2#L19335)
- [`db\document\mongoc_uri_new`](../../docs/core_catalog/bindings/db.lm2#L19336)
- [`db\document\mongoc_uri_new_for_host_port`](../../docs/core_catalog/bindings/db.lm2#L19337)
- [`db\document\mongoc_uri_option_is_bool`](../../docs/core_catalog/bindings/db.lm2#L19339)
- [`db\document\mongoc_uri_option_is_int32`](../../docs/core_catalog/bindings/db.lm2#L19340)
- [`db\document\mongoc_uri_option_is_int64`](../../docs/core_catalog/bindings/db.lm2#L19341)
- [`db\document\mongoc_uri_option_is_utf8`](../../docs/core_catalog/bindings/db.lm2#L19342)
- [`db\document\mongoc_uri_set_appname`](../../docs/core_catalog/bindings/db.lm2#L19343)
- [`db\document\mongoc_uri_set_auth_mechanism`](../../docs/core_catalog/bindings/db.lm2#L19344)
- [`db\document\mongoc_uri_set_auth_source`](../../docs/core_catalog/bindings/db.lm2#L19345)
- [`db\document\mongoc_uri_set_compressors`](../../docs/core_catalog/bindings/db.lm2#L19346)
- [`db\document\mongoc_uri_set_mechanism_properties`](../../docs/core_catalog/bindings/db.lm2#L19348)
- [`db\document\mongoc_uri_set_option_as_bool`](../../docs/core_catalog/bindings/db.lm2#L19349)
- [`db\document\mongoc_uri_set_option_as_int32`](../../docs/core_catalog/bindings/db.lm2#L19350)
- [`db\document\mongoc_uri_set_option_as_int64`](../../docs/core_catalog/bindings/db.lm2#L19351)
- [`db\document\mongoc_uri_set_option_as_utf8`](../../docs/core_catalog/bindings/db.lm2#L19352)
- [`db\document\mongoc_uri_set_password`](../../docs/core_catalog/bindings/db.lm2#L19353)
- [`db\document\mongoc_uri_set_username`](../../docs/core_catalog/bindings/db.lm2#L19357)
- [`db\document\mongoc_uri_unescape`](../../docs/core_catalog/bindings/db.lm2#L19359)

### Пул клиентов

| Аргументы | Назначение и использование |
| --- | --- |
| `pool`, `client` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `uri`, `name` | Имя базы/коллекции либо адрес и параметры подключения. URI-методы читают или меняют отдельную option; fallback возвращается при отсутствии значения. |
| `opts` | Опции выполнения и правила чтения/подтверждения записи. Передают готовый документ опций или подготовленный объект read/write concern нужной операции. |
| `max_pool_size`, `appname`, `api`, `name`, `version`, `platform` | Предел пула, имя приложения, версия Server API и сведения о клиентском драйвере. Пользовательский обработчик ожидания получает своё user_data. |

- [`db\document\mongoc_client_pool_append_metadata`](../../docs/core_catalog/bindings/db.lm2#L18932)
- [`db\document\mongoc_client_pool_destroy`](../../docs/core_catalog/bindings/db.lm2#L18933)
- [`db\document\mongoc_client_pool_max_size`](../../docs/core_catalog/bindings/db.lm2#L18935)
- [`db\document\mongoc_client_pool_new`](../../docs/core_catalog/bindings/db.lm2#L18936)
- [`db\document\mongoc_client_pool_pop`](../../docs/core_catalog/bindings/db.lm2#L18938)
- [`db\document\mongoc_client_pool_push`](../../docs/core_catalog/bindings/db.lm2#L18939)
- [`db\document\mongoc_client_pool_set_appname`](../../docs/core_catalog/bindings/db.lm2#L18941)
- [`db\document\mongoc_client_pool_set_server_api`](../../docs/core_catalog/bindings/db.lm2#L18944)
- [`db\document\mongoc_client_pool_set_ssl_opts`](../../docs/core_catalog/bindings/db.lm2#L18945)
- [`db\document\mongoc_client_pool_try_pop`](../../docs/core_catalog/bindings/db.lm2#L18947)

### Клиенты и выполнение команд

| Аргументы | Назначение и использование |
| --- | --- |
| `client` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error`, `reply` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `db_name`, `uri`, `uri_string`, `name` | Имя базы/коллекции либо адрес и параметры подключения. URI-методы читают или меняют отдельную option; fallback возвращается при отсутствии значения. |
| `command`, `pipeline` | BSON-описание команды, pipeline, условия выбора или новых данных. Для нескольких документов n_documents задаёт число элементов массива. |
| `opts`, `read_prefs` | Опции выполнения и правила чтения/подтверждения записи. Передают готовый документ опций или подготовленный объект read/write concern нужной операции. |
| `appname`, `api`, `name`, `version`, `platform`, `n`, `usleep_func`, `user_data` | Предел пула, имя приложения, версия Server API и сведения о клиентском драйвере. Пользовательский обработчик ожидания получает своё user_data. |

- [`db\document\mongoc_client_append_metadata`](../../docs/core_catalog/bindings/db.lm2#L18818)
- [`db\document\mongoc_client_command_simple`](../../docs/core_catalog/bindings/db.lm2#L18820)
- [`db\document\mongoc_client_command_simple_with_server_id`](../../docs/core_catalog/bindings/db.lm2#L18821)
- [`db\document\mongoc_client_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L18822)
- [`db\document\mongoc_client_destroy`](../../docs/core_catalog/bindings/db.lm2#L18823)
- [`db\document\mongoc_client_get_server_description`](../../docs/core_catalog/bindings/db.lm2#L18925)
- [`db\document\mongoc_client_get_server_descriptions`](../../docs/core_catalog/bindings/db.lm2#L18926)
- [`db\document\mongoc_client_get_uri`](../../docs/core_catalog/bindings/db.lm2#L18927)
- [`db\document\mongoc_client_new`](../../docs/core_catalog/bindings/db.lm2#L18929)
- [`db\document\mongoc_client_new_from_uri`](../../docs/core_catalog/bindings/db.lm2#L18930)
- [`db\document\mongoc_client_read_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L18948)
- [`db\document\mongoc_client_read_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L18949)
- [`db\document\mongoc_client_reset`](../../docs/core_catalog/bindings/db.lm2#L18950)
- [`db\document\mongoc_client_select_server`](../../docs/core_catalog/bindings/db.lm2#L18951)
- [`db\document\mongoc_client_set_appname`](../../docs/core_catalog/bindings/db.lm2#L18971)
- [`db\document\mongoc_client_set_server_api`](../../docs/core_catalog/bindings/db.lm2#L18976)
- [`db\document\mongoc_client_set_ssl_opts`](../../docs/core_catalog/bindings/db.lm2#L18978)
- [`db\document\mongoc_client_set_usleep_impl`](../../docs/core_catalog/bindings/db.lm2#L18981) — Задать функцию ожидания во время сканирования.
- [`db\document\mongoc_client_watch`](../../docs/core_catalog/bindings/db.lm2#L18984)
- [`db\document\mongoc_client_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L18985)

### Серверы, топология и идентификация

| Аргументы | Назначение и использование |
| --- | --- |
| `out`, `error` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `opt_timer` | Обработчик получения удостоверений, его пользовательские данные и параметры обращения к сервису токенов. |
| `description`, `api`, `version`, `sds`, `strict`, `n` | Описание сервера или настройка Server API; массив описаний сопровождается числом элементов, strict включает строгий режим API. |

- [`db\document\gcp_identity_token_from_gcp_server`](../../docs/core_catalog/bindings/db.lm2#L18513) — Получить токен идентификации с сервера GCP аналогично `gcp_access_token_from_gcp_server`.
- [`db\document\mongoc_server_api_copy`](../../docs/core_catalog/bindings/db.lm2#L19196)
- [`db\document\mongoc_server_api_destroy`](../../docs/core_catalog/bindings/db.lm2#L19198)
- [`db\document\mongoc_server_api_get_strict`](../../docs/core_catalog/bindings/db.lm2#L19200)
- [`db\document\mongoc_server_api_get_version`](../../docs/core_catalog/bindings/db.lm2#L19201)
- [`db\document\mongoc_server_api_new`](../../docs/core_catalog/bindings/db.lm2#L19202)
- [`db\document\mongoc_server_api_strict`](../../docs/core_catalog/bindings/db.lm2#L19203)
- [`db\document\mongoc_server_api_version_from_string`](../../docs/core_catalog/bindings/db.lm2#L19204)
- [`db\document\mongoc_server_api_version_to_string`](../../docs/core_catalog/bindings/db.lm2#L19205)
- [`db\document\mongoc_server_description_compressor_id`](../../docs/core_catalog/bindings/db.lm2#L19206)
- [`db\document\mongoc_server_description_destroy`](../../docs/core_catalog/bindings/db.lm2#L19207)
- [`db\document\mongoc_server_description_hello_response`](../../docs/core_catalog/bindings/db.lm2#L19208)
- [`db\document\mongoc_server_description_host`](../../docs/core_catalog/bindings/db.lm2#L19209)
- [`db\document\mongoc_server_description_id`](../../docs/core_catalog/bindings/db.lm2#L19210)
- [`db\document\mongoc_server_description_last_update_time`](../../docs/core_catalog/bindings/db.lm2#L19211)
- [`db\document\mongoc_server_description_new_copy`](../../docs/core_catalog/bindings/db.lm2#L19212)
- [`db\document\mongoc_server_description_round_trip_time`](../../docs/core_catalog/bindings/db.lm2#L19213)
- [`db\document\mongoc_server_description_type`](../../docs/core_catalog/bindings/db.lm2#L19214)
- [`db\document\mongoc_server_descriptions_destroy_all`](../../docs/core_catalog/bindings/db.lm2#L19215)
- [`db\document\mongoc_ssl_opt_get_default`](../../docs/core_catalog/bindings/db.lm2#L19245)

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)
