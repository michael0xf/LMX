# Monitoring and diagnostics

Monitoring and diagnostics — the libbson and MongoDB C Driver libraries.

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\document`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libbson and MongoDB C Driver | [Help](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Adapters](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3) | BSON document construction plus MongoDB client APIs. |

<a id="purpose-monitoring"></a>
## Monitoring and diagnostics

APM callbacks receive command, connection and server-state events. Accessors inspect an event already delivered; logging options control message levels and output.

### Command events

| Arguments | Meaning and use |
| --- | --- |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `event`, `callbacks`, `cb` | An event or log entry to inspect; callbacks/cb/log_func configure handlers, while context/user_data supplies their user state. |

- [`db\document\mongoc_apm_command_failed_get_command_name`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17459)
- [`db\document\mongoc_apm_command_failed_get_context`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17471)
- [`db\document\mongoc_apm_command_failed_get_database_name`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17483)
- [`db\document\mongoc_apm_command_failed_get_duration`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17495)
- [`db\document\mongoc_apm_command_failed_get_error`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17507)
- [`db\document\mongoc_apm_command_failed_get_host`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17520)
- [`db\document\mongoc_apm_command_failed_get_operation_id`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17532)
- [`db\document\mongoc_apm_command_failed_get_reply`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17544)
- [`db\document\mongoc_apm_command_failed_get_request_id`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17556)
- [`db\document\mongoc_apm_command_failed_get_server_connection_id_int64`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17568)
- [`db\document\mongoc_apm_command_failed_get_server_id`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17580)
- [`db\document\mongoc_apm_command_failed_get_service_id`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17592)
- [`db\document\mongoc_apm_command_started_get_command`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17604)
- [`db\document\mongoc_apm_command_started_get_command_name`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17616)
- [`db\document\mongoc_apm_command_started_get_context`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17628)
- [`db\document\mongoc_apm_command_started_get_database_name`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17640)
- [`db\document\mongoc_apm_command_started_get_host`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17652)
- [`db\document\mongoc_apm_command_started_get_operation_id`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17664)
- [`db\document\mongoc_apm_command_started_get_request_id`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17676)
- [`db\document\mongoc_apm_command_started_get_server_connection_id_int64`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17688)
- [`db\document\mongoc_apm_command_started_get_server_id`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17700)
- [`db\document\mongoc_apm_command_started_get_service_id`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17712)
- [`db\document\mongoc_apm_command_succeeded_get_command_name`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17724)
- [`db\document\mongoc_apm_command_succeeded_get_context`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17736)
- [`db\document\mongoc_apm_command_succeeded_get_database_name`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17748)
- [`db\document\mongoc_apm_command_succeeded_get_duration`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17760)
- [`db\document\mongoc_apm_command_succeeded_get_host`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17772)
- [`db\document\mongoc_apm_command_succeeded_get_operation_id`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17784)
- [`db\document\mongoc_apm_command_succeeded_get_reply`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17796)
- [`db\document\mongoc_apm_command_succeeded_get_request_id`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17808)
- [`db\document\mongoc_apm_command_succeeded_get_server_connection_id_int64`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17820)
- [`db\document\mongoc_apm_command_succeeded_get_server_id`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17832)
- [`db\document\mongoc_apm_command_succeeded_get_service_id`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17844)
- [`db\document\mongoc_apm_set_command_failed_cb`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18148)
- [`db\document\mongoc_apm_set_command_started_cb`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18161)
- [`db\document\mongoc_apm_set_command_succeeded_cb`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18174)

### Server and topology events

| Arguments | Meaning and use |
| --- | --- |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `event`, `callbacks`, `cb`, `topology_id`, `td`, `description` | An event or log entry to inspect; callbacks/cb/log_func configure handlers, while context/user_data supplies their user state. |

- [`db\document\mongoc_apm_server_changed_get_context`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17856)
- [`db\document\mongoc_apm_server_changed_get_host`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17868)
- [`db\document\mongoc_apm_server_changed_get_new_description`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17880)
- [`db\document\mongoc_apm_server_changed_get_previous_description`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17892)
- [`db\document\mongoc_apm_server_changed_get_topology_id`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17904)
- [`db\document\mongoc_apm_server_closed_get_context`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17917)
- [`db\document\mongoc_apm_server_closed_get_host`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17929)
- [`db\document\mongoc_apm_server_closed_get_topology_id`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17941)
- [`db\document\mongoc_apm_server_heartbeat_failed_get_awaited`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17954)
- [`db\document\mongoc_apm_server_heartbeat_failed_get_context`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17966)
- [`db\document\mongoc_apm_server_heartbeat_failed_get_duration`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17978)
- [`db\document\mongoc_apm_server_heartbeat_failed_get_error`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17990)
- [`db\document\mongoc_apm_server_heartbeat_failed_get_host`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18003)
- [`db\document\mongoc_apm_server_heartbeat_started_get_awaited`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18015)
- [`db\document\mongoc_apm_server_heartbeat_started_get_context`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18027)
- [`db\document\mongoc_apm_server_heartbeat_started_get_host`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18039)
- [`db\document\mongoc_apm_server_heartbeat_succeeded_get_awaited`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18051)
- [`db\document\mongoc_apm_server_heartbeat_succeeded_get_context`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18063)
- [`db\document\mongoc_apm_server_heartbeat_succeeded_get_duration`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18075)
- [`db\document\mongoc_apm_server_heartbeat_succeeded_get_host`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18087)
- [`db\document\mongoc_apm_server_heartbeat_succeeded_get_reply`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18099)
- [`db\document\mongoc_apm_server_opening_get_context`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18111)
- [`db\document\mongoc_apm_server_opening_get_host`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18123)
- [`db\document\mongoc_apm_server_opening_get_topology_id`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18135)
- [`db\document\mongoc_apm_set_server_changed_cb`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18187)
- [`db\document\mongoc_apm_set_server_closed_cb`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18200)
- [`db\document\mongoc_apm_set_server_heartbeat_failed_cb`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18213)
- [`db\document\mongoc_apm_set_server_heartbeat_started_cb`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18226)
- [`db\document\mongoc_apm_set_server_heartbeat_succeeded_cb`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18239)
- [`db\document\mongoc_apm_set_server_opening_cb`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18252)
- [`db\document\mongoc_apm_set_topology_changed_cb`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18265)
- [`db\document\mongoc_apm_set_topology_closed_cb`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18278)
- [`db\document\mongoc_apm_set_topology_opening_cb`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18291)
- [`db\document\mongoc_apm_topology_changed_get_context`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18304)
- [`db\document\mongoc_apm_topology_changed_get_new_description`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18316)
- [`db\document\mongoc_apm_topology_changed_get_previous_description`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18328)
- [`db\document\mongoc_apm_topology_changed_get_topology_id`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18340)
- [`db\document\mongoc_apm_topology_closed_get_context`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18353)
- [`db\document\mongoc_apm_topology_closed_get_topology_id`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18365)
- [`db\document\mongoc_apm_topology_opening_get_context`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18378)
- [`db\document\mongoc_apm_topology_opening_get_topology_id`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18390)
- [`db\document\mongoc_server_api_deprecation_errors`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24957)
- [`db\document\mongoc_server_api_get_deprecation_errors`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24982)
- [`db\document\mongoc_topology_description_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26185)
- [`db\document\mongoc_topology_description_get_servers`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26197)
- [`db\document\mongoc_topology_description_has_readable_server`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26210)
- [`db\document\mongoc_topology_description_has_writable_server`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26223)
- [`db\document\mongoc_topology_description_new_copy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26235)
- [`db\document\mongoc_topology_description_type`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26247)
- [`db\document\mongoc_uri_get_server_monitoring_mode`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26631)
- [`db\document\mongoc_uri_set_server_monitoring_mode`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26987)

### Logging

| Arguments | Meaning and use |
| --- | --- |
| `client`, `pool` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `out` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `entry`, `user_data`, `log_func` | An event or log entry to inspect; callbacks/cb/log_func configure handlers, while context/user_data supplies their user state. |
| `opts`, `log_level`, `level`, `component`, `log_domain`, `name`, `out`, `message` | Logging component and level, message and document-length limit. Format supplies the template for a formatted message. |

- [`db\document\mongoc_client_pool_set_structured_log_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21604)
- [`db\document\mongoc_client_set_structured_log_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22061)
- [`db\document\mongoc_log`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24327) — Logs a message using the currently configured logger.
- [`db\document\mongoc_log_default_handler`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24342)
- [`db\document\mongoc_log_level_str`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24357)
- [`db\document\mongoc_log_set_handler`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24369) — Sets the function to be called to handle logging.
- [`db\document\mongoc_log_trace_disable`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24382) — Disables tracing at runtime (if it has been enabled at compile time).
- [`db\document\mongoc_log_trace_enable`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24393) — Enables tracing at runtime (if it has been enabled at compile time).
- [`db\document\mongoc_structured_log_entry_get_component`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25961)
- [`db\document\mongoc_structured_log_entry_get_level`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25973)
- [`db\document\mongoc_structured_log_entry_get_message_string`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25985)
- [`db\document\mongoc_structured_log_entry_message_as_bson`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25997)
- [`db\document\mongoc_structured_log_get_component_name`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26009)
- [`db\document\mongoc_structured_log_get_level_name`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26021)
- [`db\document\mongoc_structured_log_get_named_component`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26033)
- [`db\document\mongoc_structured_log_get_named_level`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26046)
- [`db\document\mongoc_structured_log_opts_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26059)
- [`db\document\mongoc_structured_log_opts_get_max_document_length`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26071)
- [`db\document\mongoc_structured_log_opts_get_max_level_for_component`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26083)
- [`db\document\mongoc_structured_log_opts_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26096)
- [`db\document\mongoc_structured_log_opts_set_handler`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26107)
- [`db\document\mongoc_structured_log_opts_set_max_document_length`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26121)
- [`db\document\mongoc_structured_log_opts_set_max_document_length_from_env`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26134)
- [`db\document\mongoc_structured_log_opts_set_max_level_for_all_components`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26146)
- [`db\document\mongoc_structured_log_opts_set_max_level_for_component`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26159)
- [`db\document\mongoc_structured_log_opts_set_max_levels_from_env`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26173)

### Callback registration and event descriptions

| Arguments | Meaning and use |
| --- | --- |
| `self`, `client`, `pool`, `cursor`, `file`, `stream`, `session` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error`, `reply` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `self`, `callbacks`, `context` | An event or log entry to inspect; callbacks/cb/log_func configure handlers, while context/user_data supplies their user state. |

- [`db\document\mongoc_apm_callbacks_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17436)
- [`db\document\mongoc_apm_callbacks_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17448)
- [`db\document\mongoc_bulkwriteexception_error`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19558)
- [`db\document\mongoc_bulkwriteexception_errorreply`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19571)
- [`db\document\mongoc_bulkwriteexception_writeconcernerrors`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19583)
- [`db\document\mongoc_bulkwriteexception_writeerrors`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19595)
- [`db\document\mongoc_change_stream_error_document`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19866)
- [`db\document\mongoc_client_new_from_uri_with_error`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21407)
- [`db\document\mongoc_client_pool_new_with_error`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21486)
- [`db\document\mongoc_client_pool_set_apm_callbacks`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21524)
- [`db\document\mongoc_client_pool_set_error_api`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21551)
- [`db\document\mongoc_client_session_get_transaction_state`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21873)
- [`db\document\mongoc_client_set_apm_callbacks`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21928)
- [`db\document\mongoc_client_set_error_api`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21955)
- [`db\document\mongoc_cursor_error`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22800)
- [`db\document\mongoc_cursor_error_document`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22813)
- [`db\document\mongoc_error_has_label`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23379)
- [`db\document\mongoc_gridfs_bucket_stream_error`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23766)
- [`db\document\mongoc_gridfs_file_error`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23877)
- [`db\document\mongoc_gridfs_file_list_error`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24010)
- [`db\document\mongoc_rand_status`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24688)
- [`db\document\mongoc_uri_new_with_error`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26753)
- [`db\document\void`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27687)

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)
