# Sessions, transactions and guarantees

Sessions, transactions and guarantees — the MongoDB C Driver library.

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db.document`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| MongoDB C Driver | [Help](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lm2) · [Example](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#example) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L922) | BSON document construction plus MongoDB client APIs. |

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

- [`db.document\mongoc_client_session_abort_transaction`](../../docs/core_catalog/bindings/db.lm2#L4763)

  **Call shape [`mongoc_client_session_abort_transaction`](../../docs/core_catalog/bindings/db.lm2#L4763):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_session_abort_transaction(input_session input_error)
  ```

  **C implementation:** [mongoc-client-session.c:1329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-1329)

  Source: [mongoc-client-session.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=en#line-170) · [LMX adapter: db.lm2:4754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4754) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:4754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4754)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b1968cdfa796bc0c).

  <a id="reading-method-capi_b1968cdfa796bc0c"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

- [`db.document\mongoc_client_session_advance_cluster_time`](../../docs/core_catalog/bindings/db.lm2#L4793)

  **Call shape [`mongoc_client_session_advance_cluster_time`](../../docs/core_catalog/bindings/db.lm2#L4793):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_session_advance_cluster_time(input_session input_cluster_time)
  ```

  **C implementation:** [mongoc-client-session.c:886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-886)

  Source: [mongoc-client-session.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=en#line-128) · [LMX adapter: db.lm2:4785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4785) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:4785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4785)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2188314b631db7ba).

  <a id="reading-method-capi_2188314b631db7ba"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

- [`db.document\mongoc_client_session_advance_operation_time`](../../docs/core_catalog/bindings/db.lm2#L4822)

  **Call shape [`mongoc_client_session_advance_operation_time`](../../docs/core_catalog/bindings/db.lm2#L4822):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_session_advance_operation_time(input_session input_timestamp input_increment)
  ```

  **C implementation:** [mongoc-client-session.c:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-920)

  Source: [mongoc-client-session.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=en#line-145) · [LMX adapter: db.lm2:4814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4814) · [mongoc-client-session-private.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session-private.h&lang=en#line-75) · [LMX adapter: db.lm2:4814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4814)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_eca3d66704460014).

  <a id="reading-method-capi_eca3d66704460014"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

- [`db.document\mongoc_client_session_append`](../../docs/core_catalog/bindings/db.lm2#L1784)

  **Call shape [`mongoc_client_session_append`](../../docs/core_catalog/bindings/db.lm2#L1784):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_session_append(input_client_session input_opts input_error)
  ```

  **C implementation:** [mongoc-client-session.c:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-1654)

  Source: [mongoc-client-session.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=en#line-173) · [LMX adapter: db.lm2:1771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1771) · [mongoc-client-session-private.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session-private.h&lang=en#line-75) · [LMX adapter: db.lm2:1771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1771)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b9eff5b503de5f0e).

  <a id="reading-method-capi_b9eff5b503de5f0e"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

- [`db.document\mongoc_client_session_commit_transaction`](../../docs/core_catalog/bindings/db.lm2#L4780)

  **Call shape [`mongoc_client_session_commit_transaction`](../../docs/core_catalog/bindings/db.lm2#L4780):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_session_commit_transaction(input_session input_reply input_error)
  ```

  **C implementation:** [mongoc-client-session.c:1256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-1256)

  Source: [mongoc-client-session.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=en#line-167) · [LMX adapter: db.lm2:4768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4768) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:4768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4768)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_55808d8d51544a8e).

  <a id="reading-method-capi_55808d8d51544a8e"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

- [`db.document\mongoc_client_session_destroy`](../../docs/core_catalog/bindings/db.lm2#L10944)

  **Call shape [`mongoc_client_session_destroy`](../../docs/core_catalog/bindings/db.lm2#L10944):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_session_destroy(input_session)
  ```

  **C implementation:** [mongoc-client-session.c:1672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-1672)

  Source: [mongoc-client-session.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=en#line-182) · [LMX adapter: db.lm2:10939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10939) · [mongoc-client-session-private.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session-private.h&lang=en#line-75) · [LMX adapter: db.lm2:10939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10939)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5354b988410e5a97).

  <a id="reading-method-capi_5354b988410e5a97"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

- [`db.document\mongoc_client_session_get_client`](../../docs/core_catalog/bindings/db.lm2#L9524)

  **Call shape [`mongoc_client_session_get_client`](../../docs/core_catalog/bindings/db.lm2#L9524):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_session_get_client(input_session)
  ```

  **C implementation:** [mongoc-client-session.c:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-812)

  Source: [mongoc-client-session.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=en#line-116) · [LMX adapter: db.lm2:9518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9518) · [mongoc-client-session-private.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session-private.h&lang=en#line-75) · [LMX adapter: db.lm2:9518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9518)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b23552013be4b0fe).

  <a id="reading-method-capi_b23552013be4b0fe"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

- [`db.document\mongoc_client_session_get_cluster_time`](../../docs/core_catalog/bindings/db.lm2#L9498)

  **Call shape [`mongoc_client_session_get_cluster_time`](../../docs/core_catalog/bindings/db.lm2#L9498):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_session_get_cluster_time(input_session)
  ```

  **C implementation:** [mongoc-client-session.c:838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-838)

  Source: [mongoc-client-session.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=en#line-125) · [LMX adapter: db.lm2:9492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9492) · [mongoc-client-session-private.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session-private.h&lang=en#line-75) · [LMX adapter: db.lm2:9492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9492)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_63cc8ad046424c50).

  <a id="reading-method-capi_63cc8ad046424c50"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

- [`db.document\mongoc_client_session_get_dirty`](../../docs/core_catalog/bindings/db.lm2#L10935)

  **Call shape [`mongoc_client_session_get_dirty`](../../docs/core_catalog/bindings/db.lm2#L10935):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_session_get_dirty(input_session)
  ```

  <a id="worked-capi_27f3286ddb63bf91"></a>
  **LMX example · `mongoc_client_session_get_dirty`**

  Record the answer from `mongoc_client_session_get_dirty` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool db.document\mongo_c_driver\mongoc_client_session_get_dirty(session)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [mongoc-client-session.c:1748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-1748)

  Source: [mongoc-client-session.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=en#line-185) · [LMX adapter: db.lm2:10929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10929) · [mongoc-client-session-private.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session-private.h&lang=en#line-75) · [LMX adapter: db.lm2:10929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10929)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_27f3286ddb63bf91).

  <a id="reading-method-capi_27f3286ddb63bf91"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

- [`db.document\mongoc_client_session_get_lsid`](../../docs/core_catalog/bindings/db.lm2#L9504)

  **Call shape [`mongoc_client_session_get_lsid`](../../docs/core_catalog/bindings/db.lm2#L9504):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_session_get_lsid(input_session)
  ```

  **C implementation:** [mongoc-client-session.c:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-830)

  Source: [mongoc-client-session.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=en#line-122) · [LMX adapter: db.lm2:9492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9492) · [mongoc-client-session-private.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session-private.h&lang=en#line-75) · [LMX adapter: db.lm2:9492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9492)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a82adc46dfda5f3c).

  <a id="reading-method-capi_a82adc46dfda5f3c"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

- [`db.document\mongoc_client_session_get_operation_time`](../../docs/core_catalog/bindings/db.lm2#L1797)

  **Call shape [`mongoc_client_session_get_operation_time`](../../docs/core_catalog/bindings/db.lm2#L1797):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_session_get_operation_time(input_session input_timestamp input_increment)
  ```

  **C implementation:** [mongoc-client-session.c:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-907)

  Source: [mongoc-client-session.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=en#line-131) · [LMX adapter: db.lm2:1789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1789) · [mongoc-client-session-private.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session-private.h&lang=en#line-75) · [LMX adapter: db.lm2:1789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1789)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7199bacefd2517dc).

  <a id="reading-method-capi_7199bacefd2517dc"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

- [`db.document\mongoc_client_session_get_opts`](../../docs/core_catalog/bindings/db.lm2#L9514)

  **Call shape [`mongoc_client_session_get_opts`](../../docs/core_catalog/bindings/db.lm2#L9514):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_session_get_opts(input_session)
  ```

  **C implementation:** [mongoc-client-session.c:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-821)

  Source: [mongoc-client-session.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=en#line-119) · [LMX adapter: db.lm2:9508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9508) · [mongoc-client-session-private.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session-private.h&lang=en#line-75) · [LMX adapter: db.lm2:9508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9508)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f8023833b3af5a1f).

  <a id="reading-method-capi_f8023833b3af5a1f"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

- [`db.document\mongoc_client_session_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L9544)

  **Call shape [`mongoc_client_session_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L9544):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_session_get_server_id(input_session)
  ```

  **C implementation:** [mongoc-client-session.c:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-850)

  Source: [mongoc-client-session.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=en#line-142) · [LMX adapter: db.lm2:9538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9538) · [mongoc-client-session-private.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session-private.h&lang=en#line-75) · [LMX adapter: db.lm2:9538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9538)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_770ccad23d94fe0f).

  <a id="reading-method-capi_770ccad23d94fe0f"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

- [`db.document\mongoc_client_session_get_snapshot_time`](../../docs/core_catalog/bindings/db.lm2#L1814)

  **Call shape [`mongoc_client_session_get_snapshot_time`](../../docs/core_catalog/bindings/db.lm2#L1814):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_session_get_snapshot_time(input_session input_timestamp input_increment input_error)
  ```

  **C implementation:** [mongoc-client-session.c:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-858)

  Source: [mongoc-client-session.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=en#line-136) · [LMX adapter: db.lm2:1802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1802) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:1802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1802)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0d809d0dcbf3edc5).

  <a id="reading-method-capi_0d809d0dcbf3edc5"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

- [`db.document\mongoc_client_session_in_transaction`](../../docs/core_catalog/bindings/db.lm2#L9488)

  **Call shape [`mongoc_client_session_in_transaction`](../../docs/core_catalog/bindings/db.lm2#L9488):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_session_in_transaction(input_session)
  ```

  **C implementation:** [mongoc-client-session.c:1215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-1215)

  Source: [mongoc-client-session.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=en#line-161) · [LMX adapter: db.lm2:9482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9482) · [mongoc-client-session-private.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session-private.h&lang=en#line-75) · [LMX adapter: db.lm2:9482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9482)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3e50b925a7ab0e3a).

  <a id="reading-method-capi_3e50b925a7ab0e3a"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

- [`db.document\mongoc_client_session_start_transaction`](../../docs/core_catalog/bindings/db.lm2#L4809)

  **Call shape [`mongoc_client_session_start_transaction`](../../docs/core_catalog/bindings/db.lm2#L4809):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_session_start_transaction(input_session input_opts input_error)
  ```

  **C implementation:** [mongoc-client-session.c:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-1129)

  Source: [mongoc-client-session.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=en#line-156) · [LMX adapter: db.lm2:4798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4798) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:4798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4798)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fae81350b8cc960c).

  <a id="reading-method-capi_fae81350b8cc960c"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

- [`db.document\mongoc_client_session_with_transaction`](../../docs/core_catalog/bindings/db.lm2#L4749)

  **Call shape [`mongoc_client_session_with_transaction`](../../docs/core_catalog/bindings/db.lm2#L4749):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_session_with_transaction(input_session input_cb input_opts input_ctx input_reply input_error)
  ```

  **C implementation:** [mongoc-client-session.c:968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-968)

  Source: [mongoc-client-session.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=en#line-148) · [LMX adapter: db.lm2:4730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4730) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:4730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4730)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f5bfbd039c9d5efe).

  <a id="reading-method-capi_f5bfbd039c9d5efe"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

- [`db.document\mongoc_client_start_session`](../../docs/core_catalog/bindings/db.lm2#L5237)

  --------------------------------------------------------------------------

  **Result:** A newly allocated mongoc_client_session_t.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_client_start_session`](../../docs/core_catalog/bindings/db.lm2#L5237):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_start_session(input_client input_opts input_error)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_client_start_session --

  Creates a structure to communicate in a session over @client.

  This structure should be freed when the caller is done with it
  using mongoc_client_session_destroy().

  </details>

  **C implementation:** [mongoc-client.c:1281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1281)

  Source: [mongoc-client.c:1261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1261) · [mongoc-client.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-179) · [LMX adapter: db.lm2:5223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5223)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_adfef45c9dc3446b).

  <a id="reading-method-capi_adfef45c9dc3446b"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

### Session and transaction options

| Arguments | Meaning and use |
| --- | --- |
| `session` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `opts`, `txn_opts`, `read_concern`, `read_prefs`, `write_concern` | Session/transaction options or read/write requirements. Configure the object before starting a transaction or attach it to a client/database. |
| `timestamp`, `increment`, `causal_consistency`, `snapshot`, `max_commit_time_ms` | Logical time, causal-consistency/snapshot mode and commit time limit in milliseconds. cb receives callback context ctx when running the transaction. |

- [`db.document\mongoc_session_opts_clone`](../../docs/core_catalog/bindings/db.lm2#L10116)

  **Call shape [`mongoc_session_opts_clone`](../../docs/core_catalog/bindings/db.lm2#L10116):**

  ```lm2
  db.document\mongo_c_driver\mongoc_session_opts_clone(input_opts)
  ```

  **C implementation:** [mongoc-client-session.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-529)

  Source: [mongoc-client-session.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=en#line-110) · [LMX adapter: db.lm2:10111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10111)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_30ef49d36847939f).

  <a id="reading-method-capi_30ef49d36847939f"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

- [`db.document\mongoc_session_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L11320)

  **Call shape [`mongoc_session_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L11320):**

  ```lm2
  db.document\mongo_c_driver\mongoc_session_opts_destroy(input_opts)
  ```

  **C implementation:** [mongoc-client-session.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-545)

  Source: [mongoc-client-session.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=en#line-113) · [LMX adapter: db.lm2:11316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11316)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f0025c40aa2abc4d).

  <a id="reading-method-capi_f0025c40aa2abc4d"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

- [`db.document\mongoc_session_opts_get_causal_consistency`](../../docs/core_catalog/bindings/db.lm2#L10093)

  **Call shape [`mongoc_session_opts_get_causal_consistency`](../../docs/core_catalog/bindings/db.lm2#L10093):**

  ```lm2
  db.document\mongo_c_driver\mongoc_session_opts_get_causal_consistency(input_opts)
  ```

  **C implementation:** [mongoc-client-session.c:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-380)

  Source: [mongoc-client-session.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=en#line-86) · [LMX adapter: db.lm2:10088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10088)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e841d426c228b1a7).

  <a id="reading-method-capi_e841d426c228b1a7"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

- [`db.document\mongoc_session_opts_get_default_transaction_opts`](../../docs/core_catalog/bindings/db.lm2#L10107)

  **Call shape [`mongoc_session_opts_get_default_transaction_opts`](../../docs/core_catalog/bindings/db.lm2#L10107):**

  ```lm2
  db.document\mongo_c_driver\mongoc_session_opts_get_default_transaction_opts(input_opts)
  ```

  **C implementation:** [mongoc-client-session.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-492)

  Source: [mongoc-client-session.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=en#line-104) · [LMX adapter: db.lm2:10102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10102)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1733bcd4872a71de).

  <a id="reading-method-capi_1733bcd4872a71de"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

- [`db.document\mongoc_session_opts_get_snapshot`](../../docs/core_catalog/bindings/db.lm2#L10098)

  **Call shape [`mongoc_session_opts_get_snapshot`](../../docs/core_catalog/bindings/db.lm2#L10098):**

  ```lm2
  db.document\mongo_c_driver\mongoc_session_opts_get_snapshot(input_opts)
  ```

  <a id="worked-capi_9f3326b44fc5f719"></a>
  **LMX example · `mongoc_session_opts_get_snapshot`**

  Record the answer from `mongoc_session_opts_get_snapshot` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool db.document\mongo_c_driver\mongoc_session_opts_get_snapshot(opts)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [mongoc-client-session.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-396)

  Source: [mongoc-client-session.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=en#line-92) · [LMX adapter: db.lm2:10088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10088)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9f3326b44fc5f719).

  <a id="reading-method-capi_9f3326b44fc5f719"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

- [`db.document\mongoc_session_opts_get_snapshot_time`](../../docs/core_catalog/bindings/db.lm2#L1932)

  **Call shape [`mongoc_session_opts_get_snapshot_time`](../../docs/core_catalog/bindings/db.lm2#L1932):**

  ```lm2
  db.document\mongo_c_driver\mongoc_session_opts_get_snapshot_time(input_opts input_timestamp input_increment)
  ```

  **C implementation:** [mongoc-client-session.c:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-444)

  Source: [mongoc-client-session.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=en#line-98) · [LMX adapter: db.lm2:1924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1924)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_092b8b6c6fe5af8d).

  <a id="reading-method-capi_092b8b6c6fe5af8d"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

- [`db.document\mongoc_session_opts_get_transaction_opts`](../../docs/core_catalog/bindings/db.lm2#L9534)

  **Call shape [`mongoc_session_opts_get_transaction_opts`](../../docs/core_catalog/bindings/db.lm2#L9534):**

  ```lm2
  db.document\mongo_c_driver\mongoc_session_opts_get_transaction_opts(input_session)
  ```

  **C implementation:** [mongoc-client-session.c:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-503)

  Source: [mongoc-client-session.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=en#line-107) · [LMX adapter: db.lm2:9528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9528) · [mongoc-client-session-private.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session-private.h&lang=en#line-75) · [LMX adapter: db.lm2:9528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9528)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f5863d54332a10b8).

  <a id="reading-method-capi_f5863d54332a10b8"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

- [`db.document\mongoc_session_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8332)

  **Call shape [`mongoc_session_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8332):**

  ```lm2
  db.document\mongo_c_driver\mongoc_session_opts_new()
  ```

  **C implementation:** [mongoc-client-session.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-463)

  Source: [mongoc-client-session.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=en#line-80) · [LMX adapter: db.lm2:8327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8327)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1356b091817fcee0).

  <a id="reading-method-capi_1356b091817fcee0"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

- [`db.document\mongoc_session_opts_set_causal_consistency`](../../docs/core_catalog/bindings/db.lm2#L7083)

  **Call shape [`mongoc_session_opts_set_causal_consistency`](../../docs/core_catalog/bindings/db.lm2#L7083):**

  ```lm2
  db.document\mongo_c_driver\mongoc_session_opts_set_causal_consistency(input_opts input_causal_consistency)
  ```

  **C implementation:** [mongoc-client-session.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-406)

  Source: [mongoc-client-session.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=en#line-83) · [LMX adapter: db.lm2:7077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7077)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ab10b9f234e6a2ac).

  <a id="reading-method-capi_ab10b9f234e6a2ac"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

- [`db.document\mongoc_session_opts_set_default_transaction_opts`](../../docs/core_catalog/bindings/db.lm2#L7104)

  **Call shape [`mongoc_session_opts_set_default_transaction_opts`](../../docs/core_catalog/bindings/db.lm2#L7104):**

  ```lm2
  db.document\mongo_c_driver\mongoc_session_opts_set_default_transaction_opts(input_opts input_txn_opts)
  ```

  **C implementation:** [mongoc-client-session.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-474)

  Source: [mongoc-client-session.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=en#line-101) · [LMX adapter: db.lm2:7098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7098)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d151fae7db23f3e9).

  <a id="reading-method-capi_d151fae7db23f3e9"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

- [`db.document\mongoc_session_opts_set_snapshot`](../../docs/core_catalog/bindings/db.lm2#L7093)

  **Call shape [`mongoc_session_opts_set_snapshot`](../../docs/core_catalog/bindings/db.lm2#L7093):**

  ```lm2
  db.document\mongo_c_driver\mongoc_session_opts_set_snapshot(input_opts input_snapshot)
  ```

  **C implementation:** [mongoc-client-session.c:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-418)

  Source: [mongoc-client-session.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=en#line-89) · [LMX adapter: db.lm2:7087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7087)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0ed96e91b1dca508).

  <a id="reading-method-capi_0ed96e91b1dca508"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

- [`db.document\mongoc_session_opts_set_snapshot_time`](../../docs/core_catalog/bindings/db.lm2#L7116)

  **Call shape [`mongoc_session_opts_set_snapshot_time`](../../docs/core_catalog/bindings/db.lm2#L7116):**

  ```lm2
  db.document\mongo_c_driver\mongoc_session_opts_set_snapshot_time(input_opts input_timestamp input_increment)
  ```

  **C implementation:** [mongoc-client-session.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-430)

  Source: [mongoc-client-session.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=en#line-95) · [LMX adapter: db.lm2:7109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7109)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_dbc64c4fc3b616a4).

  <a id="reading-method-capi_dbc64c4fc3b616a4"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

- [`db.document\mongoc_transaction_opts_clone`](../../docs/core_catalog/bindings/db.lm2#L10240)

  **Call shape [`mongoc_transaction_opts_clone`](../../docs/core_catalog/bindings/db.lm2#L10240):**

  ```lm2
  db.document\mongo_c_driver\mongoc_transaction_opts_clone(input_opts)
  ```

  **C implementation:** [mongoc-client-session.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-282)

  Source: [mongoc-client-session.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=en#line-50) · [LMX adapter: db.lm2:10235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10235)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_75579f6d65d8c300).

  <a id="reading-method-capi_75579f6d65d8c300"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

- [`db.document\mongoc_transaction_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L11521)

  **Call shape [`mongoc_transaction_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L11521):**

  ```lm2
  db.document\mongo_c_driver\mongoc_transaction_opts_destroy(input_opts)
  ```

  **C implementation:** [mongoc-client-session.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-298)

  Source: [mongoc-client-session.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=en#line-53) · [LMX adapter: db.lm2:11517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11517)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c35b8dc9321e2d0d).

  <a id="reading-method-capi_c35b8dc9321e2d0d"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

- [`db.document\mongoc_transaction_opts_get_max_commit_time_ms`](../../docs/core_catalog/bindings/db.lm2#L11513)

  **Call shape [`mongoc_transaction_opts_get_max_commit_time_ms`](../../docs/core_catalog/bindings/db.lm2#L11513):**

  ```lm2
  db.document\mongo_c_driver\mongoc_transaction_opts_get_max_commit_time_ms(input_opts)
  ```

  **C implementation:** [mongoc-client-session.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-322)

  Source: [mongoc-client-session.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=en#line-59) · [LMX adapter: db.lm2:11508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11508)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2e1efca8e23761bf).

  <a id="reading-method-capi_2e1efca8e23761bf"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

- [`db.document\mongoc_transaction_opts_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L10213)

  **Call shape [`mongoc_transaction_opts_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L10213):**

  ```lm2
  db.document\mongo_c_driver\mongoc_transaction_opts_get_read_concern(input_opts)
  ```

  **C implementation:** [mongoc-client-session.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-339)

  Source: [mongoc-client-session.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=en#line-65) · [LMX adapter: db.lm2:10208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10208)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_76aada975d9827c0).

  <a id="reading-method-capi_76aada975d9827c0"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

- [`db.document\mongoc_transaction_opts_get_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L10222)

  **Call shape [`mongoc_transaction_opts_get_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L10222):**

  ```lm2
  db.document\mongo_c_driver\mongoc_transaction_opts_get_read_prefs(input_opts)
  ```

  **C implementation:** [mongoc-client-session.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-373)

  Source: [mongoc-client-session.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=en#line-77) · [LMX adapter: db.lm2:10217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10217)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b20035cf762650c9).

  <a id="reading-method-capi_b20035cf762650c9"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

- [`db.document\mongoc_transaction_opts_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L10231)

  **Call shape [`mongoc_transaction_opts_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L10231):**

  ```lm2
  db.document\mongo_c_driver\mongoc_transaction_opts_get_write_concern(input_opts)
  ```

  **C implementation:** [mongoc-client-session.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-356)

  Source: [mongoc-client-session.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=en#line-71) · [LMX adapter: db.lm2:10226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10226)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c99962f80a7fb3fa).

  <a id="reading-method-capi_c99962f80a7fb3fa"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

- [`db.document\mongoc_transaction_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8348)

  **Call shape [`mongoc_transaction_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8348):**

  ```lm2
  db.document\mongo_c_driver\mongoc_transaction_opts_new()
  ```

  **C implementation:** [mongoc-client-session.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-271)

  Source: [mongoc-client-session.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=en#line-47) · [LMX adapter: db.lm2:8343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8343)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_07cf12cb7c6412a3).

  <a id="reading-method-capi_07cf12cb7c6412a3"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

- [`db.document\mongoc_transaction_opts_set_max_commit_time_ms`](../../docs/core_catalog/bindings/db.lm2#L7513)

  **Call shape [`mongoc_transaction_opts_set_max_commit_time_ms`](../../docs/core_catalog/bindings/db.lm2#L7513):**

  ```lm2
  db.document\mongo_c_driver\mongoc_transaction_opts_set_max_commit_time_ms(input_opts input_max_commit_time_ms)
  ```

  **C implementation:** [mongoc-client-session.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-314)

  Source: [mongoc-client-session.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=en#line-56) · [LMX adapter: db.lm2:7506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7506)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5b7a60cd5c657f1b).

  <a id="reading-method-capi_5b7a60cd5c657f1b"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

- [`db.document\mongoc_transaction_opts_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L7525)

  **Call shape [`mongoc_transaction_opts_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L7525):**

  ```lm2
  db.document\mongo_c_driver\mongoc_transaction_opts_set_read_concern(input_opts input_read_concern)
  ```

  **C implementation:** [mongoc-client-session.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-330)

  Source: [mongoc-client-session.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=en#line-62) · [LMX adapter: db.lm2:7518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7518) · [mongoc-read-concern-private.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern-private.h&lang=en#line-32) · [LMX adapter: db.lm2:7518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7518)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_38b31a926127d7d0).

  <a id="reading-method-capi_38b31a926127d7d0"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

- [`db.document\mongoc_transaction_opts_set_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L7537)

  **Call shape [`mongoc_transaction_opts_set_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L7537):**

  ```lm2
  db.document\mongo_c_driver\mongoc_transaction_opts_set_read_prefs(input_opts input_read_prefs)
  ```

  **C implementation:** [mongoc-client-session.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-364)

  Source: [mongoc-client-session.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=en#line-74) · [LMX adapter: db.lm2:7530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7530) · [mongoc-read-prefs-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs-private.h&lang=en#line-34) · [LMX adapter: db.lm2:7530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7530)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3d281155cc52648c).

  <a id="reading-method-capi_3d281155cc52648c"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

- [`db.document\mongoc_transaction_opts_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L7549)

  **Call shape [`mongoc_transaction_opts_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L7549):**

  ```lm2
  db.document\mongo_c_driver\mongoc_transaction_opts_set_write_concern(input_opts input_write_concern)
  ```

  **C implementation:** [mongoc-client-session.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-347)

  Source: [mongoc-client-session.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=en#line-68) · [LMX adapter: db.lm2:7542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7542) · [mongoc-write-concern-private.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern-private.h&lang=en#line-35) · [LMX adapter: db.lm2:7542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7542)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fafe8280cd0933a8).

  <a id="reading-method-capi_fafe8280cd0933a8"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

### Read concern

| Arguments | Meaning and use |
| --- | --- |
| `client`, `database` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `read_concern`, `rc` | Session/transaction options or read/write requirements. Configure the object before starting a transaction or attach it to a client/database. |
| `level`, `doc` | Read level, required write acknowledgment or replica selection. Write timeout uses milliseconds; permitted staleness uses seconds. doc receives the settings’ BSON representation. |

- [`db.document\mongoc_client_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L9568)

  --------------------------------------------------------------------------

  **Result:** A mongoc_read_concern_t that should not be modified or freed.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_client_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L9568):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_get_read_concern(input_client)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_client_get_read_concern --

  Fetches the default read concern for @client.

  </details>

  **C implementation:** [mongoc-client.c:1554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1554)

  Source: [mongoc-client.c:1537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1537) · [mongoc-client.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-218) · [LMX adapter: db.lm2:9559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9559)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fa7d55900f7860d6).

  <a id="reading-method-capi_fa7d55900f7860d6"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L5187)

  --------------------------------------------------------------------------

  **Result:** None.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_client_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L5187):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_set_read_concern(input_client input_read_concern)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_client_set_read_concern --

  Sets the default read concern for @client.

  </details>

  **C implementation:** [mongoc-client.c:1579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1579)

  Source: [mongoc-client.c:1562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1562) · [mongoc-client.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-221) · [LMX adapter: db.lm2:5177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5177)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e482365e3defa3a5).

  <a id="reading-method-capi_e482365e3defa3a5"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_database_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L9719)

  --------------------------------------------------------------------------

  **Result:** A mongoc_read_concern_t that should not be modified or freed.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_database_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L9719):**

  ```lm2
  db.document\mongo_c_driver\mongoc_database_get_read_concern(input_database)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_database_get_read_concern --

  Fetches the read concern for @database.

  </details>

  **C implementation:** [mongoc-database.c:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-520)

  Source: [mongoc-database.c:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-503) · [mongoc-database.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=en#line-131) · [LMX adapter: db.lm2:9710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9710)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_58cab381b953d989).

  <a id="reading-method-capi_58cab381b953d989"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_database_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L6426)

  --------------------------------------------------------------------------

  **Result:** None.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_database_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L6426):**

  ```lm2
  db.document\mongo_c_driver\mongoc_database_set_read_concern(input_database input_read_concern)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_database_set_read_concern --

  Set the default read concern for @database.

  </details>

  **C implementation:** [mongoc-database.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-545)

  Source: [mongoc-database.c:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-528) · [mongoc-database.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=en#line-134) · [LMX adapter: db.lm2:6416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6416)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c227faaa14fe912d).

  <a id="reading-method-capi_c227faaa14fe912d"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_read_concern_append`](../../docs/core_catalog/bindings/db.lm2#L7002)

  mongoc_read_concern_append:

  **Call shape [`mongoc_read_concern_append`](../../docs/core_catalog/bindings/db.lm2#L7002):**

  ```lm2
  db.document\mongo_c_driver\mongoc_read_concern_append(input_read_concern input_doc)
  ```

  **C implementation:** [mongoc-read-concern.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.c&lang=en#line-129)

  Source: [mongoc-read-concern.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.c&lang=en#line-117) · [mongoc-read-concern.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.h&lang=en#line-49) · [LMX adapter: db.lm2:6993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6993)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_acaf6a5cb682181a).

  <a id="reading-method-capi_acaf6a5cb682181a"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_read_concern_copy`](../../docs/core_catalog/bindings/db.lm2#L9905)

  **Call shape [`mongoc_read_concern_copy`](../../docs/core_catalog/bindings/db.lm2#L9905):**

  ```lm2
  db.document\mongo_c_driver\mongoc_read_concern_copy(input_read_concern)
  ```

  **C implementation:** [mongoc-read-concern.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.c&lang=en#line-52)

  Source: [mongoc-read-concern.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.h&lang=en#line-41) · [LMX adapter: db.lm2:9899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9899) · [mongoc-read-concern-private.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern-private.h&lang=en#line-32) · [LMX adapter: db.lm2:9899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9899)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_aa9946a20aeb456b).

  <a id="reading-method-capi_aa9946a20aeb456b"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_read_concern_destroy`](../../docs/core_catalog/bindings/db.lm2#L11281)

  mongoc_read_concern_destroy:

  **Call shape [`mongoc_read_concern_destroy`](../../docs/core_catalog/bindings/db.lm2#L11281):**

  ```lm2
  db.document\mongo_c_driver\mongoc_read_concern_destroy(input_read_concern)
  ```

  **C implementation:** [mongoc-read-concern.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.c&lang=en#line-72)

  Source: [mongoc-read-concern.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.c&lang=en#line-65) · [mongoc-read-concern.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.h&lang=en#line-43) · [LMX adapter: db.lm2:11275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11275)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_632f04f51e4b4889).

  <a id="reading-method-capi_632f04f51e4b4889"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_read_concern_get_level`](../../docs/core_catalog/bindings/db.lm2#L9884)

  **Call shape [`mongoc_read_concern_get_level`](../../docs/core_catalog/bindings/db.lm2#L9884):**

  ```lm2
  db.document\mongo_c_driver\mongoc_read_concern_get_level(input_read_concern)
  ```

  **C implementation:** [mongoc-read-concern.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.c&lang=en#line-83)

  Source: [mongoc-read-concern.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.h&lang=en#line-45) · [LMX adapter: db.lm2:9878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9878) · [mongoc-read-concern-private.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern-private.h&lang=en#line-32) · [LMX adapter: db.lm2:9878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9878)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c5f74ea630cd8b2f).

  <a id="reading-method-capi_c5f74ea630cd8b2f"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_read_concern_is_default`](../../docs/core_catalog/bindings/db.lm2#L9895)

  mongoc_read_concern_is_default:

  **Call shape [`mongoc_read_concern_is_default`](../../docs/core_catalog/bindings/db.lm2#L9895):**

  ```lm2
  db.document\mongo_c_driver\mongoc_read_concern_is_default(input_read_concern)
  ```

  <a id="worked-capi_f105d281b8fd6478"></a>
  **LMX example · `mongoc_read_concern_is_default`**

  Record the answer from `mongoc_read_concern_is_default` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool db.document\mongo_c_driver\mongoc_read_concern_is_default(read_concern)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [mongoc-read-concern.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.c&lang=en#line-153)

  Source: [mongoc-read-concern.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.c&lang=en#line-146) · [mongoc-read-concern.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.h&lang=en#line-51) · [LMX adapter: db.lm2:9888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9888)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f105d281b8fd6478).

  <a id="reading-method-capi_f105d281b8fd6478"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_read_concern_new`](../../docs/core_catalog/bindings/db.lm2#L8324)

  mongoc_read_concern_new:

  **Result:** A newly allocated mongoc_read_concern_t. This should be freed
  with mongoc_read_concern_destroy().

  **Call shape [`mongoc_read_concern_new`](../../docs/core_catalog/bindings/db.lm2#L8324):**

  ```lm2
  db.document\mongo_c_driver\mongoc_read_concern_new()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create a new mongoc_read_concern_t.

  </details>

  **C implementation:** [mongoc-read-concern.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.c&lang=en#line-39)

  Source: [mongoc-read-concern.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.c&lang=en#line-30) · [mongoc-read-concern.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.h&lang=en#line-39) · [LMX adapter: db.lm2:8317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8317)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0545975fead978a5).

  <a id="reading-method-capi_0545975fead978a5"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_read_concern_set_level`](../../docs/core_catalog/bindings/db.lm2#L6988)

  mongoc_read_concern_set_level:

  **Call shape [`mongoc_read_concern_set_level`](../../docs/core_catalog/bindings/db.lm2#L6988):**

  ```lm2
  db.document\mongo_c_driver\mongoc_read_concern_set_level(input_read_concern input_level)
  ```

  **C implementation:** [mongoc-read-concern.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.c&lang=en#line-106)

  Source: [mongoc-read-concern.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.c&lang=en#line-91) · [mongoc-read-concern.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.h&lang=en#line-47) · [LMX adapter: db.lm2:6977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6977)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6143f8da6f1b45e0).

  <a id="reading-method-capi_6143f8da6f1b45e0"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_uri_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L10363)

  **Call shape [`mongoc_uri_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L10363):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_get_read_concern(input_uri)
  ```

  **C implementation:** [mongoc-uri.c:2862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2862)

  Source: [mongoc-uri.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-237) · [LMX adapter: db.lm2:10357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10357) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9d6f2bfaea3f0498).

  <a id="reading-method-capi_9d6f2bfaea3f0498"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_uri_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L7724)

  **Call shape [`mongoc_uri_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L7724):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_set_read_concern(input_uri input_rc)
  ```

  **C implementation:** [mongoc-uri.c:2871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2871)

  Source: [mongoc-uri.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-240) · [LMX adapter: db.lm2:7716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7716) · [mongoc-read-concern-private.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern-private.h&lang=en#line-32) · [LMX adapter: db.lm2:7716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7716)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a2a0ffd2b7f707e3).

  <a id="reading-method-capi_a2a0ffd2b7f707e3"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

### Write concern

| Arguments | Meaning and use |
| --- | --- |
| `client`, `database` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `write_concern`, `wc` | Session/transaction options or read/write requirements. Configure the object before starting a transaction or attach it to a client/database. |
| `wtimeout_msec`, `journal`, `w`, `tag`, `doc` | Read level, required write acknowledgment or replica selection. Write timeout uses milliseconds; permitted staleness uses seconds. doc receives the settings’ BSON representation. |

- [`db.document\mongoc_client_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L9606)

  --------------------------------------------------------------------------

  **Result:** A mongoc_write_concern_t that should not be modified or freed.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_client_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L9606):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_get_write_concern(input_client)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_client_get_write_concern --

  Fetches the default write concern for @client.

  </details>

  **C implementation:** [mongoc-client.c:1499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1499)

  Source: [mongoc-client.c:1482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1482) · [mongoc-client.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-212) · [LMX adapter: db.lm2:9597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9597)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_14b10aff38184498).

  <a id="reading-method-capi_14b10aff38184498"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L5279)

  --------------------------------------------------------------------------

  **Result:** None.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_client_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L5279):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_set_write_concern(input_client input_write_concern)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_client_set_write_concern --

  Sets the default write concern for @client.

  </details>

  **C implementation:** [mongoc-client.c:1524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1524)

  Source: [mongoc-client.c:1507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1507) · [mongoc-client.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-215) · [LMX adapter: db.lm2:5269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5269)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_477c593101e8f9c9).

  <a id="reading-method-capi_477c593101e8f9c9"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_database_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L9742)

  --------------------------------------------------------------------------

  **Result:** A mongoc_write_concern_t that should not be modified or freed.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_database_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L9742):**

  ```lm2
  db.document\mongo_c_driver\mongoc_database_get_write_concern(input_database)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_database_get_write_concern --

  Fetches the write concern for @database.

  </details>

  **C implementation:** [mongoc-database.c:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-577)

  Source: [mongoc-database.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-560) · [mongoc-database.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=en#line-125) · [LMX adapter: db.lm2:9733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9733)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ae9a5d81f703d5bf).

  <a id="reading-method-capi_ae9a5d81f703d5bf"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_database_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L6456)

  --------------------------------------------------------------------------

  **Result:** None.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_database_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L6456):**

  ```lm2
  db.document\mongo_c_driver\mongoc_database_set_write_concern(input_database input_write_concern)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_database_set_write_concern --

  Set the default write concern for @database.

  </details>

  **C implementation:** [mongoc-database.c:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-602)

  Source: [mongoc-database.c:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-585) · [mongoc-database.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=en#line-128) · [LMX adapter: db.lm2:6446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6446)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e68d6d039cafa679).

  <a id="reading-method-capi_e68d6d039cafa679"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_uri_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L10383)

  **Call shape [`mongoc_uri_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L10383):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_get_write_concern(input_uri)
  ```

  **C implementation:** [mongoc-uri.c:2882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2882)

  Source: [mongoc-uri.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-231) · [LMX adapter: db.lm2:10377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10377) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a1e5cccf5122c83a).

  <a id="reading-method-capi_a1e5cccf5122c83a"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_uri_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L7750)

  **Call shape [`mongoc_uri_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L7750):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_set_write_concern(input_uri input_wc)
  ```

  **C implementation:** [mongoc-uri.c:2891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2891)

  Source: [mongoc-uri.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-234) · [LMX adapter: db.lm2:7742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7742) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fff201e7df797ce8).

  <a id="reading-method-capi_fff201e7df797ce8"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_write_concern_append`](../../docs/core_catalog/bindings/db.lm2#L7839)

  mongoc_write_concern_append:

  **Call shape [`mongoc_write_concern_append`](../../docs/core_catalog/bindings/db.lm2#L7839):**

  ```lm2
  db.document\mongo_c_driver\mongoc_write_concern_append(input_write_concern input_doc)
  ```

  **C implementation:** [mongoc-write-concern.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-417)

  Source: [mongoc-write-concern.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-405) · [mongoc-write-concern.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.h&lang=en#line-93) · [LMX adapter: db.lm2:7830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7830)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8de3ae7862fa214e).

  <a id="reading-method-capi_8de3ae7862fa214e"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_write_concern_copy`](../../docs/core_catalog/bindings/db.lm2#L10505)

  **Call shape [`mongoc_write_concern_copy`](../../docs/core_catalog/bindings/db.lm2#L10505):**

  ```lm2
  db.document\mongo_c_driver\mongoc_write_concern_copy(input_write_concern)
  ```

  **C implementation:** [mongoc-write-concern.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-55)

  Source: [mongoc-write-concern.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.h&lang=en#line-42) · [LMX adapter: db.lm2:10499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10499) · [mongoc-write-concern-private.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern-private.h&lang=en#line-35) · [LMX adapter: db.lm2:10499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10499)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_023b1d8e096a3385).

  <a id="reading-method-capi_023b1d8e096a3385"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_write_concern_destroy`](../../docs/core_catalog/bindings/db.lm2#L11542)

  mongoc_write_concern_destroy:

  **Call shape [`mongoc_write_concern_destroy`](../../docs/core_catalog/bindings/db.lm2#L11542):**

  ```lm2
  db.document\mongo_c_driver\mongoc_write_concern_destroy(input_write_concern)
  ```

  **C implementation:** [mongoc-write-concern.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-79)

  Source: [mongoc-write-concern.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-72) · [mongoc-write-concern.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.h&lang=en#line-45) · [LMX adapter: db.lm2:11536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11536)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2b80a53814a73201).

  <a id="reading-method-capi_2b80a53814a73201"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_write_concern_get_journal`](../../docs/core_catalog/bindings/db.lm2#L10460)

  **Call shape [`mongoc_write_concern_get_journal`](../../docs/core_catalog/bindings/db.lm2#L10460):**

  ```lm2
  db.document\mongo_c_driver\mongoc_write_concern_get_journal(input_write_concern)
  ```

  **C implementation:** [mongoc-write-concern.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-89)

  Source: [mongoc-write-concern.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.h&lang=en#line-48) · [LMX adapter: db.lm2:10454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10454) · [mongoc-write-concern-private.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern-private.h&lang=en#line-35) · [LMX adapter: db.lm2:10454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10454)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_71e1fb4cf0485a7f).

  <a id="reading-method-capi_71e1fb4cf0485a7f"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_write_concern_get_w`](../../docs/core_catalog/bindings/db.lm2#L10434)

  **Call shape [`mongoc_write_concern_get_w`](../../docs/core_catalog/bindings/db.lm2#L10434):**

  ```lm2
  db.document\mongo_c_driver\mongoc_write_concern_get_w(input_write_concern)
  ```

  **C implementation:** [mongoc-write-concern.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-121)

  Source: [mongoc-write-concern.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.h&lang=en#line-57) · [LMX adapter: db.lm2:10428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10428) · [mongoc-write-concern-private.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern-private.h&lang=en#line-35) · [LMX adapter: db.lm2:10428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10428)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bfdb5bbac5890857).

  <a id="reading-method-capi_bfdb5bbac5890857"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_write_concern_get_wmajority`](../../docs/core_catalog/bindings/db.lm2#L10466)

  **Call shape [`mongoc_write_concern_get_wmajority`](../../docs/core_catalog/bindings/db.lm2#L10466):**

  ```lm2
  db.document\mongo_c_driver\mongoc_write_concern_get_wmajority(input_write_concern)
  ```

  **C implementation:** [mongoc-write-concern.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-185)

  Source: [mongoc-write-concern.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.h&lang=en#line-81) · [LMX adapter: db.lm2:10454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10454) · [mongoc-write-concern-private.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern-private.h&lang=en#line-35) · [LMX adapter: db.lm2:10454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10454)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f4cf6eb395b1536b).

  <a id="reading-method-capi_f4cf6eb395b1536b"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_write_concern_get_wtag`](../../docs/core_catalog/bindings/db.lm2#L10424)

  **Call shape [`mongoc_write_concern_get_wtag`](../../docs/core_catalog/bindings/db.lm2#L10424):**

  ```lm2
  db.document\mongo_c_driver\mongoc_write_concern_get_wtag(input_write_concern)
  ```

  **C implementation:** [mongoc-write-concern.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-218)

  Source: [mongoc-write-concern.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.h&lang=en#line-63) · [LMX adapter: db.lm2:10418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10418) · [mongoc-write-concern-private.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern-private.h&lang=en#line-35) · [LMX adapter: db.lm2:10418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10418)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a36859ef4e51b646).

  <a id="reading-method-capi_a36859ef4e51b646"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_write_concern_get_wtimeout`](../../docs/core_catalog/bindings/db.lm2#L10440)

  **Call shape [`mongoc_write_concern_get_wtimeout`](../../docs/core_catalog/bindings/db.lm2#L10440):**

  ```lm2
  db.document\mongo_c_driver\mongoc_write_concern_get_wtimeout(input_write_concern)
  ```

  **C implementation:** [mongoc-write-concern.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-152)

  Source: [mongoc-write-concern.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.h&lang=en#line-69) · [LMX adapter: db.lm2:10428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10428) · [mongoc-write-concern-private.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern-private.h&lang=en#line-35) · [LMX adapter: db.lm2:10428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10428)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ec757b3567286e6a).

  <a id="reading-method-capi_ec757b3567286e6a"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_write_concern_get_wtimeout_int64`](../../docs/core_catalog/bindings/db.lm2#L10450)

  **Call shape [`mongoc_write_concern_get_wtimeout_int64`](../../docs/core_catalog/bindings/db.lm2#L10450):**

  ```lm2
  db.document\mongo_c_driver\mongoc_write_concern_get_wtimeout_int64(input_write_concern)
  ```

  **C implementation:** [mongoc-write-concern.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-158)

  Source: [mongoc-write-concern.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.h&lang=en#line-72) · [LMX adapter: db.lm2:10444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10444) · [mongoc-write-concern-private.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern-private.h&lang=en#line-35) · [LMX adapter: db.lm2:10444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10444)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_35945b59f4dc5025).

  <a id="reading-method-capi_35945b59f4dc5025"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_write_concern_is_acknowledged`](../../docs/core_catalog/bindings/db.lm2#L10474)

  mongoc_write_concern_is_acknowledged:

  **Result:** true if a getlasterror command should be sent.

  **Call shape [`mongoc_write_concern_is_acknowledged`](../../docs/core_catalog/bindings/db.lm2#L10474):**

  ```lm2
  db.document\mongo_c_driver\mongoc_write_concern_is_acknowledged(input_write_concern)
  ```

  **C implementation:** [mongoc-write-concern.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-325)

  Source: [mongoc-write-concern.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-315) · [mongoc-write-concern.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.h&lang=en#line-87) · [LMX adapter: db.lm2:10454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10454)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5396c662d2f7cc2c).

  <a id="reading-method-capi_5396c662d2f7cc2c"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_write_concern_is_default`](../../docs/core_catalog/bindings/db.lm2#L10481)

  mongoc_write_concern_is_default:

  **Call shape [`mongoc_write_concern_is_default`](../../docs/core_catalog/bindings/db.lm2#L10481):**

  ```lm2
  db.document\mongo_c_driver\mongoc_write_concern_is_default(input_write_concern)
  ```

  **C implementation:** [mongoc-write-concern.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-268)

  Source: [mongoc-write-concern.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-260) · [mongoc-write-concern.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.h&lang=en#line-96) · [LMX adapter: db.lm2:10454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10454)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b09e4a1f54800ae3).

  <a id="reading-method-capi_b09e4a1f54800ae3"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_write_concern_is_valid`](../../docs/core_catalog/bindings/db.lm2#L10489)

  mongoc_write_concern_is_valid:

  **Result:** true if the write concern is valid; otherwise false.

  **Call shape [`mongoc_write_concern_is_valid`](../../docs/core_catalog/bindings/db.lm2#L10489):**

  ```lm2
  db.document\mongo_c_driver\mongoc_write_concern_is_valid(input_write_concern)
  ```

  <a id="worked-capi_f7ded853716b9051"></a>
  **LMX example · `mongoc_write_concern_is_valid`**

  Record the answer from `mongoc_write_concern_is_valid` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool db.document\mongo_c_driver\mongoc_write_concern_is_valid(write_concern)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [mongoc-write-concern.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-344)

  Source: [mongoc-write-concern.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-334) · [mongoc-write-concern.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.h&lang=en#line-90) · [LMX adapter: db.lm2:10454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10454)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f7ded853716b9051).

  <a id="reading-method-capi_f7ded853716b9051"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_write_concern_journal_is_set`](../../docs/core_catalog/bindings/db.lm2#L10495)

  **Call shape [`mongoc_write_concern_journal_is_set`](../../docs/core_catalog/bindings/db.lm2#L10495):**

  ```lm2
  db.document\mongo_c_driver\mongoc_write_concern_journal_is_set(input_write_concern)
  ```

  **C implementation:** [mongoc-write-concern.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-96)

  Source: [mongoc-write-concern.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.h&lang=en#line-51) · [LMX adapter: db.lm2:10454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10454) · [mongoc-write-concern-private.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern-private.h&lang=en#line-35) · [LMX adapter: db.lm2:10454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10454)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_06dbeddba5e1901a).

  <a id="reading-method-capi_06dbeddba5e1901a"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_write_concern_new`](../../docs/core_catalog/bindings/db.lm2#L8358)

  mongoc_write_concern_new:

  **Result:** A newly allocated mongoc_write_concern_t. This should be freed
  with mongoc_write_concern_destroy().

  **Call shape [`mongoc_write_concern_new`](../../docs/core_catalog/bindings/db.lm2#L8358):**

  ```lm2
  db.document\mongo_c_driver\mongoc_write_concern_new()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create a new mongoc_write_concern_t.

  </details>

  **C implementation:** [mongoc-write-concern.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-40)

  Source: [mongoc-write-concern.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-31) · [mongoc-write-concern.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.h&lang=en#line-39) · [LMX adapter: db.lm2:8351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8351)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_93a77fb3c20d950d).

  <a id="reading-method-capi_93a77fb3c20d950d"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_write_concern_set_journal`](../../docs/core_catalog/bindings/db.lm2#L7825)

  mongoc_write_concern_set_journal:

  **Call shape [`mongoc_write_concern_set_journal`](../../docs/core_catalog/bindings/db.lm2#L7825):**

  ```lm2
  db.document\mongo_c_driver\mongoc_write_concern_set_journal(input_write_concern input_journal)
  ```

  **C implementation:** [mongoc-write-concern.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-111)

  Source: [mongoc-write-concern.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-102) · [mongoc-write-concern.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.h&lang=en#line-54) · [LMX adapter: db.lm2:7817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7817)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_46e917ab3cfcf621).

  <a id="reading-method-capi_46e917ab3cfcf621"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_write_concern_set_w`](../../docs/core_catalog/bindings/db.lm2#L7777)

  mongoc_write_concern_set_w:

  **Call shape [`mongoc_write_concern_set_w`](../../docs/core_catalog/bindings/db.lm2#L7777):**

  ```lm2
  db.document\mongo_c_driver\mongoc_write_concern_set_w(input_write_concern input_w)
  ```

  **C implementation:** [mongoc-write-concern.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-139)

  Source: [mongoc-write-concern.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-127) · [mongoc-write-concern.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.h&lang=en#line-60) · [LMX adapter: db.lm2:7767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7767)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_83cc99c721b0b730).

  <a id="reading-method-capi_83cc99c721b0b730"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_write_concern_set_wmajority`](../../docs/core_catalog/bindings/db.lm2#L7791)

  mongoc_write_concern_set_wmajority:

  **Call shape [`mongoc_write_concern_set_wmajority`](../../docs/core_catalog/bindings/db.lm2#L7791):**

  ```lm2
  db.document\mongo_c_driver\mongoc_write_concern_set_wmajority(input_write_concern input_wtimeout_msec)
  ```

  **C implementation:** [mongoc-write-concern.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-204)

  Source: [mongoc-write-concern.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-191) · [mongoc-write-concern.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.h&lang=en#line-84) · [LMX adapter: db.lm2:7781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7781)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4ae115f38a2c08e3).

  <a id="reading-method-capi_4ae115f38a2c08e3"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_write_concern_set_wtag`](../../docs/core_catalog/bindings/db.lm2#L7762)

  **Call shape [`mongoc_write_concern_set_wtag`](../../docs/core_catalog/bindings/db.lm2#L7762):**

  ```lm2
  db.document\mongo_c_driver\mongoc_write_concern_set_wtag(input_write_concern input_tag)
  ```

  **C implementation:** [mongoc-write-concern.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-230)

  Source: [mongoc-write-concern.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.h&lang=en#line-66) · [LMX adapter: db.lm2:7755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7755) · [mongoc-write-concern-private.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern-private.h&lang=en#line-35) · [LMX adapter: db.lm2:7755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7755)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0b05e69e796cc4d1).

  <a id="reading-method-capi_0b05e69e796cc4d1"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_write_concern_set_wtimeout`](../../docs/core_catalog/bindings/db.lm2#L7799)

  **Call shape [`mongoc_write_concern_set_wtimeout`](../../docs/core_catalog/bindings/db.lm2#L7799):**

  ```lm2
  db.document\mongo_c_driver\mongoc_write_concern_set_wtimeout(input_write_concern input_wtimeout_msec)
  ```

  **C implementation:** [mongoc-write-concern.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-165)

  Source: [mongoc-write-concern.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.h&lang=en#line-75) · [LMX adapter: db.lm2:7781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7781) · [mongoc-write-concern-private.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern-private.h&lang=en#line-35) · [LMX adapter: db.lm2:7781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7781)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f74de6134c2b7900).

  <a id="reading-method-capi_f74de6134c2b7900"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_write_concern_set_wtimeout_int64`](../../docs/core_catalog/bindings/db.lm2#L7812)

  **Call shape [`mongoc_write_concern_set_wtimeout_int64`](../../docs/core_catalog/bindings/db.lm2#L7812):**

  ```lm2
  db.document\mongo_c_driver\mongoc_write_concern_set_wtimeout_int64(input_write_concern input_wtimeout_msec)
  ```

  **C implementation:** [mongoc-write-concern.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=en#line-171)

  Source: [mongoc-write-concern.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.h&lang=en#line-78) · [LMX adapter: db.lm2:7804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7804) · [mongoc-write-concern-private.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern-private.h&lang=en#line-35) · [LMX adapter: db.lm2:7804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7804)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a6412d94e08fcdc4).

  <a id="reading-method-capi_a6412d94e08fcdc4"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

### Read preferences

| Arguments | Meaning and use |
| --- | --- |
| `client`, `database` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `read_prefs`, `prefs` | Session/transaction options or read/write requirements. Configure the object before starting a transaction or attach it to a client/database. |
| `tag`, `tags`, `read_mode`, `mode`, `hedge`, `max_staleness_seconds` | Read level, required write acknowledgment or replica selection. Write timeout uses milliseconds; permitted staleness uses seconds. doc receives the settings’ BSON representation. |

- [`db.document\mongoc_client_get_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L9580)

  --------------------------------------------------------------------------

  **Result:** None.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_client_get_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L9580):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_get_read_prefs(input_client)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_client_get_read_prefs --

  Fetch the default read preferences for @client.

  </details>

  **C implementation:** [mongoc-client.c:1609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1609)

  Source: [mongoc-client.c:1592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1592) · [mongoc-client.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-224) · [LMX adapter: db.lm2:9572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9572)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9faa6924f608c15a).

  <a id="reading-method-capi_9faa6924f608c15a"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_set_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L5202)

  --------------------------------------------------------------------------

  **Result:** None.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_client_set_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L5202):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_set_read_prefs(input_client input_read_prefs)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_client_set_read_prefs --

  Set the default read preferences for @client.

  </details>

  **C implementation:** [mongoc-client.c:1634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1634)

  Source: [mongoc-client.c:1617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1617) · [mongoc-client.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-227) · [LMX adapter: db.lm2:5192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5192)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6db669001f321e49).

  <a id="reading-method-capi_6db669001f321e49"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_database_get_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L9729)

  **Call shape [`mongoc_database_get_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L9729):**

  ```lm2
  db.document\mongo_c_driver\mongoc_database_get_read_prefs(input_database)
  ```

  **C implementation:** [mongoc-database.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-464)

  Source: [mongoc-database.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=en#line-119) · [LMX adapter: db.lm2:9723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9723) · [mongoc-database-private.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database-private.h&lang=en#line-36) · [LMX adapter: db.lm2:9723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9723)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d3bdc7ba1a153b15).

  <a id="reading-method-capi_d3bdc7ba1a153b15"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_database_set_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L6441)

  --------------------------------------------------------------------------

  **Result:** None.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_database_set_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L6441):**

  ```lm2
  db.document\mongo_c_driver\mongoc_database_set_read_prefs(input_database input_read_prefs)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_database_set_read_prefs --

  Sets the default read preferences for @database.

  </details>

  **C implementation:** [mongoc-database.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-488)

  Source: [mongoc-database.c:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-471) · [mongoc-database.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=en#line-122) · [LMX adapter: db.lm2:6431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6431)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1e3e7c19417fcc2a).

  <a id="reading-method-capi_1e3e7c19417fcc2a"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_read_prefs_add_tag`](../../docs/core_catalog/bindings/db.lm2#L7039)

  **Call shape [`mongoc_read_prefs_add_tag`](../../docs/core_catalog/bindings/db.lm2#L7039):**

  ```lm2
  db.document\mongo_c_driver\mongoc_read_prefs_add_tag(input_read_prefs input_tag)
  ```

  **C implementation:** [mongoc-read-prefs.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.c&lang=en#line-82)

  Source: [mongoc-read-prefs.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.h&lang=en#line-72) · [LMX adapter: db.lm2:7031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7031) · [mongoc-read-prefs-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs-private.h&lang=en#line-34) · [LMX adapter: db.lm2:7031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7031)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8c5db5362de5938d).

  <a id="reading-method-capi_8c5db5362de5938d"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_read_prefs_copy`](../../docs/core_catalog/bindings/db.lm2#L9956)

  **Call shape [`mongoc_read_prefs_copy`](../../docs/core_catalog/bindings/db.lm2#L9956):**

  ```lm2
  db.document\mongo_c_driver\mongoc_read_prefs_copy(input_read_prefs)
  ```

  **C implementation:** [mongoc-read-prefs.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.c&lang=en#line-183)

  Source: [mongoc-read-prefs.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.h&lang=en#line-54) · [LMX adapter: db.lm2:9950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9950) · [mongoc-read-prefs-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs-private.h&lang=en#line-34) · [LMX adapter: db.lm2:9950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9950)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8538c81542f84ac6).

  <a id="reading-method-capi_8538c81542f84ac6"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_read_prefs_destroy`](../../docs/core_catalog/bindings/db.lm2#L11291)

  **Call shape [`mongoc_read_prefs_destroy`](../../docs/core_catalog/bindings/db.lm2#L11291):**

  ```lm2
  db.document\mongo_c_driver\mongoc_read_prefs_destroy(input_read_prefs)
  ```

  **C implementation:** [mongoc-read-prefs.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.c&lang=en#line-172)

  Source: [mongoc-read-prefs.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.h&lang=en#line-57) · [LMX adapter: db.lm2:11286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11286) · [mongoc-read-prefs-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs-private.h&lang=en#line-34) · [LMX adapter: db.lm2:11286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11286)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_12d80036c2c92723).

  <a id="reading-method-capi_12d80036c2c92723"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_read_prefs_get_hedge`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3cabf8d54f87447c)

  **Call form `mongoc_read_prefs_get_hedge`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [mongoc-read-prefs.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.c&lang=en#line-124)

  Source: [mongoc-read-prefs.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.h&lang=en#line-81) · [LMX description: databases_mongo_c_driver.lmx:2265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-2265) · [mongoc-read-prefs-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs-private.h&lang=en#line-34) · [LMX description: databases_mongo_c_driver.lmx:2265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-2265)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3cabf8d54f87447c).

  <a id="reading-method-capi_3cabf8d54f87447c"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_read_prefs_get_max_staleness_seconds`](../../docs/core_catalog/bindings/db.lm2#L9916)

  **Call shape [`mongoc_read_prefs_get_max_staleness_seconds`](../../docs/core_catalog/bindings/db.lm2#L9916):**

  ```lm2
  db.document\mongo_c_driver\mongoc_read_prefs_get_max_staleness_seconds(input_read_prefs)
  ```

  **C implementation:** [mongoc-read-prefs.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.c&lang=en#line-106)

  Source: [mongoc-read-prefs.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.h&lang=en#line-75) · [LMX adapter: db.lm2:9910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9910) · [mongoc-read-prefs-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs-private.h&lang=en#line-34) · [LMX adapter: db.lm2:9910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9910)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7b1dbfe57c52e1a9).

  <a id="reading-method-capi_7b1dbfe57c52e1a9"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_read_prefs_get_mode`](../../docs/core_catalog/bindings/db.lm2#L9926)

  **Call shape [`mongoc_read_prefs_get_mode`](../../docs/core_catalog/bindings/db.lm2#L9926):**

  ```lm2
  db.document\mongo_c_driver\mongoc_read_prefs_get_mode(input_read_prefs)
  ```

  **C implementation:** [mongoc-read-prefs.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.c&lang=en#line-42)

  Source: [mongoc-read-prefs.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.h&lang=en#line-60) · [LMX adapter: db.lm2:9920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9920) · [mongoc-read-prefs-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs-private.h&lang=en#line-34) · [LMX adapter: db.lm2:9920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9920)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bd1895c9af548ca1).

  <a id="reading-method-capi_bd1895c9af548ca1"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_read_prefs_get_tags`](../../docs/core_catalog/bindings/db.lm2#L9946)

  **Call shape [`mongoc_read_prefs_get_tags`](../../docs/core_catalog/bindings/db.lm2#L9946):**

  ```lm2
  db.document\mongo_c_driver\mongoc_read_prefs_get_tags(input_read_prefs)
  ```

  **C implementation:** [mongoc-read-prefs.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.c&lang=en#line-59)

  Source: [mongoc-read-prefs.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.h&lang=en#line-66) · [LMX adapter: db.lm2:9940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9940) · [mongoc-read-prefs-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs-private.h&lang=en#line-34) · [LMX adapter: db.lm2:9940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9940)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_701c57a7c51c3208).

  <a id="reading-method-capi_701c57a7c51c3208"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_read_prefs_is_valid`](../../docs/core_catalog/bindings/db.lm2#L9936)

  **Call shape [`mongoc_read_prefs_is_valid`](../../docs/core_catalog/bindings/db.lm2#L9936):**

  ```lm2
  db.document\mongo_c_driver\mongoc_read_prefs_is_valid(input_read_prefs)
  ```

  <a id="worked-capi_3c162ebeb3f361db"></a>
  **LMX example · `mongoc_read_prefs_is_valid`**

  Record the answer from `mongoc_read_prefs_is_valid` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool db.document\mongo_c_driver\mongoc_read_prefs_is_valid(read_prefs)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [mongoc-read-prefs.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.c&lang=en#line-148)

  Source: [mongoc-read-prefs.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.h&lang=en#line-87) · [LMX adapter: db.lm2:9930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9930) · [mongoc-read-prefs-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs-private.h&lang=en#line-34) · [LMX adapter: db.lm2:9930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9930)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3c162ebeb3f361db).

  <a id="reading-method-capi_3c162ebeb3f361db"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_read_prefs_new`](../../docs/core_catalog/bindings/db.lm2#L8013)

  **Call shape [`mongoc_read_prefs_new`](../../docs/core_catalog/bindings/db.lm2#L8013):**

  ```lm2
  db.document\mongo_c_driver\mongoc_read_prefs_new(input_read_mode)
  ```

  **C implementation:** [mongoc-read-prefs.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.c&lang=en#line-27)

  Source: [mongoc-read-prefs.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.h&lang=en#line-51) · [LMX adapter: db.lm2:8008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8008)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ceefae859e567c97).

  <a id="reading-method-capi_ceefae859e567c97"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_read_prefs_set_hedge`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8529bcffcb548468)

  **Call form `mongoc_read_prefs_set_hedge`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [mongoc-read-prefs.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.c&lang=en#line-133)

  Source: [mongoc-read-prefs.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.h&lang=en#line-84) · [LMX description: databases_mongo_c_driver.lmx:2271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-2271) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX description: databases_mongo_c_driver.lmx:2271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-2271)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8529bcffcb548468).

  <a id="reading-method-capi_8529bcffcb548468"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_read_prefs_set_max_staleness_seconds`](../../docs/core_catalog/bindings/db.lm2#L7014)

  **Call shape [`mongoc_read_prefs_set_max_staleness_seconds`](../../docs/core_catalog/bindings/db.lm2#L7014):**

  ```lm2
  db.document\mongo_c_driver\mongoc_read_prefs_set_max_staleness_seconds(input_read_prefs input_max_staleness_seconds)
  ```

  **C implementation:** [mongoc-read-prefs.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.c&lang=en#line-115)

  Source: [mongoc-read-prefs.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.h&lang=en#line-78) · [LMX adapter: db.lm2:7007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7007) · [mongoc-read-prefs-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs-private.h&lang=en#line-34) · [LMX adapter: db.lm2:7007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7007)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_06b590f9cce35f35).

  <a id="reading-method-capi_06b590f9cce35f35"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_read_prefs_set_mode`](../../docs/core_catalog/bindings/db.lm2#L7026)

  **Call shape [`mongoc_read_prefs_set_mode`](../../docs/core_catalog/bindings/db.lm2#L7026):**

  ```lm2
  db.document\mongo_c_driver\mongoc_read_prefs_set_mode(input_read_prefs input_mode)
  ```

  **C implementation:** [mongoc-read-prefs.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.c&lang=en#line-49)

  Source: [mongoc-read-prefs.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.h&lang=en#line-63) · [LMX adapter: db.lm2:7019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7019) · [mongoc-read-prefs-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs-private.h&lang=en#line-34) · [LMX adapter: db.lm2:7019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7019)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f08c8abe86df083d).

  <a id="reading-method-capi_f08c8abe86df083d"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_read_prefs_set_tags`](../../docs/core_catalog/bindings/db.lm2#L7051)

  **Call shape [`mongoc_read_prefs_set_tags`](../../docs/core_catalog/bindings/db.lm2#L7051):**

  ```lm2
  db.document\mongo_c_driver\mongoc_read_prefs_set_tags(input_read_prefs input_tags)
  ```

  **C implementation:** [mongoc-read-prefs.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.c&lang=en#line-67)

  Source: [mongoc-read-prefs.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.h&lang=en#line-69) · [LMX adapter: db.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7043) · [mongoc-read-prefs-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs-private.h&lang=en#line-34) · [LMX adapter: db.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7043)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d63ab2fd82bb48ab).

  <a id="reading-method-capi_d63ab2fd82bb48ab"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_uri_get_read_prefs_t`](../../docs/core_catalog/bindings/db.lm2#L10373)

  **Call shape [`mongoc_uri_get_read_prefs_t`](../../docs/core_catalog/bindings/db.lm2#L10373):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_get_read_prefs_t(input_uri)
  ```

  **C implementation:** [mongoc-uri.c:2842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2842)

  Source: [mongoc-uri.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-225) · [LMX adapter: db.lm2:10367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10367) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_11eb7244c817011b).

  <a id="reading-method-capi_11eb7244c817011b"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_uri_set_read_prefs_t`](../../docs/core_catalog/bindings/db.lm2#L7737)

  **Call shape [`mongoc_uri_set_read_prefs_t`](../../docs/core_catalog/bindings/db.lm2#L7737):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_set_read_prefs_t(input_uri input_prefs)
  ```

  **C implementation:** [mongoc-uri.c:2851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2851)

  Source: [mongoc-uri.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-228) · [LMX adapter: db.lm2:7729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7729) · [mongoc-read-prefs-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs-private.h&lang=en#line-34) · [LMX adapter: db.lm2:7729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7729)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9cce440b5e8a2198).

  <a id="reading-method-capi_9cce440b5e8a2198"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)
