# Data stores

Data stores — the Apache APR-util library.

[All operator groups](../operators.en.md)

Group: `db`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Additional APR services: encoding, containers, XML and data access. |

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

DBM and SDBM look up records by key and support key iteration. Memcache retrieves server-side values, including multiple keys in one request; the selected API defines result ownership and lifetime.

- `db\apr_dbm_fetch` — Fetch a dbm record value by key
- `db\apr_dbm_firstkey` — Retrieve the first record key from a dbm
- `db\apr_dbm_get_usednames` — If the specified file/path were passed to apr_dbm_open(), return the actual file/path names which would be (created and) used.
- `db\apr_dbm_get_usednames_ex` — If the specified file/path were passed to apr_dbm_open(), return the actual file/path names which would be (created and) used.
- `db\apr_dbm_geterror` — Report more information when an apr_dbm function fails.
- `db\apr_dbm_nextkey` — Retrieve the next record key from a dbm
- `db\apr_memcache_add_multget_key` — Add a key to a hash for a multiget query if the hash (*value) is NULL it will be created
- `db\apr_memcache_find_server` — Finds a Server object based on a hostname/port pair
- `db\apr_memcache_find_server_hash` — Picks a server based on a hash
- `db\apr_memcache_find_server_hash_default` — server selection compatible with the standard Perl Client.
- `db\apr_memcache_getp` — Gets a value from the server, allocating the value out of p
- `db\apr_memcache_multgetp` — Gets multiple values from the server, allocating the values out of p
- `db\apr_sdbm_fetch` — Fetch an sdbm record value by key
- `db\apr_sdbm_firstkey` — Retrieve the first record key from a dbm
- `db\apr_sdbm_nextkey` — Retrieve the next record key from an sdbm

<a id="purpose-write"></a>
## Writing and deletion

Writing associates a key with a value; deletion removes that association. Local DBM stores and network memcache use their own handles and result codes.

- `db\apr_dbm_delete` — Delete a dbm record value by key
- `db\apr_memcache_delete` — Deletes a key from a server
- `db\apr_memcache_set` — Sets a value by key on the server
- `db\apr_sdbm_delete` — Delete an sdbm record value by key

<a id="purpose-storage"></a>
## Storage opening and options

Open a storage file for DBM; create a client and add servers for memcache. Counters, statistics and server selection complement reads and writes.

- `db\apr_dbm_close` — Close a dbm file previously opened by apr_dbm_open
- `db\apr_dbm_exists` — Search for a key within the dbm
- `db\apr_dbm_freedatum` — Proactively toss any memory associated with the apr_datum_t.
- `db\apr_dbm_open` — Open a dbm file by file name
- `db\apr_dbm_open_ex` — Open a dbm file by file name and type of DBM
- `db\apr_dbm_store` — Store a dbm record value by key
- `db\apr_memcache_add` — Adds value by key on the server
- `db\apr_memcache_add_server` — Adds a server to a client object
- `db\apr_memcache_create` — Creates a new memcached client object
- `db\apr_memcache_decr`
- `db\apr_memcache_disable_server`
- `db\apr_memcache_enable_server` — Enables a Server for use again
- `db\apr_memcache_hash` — Creates a crc32 hash used to split keys between servers
- `db\apr_memcache_hash_crc32`
- `db\apr_memcache_hash_default` — hash compatible with the standard Perl Client.
- `db\apr_memcache_incr`
- `db\apr_memcache_replace` — Replaces value by key on the server
- `db\apr_memcache_server_create` — Creates a new Server Object
- `db\apr_memcache_stats` — Query a server for statistics
- `db\apr_memcache_version` — Query a server's version
- `db\apr_sdbm_close` — Close an sdbm file previously opened by apr_sdbm_open
- `db\apr_sdbm_lock` — Lock an sdbm database for concurency of multiple operations
- `db\apr_sdbm_open` — Open an sdbm database by file name
- `db\apr_sdbm_rdonly`
- `db\apr_sdbm_store` — Store an sdbm record value by key
- `db\apr_sdbm_unlock` — Release an sdbm lock previously aquired by apr_sdbm_lock

[All operator groups](../operators.en.md)
