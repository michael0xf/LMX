# Bulk updates

Bulk updates — the MongoDB C Driver library.

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\document`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| MongoDB C Driver | [Help](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L915) | BSON document construction plus MongoDB client APIs. |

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

- [`db\document\mongoc_bulk_operation_insert`](../../docs/core_catalog/bindings/db.lm2#L4051)
- [`db\document\mongoc_bulk_operation_insert_with_opts`](../../docs/core_catalog/bindings/db.lm2#L4064)
- [`db\document\mongoc_bulkwrite_append_insertone`](../../docs/core_catalog/bindings/db.lm2#L7679)
- [`db\document\mongoc_bulkwrite_insertoneopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L7416)
- [`db\document\mongoc_bulkwrite_insertoneopts_new`](../../docs/core_catalog/bindings/db.lm2#L3249)
- [`db\document\mongoc_bulkwriteresult_insertedcount`](../../docs/core_catalog/bindings/db.lm2#L7476)
- [`db\document\mongoc_bulkwriteresult_insertresults`](../../docs/core_catalog/bindings/db.lm2#L7481)

### Update and replacement models

| Arguments | Meaning and use |
| --- | --- |
| `self`, `bulk`, `collection` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error`, `reply` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opts`, `flags` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |
| `document`, `selector`, `update`, `sort`, `ns`, `filter`, `collation`, `hint` | The collection and BSON action: inserted document, selection filter, update or replacement. sort, hint and collation refine selection and comparison. |
| `upsert`, `_remove`, `_new`, `bypass`, `max_time_ms` | Batch/action behavior: ordering, upsert, removal, the returned document, validation bypass and result detail. |

- [`db\document\mongoc_bulk_operation_replace_one`](../../docs/core_catalog/bindings/db.lm2#L2696)
- [`db\document\mongoc_bulk_operation_replace_one_with_opts`](../../docs/core_catalog/bindings/db.lm2#L4117)
- [`db\document\mongoc_bulk_operation_update`](../../docs/core_catalog/bindings/db.lm2#L2701)
- [`db\document\mongoc_bulk_operation_update_many_with_opts`](../../docs/core_catalog/bindings/db.lm2#L4122)
- [`db\document\mongoc_bulk_operation_update_one`](../../docs/core_catalog/bindings/db.lm2#L2706)
- [`db\document\mongoc_bulk_operation_update_one_with_opts`](../../docs/core_catalog/bindings/db.lm2#L4127)
- [`db\document\mongoc_bulkwrite_append_replaceone`](../../docs/core_catalog/bindings/db.lm2#L7725)
- [`db\document\mongoc_bulkwrite_append_updatemany`](../../docs/core_catalog/bindings/db.lm2#L7740)
- [`db\document\mongoc_bulkwrite_append_updateone`](../../docs/core_catalog/bindings/db.lm2#L7745)
- [`db\document\mongoc_bulkwrite_replaceoneopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L7421)
- [`db\document\mongoc_bulkwrite_replaceoneopts_new`](../../docs/core_catalog/bindings/db.lm2#L3259)
- [`db\document\mongoc_bulkwrite_replaceoneopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L7559)
- [`db\document\mongoc_bulkwrite_replaceoneopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L7633)
- [`db\document\mongoc_bulkwrite_replaceoneopts_set_sort`](../../docs/core_catalog/bindings/db.lm2#L7778)
- [`db\document\mongoc_bulkwrite_replaceoneopts_set_upsert`](../../docs/core_catalog/bindings/db.lm2#L1256)
- [`db\document\mongoc_bulkwrite_updatemanyopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L7426)
- [`db\document\mongoc_bulkwrite_updatemanyopts_new`](../../docs/core_catalog/bindings/db.lm2#L3264)
- [`db\document\mongoc_bulkwrite_updatemanyopts_set_arrayfilters`](../../docs/core_catalog/bindings/db.lm2#L7522)
- [`db\document\mongoc_bulkwrite_updatemanyopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L7564)
- [`db\document\mongoc_bulkwrite_updatemanyopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L7638)
- [`db\document\mongoc_bulkwrite_updatemanyopts_set_upsert`](../../docs/core_catalog/bindings/db.lm2#L1261)
- [`db\document\mongoc_bulkwrite_updateoneopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L7431)
- [`db\document\mongoc_bulkwrite_updateoneopts_new`](../../docs/core_catalog/bindings/db.lm2#L3269)
- [`db\document\mongoc_bulkwrite_updateoneopts_set_arrayfilters`](../../docs/core_catalog/bindings/db.lm2#L7527)
- [`db\document\mongoc_bulkwrite_updateoneopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L7569)
- [`db\document\mongoc_bulkwrite_updateoneopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L7643)
- [`db\document\mongoc_bulkwrite_updateoneopts_set_sort`](../../docs/core_catalog/bindings/db.lm2#L7783)
- [`db\document\mongoc_bulkwrite_updateoneopts_set_upsert`](../../docs/core_catalog/bindings/db.lm2#L1266)
- [`db\document\mongoc_bulkwriteresult_updateresults`](../../docs/core_catalog/bindings/db.lm2#L7501)
- [`db\document\mongoc_collection_find_and_modify`](../../docs/core_catalog/bindings/db.lm2#L2755)
- [`db\document\mongoc_collection_find_and_modify_with_opts`](../../docs/core_catalog/bindings/db.lm2#L4915)
- [`db\document\mongoc_find_and_modify_opts_append`](../../docs/core_catalog/bindings/db.lm2#L6435)
- [`db\document\mongoc_find_and_modify_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L6268)
- [`db\document\mongoc_find_and_modify_opts_get_bypass_document_validation`](../../docs/core_catalog/bindings/db.lm2#L6273)
- [`db\document\mongoc_find_and_modify_opts_get_extra`](../../docs/core_catalog/bindings/db.lm2#L6440)
- [`db\document\mongoc_find_and_modify_opts_get_fields`](../../docs/core_catalog/bindings/db.lm2#L6451)
- [`db\document\mongoc_find_and_modify_opts_get_flags`](../../docs/core_catalog/bindings/db.lm2#L6278)
- [`db\document\mongoc_find_and_modify_opts_get_max_time_ms`](../../docs/core_catalog/bindings/db.lm2#L6283)
- [`db\document\mongoc_find_and_modify_opts_get_sort`](../../docs/core_catalog/bindings/db.lm2#L6625)
- [`db\document\mongoc_find_and_modify_opts_get_update`](../../docs/core_catalog/bindings/db.lm2#L6718)
- [`db\document\mongoc_find_and_modify_opts_new`](../../docs/core_catalog/bindings/db.lm2#L3349)
- [`db\document\mongoc_find_and_modify_opts_set_bypass_document_validation`](../../docs/core_catalog/bindings/db.lm2#L1147)
- [`db\document\mongoc_find_and_modify_opts_set_fields`](../../docs/core_catalog/bindings/db.lm2#L6456)
- [`db\document\mongoc_find_and_modify_opts_set_flags`](../../docs/core_catalog/bindings/db.lm2#L2020)
- [`db\document\mongoc_find_and_modify_opts_set_max_time_ms`](../../docs/core_catalog/bindings/db.lm2#L3079)
- [`db\document\mongoc_find_and_modify_opts_set_sort`](../../docs/core_catalog/bindings/db.lm2#L6630)
- [`db\document\mongoc_find_and_modify_opts_set_update`](../../docs/core_catalog/bindings/db.lm2#L6723)

### Delete models

| Arguments | Meaning and use |
| --- | --- |
| `self`, `bulk` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opts` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |
| `selector`, `ns`, `filter`, `collation`, `hint` | The collection and BSON action: inserted document, selection filter, update or replacement. sort, hint and collation refine selection and comparison. |

- [`db\document\mongoc_bulk_operation_remove`](../../docs/core_catalog/bindings/db.lm2#L4098)
- [`db\document\mongoc_bulk_operation_remove_many_with_opts`](../../docs/core_catalog/bindings/db.lm2#L4140)
- [`db\document\mongoc_bulk_operation_remove_one`](../../docs/core_catalog/bindings/db.lm2#L4103)
- [`db\document\mongoc_bulk_operation_remove_one_with_opts`](../../docs/core_catalog/bindings/db.lm2#L4145)
- [`db\document\mongoc_bulkwrite_append_deletemany`](../../docs/core_catalog/bindings/db.lm2#L7705)
- [`db\document\mongoc_bulkwrite_append_deleteone`](../../docs/core_catalog/bindings/db.lm2#L7710)
- [`db\document\mongoc_bulkwrite_deletemanyopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L7401)
- [`db\document\mongoc_bulkwrite_deletemanyopts_new`](../../docs/core_catalog/bindings/db.lm2#L3239)
- [`db\document\mongoc_bulkwrite_deletemanyopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L7549)
- [`db\document\mongoc_bulkwrite_deletemanyopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L7623)
- [`db\document\mongoc_bulkwrite_deleteoneopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L7406)
- [`db\document\mongoc_bulkwrite_deleteoneopts_new`](../../docs/core_catalog/bindings/db.lm2#L3244)
- [`db\document\mongoc_bulkwrite_deleteoneopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L7554)
- [`db\document\mongoc_bulkwrite_deleteoneopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L7628)
- [`db\document\mongoc_bulkwriteresult_deletedcount`](../../docs/core_catalog/bindings/db.lm2#L7461)
- [`db\document\mongoc_bulkwriteresult_deleteresults`](../../docs/core_catalog/bindings/db.lm2#L7466)

### Batch execution and results

| Arguments | Meaning and use |
| --- | --- |
| `self`, `bulk` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error`, `reply` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opts` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |
| `verboseresults` | Batch/action behavior: ordering, upsert, removal, the returned document, validation bypass and result detail. |

- [`db\document\mongoc_bulk_operation_execute`](../../docs/core_catalog/bindings/db.lm2#L4087)
- [`db\document\mongoc_bulkwrite_execute`](../../docs/core_catalog/bindings/db.lm2#L7756)
- [`db\document\mongoc_bulkwriteexception_destroy`](../../docs/core_catalog/bindings/db.lm2#L7436)
- [`db\document\mongoc_bulkwriteopts_set_verboseresults`](../../docs/core_catalog/bindings/db.lm2#L1277)
- [`db\document\mongoc_bulkwriteresult_destroy`](../../docs/core_catalog/bindings/db.lm2#L7471)
- [`db\document\mongoc_bulkwriteresult_matchedcount`](../../docs/core_catalog/bindings/db.lm2#L7486)
- [`db\document\mongoc_bulkwriteresult_modifiedcount`](../../docs/core_catalog/bindings/db.lm2#L7491)
- [`db\document\mongoc_bulkwriteresult_serverid`](../../docs/core_catalog/bindings/db.lm2#L7496)
- [`db\document\mongoc_bulkwriteresult_upsertedcount`](../../docs/core_catalog/bindings/db.lm2#L7506)

### Batch options and lifetime

| Arguments | Meaning and use |
| --- | --- |
| `bulk`, `self`, `client`, `collection`, `database`, `session`, `client_session` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opts`, `write_concern` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |
| `ordered`, `bypass`, `bypassdocumentvalidation` | Batch/action behavior: ordering, upsert, removal, the returned document, validation bypass and result detail. |
| `comment`, `let`, `server_id`, `serverid`, `writeconcern`, `session`, `client_session`, `extra` | Additional command settings: comment, let variables, target server, session and write acknowledgment. |

- [`db\document\mongoc_bulk_operation_destroy`](../../docs/core_catalog/bindings/db.lm2#L3950)
- [`db\document\mongoc_bulk_operation_get_bypass_document_validation`](../../docs/core_catalog/bindings/db.lm2#L3955)
- [`db\document\mongoc_bulk_operation_get_collection`](../../docs/core_catalog/bindings/db.lm2#L3960)
- [`db\document\mongoc_bulk_operation_get_comment`](../../docs/core_catalog/bindings/db.lm2#L3965)
- [`db\document\mongoc_bulk_operation_get_database`](../../docs/core_catalog/bindings/db.lm2#L3970)
- [`db\document\mongoc_bulk_operation_get_let`](../../docs/core_catalog/bindings/db.lm2#L3975)
- [`db\document\mongoc_bulk_operation_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L3980)
- [`db\document\mongoc_bulk_operation_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L3985)
- [`db\document\mongoc_bulk_operation_new`](../../docs/core_catalog/bindings/db.lm2#L931)
- [`db\document\mongoc_bulk_operation_set_bypass_document_validation`](../../docs/core_catalog/bindings/db.lm2#L1125)
- [`db\document\mongoc_bulk_operation_set_client`](../../docs/core_catalog/bindings/db.lm2#L3996)
- [`db\document\mongoc_bulk_operation_set_client_session`](../../docs/core_catalog/bindings/db.lm2#L4007)
- [`db\document\mongoc_bulk_operation_set_collection`](../../docs/core_catalog/bindings/db.lm2#L4018)
- [`db\document\mongoc_bulk_operation_set_comment`](../../docs/core_catalog/bindings/db.lm2#L4029)
- [`db\document\mongoc_bulk_operation_set_database`](../../docs/core_catalog/bindings/db.lm2#L4040)
- [`db\document\mongoc_bulk_operation_set_let`](../../docs/core_catalog/bindings/db.lm2#L4075)
- [`db\document\mongoc_bulk_operation_set_server_id`](../../docs/core_catalog/bindings/db.lm2#L3019)
- [`db\document\mongoc_bulk_operation_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L4156)
- [`db\document\mongoc_bulkwrite_check_acknowledged`](../../docs/core_catalog/bindings/db.lm2#L7591)
- [`db\document\mongoc_bulkwrite_destroy`](../../docs/core_catalog/bindings/db.lm2#L7411)
- [`db\document\mongoc_bulkwrite_new`](../../docs/core_catalog/bindings/db.lm2#L3254)
- [`db\document\mongoc_bulkwrite_serverid`](../../docs/core_catalog/bindings/db.lm2#L7596)
- [`db\document\mongoc_bulkwrite_set_client`](../../docs/core_catalog/bindings/db.lm2#L7538)
- [`db\document\mongoc_bulkwrite_set_session`](../../docs/core_catalog/bindings/db.lm2#L7767)
- [`db\document\mongoc_bulkwriteopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L7456)
- [`db\document\mongoc_bulkwriteopts_new`](../../docs/core_catalog/bindings/db.lm2#L3274)
- [`db\document\mongoc_bulkwriteopts_set_bypassdocumentvalidation`](../../docs/core_catalog/bindings/db.lm2#L1234)
- [`db\document\mongoc_bulkwriteopts_set_comment`](../../docs/core_catalog/bindings/db.lm2#L7580)
- [`db\document\mongoc_bulkwriteopts_set_extra`](../../docs/core_catalog/bindings/db.lm2#L7612)
- [`db\document\mongoc_bulkwriteopts_set_let`](../../docs/core_catalog/bindings/db.lm2#L7654)
- [`db\document\mongoc_bulkwriteopts_set_ordered`](../../docs/core_catalog/bindings/db.lm2#L1245)
- [`db\document\mongoc_bulkwriteopts_set_serverid`](../../docs/core_catalog/bindings/db.lm2#L3123)
- [`db\document\mongoc_bulkwriteopts_set_writeconcern`](../../docs/core_catalog/bindings/db.lm2#L7794)
- [`db\document\mongoc_client_bulkwrite_new`](../../docs/core_catalog/bindings/db.lm2#L7511)
- [`db\document\mongoc_collection_create_bulk_operation_with_opts`](../../docs/core_catalog/bindings/db.lm2#L4884)

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)
