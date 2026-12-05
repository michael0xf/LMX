# Sessions, transactions and guarantees

Sessions, transactions and guarantees — the MongoDB C Driver library.

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\document`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| MongoDB C Driver | [Help](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L915) | BSON document construction plus MongoDB client APIs. |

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

- [`db\document\mongoc_client_session_abort_transaction`](../../docs/core_catalog/bindings/db.lm2#L7871)
- [`db\document\mongoc_client_session_advance_cluster_time`](../../docs/core_catalog/bindings/db.lm2#L7860)
- [`db\document\mongoc_client_session_advance_operation_time`](../../docs/core_catalog/bindings/db.lm2#L3162)
- [`db\document\mongoc_client_session_append`](../../docs/core_catalog/bindings/db.lm2#L4681)
- [`db\document\mongoc_client_session_commit_transaction`](../../docs/core_catalog/bindings/db.lm2#L7895)
- [`db\document\mongoc_client_session_destroy`](../../docs/core_catalog/bindings/db.lm2#L7804)
- [`db\document\mongoc_client_session_get_client`](../../docs/core_catalog/bindings/db.lm2#L7809)
- [`db\document\mongoc_client_session_get_cluster_time`](../../docs/core_catalog/bindings/db.lm2#L7814)
- [`db\document\mongoc_client_session_get_dirty`](../../docs/core_catalog/bindings/db.lm2#L7819)
- [`db\document\mongoc_client_session_get_lsid`](../../docs/core_catalog/bindings/db.lm2#L7824)
- [`db\document\mongoc_client_session_get_operation_time`](../../docs/core_catalog/bindings/db.lm2#L7907)
- [`db\document\mongoc_client_session_get_opts`](../../docs/core_catalog/bindings/db.lm2#L7829)
- [`db\document\mongoc_client_session_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L7834)
- [`db\document\mongoc_client_session_get_snapshot_time`](../../docs/core_catalog/bindings/db.lm2#L7920)
- [`db\document\mongoc_client_session_in_transaction`](../../docs/core_catalog/bindings/db.lm2#L7844)
- [`db\document\mongoc_client_session_start_transaction`](../../docs/core_catalog/bindings/db.lm2#L7883)
- [`db\document\mongoc_client_session_with_transaction`](../../docs/core_catalog/bindings/db.lm2#L1932)
- [`db\document\mongoc_client_start_session`](../../docs/core_catalog/bindings/db.lm2#L4463)

### Session and transaction options

| Arguments | Meaning and use |
| --- | --- |
| `session` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `opts`, `txn_opts`, `read_concern`, `read_prefs`, `write_concern` | Session/transaction options or read/write requirements. Configure the object before starting a transaction or attach it to a client/database. |
| `timestamp`, `increment`, `causal_consistency`, `snapshot`, `max_commit_time_ms` | Logical time, causal-consistency/snapshot mode and commit time limit in milliseconds. cb receives callback context ctx when running the transaction. |

- [`db\document\mongoc_session_opts_clone`](../../docs/core_catalog/bindings/db.lm2#L6288)
- [`db\document\mongoc_session_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L6293)
- [`db\document\mongoc_session_opts_get_causal_consistency`](../../docs/core_catalog/bindings/db.lm2#L6298)
- [`db\document\mongoc_session_opts_get_default_transaction_opts`](../../docs/core_catalog/bindings/db.lm2#L6303)
- [`db\document\mongoc_session_opts_get_snapshot`](../../docs/core_catalog/bindings/db.lm2#L6308)
- [`db\document\mongoc_session_opts_get_snapshot_time`](../../docs/core_catalog/bindings/db.lm2#L6680)
- [`db\document\mongoc_session_opts_get_transaction_opts`](../../docs/core_catalog/bindings/db.lm2#L7849)
- [`db\document\mongoc_session_opts_new`](../../docs/core_catalog/bindings/db.lm2#L3399)
- [`db\document\mongoc_session_opts_set_causal_consistency`](../../docs/core_catalog/bindings/db.lm2#L1196)
- [`db\document\mongoc_session_opts_set_default_transaction_opts`](../../docs/core_catalog/bindings/db.lm2#L6707)
- [`db\document\mongoc_session_opts_set_snapshot`](../../docs/core_catalog/bindings/db.lm2#L1223)
- [`db\document\mongoc_session_opts_set_snapshot_time`](../../docs/core_catalog/bindings/db.lm2#L3150)
- [`db\document\mongoc_transaction_opts_clone`](../../docs/core_catalog/bindings/db.lm2#L6333)
- [`db\document\mongoc_transaction_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L6338)
- [`db\document\mongoc_transaction_opts_get_max_commit_time_ms`](../../docs/core_catalog/bindings/db.lm2#L6343)
- [`db\document\mongoc_transaction_opts_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L6348)
- [`db\document\mongoc_transaction_opts_get_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L6353)
- [`db\document\mongoc_transaction_opts_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L6358)
- [`db\document\mongoc_transaction_opts_new`](../../docs/core_catalog/bindings/db.lm2#L3414)
- [`db\document\mongoc_transaction_opts_set_max_commit_time_ms`](../../docs/core_catalog/bindings/db.lm2#L1709)
- [`db\document\mongoc_transaction_opts_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L6576)
- [`db\document\mongoc_transaction_opts_set_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L6587)
- [`db\document\mongoc_transaction_opts_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L6734)

### Read concern

| Arguments | Meaning and use |
| --- | --- |
| `client`, `database` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `read_concern`, `rc` | Session/transaction options or read/write requirements. Configure the object before starting a transaction or attach it to a client/database. |
| `level`, `doc` | Read level, required write acknowledgment or replica selection. Write timeout uses milliseconds; permitted staleness uses seconds. doc receives the settings’ BSON representation. |

- [`db\document\mongoc_client_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L4222)
- [`db\document\mongoc_client_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L4486)
- [`db\document\mongoc_database_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L5162)
- [`db\document\mongoc_database_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L5316)
- [`db\document\mongoc_read_concern_append`](../../docs/core_catalog/bindings/db.lm2#L6950)
- [`db\document\mongoc_read_concern_copy`](../../docs/core_catalog/bindings/db.lm2#L6924)
- [`db\document\mongoc_read_concern_destroy`](../../docs/core_catalog/bindings/db.lm2#L6929)
- [`db\document\mongoc_read_concern_get_level`](../../docs/core_catalog/bindings/db.lm2#L6934)
- [`db\document\mongoc_read_concern_is_default`](../../docs/core_catalog/bindings/db.lm2#L6939)
- [`db\document\mongoc_read_concern_new`](../../docs/core_catalog/bindings/db.lm2#L3394)
- [`db\document\mongoc_read_concern_set_level`](../../docs/core_catalog/bindings/db.lm2#L6961)
- [`db\document\mongoc_uri_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L8231)
- [`db\document\mongoc_uri_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L8387)

### Write concern

| Arguments | Meaning and use |
| --- | --- |
| `client`, `database` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `write_concern`, `wc` | Session/transaction options or read/write requirements. Configure the object before starting a transaction or attach it to a client/database. |
| `wtimeout_msec`, `journal`, `w`, `tag`, `doc` | Read level, required write acknowledgment or replica selection. Write timeout uses milliseconds; permitted staleness uses seconds. doc receives the settings’ BSON representation. |

- [`db\document\mongoc_client_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L4237)
- [`db\document\mongoc_client_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L4520)
- [`db\document\mongoc_database_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L5172)
- [`db\document\mongoc_database_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L5365)
- [`db\document\mongoc_uri_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L8276)
- [`db\document\mongoc_uri_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L8440)
- [`db\document\mongoc_write_concern_append`](../../docs/core_catalog/bindings/db.lm2#L8553)
- [`db\document\mongoc_write_concern_copy`](../../docs/core_catalog/bindings/db.lm2#L8487)
- [`db\document\mongoc_write_concern_destroy`](../../docs/core_catalog/bindings/db.lm2#L8492)
- [`db\document\mongoc_write_concern_get_journal`](../../docs/core_catalog/bindings/db.lm2#L8497)
- [`db\document\mongoc_write_concern_get_w`](../../docs/core_catalog/bindings/db.lm2#L8502)
- [`db\document\mongoc_write_concern_get_wmajority`](../../docs/core_catalog/bindings/db.lm2#L8507)
- [`db\document\mongoc_write_concern_get_wtag`](../../docs/core_catalog/bindings/db.lm2#L8512)
- [`db\document\mongoc_write_concern_get_wtimeout`](../../docs/core_catalog/bindings/db.lm2#L8517)
- [`db\document\mongoc_write_concern_get_wtimeout_int64`](../../docs/core_catalog/bindings/db.lm2#L8522)
- [`db\document\mongoc_write_concern_is_acknowledged`](../../docs/core_catalog/bindings/db.lm2#L8527)
- [`db\document\mongoc_write_concern_is_default`](../../docs/core_catalog/bindings/db.lm2#L8532)
- [`db\document\mongoc_write_concern_is_valid`](../../docs/core_catalog/bindings/db.lm2#L8537)
- [`db\document\mongoc_write_concern_journal_is_set`](../../docs/core_catalog/bindings/db.lm2#L8542)
- [`db\document\mongoc_write_concern_new`](../../docs/core_catalog/bindings/db.lm2#L3419)
- [`db\document\mongoc_write_concern_set_journal`](../../docs/core_catalog/bindings/db.lm2#L1288)
- [`db\document\mongoc_write_concern_set_w`](../../docs/core_catalog/bindings/db.lm2#L1648)
- [`db\document\mongoc_write_concern_set_wmajority`](../../docs/core_catalog/bindings/db.lm2#L1659)
- [`db\document\mongoc_write_concern_set_wtag`](../../docs/core_catalog/bindings/db.lm2#L8564)
- [`db\document\mongoc_write_concern_set_wtimeout`](../../docs/core_catalog/bindings/db.lm2#L1664)
- [`db\document\mongoc_write_concern_set_wtimeout_int64`](../../docs/core_catalog/bindings/db.lm2#L1769)

### Read preferences

| Arguments | Meaning and use |
| --- | --- |
| `client`, `database` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `read_prefs`, `prefs` | Session/transaction options or read/write requirements. Configure the object before starting a transaction or attach it to a client/database. |
| `tag`, `tags`, `read_mode`, `mode`, `hedge`, `max_staleness_seconds` | Read level, required write acknowledgment or replica selection. Write timeout uses milliseconds; permitted staleness uses seconds. doc receives the settings’ BSON representation. |

- [`db\document\mongoc_client_get_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L4227)
- [`db\document\mongoc_client_set_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L4497)
- [`db\document\mongoc_database_get_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L5167)
- [`db\document\mongoc_database_set_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L5327)
- [`db\document\mongoc_read_prefs_add_tag`](../../docs/core_catalog/bindings/db.lm2#L7023)
- [`db\document\mongoc_read_prefs_copy`](../../docs/core_catalog/bindings/db.lm2#L6971)
- [`db\document\mongoc_read_prefs_destroy`](../../docs/core_catalog/bindings/db.lm2#L6976)
- [`db\document\mongoc_read_prefs_get_hedge`](../../docs/core_catalog/bindings/db.lm2#L6981)
- [`db\document\mongoc_read_prefs_get_max_staleness_seconds`](../../docs/core_catalog/bindings/db.lm2#L6986)
- [`db\document\mongoc_read_prefs_get_mode`](../../docs/core_catalog/bindings/db.lm2#L6991)
- [`db\document\mongoc_read_prefs_get_tags`](../../docs/core_catalog/bindings/db.lm2#L6996)
- [`db\document\mongoc_read_prefs_is_valid`](../../docs/core_catalog/bindings/db.lm2#L7001)
- [`db\document\mongoc_read_prefs_new`](../../docs/core_catalog/bindings/db.lm2#L3592)
- [`db\document\mongoc_read_prefs_set_hedge`](../../docs/core_catalog/bindings/db.lm2#L7012)
- [`db\document\mongoc_read_prefs_set_max_staleness_seconds`](../../docs/core_catalog/bindings/db.lm2#L1731)
- [`db\document\mongoc_read_prefs_set_mode`](../../docs/core_catalog/bindings/db.lm2#L2053)
- [`db\document\mongoc_read_prefs_set_tags`](../../docs/core_catalog/bindings/db.lm2#L7034)
- [`db\document\mongoc_uri_get_read_prefs_t`](../../docs/core_catalog/bindings/db.lm2#L8236)
- [`db\document\mongoc_uri_set_read_prefs_t`](../../docs/core_catalog/bindings/db.lm2#L8360)

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)
