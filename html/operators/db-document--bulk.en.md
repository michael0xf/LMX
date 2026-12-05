# Bulk updates

Bulk updates — the MongoDB C Driver library.

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\document`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| MongoDB C Driver | [Help](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L1008) | BSON document construction plus MongoDB client APIs. |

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

- [`db\document\mongoc_bulk_operation_insert`](../../docs/core_catalog/bindings/db.lm2#L18723)
- [`db\document\mongoc_bulk_operation_insert_with_opts`](../../docs/core_catalog/bindings/db.lm2#L18724)
- [`db\document\mongoc_bulkwrite_append_insertone`](../../docs/core_catalog/bindings/db.lm2#L18747)
- [`db\document\mongoc_bulkwrite_insertoneopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L18762)
- [`db\document\mongoc_bulkwrite_insertoneopts_new`](../../docs/core_catalog/bindings/db.lm2#L18763)
- [`db\document\mongoc_bulkwriteresult_insertedcount`](../../docs/core_catalog/bindings/db.lm2#L18805)
- [`db\document\mongoc_bulkwriteresult_insertresults`](../../docs/core_catalog/bindings/db.lm2#L18806)

### Update and replacement models

| Arguments | Meaning and use |
| --- | --- |
| `self`, `bulk`, `collection` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error`, `reply` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opts`, `flags` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |
| `document`, `selector`, `update`, `sort`, `ns`, `filter`, `collation`, `hint` | The collection and BSON action: inserted document, selection filter, update or replacement. sort, hint and collation refine selection and comparison. |
| `upsert`, `_remove`, `_new`, `bypass`, `max_time_ms` | Batch/action behavior: ordering, upsert, removal, the returned document, validation bypass and result detail. |

- [`db\document\mongoc_bulk_operation_replace_one`](../../docs/core_catalog/bindings/db.lm2#L18730)
- [`db\document\mongoc_bulk_operation_replace_one_with_opts`](../../docs/core_catalog/bindings/db.lm2#L18731)
- [`db\document\mongoc_bulk_operation_update`](../../docs/core_catalog/bindings/db.lm2#L18741)
- [`db\document\mongoc_bulk_operation_update_many_with_opts`](../../docs/core_catalog/bindings/db.lm2#L18742)
- [`db\document\mongoc_bulk_operation_update_one`](../../docs/core_catalog/bindings/db.lm2#L18743)
- [`db\document\mongoc_bulk_operation_update_one_with_opts`](../../docs/core_catalog/bindings/db.lm2#L18744)
- [`db\document\mongoc_bulkwrite_append_replaceone`](../../docs/core_catalog/bindings/db.lm2#L18748)
- [`db\document\mongoc_bulkwrite_append_updatemany`](../../docs/core_catalog/bindings/db.lm2#L18749)
- [`db\document\mongoc_bulkwrite_append_updateone`](../../docs/core_catalog/bindings/db.lm2#L18750)
- [`db\document\mongoc_bulkwrite_replaceoneopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L18765)
- [`db\document\mongoc_bulkwrite_replaceoneopts_new`](../../docs/core_catalog/bindings/db.lm2#L18766)
- [`db\document\mongoc_bulkwrite_replaceoneopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L18767)
- [`db\document\mongoc_bulkwrite_replaceoneopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L18768)
- [`db\document\mongoc_bulkwrite_replaceoneopts_set_sort`](../../docs/core_catalog/bindings/db.lm2#L18769)
- [`db\document\mongoc_bulkwrite_replaceoneopts_set_upsert`](../../docs/core_catalog/bindings/db.lm2#L18770)
- [`db\document\mongoc_bulkwrite_updatemanyopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L18774)
- [`db\document\mongoc_bulkwrite_updatemanyopts_new`](../../docs/core_catalog/bindings/db.lm2#L18775)
- [`db\document\mongoc_bulkwrite_updatemanyopts_set_arrayfilters`](../../docs/core_catalog/bindings/db.lm2#L18776)
- [`db\document\mongoc_bulkwrite_updatemanyopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L18777)
- [`db\document\mongoc_bulkwrite_updatemanyopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L18778)
- [`db\document\mongoc_bulkwrite_updatemanyopts_set_upsert`](../../docs/core_catalog/bindings/db.lm2#L18779)
- [`db\document\mongoc_bulkwrite_updateoneopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L18780)
- [`db\document\mongoc_bulkwrite_updateoneopts_new`](../../docs/core_catalog/bindings/db.lm2#L18781)
- [`db\document\mongoc_bulkwrite_updateoneopts_set_arrayfilters`](../../docs/core_catalog/bindings/db.lm2#L18782)
- [`db\document\mongoc_bulkwrite_updateoneopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L18783)
- [`db\document\mongoc_bulkwrite_updateoneopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L18784)
- [`db\document\mongoc_bulkwrite_updateoneopts_set_sort`](../../docs/core_catalog/bindings/db.lm2#L18785)
- [`db\document\mongoc_bulkwrite_updateoneopts_set_upsert`](../../docs/core_catalog/bindings/db.lm2#L18786)
- [`db\document\mongoc_bulkwriteresult_updateresults`](../../docs/core_catalog/bindings/db.lm2#L18810)
- [`db\document\mongoc_collection_find_and_modify`](../../docs/core_catalog/bindings/db.lm2#L19001)
- [`db\document\mongoc_collection_find_and_modify_with_opts`](../../docs/core_catalog/bindings/db.lm2#L19002)
- [`db\document\mongoc_find_and_modify_opts_append`](../../docs/core_catalog/bindings/db.lm2#L19074)
- [`db\document\mongoc_find_and_modify_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L19075)
- [`db\document\mongoc_find_and_modify_opts_get_bypass_document_validation`](../../docs/core_catalog/bindings/db.lm2#L19076)
- [`db\document\mongoc_find_and_modify_opts_get_extra`](../../docs/core_catalog/bindings/db.lm2#L19077)
- [`db\document\mongoc_find_and_modify_opts_get_fields`](../../docs/core_catalog/bindings/db.lm2#L19078)
- [`db\document\mongoc_find_and_modify_opts_get_flags`](../../docs/core_catalog/bindings/db.lm2#L19079)
- [`db\document\mongoc_find_and_modify_opts_get_max_time_ms`](../../docs/core_catalog/bindings/db.lm2#L19080)
- [`db\document\mongoc_find_and_modify_opts_get_sort`](../../docs/core_catalog/bindings/db.lm2#L19081)
- [`db\document\mongoc_find_and_modify_opts_get_update`](../../docs/core_catalog/bindings/db.lm2#L19082)
- [`db\document\mongoc_find_and_modify_opts_new`](../../docs/core_catalog/bindings/db.lm2#L19083)
- [`db\document\mongoc_find_and_modify_opts_set_bypass_document_validation`](../../docs/core_catalog/bindings/db.lm2#L19084)
- [`db\document\mongoc_find_and_modify_opts_set_fields`](../../docs/core_catalog/bindings/db.lm2#L19085)
- [`db\document\mongoc_find_and_modify_opts_set_flags`](../../docs/core_catalog/bindings/db.lm2#L19086)
- [`db\document\mongoc_find_and_modify_opts_set_max_time_ms`](../../docs/core_catalog/bindings/db.lm2#L19087)
- [`db\document\mongoc_find_and_modify_opts_set_sort`](../../docs/core_catalog/bindings/db.lm2#L19088)
- [`db\document\mongoc_find_and_modify_opts_set_update`](../../docs/core_catalog/bindings/db.lm2#L19089)

### Delete models

| Arguments | Meaning and use |
| --- | --- |
| `self`, `bulk` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opts` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |
| `selector`, `ns`, `filter`, `collation`, `hint` | The collection and BSON action: inserted document, selection filter, update or replacement. sort, hint and collation refine selection and comparison. |

- [`db\document\mongoc_bulk_operation_remove`](../../docs/core_catalog/bindings/db.lm2#L18726)
- [`db\document\mongoc_bulk_operation_remove_many_with_opts`](../../docs/core_catalog/bindings/db.lm2#L18727)
- [`db\document\mongoc_bulk_operation_remove_one`](../../docs/core_catalog/bindings/db.lm2#L18728)
- [`db\document\mongoc_bulk_operation_remove_one_with_opts`](../../docs/core_catalog/bindings/db.lm2#L18729)
- [`db\document\mongoc_bulkwrite_append_deletemany`](../../docs/core_catalog/bindings/db.lm2#L18745)
- [`db\document\mongoc_bulkwrite_append_deleteone`](../../docs/core_catalog/bindings/db.lm2#L18746)
- [`db\document\mongoc_bulkwrite_deletemanyopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L18752)
- [`db\document\mongoc_bulkwrite_deletemanyopts_new`](../../docs/core_catalog/bindings/db.lm2#L18753)
- [`db\document\mongoc_bulkwrite_deletemanyopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L18754)
- [`db\document\mongoc_bulkwrite_deletemanyopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L18755)
- [`db\document\mongoc_bulkwrite_deleteoneopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L18756)
- [`db\document\mongoc_bulkwrite_deleteoneopts_new`](../../docs/core_catalog/bindings/db.lm2#L18757)
- [`db\document\mongoc_bulkwrite_deleteoneopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L18758)
- [`db\document\mongoc_bulkwrite_deleteoneopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L18759)
- [`db\document\mongoc_bulkwriteresult_deletedcount`](../../docs/core_catalog/bindings/db.lm2#L18802)
- [`db\document\mongoc_bulkwriteresult_deleteresults`](../../docs/core_catalog/bindings/db.lm2#L18803)

### Batch execution and results

| Arguments | Meaning and use |
| --- | --- |
| `self`, `bulk` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error`, `reply` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opts` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |
| `verboseresults` | Batch/action behavior: ordering, upsert, removal, the returned document, validation bypass and result detail. |

- [`db\document\mongoc_bulk_operation_execute`](../../docs/core_catalog/bindings/db.lm2#L18715)
- [`db\document\mongoc_bulkwrite_execute`](../../docs/core_catalog/bindings/db.lm2#L18761)
- [`db\document\mongoc_bulkwriteexception_destroy`](../../docs/core_catalog/bindings/db.lm2#L18787)
- [`db\document\mongoc_bulkwriteopts_set_verboseresults`](../../docs/core_catalog/bindings/db.lm2#L18800)
- [`db\document\mongoc_bulkwriteresult_destroy`](../../docs/core_catalog/bindings/db.lm2#L18804)
- [`db\document\mongoc_bulkwriteresult_matchedcount`](../../docs/core_catalog/bindings/db.lm2#L18807)
- [`db\document\mongoc_bulkwriteresult_modifiedcount`](../../docs/core_catalog/bindings/db.lm2#L18808)
- [`db\document\mongoc_bulkwriteresult_serverid`](../../docs/core_catalog/bindings/db.lm2#L18809)
- [`db\document\mongoc_bulkwriteresult_upsertedcount`](../../docs/core_catalog/bindings/db.lm2#L18811)

### Batch options and lifetime

| Arguments | Meaning and use |
| --- | --- |
| `bulk`, `self`, `client`, `collection`, `database`, `session`, `client_session` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opts`, `write_concern` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |
| `ordered`, `bypass`, `bypassdocumentvalidation` | Batch/action behavior: ordering, upsert, removal, the returned document, validation bypass and result detail. |
| `comment`, `let`, `server_id`, `serverid`, `writeconcern`, `session`, `client_session`, `extra` | Additional command settings: comment, let variables, target server, session and write acknowledgment. |

- [`db\document\mongoc_bulk_operation_destroy`](../../docs/core_catalog/bindings/db.lm2#L18714)
- [`db\document\mongoc_bulk_operation_get_bypass_document_validation`](../../docs/core_catalog/bindings/db.lm2#L18716)
- [`db\document\mongoc_bulk_operation_get_collection`](../../docs/core_catalog/bindings/db.lm2#L18717)
- [`db\document\mongoc_bulk_operation_get_comment`](../../docs/core_catalog/bindings/db.lm2#L18718)
- [`db\document\mongoc_bulk_operation_get_database`](../../docs/core_catalog/bindings/db.lm2#L18719)
- [`db\document\mongoc_bulk_operation_get_let`](../../docs/core_catalog/bindings/db.lm2#L18720)
- [`db\document\mongoc_bulk_operation_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L18721)
- [`db\document\mongoc_bulk_operation_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L18722)
- [`db\document\mongoc_bulk_operation_new`](../../docs/core_catalog/bindings/db.lm2#L18725)
- [`db\document\mongoc_bulk_operation_set_bypass_document_validation`](../../docs/core_catalog/bindings/db.lm2#L18732)
- [`db\document\mongoc_bulk_operation_set_client`](../../docs/core_catalog/bindings/db.lm2#L18733)
- [`db\document\mongoc_bulk_operation_set_client_session`](../../docs/core_catalog/bindings/db.lm2#L18734)
- [`db\document\mongoc_bulk_operation_set_collection`](../../docs/core_catalog/bindings/db.lm2#L18735)
- [`db\document\mongoc_bulk_operation_set_comment`](../../docs/core_catalog/bindings/db.lm2#L18736)
- [`db\document\mongoc_bulk_operation_set_database`](../../docs/core_catalog/bindings/db.lm2#L18737)
- [`db\document\mongoc_bulk_operation_set_let`](../../docs/core_catalog/bindings/db.lm2#L18738)
- [`db\document\mongoc_bulk_operation_set_server_id`](../../docs/core_catalog/bindings/db.lm2#L18739)
- [`db\document\mongoc_bulk_operation_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L18740)
- [`db\document\mongoc_bulkwrite_check_acknowledged`](../../docs/core_catalog/bindings/db.lm2#L18751)
- [`db\document\mongoc_bulkwrite_destroy`](../../docs/core_catalog/bindings/db.lm2#L18760)
- [`db\document\mongoc_bulkwrite_new`](../../docs/core_catalog/bindings/db.lm2#L18764)
- [`db\document\mongoc_bulkwrite_serverid`](../../docs/core_catalog/bindings/db.lm2#L18771)
- [`db\document\mongoc_bulkwrite_set_client`](../../docs/core_catalog/bindings/db.lm2#L18772)
- [`db\document\mongoc_bulkwrite_set_session`](../../docs/core_catalog/bindings/db.lm2#L18773)
- [`db\document\mongoc_bulkwriteopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L18792)
- [`db\document\mongoc_bulkwriteopts_new`](../../docs/core_catalog/bindings/db.lm2#L18793)
- [`db\document\mongoc_bulkwriteopts_set_bypassdocumentvalidation`](../../docs/core_catalog/bindings/db.lm2#L18794)
- [`db\document\mongoc_bulkwriteopts_set_comment`](../../docs/core_catalog/bindings/db.lm2#L18795)
- [`db\document\mongoc_bulkwriteopts_set_extra`](../../docs/core_catalog/bindings/db.lm2#L18796)
- [`db\document\mongoc_bulkwriteopts_set_let`](../../docs/core_catalog/bindings/db.lm2#L18797)
- [`db\document\mongoc_bulkwriteopts_set_ordered`](../../docs/core_catalog/bindings/db.lm2#L18798)
- [`db\document\mongoc_bulkwriteopts_set_serverid`](../../docs/core_catalog/bindings/db.lm2#L18799)
- [`db\document\mongoc_bulkwriteopts_set_writeconcern`](../../docs/core_catalog/bindings/db.lm2#L18801)
- [`db\document\mongoc_client_bulkwrite_new`](../../docs/core_catalog/bindings/db.lm2#L18819)
- [`db\document\mongoc_collection_create_bulk_operation_with_opts`](../../docs/core_catalog/bindings/db.lm2#L18991)

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)
