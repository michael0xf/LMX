# Transactions and persistence

Transactions and persistence — the Apache APR-util, libpq and SQLite libraries.

[All operator groups](../operators.en.md) · [SQL databases](db-sql.en.md)

Group: `db\sql`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| SQLite | [Help](../../docs/core_catalog/bindings/base_sqlite3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_sqlite3.lm3) | [Catalog](../../docs/core_catalog/catalog/base_sqlite3.lmx) |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx) |
| libpq | [Help](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx) | [Adapters](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3) | [Catalog](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx) |

<a id="purpose-transactions"></a>
## Transactions and persistence

- [`db\sql\PQtransactionStatus`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L230)
- [`db\sql\apr_dbd_transaction_end`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L270)
- [`db\sql\apr_dbd_transaction_mode_get`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L271)
- [`db\sql\apr_dbd_transaction_mode_set`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L272)
- [`db\sql\apr_dbd_transaction_start`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L273)
- [`db\sql\sqlite3_backup_finish`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L79)
- [`db\sql\sqlite3_backup_init`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L80)
- [`db\sql\sqlite3_backup_pagecount`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L81)
- [`db\sql\sqlite3_backup_remaining`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L82)
- [`db\sql\sqlite3_backup_step`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L83)
- [`db\sql\sqlite3_commit_hook`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L140)
- [`db\sql\sqlite3_get_autocommit`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L195) — Test For Auto-Commit Mode
- [`db\sql\sqlite3_rollback_hook`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L278)
- [`db\sql\sqlite3_snapshot_cmp`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L290) — Compare the ages of two snapshot handles.
- [`db\sql\sqlite3_snapshot_free`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L291) — Destroy a snapshot
- [`db\sql\sqlite3_snapshot_get`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L292) — Record A Database Snapshot
- [`db\sql\sqlite3_snapshot_open`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L293) — Start a read transaction on an historical snapshot
- [`db\sql\sqlite3_snapshot_recover`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L294) — Recover snapshots from a wal file
- [`db\sql\sqlite3_wal_autocheckpoint`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L380) — Configure an auto-checkpoint
- [`db\sql\sqlite3_wal_checkpoint`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L381) — Checkpoint a database
- [`db\sql\sqlite3_wal_checkpoint_v2`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L382) — Checkpoint a database
- [`db\sql\sqlite3_wal_hook`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L383) — Write-Ahead Log Commit Hook
- [`db\sql\sqlite3changegroup_add`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L387) — Add A Changeset To A Changegroup
- [`db\sql\sqlite3changegroup_add_change`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L388) — Add A Single Change To A Changegroup
- [`db\sql\sqlite3changegroup_add_strm`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L389)
- [`db\sql\sqlite3changegroup_change_begin`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L390) — Begin adding a change to a changegroup
- [`db\sql\sqlite3changegroup_change_double`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L392) — Add an double to a changegroup
- [`db\sql\sqlite3changegroup_change_finish`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L393) — Finish adding one-at-at-time changes to a changegroup
- [`db\sql\sqlite3changegroup_change_int64`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L394) — Add a 64-bit integer to a changegroup
- [`db\sql\sqlite3changegroup_change_null`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L395) — Add a NULL to a changegroup
- [`db\sql\sqlite3changegroup_change_text`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L396) — Add a text value to a changegroup
- [`db\sql\sqlite3changegroup_config`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L397) — Configure a changegroup object
- [`db\sql\sqlite3changegroup_delete`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L398) — Delete A Changegroup Object
- [`db\sql\sqlite3changegroup_new`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L399) — Create A New Changegroup Object
- [`db\sql\sqlite3changegroup_output`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L400) — Obtain A Composite Changeset From A Changegroup
- [`db\sql\sqlite3changegroup_output_strm`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L401)
- [`db\sql\sqlite3changegroup_schema`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L402) — Add a Schema to a Changegroup
- [`db\sql\sqlite3rebaser_configure`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L425) — Configure a changeset rebaser object.
- [`db\sql\sqlite3rebaser_create`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L426) — Create a changeset rebaser object.
- [`db\sql\sqlite3rebaser_delete`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L427) — Delete a changeset rebaser object.
- [`db\sql\sqlite3rebaser_rebase`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L428) — Rebase a changeset
- [`db\sql\sqlite3rebaser_rebase_strm`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L429)
- [`db\sql\sqlite3session_attach`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L430) — Attach A Table To A Session Object
- [`db\sql\sqlite3session_config`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L434) — Configure global parameters
- [`db\sql\sqlite3session_create`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L435) — Create A New Session Object
- [`db\sql\sqlite3session_delete`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L436) — Delete A Session Object
- [`db\sql\sqlite3session_diff`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L437) — Load The Difference Between Tables Into A Session
- [`db\sql\sqlite3session_enable`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L438) — Enable Or Disable A Session Object
- [`db\sql\sqlite3session_indirect`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L439) — Set Or Clear the Indirect Change Flag
- [`db\sql\sqlite3session_isempty`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L440) — Test if a changeset has recorded any changes.
- [`db\sql\sqlite3session_memory_used`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L441) — Query for the amount of heap memory used by a session object.
- [`db\sql\sqlite3session_object_config`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L442) — Configure a Session Object
- [`db\sql\sqlite3session_patchset`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L443) — Generate A Patchset From A Session Object
- [`db\sql\sqlite3session_patchset_strm`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L444)
- [`db\sql\sqlite3session_table_filter`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L445) — Set a table filter on a Session Object.

[All operator groups](../operators.en.md) · [SQL databases](db-sql.en.md)
