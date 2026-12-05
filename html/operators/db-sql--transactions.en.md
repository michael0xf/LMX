# Transactions and persistence

Transactions and persistence — the Apache APR-util, libpq and SQLite libraries.

[All operator groups](../operators.en.md) · [SQL databases](db-sql.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\sql`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SQLite | [Help](../../docs/core_catalog/bindings/base_sqlite3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L30562) | Embedded SQL databases, statements, transactions and extension APIs. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L26258) | Additional APR services: encoding, containers, XML and data access. |
| libpq | [Help](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L27009) | PostgreSQL connections, SQL queries and result access. |

<a id="purpose-transactions"></a>
## Transactions and persistence

Transaction interfaces manage commit and rollback. Backups, snapshots, serialization and WAL preserve database state and have their own start, work and completion steps.

### Transaction state and hooks

| Arguments | Meaning and use |
| --- | --- |
| `conn`, `handle` | The open database connection on which the operation runs. |
| `driver`, `pool` | Driver selects the APR SQL implementation; pool controls the lifetime of newly created APR objects. |
| `trans`, `arg1`, `arg2`, `arg3`, `mode` | An APR transaction and its execution mode. In sqlite3_commit_hook/rollback_hook, arg1 is the connection, arg2 the callback and arg3 its user state. |

- [`db\sql\PQtransactionStatus`](../../docs/core_catalog/bindings/db.lm2#L37736)
- [`db\sql\dbd_transaction_end`](../../docs/core_catalog/bindings/db.lm2#L37863)
- [`db\sql\dbd_transaction_mode_get`](../../docs/core_catalog/bindings/db.lm2#L37864)
- [`db\sql\dbd_transaction_mode_set`](../../docs/core_catalog/bindings/db.lm2#L37865)
- [`db\sql\dbd_transaction_start`](../../docs/core_catalog/bindings/db.lm2#L37866)
- [`db\sql\commit_hook`](../../docs/core_catalog/bindings/db.lm2#L37806)
- [`db\sql\get_autocommit`](../../docs/core_catalog/bindings/db.lm2#L37890) — Test For Auto-Commit Mode
- [`db\sql\rollback_hook`](../../docs/core_catalog/bindings/db.lm2#L37992)

### Backups

| Arguments | Meaning and use |
| --- | --- |
| `p`, `pDest`, `zDestName`, `pSource`, `zSourceName`, `nPage` | Destination/source connections and database names. p is the backup object; nPage is pages per step, with a negative value requesting all remaining pages. |

- [`db\sql\backup_finish`](../../docs/core_catalog/bindings/db.lm2#L37746)
- [`db\sql\backup_init`](../../docs/core_catalog/bindings/db.lm2#L37747)
- [`db\sql\backup_pagecount`](../../docs/core_catalog/bindings/db.lm2#L37748)
- [`db\sql\backup_remaining`](../../docs/core_catalog/bindings/db.lm2#L37749)
- [`db\sql\backup_step`](../../docs/core_catalog/bindings/db.lm2#L37750)

### Snapshots and serialization

| Arguments | Meaning and use |
| --- | --- |
| `db` | The open database connection on which the operation runs. |
| `db`, `zSchema`, `zDb`, `ppSnapshot`, `pSnapshot`, `p1`, `p2`, `arg1` | Connection and schema name, the snapshot to obtain/open or two snapshots to compare. In sqlite3_snapshot_free, arg1 is the snapshot to release. |

- [`db\sql\snapshot_cmp`](../../docs/core_catalog/bindings/db.lm2#L38004) — Compare the ages of two snapshot handles.
- [`db\sql\snapshot_free`](../../docs/core_catalog/bindings/db.lm2#L38005) — Destroy a snapshot
- [`db\sql\snapshot_get`](../../docs/core_catalog/bindings/db.lm2#L38006) — Record A Database Snapshot
- [`db\sql\snapshot_open`](../../docs/core_catalog/bindings/db.lm2#L38007) — Start a read transaction on an historical snapshot
- [`db\sql\snapshot_recover`](../../docs/core_catalog/bindings/db.lm2#L38008) — Recover snapshots from a wal file

### WAL and state persistence

| Arguments | Meaning and use |
| --- | --- |
| `db` | The open database connection on which the operation runs. |
| `pSession`, `pIn`, `pOut`, `xOutput`, `xInput`, `pRebaser`, `xFilter`, `pCtx` | An iterator, session or changeset for transferring changes. Streaming xInput/xOutput reads/writes chunks through their contexts; xFilter/xConflict handles tables and conflicts. |
| `pnOut`, `ppOut`, `pnData`, `ppData`, `pnPatchset`, `ppPatchset` | The pp*/pn* pairs return a changeset or patchset buffer and its byte size. Release the buffer with sqlite3_free. |
| `zDb`, `zTab`, `bIndirect`, `op`, `zFromDb`, `zTbl`, `eMode`, `pnLog` | Database/table and checkpoint or change-recording mode. pnLog/pnCkpt receives WAL-frame count and the number checkpointed. |
| `arg1`, `arg2`, `arg3` | In sqlite3_wal_hook, arg1 is the connection, arg2 the callback and arg3 its state. For changegroup_* and rebaser_*, arg1 points to the corresponding object. |
| `arg2`, `arg3`, `arg4`, `bNew`, `iCol`, `iVal`, `pVal`, `nVal` | In change_double/null/text, arg2/arg3 correspond to bNew/iCol: new or old value and column index. For change_double, arg4 is the number to add; text receives UTF-8 through pVal/nVal, where nVal is a byte count or negative for a NUL-terminated string. |
| `pp`, `ppNew`, `ppSession` | Output locations for newly created objects: pp for a changegroup, ppNew for a rebaser and ppSession for a session. Release each with its corresponding *_delete method. |

- [`db\sql\wal_autocheckpoint`](../../docs/core_catalog/bindings/db.lm2#L38152) — Configure an auto-checkpoint
- [`db\sql\wal_checkpoint`](../../docs/core_catalog/bindings/db.lm2#L38153) — Checkpoint a database
- [`db\sql\wal_checkpoint_v2`](../../docs/core_catalog/bindings/db.lm2#L38154) — Checkpoint a database
- [`db\sql\wal_hook`](../../docs/core_catalog/bindings/db.lm2#L38155) — Write-Ahead Log Commit Hook
- [`db\sql\sqlite3changegroup_add`](../../docs/core_catalog/bindings/db.lm2#L38014) — Add A Changeset To A Changegroup
- [`db\sql\sqlite3changegroup_add_change`](../../docs/core_catalog/bindings/db.lm2#L38015) — Add A Single Change To A Changegroup
- [`db\sql\sqlite3changegroup_add_strm`](../../docs/core_catalog/bindings/db.lm2#L38016)
- [`db\sql\sqlite3changegroup_change_begin`](../../docs/core_catalog/bindings/db.lm2#L38017) — Begin adding a change to a changegroup
- [`db\sql\sqlite3changegroup_change_double`](../../docs/core_catalog/bindings/db.lm2#L38019) — Add an double to a changegroup
- [`db\sql\sqlite3changegroup_change_finish`](../../docs/core_catalog/bindings/db.lm2#L38020) — Finish adding one-at-at-time changes to a changegroup
- [`db\sql\sqlite3changegroup_change_int64`](../../docs/core_catalog/bindings/db.lm2#L38021) — Add a 64-bit integer to a changegroup
- [`db\sql\sqlite3changegroup_change_null`](../../docs/core_catalog/bindings/db.lm2#L38022) — Add a NULL to a changegroup
- [`db\sql\sqlite3changegroup_change_text`](../../docs/core_catalog/bindings/db.lm2#L38023) — Add a text value to a changegroup
- [`db\sql\sqlite3changegroup_config`](../../docs/core_catalog/bindings/db.lm2#L38024) — Configure a changegroup object
- [`db\sql\sqlite3changegroup_delete`](../../docs/core_catalog/bindings/db.lm2#L38025) — Delete A Changegroup Object
- [`db\sql\sqlite3changegroup_new`](../../docs/core_catalog/bindings/db.lm2#L38026) — Create A New Changegroup Object
- [`db\sql\sqlite3changegroup_output`](../../docs/core_catalog/bindings/db.lm2#L38027) — Obtain A Composite Changeset From A Changegroup
- [`db\sql\sqlite3changegroup_output_strm`](../../docs/core_catalog/bindings/db.lm2#L38028)
- [`db\sql\sqlite3changegroup_schema`](../../docs/core_catalog/bindings/db.lm2#L38029) — Add a Schema to a Changegroup
- [`db\sql\sqlite3rebaser_configure`](../../docs/core_catalog/bindings/db.lm2#L38052) — Configure a changeset rebaser object.
- [`db\sql\sqlite3rebaser_create`](../../docs/core_catalog/bindings/db.lm2#L38053) — Create a changeset rebaser object.
- [`db\sql\sqlite3rebaser_delete`](../../docs/core_catalog/bindings/db.lm2#L38054) — Delete a changeset rebaser object.
- [`db\sql\sqlite3rebaser_rebase`](../../docs/core_catalog/bindings/db.lm2#L38055) — Rebase a changeset
- [`db\sql\sqlite3rebaser_rebase_strm`](../../docs/core_catalog/bindings/db.lm2#L38056)
- [`db\sql\sqlite3session_attach`](../../docs/core_catalog/bindings/db.lm2#L38057) — Attach A Table To A Session Object
- [`db\sql\sqlite3session_config`](../../docs/core_catalog/bindings/db.lm2#L38061) — Configure global parameters
- [`db\sql\sqlite3session_create`](../../docs/core_catalog/bindings/db.lm2#L38062) — Create A New Session Object
- [`db\sql\sqlite3session_delete`](../../docs/core_catalog/bindings/db.lm2#L38063) — Delete A Session Object
- [`db\sql\sqlite3session_diff`](../../docs/core_catalog/bindings/db.lm2#L38064) — Load The Difference Between Tables Into A Session
- [`db\sql\sqlite3session_enable`](../../docs/core_catalog/bindings/db.lm2#L38065) — Enable Or Disable A Session Object
- [`db\sql\sqlite3session_indirect`](../../docs/core_catalog/bindings/db.lm2#L38066) — Set Or Clear the Indirect Change Flag
- [`db\sql\sqlite3session_isempty`](../../docs/core_catalog/bindings/db.lm2#L38067) — Test if a changeset has recorded any changes.
- [`db\sql\sqlite3session_memory_used`](../../docs/core_catalog/bindings/db.lm2#L38068) — Query for the amount of heap memory used by a session object.
- [`db\sql\sqlite3session_object_config`](../../docs/core_catalog/bindings/db.lm2#L38069) — Configure a Session Object
- [`db\sql\sqlite3session_patchset`](../../docs/core_catalog/bindings/db.lm2#L38070) — Generate A Patchset From A Session Object
- [`db\sql\sqlite3session_patchset_strm`](../../docs/core_catalog/bindings/db.lm2#L38071)
- [`db\sql\sqlite3session_table_filter`](../../docs/core_catalog/bindings/db.lm2#L38072) — Set a table filter on a Session Object.

[All operator groups](../operators.en.md) · [SQL databases](db-sql.en.md)
