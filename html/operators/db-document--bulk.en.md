# Bulk updates

Bulk updates — the MongoDB C Driver library.

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\document`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| MongoDB C Driver | [Help](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Adapters](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3) | BSON document construction plus MongoDB client APIs. |

<a id="purpose-bulk"></a>
## Bulk updates

Populate a batch with insert, update or delete models before executing it. Batch options control ordering; results contain counts and errors for individual actions.

### Insert models

| Arguments | Meaning and use |
| --- | --- |
| `self`, `bulk` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opts` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |
| `document`, `ns` | The collection and BSON action: inserted document, selection filter, update or replacement. sort, hint and collation refine selection and comparison. |

- [`db\document\mongoc_bulk_operation_insert`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18694)
- [`db\document\mongoc_bulk_operation_insert_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18707)
- [`db\document\mongoc_bulkwrite_append_insertone`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19032)
- [`db\document\mongoc_bulkwrite_insertoneopts_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19235)
- [`db\document\mongoc_bulkwrite_insertoneopts_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19247)
- [`db\document\mongoc_bulkwriteresult_insertedcount`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19770)
- [`db\document\mongoc_bulkwriteresult_insertresults`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19782)

### Update and replacement models

| Arguments | Meaning and use |
| --- | --- |
| `self`, `bulk`, `collection` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error`, `reply` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opts`, `flags` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |
| `document`, `selector`, `update`, `sort`, `ns`, `filter`, `collation`, `hint` | The collection and BSON action: inserted document, selection filter, update or replacement. sort, hint and collation refine selection and comparison. |
| `upsert`, `_remove`, `_new`, `bypass`, `max_time_ms` | Batch/action behavior: ordering, upsert, removal, the returned document, validation bypass and result detail. |

- [`db\document\mongoc_bulk_operation_replace_one`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18790)
- [`db\document\mongoc_bulk_operation_replace_one_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18805)
- [`db\document\mongoc_bulk_operation_update`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18938)
- [`db\document\mongoc_bulk_operation_update_many_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18953)
- [`db\document\mongoc_bulk_operation_update_one`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18969)
- [`db\document\mongoc_bulk_operation_update_one_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18984)
- [`db\document\mongoc_bulkwrite_append_replaceone`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19048)
- [`db\document\mongoc_bulkwrite_append_updatemany`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19065)
- [`db\document\mongoc_bulkwrite_append_updateone`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19082)
- [`db\document\mongoc_bulkwrite_replaceoneopts_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19269)
- [`db\document\mongoc_bulkwrite_replaceoneopts_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19281)
- [`db\document\mongoc_bulkwrite_replaceoneopts_set_collation`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19292)
- [`db\document\mongoc_bulkwrite_replaceoneopts_set_hint`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19305)
- [`db\document\mongoc_bulkwrite_replaceoneopts_set_sort`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19318)
- [`db\document\mongoc_bulkwrite_replaceoneopts_set_upsert`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19331)
- [`db\document\mongoc_bulkwrite_updatemanyopts_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19383)
- [`db\document\mongoc_bulkwrite_updatemanyopts_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19395)
- [`db\document\mongoc_bulkwrite_updatemanyopts_set_arrayfilters`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19406)
- [`db\document\mongoc_bulkwrite_updatemanyopts_set_collation`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19419)
- [`db\document\mongoc_bulkwrite_updatemanyopts_set_hint`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19432)
- [`db\document\mongoc_bulkwrite_updatemanyopts_set_upsert`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19445)
- [`db\document\mongoc_bulkwrite_updateoneopts_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19458)
- [`db\document\mongoc_bulkwrite_updateoneopts_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19470)
- [`db\document\mongoc_bulkwrite_updateoneopts_set_arrayfilters`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19481)
- [`db\document\mongoc_bulkwrite_updateoneopts_set_collation`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19494)
- [`db\document\mongoc_bulkwrite_updateoneopts_set_hint`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19507)
- [`db\document\mongoc_bulkwrite_updateoneopts_set_sort`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19520)
- [`db\document\mongoc_bulkwrite_updateoneopts_set_upsert`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19533)
- [`db\document\mongoc_bulkwriteresult_updateresults`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19830)
- [`db\document\mongoc_collection_find_and_modify`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22370)
- [`db\document\mongoc_collection_find_and_modify_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22391)
- [`db\document\mongoc_find_and_modify_opts_append`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23392)
- [`db\document\mongoc_find_and_modify_opts_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23405)
- [`db\document\mongoc_find_and_modify_opts_get_bypass_document_validation`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23417)
- [`db\document\mongoc_find_and_modify_opts_get_extra`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23429)
- [`db\document\mongoc_find_and_modify_opts_get_fields`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23442)
- [`db\document\mongoc_find_and_modify_opts_get_flags`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23455)
- [`db\document\mongoc_find_and_modify_opts_get_max_time_ms`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23467)
- [`db\document\mongoc_find_and_modify_opts_get_sort`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23479)
- [`db\document\mongoc_find_and_modify_opts_get_update`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23492)
- [`db\document\mongoc_find_and_modify_opts_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23505)
- [`db\document\mongoc_find_and_modify_opts_set_bypass_document_validation`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23516)
- [`db\document\mongoc_find_and_modify_opts_set_fields`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23529)
- [`db\document\mongoc_find_and_modify_opts_set_flags`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23542)
- [`db\document\mongoc_find_and_modify_opts_set_max_time_ms`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23555)
- [`db\document\mongoc_find_and_modify_opts_set_sort`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23568)
- [`db\document\mongoc_find_and_modify_opts_set_update`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23581)

### Delete models

| Arguments | Meaning and use |
| --- | --- |
| `self`, `bulk` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opts` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |
| `selector`, `ns`, `filter`, `collation`, `hint` | The collection and BSON action: inserted document, selection filter, update or replacement. sort, hint and collation refine selection and comparison. |

- [`db\document\mongoc_bulk_operation_remove`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18734)
- [`db\document\mongoc_bulk_operation_remove_many_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18747)
- [`db\document\mongoc_bulk_operation_remove_one`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18762)
- [`db\document\mongoc_bulk_operation_remove_one_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18775)
- [`db\document\mongoc_bulkwrite_append_deletemany`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19000)
- [`db\document\mongoc_bulkwrite_append_deleteone`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19016)
- [`db\document\mongoc_bulkwrite_deletemanyopts_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19112)
- [`db\document\mongoc_bulkwrite_deletemanyopts_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19124)
- [`db\document\mongoc_bulkwrite_deletemanyopts_set_collation`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19135)
- [`db\document\mongoc_bulkwrite_deletemanyopts_set_hint`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19148)
- [`db\document\mongoc_bulkwrite_deleteoneopts_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19161)
- [`db\document\mongoc_bulkwrite_deleteoneopts_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19173)
- [`db\document\mongoc_bulkwrite_deleteoneopts_set_collation`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19184)
- [`db\document\mongoc_bulkwrite_deleteoneopts_set_hint`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19197)
- [`db\document\mongoc_bulkwriteresult_deletedcount`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19734)
- [`db\document\mongoc_bulkwriteresult_deleteresults`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19746)

### Batch execution and results

| Arguments | Meaning and use |
| --- | --- |
| `self`, `bulk` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error`, `reply` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opts` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |
| `verboseresults` | Batch/action behavior: ordering, upsert, removal, the returned document, validation bypass and result detail. |

- [`db\document\mongoc_bulk_operation_execute`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18596)
- [`db\document\mongoc_bulkwrite_execute`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19222)
- [`db\document\mongoc_bulkwriteexception_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19546)
- [`db\document\mongoc_bulkwriteopts_set_verboseresults`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19708)
- [`db\document\mongoc_bulkwriteresult_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19758)
- [`db\document\mongoc_bulkwriteresult_matchedcount`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19794)
- [`db\document\mongoc_bulkwriteresult_modifiedcount`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19806)
- [`db\document\mongoc_bulkwriteresult_serverid`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19818)
- [`db\document\mongoc_bulkwriteresult_upsertedcount`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19842)

### Batch options and lifetime

| Arguments | Meaning and use |
| --- | --- |
| `bulk`, `self`, `client`, `collection`, `database`, `session`, `client_session` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opts`, `write_concern` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |
| `ordered`, `bypass`, `bypassdocumentvalidation` | Batch/action behavior: ordering, upsert, removal, the returned document, validation bypass and result detail. |
| `comment`, `let`, `server_id`, `serverid`, `writeconcern`, `session`, `client_session`, `extra` | Additional command settings: comment, let variables, target server, session and write acknowledgment. |

- [`db\document\mongoc_bulk_operation_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18584)
- [`db\document\mongoc_bulk_operation_get_bypass_document_validation`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18610)
- [`db\document\mongoc_bulk_operation_get_collection`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18622)
- [`db\document\mongoc_bulk_operation_get_comment`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18634)
- [`db\document\mongoc_bulk_operation_get_database`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18646)
- [`db\document\mongoc_bulk_operation_get_let`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18658)
- [`db\document\mongoc_bulk_operation_get_server_id`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18670)
- [`db\document\mongoc_bulk_operation_get_write_concern`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18682)
- [`db\document\mongoc_bulk_operation_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18722)
- [`db\document\mongoc_bulk_operation_set_bypass_document_validation`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18821)
- [`db\document\mongoc_bulk_operation_set_client`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18834)
- [`db\document\mongoc_bulk_operation_set_client_session`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18847)
- [`db\document\mongoc_bulk_operation_set_collection`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18860)
- [`db\document\mongoc_bulk_operation_set_comment`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18873)
- [`db\document\mongoc_bulk_operation_set_database`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18886)
- [`db\document\mongoc_bulk_operation_set_let`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18899)
- [`db\document\mongoc_bulk_operation_set_server_id`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18912)
- [`db\document\mongoc_bulk_operation_set_write_concern`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L18925)
- [`db\document\mongoc_bulkwrite_check_acknowledged`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19099)
- [`db\document\mongoc_bulkwrite_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19210)
- [`db\document\mongoc_bulkwrite_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19258)
- [`db\document\mongoc_bulkwrite_serverid`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19344)
- [`db\document\mongoc_bulkwrite_set_client`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19357)
- [`db\document\mongoc_bulkwrite_set_session`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19370)
- [`db\document\mongoc_bulkwriteopts_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19607)
- [`db\document\mongoc_bulkwriteopts_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19619)
- [`db\document\mongoc_bulkwriteopts_set_bypassdocumentvalidation`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19630)
- [`db\document\mongoc_bulkwriteopts_set_comment`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19643)
- [`db\document\mongoc_bulkwriteopts_set_extra`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19656)
- [`db\document\mongoc_bulkwriteopts_set_let`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19669)
- [`db\document\mongoc_bulkwriteopts_set_ordered`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19682)
- [`db\document\mongoc_bulkwriteopts_set_serverid`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19695)
- [`db\document\mongoc_bulkwriteopts_set_writeconcern`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19721)
- [`db\document\mongoc_client_bulkwrite_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L19945)
- [`db\document\mongoc_collection_create_bulk_operation_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22224)

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)
