# Bulk updates

Bulk updates — the MongoDB C Driver library.

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\document`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| MongoDB C Driver | [Help](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lm2) · [Example](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#example) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L932) | BSON document construction plus MongoDB client APIs. |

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

- [`db\document\mongoc_bulk_operation_insert`](../../docs/core_catalog/bindings/db.lm2#L3294)

  **Call shape [`mongoc_bulk_operation_insert`](../../docs/core_catalog/bindings/db.lm2#L3294):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulk_operation_insert(input_bulk input_document)
  ```

  **C implementation:** [mongoc-bulk-operation.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-316)

  Source: [mongoc-bulk-operation.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-48) · [LMX adapter: db.lm2:3286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3286) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3286)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_42d5be3fd3c6bf32).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulk_operation_insert_with_opts`](../../docs/core_catalog/bindings/db.lm2#L3441)

  OUT

  **Call shape [`mongoc_bulk_operation_insert_with_opts`](../../docs/core_catalog/bindings/db.lm2#L3441):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulk_operation_insert_with_opts(input_bulk input_document input_opts input_error)
  ```

  **C implementation:** [mongoc-bulk-operation.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-331)

  Source: [mongoc-bulk-operation.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-51) · [LMX adapter: db.lm2:3425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3425) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3425)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_da2432f8a5064318).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwrite_append_insertone`](../../docs/core_catalog/bindings/db.lm2#L3726)

  **Call shape [`mongoc_bulkwrite_append_insertone`](../../docs/core_catalog/bindings/db.lm2#L3726):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwrite_append_insertone(input_self input_ns input_document input_opts input_error)
  ```

  **C implementation:** [mongoc-bulkwrite.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-247)

  Source: [mongoc-bulkwrite.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-137) · [LMX adapter: db.lm2:3711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3711) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:3711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3711)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7117f841b2b20a32).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwrite_insertoneopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L11941)

  **Call shape [`mongoc_bulkwrite_insertoneopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L11941):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwrite_insertoneopts_destroy(input_self)
  ```

  **C implementation:** [mongoc-bulkwrite.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-231)

  Source: [mongoc-bulkwrite.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-135) · [LMX adapter: db.lm2:11937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11937)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f5ef983af2926004).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwrite_insertoneopts_new`](../../docs/core_catalog/bindings/db.lm2#L9426)

  **Call shape [`mongoc_bulkwrite_insertoneopts_new`](../../docs/core_catalog/bindings/db.lm2#L9426):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwrite_insertoneopts_new()
  ```

  **C implementation:** [mongoc-bulkwrite.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-225)

  Source: [mongoc-bulkwrite.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-133) · [LMX adapter: db.lm2:9421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9421)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_88b3d88b43f38841).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwriteresult_insertedcount`](../../docs/core_catalog/bindings/db.lm2#L10663)

  **Call shape [`mongoc_bulkwriteresult_insertedcount`](../../docs/core_catalog/bindings/db.lm2#L10663):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwriteresult_insertedcount(input_self)
  ```

  <a id="worked-capi_5c72df15ab284453"></a>
  **LMX example · `mongoc_bulkwriteresult_insertedcount`**

  Compare the result of `mongoc_bulkwriteresult_insertedcount` with a reference value `expected` of the same type.

  ```lm2
  int64_t: observed := db\document\mongo_c_driver\mongoc_bulkwriteresult_insertedcount(self)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [mongoc-bulkwrite.c:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-885)

  Source: [mongoc-bulkwrite.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-55) · [LMX adapter: db.lm2:10653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10653)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5c72df15ab284453).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwriteresult_insertresults`](../../docs/core_catalog/bindings/db.lm2#L10692)

  **Call shape [`mongoc_bulkwriteresult_insertresults`](../../docs/core_catalog/bindings/db.lm2#L10692):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwriteresult_insertresults(input_self)
  ```

  **C implementation:** [mongoc-bulkwrite.c:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-920)

  Source: [mongoc-bulkwrite.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-72) · [LMX adapter: db.lm2:10682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10682)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c8a16311bbddd278).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Update and replacement models

| Arguments | Meaning and use |
| --- | --- |
| `self`, `bulk`, `collection` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error`, `reply` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opts`, `flags` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |
| `document`, `selector`, `update`, `sort`, `ns`, `filter`, `collation`, `hint` | The collection and BSON action: inserted document, selection filter, update or replacement. sort, hint and collation refine selection and comparison. |
| `upsert`, `_remove`, `_new`, `bypass`, `max_time_ms` | Batch/action behavior: ordering, upsert, removal, the returned document, validation bypass and result detail. |

- [`db\document\mongoc_bulk_operation_replace_one`](../../docs/core_catalog/bindings/db.lm2#L3398)

  **Call shape [`mongoc_bulk_operation_replace_one`](../../docs/core_catalog/bindings/db.lm2#L3398):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulk_operation_replace_one(input_bulk input_selector input_document input_upsert)
  ```

  **C implementation:** [mongoc-bulk-operation.c:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-673)

  Source: [mongoc-bulk-operation.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-75) · [LMX adapter: db.lm2:3385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3385) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3385)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7cd7f0f769f8fa7d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulk_operation_replace_one_with_opts`](../../docs/core_catalog/bindings/db.lm2#L3350)

  OUT

  **Call shape [`mongoc_bulk_operation_replace_one_with_opts`](../../docs/core_catalog/bindings/db.lm2#L3350):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulk_operation_replace_one_with_opts(input_bulk input_selector input_document input_opts input_error)
  ```

  **C implementation:** [mongoc-bulk-operation.c:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-627)

  Source: [mongoc-bulk-operation.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-81) · [LMX adapter: db.lm2:3331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3331) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3331)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d5219155d236cc9f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulk_operation_update`](../../docs/core_catalog/bindings/db.lm2#L3409)

  **Call shape [`mongoc_bulk_operation_update`](../../docs/core_catalog/bindings/db.lm2#L3409):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulk_operation_update(input_bulk input_selector input_document input_upsert)
  ```

  **C implementation:** [mongoc-bulk-operation.c:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-570)

  Source: [mongoc-bulk-operation.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-88) · [LMX adapter: db.lm2:3385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3385) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3385)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e43cb420b8f50afa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulk_operation_update_many_with_opts`](../../docs/core_catalog/bindings/db.lm2#L3365)

  OUT

  **Call shape [`mongoc_bulk_operation_update_many_with_opts`](../../docs/core_catalog/bindings/db.lm2#L3365):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulk_operation_update_many_with_opts(input_bulk input_selector input_document input_opts input_error)
  ```

  **C implementation:** [mongoc-bulk-operation.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-537)

  Source: [mongoc-bulk-operation.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-94) · [LMX adapter: db.lm2:3331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3331) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3331)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c444ac463c20022f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulk_operation_update_one`](../../docs/core_catalog/bindings/db.lm2#L3420)

  **Call shape [`mongoc_bulk_operation_update_one`](../../docs/core_catalog/bindings/db.lm2#L3420):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulk_operation_update_one(input_bulk input_selector input_document input_upsert)
  ```

  **C implementation:** [mongoc-bulk-operation.c:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-598)

  Source: [mongoc-bulk-operation.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-101) · [LMX adapter: db.lm2:3385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3385) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3385)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2f9dd483254a0c0f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulk_operation_update_one_with_opts`](../../docs/core_catalog/bindings/db.lm2#L3380)

  OUT

  **Call shape [`mongoc_bulk_operation_update_one_with_opts`](../../docs/core_catalog/bindings/db.lm2#L3380):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulk_operation_update_one_with_opts(input_bulk input_selector input_document input_opts input_error)
  ```

  **C implementation:** [mongoc-bulk-operation.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-504)

  Source: [mongoc-bulk-operation.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-107) · [LMX adapter: db.lm2:3331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3331) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3331)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5e79b322e8750dee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwrite_append_replaceone`](../../docs/core_catalog/bindings/db.lm2#L3663)

  **Call shape [`mongoc_bulkwrite_append_replaceone`](../../docs/core_catalog/bindings/db.lm2#L3663):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwrite_append_replaceone(input_self input_ns input_filter input_replacement input_opts input_error)
  ```

  **C implementation:** [mongoc-bulkwrite.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-544)

  Source: [mongoc-bulkwrite.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-201) · [LMX adapter: db.lm2:3645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3645) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:3645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3645)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_397cefc82eb90be5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwrite_append_updatemany`](../../docs/core_catalog/bindings/db.lm2#L3706)

  **Call shape [`mongoc_bulkwrite_append_updatemany`](../../docs/core_catalog/bindings/db.lm2#L3706):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwrite_append_updatemany(input_self input_ns input_filter input_update input_opts input_error)
  ```

  **C implementation:** [mongoc-bulkwrite.c:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-651)

  Source: [mongoc-bulkwrite.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-180) · [LMX adapter: db.lm2:3688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3688) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:3688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3688)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_19d256f3583b2a3b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwrite_append_updateone`](../../docs/core_catalog/bindings/db.lm2#L3749)

  **Call shape [`mongoc_bulkwrite_append_updateone`](../../docs/core_catalog/bindings/db.lm2#L3749):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwrite_append_updateone(input_self input_ns input_filter input_update input_opts input_error)
  ```

  **C implementation:** [mongoc-bulkwrite.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-404)

  Source: [mongoc-bulkwrite.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-159) · [LMX adapter: db.lm2:3731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3731) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:3731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3731)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2888158c9f8b17da).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwrite_replaceoneopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L11950)

  **Call shape [`mongoc_bulkwrite_replaceoneopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L11950):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwrite_replaceoneopts_destroy(input_self)
  ```

  **C implementation:** [mongoc-bulkwrite.c:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-506)

  Source: [mongoc-bulkwrite.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-199) · [LMX adapter: db.lm2:11946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11946)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_40b6e77a5a8a49ad).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwrite_replaceoneopts_new`](../../docs/core_catalog/bindings/db.lm2#L9434)

  **Call shape [`mongoc_bulkwrite_replaceoneopts_new`](../../docs/core_catalog/bindings/db.lm2#L9434):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwrite_replaceoneopts_new()
  ```

  **C implementation:** [mongoc-bulkwrite.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-474)

  Source: [mongoc-bulkwrite.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-189) · [LMX adapter: db.lm2:9429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9429)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_346f90ad5b8ac457).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwrite_replaceoneopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L3597)

  **Call shape [`mongoc_bulkwrite_replaceoneopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L3597):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwrite_replaceoneopts_set_collation(input_self input_collation)
  ```

  **C implementation:** [mongoc-bulkwrite.c:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-479)

  Source: [mongoc-bulkwrite.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-191) · [LMX adapter: db.lm2:3590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3590) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:3590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3590)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2ba7e46e918e8ce5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwrite_replaceoneopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L3620)

  **Call shape [`mongoc_bulkwrite_replaceoneopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L3620):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwrite_replaceoneopts_set_hint(input_self input_hint)
  ```

  **C implementation:** [mongoc-bulkwrite.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-486)

  Source: [mongoc-bulkwrite.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-193) · [LMX adapter: db.lm2:3613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3613) · [bson-types.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-263) · [LMX adapter: db.lm2:3613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3613)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4a004eec19b4c76a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwrite_replaceoneopts_set_sort`](../../docs/core_catalog/bindings/db.lm2#L3608)

  **Call shape [`mongoc_bulkwrite_replaceoneopts_set_sort`](../../docs/core_catalog/bindings/db.lm2#L3608):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwrite_replaceoneopts_set_sort(input_self input_sort)
  ```

  **C implementation:** [mongoc-bulkwrite.c:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-499)

  Source: [mongoc-bulkwrite.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-197) · [LMX adapter: db.lm2:3601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3601) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:3601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3601)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2bc40077bc854df1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwrite_replaceoneopts_set_upsert`](../../docs/core_catalog/bindings/db.lm2#L3585)

  **Call shape [`mongoc_bulkwrite_replaceoneopts_set_upsert`](../../docs/core_catalog/bindings/db.lm2#L3585):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwrite_replaceoneopts_set_upsert(input_self input_upsert)
  ```

  **C implementation:** [mongoc-bulkwrite.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-493)

  Source: [mongoc-bulkwrite.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-195) · [LMX adapter: db.lm2:3579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3579)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_445dd06d20a9ca4b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwrite_updatemanyopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L11968)

  **Call shape [`mongoc_bulkwrite_updatemanyopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L11968):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwrite_updatemanyopts_destroy(input_self)
  ```

  **C implementation:** [mongoc-bulkwrite.c:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-639)

  Source: [mongoc-bulkwrite.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-178) · [LMX adapter: db.lm2:11964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11964)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_77f09d182d5460ef).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwrite_updatemanyopts_new`](../../docs/core_catalog/bindings/db.lm2#L9450)

  **Call shape [`mongoc_bulkwrite_updatemanyopts_new`](../../docs/core_catalog/bindings/db.lm2#L9450):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwrite_updatemanyopts_new()
  ```

  **C implementation:** [mongoc-bulkwrite.c:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-607)

  Source: [mongoc-bulkwrite.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-168) · [LMX adapter: db.lm2:9445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9445)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6fb9314c256dbd2f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwrite_updatemanyopts_set_arrayfilters`](../../docs/core_catalog/bindings/db.lm2#L3833)

  **Call shape [`mongoc_bulkwrite_updatemanyopts_set_arrayfilters`](../../docs/core_catalog/bindings/db.lm2#L3833):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwrite_updatemanyopts_set_arrayfilters(input_self input_arrayfilters)
  ```

  **C implementation:** [mongoc-bulkwrite.c:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-612)

  Source: [mongoc-bulkwrite.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-170) · [LMX adapter: db.lm2:3826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3826) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:3826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3826)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b026df6d255f75fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwrite_updatemanyopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L3844)

  **Call shape [`mongoc_bulkwrite_updatemanyopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L3844):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwrite_updatemanyopts_set_collation(input_self input_collation)
  ```

  **C implementation:** [mongoc-bulkwrite.c:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-619)

  Source: [mongoc-bulkwrite.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-172) · [LMX adapter: db.lm2:3837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3837) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:3837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3837)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c0a07592b8b779c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwrite_updatemanyopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L3856)

  **Call shape [`mongoc_bulkwrite_updatemanyopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L3856):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwrite_updatemanyopts_set_hint(input_self input_hint)
  ```

  **C implementation:** [mongoc-bulkwrite.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-626)

  Source: [mongoc-bulkwrite.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-174) · [LMX adapter: db.lm2:3849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3849) · [bson-types.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-263) · [LMX adapter: db.lm2:3849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3849)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_506389e138accd2b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwrite_updatemanyopts_set_upsert`](../../docs/core_catalog/bindings/db.lm2#L3821)

  **Call shape [`mongoc_bulkwrite_updatemanyopts_set_upsert`](../../docs/core_catalog/bindings/db.lm2#L3821):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwrite_updatemanyopts_set_upsert(input_self input_upsert)
  ```

  **C implementation:** [mongoc-bulkwrite.c:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-633)

  Source: [mongoc-bulkwrite.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-176) · [LMX adapter: db.lm2:3815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3815)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_323e3c40d8794ae4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwrite_updateoneopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L11977)

  **Call shape [`mongoc_bulkwrite_updateoneopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L11977):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwrite_updateoneopts_destroy(input_self)
  ```

  **C implementation:** [mongoc-bulkwrite.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-391)

  Source: [mongoc-bulkwrite.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-157) · [LMX adapter: db.lm2:11973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11973)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2fac7edf8785682a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwrite_updateoneopts_new`](../../docs/core_catalog/bindings/db.lm2#L9458)

  **Call shape [`mongoc_bulkwrite_updateoneopts_new`](../../docs/core_catalog/bindings/db.lm2#L9458):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwrite_updateoneopts_new()
  ```

  **C implementation:** [mongoc-bulkwrite.c:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-352)

  Source: [mongoc-bulkwrite.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-145) · [LMX adapter: db.lm2:9453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9453)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_82f7ddec09ed9d32).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwrite_updateoneopts_set_arrayfilters`](../../docs/core_catalog/bindings/db.lm2#L3879)

  **Call shape [`mongoc_bulkwrite_updateoneopts_set_arrayfilters`](../../docs/core_catalog/bindings/db.lm2#L3879):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwrite_updateoneopts_set_arrayfilters(input_self input_arrayfilters)
  ```

  **C implementation:** [mongoc-bulkwrite.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-357)

  Source: [mongoc-bulkwrite.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-147) · [LMX adapter: db.lm2:3872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3872) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:3872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3872)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d1f2b9a88b11a86a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwrite_updateoneopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L3890)

  **Call shape [`mongoc_bulkwrite_updateoneopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L3890):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwrite_updateoneopts_set_collation(input_self input_collation)
  ```

  **C implementation:** [mongoc-bulkwrite.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-364)

  Source: [mongoc-bulkwrite.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-149) · [LMX adapter: db.lm2:3883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3883) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:3883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3883)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_782fd16bca5eecea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwrite_updateoneopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L3913)

  **Call shape [`mongoc_bulkwrite_updateoneopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L3913):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwrite_updateoneopts_set_hint(input_self input_hint)
  ```

  **C implementation:** [mongoc-bulkwrite.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-371)

  Source: [mongoc-bulkwrite.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-151) · [LMX adapter: db.lm2:3906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3906) · [bson-types.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-263) · [LMX adapter: db.lm2:3906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3906)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cfc5a6cf29de938c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwrite_updateoneopts_set_sort`](../../docs/core_catalog/bindings/db.lm2#L3901)

  **Call shape [`mongoc_bulkwrite_updateoneopts_set_sort`](../../docs/core_catalog/bindings/db.lm2#L3901):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwrite_updateoneopts_set_sort(input_self input_sort)
  ```

  **C implementation:** [mongoc-bulkwrite.c:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-384)

  Source: [mongoc-bulkwrite.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-155) · [LMX adapter: db.lm2:3894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3894) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:3894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3894)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_71cb6977ded61187).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwrite_updateoneopts_set_upsert`](../../docs/core_catalog/bindings/db.lm2#L3867)

  **Call shape [`mongoc_bulkwrite_updateoneopts_set_upsert`](../../docs/core_catalog/bindings/db.lm2#L3867):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwrite_updateoneopts_set_upsert(input_self input_upsert)
  ```

  **C implementation:** [mongoc-bulkwrite.c:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-378)

  Source: [mongoc-bulkwrite.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-153) · [LMX adapter: db.lm2:3861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3861)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6f63d20beb712d0e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwriteresult_updateresults`](../../docs/core_catalog/bindings/db.lm2#L10697)

  **Call shape [`mongoc_bulkwriteresult_updateresults`](../../docs/core_catalog/bindings/db.lm2#L10697):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwriteresult_updateresults(input_self)
  ```

  **C implementation:** [mongoc-bulkwrite.c:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-930)

  Source: [mongoc-bulkwrite.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-81) · [LMX adapter: db.lm2:10682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10682)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f9175ffa1b817a75).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_find_and_modify`](../../docs/core_catalog/bindings/db.lm2#L5862)

  --------------------------------------------------------------------------

  **Result:** true on success; false on failure.

  Side effects:
  reply is initialized.
  error is set if false is returned.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_collection_find_and_modify`](../../docs/core_catalog/bindings/db.lm2#L5862):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_find_and_modify(input_collection input_query input_sort input_update input_fields input__remove input_upsert input__new input_reply input_error)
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

  Source: [mongoc-collection.c:2450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-2450) · [mongoc-collection.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-217) · [LMX adapter: db.lm2:5829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5829)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_38d7405684fe9bfe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_find_and_modify_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5934)

  --------------------------------------------------------------------------

  **Result:** true on success; false on failure.

  Side effects:
  reply is initialized.
  error is set if false is returned.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_collection_find_and_modify_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5934):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_find_and_modify_with_opts(input_collection input_query input_opts input_reply input_error)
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

  Source: [mongoc-collection.c:2227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-2227) · [mongoc-collection.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-210) · [LMX adapter: db.lm2:5913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5913)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_075641fae5b13893).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_find_and_modify_opts_append`](../../docs/core_catalog/bindings/db.lm2#L6621)

  **Call shape [`mongoc_find_and_modify_opts_append`](../../docs/core_catalog/bindings/db.lm2#L6621):**

  ```lm2
  db\document\mongo_c_driver\mongoc_find_and_modify_opts_append(input_opts input_extra)
  ```

  **C implementation:** [mongoc-find-and-modify.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=en#line-180)

  Source: [mongoc-find-and-modify.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=en#line-77) · [LMX adapter: db.lm2:6613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6613) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:6613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6613)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9a022751c5676502).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_find_and_modify_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12325)

  mongoc_find_and_modify_opts_destroy:

  **Call shape [`mongoc_find_and_modify_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12325):**

  ```lm2
  db\document\mongo_c_driver\mongoc_find_and_modify_opts_destroy(input_opts)
  ```

  **C implementation:** [mongoc-find-and-modify.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=en#line-207)

  Source: [mongoc-find-and-modify.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=en#line-200) · [mongoc-find-and-modify.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=en#line-83) · [LMX adapter: db.lm2:12319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12319)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3dcb365069e0b5c5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_find_and_modify_opts_get_bypass_document_validation`](../../docs/core_catalog/bindings/db.lm2#L11002)

  **Call shape [`mongoc_find_and_modify_opts_get_bypass_document_validation`](../../docs/core_catalog/bindings/db.lm2#L11002):**

  ```lm2
  db\document\mongo_c_driver\mongoc_find_and_modify_opts_get_bypass_document_validation(input_opts)
  ```

  <a id="worked-capi_41f4748c2c9bcd1e"></a>
  **LMX example · `mongoc_find_and_modify_opts_get_bypass_document_validation`**

  Record the answer from `mongoc_find_and_modify_opts_get_bypass_document_validation` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := db\document\mongo_c_driver\mongoc_find_and_modify_opts_get_bypass_document_validation(opts)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [mongoc-find-and-modify.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=en#line-155)

  Source: [mongoc-find-and-modify.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=en#line-68) · [LMX adapter: db.lm2:10996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10996)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_41f4748c2c9bcd1e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_find_and_modify_opts_get_extra`](../../docs/core_catalog/bindings/db.lm2#L1952)

  **Call shape [`mongoc_find_and_modify_opts_get_extra`](../../docs/core_catalog/bindings/db.lm2#L1952):**

  ```lm2
  db\document\mongo_c_driver\mongoc_find_and_modify_opts_get_extra(input_opts input_extra)
  ```

  **C implementation:** [mongoc-find-and-modify.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=en#line-192)

  Source: [mongoc-find-and-modify.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=en#line-80) · [LMX adapter: db.lm2:1944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1944) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:1944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1944)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_30e035edfa77f235).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_find_and_modify_opts_get_fields`](../../docs/core_catalog/bindings/db.lm2#L1964)

  **Call shape [`mongoc_find_and_modify_opts_get_fields`](../../docs/core_catalog/bindings/db.lm2#L1964):**

  ```lm2
  db\document\mongo_c_driver\mongoc_find_and_modify_opts_get_fields(input_opts input_fields)
  ```

  **C implementation:** [mongoc-find-and-modify.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=en#line-116)

  Source: [mongoc-find-and-modify.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=en#line-56) · [LMX adapter: db.lm2:1956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1956) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:1956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1956)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_afedc3e552490c87).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_find_and_modify_opts_get_flags`](../../docs/core_catalog/bindings/db.lm2#L10992)

  **Call shape [`mongoc_find_and_modify_opts_get_flags`](../../docs/core_catalog/bindings/db.lm2#L10992):**

  ```lm2
  db\document\mongo_c_driver\mongoc_find_and_modify_opts_get_flags(input_opts)
  ```

  **C implementation:** [mongoc-find-and-modify.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=en#line-138)

  Source: [mongoc-find-and-modify.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=en#line-62) · [LMX adapter: db.lm2:10986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10986)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0649777131480965).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_find_and_modify_opts_get_max_time_ms`](../../docs/core_catalog/bindings/db.lm2#L11012)

  **Call shape [`mongoc_find_and_modify_opts_get_max_time_ms`](../../docs/core_catalog/bindings/db.lm2#L11012):**

  ```lm2
  db\document\mongo_c_driver\mongoc_find_and_modify_opts_get_max_time_ms(input_opts)
  ```

  **C implementation:** [mongoc-find-and-modify.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=en#line-172)

  Source: [mongoc-find-and-modify.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=en#line-74) · [LMX adapter: db.lm2:11006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11006)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c639d1d562114516).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_find_and_modify_opts_get_sort`](../../docs/core_catalog/bindings/db.lm2#L1976)

  **Call shape [`mongoc_find_and_modify_opts_get_sort`](../../docs/core_catalog/bindings/db.lm2#L1976):**

  ```lm2
  db\document\mongo_c_driver\mongoc_find_and_modify_opts_get_sort(input_opts input_sort)
  ```

  **C implementation:** [mongoc-find-and-modify.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=en#line-62)

  Source: [mongoc-find-and-modify.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=en#line-44) · [LMX adapter: db.lm2:1968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1968) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:1968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1968)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d6ded007c09eee16).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_find_and_modify_opts_get_update`](../../docs/core_catalog/bindings/db.lm2#L1988)

  **Call shape [`mongoc_find_and_modify_opts_get_update`](../../docs/core_catalog/bindings/db.lm2#L1988):**

  ```lm2
  db\document\mongo_c_driver\mongoc_find_and_modify_opts_get_update(input_opts input_update)
  ```

  **C implementation:** [mongoc-find-and-modify.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=en#line-89)

  Source: [mongoc-find-and-modify.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=en#line-50) · [LMX adapter: db.lm2:1980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1980) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:1980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1980)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_166b5219aa59e680).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_find_and_modify_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9552)

  mongoc_find_and_modify_new:

  **Result:** A newly allocated mongoc_find_and_modify_t. This should be freed
  with mongoc_find_and_modify_destroy().

  **Call shape [`mongoc_find_and_modify_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9552):**

  ```lm2
  db\document\mongo_c_driver\mongoc_find_and_modify_opts_new()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create a new mongoc_find_and_modify_t.

  </details>

  **C implementation:** [mongoc-find-and-modify.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=en#line-36)

  Source: [mongoc-find-and-modify.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=en#line-27) · [mongoc-find-and-modify.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=en#line-38) · [LMX adapter: db.lm2:9545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9545)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_82c3f46460bc4790).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_find_and_modify_opts_set_bypass_document_validation`](../../docs/core_catalog/bindings/db.lm2#L6608)

  **Call shape [`mongoc_find_and_modify_opts_set_bypass_document_validation`](../../docs/core_catalog/bindings/db.lm2#L6608):**

  ```lm2
  db\document\mongo_c_driver\mongoc_find_and_modify_opts_set_bypass_document_validation(input_opts input_bypass)
  ```

  **C implementation:** [mongoc-find-and-modify.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=en#line-146)

  Source: [mongoc-find-and-modify.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=en#line-65) · [LMX adapter: db.lm2:6601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6601)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5e201539107b2f74).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_find_and_modify_opts_set_fields`](../../docs/core_catalog/bindings/db.lm2#L6633)

  **Call shape [`mongoc_find_and_modify_opts_set_fields`](../../docs/core_catalog/bindings/db.lm2#L6633):**

  ```lm2
  db\document\mongo_c_driver\mongoc_find_and_modify_opts_set_fields(input_opts input_fields)
  ```

  **C implementation:** [mongoc-find-and-modify.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=en#line-102)

  Source: [mongoc-find-and-modify.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=en#line-53) · [LMX adapter: db.lm2:6625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6625) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:6625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6625)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c8929ada27ce9272).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_find_and_modify_opts_set_flags`](../../docs/core_catalog/bindings/db.lm2#L6596)

  **Call shape [`mongoc_find_and_modify_opts_set_flags`](../../docs/core_catalog/bindings/db.lm2#L6596):**

  ```lm2
  db\document\mongo_c_driver\mongoc_find_and_modify_opts_set_flags(input_opts input_flags)
  ```

  **C implementation:** [mongoc-find-and-modify.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=en#line-129)

  Source: [mongoc-find-and-modify.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=en#line-59) · [LMX adapter: db.lm2:6588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6588)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d4f5eadf6dfc8286).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_find_and_modify_opts_set_max_time_ms`](../../docs/core_catalog/bindings/db.lm2#L6670)

  **Call shape [`mongoc_find_and_modify_opts_set_max_time_ms`](../../docs/core_catalog/bindings/db.lm2#L6670):**

  ```lm2
  db\document\mongo_c_driver\mongoc_find_and_modify_opts_set_max_time_ms(input_opts input_max_time_ms)
  ```

  **C implementation:** [mongoc-find-and-modify.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=en#line-163)

  Source: [mongoc-find-and-modify.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=en#line-71) · [LMX adapter: db.lm2:6662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6662)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_15dffffe6b1dd79c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_find_and_modify_opts_set_sort`](../../docs/core_catalog/bindings/db.lm2#L6645)

  **Call shape [`mongoc_find_and_modify_opts_set_sort`](../../docs/core_catalog/bindings/db.lm2#L6645):**

  ```lm2
  db\document\mongo_c_driver\mongoc_find_and_modify_opts_set_sort(input_opts input_sort)
  ```

  **C implementation:** [mongoc-find-and-modify.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=en#line-48)

  Source: [mongoc-find-and-modify.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=en#line-41) · [LMX adapter: db.lm2:6637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6637) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:6637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6637)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c3412bf0f403ff93).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_find_and_modify_opts_set_update`](../../docs/core_catalog/bindings/db.lm2#L6657)

  **Call shape [`mongoc_find_and_modify_opts_set_update`](../../docs/core_catalog/bindings/db.lm2#L6657):**

  ```lm2
  db\document\mongo_c_driver\mongoc_find_and_modify_opts_set_update(input_opts input_update)
  ```

  **C implementation:** [mongoc-find-and-modify.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=en#line-75)

  Source: [mongoc-find-and-modify.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=en#line-47) · [LMX adapter: db.lm2:6649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6649) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:6649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6649)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_83c761bd43cb8519).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Delete models

| Arguments | Meaning and use |
| --- | --- |
| `self`, `bulk` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opts` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |
| `selector`, `ns`, `filter`, `collation`, `hint` | The collection and BSON action: inserted document, selection filter, update or replacement. sort, hint and collation refine selection and comparison. |

- [`db\document\mongoc_bulk_operation_remove`](../../docs/core_catalog/bindings/db.lm2#L3318)

  **Call shape [`mongoc_bulk_operation_remove`](../../docs/core_catalog/bindings/db.lm2#L3318):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulk_operation_remove(input_bulk input_selector)
  ```

  **C implementation:** [mongoc-bulk-operation.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-273)

  Source: [mongoc-bulk-operation.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-57) · [LMX adapter: db.lm2:3310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3310) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3310)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ad891d1f8e66d05b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulk_operation_remove_many_with_opts`](../../docs/core_catalog/bindings/db.lm2#L3461)

  OUT

  **Call shape [`mongoc_bulk_operation_remove_many_with_opts`](../../docs/core_catalog/bindings/db.lm2#L3461):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulk_operation_remove_many_with_opts(input_bulk input_selector input_opts input_error)
  ```

  **C implementation:** [mongoc-bulk-operation.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-248)

  Source: [mongoc-bulk-operation.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-60) · [LMX adapter: db.lm2:3445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3445) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3445)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_61508e80e0ea46d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulk_operation_remove_one`](../../docs/core_catalog/bindings/db.lm2#L3326)

  **Call shape [`mongoc_bulk_operation_remove_one`](../../docs/core_catalog/bindings/db.lm2#L3326):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulk_operation_remove_one(input_bulk input_selector)
  ```

  **C implementation:** [mongoc-bulk-operation.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-295)

  Source: [mongoc-bulk-operation.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-66) · [LMX adapter: db.lm2:3310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3310) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3310)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e376d300e178e633).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulk_operation_remove_one_with_opts`](../../docs/core_catalog/bindings/db.lm2#L3474)

  OUT

  **Call shape [`mongoc_bulk_operation_remove_one_with_opts`](../../docs/core_catalog/bindings/db.lm2#L3474):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulk_operation_remove_one_with_opts(input_bulk input_selector input_opts input_error)
  ```

  **C implementation:** [mongoc-bulk-operation.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-223)

  Source: [mongoc-bulk-operation.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-69) · [LMX adapter: db.lm2:3445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3445) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3445)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_308f3a1d8c532f0e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwrite_append_deletemany`](../../docs/core_catalog/bindings/db.lm2#L3640)

  **Call shape [`mongoc_bulkwrite_append_deletemany`](../../docs/core_catalog/bindings/db.lm2#L3640):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwrite_append_deletemany(input_self input_ns input_filter input_opts input_error)
  ```

  **C implementation:** [mongoc-bulkwrite.c:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-821)

  Source: [mongoc-bulkwrite.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-234) · [LMX adapter: db.lm2:3625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3625) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:3625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3625)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_72b69681952fda07).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwrite_append_deleteone`](../../docs/core_catalog/bindings/db.lm2#L3683)

  **Call shape [`mongoc_bulkwrite_append_deleteone`](../../docs/core_catalog/bindings/db.lm2#L3683):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwrite_append_deleteone(input_self input_ns input_filter input_opts input_error)
  ```

  **C implementation:** [mongoc-bulkwrite.c:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-747)

  Source: [mongoc-bulkwrite.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-218) · [LMX adapter: db.lm2:3668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3668) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:3668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3668)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8e4476f9bf5bf273).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwrite_deletemanyopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L11923)

  **Call shape [`mongoc_bulkwrite_deletemanyopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L11923):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwrite_deletemanyopts_destroy(input_self)
  ```

  **C implementation:** [mongoc-bulkwrite.c:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-810)

  Source: [mongoc-bulkwrite.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-232) · [LMX adapter: db.lm2:11919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11919)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_565e835c545dde8f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwrite_deletemanyopts_new`](../../docs/core_catalog/bindings/db.lm2#L9410)

  **Call shape [`mongoc_bulkwrite_deletemanyopts_new`](../../docs/core_catalog/bindings/db.lm2#L9410):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwrite_deletemanyopts_new()
  ```

  **C implementation:** [mongoc-bulkwrite.c:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-793)

  Source: [mongoc-bulkwrite.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-226) · [LMX adapter: db.lm2:9405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9405)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3fbd83a16d3fb9b7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwrite_deletemanyopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L3538)

  **Call shape [`mongoc_bulkwrite_deletemanyopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L3538):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwrite_deletemanyopts_set_collation(input_self input_collation)
  ```

  **C implementation:** [mongoc-bulkwrite.c:798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-798)

  Source: [mongoc-bulkwrite.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-228) · [LMX adapter: db.lm2:3531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3531) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:3531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3531)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8265f9c4797fd23c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwrite_deletemanyopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L3550)

  **Call shape [`mongoc_bulkwrite_deletemanyopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L3550):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwrite_deletemanyopts_set_hint(input_self input_hint)
  ```

  **C implementation:** [mongoc-bulkwrite.c:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-804)

  Source: [mongoc-bulkwrite.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-230) · [LMX adapter: db.lm2:3543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3543) · [bson-types.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-263) · [LMX adapter: db.lm2:3543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3543)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_de0a59be40b05f29).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwrite_deleteoneopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L11932)

  **Call shape [`mongoc_bulkwrite_deleteoneopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L11932):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwrite_deleteoneopts_destroy(input_self)
  ```

  **C implementation:** [mongoc-bulkwrite.c:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-736)

  Source: [mongoc-bulkwrite.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-216) · [LMX adapter: db.lm2:11928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11928)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f8ea920ff62bf76c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwrite_deleteoneopts_new`](../../docs/core_catalog/bindings/db.lm2#L9418)

  **Call shape [`mongoc_bulkwrite_deleteoneopts_new`](../../docs/core_catalog/bindings/db.lm2#L9418):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwrite_deleteoneopts_new()
  ```

  **C implementation:** [mongoc-bulkwrite.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-717)

  Source: [mongoc-bulkwrite.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-210) · [LMX adapter: db.lm2:9413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9413)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_058327d0a3cfa326).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwrite_deleteoneopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L3562)

  **Call shape [`mongoc_bulkwrite_deleteoneopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L3562):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwrite_deleteoneopts_set_collation(input_self input_collation)
  ```

  **C implementation:** [mongoc-bulkwrite.c:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-722)

  Source: [mongoc-bulkwrite.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-212) · [LMX adapter: db.lm2:3555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3555) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:3555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3555)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_29ac7d574938a48f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwrite_deleteoneopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L3574)

  **Call shape [`mongoc_bulkwrite_deleteoneopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L3574):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwrite_deleteoneopts_set_hint(input_self input_hint)
  ```

  **C implementation:** [mongoc-bulkwrite.c:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-729)

  Source: [mongoc-bulkwrite.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-214) · [LMX adapter: db.lm2:3567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3567) · [bson-types.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-263) · [LMX adapter: db.lm2:3567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3567)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b8bcd4e055b75185).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwriteresult_deletedcount`](../../docs/core_catalog/bindings/db.lm2#L10658)

  **Call shape [`mongoc_bulkwriteresult_deletedcount`](../../docs/core_catalog/bindings/db.lm2#L10658):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwriteresult_deletedcount(input_self)
  ```

  <a id="worked-capi_5490c4ede216fd07"></a>
  **LMX example · `mongoc_bulkwriteresult_deletedcount`**

  Compare the result of `mongoc_bulkwriteresult_deletedcount` with a reference value `expected` of the same type.

  ```lm2
  int64_t: observed := db\document\mongo_c_driver\mongoc_bulkwriteresult_deletedcount(self)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [mongoc-bulkwrite.c:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-913)

  Source: [mongoc-bulkwrite.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-63) · [LMX adapter: db.lm2:10653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10653)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5490c4ede216fd07).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwriteresult_deleteresults`](../../docs/core_catalog/bindings/db.lm2#L10687)

  **Call shape [`mongoc_bulkwriteresult_deleteresults`](../../docs/core_catalog/bindings/db.lm2#L10687):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwriteresult_deleteresults(input_self)
  ```

  **C implementation:** [mongoc-bulkwrite.c:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-940)

  Source: [mongoc-bulkwrite.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-90) · [LMX adapter: db.lm2:10682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10682)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bddc36853155a728).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Batch execution and results

| Arguments | Meaning and use |
| --- | --- |
| `self`, `bulk` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error`, `reply` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opts` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |
| `verboseresults` | Batch/action behavior: ordering, upsert, removal, the returned document, validation bypass and result detail. |

- [`db\document\mongoc_bulk_operation_execute`](../../docs/core_catalog/bindings/db.lm2#L3281)

  **Call shape [`mongoc_bulk_operation_execute`](../../docs/core_catalog/bindings/db.lm2#L3281):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulk_operation_execute(input_bulk input_reply input_error)
  ```

  **C implementation:** [mongoc-bulk-operation.c:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-695)

  Source: [mongoc-bulk-operation.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-45) · [LMX adapter: db.lm2:3269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3269) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3269)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_42052e0dea09dd97).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwrite_execute`](../../docs/core_catalog/bindings/db.lm2#L3786)

  **Call shape [`mongoc_bulkwrite_execute`](../../docs/core_catalog/bindings/db.lm2#L3786):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwrite_execute(input_self input_opts)
  ```

  **C implementation:** [mongoc-bulkwrite.c:1530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-1530)

  Source: [mongoc-bulkwrite.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-260) · [LMX adapter: db.lm2:3779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3779)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_66161338f535f519).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwriteexception_destroy`](../../docs/core_catalog/bindings/db.lm2#L11987)

  **Call shape [`mongoc_bulkwriteexception_destroy`](../../docs/core_catalog/bindings/db.lm2#L11987):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwriteexception_destroy(input_self)
  ```

  **C implementation:** [mongoc-bulkwrite.c:1089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-1089)

  Source: [mongoc-bulkwrite.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-125) · [LMX adapter: db.lm2:11982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11982)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e99d5229086df384).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwriteopts_set_verboseresults`](../../docs/core_catalog/bindings/db.lm2#L3944)

  **Call shape [`mongoc_bulkwriteopts_set_verboseresults`](../../docs/core_catalog/bindings/db.lm2#L3944):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwriteopts_set_verboseresults(input_self input_verboseresults)
  ```

  **C implementation:** [mongoc-bulkwrite.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-105)

  Source: [mongoc-bulkwrite.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-41) · [LMX adapter: db.lm2:3938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3938)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_10a6d4f6a29f8950).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwriteresult_destroy`](../../docs/core_catalog/bindings/db.lm2#L12005)

  **Call shape [`mongoc_bulkwriteresult_destroy`](../../docs/core_catalog/bindings/db.lm2#L12005):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwriteresult_destroy(input_self)
  ```

  **C implementation:** [mongoc-bulkwrite.c:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-957)

  Source: [mongoc-bulkwrite.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-97) · [LMX adapter: db.lm2:12001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12001)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9f55a5eafd991e4f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwriteresult_matchedcount`](../../docs/core_catalog/bindings/db.lm2#L10668)

  **Call shape [`mongoc_bulkwriteresult_matchedcount`](../../docs/core_catalog/bindings/db.lm2#L10668):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwriteresult_matchedcount(input_self)
  ```

  <a id="worked-capi_96872cdb91f2a04a"></a>
  **LMX example · `mongoc_bulkwriteresult_matchedcount`**

  Compare the result of `mongoc_bulkwriteresult_matchedcount` with a reference value `expected` of the same type.

  ```lm2
  int64_t: observed := db\document\mongo_c_driver\mongoc_bulkwriteresult_matchedcount(self)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [mongoc-bulkwrite.c:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-899)

  Source: [mongoc-bulkwrite.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-59) · [LMX adapter: db.lm2:10653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10653)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_96872cdb91f2a04a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwriteresult_modifiedcount`](../../docs/core_catalog/bindings/db.lm2#L10673)

  **Call shape [`mongoc_bulkwriteresult_modifiedcount`](../../docs/core_catalog/bindings/db.lm2#L10673):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwriteresult_modifiedcount(input_self)
  ```

  **C implementation:** [mongoc-bulkwrite.c:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-906)

  Source: [mongoc-bulkwrite.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-61) · [LMX adapter: db.lm2:10653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10653)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_573d234a68fce5ce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwriteresult_serverid`](../../docs/core_catalog/bindings/db.lm2#L10706)

  **Call shape [`mongoc_bulkwriteresult_serverid`](../../docs/core_catalog/bindings/db.lm2#L10706):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwriteresult_serverid(input_self)
  ```

  **C implementation:** [mongoc-bulkwrite.c:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-950)

  Source: [mongoc-bulkwrite.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-95) · [LMX adapter: db.lm2:10701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10701)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ac639cc725761d85).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwriteresult_upsertedcount`](../../docs/core_catalog/bindings/db.lm2#L10678)

  **Call shape [`mongoc_bulkwriteresult_upsertedcount`](../../docs/core_catalog/bindings/db.lm2#L10678):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwriteresult_upsertedcount(input_self)
  ```

  **C implementation:** [mongoc-bulkwrite.c:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-892)

  Source: [mongoc-bulkwrite.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-57) · [LMX adapter: db.lm2:10653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10653)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b59bc290b62fdb0a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Batch options and lifetime

| Arguments | Meaning and use |
| --- | --- |
| `bulk`, `self`, `client`, `collection`, `database`, `session`, `client_session` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opts`, `write_concern` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |
| `ordered`, `bypass`, `bypassdocumentvalidation` | Batch/action behavior: ordering, upsert, removal, the returned document, validation bypass and result detail. |
| `comment`, `let`, `server_id`, `serverid`, `writeconcern`, `session`, `client_session`, `extra` | Additional command settings: comment, let variables, target server, session and write acknowledgment. |

- [`db\document\mongoc_bulk_operation_destroy`](../../docs/core_catalog/bindings/db.lm2#L11914)

  **Call shape [`mongoc_bulk_operation_destroy`](../../docs/core_catalog/bindings/db.lm2#L11914):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulk_operation_destroy(input_bulk)
  ```

  **C implementation:** [mongoc-bulk-operation.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-94)

  Source: [mongoc-bulk-operation.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-42) · [LMX adapter: db.lm2:11909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11909) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:11909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11909)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_18a9d4e6994bb550).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulk_operation_get_bypass_document_validation`](../../docs/core_catalog/bindings/db.lm2#L10585)

  **Call shape [`mongoc_bulk_operation_get_bypass_document_validation`](../../docs/core_catalog/bindings/db.lm2#L10585):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulk_operation_get_bypass_document_validation(input_bulk)
  ```

  <a id="worked-capi_208a7ed69c2a4c5f"></a>
  **LMX example · `mongoc_bulk_operation_get_bypass_document_validation`**

  Record the answer from `mongoc_bulk_operation_get_bypass_document_validation` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := db\document\mongo_c_driver\mongoc_bulk_operation_get_bypass_document_validation(bulk)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [mongoc-bulk-operation.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-965)

  Source: [mongoc-bulk-operation.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-158) · [LMX adapter: db.lm2:10579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10579) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:10579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10579)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_208a7ed69c2a4c5f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulk_operation_get_collection`](../../docs/core_catalog/bindings/db.lm2#L10569)

  **Call shape [`mongoc_bulk_operation_get_collection`](../../docs/core_catalog/bindings/db.lm2#L10569):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulk_operation_get_collection(input_bulk)
  ```

  **C implementation:** [mongoc-bulk-operation.c:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-973)

  Source: [mongoc-bulk-operation.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-161) · [LMX adapter: db.lm2:10563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10563) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:10563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10563)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4ef75050391bdaf5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulk_operation_get_comment`](../../docs/core_catalog/bindings/db.lm2#L10605)

  **Call shape [`mongoc_bulk_operation_get_comment`](../../docs/core_catalog/bindings/db.lm2#L10605):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulk_operation_get_comment(input_bulk)
  ```

  **C implementation:** [mongoc-bulk-operation.c:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-989)

  Source: [mongoc-bulk-operation.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-167) · [LMX adapter: db.lm2:10599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10599) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:10599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10599)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_47da8bc786378753).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulk_operation_get_database`](../../docs/core_catalog/bindings/db.lm2#L10575)

  **Call shape [`mongoc_bulk_operation_get_database`](../../docs/core_catalog/bindings/db.lm2#L10575):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulk_operation_get_database(input_bulk)
  ```

  **C implementation:** [mongoc-bulk-operation.c:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-981)

  Source: [mongoc-bulk-operation.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-164) · [LMX adapter: db.lm2:10563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10563) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:10563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10563)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_69955f21fa040a23).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulk_operation_get_let`](../../docs/core_catalog/bindings/db.lm2#L10595)

  **Call shape [`mongoc_bulk_operation_get_let`](../../docs/core_catalog/bindings/db.lm2#L10595):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulk_operation_get_let(input_bulk)
  ```

  **C implementation:** [mongoc-bulk-operation.c:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-997)

  Source: [mongoc-bulk-operation.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-170) · [LMX adapter: db.lm2:10589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10589) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:10589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10589)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cac1bd5093415fad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulk_operation_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L10625)

  **Call shape [`mongoc_bulk_operation_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L10625):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulk_operation_get_server_id(input_bulk)
  ```

  **C implementation:** [mongoc-bulk-operation.c:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-904)

  Source: [mongoc-bulk-operation.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-152) · [LMX adapter: db.lm2:10619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10619) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:10619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10619)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ac09023e2abab010).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulk_operation_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L10615)

  **Call shape [`mongoc_bulk_operation_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L10615):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulk_operation_get_write_concern(input_bulk)
  ```

  **C implementation:** [mongoc-bulk-operation.c:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-834)

  Source: [mongoc-bulk-operation.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-155) · [LMX adapter: db.lm2:10609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10609) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:10609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10609)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_07b239611cd16251).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulk_operation_new`](../../docs/core_catalog/bindings/db.lm2#L9313)

  This is the implementation of both write commands and bulk write commands. They are all implemented as one contiguous set since we'd like to cut down on code duplication here.

  **Call shape [`mongoc_bulk_operation_new`](../../docs/core_catalog/bindings/db.lm2#L9313):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulk_operation_new(input_ordered)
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

  Source: [mongoc-bulk-operation.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-30) · [mongoc-bulk-operation.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-130) · [LMX adapter: db.lm2:9306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9306)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d646c94d141c7a8f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulk_operation_set_bypass_document_validation`](../../docs/core_catalog/bindings/db.lm2#L3252)

  **Call shape [`mongoc_bulk_operation_set_bypass_document_validation`](../../docs/core_catalog/bindings/db.lm2#L3252):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulk_operation_set_bypass_document_validation(input_bulk input_bypass)
  ```

  **C implementation:** [mongoc-bulk-operation.c:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-922)

  Source: [mongoc-bulk-operation.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-114) · [LMX adapter: db.lm2:3245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3245) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3245)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_261c79e37674b462).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulk_operation_set_client`](../../docs/core_catalog/bindings/db.lm2#L3264)

  **Call shape [`mongoc_bulk_operation_set_client`](../../docs/core_catalog/bindings/db.lm2#L3264):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulk_operation_set_client(input_bulk input_client)
  ```

  **C implementation:** [mongoc-bulk-operation.c:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-869)

  Source: [mongoc-bulk-operation.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-142) · [LMX adapter: db.lm2:3257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3257) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3257)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_727c53af491e79a0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulk_operation_set_client_session`](../../docs/core_catalog/bindings/db.lm2#L3514)

  **Call shape [`mongoc_bulk_operation_set_client_session`](../../docs/core_catalog/bindings/db.lm2#L3514):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulk_operation_set_client_session(input_bulk input_client_session)
  ```

  **C implementation:** [mongoc-bulk-operation.c:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-890)

  Source: [mongoc-bulk-operation.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-145) · [LMX adapter: db.lm2:3505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3505) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3505)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f920d89027ae3e7d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulk_operation_set_collection`](../../docs/core_catalog/bindings/db.lm2#L3229)

  **Call shape [`mongoc_bulk_operation_set_collection`](../../docs/core_catalog/bindings/db.lm2#L3229):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulk_operation_set_collection(input_bulk input_collection)
  ```

  **C implementation:** [mongoc-bulk-operation.c:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-856)

  Source: [mongoc-bulk-operation.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-139) · [LMX adapter: db.lm2:3222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3222) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3222)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d8ca3110b6656312).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulk_operation_set_comment`](../../docs/core_catalog/bindings/db.lm2#L3487)

  **Call shape [`mongoc_bulk_operation_set_comment`](../../docs/core_catalog/bindings/db.lm2#L3487):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulk_operation_set_comment(input_bulk input_comment)
  ```

  **C implementation:** [mongoc-bulk-operation.c:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-931)

  Source: [mongoc-bulk-operation.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-117) · [LMX adapter: db.lm2:3479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3479) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3479)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d390d1398e1f49d9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulk_operation_set_database`](../../docs/core_catalog/bindings/db.lm2#L3240)

  **Call shape [`mongoc_bulk_operation_set_database`](../../docs/core_catalog/bindings/db.lm2#L3240):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulk_operation_set_database(input_bulk input_database)
  ```

  **C implementation:** [mongoc-bulk-operation.c:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-843)

  Source: [mongoc-bulk-operation.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-136) · [LMX adapter: db.lm2:3233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3233) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3233)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ef3ab6fdaf2acc17).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulk_operation_set_let`](../../docs/core_catalog/bindings/db.lm2#L3306)

  **Call shape [`mongoc_bulk_operation_set_let`](../../docs/core_catalog/bindings/db.lm2#L3306):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulk_operation_set_let(input_bulk input_let)
  ```

  **C implementation:** [mongoc-bulk-operation.c:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-949)

  Source: [mongoc-bulk-operation.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-120) · [LMX adapter: db.lm2:3298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3298) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3298)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6145f68205843ac4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulk_operation_set_server_id`](../../docs/core_catalog/bindings/db.lm2#L3526)

  **Call shape [`mongoc_bulk_operation_set_server_id`](../../docs/core_catalog/bindings/db.lm2#L3526):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulk_operation_set_server_id(input_bulk input_server_id)
  ```

  **C implementation:** [mongoc-bulk-operation.c:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-913)

  Source: [mongoc-bulk-operation.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-149) · [LMX adapter: db.lm2:3519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3519) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3519)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8c35cb7f6eddd875).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulk_operation_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L3500)

  **Call shape [`mongoc_bulk_operation_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L3500):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulk_operation_set_write_concern(input_bulk input_write_concern)
  ```

  **C implementation:** [mongoc-bulk-operation.c:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=en#line-818)

  Source: [mongoc-bulk-operation.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=en#line-133) · [LMX adapter: db.lm2:3492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3492) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=en#line-34) · [LMX adapter: db.lm2:3492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3492)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fd5e8f0740dd04ff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwrite_check_acknowledged`](../../docs/core_catalog/bindings/db.lm2#L3762)

  **Call shape [`mongoc_bulkwrite_check_acknowledged`](../../docs/core_catalog/bindings/db.lm2#L3762):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwrite_check_acknowledged(input_self input_error)
  ```

  **C implementation:** [mongoc-bulkwrite.c:2000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-2000)

  Source: [mongoc-bulkwrite.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-270) · [LMX adapter: db.lm2:3754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3754) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:3754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3754)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_853a96e672956dd4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwrite_destroy`](../../docs/core_catalog/bindings/db.lm2#L11959)

  **Call shape [`mongoc_bulkwrite_destroy`](../../docs/core_catalog/bindings/db.lm2#L11959):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwrite_destroy(input_self)
  ```

  **C implementation:** [mongoc-bulkwrite.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-205)

  Source: [mongoc-bulkwrite.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-285) · [LMX adapter: db.lm2:11955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11955)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d4d47790011352a6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwrite_new`](../../docs/core_catalog/bindings/db.lm2#L9442)

  **Call shape [`mongoc_bulkwrite_new`](../../docs/core_catalog/bindings/db.lm2#L9442):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwrite_new()
  ```

  **C implementation:** [mongoc-bulkwrite.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-195)

  Source: [mongoc-bulkwrite.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-251) · [LMX adapter: db.lm2:9437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9437)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ccef3c435b0490d1).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwrite_serverid`](../../docs/core_catalog/bindings/db.lm2#L3774)

  **Call shape [`mongoc_bulkwrite_serverid`](../../docs/core_catalog/bindings/db.lm2#L3774):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwrite_serverid(input_self input_error)
  ```

  **C implementation:** [mongoc-bulkwrite.c:2021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-2021)

  Source: [mongoc-bulkwrite.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-282) · [LMX adapter: db.lm2:3766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3766) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:3766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3766)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4ff37f26084b0c3a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwrite_set_client`](../../docs/core_catalog/bindings/db.lm2#L3810)

  **Call shape [`mongoc_bulkwrite_set_client`](../../docs/core_catalog/bindings/db.lm2#L3810):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwrite_set_client(input_self input_client)
  ```

  **C implementation:** [mongoc-bulkwrite.c:1497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-1497)

  Source: [mongoc-bulkwrite.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-253) · [LMX adapter: db.lm2:3803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3803) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:3803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3803)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bdf026ea34fa04e3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwrite_set_session`](../../docs/core_catalog/bindings/db.lm2#L3798)

  **Call shape [`mongoc_bulkwrite_set_session`](../../docs/core_catalog/bindings/db.lm2#L3798):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwrite_set_session(input_self input_session)
  ```

  **C implementation:** [mongoc-bulkwrite.c:1517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-1517)

  Source: [mongoc-bulkwrite.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-257) · [LMX adapter: db.lm2:3791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3791) · [mongoc-client-session-private.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session-private.h&lang=en#line-75) · [LMX adapter: db.lm2:3791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3791)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ab217a606c22e443).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwriteopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L11996)

  **Call shape [`mongoc_bulkwriteopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L11996):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwriteopts_destroy(input_self)
  ```

  **C implementation:** [mongoc-bulkwrite.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-131)

  Source: [mongoc-bulkwrite.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-51) · [LMX adapter: db.lm2:11992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11992)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_75fc4a98a1b16607).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwriteopts_new`](../../docs/core_catalog/bindings/db.lm2#L9466)

  **Call shape [`mongoc_bulkwriteopts_new`](../../docs/core_catalog/bindings/db.lm2#L9466):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwriteopts_new()
  ```

  **C implementation:** [mongoc-bulkwrite.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-73)

  Source: [mongoc-bulkwrite.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-29) · [LMX adapter: db.lm2:9461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9461)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_031462bd3a0235d9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwriteopts_set_bypassdocumentvalidation`](../../docs/core_catalog/bindings/db.lm2#L3924)

  **Call shape [`mongoc_bulkwriteopts_set_bypassdocumentvalidation`](../../docs/core_catalog/bindings/db.lm2#L3924):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwriteopts_set_bypassdocumentvalidation(input_self input_bypassdocumentvalidation)
  ```

  **C implementation:** [mongoc-bulkwrite.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-84)

  Source: [mongoc-bulkwrite.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-33) · [LMX adapter: db.lm2:3918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3918)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_97abd6fdf8275fde).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwriteopts_set_comment`](../../docs/core_catalog/bindings/db.lm2#L3979)

  **Call shape [`mongoc_bulkwriteopts_set_comment`](../../docs/core_catalog/bindings/db.lm2#L3979):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwriteopts_set_comment(input_self input_comment)
  ```

  **C implementation:** [mongoc-bulkwrite.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-111)

  Source: [mongoc-bulkwrite.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-39) · [LMX adapter: db.lm2:3972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3972) · [bson-types.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-263) · [LMX adapter: db.lm2:3972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3972)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bda7295dfd2f963a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwriteopts_set_extra`](../../docs/core_catalog/bindings/db.lm2#L3956)

  **Call shape [`mongoc_bulkwriteopts_set_extra`](../../docs/core_catalog/bindings/db.lm2#L3956):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwriteopts_set_extra(input_self input_extra)
  ```

  **C implementation:** [mongoc-bulkwrite.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-118)

  Source: [mongoc-bulkwrite.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-45) · [LMX adapter: db.lm2:3949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3949) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:3949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3949)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ae14598f47eb38c8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwriteopts_set_let`](../../docs/core_catalog/bindings/db.lm2#L3967)

  **Call shape [`mongoc_bulkwriteopts_set_let`](../../docs/core_catalog/bindings/db.lm2#L3967):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwriteopts_set_let(input_self input_let)
  ```

  **C implementation:** [mongoc-bulkwrite.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-90)

  Source: [mongoc-bulkwrite.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-35) · [LMX adapter: db.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3960) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3960)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_76ee49841e33d12a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwriteopts_set_ordered`](../../docs/core_catalog/bindings/db.lm2#L3934)

  **Call shape [`mongoc_bulkwriteopts_set_ordered`](../../docs/core_catalog/bindings/db.lm2#L3934):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwriteopts_set_ordered(input_self input_ordered)
  ```

  **C implementation:** [mongoc-bulkwrite.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-78)

  Source: [mongoc-bulkwrite.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-31) · [LMX adapter: db.lm2:3928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3928)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f811bee5d2cc23d9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwriteopts_set_serverid`](../../docs/core_catalog/bindings/db.lm2#L4002)

  **Call shape [`mongoc_bulkwriteopts_set_serverid`](../../docs/core_catalog/bindings/db.lm2#L4002):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwriteopts_set_serverid(input_self input_serverid)
  ```

  **C implementation:** [mongoc-bulkwrite.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-125)

  Source: [mongoc-bulkwrite.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-49) · [LMX adapter: db.lm2:3996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3996)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_28b07580116c1188).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwriteopts_set_writeconcern`](../../docs/core_catalog/bindings/db.lm2#L3991)

  **Call shape [`mongoc_bulkwriteopts_set_writeconcern`](../../docs/core_catalog/bindings/db.lm2#L3991):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwriteopts_set_writeconcern(input_self input_writeconcern)
  ```

  **C implementation:** [mongoc-bulkwrite.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-97)

  Source: [mongoc-bulkwrite.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-37) · [LMX adapter: db.lm2:3984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3984) · [mongoc-write-concern-private.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern-private.h&lang=en#line-35) · [LMX adapter: db.lm2:3984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3984)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_488fde69f238aafa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_bulkwrite_new`](../../docs/core_catalog/bindings/db.lm2#L12225)

  `mongoc_client_bulkwrite_new` creates a new bulk write operation.

  **Call shape [`mongoc_client_bulkwrite_new`](../../docs/core_catalog/bindings/db.lm2#L12225):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_bulkwrite_new(input_self)
  ```

  **C implementation:** [mongoc-bulkwrite.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-185)

  Source: [mongoc-bulkwrite.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-183) · [mongoc-bulkwrite.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-129) · [LMX adapter: db.lm2:12218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12218)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1f0b083d6a44c8a0).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_create_bulk_operation_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5647)

  **Call shape [`mongoc_collection_create_bulk_operation_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5647):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_create_bulk_operation_with_opts(input_collection input_opts)
  ```

  **C implementation:** [mongoc-collection.c:2185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-2185)

  Source: [mongoc-collection.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-229) · [LMX adapter: db.lm2:5638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5638) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=en#line-33) · [LMX adapter: db.lm2:5638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5638)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_191f5700a820d9ce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)
