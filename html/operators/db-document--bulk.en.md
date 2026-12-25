# Bulk updates

Bulk updates — the MongoDB C Driver library.

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db.document`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| MongoDB C Driver | [Help](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lm2) · [Example](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#example) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L922) | BSON document construction plus MongoDB client APIs. |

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

- [`db.document\mongoc_bulk_operation_insert`](../../docs/core_catalog/bindings/db.lm2#L3207)

  **Call shape [`mongoc_bulk_operation_insert`](../../docs/core_catalog/bindings/db.lm2#L3207):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_insert(input_bulk input_document)
  ```

  **C implementation:** [mongoc-bulk-operation.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-316)

  Source: [mongoc-bulk-operation.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-48) · [LMX adapter: db.lm2:3199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3199) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3199)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_42d5be3fd3c6bf32).

  <a id="reading-method-capi_42d5be3fd3c6bf32"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulk_operation_insert_with_opts`](../../docs/core_catalog/bindings/db.lm2#L3350)

  OUT

  **Call shape [`mongoc_bulk_operation_insert_with_opts`](../../docs/core_catalog/bindings/db.lm2#L3350):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_insert_with_opts(input_bulk input_document input_opts input_error)
  ```

  **C implementation:** [mongoc-bulk-operation.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-331)

  Source: [mongoc-bulk-operation.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-51) · [LMX adapter: db.lm2:3335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3335) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3335)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_da2432f8a5064318).

  <a id="reading-method-capi_da2432f8a5064318"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwrite_append_insertone`](../../docs/core_catalog/bindings/db.lm2#L3632)

  **Call shape [`mongoc_bulkwrite_append_insertone`](../../docs/core_catalog/bindings/db.lm2#L3632):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_append_insertone(input_self input_ns input_document input_opts input_error)
  ```

  **C implementation:** [mongoc-bulkwrite.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-247)

  Source: [mongoc-bulkwrite.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-137) · [LMX adapter: db.lm2:3617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3617) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:3617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3617)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7117f841b2b20a32).

  <a id="reading-method-capi_7117f841b2b20a32"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwrite_insertoneopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10702)

  **Call shape [`mongoc_bulkwrite_insertoneopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10702):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_insertoneopts_destroy(input_self)
  ```

  **C implementation:** [mongoc-bulkwrite.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-231)

  Source: [mongoc-bulkwrite.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-135) · [LMX adapter: db.lm2:10698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10698)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f5ef983af2926004).

  <a id="reading-method-capi_f5ef983af2926004"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwrite_insertoneopts_new`](../../docs/core_catalog/bindings/db.lm2#L8188)

  **Call shape [`mongoc_bulkwrite_insertoneopts_new`](../../docs/core_catalog/bindings/db.lm2#L8188):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_insertoneopts_new()
  ```

  **C implementation:** [mongoc-bulkwrite.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-225)

  Source: [mongoc-bulkwrite.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-133) · [LMX adapter: db.lm2:8183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8183)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_88b3d88b43f38841).

  <a id="reading-method-capi_88b3d88b43f38841"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwriteresult_insertedcount`](../../docs/core_catalog/bindings/db.lm2#L9424)

  **Call shape [`mongoc_bulkwriteresult_insertedcount`](../../docs/core_catalog/bindings/db.lm2#L9424):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteresult_insertedcount(input_self)
  ```

  <a id="worked-capi_5c72df15ab284453"></a>
  **LMX example · `mongoc_bulkwriteresult_insertedcount`**

  Compare the result of `mongoc_bulkwriteresult_insertedcount` with a reference value `expected` of the same type.

  ```lm2
  observed :int64_t db.document\mongo_c_driver\mongoc_bulkwriteresult_insertedcount(self)
  matches :int (observed = expected)
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [mongoc-bulkwrite.c:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-885)

  Source: [mongoc-bulkwrite.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-55) · [LMX adapter: db.lm2:9414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9414)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5c72df15ab284453).

  <a id="reading-method-capi_5c72df15ab284453"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwriteresult_insertresults`](../../docs/core_catalog/bindings/db.lm2#L9453)

  **Call shape [`mongoc_bulkwriteresult_insertresults`](../../docs/core_catalog/bindings/db.lm2#L9453):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteresult_insertresults(input_self)
  ```

  **C implementation:** [mongoc-bulkwrite.c:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-920)

  Source: [mongoc-bulkwrite.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-72) · [LMX adapter: db.lm2:9443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9443)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c8a16311bbddd278).

  <a id="reading-method-capi_c8a16311bbddd278"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

### Update and replacement models

| Arguments | Meaning and use |
| --- | --- |
| `self`, `bulk`, `collection` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error`, `reply` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opts`, `flags` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |
| `document`, `selector`, `update`, `sort`, `ns`, `filter`, `collation`, `hint` | The collection and BSON action: inserted document, selection filter, update or replacement. sort, hint and collation refine selection and comparison. |
| `upsert`, `_remove`, `_new`, `bypass`, `max_time_ms` | Batch/action behavior: ordering, upsert, removal, the returned document, validation bypass and result detail. |

- [`db.document\mongoc_bulk_operation_replace_one`](../../docs/core_catalog/bindings/db.lm2#L3308)

  **Call shape [`mongoc_bulk_operation_replace_one`](../../docs/core_catalog/bindings/db.lm2#L3308):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_replace_one(input_bulk input_selector input_document input_upsert)
  ```

  **C implementation:** [mongoc-bulk-operation.c:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-673)

  Source: [mongoc-bulk-operation.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-75) · [LMX adapter: db.lm2:3296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3296) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3296)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7cd7f0f769f8fa7d).

  <a id="reading-method-capi_7cd7f0f769f8fa7d"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulk_operation_replace_one_with_opts`](../../docs/core_catalog/bindings/db.lm2#L3261)

  OUT

  **Call shape [`mongoc_bulk_operation_replace_one_with_opts`](../../docs/core_catalog/bindings/db.lm2#L3261):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_replace_one_with_opts(input_bulk input_selector input_document input_opts input_error)
  ```

  **C implementation:** [mongoc-bulk-operation.c:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-627)

  Source: [mongoc-bulk-operation.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-81) · [LMX adapter: db.lm2:3244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3244) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3244)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d5219155d236cc9f).

  <a id="reading-method-capi_d5219155d236cc9f"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulk_operation_update`](../../docs/core_catalog/bindings/db.lm2#L3319)

  **Call shape [`mongoc_bulk_operation_update`](../../docs/core_catalog/bindings/db.lm2#L3319):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_update(input_bulk input_selector input_document input_upsert)
  ```

  **C implementation:** [mongoc-bulk-operation.c:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-570)

  Source: [mongoc-bulk-operation.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-88) · [LMX adapter: db.lm2:3296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3296) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3296)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e43cb420b8f50afa).

  <a id="reading-method-capi_e43cb420b8f50afa"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulk_operation_update_many_with_opts`](../../docs/core_catalog/bindings/db.lm2#L3276)

  OUT

  **Call shape [`mongoc_bulk_operation_update_many_with_opts`](../../docs/core_catalog/bindings/db.lm2#L3276):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_update_many_with_opts(input_bulk input_selector input_document input_opts input_error)
  ```

  **C implementation:** [mongoc-bulk-operation.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-537)

  Source: [mongoc-bulk-operation.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-94) · [LMX adapter: db.lm2:3244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3244) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3244)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c444ac463c20022f).

  <a id="reading-method-capi_c444ac463c20022f"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulk_operation_update_one`](../../docs/core_catalog/bindings/db.lm2#L3330)

  **Call shape [`mongoc_bulk_operation_update_one`](../../docs/core_catalog/bindings/db.lm2#L3330):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_update_one(input_bulk input_selector input_document input_upsert)
  ```

  **C implementation:** [mongoc-bulk-operation.c:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-598)

  Source: [mongoc-bulk-operation.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-101) · [LMX adapter: db.lm2:3296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3296) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3296)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2f9dd483254a0c0f).

  <a id="reading-method-capi_2f9dd483254a0c0f"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulk_operation_update_one_with_opts`](../../docs/core_catalog/bindings/db.lm2#L3291)

  OUT

  **Call shape [`mongoc_bulk_operation_update_one_with_opts`](../../docs/core_catalog/bindings/db.lm2#L3291):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_update_one_with_opts(input_bulk input_selector input_document input_opts input_error)
  ```

  **C implementation:** [mongoc-bulk-operation.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-504)

  Source: [mongoc-bulk-operation.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-107) · [LMX adapter: db.lm2:3244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3244) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3244)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5e79b322e8750dee).

  <a id="reading-method-capi_5e79b322e8750dee"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwrite_append_replaceone`](../../docs/core_catalog/bindings/db.lm2#L3570)

  **Call shape [`mongoc_bulkwrite_append_replaceone`](../../docs/core_catalog/bindings/db.lm2#L3570):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_append_replaceone(input_self input_ns input_filter input_replacement input_opts input_error)
  ```

  **C implementation:** [mongoc-bulkwrite.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-544)

  Source: [mongoc-bulkwrite.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-201) · [LMX adapter: db.lm2:3553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3553) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:3553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3553)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_397cefc82eb90be5).

  <a id="reading-method-capi_397cefc82eb90be5"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwrite_append_updatemany`](../../docs/core_catalog/bindings/db.lm2#L3612)

  **Call shape [`mongoc_bulkwrite_append_updatemany`](../../docs/core_catalog/bindings/db.lm2#L3612):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_append_updatemany(input_self input_ns input_filter input_update input_opts input_error)
  ```

  **C implementation:** [mongoc-bulkwrite.c:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-651)

  Source: [mongoc-bulkwrite.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-180) · [LMX adapter: db.lm2:3595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3595) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:3595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3595)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_19d256f3583b2a3b).

  <a id="reading-method-capi_19d256f3583b2a3b"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwrite_append_updateone`](../../docs/core_catalog/bindings/db.lm2#L3654)

  **Call shape [`mongoc_bulkwrite_append_updateone`](../../docs/core_catalog/bindings/db.lm2#L3654):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_append_updateone(input_self input_ns input_filter input_update input_opts input_error)
  ```

  **C implementation:** [mongoc-bulkwrite.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-404)

  Source: [mongoc-bulkwrite.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-159) · [LMX adapter: db.lm2:3637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3637) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:3637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3637)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2888158c9f8b17da).

  <a id="reading-method-capi_2888158c9f8b17da"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwrite_replaceoneopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10711)

  **Call shape [`mongoc_bulkwrite_replaceoneopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10711):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_replaceoneopts_destroy(input_self)
  ```

  **C implementation:** [mongoc-bulkwrite.c:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-506)

  Source: [mongoc-bulkwrite.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-199) · [LMX adapter: db.lm2:10707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10707)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_40b6e77a5a8a49ad).

  <a id="reading-method-capi_40b6e77a5a8a49ad"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwrite_replaceoneopts_new`](../../docs/core_catalog/bindings/db.lm2#L8196)

  **Call shape [`mongoc_bulkwrite_replaceoneopts_new`](../../docs/core_catalog/bindings/db.lm2#L8196):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_replaceoneopts_new()
  ```

  **C implementation:** [mongoc-bulkwrite.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-474)

  Source: [mongoc-bulkwrite.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-189) · [LMX adapter: db.lm2:8191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8191)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_346f90ad5b8ac457).

  <a id="reading-method-capi_346f90ad5b8ac457"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwrite_replaceoneopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L3505)

  **Call shape [`mongoc_bulkwrite_replaceoneopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L3505):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_replaceoneopts_set_collation(input_self input_collation)
  ```

  **C implementation:** [mongoc-bulkwrite.c:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-479)

  Source: [mongoc-bulkwrite.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-191) · [LMX adapter: db.lm2:3498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3498) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:3498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3498)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2ba7e46e918e8ce5).

  <a id="reading-method-capi_2ba7e46e918e8ce5"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwrite_replaceoneopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L3528)

  **Call shape [`mongoc_bulkwrite_replaceoneopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L3528):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_replaceoneopts_set_hint(input_self input_hint)
  ```

  **C implementation:** [mongoc-bulkwrite.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-486)

  Source: [mongoc-bulkwrite.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-193) · [LMX adapter: db.lm2:3521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3521) · [bson-types.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-263) · [LMX adapter: db.lm2:3521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3521)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4a004eec19b4c76a).

  <a id="reading-method-capi_4a004eec19b4c76a"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwrite_replaceoneopts_set_sort`](../../docs/core_catalog/bindings/db.lm2#L3516)

  **Call shape [`mongoc_bulkwrite_replaceoneopts_set_sort`](../../docs/core_catalog/bindings/db.lm2#L3516):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_replaceoneopts_set_sort(input_self input_sort)
  ```

  **C implementation:** [mongoc-bulkwrite.c:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-499)

  Source: [mongoc-bulkwrite.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-197) · [LMX adapter: db.lm2:3509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3509) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:3509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3509)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2bc40077bc854df1).

  <a id="reading-method-capi_2bc40077bc854df1"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwrite_replaceoneopts_set_upsert`](../../docs/core_catalog/bindings/db.lm2#L3493)

  **Call shape [`mongoc_bulkwrite_replaceoneopts_set_upsert`](../../docs/core_catalog/bindings/db.lm2#L3493):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_replaceoneopts_set_upsert(input_self input_upsert)
  ```

  **C implementation:** [mongoc-bulkwrite.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-493)

  Source: [mongoc-bulkwrite.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-195) · [LMX adapter: db.lm2:3487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3487)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_445dd06d20a9ca4b).

  <a id="reading-method-capi_445dd06d20a9ca4b"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwrite_updatemanyopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10729)

  **Call shape [`mongoc_bulkwrite_updatemanyopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10729):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_updatemanyopts_destroy(input_self)
  ```

  **C implementation:** [mongoc-bulkwrite.c:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-639)

  Source: [mongoc-bulkwrite.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-178) · [LMX adapter: db.lm2:10725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10725)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_77f09d182d5460ef).

  <a id="reading-method-capi_77f09d182d5460ef"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwrite_updatemanyopts_new`](../../docs/core_catalog/bindings/db.lm2#L8212)

  **Call shape [`mongoc_bulkwrite_updatemanyopts_new`](../../docs/core_catalog/bindings/db.lm2#L8212):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_updatemanyopts_new()
  ```

  **C implementation:** [mongoc-bulkwrite.c:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-607)

  Source: [mongoc-bulkwrite.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-168) · [LMX adapter: db.lm2:8207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8207)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6fb9314c256dbd2f).

  <a id="reading-method-capi_6fb9314c256dbd2f"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwrite_updatemanyopts_set_arrayfilters`](../../docs/core_catalog/bindings/db.lm2#L3738)

  **Call shape [`mongoc_bulkwrite_updatemanyopts_set_arrayfilters`](../../docs/core_catalog/bindings/db.lm2#L3738):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_updatemanyopts_set_arrayfilters(input_self input_arrayfilters)
  ```

  **C implementation:** [mongoc-bulkwrite.c:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-612)

  Source: [mongoc-bulkwrite.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-170) · [LMX adapter: db.lm2:3731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3731) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:3731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3731)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b026df6d255f75fc).

  <a id="reading-method-capi_b026df6d255f75fc"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwrite_updatemanyopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L3749)

  **Call shape [`mongoc_bulkwrite_updatemanyopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L3749):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_updatemanyopts_set_collation(input_self input_collation)
  ```

  **C implementation:** [mongoc-bulkwrite.c:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-619)

  Source: [mongoc-bulkwrite.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-172) · [LMX adapter: db.lm2:3742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3742) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:3742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3742)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c0a07592b8b779c0).

  <a id="reading-method-capi_c0a07592b8b779c0"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwrite_updatemanyopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L3761)

  **Call shape [`mongoc_bulkwrite_updatemanyopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L3761):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_updatemanyopts_set_hint(input_self input_hint)
  ```

  **C implementation:** [mongoc-bulkwrite.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-626)

  Source: [mongoc-bulkwrite.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-174) · [LMX adapter: db.lm2:3754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3754) · [bson-types.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-263) · [LMX adapter: db.lm2:3754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3754)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_506389e138accd2b).

  <a id="reading-method-capi_506389e138accd2b"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwrite_updatemanyopts_set_upsert`](../../docs/core_catalog/bindings/db.lm2#L3726)

  **Call shape [`mongoc_bulkwrite_updatemanyopts_set_upsert`](../../docs/core_catalog/bindings/db.lm2#L3726):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_updatemanyopts_set_upsert(input_self input_upsert)
  ```

  **C implementation:** [mongoc-bulkwrite.c:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-633)

  Source: [mongoc-bulkwrite.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-176) · [LMX adapter: db.lm2:3720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3720)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_323e3c40d8794ae4).

  <a id="reading-method-capi_323e3c40d8794ae4"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwrite_updateoneopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10738)

  **Call shape [`mongoc_bulkwrite_updateoneopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10738):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_updateoneopts_destroy(input_self)
  ```

  **C implementation:** [mongoc-bulkwrite.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-391)

  Source: [mongoc-bulkwrite.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-157) · [LMX adapter: db.lm2:10734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10734)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2fac7edf8785682a).

  <a id="reading-method-capi_2fac7edf8785682a"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwrite_updateoneopts_new`](../../docs/core_catalog/bindings/db.lm2#L8220)

  **Call shape [`mongoc_bulkwrite_updateoneopts_new`](../../docs/core_catalog/bindings/db.lm2#L8220):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_updateoneopts_new()
  ```

  **C implementation:** [mongoc-bulkwrite.c:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-352)

  Source: [mongoc-bulkwrite.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-145) · [LMX adapter: db.lm2:8215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8215)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_82f7ddec09ed9d32).

  <a id="reading-method-capi_82f7ddec09ed9d32"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwrite_updateoneopts_set_arrayfilters`](../../docs/core_catalog/bindings/db.lm2#L3784)

  **Call shape [`mongoc_bulkwrite_updateoneopts_set_arrayfilters`](../../docs/core_catalog/bindings/db.lm2#L3784):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_updateoneopts_set_arrayfilters(input_self input_arrayfilters)
  ```

  **C implementation:** [mongoc-bulkwrite.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-357)

  Source: [mongoc-bulkwrite.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-147) · [LMX adapter: db.lm2:3777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3777) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:3777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3777)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d1f2b9a88b11a86a).

  <a id="reading-method-capi_d1f2b9a88b11a86a"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwrite_updateoneopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L3795)

  **Call shape [`mongoc_bulkwrite_updateoneopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L3795):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_updateoneopts_set_collation(input_self input_collation)
  ```

  **C implementation:** [mongoc-bulkwrite.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-364)

  Source: [mongoc-bulkwrite.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-149) · [LMX adapter: db.lm2:3788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3788) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:3788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3788)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_782fd16bca5eecea).

  <a id="reading-method-capi_782fd16bca5eecea"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwrite_updateoneopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L3818)

  **Call shape [`mongoc_bulkwrite_updateoneopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L3818):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_updateoneopts_set_hint(input_self input_hint)
  ```

  **C implementation:** [mongoc-bulkwrite.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-371)

  Source: [mongoc-bulkwrite.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-151) · [LMX adapter: db.lm2:3811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3811) · [bson-types.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-263) · [LMX adapter: db.lm2:3811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3811)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cfc5a6cf29de938c).

  <a id="reading-method-capi_cfc5a6cf29de938c"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwrite_updateoneopts_set_sort`](../../docs/core_catalog/bindings/db.lm2#L3806)

  **Call shape [`mongoc_bulkwrite_updateoneopts_set_sort`](../../docs/core_catalog/bindings/db.lm2#L3806):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_updateoneopts_set_sort(input_self input_sort)
  ```

  **C implementation:** [mongoc-bulkwrite.c:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-384)

  Source: [mongoc-bulkwrite.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-155) · [LMX adapter: db.lm2:3799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3799) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:3799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3799)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_71cb6977ded61187).

  <a id="reading-method-capi_71cb6977ded61187"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwrite_updateoneopts_set_upsert`](../../docs/core_catalog/bindings/db.lm2#L3772)

  **Call shape [`mongoc_bulkwrite_updateoneopts_set_upsert`](../../docs/core_catalog/bindings/db.lm2#L3772):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_updateoneopts_set_upsert(input_self input_upsert)
  ```

  **C implementation:** [mongoc-bulkwrite.c:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-378)

  Source: [mongoc-bulkwrite.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-153) · [LMX adapter: db.lm2:3766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3766)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6f63d20beb712d0e).

  <a id="reading-method-capi_6f63d20beb712d0e"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwriteresult_updateresults`](../../docs/core_catalog/bindings/db.lm2#L9458)

  **Call shape [`mongoc_bulkwriteresult_updateresults`](../../docs/core_catalog/bindings/db.lm2#L9458):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteresult_updateresults(input_self)
  ```

  **C implementation:** [mongoc-bulkwrite.c:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-930)

  Source: [mongoc-bulkwrite.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-81) · [LMX adapter: db.lm2:9443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9443)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f9175ffa1b817a75).

  <a id="reading-method-capi_f9175ffa1b817a75"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_collection_find_and_modify`](../../docs/core_catalog/bindings/db.lm2#L5741)

  --------------------------------------------------------------------------

  **Result:** true on success; false on failure.

  Side effects:
  reply is initialized.
  error is set if false is returned.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_collection_find_and_modify`](../../docs/core_catalog/bindings/db.lm2#L5741):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_find_and_modify(input_collection input_query input_sort input_update input_fields input__remove input_upsert input__new input_reply input_error)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_collection_find_and_modify --

  Find a document in @collection matching @query and update it with
  the update document @update.

  If @reply is not NULL, then the result document will be placed
  in reply and should be released with bson_destroy().

  If @remove is true, then the matching documents will be removed.

  If @fields is not NULL, it will be used to select the desired
  resulting fields.

  If @_new is true, then the new version of the document is returned
  instead of the old document.

  See for more information:
  https://www.mongodb.com/docs/manual/reference/command/findAndModify/

  </details>

  **C implementation:** [mongoc-collection.c:2483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-2483)

  Source: [mongoc-collection.c:2450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-2450) · [mongoc-collection.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-217) · [LMX adapter: db.lm2:5713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5713)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_38d7405684fe9bfe).

  <a id="reading-method-capi_38d7405684fe9bfe"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_collection_find_and_modify_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5811)

  --------------------------------------------------------------------------

  **Result:** true on success; false on failure.

  Side effects:
  reply is initialized.
  error is set if false is returned.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_collection_find_and_modify_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5811):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_find_and_modify_with_opts(input_collection input_query input_opts input_reply input_error)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_collection_find_and_modify_with_opts --

  Find a document in @collection matching @query, applying @opts.

  If @reply is not NULL, then the result document will be placed
  in reply and should be released with bson_destroy().

  See for more information:
  https://www.mongodb.com/docs/manual/reference/command/findAndModify/

  </details>

  **C implementation:** [mongoc-collection.c:2250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-2250)

  Source: [mongoc-collection.c:2227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-2227) · [mongoc-collection.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-210) · [LMX adapter: db.lm2:5790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5790)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_075641fae5b13893).

  <a id="reading-method-capi_075641fae5b13893"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_find_and_modify_opts_append`](../../docs/core_catalog/bindings/db.lm2#L6494)

  **Call shape [`mongoc_find_and_modify_opts_append`](../../docs/core_catalog/bindings/db.lm2#L6494):**

  ```lm2
  db.document\mongo_c_driver\mongoc_find_and_modify_opts_append(input_opts input_extra)
  ```

  **C implementation:** [mongoc-find-and-modify.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=en#line-180)

  Source: [mongoc-find-and-modify.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=en#line-77) · [LMX adapter: db.lm2:6486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6486) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:6486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6486)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9a022751c5676502).

  <a id="reading-method-capi_9a022751c5676502"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_find_and_modify_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L11086)

  mongoc_find_and_modify_opts_destroy:

  **Call shape [`mongoc_find_and_modify_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L11086):**

  ```lm2
  db.document\mongo_c_driver\mongoc_find_and_modify_opts_destroy(input_opts)
  ```

  **C implementation:** [mongoc-find-and-modify.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=en#line-207)

  Source: [mongoc-find-and-modify.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=en#line-200) · [mongoc-find-and-modify.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=en#line-83) · [LMX adapter: db.lm2:11080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11080)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3dcb365069e0b5c5).

  <a id="reading-method-capi_3dcb365069e0b5c5"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_find_and_modify_opts_get_bypass_document_validation`](../../docs/core_catalog/bindings/db.lm2#L9763)

  **Call shape [`mongoc_find_and_modify_opts_get_bypass_document_validation`](../../docs/core_catalog/bindings/db.lm2#L9763):**

  ```lm2
  db.document\mongo_c_driver\mongoc_find_and_modify_opts_get_bypass_document_validation(input_opts)
  ```

  <a id="worked-capi_41f4748c2c9bcd1e"></a>
  **LMX example · `mongoc_find_and_modify_opts_get_bypass_document_validation`**

  Record the answer from `mongoc_find_and_modify_opts_get_bypass_document_validation` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool db.document\mongo_c_driver\mongoc_find_and_modify_opts_get_bypass_document_validation(opts)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [mongoc-find-and-modify.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=en#line-155)

  Source: [mongoc-find-and-modify.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=en#line-68) · [LMX adapter: db.lm2:9757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9757)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_41f4748c2c9bcd1e).

  <a id="reading-method-capi_41f4748c2c9bcd1e"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_find_and_modify_opts_get_extra`](../../docs/core_catalog/bindings/db.lm2#L1872)

  **Call shape [`mongoc_find_and_modify_opts_get_extra`](../../docs/core_catalog/bindings/db.lm2#L1872):**

  ```lm2
  db.document\mongo_c_driver\mongoc_find_and_modify_opts_get_extra(input_opts input_extra)
  ```

  **C implementation:** [mongoc-find-and-modify.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=en#line-192)

  Source: [mongoc-find-and-modify.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=en#line-80) · [LMX adapter: db.lm2:1864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1864) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:1864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1864)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_30e035edfa77f235).

  <a id="reading-method-capi_30e035edfa77f235"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_find_and_modify_opts_get_fields`](../../docs/core_catalog/bindings/db.lm2#L1884)

  **Call shape [`mongoc_find_and_modify_opts_get_fields`](../../docs/core_catalog/bindings/db.lm2#L1884):**

  ```lm2
  db.document\mongo_c_driver\mongoc_find_and_modify_opts_get_fields(input_opts input_fields)
  ```

  **C implementation:** [mongoc-find-and-modify.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=en#line-116)

  Source: [mongoc-find-and-modify.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=en#line-56) · [LMX adapter: db.lm2:1876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1876) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:1876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1876)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_afedc3e552490c87).

  <a id="reading-method-capi_afedc3e552490c87"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_find_and_modify_opts_get_flags`](../../docs/core_catalog/bindings/db.lm2#L9753)

  **Call shape [`mongoc_find_and_modify_opts_get_flags`](../../docs/core_catalog/bindings/db.lm2#L9753):**

  ```lm2
  db.document\mongo_c_driver\mongoc_find_and_modify_opts_get_flags(input_opts)
  ```

  **C implementation:** [mongoc-find-and-modify.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=en#line-138)

  Source: [mongoc-find-and-modify.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=en#line-62) · [LMX adapter: db.lm2:9747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9747)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0649777131480965).

  <a id="reading-method-capi_0649777131480965"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_find_and_modify_opts_get_max_time_ms`](../../docs/core_catalog/bindings/db.lm2#L9773)

  **Call shape [`mongoc_find_and_modify_opts_get_max_time_ms`](../../docs/core_catalog/bindings/db.lm2#L9773):**

  ```lm2
  db.document\mongo_c_driver\mongoc_find_and_modify_opts_get_max_time_ms(input_opts)
  ```

  **C implementation:** [mongoc-find-and-modify.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=en#line-172)

  Source: [mongoc-find-and-modify.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=en#line-74) · [LMX adapter: db.lm2:9767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9767)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c639d1d562114516).

  <a id="reading-method-capi_c639d1d562114516"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_find_and_modify_opts_get_sort`](../../docs/core_catalog/bindings/db.lm2#L1896)

  **Call shape [`mongoc_find_and_modify_opts_get_sort`](../../docs/core_catalog/bindings/db.lm2#L1896):**

  ```lm2
  db.document\mongo_c_driver\mongoc_find_and_modify_opts_get_sort(input_opts input_sort)
  ```

  **C implementation:** [mongoc-find-and-modify.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=en#line-62)

  Source: [mongoc-find-and-modify.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=en#line-44) · [LMX adapter: db.lm2:1888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1888) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:1888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1888)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d6ded007c09eee16).

  <a id="reading-method-capi_d6ded007c09eee16"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_find_and_modify_opts_get_update`](../../docs/core_catalog/bindings/db.lm2#L1908)

  **Call shape [`mongoc_find_and_modify_opts_get_update`](../../docs/core_catalog/bindings/db.lm2#L1908):**

  ```lm2
  db.document\mongo_c_driver\mongoc_find_and_modify_opts_get_update(input_opts input_update)
  ```

  **C implementation:** [mongoc-find-and-modify.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=en#line-89)

  Source: [mongoc-find-and-modify.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=en#line-50) · [LMX adapter: db.lm2:1900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1900) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:1900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1900)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_166b5219aa59e680).

  <a id="reading-method-capi_166b5219aa59e680"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_find_and_modify_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8314)

  mongoc_find_and_modify_new:

  **Result:** A newly allocated mongoc_find_and_modify_t. This should be freed
  with mongoc_find_and_modify_destroy().

  **Call shape [`mongoc_find_and_modify_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8314):**

  ```lm2
  db.document\mongo_c_driver\mongoc_find_and_modify_opts_new()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create a new mongoc_find_and_modify_t.

  </details>

  **C implementation:** [mongoc-find-and-modify.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=en#line-36)

  Source: [mongoc-find-and-modify.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=en#line-27) · [mongoc-find-and-modify.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=en#line-38) · [LMX adapter: db.lm2:8307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8307)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_82c3f46460bc4790).

  <a id="reading-method-capi_82c3f46460bc4790"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_find_and_modify_opts_set_bypass_document_validation`](../../docs/core_catalog/bindings/db.lm2#L6481)

  **Call shape [`mongoc_find_and_modify_opts_set_bypass_document_validation`](../../docs/core_catalog/bindings/db.lm2#L6481):**

  ```lm2
  db.document\mongo_c_driver\mongoc_find_and_modify_opts_set_bypass_document_validation(input_opts input_bypass)
  ```

  **C implementation:** [mongoc-find-and-modify.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=en#line-146)

  Source: [mongoc-find-and-modify.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=en#line-65) · [LMX adapter: db.lm2:6474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6474)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5e201539107b2f74).

  <a id="reading-method-capi_5e201539107b2f74"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_find_and_modify_opts_set_fields`](../../docs/core_catalog/bindings/db.lm2#L6506)

  **Call shape [`mongoc_find_and_modify_opts_set_fields`](../../docs/core_catalog/bindings/db.lm2#L6506):**

  ```lm2
  db.document\mongo_c_driver\mongoc_find_and_modify_opts_set_fields(input_opts input_fields)
  ```

  **C implementation:** [mongoc-find-and-modify.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=en#line-102)

  Source: [mongoc-find-and-modify.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=en#line-53) · [LMX adapter: db.lm2:6498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6498) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:6498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6498)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c8929ada27ce9272).

  <a id="reading-method-capi_c8929ada27ce9272"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_find_and_modify_opts_set_flags`](../../docs/core_catalog/bindings/db.lm2#L6469)

  **Call shape [`mongoc_find_and_modify_opts_set_flags`](../../docs/core_catalog/bindings/db.lm2#L6469):**

  ```lm2
  db.document\mongo_c_driver\mongoc_find_and_modify_opts_set_flags(input_opts input_flags)
  ```

  **C implementation:** [mongoc-find-and-modify.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=en#line-129)

  Source: [mongoc-find-and-modify.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=en#line-59) · [LMX adapter: db.lm2:6461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6461)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d4f5eadf6dfc8286).

  <a id="reading-method-capi_d4f5eadf6dfc8286"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_find_and_modify_opts_set_max_time_ms`](../../docs/core_catalog/bindings/db.lm2#L6543)

  **Call shape [`mongoc_find_and_modify_opts_set_max_time_ms`](../../docs/core_catalog/bindings/db.lm2#L6543):**

  ```lm2
  db.document\mongo_c_driver\mongoc_find_and_modify_opts_set_max_time_ms(input_opts input_max_time_ms)
  ```

  **C implementation:** [mongoc-find-and-modify.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=en#line-163)

  Source: [mongoc-find-and-modify.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=en#line-71) · [LMX adapter: db.lm2:6535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6535)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_15dffffe6b1dd79c).

  <a id="reading-method-capi_15dffffe6b1dd79c"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_find_and_modify_opts_set_sort`](../../docs/core_catalog/bindings/db.lm2#L6518)

  **Call shape [`mongoc_find_and_modify_opts_set_sort`](../../docs/core_catalog/bindings/db.lm2#L6518):**

  ```lm2
  db.document\mongo_c_driver\mongoc_find_and_modify_opts_set_sort(input_opts input_sort)
  ```

  **C implementation:** [mongoc-find-and-modify.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=en#line-48)

  Source: [mongoc-find-and-modify.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=en#line-41) · [LMX adapter: db.lm2:6510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6510) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:6510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6510)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c3412bf0f403ff93).

  <a id="reading-method-capi_c3412bf0f403ff93"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_find_and_modify_opts_set_update`](../../docs/core_catalog/bindings/db.lm2#L6530)

  **Call shape [`mongoc_find_and_modify_opts_set_update`](../../docs/core_catalog/bindings/db.lm2#L6530):**

  ```lm2
  db.document\mongo_c_driver\mongoc_find_and_modify_opts_set_update(input_opts input_update)
  ```

  **C implementation:** [mongoc-find-and-modify.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=en#line-75)

  Source: [mongoc-find-and-modify.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=en#line-47) · [LMX adapter: db.lm2:6522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6522) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:6522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6522)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_83c761bd43cb8519).

  <a id="reading-method-capi_83c761bd43cb8519"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

### Delete models

| Arguments | Meaning and use |
| --- | --- |
| `self`, `bulk` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opts` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |
| `selector`, `ns`, `filter`, `collation`, `hint` | The collection and BSON action: inserted document, selection filter, update or replacement. sort, hint and collation refine selection and comparison. |

- [`db.document\mongoc_bulk_operation_remove`](../../docs/core_catalog/bindings/db.lm2#L3231)

  **Call shape [`mongoc_bulk_operation_remove`](../../docs/core_catalog/bindings/db.lm2#L3231):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_remove(input_bulk input_selector)
  ```

  **C implementation:** [mongoc-bulk-operation.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-273)

  Source: [mongoc-bulk-operation.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-57) · [LMX adapter: db.lm2:3223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3223) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3223)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ad891d1f8e66d05b).

  <a id="reading-method-capi_ad891d1f8e66d05b"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulk_operation_remove_many_with_opts`](../../docs/core_catalog/bindings/db.lm2#L3369)

  OUT

  **Call shape [`mongoc_bulk_operation_remove_many_with_opts`](../../docs/core_catalog/bindings/db.lm2#L3369):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_remove_many_with_opts(input_bulk input_selector input_opts input_error)
  ```

  **C implementation:** [mongoc-bulk-operation.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-248)

  Source: [mongoc-bulk-operation.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-60) · [LMX adapter: db.lm2:3354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3354) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3354)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_61508e80e0ea46d6).

  <a id="reading-method-capi_61508e80e0ea46d6"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulk_operation_remove_one`](../../docs/core_catalog/bindings/db.lm2#L3239)

  **Call shape [`mongoc_bulk_operation_remove_one`](../../docs/core_catalog/bindings/db.lm2#L3239):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_remove_one(input_bulk input_selector)
  ```

  **C implementation:** [mongoc-bulk-operation.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-295)

  Source: [mongoc-bulk-operation.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-66) · [LMX adapter: db.lm2:3223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3223) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3223)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e376d300e178e633).

  <a id="reading-method-capi_e376d300e178e633"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulk_operation_remove_one_with_opts`](../../docs/core_catalog/bindings/db.lm2#L3382)

  OUT

  **Call shape [`mongoc_bulk_operation_remove_one_with_opts`](../../docs/core_catalog/bindings/db.lm2#L3382):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_remove_one_with_opts(input_bulk input_selector input_opts input_error)
  ```

  **C implementation:** [mongoc-bulk-operation.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-223)

  Source: [mongoc-bulk-operation.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-69) · [LMX adapter: db.lm2:3354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3354) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3354)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_308f3a1d8c532f0e).

  <a id="reading-method-capi_308f3a1d8c532f0e"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwrite_append_deletemany`](../../docs/core_catalog/bindings/db.lm2#L3548)

  **Call shape [`mongoc_bulkwrite_append_deletemany`](../../docs/core_catalog/bindings/db.lm2#L3548):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_append_deletemany(input_self input_ns input_filter input_opts input_error)
  ```

  **C implementation:** [mongoc-bulkwrite.c:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-821)

  Source: [mongoc-bulkwrite.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-234) · [LMX adapter: db.lm2:3533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3533) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:3533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3533)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_72b69681952fda07).

  <a id="reading-method-capi_72b69681952fda07"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwrite_append_deleteone`](../../docs/core_catalog/bindings/db.lm2#L3590)

  **Call shape [`mongoc_bulkwrite_append_deleteone`](../../docs/core_catalog/bindings/db.lm2#L3590):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_append_deleteone(input_self input_ns input_filter input_opts input_error)
  ```

  **C implementation:** [mongoc-bulkwrite.c:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-747)

  Source: [mongoc-bulkwrite.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-218) · [LMX adapter: db.lm2:3575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3575) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:3575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3575)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8e4476f9bf5bf273).

  <a id="reading-method-capi_8e4476f9bf5bf273"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwrite_deletemanyopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10684)

  **Call shape [`mongoc_bulkwrite_deletemanyopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10684):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_deletemanyopts_destroy(input_self)
  ```

  **C implementation:** [mongoc-bulkwrite.c:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-810)

  Source: [mongoc-bulkwrite.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-232) · [LMX adapter: db.lm2:10680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10680)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_565e835c545dde8f).

  <a id="reading-method-capi_565e835c545dde8f"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwrite_deletemanyopts_new`](../../docs/core_catalog/bindings/db.lm2#L8172)

  **Call shape [`mongoc_bulkwrite_deletemanyopts_new`](../../docs/core_catalog/bindings/db.lm2#L8172):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_deletemanyopts_new()
  ```

  **C implementation:** [mongoc-bulkwrite.c:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-793)

  Source: [mongoc-bulkwrite.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-226) · [LMX adapter: db.lm2:8167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8167)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3fbd83a16d3fb9b7).

  <a id="reading-method-capi_3fbd83a16d3fb9b7"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwrite_deletemanyopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L3446)

  **Call shape [`mongoc_bulkwrite_deletemanyopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L3446):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_deletemanyopts_set_collation(input_self input_collation)
  ```

  **C implementation:** [mongoc-bulkwrite.c:798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-798)

  Source: [mongoc-bulkwrite.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-228) · [LMX adapter: db.lm2:3439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3439) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:3439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3439)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8265f9c4797fd23c).

  <a id="reading-method-capi_8265f9c4797fd23c"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwrite_deletemanyopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L3458)

  **Call shape [`mongoc_bulkwrite_deletemanyopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L3458):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_deletemanyopts_set_hint(input_self input_hint)
  ```

  **C implementation:** [mongoc-bulkwrite.c:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-804)

  Source: [mongoc-bulkwrite.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-230) · [LMX adapter: db.lm2:3451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3451) · [bson-types.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-263) · [LMX adapter: db.lm2:3451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3451)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_de0a59be40b05f29).

  <a id="reading-method-capi_de0a59be40b05f29"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwrite_deleteoneopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10693)

  **Call shape [`mongoc_bulkwrite_deleteoneopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10693):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_deleteoneopts_destroy(input_self)
  ```

  **C implementation:** [mongoc-bulkwrite.c:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-736)

  Source: [mongoc-bulkwrite.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-216) · [LMX adapter: db.lm2:10689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10689)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f8ea920ff62bf76c).

  <a id="reading-method-capi_f8ea920ff62bf76c"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwrite_deleteoneopts_new`](../../docs/core_catalog/bindings/db.lm2#L8180)

  **Call shape [`mongoc_bulkwrite_deleteoneopts_new`](../../docs/core_catalog/bindings/db.lm2#L8180):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_deleteoneopts_new()
  ```

  **C implementation:** [mongoc-bulkwrite.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-717)

  Source: [mongoc-bulkwrite.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-210) · [LMX adapter: db.lm2:8175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8175)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_058327d0a3cfa326).

  <a id="reading-method-capi_058327d0a3cfa326"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwrite_deleteoneopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L3470)

  **Call shape [`mongoc_bulkwrite_deleteoneopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L3470):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_deleteoneopts_set_collation(input_self input_collation)
  ```

  **C implementation:** [mongoc-bulkwrite.c:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-722)

  Source: [mongoc-bulkwrite.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-212) · [LMX adapter: db.lm2:3463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3463) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:3463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3463)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_29ac7d574938a48f).

  <a id="reading-method-capi_29ac7d574938a48f"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwrite_deleteoneopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L3482)

  **Call shape [`mongoc_bulkwrite_deleteoneopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L3482):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_deleteoneopts_set_hint(input_self input_hint)
  ```

  **C implementation:** [mongoc-bulkwrite.c:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-729)

  Source: [mongoc-bulkwrite.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-214) · [LMX adapter: db.lm2:3475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3475) · [bson-types.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-263) · [LMX adapter: db.lm2:3475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3475)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b8bcd4e055b75185).

  <a id="reading-method-capi_b8bcd4e055b75185"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwriteresult_deletedcount`](../../docs/core_catalog/bindings/db.lm2#L9419)

  **Call shape [`mongoc_bulkwriteresult_deletedcount`](../../docs/core_catalog/bindings/db.lm2#L9419):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteresult_deletedcount(input_self)
  ```

  <a id="worked-capi_5490c4ede216fd07"></a>
  **LMX example · `mongoc_bulkwriteresult_deletedcount`**

  Compare the result of `mongoc_bulkwriteresult_deletedcount` with a reference value `expected` of the same type.

  ```lm2
  observed :int64_t db.document\mongo_c_driver\mongoc_bulkwriteresult_deletedcount(self)
  matches :int (observed = expected)
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [mongoc-bulkwrite.c:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-913)

  Source: [mongoc-bulkwrite.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-63) · [LMX adapter: db.lm2:9414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9414)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5490c4ede216fd07).

  <a id="reading-method-capi_5490c4ede216fd07"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwriteresult_deleteresults`](../../docs/core_catalog/bindings/db.lm2#L9448)

  **Call shape [`mongoc_bulkwriteresult_deleteresults`](../../docs/core_catalog/bindings/db.lm2#L9448):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteresult_deleteresults(input_self)
  ```

  **C implementation:** [mongoc-bulkwrite.c:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-940)

  Source: [mongoc-bulkwrite.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-90) · [LMX adapter: db.lm2:9443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9443)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bddc36853155a728).

  <a id="reading-method-capi_bddc36853155a728"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

### Batch execution and results

| Arguments | Meaning and use |
| --- | --- |
| `self`, `bulk` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error`, `reply` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opts` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |
| `verboseresults` | Batch/action behavior: ordering, upsert, removal, the returned document, validation bypass and result detail. |

- [`db.document\mongoc_bulk_operation_execute`](../../docs/core_catalog/bindings/db.lm2#L3194)

  **Call shape [`mongoc_bulk_operation_execute`](../../docs/core_catalog/bindings/db.lm2#L3194):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_execute(input_bulk input_reply input_error)
  ```

  **C implementation:** [mongoc-bulk-operation.c:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-695)

  Source: [mongoc-bulk-operation.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-45) · [LMX adapter: db.lm2:3182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3182) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3182)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_42052e0dea09dd97).

  <a id="reading-method-capi_42052e0dea09dd97"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwrite_execute`](../../docs/core_catalog/bindings/db.lm2#L3691)

  **Call shape [`mongoc_bulkwrite_execute`](../../docs/core_catalog/bindings/db.lm2#L3691):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_execute(input_self input_opts)
  ```

  **C implementation:** [mongoc-bulkwrite.c:1530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-1530)

  Source: [mongoc-bulkwrite.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-260) · [LMX adapter: db.lm2:3684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3684)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_66161338f535f519).

  <a id="reading-method-capi_66161338f535f519"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwriteexception_destroy`](../../docs/core_catalog/bindings/db.lm2#L10748)

  **Call shape [`mongoc_bulkwriteexception_destroy`](../../docs/core_catalog/bindings/db.lm2#L10748):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteexception_destroy(input_self)
  ```

  **C implementation:** [mongoc-bulkwrite.c:1089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-1089)

  Source: [mongoc-bulkwrite.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-125) · [LMX adapter: db.lm2:10743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10743)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e99d5229086df384).

  <a id="reading-method-capi_e99d5229086df384"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwriteopts_set_verboseresults`](../../docs/core_catalog/bindings/db.lm2#L3849)

  **Call shape [`mongoc_bulkwriteopts_set_verboseresults`](../../docs/core_catalog/bindings/db.lm2#L3849):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteopts_set_verboseresults(input_self input_verboseresults)
  ```

  **C implementation:** [mongoc-bulkwrite.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-105)

  Source: [mongoc-bulkwrite.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-41) · [LMX adapter: db.lm2:3843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3843)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_10a6d4f6a29f8950).

  <a id="reading-method-capi_10a6d4f6a29f8950"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwriteresult_destroy`](../../docs/core_catalog/bindings/db.lm2#L10766)

  **Call shape [`mongoc_bulkwriteresult_destroy`](../../docs/core_catalog/bindings/db.lm2#L10766):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteresult_destroy(input_self)
  ```

  **C implementation:** [mongoc-bulkwrite.c:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-957)

  Source: [mongoc-bulkwrite.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-97) · [LMX adapter: db.lm2:10762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10762)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9f55a5eafd991e4f).

  <a id="reading-method-capi_9f55a5eafd991e4f"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwriteresult_matchedcount`](../../docs/core_catalog/bindings/db.lm2#L9429)

  **Call shape [`mongoc_bulkwriteresult_matchedcount`](../../docs/core_catalog/bindings/db.lm2#L9429):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteresult_matchedcount(input_self)
  ```

  <a id="worked-capi_96872cdb91f2a04a"></a>
  **LMX example · `mongoc_bulkwriteresult_matchedcount`**

  Compare the result of `mongoc_bulkwriteresult_matchedcount` with a reference value `expected` of the same type.

  ```lm2
  observed :int64_t db.document\mongo_c_driver\mongoc_bulkwriteresult_matchedcount(self)
  matches :int (observed = expected)
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [mongoc-bulkwrite.c:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-899)

  Source: [mongoc-bulkwrite.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-59) · [LMX adapter: db.lm2:9414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9414)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_96872cdb91f2a04a).

  <a id="reading-method-capi_96872cdb91f2a04a"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwriteresult_modifiedcount`](../../docs/core_catalog/bindings/db.lm2#L9434)

  **Call shape [`mongoc_bulkwriteresult_modifiedcount`](../../docs/core_catalog/bindings/db.lm2#L9434):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteresult_modifiedcount(input_self)
  ```

  **C implementation:** [mongoc-bulkwrite.c:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-906)

  Source: [mongoc-bulkwrite.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-61) · [LMX adapter: db.lm2:9414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9414)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_573d234a68fce5ce).

  <a id="reading-method-capi_573d234a68fce5ce"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwriteresult_serverid`](../../docs/core_catalog/bindings/db.lm2#L9467)

  **Call shape [`mongoc_bulkwriteresult_serverid`](../../docs/core_catalog/bindings/db.lm2#L9467):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteresult_serverid(input_self)
  ```

  **C implementation:** [mongoc-bulkwrite.c:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-950)

  Source: [mongoc-bulkwrite.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-95) · [LMX adapter: db.lm2:9462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9462)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ac639cc725761d85).

  <a id="reading-method-capi_ac639cc725761d85"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwriteresult_upsertedcount`](../../docs/core_catalog/bindings/db.lm2#L9439)

  **Call shape [`mongoc_bulkwriteresult_upsertedcount`](../../docs/core_catalog/bindings/db.lm2#L9439):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteresult_upsertedcount(input_self)
  ```

  **C implementation:** [mongoc-bulkwrite.c:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-892)

  Source: [mongoc-bulkwrite.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-57) · [LMX adapter: db.lm2:9414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9414)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b59bc290b62fdb0a).

  <a id="reading-method-capi_b59bc290b62fdb0a"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

### Batch options and lifetime

| Arguments | Meaning and use |
| --- | --- |
| `bulk`, `self`, `client`, `collection`, `database`, `session`, `client_session` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opts`, `write_concern` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |
| `ordered`, `bypass`, `bypassdocumentvalidation` | Batch/action behavior: ordering, upsert, removal, the returned document, validation bypass and result detail. |
| `comment`, `let`, `server_id`, `serverid`, `writeconcern`, `session`, `client_session`, `extra` | Additional command settings: comment, let variables, target server, session and write acknowledgment. |

- [`db.document\mongoc_bulk_operation_destroy`](../../docs/core_catalog/bindings/db.lm2#L10675)

  **Call shape [`mongoc_bulk_operation_destroy`](../../docs/core_catalog/bindings/db.lm2#L10675):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_destroy(input_bulk)
  ```

  **C implementation:** [mongoc-bulk-operation.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-94)

  Source: [mongoc-bulk-operation.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-42) · [LMX adapter: db.lm2:10670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10670) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:10670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10670)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_18a9d4e6994bb550).

  <a id="reading-method-capi_18a9d4e6994bb550"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulk_operation_get_bypass_document_validation`](../../docs/core_catalog/bindings/db.lm2#L9346)

  **Call shape [`mongoc_bulk_operation_get_bypass_document_validation`](../../docs/core_catalog/bindings/db.lm2#L9346):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_get_bypass_document_validation(input_bulk)
  ```

  <a id="worked-capi_208a7ed69c2a4c5f"></a>
  **LMX example · `mongoc_bulk_operation_get_bypass_document_validation`**

  Record the answer from `mongoc_bulk_operation_get_bypass_document_validation` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool db.document\mongo_c_driver\mongoc_bulk_operation_get_bypass_document_validation(bulk)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [mongoc-bulk-operation.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-965)

  Source: [mongoc-bulk-operation.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-158) · [LMX adapter: db.lm2:9340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9340) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:9340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9340)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_208a7ed69c2a4c5f).

  <a id="reading-method-capi_208a7ed69c2a4c5f"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulk_operation_get_collection`](../../docs/core_catalog/bindings/db.lm2#L9330)

  **Call shape [`mongoc_bulk_operation_get_collection`](../../docs/core_catalog/bindings/db.lm2#L9330):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_get_collection(input_bulk)
  ```

  **C implementation:** [mongoc-bulk-operation.c:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-973)

  Source: [mongoc-bulk-operation.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-161) · [LMX adapter: db.lm2:9324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9324) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:9324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9324)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4ef75050391bdaf5).

  <a id="reading-method-capi_4ef75050391bdaf5"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulk_operation_get_comment`](../../docs/core_catalog/bindings/db.lm2#L9366)

  **Call shape [`mongoc_bulk_operation_get_comment`](../../docs/core_catalog/bindings/db.lm2#L9366):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_get_comment(input_bulk)
  ```

  **C implementation:** [mongoc-bulk-operation.c:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-989)

  Source: [mongoc-bulk-operation.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-167) · [LMX adapter: db.lm2:9360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9360) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:9360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9360)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_47da8bc786378753).

  <a id="reading-method-capi_47da8bc786378753"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulk_operation_get_database`](../../docs/core_catalog/bindings/db.lm2#L9336)

  **Call shape [`mongoc_bulk_operation_get_database`](../../docs/core_catalog/bindings/db.lm2#L9336):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_get_database(input_bulk)
  ```

  **C implementation:** [mongoc-bulk-operation.c:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-981)

  Source: [mongoc-bulk-operation.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-164) · [LMX adapter: db.lm2:9324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9324) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:9324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9324)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_69955f21fa040a23).

  <a id="reading-method-capi_69955f21fa040a23"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulk_operation_get_let`](../../docs/core_catalog/bindings/db.lm2#L9356)

  **Call shape [`mongoc_bulk_operation_get_let`](../../docs/core_catalog/bindings/db.lm2#L9356):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_get_let(input_bulk)
  ```

  **C implementation:** [mongoc-bulk-operation.c:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-997)

  Source: [mongoc-bulk-operation.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-170) · [LMX adapter: db.lm2:9350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9350) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:9350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9350)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cac1bd5093415fad).

  <a id="reading-method-capi_cac1bd5093415fad"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulk_operation_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L9386)

  **Call shape [`mongoc_bulk_operation_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L9386):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_get_server_id(input_bulk)
  ```

  **C implementation:** [mongoc-bulk-operation.c:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-904)

  Source: [mongoc-bulk-operation.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-152) · [LMX adapter: db.lm2:9380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9380) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:9380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9380)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ac09023e2abab010).

  <a id="reading-method-capi_ac09023e2abab010"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulk_operation_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L9376)

  **Call shape [`mongoc_bulk_operation_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L9376):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_get_write_concern(input_bulk)
  ```

  **C implementation:** [mongoc-bulk-operation.c:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-834)

  Source: [mongoc-bulk-operation.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-155) · [LMX adapter: db.lm2:9370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9370) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:9370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9370)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_07b239611cd16251).

  <a id="reading-method-capi_07b239611cd16251"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulk_operation_new`](../../docs/core_catalog/bindings/db.lm2#L8075)

  This is the implementation of both write commands and bulk write commands. They are all implemented as one contiguous set since we'd like to cut down on code duplication here.

  **Call shape [`mongoc_bulk_operation_new`](../../docs/core_catalog/bindings/db.lm2#L8075):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_new(input_ordered)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This implementation is currently naive.

  Some interesting optimizations might be:

  - If unordered mode, send operations as we get them instead of waiting
  for execute() to be called. This could save us memcpy()'s too.
  - If there is no acknowledgement desired, keep a count of how many
  replies we need and ask the socket layer to skip that many bytes
  when reading.
  - Try to use iovec to send write commands with subdocuments rather than
  copying them into the write command document.

  </details>

  **C implementation:** [mongoc-bulk-operation.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-50)

  Source: [mongoc-bulk-operation.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-30) · [mongoc-bulk-operation.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-130) · [LMX adapter: db.lm2:8068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8068)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d646c94d141c7a8f).

  <a id="reading-method-capi_d646c94d141c7a8f"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulk_operation_set_bypass_document_validation`](../../docs/core_catalog/bindings/db.lm2#L3165)

  **Call shape [`mongoc_bulk_operation_set_bypass_document_validation`](../../docs/core_catalog/bindings/db.lm2#L3165):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_set_bypass_document_validation(input_bulk input_bypass)
  ```

  **C implementation:** [mongoc-bulk-operation.c:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-922)

  Source: [mongoc-bulk-operation.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-114) · [LMX adapter: db.lm2:3158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3158) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3158)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_261c79e37674b462).

  <a id="reading-method-capi_261c79e37674b462"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulk_operation_set_client`](../../docs/core_catalog/bindings/db.lm2#L3177)

  **Call shape [`mongoc_bulk_operation_set_client`](../../docs/core_catalog/bindings/db.lm2#L3177):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_set_client(input_bulk input_client)
  ```

  **C implementation:** [mongoc-bulk-operation.c:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-869)

  Source: [mongoc-bulk-operation.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-142) · [LMX adapter: db.lm2:3170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3170) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3170)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_727c53af491e79a0).

  <a id="reading-method-capi_727c53af491e79a0"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulk_operation_set_client_session`](../../docs/core_catalog/bindings/db.lm2#L3422)

  **Call shape [`mongoc_bulk_operation_set_client_session`](../../docs/core_catalog/bindings/db.lm2#L3422):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_set_client_session(input_bulk input_client_session)
  ```

  **C implementation:** [mongoc-bulk-operation.c:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-890)

  Source: [mongoc-bulk-operation.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-145) · [LMX adapter: db.lm2:3413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3413) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3413)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f920d89027ae3e7d).

  <a id="reading-method-capi_f920d89027ae3e7d"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

- [`db.document\mongoc_bulk_operation_set_collection`](../../docs/core_catalog/bindings/db.lm2#L3142)

  **Call shape [`mongoc_bulk_operation_set_collection`](../../docs/core_catalog/bindings/db.lm2#L3142):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_set_collection(input_bulk input_collection)
  ```

  **C implementation:** [mongoc-bulk-operation.c:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-856)

  Source: [mongoc-bulk-operation.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-139) · [LMX adapter: db.lm2:3135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3135) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3135)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d8ca3110b6656312).

  <a id="reading-method-capi_d8ca3110b6656312"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulk_operation_set_comment`](../../docs/core_catalog/bindings/db.lm2#L3395)

  **Call shape [`mongoc_bulk_operation_set_comment`](../../docs/core_catalog/bindings/db.lm2#L3395):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_set_comment(input_bulk input_comment)
  ```

  **C implementation:** [mongoc-bulk-operation.c:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-931)

  Source: [mongoc-bulk-operation.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-117) · [LMX adapter: db.lm2:3387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3387) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3387)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d390d1398e1f49d9).

  <a id="reading-method-capi_d390d1398e1f49d9"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulk_operation_set_database`](../../docs/core_catalog/bindings/db.lm2#L3153)

  **Call shape [`mongoc_bulk_operation_set_database`](../../docs/core_catalog/bindings/db.lm2#L3153):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_set_database(input_bulk input_database)
  ```

  **C implementation:** [mongoc-bulk-operation.c:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-843)

  Source: [mongoc-bulk-operation.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-136) · [LMX adapter: db.lm2:3146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3146) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3146)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ef3ab6fdaf2acc17).

  <a id="reading-method-capi_ef3ab6fdaf2acc17"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulk_operation_set_let`](../../docs/core_catalog/bindings/db.lm2#L3219)

  **Call shape [`mongoc_bulk_operation_set_let`](../../docs/core_catalog/bindings/db.lm2#L3219):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_set_let(input_bulk input_let)
  ```

  **C implementation:** [mongoc-bulk-operation.c:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-949)

  Source: [mongoc-bulk-operation.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-120) · [LMX adapter: db.lm2:3211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3211) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3211)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6145f68205843ac4).

  <a id="reading-method-capi_6145f68205843ac4"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulk_operation_set_server_id`](../../docs/core_catalog/bindings/db.lm2#L3434)

  **Call shape [`mongoc_bulk_operation_set_server_id`](../../docs/core_catalog/bindings/db.lm2#L3434):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_set_server_id(input_bulk input_server_id)
  ```

  **C implementation:** [mongoc-bulk-operation.c:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-913)

  Source: [mongoc-bulk-operation.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-149) · [LMX adapter: db.lm2:3427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3427) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3427)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8c35cb7f6eddd875).

  <a id="reading-method-capi_8c35cb7f6eddd875"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulk_operation_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L3408)

  **Call shape [`mongoc_bulk_operation_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L3408):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_set_write_concern(input_bulk input_write_concern)
  ```

  **C implementation:** [mongoc-bulk-operation.c:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-818)

  Source: [mongoc-bulk-operation.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-133) · [LMX adapter: db.lm2:3400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3400) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3400)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fd5e8f0740dd04ff).

  <a id="reading-method-capi_fd5e8f0740dd04ff"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwrite_check_acknowledged`](../../docs/core_catalog/bindings/db.lm2#L3667)

  **Call shape [`mongoc_bulkwrite_check_acknowledged`](../../docs/core_catalog/bindings/db.lm2#L3667):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_check_acknowledged(input_self input_error)
  ```

  **C implementation:** [mongoc-bulkwrite.c:2000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-2000)

  Source: [mongoc-bulkwrite.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-270) · [LMX adapter: db.lm2:3659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3659) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:3659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3659)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_853a96e672956dd4).

  <a id="reading-method-capi_853a96e672956dd4"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwrite_destroy`](../../docs/core_catalog/bindings/db.lm2#L10720)

  **Call shape [`mongoc_bulkwrite_destroy`](../../docs/core_catalog/bindings/db.lm2#L10720):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_destroy(input_self)
  ```

  **C implementation:** [mongoc-bulkwrite.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-205)

  Source: [mongoc-bulkwrite.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-285) · [LMX adapter: db.lm2:10716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10716)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d4d47790011352a6).

  <a id="reading-method-capi_d4d47790011352a6"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwrite_new`](../../docs/core_catalog/bindings/db.lm2#L8204)

  **Call shape [`mongoc_bulkwrite_new`](../../docs/core_catalog/bindings/db.lm2#L8204):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_new()
  ```

  **C implementation:** [mongoc-bulkwrite.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-195)

  Source: [mongoc-bulkwrite.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-251) · [LMX adapter: db.lm2:8199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8199)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ccef3c435b0490d1).

  <a id="reading-method-capi_ccef3c435b0490d1"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwrite_serverid`](../../docs/core_catalog/bindings/db.lm2#L3679)

  **Call shape [`mongoc_bulkwrite_serverid`](../../docs/core_catalog/bindings/db.lm2#L3679):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_serverid(input_self input_error)
  ```

  **C implementation:** [mongoc-bulkwrite.c:2021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-2021)

  Source: [mongoc-bulkwrite.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-282) · [LMX adapter: db.lm2:3671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3671) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:3671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3671)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4ff37f26084b0c3a).

  <a id="reading-method-capi_4ff37f26084b0c3a"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwrite_set_client`](../../docs/core_catalog/bindings/db.lm2#L3715)

  **Call shape [`mongoc_bulkwrite_set_client`](../../docs/core_catalog/bindings/db.lm2#L3715):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_set_client(input_self input_client)
  ```

  **C implementation:** [mongoc-bulkwrite.c:1497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-1497)

  Source: [mongoc-bulkwrite.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-253) · [LMX adapter: db.lm2:3708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3708) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:3708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3708)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bdf026ea34fa04e3).

  <a id="reading-method-capi_bdf026ea34fa04e3"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwrite_set_session`](../../docs/core_catalog/bindings/db.lm2#L3703)

  **Call shape [`mongoc_bulkwrite_set_session`](../../docs/core_catalog/bindings/db.lm2#L3703):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_set_session(input_self input_session)
  ```

  **C implementation:** [mongoc-bulkwrite.c:1517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-1517)

  Source: [mongoc-bulkwrite.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-257) · [LMX adapter: db.lm2:3696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3696) · [mongoc-client-session-private.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session-private.h&lang=en#line-75) · [LMX adapter: db.lm2:3696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3696)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ab217a606c22e443).

  <a id="reading-method-capi_ab217a606c22e443"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

- [`db.document\mongoc_bulkwriteopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10757)

  **Call shape [`mongoc_bulkwriteopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10757):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteopts_destroy(input_self)
  ```

  **C implementation:** [mongoc-bulkwrite.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-131)

  Source: [mongoc-bulkwrite.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-51) · [LMX adapter: db.lm2:10753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10753)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_75fc4a98a1b16607).

  <a id="reading-method-capi_75fc4a98a1b16607"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwriteopts_new`](../../docs/core_catalog/bindings/db.lm2#L8228)

  **Call shape [`mongoc_bulkwriteopts_new`](../../docs/core_catalog/bindings/db.lm2#L8228):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteopts_new()
  ```

  **C implementation:** [mongoc-bulkwrite.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-73)

  Source: [mongoc-bulkwrite.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-29) · [LMX adapter: db.lm2:8223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8223)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_031462bd3a0235d9).

  <a id="reading-method-capi_031462bd3a0235d9"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwriteopts_set_bypassdocumentvalidation`](../../docs/core_catalog/bindings/db.lm2#L3829)

  **Call shape [`mongoc_bulkwriteopts_set_bypassdocumentvalidation`](../../docs/core_catalog/bindings/db.lm2#L3829):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteopts_set_bypassdocumentvalidation(input_self input_bypassdocumentvalidation)
  ```

  **C implementation:** [mongoc-bulkwrite.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-84)

  Source: [mongoc-bulkwrite.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-33) · [LMX adapter: db.lm2:3823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3823)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_97abd6fdf8275fde).

  <a id="reading-method-capi_97abd6fdf8275fde"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwriteopts_set_comment`](../../docs/core_catalog/bindings/db.lm2#L3884)

  **Call shape [`mongoc_bulkwriteopts_set_comment`](../../docs/core_catalog/bindings/db.lm2#L3884):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteopts_set_comment(input_self input_comment)
  ```

  **C implementation:** [mongoc-bulkwrite.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-111)

  Source: [mongoc-bulkwrite.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-39) · [LMX adapter: db.lm2:3877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3877) · [bson-types.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-263) · [LMX adapter: db.lm2:3877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3877)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bda7295dfd2f963a).

  <a id="reading-method-capi_bda7295dfd2f963a"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwriteopts_set_extra`](../../docs/core_catalog/bindings/db.lm2#L3861)

  **Call shape [`mongoc_bulkwriteopts_set_extra`](../../docs/core_catalog/bindings/db.lm2#L3861):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteopts_set_extra(input_self input_extra)
  ```

  **C implementation:** [mongoc-bulkwrite.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-118)

  Source: [mongoc-bulkwrite.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-45) · [LMX adapter: db.lm2:3854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3854) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:3854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3854)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ae14598f47eb38c8).

  <a id="reading-method-capi_ae14598f47eb38c8"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwriteopts_set_let`](../../docs/core_catalog/bindings/db.lm2#L3872)

  **Call shape [`mongoc_bulkwriteopts_set_let`](../../docs/core_catalog/bindings/db.lm2#L3872):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteopts_set_let(input_self input_let)
  ```

  **C implementation:** [mongoc-bulkwrite.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-90)

  Source: [mongoc-bulkwrite.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-35) · [LMX adapter: db.lm2:3865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3865) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:3865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3865)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_76ee49841e33d12a).

  <a id="reading-method-capi_76ee49841e33d12a"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwriteopts_set_ordered`](../../docs/core_catalog/bindings/db.lm2#L3839)

  **Call shape [`mongoc_bulkwriteopts_set_ordered`](../../docs/core_catalog/bindings/db.lm2#L3839):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteopts_set_ordered(input_self input_ordered)
  ```

  **C implementation:** [mongoc-bulkwrite.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-78)

  Source: [mongoc-bulkwrite.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-31) · [LMX adapter: db.lm2:3833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3833)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f811bee5d2cc23d9).

  <a id="reading-method-capi_f811bee5d2cc23d9"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwriteopts_set_serverid`](../../docs/core_catalog/bindings/db.lm2#L3907)

  **Call shape [`mongoc_bulkwriteopts_set_serverid`](../../docs/core_catalog/bindings/db.lm2#L3907):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteopts_set_serverid(input_self input_serverid)
  ```

  **C implementation:** [mongoc-bulkwrite.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-125)

  Source: [mongoc-bulkwrite.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-49) · [LMX adapter: db.lm2:3901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3901)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_28b07580116c1188).

  <a id="reading-method-capi_28b07580116c1188"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwriteopts_set_writeconcern`](../../docs/core_catalog/bindings/db.lm2#L3896)

  **Call shape [`mongoc_bulkwriteopts_set_writeconcern`](../../docs/core_catalog/bindings/db.lm2#L3896):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteopts_set_writeconcern(input_self input_writeconcern)
  ```

  **C implementation:** [mongoc-bulkwrite.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-97)

  Source: [mongoc-bulkwrite.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-37) · [LMX adapter: db.lm2:3889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3889) · [mongoc-write-concern-private.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern-private.h&lang=en#line-35) · [LMX adapter: db.lm2:3889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3889)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_488fde69f238aafa).

  <a id="reading-method-capi_488fde69f238aafa"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_bulkwrite_new`](../../docs/core_catalog/bindings/db.lm2#L10986)

  `mongoc_client_bulkwrite_new` creates a new bulk write operation.

  **Call shape [`mongoc_client_bulkwrite_new`](../../docs/core_catalog/bindings/db.lm2#L10986):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_bulkwrite_new(input_self)
  ```

  **C implementation:** [mongoc-bulkwrite.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-185)

  Source: [mongoc-bulkwrite.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-183) · [mongoc-bulkwrite.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-129) · [LMX adapter: db.lm2:10979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10979)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1f0b083d6a44c8a0).

  <a id="reading-method-capi_1f0b083d6a44c8a0"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_collection_create_bulk_operation_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5538)

  **Call shape [`mongoc_collection_create_bulk_operation_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5538):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_create_bulk_operation_with_opts(input_collection input_opts)
  ```

  **C implementation:** [mongoc-collection.c:2185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-2185)

  Source: [mongoc-collection.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-229) · [LMX adapter: db.lm2:5529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5529) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=en#line-33) · [LMX adapter: db.lm2:5529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5529)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_191f5700a820d9ce).

  <a id="reading-method-capi_191f5700a820d9ce"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)
