# Наблюдение и диагностика

Наблюдение и диагностика — библиотеки libbson и MongoDB C Driver.

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\document`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libbson и MongoDB C Driver | [Справка](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L915) | Построение BSON-документов и клиентский API MongoDB. |

<a id="purpose-monitoring"></a>
## Наблюдение и диагностика

Обработчики APM получают события команд, соединений и состояния серверов. Методы доступа читают параметры уже полученного события; настройки журналирования определяют уровень и способ вывода сообщений.

### События команд

| Аргументы | Назначение и использование |
| --- | --- |
| `error` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `event`, `callbacks`, `cb` | Событие или запись журнала для чтения; callbacks/cb/log_func задают обработчики, context/user_data передают их пользовательское состояние. |

- [`db\document\mongoc_apm_command_failed_get_command_name`](../../docs/core_catalog/bindings/db.lm2#L5547)
- [`db\document\mongoc_apm_command_failed_get_context`](../../docs/core_catalog/bindings/db.lm2#L5552)
- [`db\document\mongoc_apm_command_failed_get_database_name`](../../docs/core_catalog/bindings/db.lm2#L5557)
- [`db\document\mongoc_apm_command_failed_get_duration`](../../docs/core_catalog/bindings/db.lm2#L5562)
- [`db\document\mongoc_apm_command_failed_get_error`](../../docs/core_catalog/bindings/db.lm2#L5838)
- [`db\document\mongoc_apm_command_failed_get_host`](../../docs/core_catalog/bindings/db.lm2#L5567)
- [`db\document\mongoc_apm_command_failed_get_operation_id`](../../docs/core_catalog/bindings/db.lm2#L5572)
- [`db\document\mongoc_apm_command_failed_get_reply`](../../docs/core_catalog/bindings/db.lm2#L5577)
- [`db\document\mongoc_apm_command_failed_get_request_id`](../../docs/core_catalog/bindings/db.lm2#L5582)
- [`db\document\mongoc_apm_command_failed_get_server_connection_id_int64`](../../docs/core_catalog/bindings/db.lm2#L5587)
- [`db\document\mongoc_apm_command_failed_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L5592)
- [`db\document\mongoc_apm_command_failed_get_service_id`](../../docs/core_catalog/bindings/db.lm2#L5597)
- [`db\document\mongoc_apm_command_started_get_command`](../../docs/core_catalog/bindings/db.lm2#L5602)
- [`db\document\mongoc_apm_command_started_get_command_name`](../../docs/core_catalog/bindings/db.lm2#L5607)
- [`db\document\mongoc_apm_command_started_get_context`](../../docs/core_catalog/bindings/db.lm2#L5612)
- [`db\document\mongoc_apm_command_started_get_database_name`](../../docs/core_catalog/bindings/db.lm2#L5617)
- [`db\document\mongoc_apm_command_started_get_host`](../../docs/core_catalog/bindings/db.lm2#L5622)
- [`db\document\mongoc_apm_command_started_get_operation_id`](../../docs/core_catalog/bindings/db.lm2#L5627)
- [`db\document\mongoc_apm_command_started_get_request_id`](../../docs/core_catalog/bindings/db.lm2#L5632)
- [`db\document\mongoc_apm_command_started_get_server_connection_id_int64`](../../docs/core_catalog/bindings/db.lm2#L5637)
- [`db\document\mongoc_apm_command_started_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L5642)
- [`db\document\mongoc_apm_command_started_get_service_id`](../../docs/core_catalog/bindings/db.lm2#L5647)
- [`db\document\mongoc_apm_command_succeeded_get_command_name`](../../docs/core_catalog/bindings/db.lm2#L5652)
- [`db\document\mongoc_apm_command_succeeded_get_context`](../../docs/core_catalog/bindings/db.lm2#L5657)
- [`db\document\mongoc_apm_command_succeeded_get_database_name`](../../docs/core_catalog/bindings/db.lm2#L5662)
- [`db\document\mongoc_apm_command_succeeded_get_duration`](../../docs/core_catalog/bindings/db.lm2#L5667)
- [`db\document\mongoc_apm_command_succeeded_get_host`](../../docs/core_catalog/bindings/db.lm2#L5672)
- [`db\document\mongoc_apm_command_succeeded_get_operation_id`](../../docs/core_catalog/bindings/db.lm2#L5677)
- [`db\document\mongoc_apm_command_succeeded_get_reply`](../../docs/core_catalog/bindings/db.lm2#L5682)
- [`db\document\mongoc_apm_command_succeeded_get_request_id`](../../docs/core_catalog/bindings/db.lm2#L5687)
- [`db\document\mongoc_apm_command_succeeded_get_server_connection_id_int64`](../../docs/core_catalog/bindings/db.lm2#L5692)
- [`db\document\mongoc_apm_command_succeeded_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L5697)
- [`db\document\mongoc_apm_command_succeeded_get_service_id`](../../docs/core_catalog/bindings/db.lm2#L5702)
- [`db\document\mongoc_apm_set_command_failed_cb`](../../docs/core_catalog/bindings/db.lm2#L1861)
- [`db\document\mongoc_apm_set_command_started_cb`](../../docs/core_catalog/bindings/db.lm2#L1866)
- [`db\document\mongoc_apm_set_command_succeeded_cb`](../../docs/core_catalog/bindings/db.lm2#L1871)

### События серверов и топологии

| Аргументы | Назначение и использование |
| --- | --- |
| `error` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `event`, `callbacks`, `cb`, `topology_id`, `td`, `description` | Событие или запись журнала для чтения; callbacks/cb/log_func задают обработчики, context/user_data передают их пользовательское состояние. |

- [`db\document\mongoc_apm_server_changed_get_context`](../../docs/core_catalog/bindings/db.lm2#L5707)
- [`db\document\mongoc_apm_server_changed_get_host`](../../docs/core_catalog/bindings/db.lm2#L5712)
- [`db\document\mongoc_apm_server_changed_get_new_description`](../../docs/core_catalog/bindings/db.lm2#L5717)
- [`db\document\mongoc_apm_server_changed_get_previous_description`](../../docs/core_catalog/bindings/db.lm2#L5722)
- [`db\document\mongoc_apm_server_changed_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L5854)
- [`db\document\mongoc_apm_server_closed_get_context`](../../docs/core_catalog/bindings/db.lm2#L5727)
- [`db\document\mongoc_apm_server_closed_get_host`](../../docs/core_catalog/bindings/db.lm2#L5732)
- [`db\document\mongoc_apm_server_closed_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L5859)
- [`db\document\mongoc_apm_server_heartbeat_failed_get_awaited`](../../docs/core_catalog/bindings/db.lm2#L5737)
- [`db\document\mongoc_apm_server_heartbeat_failed_get_context`](../../docs/core_catalog/bindings/db.lm2#L5742)
- [`db\document\mongoc_apm_server_heartbeat_failed_get_duration`](../../docs/core_catalog/bindings/db.lm2#L5747)
- [`db\document\mongoc_apm_server_heartbeat_failed_get_error`](../../docs/core_catalog/bindings/db.lm2#L5843)
- [`db\document\mongoc_apm_server_heartbeat_failed_get_host`](../../docs/core_catalog/bindings/db.lm2#L5752)
- [`db\document\mongoc_apm_server_heartbeat_started_get_awaited`](../../docs/core_catalog/bindings/db.lm2#L5757)
- [`db\document\mongoc_apm_server_heartbeat_started_get_context`](../../docs/core_catalog/bindings/db.lm2#L5762)
- [`db\document\mongoc_apm_server_heartbeat_started_get_host`](../../docs/core_catalog/bindings/db.lm2#L5767)
- [`db\document\mongoc_apm_server_heartbeat_succeeded_get_awaited`](../../docs/core_catalog/bindings/db.lm2#L5772)
- [`db\document\mongoc_apm_server_heartbeat_succeeded_get_context`](../../docs/core_catalog/bindings/db.lm2#L5777)
- [`db\document\mongoc_apm_server_heartbeat_succeeded_get_duration`](../../docs/core_catalog/bindings/db.lm2#L5782)
- [`db\document\mongoc_apm_server_heartbeat_succeeded_get_host`](../../docs/core_catalog/bindings/db.lm2#L5787)
- [`db\document\mongoc_apm_server_heartbeat_succeeded_get_reply`](../../docs/core_catalog/bindings/db.lm2#L5792)
- [`db\document\mongoc_apm_server_opening_get_context`](../../docs/core_catalog/bindings/db.lm2#L5797)
- [`db\document\mongoc_apm_server_opening_get_host`](../../docs/core_catalog/bindings/db.lm2#L5802)
- [`db\document\mongoc_apm_server_opening_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L5864)
- [`db\document\mongoc_apm_set_server_changed_cb`](../../docs/core_catalog/bindings/db.lm2#L1876)
- [`db\document\mongoc_apm_set_server_closed_cb`](../../docs/core_catalog/bindings/db.lm2#L1881)
- [`db\document\mongoc_apm_set_server_heartbeat_failed_cb`](../../docs/core_catalog/bindings/db.lm2#L1886)
- [`db\document\mongoc_apm_set_server_heartbeat_started_cb`](../../docs/core_catalog/bindings/db.lm2#L1891)
- [`db\document\mongoc_apm_set_server_heartbeat_succeeded_cb`](../../docs/core_catalog/bindings/db.lm2#L1896)
- [`db\document\mongoc_apm_set_server_opening_cb`](../../docs/core_catalog/bindings/db.lm2#L1901)
- [`db\document\mongoc_apm_set_topology_changed_cb`](../../docs/core_catalog/bindings/db.lm2#L1906)
- [`db\document\mongoc_apm_set_topology_closed_cb`](../../docs/core_catalog/bindings/db.lm2#L1911)
- [`db\document\mongoc_apm_set_topology_opening_cb`](../../docs/core_catalog/bindings/db.lm2#L1916)
- [`db\document\mongoc_apm_topology_changed_get_context`](../../docs/core_catalog/bindings/db.lm2#L5807)
- [`db\document\mongoc_apm_topology_changed_get_new_description`](../../docs/core_catalog/bindings/db.lm2#L5812)
- [`db\document\mongoc_apm_topology_changed_get_previous_description`](../../docs/core_catalog/bindings/db.lm2#L5817)
- [`db\document\mongoc_apm_topology_changed_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L5869)
- [`db\document\mongoc_apm_topology_closed_get_context`](../../docs/core_catalog/bindings/db.lm2#L5822)
- [`db\document\mongoc_apm_topology_closed_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L5874)
- [`db\document\mongoc_apm_topology_opening_get_context`](../../docs/core_catalog/bindings/db.lm2#L5827)
- [`db\document\mongoc_apm_topology_opening_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L5879)
- [`db\document\mongoc_server_api_deprecation_errors`](../../docs/core_catalog/bindings/db.lm2#L1103)
- [`db\document\mongoc_server_api_get_deprecation_errors`](../../docs/core_catalog/bindings/db.lm2#L3728)
- [`db\document\mongoc_topology_description_destroy`](../../docs/core_catalog/bindings/db.lm2#L5458)
- [`db\document\mongoc_topology_description_get_servers`](../../docs/core_catalog/bindings/db.lm2#L8115)
- [`db\document\mongoc_topology_description_has_readable_server`](../../docs/core_catalog/bindings/db.lm2#L8126)
- [`db\document\mongoc_topology_description_has_writable_server`](../../docs/core_catalog/bindings/db.lm2#L8099)
- [`db\document\mongoc_topology_description_new_copy`](../../docs/core_catalog/bindings/db.lm2#L5463)
- [`db\document\mongoc_topology_description_type`](../../docs/core_catalog/bindings/db.lm2#L8104)
- [`db\document\mongoc_uri_get_server_monitoring_mode`](../../docs/core_catalog/bindings/db.lm2#L8246)
- [`db\document\mongoc_uri_set_server_monitoring_mode`](../../docs/core_catalog/bindings/db.lm2#L8429)

### Журналирование

| Аргументы | Назначение и использование |
| --- | --- |
| `client`, `pool` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `out` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `entry`, `user_data`, `log_func` | Событие или запись журнала для чтения; callbacks/cb/log_func задают обработчики, context/user_data передают их пользовательское состояние. |
| `opts`, `log_level`, `level`, `component`, `log_domain`, `name`, `out`, `message` | Компонент и уровень журналирования, сообщение и предел длины документа. Format задаёт шаблон форматируемого сообщения. |

- [`db\document\mongoc_client_pool_set_structured_log_opts`](../../docs/core_catalog/bindings/db.lm2#L6870)
- [`db\document\mongoc_client_set_structured_log_opts`](../../docs/core_catalog/bindings/db.lm2#L4441)
- [`db\document\mongoc_log`](../../docs/core_catalog/bindings/db.lm2#L1062) — Записать сообщение через настроенный обработчик журнала.
- [`db\document\mongoc_log_default_handler`](../../docs/core_catalog/bindings/db.lm2#L1091)
- [`db\document\mongoc_log_level_str`](../../docs/core_catalog/bindings/db.lm2#L3582)
- [`db\document\mongoc_log_set_handler`](../../docs/core_catalog/bindings/db.lm2#L1023) — Задать функцию обработки сообщений журнала.
- [`db\document\mongoc_log_trace_disable`](../../docs/core_catalog/bindings/db.lm2#L3379) — Выключить трассировку во время выполнения, если её поддержка включена при компиляции.
- [`db\document\mongoc_log_trace_enable`](../../docs/core_catalog/bindings/db.lm2#L3384) — Включить трассировку во время выполнения, если её поддержка включена при компиляции.
- [`db\document\mongoc_structured_log_entry_get_component`](../../docs/core_catalog/bindings/db.lm2#L5512)
- [`db\document\mongoc_structured_log_entry_get_level`](../../docs/core_catalog/bindings/db.lm2#L5517)
- [`db\document\mongoc_structured_log_entry_get_message_string`](../../docs/core_catalog/bindings/db.lm2#L5522)
- [`db\document\mongoc_structured_log_entry_message_as_bson`](../../docs/core_catalog/bindings/db.lm2#L5527)
- [`db\document\mongoc_structured_log_get_component_name`](../../docs/core_catalog/bindings/db.lm2#L3552)
- [`db\document\mongoc_structured_log_get_level_name`](../../docs/core_catalog/bindings/db.lm2#L3572)
- [`db\document\mongoc_structured_log_get_named_component`](../../docs/core_catalog/bindings/db.lm2#L6203)
- [`db\document\mongoc_structured_log_get_named_level`](../../docs/core_catalog/bindings/db.lm2#L6208)
- [`db\document\mongoc_structured_log_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L6313)
- [`db\document\mongoc_structured_log_opts_get_max_document_length`](../../docs/core_catalog/bindings/db.lm2#L6318)
- [`db\document\mongoc_structured_log_opts_get_max_level_for_component`](../../docs/core_catalog/bindings/db.lm2#L2009)
- [`db\document\mongoc_structured_log_opts_new`](../../docs/core_catalog/bindings/db.lm2#L3409)
- [`db\document\mongoc_structured_log_opts_set_handler`](../../docs/core_catalog/bindings/db.lm2#L1986)
- [`db\document\mongoc_structured_log_opts_set_max_document_length`](../../docs/core_catalog/bindings/db.lm2#L2042)
- [`db\document\mongoc_structured_log_opts_set_max_document_length_from_env`](../../docs/core_catalog/bindings/db.lm2#L6323)
- [`db\document\mongoc_structured_log_opts_set_max_level_for_all_components`](../../docs/core_catalog/bindings/db.lm2#L2031)
- [`db\document\mongoc_structured_log_opts_set_max_level_for_component`](../../docs/core_catalog/bindings/db.lm2#L2312)
- [`db\document\mongoc_structured_log_opts_set_max_levels_from_env`](../../docs/core_catalog/bindings/db.lm2#L6328)

### Регистрация обработчиков и описание событий

| Аргументы | Назначение и использование |
| --- | --- |
| `self`, `client`, `pool`, `cursor`, `file`, `stream`, `session` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error`, `reply` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `self`, `callbacks`, `context` | Событие или запись журнала для чтения; callbacks/cb/log_func задают обработчики, context/user_data передают их пользовательское состояние. |

- [`db\document\mongoc_apm_callbacks_destroy`](../../docs/core_catalog/bindings/db.lm2#L4197)
- [`db\document\mongoc_apm_callbacks_new`](../../docs/core_catalog/bindings/db.lm2#L3229)
- [`db\document\mongoc_bulkwriteexception_error`](../../docs/core_catalog/bindings/db.lm2#L7601)
- [`db\document\mongoc_bulkwriteexception_errorreply`](../../docs/core_catalog/bindings/db.lm2#L7441)
- [`db\document\mongoc_bulkwriteexception_writeconcernerrors`](../../docs/core_catalog/bindings/db.lm2#L7446)
- [`db\document\mongoc_bulkwriteexception_writeerrors`](../../docs/core_catalog/bindings/db.lm2#L7451)
- [`db\document\mongoc_change_stream_error_document`](../../docs/core_catalog/bindings/db.lm2#L3806)
- [`db\document\mongoc_client_new_from_uri_with_error`](../../docs/core_catalog/bindings/db.lm2#L8298)
- [`db\document\mongoc_client_pool_new_with_error`](../../docs/core_catalog/bindings/db.lm2#L8303)
- [`db\document\mongoc_client_pool_set_apm_callbacks`](../../docs/core_catalog/bindings/db.lm2#L6830)
- [`db\document\mongoc_client_pool_set_error_api`](../../docs/core_catalog/bindings/db.lm2#L1452)
- [`db\document\mongoc_client_session_get_transaction_state`](../../docs/core_catalog/bindings/db.lm2#L7839)
- [`db\document\mongoc_client_set_apm_callbacks`](../../docs/core_catalog/bindings/db.lm2#L4288)
- [`db\document\mongoc_client_set_error_api`](../../docs/core_catalog/bindings/db.lm2#L1353)
- [`db\document\mongoc_cursor_error`](../../docs/core_catalog/bindings/db.lm2#L5114)
- [`db\document\mongoc_cursor_error_document`](../../docs/core_catalog/bindings/db.lm2#L5126)
- [`db\document\mongoc_error_has_label`](../../docs/core_catalog/bindings/db.lm2#L7045)
- [`db\document\mongoc_gridfs_bucket_stream_error`](../../docs/core_catalog/bindings/db.lm2#L8089)
- [`db\document\mongoc_gridfs_file_error`](../../docs/core_catalog/bindings/db.lm2#L5976)
- [`db\document\mongoc_gridfs_file_list_error`](../../docs/core_catalog/bindings/db.lm2#L6182)
- [`db\document\mongoc_rand_status`](../../docs/core_catalog/bindings/db.lm2#L3389)
- [`db\document\mongoc_uri_new_with_error`](../../docs/core_catalog/bindings/db.lm2#L8466)
- [`db\document\void`](../../docs/core_catalog/bindings/db.lm2#L3466)

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)
