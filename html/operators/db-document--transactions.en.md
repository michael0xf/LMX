# Sessions, transactions and guarantees

Sessions, transactions and guarantees — the MongoDB C Driver library.

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\document`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| MongoDB C Driver | [Help](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lm2) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L959) | BSON document construction plus MongoDB client APIs. |

<a id="purpose-transactions"></a>
## Sessions, transactions and guarantees

A session connects commands and transactions. Read concern specifies requirements for data being read, write concern specifies write acknowledgement, and read preference selects a node for reads.

### Sessions and transaction flow

| Arguments | Meaning and use |
| --- | --- |
| `session`, `client`, `client_session` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error`, `reply` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opts` | Session/transaction options or read/write requirements. Configure the object before starting a transaction or attach it to a client/database. |
| `timestamp`, `increment`, `cluster_time`, `cb`, `ctx` | Logical time, causal-consistency/snapshot mode and commit time limit in milliseconds. cb receives callback context ctx when running the transaction. |

- [`db\document\mongoc_client_session_abort_transaction`](../../docs/core_catalog/bindings/db.lm2#L5435)

  **Call shape [`mongoc_client_session_abort_transaction`](../../docs/core_catalog/bindings/db.lm2#L5435):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_abort_transaction(input_session input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client-session.c:1329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-1329)

  Source: [mongoc-client-session.h:170](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L170) · [error.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/error.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b1968cdfa796bc0c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_session_advance_cluster_time`](../../docs/core_catalog/bindings/db.lm2#L5465)

  **Call shape [`mongoc_client_session_advance_cluster_time`](../../docs/core_catalog/bindings/db.lm2#L5465):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_advance_cluster_time(input_session input_cluster_time)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client-session.c:886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-886)

  Source: [mongoc-client-session.h:128](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L128) · [bson_t.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson_t.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2188314b631db7ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_session_advance_operation_time`](../../docs/core_catalog/bindings/db.lm2#L5495)

  **Call shape [`mongoc_client_session_advance_operation_time`](../../docs/core_catalog/bindings/db.lm2#L5495):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_advance_operation_time(input_session input_timestamp input_increment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client-session.c:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-920)

  Source: [mongoc-client-session.h:145](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L145) · [mongoc-client-session-private.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-client-session-private.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_eca3d66704460014).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_session_append`](../../docs/core_catalog/bindings/db.lm2#L2507)

  **Call shape [`mongoc_client_session_append`](../../docs/core_catalog/bindings/db.lm2#L2507):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_append(input_client_session input_opts input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client-session.c:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-1654)

  Source: [mongoc-client-session.h:173](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L173) · [mongoc-client-session-private.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-client-session-private.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b9eff5b503de5f0e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_session_commit_transaction`](../../docs/core_catalog/bindings/db.lm2#L5452)

  **Call shape [`mongoc_client_session_commit_transaction`](../../docs/core_catalog/bindings/db.lm2#L5452):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_commit_transaction(input_session input_reply input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client-session.c:1256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-1256)

  Source: [mongoc-client-session.h:167](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L167) · [error.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/error.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_55808d8d51544a8e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_session_destroy`](../../docs/core_catalog/bindings/db.lm2#L12506)

  **Call shape [`mongoc_client_session_destroy`](../../docs/core_catalog/bindings/db.lm2#L12506):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_destroy(input_session)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client-session.c:1672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-1672)

  Source: [mongoc-client-session.h:182](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L182) · [mongoc-client-session-private.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-client-session-private.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5354b988410e5a97).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_session_get_client`](../../docs/core_catalog/bindings/db.lm2#L11132)

  **Call shape [`mongoc_client_session_get_client`](../../docs/core_catalog/bindings/db.lm2#L11132):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_get_client(input_session)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client-session.c:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-812)

  Source: [mongoc-client-session.h:116](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L116) · [mongoc-client-session-private.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-client-session-private.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b23552013be4b0fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_session_get_cluster_time`](../../docs/core_catalog/bindings/db.lm2#L11106)

  **Call shape [`mongoc_client_session_get_cluster_time`](../../docs/core_catalog/bindings/db.lm2#L11106):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_get_cluster_time(input_session)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client-session.c:838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-838)

  Source: [mongoc-client-session.h:125](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L125) · [mongoc-client-session-private.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-client-session-private.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_63cc8ad046424c50).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_session_get_dirty`](../../docs/core_catalog/bindings/db.lm2#L12497)

  **Call shape [`mongoc_client_session_get_dirty`](../../docs/core_catalog/bindings/db.lm2#L12497):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_get_dirty(input_session)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client-session.c:1748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-1748)

  Source: [mongoc-client-session.h:185](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L185) · [mongoc-client-session-private.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-client-session-private.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_27f3286ddb63bf91).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_session_get_lsid`](../../docs/core_catalog/bindings/db.lm2#L11112)

  **Call shape [`mongoc_client_session_get_lsid`](../../docs/core_catalog/bindings/db.lm2#L11112):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_get_lsid(input_session)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client-session.c:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-830)

  Source: [mongoc-client-session.h:122](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L122) · [mongoc-client-session-private.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-client-session-private.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a82adc46dfda5f3c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_session_get_operation_time`](../../docs/core_catalog/bindings/db.lm2#L2521)

  **Call shape [`mongoc_client_session_get_operation_time`](../../docs/core_catalog/bindings/db.lm2#L2521):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_get_operation_time(input_session input_timestamp input_increment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client-session.c:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-907)

  Source: [mongoc-client-session.h:131](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L131) · [mongoc-client-session-private.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-client-session-private.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7199bacefd2517dc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_session_get_opts`](../../docs/core_catalog/bindings/db.lm2#L11122)

  **Call shape [`mongoc_client_session_get_opts`](../../docs/core_catalog/bindings/db.lm2#L11122):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_get_opts(input_session)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client-session.c:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-821)

  Source: [mongoc-client-session.h:119](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L119) · [mongoc-client-session-private.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-client-session-private.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f8023833b3af5a1f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_session_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L11152)

  **Call shape [`mongoc_client_session_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L11152):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_get_server_id(input_session)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client-session.c:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-850)

  Source: [mongoc-client-session.h:142](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L142) · [mongoc-client-session-private.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-client-session-private.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_770ccad23d94fe0f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_session_get_snapshot_time`](../../docs/core_catalog/bindings/db.lm2#L2539)

  **Call shape [`mongoc_client_session_get_snapshot_time`](../../docs/core_catalog/bindings/db.lm2#L2539):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_get_snapshot_time(input_session input_timestamp input_increment input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client-session.c:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-858)

  Source: [mongoc-client-session.h:136](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L136) · [error.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/error.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0d809d0dcbf3edc5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_session_in_transaction`](../../docs/core_catalog/bindings/db.lm2#L11096)

  **Call shape [`mongoc_client_session_in_transaction`](../../docs/core_catalog/bindings/db.lm2#L11096):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_in_transaction(input_session)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client-session.c:1215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-1215)

  Source: [mongoc-client-session.h:161](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L161) · [mongoc-client-session-private.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-client-session-private.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3e50b925a7ab0e3a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_session_start_transaction`](../../docs/core_catalog/bindings/db.lm2#L5481)

  **Call shape [`mongoc_client_session_start_transaction`](../../docs/core_catalog/bindings/db.lm2#L5481):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_start_transaction(input_session input_opts input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client-session.c:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-1129)

  Source: [mongoc-client-session.h:156](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L156) · [error.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/error.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fae81350b8cc960c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_session_with_transaction`](../../docs/core_catalog/bindings/db.lm2#L5421)

  **Call shape [`mongoc_client_session_with_transaction`](../../docs/core_catalog/bindings/db.lm2#L5421):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_with_transaction(input_session input_cb input_opts input_ctx input_reply input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client-session.c:968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-968)

  Source: [mongoc-client-session.h:148](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L148) · [error.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/error.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f5bfbd039c9d5efe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_start_session`](../../docs/core_catalog/bindings/db.lm2#L5914)

  --------------------------------------------------------------------------

  **Result:** A newly allocated mongoc_client_session_t.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_client_start_session`](../../docs/core_catalog/bindings/db.lm2#L5914):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_start_session(input_client input_opts input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client.c:1281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1281)

  Source: [mongoc-client.c:1261](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.c#L1261) · [mongoc-client.h:179](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L179)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_adfef45c9dc3446b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Session and transaction options

| Arguments | Meaning and use |
| --- | --- |
| `session` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `opts`, `txn_opts`, `read_concern`, `read_prefs`, `write_concern` | Session/transaction options or read/write requirements. Configure the object before starting a transaction or attach it to a client/database. |
| `timestamp`, `increment`, `causal_consistency`, `snapshot`, `max_commit_time_ms` | Logical time, causal-consistency/snapshot mode and commit time limit in milliseconds. cb receives callback context ctx when running the transaction. |

- [`db\document\mongoc_session_opts_clone`](../../docs/core_catalog/bindings/db.lm2#L11703)

  **Call shape [`mongoc_session_opts_clone`](../../docs/core_catalog/bindings/db.lm2#L11703):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_clone(input_opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client-session.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-529)

  Source: [mongoc-client-session.h:110](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_30ef49d36847939f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_session_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12879)

  **Call shape [`mongoc_session_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12879):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_destroy(input_opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client-session.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-545)

  Source: [mongoc-client-session.h:113](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L113)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f0025c40aa2abc4d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_session_opts_get_causal_consistency`](../../docs/core_catalog/bindings/db.lm2#L11680)

  **Call shape [`mongoc_session_opts_get_causal_consistency`](../../docs/core_catalog/bindings/db.lm2#L11680):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_get_causal_consistency(input_opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client-session.c:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-380)

  Source: [mongoc-client-session.h:86](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e841d426c228b1a7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_session_opts_get_default_transaction_opts`](../../docs/core_catalog/bindings/db.lm2#L11694)

  **Call shape [`mongoc_session_opts_get_default_transaction_opts`](../../docs/core_catalog/bindings/db.lm2#L11694):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_get_default_transaction_opts(input_opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client-session.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-492)

  Source: [mongoc-client-session.h:104](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1733bcd4872a71de).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_session_opts_get_snapshot`](../../docs/core_catalog/bindings/db.lm2#L11685)

  **Call shape [`mongoc_session_opts_get_snapshot`](../../docs/core_catalog/bindings/db.lm2#L11685):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_get_snapshot(input_opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client-session.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-396)

  Source: [mongoc-client-session.h:92](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9f3326b44fc5f719).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_session_opts_get_snapshot_time`](../../docs/core_catalog/bindings/db.lm2#L2656)

  **Call shape [`mongoc_session_opts_get_snapshot_time`](../../docs/core_catalog/bindings/db.lm2#L2656):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_get_snapshot_time(input_opts input_timestamp input_increment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client-session.c:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-444)

  Source: [mongoc-client-session.h:98](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L98)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_092b8b6c6fe5af8d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_session_opts_get_transaction_opts`](../../docs/core_catalog/bindings/db.lm2#L11142)

  **Call shape [`mongoc_session_opts_get_transaction_opts`](../../docs/core_catalog/bindings/db.lm2#L11142):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_get_transaction_opts(input_session)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client-session.c:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-503)

  Source: [mongoc-client-session.h:107](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L107) · [mongoc-client-session-private.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-client-session-private.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f5863d54332a10b8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_session_opts_new`](../../docs/core_catalog/bindings/db.lm2#L10001)

  **Call shape [`mongoc_session_opts_new`](../../docs/core_catalog/bindings/db.lm2#L10001):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_new()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [mongoc-client-session.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-463)

  Source: [mongoc-client-session.h:80](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1356b091817fcee0).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_session_opts_set_causal_consistency`](../../docs/core_catalog/bindings/db.lm2#L7776)

  **Call shape [`mongoc_session_opts_set_causal_consistency`](../../docs/core_catalog/bindings/db.lm2#L7776):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_set_causal_consistency(input_opts input_causal_consistency)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client-session.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-406)

  Source: [mongoc-client-session.h:83](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ab10b9f234e6a2ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_session_opts_set_default_transaction_opts`](../../docs/core_catalog/bindings/db.lm2#L7797)

  **Call shape [`mongoc_session_opts_set_default_transaction_opts`](../../docs/core_catalog/bindings/db.lm2#L7797):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_set_default_transaction_opts(input_opts input_txn_opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client-session.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-474)

  Source: [mongoc-client-session.h:101](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L101)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d151fae7db23f3e9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_session_opts_set_snapshot`](../../docs/core_catalog/bindings/db.lm2#L7786)

  **Call shape [`mongoc_session_opts_set_snapshot`](../../docs/core_catalog/bindings/db.lm2#L7786):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_set_snapshot(input_opts input_snapshot)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client-session.c:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-418)

  Source: [mongoc-client-session.h:89](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0ed96e91b1dca508).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_session_opts_set_snapshot_time`](../../docs/core_catalog/bindings/db.lm2#L7810)

  **Call shape [`mongoc_session_opts_set_snapshot_time`](../../docs/core_catalog/bindings/db.lm2#L7810):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_set_snapshot_time(input_opts input_timestamp input_increment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client-session.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-430)

  Source: [mongoc-client-session.h:95](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_dbc64c4fc3b616a4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_transaction_opts_clone`](../../docs/core_catalog/bindings/db.lm2#L11822)

  **Call shape [`mongoc_transaction_opts_clone`](../../docs/core_catalog/bindings/db.lm2#L11822):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_clone(input_opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client-session.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-282)

  Source: [mongoc-client-session.h:50](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_75579f6d65d8c300).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_transaction_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L13080)

  **Call shape [`mongoc_transaction_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L13080):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_destroy(input_opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client-session.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-298)

  Source: [mongoc-client-session.h:53](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c35b8dc9321e2d0d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_transaction_opts_get_max_commit_time_ms`](../../docs/core_catalog/bindings/db.lm2#L13072)

  **Call shape [`mongoc_transaction_opts_get_max_commit_time_ms`](../../docs/core_catalog/bindings/db.lm2#L13072):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_get_max_commit_time_ms(input_opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client-session.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-322)

  Source: [mongoc-client-session.h:59](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2e1efca8e23761bf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_transaction_opts_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L11795)

  **Call shape [`mongoc_transaction_opts_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L11795):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_get_read_concern(input_opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client-session.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-339)

  Source: [mongoc-client-session.h:65](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_76aada975d9827c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_transaction_opts_get_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L11804)

  **Call shape [`mongoc_transaction_opts_get_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L11804):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_get_read_prefs(input_opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client-session.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-373)

  Source: [mongoc-client-session.h:77](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b20035cf762650c9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_transaction_opts_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L11813)

  **Call shape [`mongoc_transaction_opts_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L11813):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_get_write_concern(input_opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client-session.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-356)

  Source: [mongoc-client-session.h:71](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c99962f80a7fb3fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_transaction_opts_new`](../../docs/core_catalog/bindings/db.lm2#L10017)

  **Call shape [`mongoc_transaction_opts_new`](../../docs/core_catalog/bindings/db.lm2#L10017):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_new()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [mongoc-client-session.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-271)

  Source: [mongoc-client-session.h:47](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_07cf12cb7c6412a3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_transaction_opts_set_max_commit_time_ms`](../../docs/core_catalog/bindings/db.lm2#L8204)

  **Call shape [`mongoc_transaction_opts_set_max_commit_time_ms`](../../docs/core_catalog/bindings/db.lm2#L8204):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_set_max_commit_time_ms(input_opts input_max_commit_time_ms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client-session.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-314)

  Source: [mongoc-client-session.h:56](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5b7a60cd5c657f1b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_transaction_opts_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L8216)

  **Call shape [`mongoc_transaction_opts_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L8216):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_set_read_concern(input_opts input_read_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client-session.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-330)

  Source: [mongoc-client-session.h:62](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L62) · [mongoc-read-concern-private.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-read-concern-private.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_38b31a926127d7d0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_transaction_opts_set_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L8228)

  **Call shape [`mongoc_transaction_opts_set_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L8228):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_set_read_prefs(input_opts input_read_prefs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client-session.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-364)

  Source: [mongoc-client-session.h:74](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L74) · [mongoc-read-prefs-private.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-read-prefs-private.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3d281155cc52648c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_transaction_opts_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L8240)

  **Call shape [`mongoc_transaction_opts_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L8240):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_set_write_concern(input_opts input_write_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client-session.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-347)

  Source: [mongoc-client-session.h:68](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L68) · [mongoc-write-concern-private.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-write-concern-private.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fafe8280cd0933a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Read concern

| Arguments | Meaning and use |
| --- | --- |
| `client`, `database` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `read_concern`, `rc` | Session/transaction options or read/write requirements. Configure the object before starting a transaction or attach it to a client/database. |
| `level`, `doc` | Read level, required write acknowledgment or replica selection. Write timeout uses milliseconds; permitted staleness uses seconds. doc receives the settings’ BSON representation. |

- [`db\document\mongoc_client_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L11176)

  --------------------------------------------------------------------------

  **Result:** A mongoc_read_concern_t that should not be modified or freed.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_client_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L11176):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_get_read_concern(input_client)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client.c:1554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1554)

  Source: [mongoc-client.c:1537](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.c#L1537) · [mongoc-client.h:218](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L218)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fa7d55900f7860d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L5864)

  --------------------------------------------------------------------------

  **Result:** None.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_client_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L5864):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_set_read_concern(input_client input_read_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client.c:1579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1579)

  Source: [mongoc-client.c:1562](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.c#L1562) · [mongoc-client.h:221](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L221)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e482365e3defa3a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L11327)

  --------------------------------------------------------------------------

  **Result:** A mongoc_read_concern_t that should not be modified or freed.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_database_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L11327):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_get_read_concern(input_database)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-database.c:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-520)

  Source: [mongoc-database.c:503](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.c#L503) · [mongoc-database.h:131](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_58cab381b953d989).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L7120)

  --------------------------------------------------------------------------

  **Result:** None.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_database_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L7120):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_set_read_concern(input_database input_read_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-database.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-545)

  Source: [mongoc-database.c:528](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.c#L528) · [mongoc-database.h:134](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c227faaa14fe912d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_read_concern_append`](../../docs/core_catalog/bindings/db.lm2#L7695)

  mongoc_read_concern_append:

  **Call shape [`mongoc_read_concern_append`](../../docs/core_catalog/bindings/db.lm2#L7695):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_concern_append(input_read_concern input_doc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-read-concern.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.c&lang=en#line-129)

  Source: [mongoc-read-concern.c:117](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-concern.c#L117) · [mongoc-read-concern.h:49](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-concern.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_acaf6a5cb682181a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_read_concern_copy`](../../docs/core_catalog/bindings/db.lm2#L11500)

  **Call shape [`mongoc_read_concern_copy`](../../docs/core_catalog/bindings/db.lm2#L11500):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_concern_copy(input_read_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-read-concern.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.c&lang=en#line-52)

  Source: [mongoc-read-concern.h:41](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-concern.h#L41) · [mongoc-read-concern-private.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-read-concern-private.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_aa9946a20aeb456b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_read_concern_destroy`](../../docs/core_catalog/bindings/db.lm2#L12840)

  mongoc_read_concern_destroy:

  **Call shape [`mongoc_read_concern_destroy`](../../docs/core_catalog/bindings/db.lm2#L12840):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_concern_destroy(input_read_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-read-concern.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.c&lang=en#line-72)

  Source: [mongoc-read-concern.c:65](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-concern.c#L65) · [mongoc-read-concern.h:43](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-concern.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_632f04f51e4b4889).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_read_concern_get_level`](../../docs/core_catalog/bindings/db.lm2#L11479)

  **Call shape [`mongoc_read_concern_get_level`](../../docs/core_catalog/bindings/db.lm2#L11479):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_concern_get_level(input_read_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-read-concern.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.c&lang=en#line-83)

  Source: [mongoc-read-concern.h:45](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-concern.h#L45) · [mongoc-read-concern-private.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-read-concern-private.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c5f74ea630cd8b2f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_read_concern_is_default`](../../docs/core_catalog/bindings/db.lm2#L11490)

  mongoc_read_concern_is_default:

  **Call shape [`mongoc_read_concern_is_default`](../../docs/core_catalog/bindings/db.lm2#L11490):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_concern_is_default(input_read_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-read-concern.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.c&lang=en#line-153)

  Source: [mongoc-read-concern.c:146](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-concern.c#L146) · [mongoc-read-concern.h:51](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-concern.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f105d281b8fd6478).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_read_concern_new`](../../docs/core_catalog/bindings/db.lm2#L9993)

  mongoc_read_concern_new:

  **Result:** A newly allocated mongoc_read_concern_t. This should be freed
  with mongoc_read_concern_destroy().

  **Call shape [`mongoc_read_concern_new`](../../docs/core_catalog/bindings/db.lm2#L9993):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_concern_new()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [mongoc-read-concern.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.c&lang=en#line-39)

  Source: [mongoc-read-concern.c:30](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-concern.c#L30) · [mongoc-read-concern.h:39](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-concern.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0545975fead978a5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_read_concern_set_level`](../../docs/core_catalog/bindings/db.lm2#L7681)

  mongoc_read_concern_set_level:

  **Call shape [`mongoc_read_concern_set_level`](../../docs/core_catalog/bindings/db.lm2#L7681):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_concern_set_level(input_read_concern input_level)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-read-concern.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.c&lang=en#line-106)

  Source: [mongoc-read-concern.c:91](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-concern.c#L91) · [mongoc-read-concern.h:47](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-concern.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6143f8da6f1b45e0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L11945)

  **Call shape [`mongoc_uri_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L11945):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_read_concern(input_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-uri.c:2862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2862)

  Source: [mongoc-uri.h:237](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L237) · [mongoc-uri.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.c#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9d6f2bfaea3f0498).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L8416)

  **Call shape [`mongoc_uri_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L8416):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_read_concern(input_uri input_rc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-uri.c:2871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2871)

  Source: [mongoc-uri.h:240](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L240) · [mongoc-read-concern-private.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-read-concern-private.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a2a0ffd2b7f707e3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Write concern

| Arguments | Meaning and use |
| --- | --- |
| `client`, `database` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `write_concern`, `wc` | Session/transaction options or read/write requirements. Configure the object before starting a transaction or attach it to a client/database. |
| `wtimeout_msec`, `journal`, `w`, `tag`, `doc` | Read level, required write acknowledgment or replica selection. Write timeout uses milliseconds; permitted staleness uses seconds. doc receives the settings’ BSON representation. |

- [`db\document\mongoc_client_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L11214)

  --------------------------------------------------------------------------

  **Result:** A mongoc_write_concern_t that should not be modified or freed.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_client_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L11214):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_get_write_concern(input_client)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client.c:1499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1499)

  Source: [mongoc-client.c:1482](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.c#L1482) · [mongoc-client.h:212](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L212)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_14b10aff38184498).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L5954)

  --------------------------------------------------------------------------

  **Result:** None.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_client_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L5954):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_set_write_concern(input_client input_write_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client.c:1524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1524)

  Source: [mongoc-client.c:1507](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.c#L1507) · [mongoc-client.h:215](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L215)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_477c593101e8f9c9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L11350)

  --------------------------------------------------------------------------

  **Result:** A mongoc_write_concern_t that should not be modified or freed.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_database_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L11350):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_get_write_concern(input_database)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-database.c:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-577)

  Source: [mongoc-database.c:560](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.c#L560) · [mongoc-database.h:125](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.h#L125)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ae9a5d81f703d5bf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L7150)

  --------------------------------------------------------------------------

  **Result:** None.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_database_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L7150):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_set_write_concern(input_database input_write_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-database.c:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-602)

  Source: [mongoc-database.c:585](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.c#L585) · [mongoc-database.h:128](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.h#L128)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e68d6d039cafa679).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L11965)

  **Call shape [`mongoc_uri_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L11965):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_write_concern(input_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-uri.c:2882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2882)

  Source: [mongoc-uri.h:231](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L231) · [mongoc-uri.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.c#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a1e5cccf5122c83a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L8442)

  **Call shape [`mongoc_uri_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L8442):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_write_concern(input_uri input_wc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-uri.c:2891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2891)

  Source: [mongoc-uri.h:234](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L234) · [mongoc-uri.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.c#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fff201e7df797ce8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_write_concern_append`](../../docs/core_catalog/bindings/db.lm2#L8529)

  mongoc_write_concern_append:

  **Call shape [`mongoc_write_concern_append`](../../docs/core_catalog/bindings/db.lm2#L8529):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_append(input_write_concern input_doc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-write-concern.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-417)

  Source: [mongoc-write-concern.c:405](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.c#L405) · [mongoc-write-concern.h:93](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L93)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8de3ae7862fa214e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_write_concern_copy`](../../docs/core_catalog/bindings/db.lm2#L12087)

  **Call shape [`mongoc_write_concern_copy`](../../docs/core_catalog/bindings/db.lm2#L12087):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_copy(input_write_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-write-concern.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-55)

  Source: [mongoc-write-concern.h:42](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L42) · [mongoc-write-concern-private.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-write-concern-private.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_023b1d8e096a3385).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_write_concern_destroy`](../../docs/core_catalog/bindings/db.lm2#L13101)

  mongoc_write_concern_destroy:

  **Call shape [`mongoc_write_concern_destroy`](../../docs/core_catalog/bindings/db.lm2#L13101):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_destroy(input_write_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-write-concern.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-79)

  Source: [mongoc-write-concern.c:72](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.c#L72) · [mongoc-write-concern.h:45](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2b80a53814a73201).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_write_concern_get_journal`](../../docs/core_catalog/bindings/db.lm2#L12042)

  **Call shape [`mongoc_write_concern_get_journal`](../../docs/core_catalog/bindings/db.lm2#L12042):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_get_journal(input_write_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-write-concern.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-89)

  Source: [mongoc-write-concern.h:48](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L48) · [mongoc-write-concern-private.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-write-concern-private.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_71e1fb4cf0485a7f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_write_concern_get_w`](../../docs/core_catalog/bindings/db.lm2#L12016)

  **Call shape [`mongoc_write_concern_get_w`](../../docs/core_catalog/bindings/db.lm2#L12016):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_get_w(input_write_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-write-concern.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-121)

  Source: [mongoc-write-concern.h:57](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L57) · [mongoc-write-concern-private.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-write-concern-private.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bfdb5bbac5890857).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_write_concern_get_wmajority`](../../docs/core_catalog/bindings/db.lm2#L12048)

  **Call shape [`mongoc_write_concern_get_wmajority`](../../docs/core_catalog/bindings/db.lm2#L12048):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_get_wmajority(input_write_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-write-concern.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-185)

  Source: [mongoc-write-concern.h:81](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L81) · [mongoc-write-concern-private.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-write-concern-private.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f4cf6eb395b1536b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_write_concern_get_wtag`](../../docs/core_catalog/bindings/db.lm2#L12006)

  **Call shape [`mongoc_write_concern_get_wtag`](../../docs/core_catalog/bindings/db.lm2#L12006):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_get_wtag(input_write_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-write-concern.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-218)

  Source: [mongoc-write-concern.h:63](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L63) · [mongoc-write-concern-private.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-write-concern-private.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a36859ef4e51b646).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_write_concern_get_wtimeout`](../../docs/core_catalog/bindings/db.lm2#L12022)

  **Call shape [`mongoc_write_concern_get_wtimeout`](../../docs/core_catalog/bindings/db.lm2#L12022):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_get_wtimeout(input_write_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-write-concern.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-152)

  Source: [mongoc-write-concern.h:69](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L69) · [mongoc-write-concern-private.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-write-concern-private.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ec757b3567286e6a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_write_concern_get_wtimeout_int64`](../../docs/core_catalog/bindings/db.lm2#L12032)

  **Call shape [`mongoc_write_concern_get_wtimeout_int64`](../../docs/core_catalog/bindings/db.lm2#L12032):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_get_wtimeout_int64(input_write_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-write-concern.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-158)

  Source: [mongoc-write-concern.h:72](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L72) · [mongoc-write-concern-private.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-write-concern-private.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_35945b59f4dc5025).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_write_concern_is_acknowledged`](../../docs/core_catalog/bindings/db.lm2#L12056)

  mongoc_write_concern_is_acknowledged:

  **Result:** true if a getlasterror command should be sent.

  **Call shape [`mongoc_write_concern_is_acknowledged`](../../docs/core_catalog/bindings/db.lm2#L12056):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_is_acknowledged(input_write_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-write-concern.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-325)

  Source: [mongoc-write-concern.c:315](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.c#L315) · [mongoc-write-concern.h:87](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5396c662d2f7cc2c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_write_concern_is_default`](../../docs/core_catalog/bindings/db.lm2#L12063)

  mongoc_write_concern_is_default:

  **Call shape [`mongoc_write_concern_is_default`](../../docs/core_catalog/bindings/db.lm2#L12063):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_is_default(input_write_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-write-concern.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-268)

  Source: [mongoc-write-concern.c:260](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.c#L260) · [mongoc-write-concern.h:96](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L96)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b09e4a1f54800ae3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_write_concern_is_valid`](../../docs/core_catalog/bindings/db.lm2#L12071)

  mongoc_write_concern_is_valid:

  **Result:** true if the write concern is valid; otherwise false.

  **Call shape [`mongoc_write_concern_is_valid`](../../docs/core_catalog/bindings/db.lm2#L12071):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_is_valid(input_write_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-write-concern.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-344)

  Source: [mongoc-write-concern.c:334](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.c#L334) · [mongoc-write-concern.h:90](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f7ded853716b9051).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_write_concern_journal_is_set`](../../docs/core_catalog/bindings/db.lm2#L12077)

  **Call shape [`mongoc_write_concern_journal_is_set`](../../docs/core_catalog/bindings/db.lm2#L12077):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_journal_is_set(input_write_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-write-concern.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-96)

  Source: [mongoc-write-concern.h:51](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L51) · [mongoc-write-concern-private.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-write-concern-private.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_06dbeddba5e1901a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_write_concern_new`](../../docs/core_catalog/bindings/db.lm2#L10027)

  mongoc_write_concern_new:

  **Result:** A newly allocated mongoc_write_concern_t. This should be freed
  with mongoc_write_concern_destroy().

  **Call shape [`mongoc_write_concern_new`](../../docs/core_catalog/bindings/db.lm2#L10027):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_new()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [mongoc-write-concern.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-40)

  Source: [mongoc-write-concern.c:31](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.c#L31) · [mongoc-write-concern.h:39](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_93a77fb3c20d950d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_write_concern_set_journal`](../../docs/core_catalog/bindings/db.lm2#L8515)

  mongoc_write_concern_set_journal:

  **Call shape [`mongoc_write_concern_set_journal`](../../docs/core_catalog/bindings/db.lm2#L8515):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_set_journal(input_write_concern input_journal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-write-concern.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-111)

  Source: [mongoc-write-concern.c:102](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.c#L102) · [mongoc-write-concern.h:54](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_46e917ab3cfcf621).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_write_concern_set_w`](../../docs/core_catalog/bindings/db.lm2#L8469)

  mongoc_write_concern_set_w:

  **Call shape [`mongoc_write_concern_set_w`](../../docs/core_catalog/bindings/db.lm2#L8469):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_set_w(input_write_concern input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-write-concern.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-139)

  Source: [mongoc-write-concern.c:127](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.c#L127) · [mongoc-write-concern.h:60](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_83cc99c721b0b730).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_write_concern_set_wmajority`](../../docs/core_catalog/bindings/db.lm2#L8483)

  mongoc_write_concern_set_wmajority:

  **Call shape [`mongoc_write_concern_set_wmajority`](../../docs/core_catalog/bindings/db.lm2#L8483):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_set_wmajority(input_write_concern input_wtimeout_msec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-write-concern.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-204)

  Source: [mongoc-write-concern.c:191](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.c#L191) · [mongoc-write-concern.h:84](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4ae115f38a2c08e3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_write_concern_set_wtag`](../../docs/core_catalog/bindings/db.lm2#L8454)

  **Call shape [`mongoc_write_concern_set_wtag`](../../docs/core_catalog/bindings/db.lm2#L8454):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_set_wtag(input_write_concern input_tag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-write-concern.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-230)

  Source: [mongoc-write-concern.h:66](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L66) · [mongoc-write-concern-private.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-write-concern-private.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0b05e69e796cc4d1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_write_concern_set_wtimeout`](../../docs/core_catalog/bindings/db.lm2#L8490)

  **Call shape [`mongoc_write_concern_set_wtimeout`](../../docs/core_catalog/bindings/db.lm2#L8490):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_set_wtimeout(input_write_concern input_wtimeout_msec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-write-concern.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-165)

  Source: [mongoc-write-concern.h:75](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L75) · [mongoc-write-concern-private.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-write-concern-private.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f74de6134c2b7900).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_write_concern_set_wtimeout_int64`](../../docs/core_catalog/bindings/db.lm2#L8502)

  **Call shape [`mongoc_write_concern_set_wtimeout_int64`](../../docs/core_catalog/bindings/db.lm2#L8502):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_set_wtimeout_int64(input_write_concern input_wtimeout_msec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-write-concern.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-171)

  Source: [mongoc-write-concern.h:78](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L78) · [mongoc-write-concern-private.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-write-concern-private.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a6412d94e08fcdc4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Read preferences

| Arguments | Meaning and use |
| --- | --- |
| `client`, `database` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `read_prefs`, `prefs` | Session/transaction options or read/write requirements. Configure the object before starting a transaction or attach it to a client/database. |
| `tag`, `tags`, `read_mode`, `mode`, `hedge`, `max_staleness_seconds` | Read level, required write acknowledgment or replica selection. Write timeout uses milliseconds; permitted staleness uses seconds. doc receives the settings’ BSON representation. |

- [`db\document\mongoc_client_get_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L11188)

  --------------------------------------------------------------------------

  **Result:** None.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_client_get_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L11188):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_get_read_prefs(input_client)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client.c:1609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1609)

  Source: [mongoc-client.c:1592](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.c#L1592) · [mongoc-client.h:224](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L224)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9faa6924f608c15a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_set_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L5879)

  --------------------------------------------------------------------------

  **Result:** None.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_client_set_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L5879):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_set_read_prefs(input_client input_read_prefs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client.c:1634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1634)

  Source: [mongoc-client.c:1617](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.c#L1617) · [mongoc-client.h:227](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L227)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6db669001f321e49).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_get_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L11337)

  **Call shape [`mongoc_database_get_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L11337):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_get_read_prefs(input_database)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-database.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-464)

  Source: [mongoc-database.h:119](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.h#L119) · [mongoc-database-private.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-database-private.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d3bdc7ba1a153b15).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_set_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L7135)

  --------------------------------------------------------------------------

  **Result:** None.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_database_set_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L7135):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_set_read_prefs(input_database input_read_prefs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-database.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-488)

  Source: [mongoc-database.c:471](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.c#L471) · [mongoc-database.h:122](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1e3e7c19417fcc2a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_read_prefs_add_tag`](../../docs/core_catalog/bindings/db.lm2#L7732)

  **Call shape [`mongoc_read_prefs_add_tag`](../../docs/core_catalog/bindings/db.lm2#L7732):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_add_tag(input_read_prefs input_tag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-read-prefs.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.c&lang=en#line-82)

  Source: [mongoc-read-prefs.h:72](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L72) · [mongoc-read-prefs-private.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-read-prefs-private.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8c5db5362de5938d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_read_prefs_copy`](../../docs/core_catalog/bindings/db.lm2#L11551)

  **Call shape [`mongoc_read_prefs_copy`](../../docs/core_catalog/bindings/db.lm2#L11551):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_copy(input_read_prefs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-read-prefs.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.c&lang=en#line-183)

  Source: [mongoc-read-prefs.h:54](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L54) · [mongoc-read-prefs-private.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-read-prefs-private.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8538c81542f84ac6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_read_prefs_destroy`](../../docs/core_catalog/bindings/db.lm2#L12850)

  **Call shape [`mongoc_read_prefs_destroy`](../../docs/core_catalog/bindings/db.lm2#L12850):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_destroy(input_read_prefs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-read-prefs.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.c&lang=en#line-172)

  Source: [mongoc-read-prefs.h:57](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L57) · [mongoc-read-prefs-private.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-read-prefs-private.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_12d80036c2c92723).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_read_prefs_get_hedge`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3cabf8d54f87447c)

  **Call form `mongoc_read_prefs_get_hedge`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [mongoc-read-prefs.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.c&lang=en#line-124)

  Source: [mongoc-read-prefs.h:81](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L81) · [mongoc-read-prefs-private.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-read-prefs-private.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3cabf8d54f87447c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_read_prefs_get_max_staleness_seconds`](../../docs/core_catalog/bindings/db.lm2#L11511)

  **Call shape [`mongoc_read_prefs_get_max_staleness_seconds`](../../docs/core_catalog/bindings/db.lm2#L11511):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_get_max_staleness_seconds(input_read_prefs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-read-prefs.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.c&lang=en#line-106)

  Source: [mongoc-read-prefs.h:75](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L75) · [mongoc-read-prefs-private.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-read-prefs-private.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7b1dbfe57c52e1a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_read_prefs_get_mode`](../../docs/core_catalog/bindings/db.lm2#L11521)

  **Call shape [`mongoc_read_prefs_get_mode`](../../docs/core_catalog/bindings/db.lm2#L11521):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_get_mode(input_read_prefs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-read-prefs.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.c&lang=en#line-42)

  Source: [mongoc-read-prefs.h:60](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L60) · [mongoc-read-prefs-private.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-read-prefs-private.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bd1895c9af548ca1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_read_prefs_get_tags`](../../docs/core_catalog/bindings/db.lm2#L11541)

  **Call shape [`mongoc_read_prefs_get_tags`](../../docs/core_catalog/bindings/db.lm2#L11541):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_get_tags(input_read_prefs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-read-prefs.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.c&lang=en#line-59)

  Source: [mongoc-read-prefs.h:66](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L66) · [mongoc-read-prefs-private.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-read-prefs-private.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_701c57a7c51c3208).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_read_prefs_is_valid`](../../docs/core_catalog/bindings/db.lm2#L11531)

  **Call shape [`mongoc_read_prefs_is_valid`](../../docs/core_catalog/bindings/db.lm2#L11531):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_is_valid(input_read_prefs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-read-prefs.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.c&lang=en#line-148)

  Source: [mongoc-read-prefs.h:87](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L87) · [mongoc-read-prefs-private.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-read-prefs-private.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3c162ebeb3f361db).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_read_prefs_new`](../../docs/core_catalog/bindings/db.lm2#L9424)

  **Call shape [`mongoc_read_prefs_new`](../../docs/core_catalog/bindings/db.lm2#L9424):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_new(input_read_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-read-prefs.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.c&lang=en#line-27)

  Source: [mongoc-read-prefs.h:51](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ceefae859e567c97).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_read_prefs_set_hedge`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8529bcffcb548468)

  **Call form `mongoc_read_prefs_set_hedge`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [mongoc-read-prefs.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.c&lang=en#line-133)

  Source: [mongoc-read-prefs.h:84](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L84) · [bson_t.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson_t.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8529bcffcb548468).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_read_prefs_set_max_staleness_seconds`](../../docs/core_catalog/bindings/db.lm2#L7707)

  **Call shape [`mongoc_read_prefs_set_max_staleness_seconds`](../../docs/core_catalog/bindings/db.lm2#L7707):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_set_max_staleness_seconds(input_read_prefs input_max_staleness_seconds)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-read-prefs.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.c&lang=en#line-115)

  Source: [mongoc-read-prefs.h:78](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L78) · [mongoc-read-prefs-private.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-read-prefs-private.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_06b590f9cce35f35).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_read_prefs_set_mode`](../../docs/core_catalog/bindings/db.lm2#L7719)

  **Call shape [`mongoc_read_prefs_set_mode`](../../docs/core_catalog/bindings/db.lm2#L7719):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_set_mode(input_read_prefs input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-read-prefs.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.c&lang=en#line-49)

  Source: [mongoc-read-prefs.h:63](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L63) · [mongoc-read-prefs-private.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-read-prefs-private.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f08c8abe86df083d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_read_prefs_set_tags`](../../docs/core_catalog/bindings/db.lm2#L7744)

  **Call shape [`mongoc_read_prefs_set_tags`](../../docs/core_catalog/bindings/db.lm2#L7744):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_set_tags(input_read_prefs input_tags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-read-prefs.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.c&lang=en#line-67)

  Source: [mongoc-read-prefs.h:69](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L69) · [mongoc-read-prefs-private.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-read-prefs-private.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d63ab2fd82bb48ab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_read_prefs_t`](../../docs/core_catalog/bindings/db.lm2#L11955)

  **Call shape [`mongoc_uri_get_read_prefs_t`](../../docs/core_catalog/bindings/db.lm2#L11955):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_read_prefs_t(input_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-uri.c:2842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2842)

  Source: [mongoc-uri.h:225](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L225) · [mongoc-uri.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.c#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_11eb7244c817011b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_read_prefs_t`](../../docs/core_catalog/bindings/db.lm2#L8429)

  **Call shape [`mongoc_uri_set_read_prefs_t`](../../docs/core_catalog/bindings/db.lm2#L8429):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_read_prefs_t(input_uri input_prefs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-uri.c:2851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2851)

  Source: [mongoc-uri.h:228](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L228) · [mongoc-read-prefs-private.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-read-prefs-private.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9cce440b5e8a2198).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)
