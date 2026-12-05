# Наблюдение и диагностика

Наблюдение и диагностика — библиотеки libbson и MongoDB C Driver.

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)

Группа: `db\document`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libbson и MongoDB C Driver | [Справка](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3) | Построение BSON-документов и клиентский API MongoDB. |

<a id="purpose-monitoring"></a>
## Наблюдение и диагностика

Обработчики APM получают события команд, соединений и состояния серверов. Методы доступа читают параметры уже полученного события; настройки журналирования определяют уровень и способ вывода сообщений.

### События команд

- `db\document\mongoc_apm_command_failed_get_command_name`
- `db\document\mongoc_apm_command_failed_get_context`
- `db\document\mongoc_apm_command_failed_get_database_name`
- `db\document\mongoc_apm_command_failed_get_duration`
- `db\document\mongoc_apm_command_failed_get_error`
- `db\document\mongoc_apm_command_failed_get_host`
- `db\document\mongoc_apm_command_failed_get_operation_id`
- `db\document\mongoc_apm_command_failed_get_reply`
- `db\document\mongoc_apm_command_failed_get_request_id`
- `db\document\mongoc_apm_command_failed_get_server_connection_id_int64`
- `db\document\mongoc_apm_command_failed_get_server_id`
- `db\document\mongoc_apm_command_failed_get_service_id`
- `db\document\mongoc_apm_command_started_get_command`
- `db\document\mongoc_apm_command_started_get_command_name`
- `db\document\mongoc_apm_command_started_get_context`
- `db\document\mongoc_apm_command_started_get_database_name`
- `db\document\mongoc_apm_command_started_get_host`
- `db\document\mongoc_apm_command_started_get_operation_id`
- `db\document\mongoc_apm_command_started_get_request_id`
- `db\document\mongoc_apm_command_started_get_server_connection_id_int64`
- `db\document\mongoc_apm_command_started_get_server_id`
- `db\document\mongoc_apm_command_started_get_service_id`
- `db\document\mongoc_apm_command_succeeded_get_command_name`
- `db\document\mongoc_apm_command_succeeded_get_context`
- `db\document\mongoc_apm_command_succeeded_get_database_name`
- `db\document\mongoc_apm_command_succeeded_get_duration`
- `db\document\mongoc_apm_command_succeeded_get_host`
- `db\document\mongoc_apm_command_succeeded_get_operation_id`
- `db\document\mongoc_apm_command_succeeded_get_reply`
- `db\document\mongoc_apm_command_succeeded_get_request_id`
- `db\document\mongoc_apm_command_succeeded_get_server_connection_id_int64`
- `db\document\mongoc_apm_command_succeeded_get_server_id`
- `db\document\mongoc_apm_command_succeeded_get_service_id`
- `db\document\mongoc_apm_set_command_failed_cb`
- `db\document\mongoc_apm_set_command_started_cb`
- `db\document\mongoc_apm_set_command_succeeded_cb`

### События серверов и топологии

- `db\document\mongoc_apm_server_changed_get_context`
- `db\document\mongoc_apm_server_changed_get_host`
- `db\document\mongoc_apm_server_changed_get_new_description`
- `db\document\mongoc_apm_server_changed_get_previous_description`
- `db\document\mongoc_apm_server_changed_get_topology_id`
- `db\document\mongoc_apm_server_closed_get_context`
- `db\document\mongoc_apm_server_closed_get_host`
- `db\document\mongoc_apm_server_closed_get_topology_id`
- `db\document\mongoc_apm_server_heartbeat_failed_get_awaited`
- `db\document\mongoc_apm_server_heartbeat_failed_get_context`
- `db\document\mongoc_apm_server_heartbeat_failed_get_duration`
- `db\document\mongoc_apm_server_heartbeat_failed_get_error`
- `db\document\mongoc_apm_server_heartbeat_failed_get_host`
- `db\document\mongoc_apm_server_heartbeat_started_get_awaited`
- `db\document\mongoc_apm_server_heartbeat_started_get_context`
- `db\document\mongoc_apm_server_heartbeat_started_get_host`
- `db\document\mongoc_apm_server_heartbeat_succeeded_get_awaited`
- `db\document\mongoc_apm_server_heartbeat_succeeded_get_context`
- `db\document\mongoc_apm_server_heartbeat_succeeded_get_duration`
- `db\document\mongoc_apm_server_heartbeat_succeeded_get_host`
- `db\document\mongoc_apm_server_heartbeat_succeeded_get_reply`
- `db\document\mongoc_apm_server_opening_get_context`
- `db\document\mongoc_apm_server_opening_get_host`
- `db\document\mongoc_apm_server_opening_get_topology_id`
- `db\document\mongoc_apm_set_server_changed_cb`
- `db\document\mongoc_apm_set_server_closed_cb`
- `db\document\mongoc_apm_set_server_heartbeat_failed_cb`
- `db\document\mongoc_apm_set_server_heartbeat_started_cb`
- `db\document\mongoc_apm_set_server_heartbeat_succeeded_cb`
- `db\document\mongoc_apm_set_server_opening_cb`
- `db\document\mongoc_apm_set_topology_changed_cb`
- `db\document\mongoc_apm_set_topology_closed_cb`
- `db\document\mongoc_apm_set_topology_opening_cb`
- `db\document\mongoc_apm_topology_changed_get_context`
- `db\document\mongoc_apm_topology_changed_get_new_description`
- `db\document\mongoc_apm_topology_changed_get_previous_description`
- `db\document\mongoc_apm_topology_changed_get_topology_id`
- `db\document\mongoc_apm_topology_closed_get_context`
- `db\document\mongoc_apm_topology_closed_get_topology_id`
- `db\document\mongoc_apm_topology_opening_get_context`
- `db\document\mongoc_apm_topology_opening_get_topology_id`
- `db\document\mongoc_server_api_deprecation_errors`
- `db\document\mongoc_server_api_get_deprecation_errors`
- `db\document\mongoc_topology_description_destroy`
- `db\document\mongoc_topology_description_get_servers`
- `db\document\mongoc_topology_description_has_readable_server`
- `db\document\mongoc_topology_description_has_writable_server`
- `db\document\mongoc_topology_description_new_copy`
- `db\document\mongoc_topology_description_type`
- `db\document\mongoc_uri_get_server_monitoring_mode`
- `db\document\mongoc_uri_set_server_monitoring_mode`

### Журналирование

- `db\document\mongoc_client_pool_set_structured_log_opts`
- `db\document\mongoc_client_set_structured_log_opts`
- `db\document\mongoc_log` — Записать сообщение через настроенный обработчик журнала.
- `db\document\mongoc_log_default_handler`
- `db\document\mongoc_log_level_str`
- `db\document\mongoc_log_set_handler` — Задать функцию обработки сообщений журнала.
- `db\document\mongoc_log_trace_disable` — Выключить трассировку во время выполнения, если её поддержка включена при компиляции.
- `db\document\mongoc_log_trace_enable` — Включить трассировку во время выполнения, если её поддержка включена при компиляции.
- `db\document\mongoc_structured_log_entry_get_component`
- `db\document\mongoc_structured_log_entry_get_level`
- `db\document\mongoc_structured_log_entry_get_message_string`
- `db\document\mongoc_structured_log_entry_message_as_bson`
- `db\document\mongoc_structured_log_get_component_name`
- `db\document\mongoc_structured_log_get_level_name`
- `db\document\mongoc_structured_log_get_named_component`
- `db\document\mongoc_structured_log_get_named_level`
- `db\document\mongoc_structured_log_opts_destroy`
- `db\document\mongoc_structured_log_opts_get_max_document_length`
- `db\document\mongoc_structured_log_opts_get_max_level_for_component`
- `db\document\mongoc_structured_log_opts_new`
- `db\document\mongoc_structured_log_opts_set_handler`
- `db\document\mongoc_structured_log_opts_set_max_document_length`
- `db\document\mongoc_structured_log_opts_set_max_document_length_from_env`
- `db\document\mongoc_structured_log_opts_set_max_level_for_all_components`
- `db\document\mongoc_structured_log_opts_set_max_level_for_component`
- `db\document\mongoc_structured_log_opts_set_max_levels_from_env`

### Регистрация обработчиков и описание событий

- `db\document\mongoc_apm_callbacks_destroy`
- `db\document\mongoc_apm_callbacks_new`
- `db\document\mongoc_bulkwriteexception_error`
- `db\document\mongoc_bulkwriteexception_errorreply`
- `db\document\mongoc_bulkwriteexception_writeconcernerrors`
- `db\document\mongoc_bulkwriteexception_writeerrors`
- `db\document\mongoc_change_stream_error_document`
- `db\document\mongoc_client_new_from_uri_with_error`
- `db\document\mongoc_client_pool_new_with_error`
- `db\document\mongoc_client_pool_set_apm_callbacks`
- `db\document\mongoc_client_pool_set_error_api`
- `db\document\mongoc_client_session_get_transaction_state`
- `db\document\mongoc_client_set_apm_callbacks`
- `db\document\mongoc_client_set_error_api`
- `db\document\mongoc_cursor_error`
- `db\document\mongoc_cursor_error_document`
- `db\document\mongoc_error_has_label`
- `db\document\mongoc_gridfs_bucket_stream_error`
- `db\document\mongoc_gridfs_file_error`
- `db\document\mongoc_gridfs_file_list_error`
- `db\document\mongoc_rand_status`
- `db\document\mongoc_uri_new_with_error`
- `db\document\void`

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)
