# Sessions, transactions and guarantees

Sessions, transactions and guarantees — the MongoDB C Driver library.

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)

Group: `db\document`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| MongoDB C Driver | [Help](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Adapters](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3) | BSON document construction plus MongoDB client APIs. |

<a id="purpose-transactions"></a>
## Sessions, transactions and guarantees

A session connects commands and transactions. Read concern specifies requirements for data being read, write concern specifies write acknowledgement, and read preference selects a node for reads.

### Sessions and transaction flow

- `db\document\mongoc_client_session_abort_transaction`
- `db\document\mongoc_client_session_advance_cluster_time`
- `db\document\mongoc_client_session_advance_operation_time`
- `db\document\mongoc_client_session_append`
- `db\document\mongoc_client_session_commit_transaction`
- `db\document\mongoc_client_session_destroy`
- `db\document\mongoc_client_session_get_client`
- `db\document\mongoc_client_session_get_cluster_time`
- `db\document\mongoc_client_session_get_dirty`
- `db\document\mongoc_client_session_get_lsid`
- `db\document\mongoc_client_session_get_operation_time`
- `db\document\mongoc_client_session_get_opts`
- `db\document\mongoc_client_session_get_server_id`
- `db\document\mongoc_client_session_get_snapshot_time`
- `db\document\mongoc_client_session_in_transaction`
- `db\document\mongoc_client_session_start_transaction`
- `db\document\mongoc_client_session_with_transaction`
- `db\document\mongoc_client_start_session`

### Session and transaction options

- `db\document\mongoc_session_opts_clone`
- `db\document\mongoc_session_opts_destroy`
- `db\document\mongoc_session_opts_get_causal_consistency`
- `db\document\mongoc_session_opts_get_default_transaction_opts`
- `db\document\mongoc_session_opts_get_snapshot`
- `db\document\mongoc_session_opts_get_snapshot_time`
- `db\document\mongoc_session_opts_get_transaction_opts`
- `db\document\mongoc_session_opts_new`
- `db\document\mongoc_session_opts_set_causal_consistency`
- `db\document\mongoc_session_opts_set_default_transaction_opts`
- `db\document\mongoc_session_opts_set_snapshot`
- `db\document\mongoc_session_opts_set_snapshot_time`
- `db\document\mongoc_transaction_opts_clone`
- `db\document\mongoc_transaction_opts_destroy`
- `db\document\mongoc_transaction_opts_get_max_commit_time_ms`
- `db\document\mongoc_transaction_opts_get_read_concern`
- `db\document\mongoc_transaction_opts_get_read_prefs`
- `db\document\mongoc_transaction_opts_get_write_concern`
- `db\document\mongoc_transaction_opts_new`
- `db\document\mongoc_transaction_opts_set_max_commit_time_ms`
- `db\document\mongoc_transaction_opts_set_read_concern`
- `db\document\mongoc_transaction_opts_set_read_prefs`
- `db\document\mongoc_transaction_opts_set_write_concern`

### Read concern

- `db\document\mongoc_client_get_read_concern`
- `db\document\mongoc_client_set_read_concern`
- `db\document\mongoc_database_get_read_concern`
- `db\document\mongoc_database_set_read_concern`
- `db\document\mongoc_read_concern_append`
- `db\document\mongoc_read_concern_copy`
- `db\document\mongoc_read_concern_destroy`
- `db\document\mongoc_read_concern_get_level`
- `db\document\mongoc_read_concern_is_default`
- `db\document\mongoc_read_concern_new`
- `db\document\mongoc_read_concern_set_level`
- `db\document\mongoc_uri_get_read_concern`
- `db\document\mongoc_uri_set_read_concern`

### Write concern

- `db\document\mongoc_client_get_write_concern`
- `db\document\mongoc_client_set_write_concern`
- `db\document\mongoc_database_get_write_concern`
- `db\document\mongoc_database_set_write_concern`
- `db\document\mongoc_uri_get_write_concern`
- `db\document\mongoc_uri_set_write_concern`
- `db\document\mongoc_write_concern_append`
- `db\document\mongoc_write_concern_copy`
- `db\document\mongoc_write_concern_destroy`
- `db\document\mongoc_write_concern_get_journal`
- `db\document\mongoc_write_concern_get_w`
- `db\document\mongoc_write_concern_get_wmajority`
- `db\document\mongoc_write_concern_get_wtag`
- `db\document\mongoc_write_concern_get_wtimeout`
- `db\document\mongoc_write_concern_get_wtimeout_int64`
- `db\document\mongoc_write_concern_is_acknowledged`
- `db\document\mongoc_write_concern_is_default`
- `db\document\mongoc_write_concern_is_valid`
- `db\document\mongoc_write_concern_journal_is_set`
- `db\document\mongoc_write_concern_new`
- `db\document\mongoc_write_concern_set_journal`
- `db\document\mongoc_write_concern_set_w`
- `db\document\mongoc_write_concern_set_wmajority`
- `db\document\mongoc_write_concern_set_wtag`
- `db\document\mongoc_write_concern_set_wtimeout`
- `db\document\mongoc_write_concern_set_wtimeout_int64`

### Read preferences

- `db\document\mongoc_client_get_read_prefs`
- `db\document\mongoc_client_set_read_prefs`
- `db\document\mongoc_database_get_read_prefs`
- `db\document\mongoc_database_set_read_prefs`
- `db\document\mongoc_read_prefs_add_tag`
- `db\document\mongoc_read_prefs_copy`
- `db\document\mongoc_read_prefs_destroy`
- `db\document\mongoc_read_prefs_get_hedge`
- `db\document\mongoc_read_prefs_get_max_staleness_seconds`
- `db\document\mongoc_read_prefs_get_mode`
- `db\document\mongoc_read_prefs_get_tags`
- `db\document\mongoc_read_prefs_is_valid`
- `db\document\mongoc_read_prefs_new`
- `db\document\mongoc_read_prefs_set_hedge`
- `db\document\mongoc_read_prefs_set_max_staleness_seconds`
- `db\document\mongoc_read_prefs_set_mode`
- `db\document\mongoc_read_prefs_set_tags`
- `db\document\mongoc_uri_get_read_prefs_t`
- `db\document\mongoc_uri_set_read_prefs_t`

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)
