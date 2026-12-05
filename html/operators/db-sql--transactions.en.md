# Transactions and persistence

Transactions and persistence — the Apache APR-util, libpq and SQLite libraries.

[All operator groups](../operators.en.md) · [SQL databases](db-sql.en.md)

Group: `db\sql`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SQLite | [Help](../../docs/core_catalog/bindings/base_sqlite3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_sqlite3.lm3) | Embedded SQL databases, statements, transactions and extension APIs. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Additional APR services: encoding, containers, XML and data access. |
| libpq | [Help](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx) | [Adapters](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3) | PostgreSQL connections, SQL queries and result access. |

<a id="purpose-transactions"></a>
## Transactions and persistence

Transaction interfaces manage commit and rollback. Backups, snapshots, serialization and WAL preserve database state and have their own start, work and completion steps.

### Transaction state and hooks

- `db\sql\PQtransactionStatus`
- `db\sql\apr_dbd_transaction_end`
- `db\sql\apr_dbd_transaction_mode_get`
- `db\sql\apr_dbd_transaction_mode_set`
- `db\sql\apr_dbd_transaction_start`
- `db\sql\sqlite3_commit_hook`
- `db\sql\sqlite3_get_autocommit` — Test For Auto-Commit Mode
- `db\sql\sqlite3_rollback_hook`

### Backups

- `db\sql\sqlite3_backup_finish`
- `db\sql\sqlite3_backup_init`
- `db\sql\sqlite3_backup_pagecount`
- `db\sql\sqlite3_backup_remaining`
- `db\sql\sqlite3_backup_step`

### Snapshots and serialization

- `db\sql\sqlite3_snapshot_cmp` — Compare the ages of two snapshot handles.
- `db\sql\sqlite3_snapshot_free` — Destroy a snapshot
- `db\sql\sqlite3_snapshot_get` — Record A Database Snapshot
- `db\sql\sqlite3_snapshot_open` — Start a read transaction on an historical snapshot
- `db\sql\sqlite3_snapshot_recover` — Recover snapshots from a wal file

### WAL and state persistence

- `db\sql\sqlite3_wal_autocheckpoint` — Configure an auto-checkpoint
- `db\sql\sqlite3_wal_checkpoint` — Checkpoint a database
- `db\sql\sqlite3_wal_checkpoint_v2` — Checkpoint a database
- `db\sql\sqlite3_wal_hook` — Write-Ahead Log Commit Hook
- `db\sql\sqlite3changegroup_add` — Add A Changeset To A Changegroup
- `db\sql\sqlite3changegroup_add_change` — Add A Single Change To A Changegroup
- `db\sql\sqlite3changegroup_add_strm`
- `db\sql\sqlite3changegroup_change_begin` — Begin adding a change to a changegroup
- `db\sql\sqlite3changegroup_change_double` — Add an double to a changegroup
- `db\sql\sqlite3changegroup_change_finish` — Finish adding one-at-at-time changes to a changegroup
- `db\sql\sqlite3changegroup_change_int64` — Add a 64-bit integer to a changegroup
- `db\sql\sqlite3changegroup_change_null` — Add a NULL to a changegroup
- `db\sql\sqlite3changegroup_change_text` — Add a text value to a changegroup
- `db\sql\sqlite3changegroup_config` — Configure a changegroup object
- `db\sql\sqlite3changegroup_delete` — Delete A Changegroup Object
- `db\sql\sqlite3changegroup_new` — Create A New Changegroup Object
- `db\sql\sqlite3changegroup_output` — Obtain A Composite Changeset From A Changegroup
- `db\sql\sqlite3changegroup_output_strm`
- `db\sql\sqlite3changegroup_schema` — Add a Schema to a Changegroup
- `db\sql\sqlite3rebaser_configure` — Configure a changeset rebaser object.
- `db\sql\sqlite3rebaser_create` — Create a changeset rebaser object.
- `db\sql\sqlite3rebaser_delete` — Delete a changeset rebaser object.
- `db\sql\sqlite3rebaser_rebase` — Rebase a changeset
- `db\sql\sqlite3rebaser_rebase_strm`
- `db\sql\sqlite3session_attach` — Attach A Table To A Session Object
- `db\sql\sqlite3session_config` — Configure global parameters
- `db\sql\sqlite3session_create` — Create A New Session Object
- `db\sql\sqlite3session_delete` — Delete A Session Object
- `db\sql\sqlite3session_diff` — Load The Difference Between Tables Into A Session
- `db\sql\sqlite3session_enable` — Enable Or Disable A Session Object
- `db\sql\sqlite3session_indirect` — Set Or Clear the Indirect Change Flag
- `db\sql\sqlite3session_isempty` — Test if a changeset has recorded any changes.
- `db\sql\sqlite3session_memory_used` — Query for the amount of heap memory used by a session object.
- `db\sql\sqlite3session_object_config` — Configure a Session Object
- `db\sql\sqlite3session_patchset` — Generate A Patchset From A Session Object
- `db\sql\sqlite3session_patchset_strm`
- `db\sql\sqlite3session_table_filter` — Set a table filter on a Session Object.

[All operator groups](../operators.en.md) · [SQL databases](db-sql.en.md)
