# Collections, queries and indexes

Collections, queries and indexes — the MongoDB C Driver library.

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\document`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| MongoDB C Driver | [Help](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L1008) | BSON document construction plus MongoDB client APIs. |

<a id="purpose-collections"></a>
## Collections, queries and indexes

Obtain a collection from a client or database. Queries select documents, update operations change them, and indexes support lookup. Protocol namespace descriptions support transmission of these commands.

### Creating and finding collections

| Arguments | Meaning and use |
| --- | --- |
| `collection`, `database`, `db` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error`, `reply` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `name` | A database/collection name or connection address and settings. URI methods read or change an option; fallback is used when that value is absent. |
| `pipeline` | A BSON command, pipeline, selection condition or new data. For multiple documents, n_documents specifies the array length. |
| `opts`, `options`, `read_prefs` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |
| `index_name`, `new_db`, `new_name`, `drop_target_before_rename`, `models`, `n_models` | An index name, new database/collection name or index-model array and its count. The rename flag controls an existing destination collection. |

- [`db\document\mongoc_collection_copy`](../../docs/core_catalog/bindings/db.lm2#L18989)
- [`db\document\mongoc_collection_create_indexes_with_opts`](../../docs/core_catalog/bindings/db.lm2#L18992)
- [`db\document\mongoc_collection_destroy`](../../docs/core_catalog/bindings/db.lm2#L18995)
- [`db\document\mongoc_collection_drop`](../../docs/core_catalog/bindings/db.lm2#L18996)
- [`db\document\mongoc_collection_drop_index`](../../docs/core_catalog/bindings/db.lm2#L18997)
- [`db\document\mongoc_collection_drop_index_with_opts`](../../docs/core_catalog/bindings/db.lm2#L18998)
- [`db\document\mongoc_collection_drop_with_opts`](../../docs/core_catalog/bindings/db.lm2#L18999)
- [`db\document\mongoc_collection_find_indexes_with_opts`](../../docs/core_catalog/bindings/db.lm2#L19003)
- [`db\document\mongoc_collection_get_name`](../../docs/core_catalog/bindings/db.lm2#L19005)
- [`db\document\mongoc_collection_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L19006)
- [`db\document\mongoc_collection_get_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L19007)
- [`db\document\mongoc_collection_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L19008)
- [`db\document\mongoc_collection_rename`](../../docs/core_catalog/bindings/db.lm2#L19016)
- [`db\document\mongoc_collection_rename_with_opts`](../../docs/core_catalog/bindings/db.lm2#L19017)
- [`db\document\mongoc_database_aggregate`](../../docs/core_catalog/bindings/db.lm2#L19048)
- [`db\document\mongoc_database_create_collection`](../../docs/core_catalog/bindings/db.lm2#L19052)
- [`db\document\mongoc_database_find_collections_with_opts`](../../docs/core_catalog/bindings/db.lm2#L19056)
- [`db\document\mongoc_database_get_collection`](../../docs/core_catalog/bindings/db.lm2#L19057)
- [`db\document\mongoc_database_get_collection_names_with_opts`](../../docs/core_catalog/bindings/db.lm2#L19058)
- [`db\document\mongoc_database_has_collection`](../../docs/core_catalog/bindings/db.lm2#L19063)

### Finding, counting and aggregating

| Arguments | Meaning and use |
| --- | --- |
| `collection`, `coll` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error`, `reply` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `pipeline`, `filter`, `command` | A BSON command, pipeline, selection condition or new data. For multiple documents, n_documents specifies the array length. |
| `opts`, `read_prefs`, `flags` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |

- [`db\document\mongoc_collection_aggregate`](../../docs/core_catalog/bindings/db.lm2#L18986)
- [`db\document\mongoc_collection_count_documents`](../../docs/core_catalog/bindings/db.lm2#L18990)
- [`db\document\mongoc_collection_find_with_opts`](../../docs/core_catalog/bindings/db.lm2#L19004)
- [`db\document\mongoc_collection_read_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L19013)
- [`db\document\mongoc_collection_watch`](../../docs/core_catalog/bindings/db.lm2#L19025)

### Document changes and commands

| Arguments | Meaning and use |
| --- | --- |
| `collection`, `coll` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error`, `reply` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `selector`, `command`, `update`, `document`, `documents`, `n_documents`, `replacement`, `keys` | A BSON command, pipeline, selection condition or new data. For multiple documents, n_documents specifies the array length. |
| `opts`, `read_prefs`, `write_concern`, `flags`, `read_concern` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |

- [`db\document\mongoc_collection_command_simple`](../../docs/core_catalog/bindings/db.lm2#L18987)
- [`db\document\mongoc_collection_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L18988)
- [`db\document\mongoc_collection_delete_many`](../../docs/core_catalog/bindings/db.lm2#L18993)
- [`db\document\mongoc_collection_delete_one`](../../docs/core_catalog/bindings/db.lm2#L18994)
- [`db\document\mongoc_collection_estimated_document_count`](../../docs/core_catalog/bindings/db.lm2#L19000)
- [`db\document\mongoc_collection_insert`](../../docs/core_catalog/bindings/db.lm2#L19009)
- [`db\document\mongoc_collection_insert_many`](../../docs/core_catalog/bindings/db.lm2#L19010)
- [`db\document\mongoc_collection_insert_one`](../../docs/core_catalog/bindings/db.lm2#L19011)
- [`db\document\mongoc_collection_keys_to_index_string`](../../docs/core_catalog/bindings/db.lm2#L19012)
- [`db\document\mongoc_collection_read_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L19014)
- [`db\document\mongoc_collection_remove`](../../docs/core_catalog/bindings/db.lm2#L19015)
- [`db\document\mongoc_collection_replace_one`](../../docs/core_catalog/bindings/db.lm2#L19018)
- [`db\document\mongoc_collection_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L19019)
- [`db\document\mongoc_collection_set_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L19020)
- [`db\document\mongoc_collection_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L19021)
- [`db\document\mongoc_collection_update`](../../docs/core_catalog/bindings/db.lm2#L19022)
- [`db\document\mongoc_collection_update_many`](../../docs/core_catalog/bindings/db.lm2#L19023)
- [`db\document\mongoc_collection_update_one`](../../docs/core_catalog/bindings/db.lm2#L19024)
- [`db\document\mongoc_collection_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L19026)

### Collection names in the protocol

| Arguments | Meaning and use |
| --- | --- |
| `rpc`, `self`, `client`, `collection`, `db` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `query`, `return_fields_selector`, `keys` | A BSON command, pipeline, selection condition or new data. For multiple documents, n_documents specifies the array length. |
| `opts`, `flags` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |
| `full_collection_name`, `ns`, `model`, `number_to_return`, `number_to_skip` | The collection namespace in the protocol and a command model; number_to_skip/return specify the requested offset and batch size. |

- [`db\document\mcd_nsinfo_append`](../../docs/core_catalog/bindings/db.lm2#L18521)
- [`db\document\mcd_nsinfo_as_document_sequence`](../../docs/core_catalog/bindings/db.lm2#L18522)
- [`db\document\mcd_nsinfo_destroy`](../../docs/core_catalog/bindings/db.lm2#L18523)
- [`db\document\mcd_nsinfo_find`](../../docs/core_catalog/bindings/db.lm2#L18524)
- [`db\document\mcd_nsinfo_get_bson_size`](../../docs/core_catalog/bindings/db.lm2#L18525)
- [`db\document\mcd_nsinfo_new`](../../docs/core_catalog/bindings/db.lm2#L18526)
- [`db\document\mcd_rpc_op_delete_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L18552)
- [`db\document\mcd_rpc_op_delete_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L18555)
- [`db\document\mcd_rpc_op_get_more_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L18558)
- [`db\document\mcd_rpc_op_get_more_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L18561)
- [`db\document\mcd_rpc_op_insert_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L18566)
- [`db\document\mcd_rpc_op_insert_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L18569)
- [`db\document\mcd_rpc_op_query_get_flags`](../../docs/core_catalog/bindings/db.lm2#L18590)
- [`db\document\mcd_rpc_op_query_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L18591)
- [`db\document\mcd_rpc_op_query_get_number_to_return`](../../docs/core_catalog/bindings/db.lm2#L18592)
- [`db\document\mcd_rpc_op_query_get_number_to_skip`](../../docs/core_catalog/bindings/db.lm2#L18593)
- [`db\document\mcd_rpc_op_query_get_query`](../../docs/core_catalog/bindings/db.lm2#L18594)
- [`db\document\mcd_rpc_op_query_get_return_fields_selector`](../../docs/core_catalog/bindings/db.lm2#L18595)
- [`db\document\mcd_rpc_op_query_set_flags`](../../docs/core_catalog/bindings/db.lm2#L18596)
- [`db\document\mcd_rpc_op_query_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L18597)
- [`db\document\mcd_rpc_op_query_set_number_to_return`](../../docs/core_catalog/bindings/db.lm2#L18598)
- [`db\document\mcd_rpc_op_query_set_number_to_skip`](../../docs/core_catalog/bindings/db.lm2#L18599)
- [`db\document\mcd_rpc_op_query_set_query`](../../docs/core_catalog/bindings/db.lm2#L18600)
- [`db\document\mcd_rpc_op_query_set_return_fields_selector`](../../docs/core_catalog/bindings/db.lm2#L18601)
- [`db\document\mcd_rpc_op_update_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L18614)
- [`db\document\mcd_rpc_op_update_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L18618)
- [`db\document\mongoc_client_get_collection`](../../docs/core_catalog/bindings/db.lm2#L18915)
- [`db\document\mongoc_index_model_destroy`](../../docs/core_catalog/bindings/db.lm2#L19143)
- [`db\document\mongoc_index_model_new`](../../docs/core_catalog/bindings/db.lm2#L19144)

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)
