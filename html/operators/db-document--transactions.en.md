# Sessions, transactions and guarantees

Sessions, transactions and guarantees — the MongoDB C Driver library.

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\document`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| MongoDB C Driver | [Help](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lm2) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L769) | BSON document construction plus MongoDB client APIs. |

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

- [`db\document\mongoc_client_session_abort_transaction`](../../docs/core_catalog/bindings/db.lm2#L6492)

  **Call shape [`mongoc_client_session_abort_transaction`](../../docs/core_catalog/bindings/db.lm2#L6492):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_abort_transaction(input_session input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-session.h:170](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L170)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b1968cdfa796bc0c).

- [`db\document\mongoc_client_session_advance_cluster_time`](../../docs/core_catalog/bindings/db.lm2#L6433)

  **Call shape [`mongoc_client_session_advance_cluster_time`](../../docs/core_catalog/bindings/db.lm2#L6433):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_advance_cluster_time(input_session input_cluster_time)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-session.h:128](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L128)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2188314b631db7ba).

- [`db\document\mongoc_client_session_advance_operation_time`](../../docs/core_catalog/bindings/db.lm2#L6480)

  **Call shape [`mongoc_client_session_advance_operation_time`](../../docs/core_catalog/bindings/db.lm2#L6480):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_advance_operation_time(input_session input_timestamp input_increment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-session.h:145](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_eca3d66704460014).

- [`db\document\mongoc_client_session_append`](../../docs/core_catalog/bindings/db.lm2#L3537)

  **Call shape [`mongoc_client_session_append`](../../docs/core_catalog/bindings/db.lm2#L3537):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_append(input_client_session input_opts input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-session.h:173](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L173)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b9eff5b503de5f0e).

- [`db\document\mongoc_client_session_commit_transaction`](../../docs/core_catalog/bindings/db.lm2#L6506)

  **Call shape [`mongoc_client_session_commit_transaction`](../../docs/core_catalog/bindings/db.lm2#L6506):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_commit_transaction(input_session input_reply input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-session.h:167](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L167)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_55808d8d51544a8e).

- [`db\document\mongoc_client_session_destroy`](../../docs/core_catalog/bindings/db.lm2#L9963)

  **Call shape [`mongoc_client_session_destroy`](../../docs/core_catalog/bindings/db.lm2#L9963):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_destroy(input_session)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-session.h:182](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L182)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5354b988410e5a97).

- [`db\document\mongoc_client_session_get_client`](../../docs/core_catalog/bindings/db.lm2#L1968)

  **Call shape [`mongoc_client_session_get_client`](../../docs/core_catalog/bindings/db.lm2#L1968):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_get_client(input_session)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-session.h:116](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L116)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b23552013be4b0fe).

- [`db\document\mongoc_client_session_get_cluster_time`](../../docs/core_catalog/bindings/db.lm2#L1927)

  **Call shape [`mongoc_client_session_get_cluster_time`](../../docs/core_catalog/bindings/db.lm2#L1927):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_get_cluster_time(input_session)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-session.h:125](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L125)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_63cc8ad046424c50).

- [`db\document\mongoc_client_session_get_dirty`](../../docs/core_catalog/bindings/db.lm2#L9955)

  **Call shape [`mongoc_client_session_get_dirty`](../../docs/core_catalog/bindings/db.lm2#L9955):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_get_dirty(input_session)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-session.h:185](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L185)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_27f3286ddb63bf91).

- [`db\document\mongoc_client_session_get_lsid`](../../docs/core_catalog/bindings/db.lm2#L1932)

  **Call shape [`mongoc_client_session_get_lsid`](../../docs/core_catalog/bindings/db.lm2#L1932):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_get_lsid(input_session)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-session.h:122](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a82adc46dfda5f3c).

- [`db\document\mongoc_client_session_get_operation_time`](../../docs/core_catalog/bindings/db.lm2#L3566)

  **Call shape [`mongoc_client_session_get_operation_time`](../../docs/core_catalog/bindings/db.lm2#L3566):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_get_operation_time(input_session input_timestamp input_increment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-session.h:131](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7199bacefd2517dc).

- [`db\document\mongoc_client_session_get_opts`](../../docs/core_catalog/bindings/db.lm2#L1941)

  **Call shape [`mongoc_client_session_get_opts`](../../docs/core_catalog/bindings/db.lm2#L1941):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_get_opts(input_session)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-session.h:119](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f8023833b3af5a1f).

- [`db\document\mongoc_client_session_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L1959)

  **Call shape [`mongoc_client_session_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L1959):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_get_server_id(input_session)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-session.h:142](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L142)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_770ccad23d94fe0f).

- [`db\document\mongoc_client_session_get_snapshot_time`](../../docs/core_catalog/bindings/db.lm2#L3553)

  **Call shape [`mongoc_client_session_get_snapshot_time`](../../docs/core_catalog/bindings/db.lm2#L3553):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_get_snapshot_time(input_session input_timestamp input_increment input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-session.h:136](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L136)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0d809d0dcbf3edc5).

- [`db\document\mongoc_client_session_in_transaction`](../../docs/core_catalog/bindings/db.lm2#L1918)

  **Call shape [`mongoc_client_session_in_transaction`](../../docs/core_catalog/bindings/db.lm2#L1918):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_in_transaction(input_session)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-session.h:161](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3e50b925a7ab0e3a).

- [`db\document\mongoc_client_session_start_transaction`](../../docs/core_catalog/bindings/db.lm2#L6447)

  **Call shape [`mongoc_client_session_start_transaction`](../../docs/core_catalog/bindings/db.lm2#L6447):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_start_transaction(input_session input_opts input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-session.h:156](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L156)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fae81350b8cc960c).

- [`db\document\mongoc_client_session_with_transaction`](../../docs/core_catalog/bindings/db.lm2#L6467)

  **Call shape [`mongoc_client_session_with_transaction`](../../docs/core_catalog/bindings/db.lm2#L6467):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_with_transaction(input_session input_cb input_opts input_ctx input_reply input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-session.h:148](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L148)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f5bfbd039c9d5efe).

- [`db\document\mongoc_client_start_session`](../../docs/core_catalog/bindings/db.lm2#L6825)

  --------------------------------------------------------------------------

  **Result:** A newly allocated mongoc_client_session_t.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_client_start_session`](../../docs/core_catalog/bindings/db.lm2#L6825):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_start_session(input_client input_opts input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client.c:1261](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.c#L1261) · [mongoc-client.h:179](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L179)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_adfef45c9dc3446b).

### Session and transaction options

| Arguments | Meaning and use |
| --- | --- |
| `session` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `opts`, `txn_opts`, `read_concern`, `read_prefs`, `write_concern` | Session/transaction options or read/write requirements. Configure the object before starting a transaction or attach it to a client/database. |
| `timestamp`, `increment`, `causal_consistency`, `snapshot`, `max_commit_time_ms` | Logical time, causal-consistency/snapshot mode and commit time limit in milliseconds. cb receives callback context ctx when running the transaction. |

- [`db\document\mongoc_session_opts_clone`](../../docs/core_catalog/bindings/db.lm2#L2503)

  **Call shape [`mongoc_session_opts_clone`](../../docs/core_catalog/bindings/db.lm2#L2503):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_clone(input_opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-session.h:110](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_30ef49d36847939f).

- [`db\document\mongoc_session_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10323)

  **Call shape [`mongoc_session_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10323):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_destroy(input_opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-session.h:113](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L113)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f0025c40aa2abc4d).

- [`db\document\mongoc_session_opts_get_causal_consistency`](../../docs/core_catalog/bindings/db.lm2#L2480)

  **Call shape [`mongoc_session_opts_get_causal_consistency`](../../docs/core_catalog/bindings/db.lm2#L2480):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_get_causal_consistency(input_opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-session.h:86](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e841d426c228b1a7).

- [`db\document\mongoc_session_opts_get_default_transaction_opts`](../../docs/core_catalog/bindings/db.lm2#L2494)

  **Call shape [`mongoc_session_opts_get_default_transaction_opts`](../../docs/core_catalog/bindings/db.lm2#L2494):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_get_default_transaction_opts(input_opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-session.h:104](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1733bcd4872a71de).

- [`db\document\mongoc_session_opts_get_snapshot`](../../docs/core_catalog/bindings/db.lm2#L2485)

  **Call shape [`mongoc_session_opts_get_snapshot`](../../docs/core_catalog/bindings/db.lm2#L2485):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_get_snapshot(input_opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-session.h:92](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9f3326b44fc5f719).

- [`db\document\mongoc_session_opts_get_snapshot_time`](../../docs/core_catalog/bindings/db.lm2#L3672)

  **Call shape [`mongoc_session_opts_get_snapshot_time`](../../docs/core_catalog/bindings/db.lm2#L3672):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_get_snapshot_time(input_opts input_timestamp input_increment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-session.h:98](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L98)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_092b8b6c6fe5af8d).

- [`db\document\mongoc_session_opts_get_transaction_opts`](../../docs/core_catalog/bindings/db.lm2#L1977)

  **Call shape [`mongoc_session_opts_get_transaction_opts`](../../docs/core_catalog/bindings/db.lm2#L1977):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_get_transaction_opts(input_session)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-session.h:107](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f5863d54332a10b8).

- [`db\document\mongoc_session_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9502)

  **Call shape [`mongoc_session_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9502):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_new()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [mongoc-client-session.h:80](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1356b091817fcee0).

- [`db\document\mongoc_session_opts_set_causal_consistency`](../../docs/core_catalog/bindings/db.lm2#L8474)

  **Call shape [`mongoc_session_opts_set_causal_consistency`](../../docs/core_catalog/bindings/db.lm2#L8474):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_set_causal_consistency(input_opts input_causal_consistency)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-session.h:83](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ab10b9f234e6a2ac).

- [`db\document\mongoc_session_opts_set_default_transaction_opts`](../../docs/core_catalog/bindings/db.lm2#L8495)

  **Call shape [`mongoc_session_opts_set_default_transaction_opts`](../../docs/core_catalog/bindings/db.lm2#L8495):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_set_default_transaction_opts(input_opts input_txn_opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-session.h:101](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L101)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d151fae7db23f3e9).

- [`db\document\mongoc_session_opts_set_snapshot`](../../docs/core_catalog/bindings/db.lm2#L8484)

  **Call shape [`mongoc_session_opts_set_snapshot`](../../docs/core_catalog/bindings/db.lm2#L8484):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_set_snapshot(input_opts input_snapshot)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-session.h:89](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0ed96e91b1dca508).

- [`db\document\mongoc_session_opts_set_snapshot_time`](../../docs/core_catalog/bindings/db.lm2#L8508)

  **Call shape [`mongoc_session_opts_set_snapshot_time`](../../docs/core_catalog/bindings/db.lm2#L8508):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_set_snapshot_time(input_opts input_timestamp input_increment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-session.h:95](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_dbc64c4fc3b616a4).

- [`db\document\mongoc_transaction_opts_clone`](../../docs/core_catalog/bindings/db.lm2#L2622)

  **Call shape [`mongoc_transaction_opts_clone`](../../docs/core_catalog/bindings/db.lm2#L2622):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_clone(input_opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-session.h:50](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_75579f6d65d8c300).

- [`db\document\mongoc_transaction_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10524)

  **Call shape [`mongoc_transaction_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10524):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_destroy(input_opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-session.h:53](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c35b8dc9321e2d0d).

- [`db\document\mongoc_transaction_opts_get_max_commit_time_ms`](../../docs/core_catalog/bindings/db.lm2#L10516)

  **Call shape [`mongoc_transaction_opts_get_max_commit_time_ms`](../../docs/core_catalog/bindings/db.lm2#L10516):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_get_max_commit_time_ms(input_opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-session.h:59](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2e1efca8e23761bf).

- [`db\document\mongoc_transaction_opts_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L2595)

  **Call shape [`mongoc_transaction_opts_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L2595):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_get_read_concern(input_opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-session.h:65](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_76aada975d9827c0).

- [`db\document\mongoc_transaction_opts_get_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L2604)

  **Call shape [`mongoc_transaction_opts_get_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L2604):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_get_read_prefs(input_opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-session.h:77](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b20035cf762650c9).

- [`db\document\mongoc_transaction_opts_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L2613)

  **Call shape [`mongoc_transaction_opts_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L2613):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_get_write_concern(input_opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-session.h:71](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c99962f80a7fb3fa).

- [`db\document\mongoc_transaction_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9518)

  **Call shape [`mongoc_transaction_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9518):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_new()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [mongoc-client-session.h:47](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_07cf12cb7c6412a3).

- [`db\document\mongoc_transaction_opts_set_max_commit_time_ms`](../../docs/core_catalog/bindings/db.lm2#L8897)

  **Call shape [`mongoc_transaction_opts_set_max_commit_time_ms`](../../docs/core_catalog/bindings/db.lm2#L8897):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_set_max_commit_time_ms(input_opts input_max_commit_time_ms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-session.h:56](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5b7a60cd5c657f1b).

- [`db\document\mongoc_transaction_opts_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L8919)

  **Call shape [`mongoc_transaction_opts_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L8919):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_set_read_concern(input_opts input_read_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-session.h:62](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_38b31a926127d7d0).

- [`db\document\mongoc_transaction_opts_set_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L8930)

  **Call shape [`mongoc_transaction_opts_set_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L8930):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_set_read_prefs(input_opts input_read_prefs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-session.h:74](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3d281155cc52648c).

- [`db\document\mongoc_transaction_opts_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L8908)

  **Call shape [`mongoc_transaction_opts_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L8908):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_set_write_concern(input_opts input_write_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-session.h:68](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fafe8280cd0933a8).

### Read concern

| Arguments | Meaning and use |
| --- | --- |
| `client`, `database` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `read_concern`, `rc` | Session/transaction options or read/write requirements. Configure the object before starting a transaction or attach it to a client/database. |
| `level`, `doc` | Read level, required write acknowledgment or replica selection. Write timeout uses milliseconds; permitted staleness uses seconds. doc receives the settings’ BSON representation. |

- [`db\document\mongoc_client_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L1999)

  --------------------------------------------------------------------------

  **Result:** A mongoc_read_concern_t that should not be modified or freed.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_client_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L1999):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_get_read_concern(input_client)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client.c:1537](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.c#L1537) · [mongoc-client.h:218](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L218)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fa7d55900f7860d6).

- [`db\document\mongoc_client_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L6557)

  --------------------------------------------------------------------------

  **Result:** None.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_client_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L6557):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_set_read_concern(input_client input_read_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client.c:1562](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.c#L1562) · [mongoc-client.h:221](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L221)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e482365e3defa3a5).

- [`db\document\mongoc_database_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L2136)

  --------------------------------------------------------------------------

  **Result:** A mongoc_read_concern_t that should not be modified or freed.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_database_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L2136):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_get_read_concern(input_database)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-database.c:503](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.c#L503) · [mongoc-database.h:131](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_58cab381b953d989).

- [`db\document\mongoc_database_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L7767)

  --------------------------------------------------------------------------

  **Result:** None.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_database_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L7767):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_set_read_concern(input_database input_read_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-database.c:528](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.c#L528) · [mongoc-database.h:134](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c227faaa14fe912d).

- [`db\document\mongoc_read_concern_append`](../../docs/core_catalog/bindings/db.lm2#L8399)

  mongoc_read_concern_append:

  **Call shape [`mongoc_read_concern_append`](../../docs/core_catalog/bindings/db.lm2#L8399):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_concern_append(input_read_concern input_doc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-read-concern.c:117](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-concern.c#L117) · [mongoc-read-concern.h:49](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-concern.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_acaf6a5cb682181a).

- [`db\document\mongoc_read_concern_copy`](../../docs/core_catalog/bindings/db.lm2#L2305)

  **Call shape [`mongoc_read_concern_copy`](../../docs/core_catalog/bindings/db.lm2#L2305):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_concern_copy(input_read_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-read-concern.h:41](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-concern.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_aa9946a20aeb456b).

- [`db\document\mongoc_read_concern_destroy`](../../docs/core_catalog/bindings/db.lm2#L10285)

  mongoc_read_concern_destroy:

  **Call shape [`mongoc_read_concern_destroy`](../../docs/core_catalog/bindings/db.lm2#L10285):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_concern_destroy(input_read_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-read-concern.c:65](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-concern.c#L65) · [mongoc-read-concern.h:43](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-concern.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_632f04f51e4b4889).

- [`db\document\mongoc_read_concern_get_level`](../../docs/core_catalog/bindings/db.lm2#L2296)

  **Call shape [`mongoc_read_concern_get_level`](../../docs/core_catalog/bindings/db.lm2#L2296):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_concern_get_level(input_read_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-read-concern.h:45](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-concern.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c5f74ea630cd8b2f).

- [`db\document\mongoc_read_concern_is_default`](../../docs/core_catalog/bindings/db.lm2#L2287)

  mongoc_read_concern_is_default:

  **Call shape [`mongoc_read_concern_is_default`](../../docs/core_catalog/bindings/db.lm2#L2287):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_concern_is_default(input_read_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-read-concern.c:146](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-concern.c#L146) · [mongoc-read-concern.h:51](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-concern.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f105d281b8fd6478).

- [`db\document\mongoc_read_concern_new`](../../docs/core_catalog/bindings/db.lm2#L9494)

  mongoc_read_concern_new:

  **Result:** A newly allocated mongoc_read_concern_t. This should be freed
  with mongoc_read_concern_destroy().

  **Call shape [`mongoc_read_concern_new`](../../docs/core_catalog/bindings/db.lm2#L9494):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_concern_new()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [mongoc-read-concern.c:30](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-concern.c#L30) · [mongoc-read-concern.h:39](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-concern.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0545975fead978a5).

- [`db\document\mongoc_read_concern_set_level`](../../docs/core_catalog/bindings/db.lm2#L8386)

  mongoc_read_concern_set_level:

  **Call shape [`mongoc_read_concern_set_level`](../../docs/core_catalog/bindings/db.lm2#L8386):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_concern_set_level(input_read_concern input_level)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-read-concern.c:91](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-concern.c#L91) · [mongoc-read-concern.h:47](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-concern.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6143f8da6f1b45e0).

- [`db\document\mongoc_uri_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L2728)

  **Call shape [`mongoc_uri_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L2728):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_read_concern(input_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.h:237](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L237)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9d6f2bfaea3f0498).

- [`db\document\mongoc_uri_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L9112)

  **Call shape [`mongoc_uri_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L9112):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_read_concern(input_uri input_rc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.h:240](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L240)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a2a0ffd2b7f707e3).

### Write concern

| Arguments | Meaning and use |
| --- | --- |
| `client`, `database` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `write_concern`, `wc` | Session/transaction options or read/write requirements. Configure the object before starting a transaction or attach it to a client/database. |
| `wtimeout_msec`, `journal`, `w`, `tag`, `doc` | Read level, required write acknowledgment or replica selection. Write timeout uses milliseconds; permitted staleness uses seconds. doc receives the settings’ BSON representation. |

- [`db\document\mongoc_client_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L2034)

  --------------------------------------------------------------------------

  **Result:** A mongoc_write_concern_t that should not be modified or freed.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_client_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L2034):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_get_write_concern(input_client)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client.c:1482](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.c#L1482) · [mongoc-client.h:212](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L212)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_14b10aff38184498).

- [`db\document\mongoc_client_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L6582)

  --------------------------------------------------------------------------

  **Result:** None.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_client_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L6582):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_set_write_concern(input_client input_write_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client.c:1507](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.c#L1507) · [mongoc-client.h:215](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L215)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_477c593101e8f9c9).

- [`db\document\mongoc_database_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L2157)

  --------------------------------------------------------------------------

  **Result:** A mongoc_write_concern_t that should not be modified or freed.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_database_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L2157):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_get_write_concern(input_database)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-database.c:560](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.c#L560) · [mongoc-database.h:125](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.h#L125)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ae9a5d81f703d5bf).

- [`db\document\mongoc_database_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L7618)

  --------------------------------------------------------------------------

  **Result:** None.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_database_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L7618):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_set_write_concern(input_database input_write_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-database.c:585](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.c#L585) · [mongoc-database.h:128](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.h#L128)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e68d6d039cafa679).

- [`db\document\mongoc_uri_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L2746)

  **Call shape [`mongoc_uri_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L2746):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_write_concern(input_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.h:231](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L231)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a1e5cccf5122c83a).

- [`db\document\mongoc_uri_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L9101)

  **Call shape [`mongoc_uri_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L9101):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_write_concern(input_uri input_wc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.h:234](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L234)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fff201e7df797ce8).

- [`db\document\mongoc_write_concern_append`](../../docs/core_catalog/bindings/db.lm2#L9195)

  mongoc_write_concern_append:

  **Call shape [`mongoc_write_concern_append`](../../docs/core_catalog/bindings/db.lm2#L9195):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_append(input_write_concern input_doc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-write-concern.c:405](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.c#L405) · [mongoc-write-concern.h:93](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L93)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8de3ae7862fa214e).

- [`db\document\mongoc_write_concern_copy`](../../docs/core_catalog/bindings/db.lm2#L2856)

  **Call shape [`mongoc_write_concern_copy`](../../docs/core_catalog/bindings/db.lm2#L2856):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_copy(input_write_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-write-concern.h:42](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_023b1d8e096a3385).

- [`db\document\mongoc_write_concern_destroy`](../../docs/core_catalog/bindings/db.lm2#L10544)

  mongoc_write_concern_destroy:

  **Call shape [`mongoc_write_concern_destroy`](../../docs/core_catalog/bindings/db.lm2#L10544):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_destroy(input_write_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-write-concern.c:72](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.c#L72) · [mongoc-write-concern.h:45](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2b80a53814a73201).

- [`db\document\mongoc_write_concern_get_journal`](../../docs/core_catalog/bindings/db.lm2#L2783)

  **Call shape [`mongoc_write_concern_get_journal`](../../docs/core_catalog/bindings/db.lm2#L2783):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_get_journal(input_write_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-write-concern.h:48](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_71e1fb4cf0485a7f).

- [`db\document\mongoc_write_concern_get_w`](../../docs/core_catalog/bindings/db.lm2#L2824)

  **Call shape [`mongoc_write_concern_get_w`](../../docs/core_catalog/bindings/db.lm2#L2824):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_get_w(input_write_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-write-concern.h:57](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bfdb5bbac5890857).

- [`db\document\mongoc_write_concern_get_wmajority`](../../docs/core_catalog/bindings/db.lm2#L2788)

  **Call shape [`mongoc_write_concern_get_wmajority`](../../docs/core_catalog/bindings/db.lm2#L2788):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_get_wmajority(input_write_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-write-concern.h:81](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f4cf6eb395b1536b).

- [`db\document\mongoc_write_concern_get_wtag`](../../docs/core_catalog/bindings/db.lm2#L2847)

  **Call shape [`mongoc_write_concern_get_wtag`](../../docs/core_catalog/bindings/db.lm2#L2847):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_get_wtag(input_write_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-write-concern.h:63](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a36859ef4e51b646).

- [`db\document\mongoc_write_concern_get_wtimeout`](../../docs/core_catalog/bindings/db.lm2#L2829)

  **Call shape [`mongoc_write_concern_get_wtimeout`](../../docs/core_catalog/bindings/db.lm2#L2829):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_get_wtimeout(input_write_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-write-concern.h:69](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ec757b3567286e6a).

- [`db\document\mongoc_write_concern_get_wtimeout_int64`](../../docs/core_catalog/bindings/db.lm2#L2838)

  **Call shape [`mongoc_write_concern_get_wtimeout_int64`](../../docs/core_catalog/bindings/db.lm2#L2838):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_get_wtimeout_int64(input_write_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-write-concern.h:72](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_35945b59f4dc5025).

- [`db\document\mongoc_write_concern_is_acknowledged`](../../docs/core_catalog/bindings/db.lm2#L2795)

  mongoc_write_concern_is_acknowledged:

  **Result:** true if a getlasterror command should be sent.

  **Call shape [`mongoc_write_concern_is_acknowledged`](../../docs/core_catalog/bindings/db.lm2#L2795):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_is_acknowledged(input_write_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-write-concern.c:315](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.c#L315) · [mongoc-write-concern.h:87](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5396c662d2f7cc2c).

- [`db\document\mongoc_write_concern_is_default`](../../docs/core_catalog/bindings/db.lm2#L2802)

  mongoc_write_concern_is_default:

  **Call shape [`mongoc_write_concern_is_default`](../../docs/core_catalog/bindings/db.lm2#L2802):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_is_default(input_write_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-write-concern.c:260](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.c#L260) · [mongoc-write-concern.h:96](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L96)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b09e4a1f54800ae3).

- [`db\document\mongoc_write_concern_is_valid`](../../docs/core_catalog/bindings/db.lm2#L2810)

  mongoc_write_concern_is_valid:

  **Result:** true if the write concern is valid; otherwise false.

  **Call shape [`mongoc_write_concern_is_valid`](../../docs/core_catalog/bindings/db.lm2#L2810):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_is_valid(input_write_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-write-concern.c:334](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.c#L334) · [mongoc-write-concern.h:90](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f7ded853716b9051).

- [`db\document\mongoc_write_concern_journal_is_set`](../../docs/core_catalog/bindings/db.lm2#L2815)

  **Call shape [`mongoc_write_concern_journal_is_set`](../../docs/core_catalog/bindings/db.lm2#L2815):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_journal_is_set(input_write_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-write-concern.h:51](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_06dbeddba5e1901a).

- [`db\document\mongoc_write_concern_new`](../../docs/core_catalog/bindings/db.lm2#L9528)

  mongoc_write_concern_new:

  **Result:** A newly allocated mongoc_write_concern_t. This should be freed
  with mongoc_write_concern_destroy().

  **Call shape [`mongoc_write_concern_new`](../../docs/core_catalog/bindings/db.lm2#L9528):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_new()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [mongoc-write-concern.c:31](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.c#L31) · [mongoc-write-concern.h:39](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_93a77fb3c20d950d).

- [`db\document\mongoc_write_concern_set_journal`](../../docs/core_catalog/bindings/db.lm2#L9125)

  mongoc_write_concern_set_journal:

  **Call shape [`mongoc_write_concern_set_journal`](../../docs/core_catalog/bindings/db.lm2#L9125):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_set_journal(input_write_concern input_journal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-write-concern.c:102](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.c#L102) · [mongoc-write-concern.h:54](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_46e917ab3cfcf621).

- [`db\document\mongoc_write_concern_set_w`](../../docs/core_catalog/bindings/db.lm2#L9139)

  mongoc_write_concern_set_w:

  **Call shape [`mongoc_write_concern_set_w`](../../docs/core_catalog/bindings/db.lm2#L9139):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_set_w(input_write_concern input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-write-concern.c:127](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.c#L127) · [mongoc-write-concern.h:60](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_83cc99c721b0b730).

- [`db\document\mongoc_write_concern_set_wmajority`](../../docs/core_catalog/bindings/db.lm2#L9153)

  mongoc_write_concern_set_wmajority:

  **Call shape [`mongoc_write_concern_set_wmajority`](../../docs/core_catalog/bindings/db.lm2#L9153):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_set_wmajority(input_write_concern input_wtimeout_msec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-write-concern.c:191](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.c#L191) · [mongoc-write-concern.h:84](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4ae115f38a2c08e3).

- [`db\document\mongoc_write_concern_set_wtag`](../../docs/core_catalog/bindings/db.lm2#L9181)

  **Call shape [`mongoc_write_concern_set_wtag`](../../docs/core_catalog/bindings/db.lm2#L9181):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_set_wtag(input_write_concern input_tag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-write-concern.h:66](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0b05e69e796cc4d1).

- [`db\document\mongoc_write_concern_set_wtimeout`](../../docs/core_catalog/bindings/db.lm2#L9159)

  **Call shape [`mongoc_write_concern_set_wtimeout`](../../docs/core_catalog/bindings/db.lm2#L9159):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_set_wtimeout(input_write_concern input_wtimeout_msec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-write-concern.h:75](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f74de6134c2b7900).

- [`db\document\mongoc_write_concern_set_wtimeout_int64`](../../docs/core_catalog/bindings/db.lm2#L9170)

  **Call shape [`mongoc_write_concern_set_wtimeout_int64`](../../docs/core_catalog/bindings/db.lm2#L9170):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_set_wtimeout_int64(input_write_concern input_wtimeout_msec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-write-concern.h:78](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a6412d94e08fcdc4).

### Read preferences

| Arguments | Meaning and use |
| --- | --- |
| `client`, `database` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `read_prefs`, `prefs` | Session/transaction options or read/write requirements. Configure the object before starting a transaction or attach it to a client/database. |
| `tag`, `tags`, `read_mode`, `mode`, `hedge`, `max_staleness_seconds` | Read level, required write acknowledgment or replica selection. Write timeout uses milliseconds; permitted staleness uses seconds. doc receives the settings’ BSON representation. |

- [`db\document\mongoc_client_get_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L2010)

  --------------------------------------------------------------------------

  **Result:** None.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_client_get_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L2010):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_get_read_prefs(input_client)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client.c:1592](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.c#L1592) · [mongoc-client.h:224](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L224)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9faa6924f608c15a).

- [`db\document\mongoc_client_set_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L6742)

  --------------------------------------------------------------------------

  **Result:** None.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_client_set_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L6742):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_set_read_prefs(input_client input_read_prefs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client.c:1617](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.c#L1617) · [mongoc-client.h:227](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L227)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6db669001f321e49).

- [`db\document\mongoc_database_get_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L2145)

  **Call shape [`mongoc_database_get_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L2145):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_get_read_prefs(input_database)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-database.h:119](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d3bdc7ba1a153b15).

- [`db\document\mongoc_database_set_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L7713)

  --------------------------------------------------------------------------

  **Result:** None.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_database_set_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L7713):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_set_read_prefs(input_database input_read_prefs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-database.c:471](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.c#L471) · [mongoc-database.h:122](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1e3e7c19417fcc2a).

- [`db\document\mongoc_read_prefs_add_tag`](../../docs/core_catalog/bindings/db.lm2#L8421)

  **Call shape [`mongoc_read_prefs_add_tag`](../../docs/core_catalog/bindings/db.lm2#L8421):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_add_tag(input_read_prefs input_tag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-read-prefs.h:72](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8c5db5362de5938d).

- [`db\document\mongoc_read_prefs_copy`](../../docs/core_catalog/bindings/db.lm2#L2351)

  **Call shape [`mongoc_read_prefs_copy`](../../docs/core_catalog/bindings/db.lm2#L2351):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_copy(input_read_prefs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-read-prefs.h:54](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8538c81542f84ac6).

- [`db\document\mongoc_read_prefs_destroy`](../../docs/core_catalog/bindings/db.lm2#L10294)

  **Call shape [`mongoc_read_prefs_destroy`](../../docs/core_catalog/bindings/db.lm2#L10294):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_destroy(input_read_prefs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-read-prefs.h:57](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_12d80036c2c92723).

- [`db\document\mongoc_read_prefs_get_hedge`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3cabf8d54f87447c)

  **Call form `mongoc_read_prefs_get_hedge`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  Source: [mongoc-read-prefs.h:81](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3cabf8d54f87447c).

- [`db\document\mongoc_read_prefs_get_max_staleness_seconds`](../../docs/core_catalog/bindings/db.lm2#L2324)

  **Call shape [`mongoc_read_prefs_get_max_staleness_seconds`](../../docs/core_catalog/bindings/db.lm2#L2324):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_get_max_staleness_seconds(input_read_prefs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-read-prefs.h:75](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7b1dbfe57c52e1a9).

- [`db\document\mongoc_read_prefs_get_mode`](../../docs/core_catalog/bindings/db.lm2#L2342)

  **Call shape [`mongoc_read_prefs_get_mode`](../../docs/core_catalog/bindings/db.lm2#L2342):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_get_mode(input_read_prefs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-read-prefs.h:60](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bd1895c9af548ca1).

- [`db\document\mongoc_read_prefs_get_tags`](../../docs/core_catalog/bindings/db.lm2#L2333)

  **Call shape [`mongoc_read_prefs_get_tags`](../../docs/core_catalog/bindings/db.lm2#L2333):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_get_tags(input_read_prefs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-read-prefs.h:66](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_701c57a7c51c3208).

- [`db\document\mongoc_read_prefs_is_valid`](../../docs/core_catalog/bindings/db.lm2#L2315)

  **Call shape [`mongoc_read_prefs_is_valid`](../../docs/core_catalog/bindings/db.lm2#L2315):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_is_valid(input_read_prefs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-read-prefs.h:87](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3c162ebeb3f361db).

- [`db\document\mongoc_read_prefs_new`](../../docs/core_catalog/bindings/db.lm2#L2942)

  **Call shape [`mongoc_read_prefs_new`](../../docs/core_catalog/bindings/db.lm2#L2942):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_new(input_read_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-read-prefs.h:51](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ceefae859e567c97).

- [`db\document\mongoc_read_prefs_set_hedge`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8529bcffcb548468)

  **Call form `mongoc_read_prefs_set_hedge`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  Source: [mongoc-read-prefs.h:84](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8529bcffcb548468).

- [`db\document\mongoc_read_prefs_set_max_staleness_seconds`](../../docs/core_catalog/bindings/db.lm2#L8410)

  **Call shape [`mongoc_read_prefs_set_max_staleness_seconds`](../../docs/core_catalog/bindings/db.lm2#L8410):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_set_max_staleness_seconds(input_read_prefs input_max_staleness_seconds)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-read-prefs.h:78](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_06b590f9cce35f35).

- [`db\document\mongoc_read_prefs_set_mode`](../../docs/core_catalog/bindings/db.lm2#L8442)

  **Call shape [`mongoc_read_prefs_set_mode`](../../docs/core_catalog/bindings/db.lm2#L8442):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_set_mode(input_read_prefs input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-read-prefs.h:63](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f08c8abe86df083d).

- [`db\document\mongoc_read_prefs_set_tags`](../../docs/core_catalog/bindings/db.lm2#L8431)

  **Call shape [`mongoc_read_prefs_set_tags`](../../docs/core_catalog/bindings/db.lm2#L8431):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_set_tags(input_read_prefs input_tags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-read-prefs.h:69](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d63ab2fd82bb48ab).

- [`db\document\mongoc_uri_get_read_prefs_t`](../../docs/core_catalog/bindings/db.lm2#L2737)

  **Call shape [`mongoc_uri_get_read_prefs_t`](../../docs/core_catalog/bindings/db.lm2#L2737):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_read_prefs_t(input_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.h:225](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L225)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_11eb7244c817011b).

- [`db\document\mongoc_uri_set_read_prefs_t`](../../docs/core_catalog/bindings/db.lm2#L9090)

  **Call shape [`mongoc_uri_set_read_prefs_t`](../../docs/core_catalog/bindings/db.lm2#L9090):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_read_prefs_t(input_uri input_prefs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.h:228](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L228)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9cce440b5e8a2198).

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)
