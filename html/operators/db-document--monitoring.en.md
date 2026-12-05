# Monitoring and diagnostics

Monitoring and diagnostics — the libbson and MongoDB C Driver libraries.

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\document`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libbson and MongoDB C Driver | [Help](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L1008) | BSON document construction plus MongoDB client APIs. |

<a id="purpose-monitoring"></a>
## Monitoring and diagnostics

APM callbacks receive command, connection and server-state events. Accessors inspect an event already delivered; logging options control message levels and output.

### Command events

| Arguments | Meaning and use |
| --- | --- |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `event`, `callbacks`, `cb` | An event or log entry to inspect; callbacks/cb/log_func configure handlers, while context/user_data supplies their user state. |

- [`db\document\mongoc_apm_command_failed_get_command_name`](../../docs/core_catalog/bindings/db.lm2#L18623)
- [`db\document\mongoc_apm_command_failed_get_context`](../../docs/core_catalog/bindings/db.lm2#L18624)
- [`db\document\mongoc_apm_command_failed_get_database_name`](../../docs/core_catalog/bindings/db.lm2#L18625)
- [`db\document\mongoc_apm_command_failed_get_duration`](../../docs/core_catalog/bindings/db.lm2#L18626)
- [`db\document\mongoc_apm_command_failed_get_error`](../../docs/core_catalog/bindings/db.lm2#L18627)
- [`db\document\mongoc_apm_command_failed_get_host`](../../docs/core_catalog/bindings/db.lm2#L18628)
- [`db\document\mongoc_apm_command_failed_get_operation_id`](../../docs/core_catalog/bindings/db.lm2#L18629)
- [`db\document\mongoc_apm_command_failed_get_reply`](../../docs/core_catalog/bindings/db.lm2#L18630)
- [`db\document\mongoc_apm_command_failed_get_request_id`](../../docs/core_catalog/bindings/db.lm2#L18631)
- [`db\document\mongoc_apm_command_failed_get_server_connection_id_int64`](../../docs/core_catalog/bindings/db.lm2#L18632)
- [`db\document\mongoc_apm_command_failed_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L18633)
- [`db\document\mongoc_apm_command_failed_get_service_id`](../../docs/core_catalog/bindings/db.lm2#L18634)
- [`db\document\mongoc_apm_command_started_get_command`](../../docs/core_catalog/bindings/db.lm2#L18635)
- [`db\document\mongoc_apm_command_started_get_command_name`](../../docs/core_catalog/bindings/db.lm2#L18636)
- [`db\document\mongoc_apm_command_started_get_context`](../../docs/core_catalog/bindings/db.lm2#L18637)
- [`db\document\mongoc_apm_command_started_get_database_name`](../../docs/core_catalog/bindings/db.lm2#L18638)
- [`db\document\mongoc_apm_command_started_get_host`](../../docs/core_catalog/bindings/db.lm2#L18639)
- [`db\document\mongoc_apm_command_started_get_operation_id`](../../docs/core_catalog/bindings/db.lm2#L18640)
- [`db\document\mongoc_apm_command_started_get_request_id`](../../docs/core_catalog/bindings/db.lm2#L18641)
- [`db\document\mongoc_apm_command_started_get_server_connection_id_int64`](../../docs/core_catalog/bindings/db.lm2#L18642)
- [`db\document\mongoc_apm_command_started_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L18643)
- [`db\document\mongoc_apm_command_started_get_service_id`](../../docs/core_catalog/bindings/db.lm2#L18644)
- [`db\document\mongoc_apm_command_succeeded_get_command_name`](../../docs/core_catalog/bindings/db.lm2#L18645)
- [`db\document\mongoc_apm_command_succeeded_get_context`](../../docs/core_catalog/bindings/db.lm2#L18646)
- [`db\document\mongoc_apm_command_succeeded_get_database_name`](../../docs/core_catalog/bindings/db.lm2#L18647)
- [`db\document\mongoc_apm_command_succeeded_get_duration`](../../docs/core_catalog/bindings/db.lm2#L18648)
- [`db\document\mongoc_apm_command_succeeded_get_host`](../../docs/core_catalog/bindings/db.lm2#L18649)
- [`db\document\mongoc_apm_command_succeeded_get_operation_id`](../../docs/core_catalog/bindings/db.lm2#L18650)
- [`db\document\mongoc_apm_command_succeeded_get_reply`](../../docs/core_catalog/bindings/db.lm2#L18651)
- [`db\document\mongoc_apm_command_succeeded_get_request_id`](../../docs/core_catalog/bindings/db.lm2#L18652)
- [`db\document\mongoc_apm_command_succeeded_get_server_connection_id_int64`](../../docs/core_catalog/bindings/db.lm2#L18653)
- [`db\document\mongoc_apm_command_succeeded_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L18654)
- [`db\document\mongoc_apm_command_succeeded_get_service_id`](../../docs/core_catalog/bindings/db.lm2#L18655)
- [`db\document\mongoc_apm_set_command_failed_cb`](../../docs/core_catalog/bindings/db.lm2#L18680)
- [`db\document\mongoc_apm_set_command_started_cb`](../../docs/core_catalog/bindings/db.lm2#L18681)
- [`db\document\mongoc_apm_set_command_succeeded_cb`](../../docs/core_catalog/bindings/db.lm2#L18682)

### Server and topology events

| Arguments | Meaning and use |
| --- | --- |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `event`, `callbacks`, `cb`, `topology_id`, `td`, `description` | An event or log entry to inspect; callbacks/cb/log_func configure handlers, while context/user_data supplies their user state. |

- [`db\document\mongoc_apm_server_changed_get_context`](../../docs/core_catalog/bindings/db.lm2#L18656)
- [`db\document\mongoc_apm_server_changed_get_host`](../../docs/core_catalog/bindings/db.lm2#L18657)
- [`db\document\mongoc_apm_server_changed_get_new_description`](../../docs/core_catalog/bindings/db.lm2#L18658)
- [`db\document\mongoc_apm_server_changed_get_previous_description`](../../docs/core_catalog/bindings/db.lm2#L18659)
- [`db\document\mongoc_apm_server_changed_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L18660)
- [`db\document\mongoc_apm_server_closed_get_context`](../../docs/core_catalog/bindings/db.lm2#L18661)
- [`db\document\mongoc_apm_server_closed_get_host`](../../docs/core_catalog/bindings/db.lm2#L18662)
- [`db\document\mongoc_apm_server_closed_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L18663)
- [`db\document\mongoc_apm_server_heartbeat_failed_get_awaited`](../../docs/core_catalog/bindings/db.lm2#L18664)
- [`db\document\mongoc_apm_server_heartbeat_failed_get_context`](../../docs/core_catalog/bindings/db.lm2#L18665)
- [`db\document\mongoc_apm_server_heartbeat_failed_get_duration`](../../docs/core_catalog/bindings/db.lm2#L18666)
- [`db\document\mongoc_apm_server_heartbeat_failed_get_error`](../../docs/core_catalog/bindings/db.lm2#L18667)
- [`db\document\mongoc_apm_server_heartbeat_failed_get_host`](../../docs/core_catalog/bindings/db.lm2#L18668)
- [`db\document\mongoc_apm_server_heartbeat_started_get_awaited`](../../docs/core_catalog/bindings/db.lm2#L18669)
- [`db\document\mongoc_apm_server_heartbeat_started_get_context`](../../docs/core_catalog/bindings/db.lm2#L18670)
- [`db\document\mongoc_apm_server_heartbeat_started_get_host`](../../docs/core_catalog/bindings/db.lm2#L18671)
- [`db\document\mongoc_apm_server_heartbeat_succeeded_get_awaited`](../../docs/core_catalog/bindings/db.lm2#L18672)
- [`db\document\mongoc_apm_server_heartbeat_succeeded_get_context`](../../docs/core_catalog/bindings/db.lm2#L18673)
- [`db\document\mongoc_apm_server_heartbeat_succeeded_get_duration`](../../docs/core_catalog/bindings/db.lm2#L18674)
- [`db\document\mongoc_apm_server_heartbeat_succeeded_get_host`](../../docs/core_catalog/bindings/db.lm2#L18675)
- [`db\document\mongoc_apm_server_heartbeat_succeeded_get_reply`](../../docs/core_catalog/bindings/db.lm2#L18676)
- [`db\document\mongoc_apm_server_opening_get_context`](../../docs/core_catalog/bindings/db.lm2#L18677)
- [`db\document\mongoc_apm_server_opening_get_host`](../../docs/core_catalog/bindings/db.lm2#L18678)
- [`db\document\mongoc_apm_server_opening_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L18679)
- [`db\document\mongoc_apm_set_server_changed_cb`](../../docs/core_catalog/bindings/db.lm2#L18683)
- [`db\document\mongoc_apm_set_server_closed_cb`](../../docs/core_catalog/bindings/db.lm2#L18684)
- [`db\document\mongoc_apm_set_server_heartbeat_failed_cb`](../../docs/core_catalog/bindings/db.lm2#L18685)
- [`db\document\mongoc_apm_set_server_heartbeat_started_cb`](../../docs/core_catalog/bindings/db.lm2#L18686)
- [`db\document\mongoc_apm_set_server_heartbeat_succeeded_cb`](../../docs/core_catalog/bindings/db.lm2#L18687)
- [`db\document\mongoc_apm_set_server_opening_cb`](../../docs/core_catalog/bindings/db.lm2#L18688)
- [`db\document\mongoc_apm_set_topology_changed_cb`](../../docs/core_catalog/bindings/db.lm2#L18689)
- [`db\document\mongoc_apm_set_topology_closed_cb`](../../docs/core_catalog/bindings/db.lm2#L18690)
- [`db\document\mongoc_apm_set_topology_opening_cb`](../../docs/core_catalog/bindings/db.lm2#L18691)
- [`db\document\mongoc_apm_topology_changed_get_context`](../../docs/core_catalog/bindings/db.lm2#L18692)
- [`db\document\mongoc_apm_topology_changed_get_new_description`](../../docs/core_catalog/bindings/db.lm2#L18693)
- [`db\document\mongoc_apm_topology_changed_get_previous_description`](../../docs/core_catalog/bindings/db.lm2#L18694)
- [`db\document\mongoc_apm_topology_changed_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L18695)
- [`db\document\mongoc_apm_topology_closed_get_context`](../../docs/core_catalog/bindings/db.lm2#L18696)
- [`db\document\mongoc_apm_topology_closed_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L18697)
- [`db\document\mongoc_apm_topology_opening_get_context`](../../docs/core_catalog/bindings/db.lm2#L18698)
- [`db\document\mongoc_apm_topology_opening_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L18699)
- [`db\document\mongoc_server_api_deprecation_errors`](../../docs/core_catalog/bindings/db.lm2#L19197)
- [`db\document\mongoc_server_api_get_deprecation_errors`](../../docs/core_catalog/bindings/db.lm2#L19199)
- [`db\document\mongoc_topology_description_destroy`](../../docs/core_catalog/bindings/db.lm2#L19292)
- [`db\document\mongoc_topology_description_get_servers`](../../docs/core_catalog/bindings/db.lm2#L19293)
- [`db\document\mongoc_topology_description_has_readable_server`](../../docs/core_catalog/bindings/db.lm2#L19294)
- [`db\document\mongoc_topology_description_has_writable_server`](../../docs/core_catalog/bindings/db.lm2#L19295)
- [`db\document\mongoc_topology_description_new_copy`](../../docs/core_catalog/bindings/db.lm2#L19296)
- [`db\document\mongoc_topology_description_type`](../../docs/core_catalog/bindings/db.lm2#L19297)
- [`db\document\mongoc_uri_get_server_monitoring_mode`](../../docs/core_catalog/bindings/db.lm2#L19328)
- [`db\document\mongoc_uri_set_server_monitoring_mode`](../../docs/core_catalog/bindings/db.lm2#L19356)

### Logging

| Arguments | Meaning and use |
| --- | --- |
| `client`, `pool` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `out` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `entry`, `user_data`, `log_func` | An event or log entry to inspect; callbacks/cb/log_func configure handlers, while context/user_data supplies their user state. |
| `opts`, `log_level`, `level`, `component`, `log_domain`, `name`, `out`, `message` | Logging component and level, message and document-length limit. Format supplies the template for a formatted message. |

- [`db\document\mongoc_client_pool_set_structured_log_opts`](../../docs/core_catalog/bindings/db.lm2#L18946)
- [`db\document\mongoc_client_set_structured_log_opts`](../../docs/core_catalog/bindings/db.lm2#L18980)
- [`db\document\mongoc_log`](../../docs/core_catalog/bindings/db.lm2#L19146) — Logs a message using the currently configured logger.
- [`db\document\mongoc_log_default_handler`](../../docs/core_catalog/bindings/db.lm2#L19147)
- [`db\document\mongoc_log_level_str`](../../docs/core_catalog/bindings/db.lm2#L19148)
- [`db\document\mongoc_log_set_handler`](../../docs/core_catalog/bindings/db.lm2#L19149) — Sets the function to be called to handle logging.
- [`db\document\mongoc_log_trace_disable`](../../docs/core_catalog/bindings/db.lm2#L19150) — Disables tracing at runtime (if it has been enabled at compile time).
- [`db\document\mongoc_log_trace_enable`](../../docs/core_catalog/bindings/db.lm2#L19151) — Enables tracing at runtime (if it has been enabled at compile time).
- [`db\document\mongoc_structured_log_entry_get_component`](../../docs/core_catalog/bindings/db.lm2#L19274)
- [`db\document\mongoc_structured_log_entry_get_level`](../../docs/core_catalog/bindings/db.lm2#L19275)
- [`db\document\mongoc_structured_log_entry_get_message_string`](../../docs/core_catalog/bindings/db.lm2#L19276)
- [`db\document\mongoc_structured_log_entry_message_as_bson`](../../docs/core_catalog/bindings/db.lm2#L19277)
- [`db\document\mongoc_structured_log_get_component_name`](../../docs/core_catalog/bindings/db.lm2#L19278)
- [`db\document\mongoc_structured_log_get_level_name`](../../docs/core_catalog/bindings/db.lm2#L19279)
- [`db\document\mongoc_structured_log_get_named_component`](../../docs/core_catalog/bindings/db.lm2#L19280)
- [`db\document\mongoc_structured_log_get_named_level`](../../docs/core_catalog/bindings/db.lm2#L19281)
- [`db\document\mongoc_structured_log_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L19282)
- [`db\document\mongoc_structured_log_opts_get_max_document_length`](../../docs/core_catalog/bindings/db.lm2#L19283)
- [`db\document\mongoc_structured_log_opts_get_max_level_for_component`](../../docs/core_catalog/bindings/db.lm2#L19284)
- [`db\document\mongoc_structured_log_opts_new`](../../docs/core_catalog/bindings/db.lm2#L19285)
- [`db\document\mongoc_structured_log_opts_set_handler`](../../docs/core_catalog/bindings/db.lm2#L19286)
- [`db\document\mongoc_structured_log_opts_set_max_document_length`](../../docs/core_catalog/bindings/db.lm2#L19287)
- [`db\document\mongoc_structured_log_opts_set_max_document_length_from_env`](../../docs/core_catalog/bindings/db.lm2#L19288)
- [`db\document\mongoc_structured_log_opts_set_max_level_for_all_components`](../../docs/core_catalog/bindings/db.lm2#L19289)
- [`db\document\mongoc_structured_log_opts_set_max_level_for_component`](../../docs/core_catalog/bindings/db.lm2#L19290)
- [`db\document\mongoc_structured_log_opts_set_max_levels_from_env`](../../docs/core_catalog/bindings/db.lm2#L19291)

### Callback registration and event descriptions

| Arguments | Meaning and use |
| --- | --- |
| `self`, `client`, `pool`, `cursor`, `file`, `stream`, `session` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error`, `reply` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `self`, `callbacks`, `context` | An event or log entry to inspect; callbacks/cb/log_func configure handlers, while context/user_data supplies their user state. |

- [`db\document\mongoc_apm_callbacks_destroy`](../../docs/core_catalog/bindings/db.lm2#L18621)
- [`db\document\mongoc_apm_callbacks_new`](../../docs/core_catalog/bindings/db.lm2#L18622)
- [`db\document\mongoc_bulkwriteexception_error`](../../docs/core_catalog/bindings/db.lm2#L18788)
- [`db\document\mongoc_bulkwriteexception_errorreply`](../../docs/core_catalog/bindings/db.lm2#L18789)
- [`db\document\mongoc_bulkwriteexception_writeconcernerrors`](../../docs/core_catalog/bindings/db.lm2#L18790)
- [`db\document\mongoc_bulkwriteexception_writeerrors`](../../docs/core_catalog/bindings/db.lm2#L18791)
- [`db\document\mongoc_change_stream_error_document`](../../docs/core_catalog/bindings/db.lm2#L18813)
- [`db\document\mongoc_client_new_from_uri_with_error`](../../docs/core_catalog/bindings/db.lm2#L18931)
- [`db\document\mongoc_client_pool_new_with_error`](../../docs/core_catalog/bindings/db.lm2#L18937)
- [`db\document\mongoc_client_pool_set_apm_callbacks`](../../docs/core_catalog/bindings/db.lm2#L18940)
- [`db\document\mongoc_client_pool_set_error_api`](../../docs/core_catalog/bindings/db.lm2#L18942)
- [`db\document\mongoc_client_session_get_transaction_state`](../../docs/core_catalog/bindings/db.lm2#L18966)
- [`db\document\mongoc_client_set_apm_callbacks`](../../docs/core_catalog/bindings/db.lm2#L18970)
- [`db\document\mongoc_client_set_error_api`](../../docs/core_catalog/bindings/db.lm2#L18972)
- [`db\document\mongoc_cursor_error`](../../docs/core_catalog/bindings/db.lm2#L19030)
- [`db\document\mongoc_cursor_error_document`](../../docs/core_catalog/bindings/db.lm2#L19031)
- [`db\document\mongoc_error_has_label`](../../docs/core_catalog/bindings/db.lm2#L19073)
- [`db\document\mongoc_gridfs_bucket_stream_error`](../../docs/core_catalog/bindings/db.lm2#L19103)
- [`db\document\mongoc_gridfs_file_error`](../../docs/core_catalog/bindings/db.lm2#L19111)
- [`db\document\mongoc_gridfs_file_list_error`](../../docs/core_catalog/bindings/db.lm2#L19122)
- [`db\document\mongoc_rand_status`](../../docs/core_catalog/bindings/db.lm2#L19175)
- [`db\document\mongoc_uri_new_with_error`](../../docs/core_catalog/bindings/db.lm2#L19338)
- [`db\document\void`](../../docs/core_catalog/bindings/db.lm2#L19411)

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)
