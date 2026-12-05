# Collections, queries and indexes

Collections, queries and indexes — the MongoDB C Driver library.

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\document`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| MongoDB C Driver | [Help](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Adapters](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3) | BSON document construction plus MongoDB client APIs. |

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

- [`db\document\mongoc_collection_copy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22195)
- [`db\document\mongoc_collection_create_indexes_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22237)
- [`db\document\mongoc_collection_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22286)
- [`db\document\mongoc_collection_drop`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22298)
- [`db\document\mongoc_collection_drop_index`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22311)
- [`db\document\mongoc_collection_drop_index_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22325)
- [`db\document\mongoc_collection_drop_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22340)
- [`db\document\mongoc_collection_find_indexes_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22407)
- [`db\document\mongoc_collection_get_name`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22435)
- [`db\document\mongoc_collection_get_read_concern`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22447)
- [`db\document\mongoc_collection_get_read_prefs`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22459)
- [`db\document\mongoc_collection_get_write_concern`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22471)
- [`db\document\mongoc_collection_rename`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22594)
- [`db\document\mongoc_collection_rename_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22610)
- [`db\document\mongoc_database_aggregate`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23033)
- [`db\document\mongoc_database_create_collection`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23093)
- [`db\document\mongoc_database_find_collections_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23147)
- [`db\document\mongoc_database_get_collection`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23160)
- [`db\document\mongoc_database_get_collection_names_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23173)
- [`db\document\mongoc_database_has_collection`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23235)

### Finding, counting and aggregating

| Arguments | Meaning and use |
| --- | --- |
| `collection`, `coll` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error`, `reply` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `pipeline`, `filter`, `command` | A BSON command, pipeline, selection condition or new data. For multiple documents, n_documents specifies the array length. |
| `opts`, `read_prefs`, `flags` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |

- [`db\document\mongoc_collection_aggregate`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22146)
- [`db\document\mongoc_collection_count_documents`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22207)
- [`db\document\mongoc_collection_find_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22420)
- [`db\document\mongoc_collection_read_command_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22544)
- [`db\document\mongoc_collection_watch`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22734)

### Document changes and commands

| Arguments | Meaning and use |
| --- | --- |
| `collection`, `coll` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error`, `reply` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `selector`, `command`, `update`, `document`, `documents`, `n_documents`, `replacement`, `keys` | A BSON command, pipeline, selection condition or new data. For multiple documents, n_documents specifies the array length. |
| `opts`, `read_prefs`, `write_concern`, `flags`, `read_concern` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |

- [`db\document\mongoc_collection_command_simple`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22162)
- [`db\document\mongoc_collection_command_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22178)
- [`db\document\mongoc_collection_delete_many`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22254)
- [`db\document\mongoc_collection_delete_one`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22270)
- [`db\document\mongoc_collection_estimated_document_count`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22354)
- [`db\document\mongoc_collection_insert`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22483)
- [`db\document\mongoc_collection_insert_many`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22499)
- [`db\document\mongoc_collection_insert_one`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22516)
- [`db\document\mongoc_collection_keys_to_index_string`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22532)
- [`db\document\mongoc_collection_read_write_command_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22561)
- [`db\document\mongoc_collection_remove`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22578)
- [`db\document\mongoc_collection_replace_one`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22627)
- [`db\document\mongoc_collection_set_read_concern`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22644)
- [`db\document\mongoc_collection_set_read_prefs`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22657)
- [`db\document\mongoc_collection_set_write_concern`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22670)
- [`db\document\mongoc_collection_update`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22683)
- [`db\document\mongoc_collection_update_many`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22700)
- [`db\document\mongoc_collection_update_one`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22717)
- [`db\document\mongoc_collection_write_command_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22748)

### Collection names in the protocol

| Arguments | Meaning and use |
| --- | --- |
| `rpc`, `self`, `client`, `collection`, `db` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `query`, `return_fields_selector`, `keys` | A BSON command, pipeline, selection condition or new data. For multiple documents, n_documents specifies the array length. |
| `opts`, `flags` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |
| `full_collection_name`, `ns`, `model`, `number_to_return`, `number_to_skip` | The collection namespace in the protocol and a command model; number_to_skip/return specify the requested offset and batch size. |

- [`db\document\mcd_nsinfo_append`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16171)
- [`db\document\mcd_nsinfo_as_document_sequence`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16185)
- [`db\document\mcd_nsinfo_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16197)
- [`db\document\mcd_nsinfo_find`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16209)
- [`db\document\mcd_nsinfo_get_bson_size`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16222)
- [`db\document\mcd_nsinfo_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16234)
- [`db\document\mcd_rpc_op_delete_get_full_collection_name`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16560)
- [`db\document\mcd_rpc_op_delete_set_full_collection_name`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16597)
- [`db\document\mcd_rpc_op_get_more_get_full_collection_name`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16635)
- [`db\document\mcd_rpc_op_get_more_set_full_collection_name`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16672)
- [`db\document\mcd_rpc_op_insert_get_full_collection_name`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16734)
- [`db\document\mcd_rpc_op_insert_set_full_collection_name`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16773)
- [`db\document\mcd_rpc_op_query_get_flags`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17048)
- [`db\document\mcd_rpc_op_query_get_full_collection_name`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17060)
- [`db\document\mcd_rpc_op_query_get_number_to_return`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17072)
- [`db\document\mcd_rpc_op_query_get_number_to_skip`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17084)
- [`db\document\mcd_rpc_op_query_get_query`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17096)
- [`db\document\mcd_rpc_op_query_get_return_fields_selector`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17108)
- [`db\document\mcd_rpc_op_query_set_flags`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17120)
- [`db\document\mcd_rpc_op_query_set_full_collection_name`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17133)
- [`db\document\mcd_rpc_op_query_set_number_to_return`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17146)
- [`db\document\mcd_rpc_op_query_set_number_to_skip`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17159)
- [`db\document\mcd_rpc_op_query_set_query`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17172)
- [`db\document\mcd_rpc_op_query_set_return_fields_selector`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17185)
- [`db\document\mcd_rpc_op_update_get_full_collection_name`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17348)
- [`db\document\mcd_rpc_op_update_set_full_collection_name`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17397)
- [`db\document\mongoc_client_get_collection`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21201)
- [`db\document\mongoc_index_model_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24291)
- [`db\document\mongoc_index_model_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24303)

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)
