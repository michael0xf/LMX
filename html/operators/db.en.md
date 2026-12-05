# Data stores

Data stores — the Apache APR-util library.

[All operator groups](../operators.en.md)

Group: `db`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx) |

## Related groups

- [Document databases](db-document.en.md) — `db\document`.
- [Flash databases](db-flash.en.md) — `db\flash`.
- [Redis access](db-redis.en.md) — `db\redis`.
- [SQL databases](db-sql.en.md) — `db\sql`.
- [Vector search in SQL](db-sql-vector.en.md) — `db\sql\vector`.

## Contents

- [Record lookup and reading](#purpose-read)
- [Writing and deletion](#purpose-write)
- [Storage opening and options](#purpose-storage)

<a id="purpose-read"></a>
## Record lookup and reading

- [`db\apr_dbm_fetch`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L277) — Fetch a dbm record value by key
- [`db\apr_dbm_firstkey`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L278) — Retrieve the first record key from a dbm
- [`db\apr_dbm_get_usednames`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L280) — If the specified file/path were passed to apr_dbm_open(), return the actual file/path names which would be (created and) used.
- [`db\apr_dbm_get_usednames_ex`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L281) — If the specified file/path were passed to apr_dbm_open(), return the actual file/path names which would be (created and) used.
- [`db\apr_dbm_geterror`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L282) — Report more information when an apr_dbm function fails.
- [`db\apr_dbm_nextkey`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L283) — Retrieve the next record key from a dbm
- [`db\apr_memcache_add_multget_key`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L320) — Add a key to a hash for a multiget query if the hash (*value) is NULL it will be created
- [`db\apr_memcache_find_server`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L327) — Finds a Server object based on a hostname/port pair
- [`db\apr_memcache_find_server_hash`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L328) — Picks a server based on a hash
- [`db\apr_memcache_find_server_hash_default`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L329) — server selection compatible with the standard Perl Client.
- [`db\apr_memcache_getp`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L330) — Gets a value from the server, allocating the value out of p
- [`db\apr_memcache_multgetp`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L336) — Gets multiple values from the server, allocating the values out of p
- [`db\apr_sdbm_fetch`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L403) — Fetch an sdbm record value by key
- [`db\apr_sdbm_firstkey`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L404) — Retrieve the first record key from a dbm
- [`db\apr_sdbm_nextkey`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L406) — Retrieve the next record key from an sdbm

<a id="purpose-write"></a>
## Writing and deletion

- [`db\apr_dbm_delete`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L275) — Delete a dbm record value by key
- [`db\apr_memcache_delete`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L324) — Deletes a key from a server
- [`db\apr_memcache_set`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L340) — Sets a value by key on the server
- [`db\apr_sdbm_delete`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L402) — Delete an sdbm record value by key

<a id="purpose-storage"></a>
## Storage opening and options

- [`db\apr_dbm_close`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L274) — Close a dbm file previously opened by apr_dbm_open
- [`db\apr_dbm_exists`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L276) — Search for a key within the dbm
- [`db\apr_dbm_freedatum`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L279) — Proactively toss any memory associated with the apr_datum_t.
- [`db\apr_dbm_open`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L284) — Open a dbm file by file name
- [`db\apr_dbm_open_ex`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L285) — Open a dbm file by file name and type of DBM
- [`db\apr_dbm_store`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L286) — Store a dbm record value by key
- [`db\apr_memcache_add`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L319) — Adds value by key on the server
- [`db\apr_memcache_add_server`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L321) — Adds a server to a client object
- [`db\apr_memcache_create`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L322) — Creates a new memcached client object
- [`db\apr_memcache_decr`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L323)
- [`db\apr_memcache_disable_server`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L325)
- [`db\apr_memcache_enable_server`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L326) — Enables a Server for use again
- [`db\apr_memcache_hash`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L331) — Creates a crc32 hash used to split keys between servers
- [`db\apr_memcache_hash_crc32`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L332)
- [`db\apr_memcache_hash_default`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L333) — hash compatible with the standard Perl Client.
- [`db\apr_memcache_incr`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L335)
- [`db\apr_memcache_replace`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L337) — Replaces value by key on the server
- [`db\apr_memcache_server_create`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L338) — Creates a new Server Object
- [`db\apr_memcache_stats`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L341) — Query a server for statistics
- [`db\apr_memcache_version`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L342) — Query a server's version
- [`db\apr_sdbm_close`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L401) — Close an sdbm file previously opened by apr_sdbm_open
- [`db\apr_sdbm_lock`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L405) — Lock an sdbm database for concurency of multiple operations
- [`db\apr_sdbm_open`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L407) — Open an sdbm database by file name
- [`db\apr_sdbm_rdonly`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L408)
- [`db\apr_sdbm_store`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L409) — Store an sdbm record value by key
- [`db\apr_sdbm_unlock`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L410) — Release an sdbm lock previously aquired by apr_sdbm_lock

[All operator groups](../operators.en.md)
