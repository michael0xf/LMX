# Clients, servers and connection options

Clients, servers and connection options — the MongoDB C Driver library.

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\document`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| MongoDB C Driver | [Help](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L915) | BSON document construction plus MongoDB client APIs. |

<a id="purpose-connection"></a>
## Clients, servers and connection options

A URI specifies addresses and connection options. Create a client or client pool from it; server descriptions expose the selected node and its properties.

### URIs and connection options

| Arguments | Meaning and use |
| --- | --- |
| `uri`, `option`, `value`, `key`, `fallback`, `uri_string`, `hostname`, `port` | A database/collection name or connection address and settings. URI methods read or change an option; fallback is used when that value is absent. |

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

### Client pools

| Arguments | Meaning and use |
| --- | --- |
| `pool`, `client` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `uri`, `name` | A database/collection name or connection address and settings. URI methods read or change an option; fallback is used when that value is absent. |
| `opts` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |
| `max_pool_size`, `appname`, `api`, `name`, `version`, `platform` | Pool limit, application name, Server API version and client-driver metadata. A custom wait handler receives its user_data. |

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

### Clients and command execution

| Arguments | Meaning and use |
| --- | --- |
| `client` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error`, `reply` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `db_name`, `uri`, `uri_string`, `name` | A database/collection name or connection address and settings. URI methods read or change an option; fallback is used when that value is absent. |
| `command`, `pipeline` | A BSON command, pipeline, selection condition or new data. For multiple documents, n_documents specifies the array length. |
| `opts`, `read_prefs` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |
| `appname`, `api`, `name`, `version`, `platform`, `n`, `usleep_func`, `user_data` | Pool limit, application name, Server API version and client-driver metadata. A custom wait handler receives its user_data. |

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
- [`db\document\mongoc_client_set_usleep_impl`](../../docs/core_catalog/bindings/db.lm2#L1957) — Sets the function to be called to perform sleep during scanning.
- [`db\document\mongoc_client_watch`](../../docs/core_catalog/bindings/db.lm2#L4475)
- [`db\document\mongoc_client_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L4328)

### Servers, topology and identity

| Arguments | Meaning and use |
| --- | --- |
| `out`, `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opt_timer` | A credential-acquisition callback, its user data and token-service request settings. |
| `description`, `api`, `version`, `sds`, `strict`, `n` | A server description or Server API setting; an array of descriptions has an element count, and strict enables strict API mode. |

- [`db\document\gcp_identity_token_from_gcp_server`](../../docs/core_catalog/bindings/db.lm2#L2925) — Like gcp_access_token_from_gcp_server, but requests an identity token.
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

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)
