# Clients, servers and connection options

Clients, servers and connection options — the MongoDB C Driver library.

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\document`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| MongoDB C Driver | [Help](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Adapters](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3) | BSON document construction plus MongoDB client APIs. |

<a id="purpose-connection"></a>
## Clients, servers and connection options

A URI specifies addresses and connection options. Create a client or client pool from it; server descriptions expose the selected node and its properties.

### URIs and connection options

| Arguments | Meaning and use |
| --- | --- |
| `uri`, `option`, `value`, `key`, `fallback`, `uri_string`, `hostname`, `port` | A database/collection name or connection address and settings. URI methods read or change an option; fallback is used when that value is absent. |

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

### Client pools

| Arguments | Meaning and use |
| --- | --- |
| `pool`, `client` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `uri`, `name` | A database/collection name or connection address and settings. URI methods read or change an option; fallback is used when that value is absent. |
| `opts` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |
| `max_pool_size`, `appname`, `api`, `name`, `version`, `platform` | Pool limit, application name, Server API version and client-driver metadata. A custom wait handler receives its user_data. |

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

### Clients and command execution

| Arguments | Meaning and use |
| --- | --- |
| `client` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error`, `reply` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `db_name`, `uri`, `uri_string`, `name` | A database/collection name or connection address and settings. URI methods read or change an option; fallback is used when that value is absent. |
| `command`, `pipeline` | A BSON command, pipeline, selection condition or new data. For multiple documents, n_documents specifies the array length. |
| `opts`, `read_prefs` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |
| `appname`, `api`, `name`, `version`, `platform`, `n`, `usleep_func`, `user_data` | Pool limit, application name, Server API version and client-driver metadata. A custom wait handler receives its user_data. |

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
- [`db\document\mongoc_client_set_usleep_impl`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22074) — Sets the function to be called to perform sleep during scanning.
- [`db\document\mongoc_client_watch`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22115)
- [`db\document\mongoc_client_write_command_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22129)

### Servers, topology and identity

| Arguments | Meaning and use |
| --- | --- |
| `out`, `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opt_timer` | A credential-acquisition callback, its user data and token-service request settings. |
| `description`, `api`, `version`, `sds`, `strict`, `n` | A server description or Server API setting; an array of descriptions has an element count, and strict enables strict API mode. |

- [`db\document\gcp_identity_token_from_gcp_server`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16052) — Like gcp_access_token_from_gcp_server, but requests an identity token.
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

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)
