# Data stores

Data stores — the Apache APR-util library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

| Arguments | Meaning and use |
| --- | --- |
| `mc`, `dbm`, `db` | A DBM/SDBM handle or a memcache client/server, obtained by opening the store or creating the client. |
| `key`, `pkey`, `values`, `value`, `pvalue` | The key selects a record; its value is supplied or returned separately. A DBM datum contains an address and length; memcache uses a separate data size. |
| `pool`, `data_pool`, `baton`, `p`, `temp_pool` | A pool determines allocated-object lifetime; baton/cntxt passes user state to callbacks. |
| `pathname`, `type`, `flags` | Store name/type, open mode and permissions. In memcache, timeout/ttl controls item expiry or connection lifetime according to the operation. |
| `host`, `port`, `errcode`, `errbuf`, `errbufsize` | Server address and connection-pool limits; stats receives statistics. Diagnostics use an error code and a text buffer with explicit capacity. |

- [`db\apr_dbm_fetch`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4612) — Fetch a dbm record value by key
- [`db\apr_dbm_firstkey`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4626) — Retrieve the first record key from a dbm
- [`db\apr_dbm_get_usednames`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4652) — If the specified file/path were passed to apr_dbm_open(), return the actual file/path names which would be (created and) used.
- [`db\apr_dbm_get_usednames_ex`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4667) — If the specified file/path were passed to apr_dbm_open(), return the actual file/path names which would be (created and) used.
- [`db\apr_dbm_geterror`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4683) — Report more information when an apr_dbm function fails.
- [`db\apr_dbm_nextkey`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4698) — Retrieve the next record key from a dbm
- [`db\apr_memcache_add_multget_key`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5189) — Add a key to a hash for a multiget query if the hash (*value) is NULL it will be created
- [`db\apr_memcache_find_server`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5286) — Finds a Server object based on a hostname/port pair
- [`db\apr_memcache_find_server_hash`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5300) — Picks a server based on a hash
- [`db\apr_memcache_find_server_hash_default`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5313) — server selection compatible with the standard Perl Client.
- [`db\apr_memcache_getp`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5327) — Gets a value from the server, allocating the value out of p
- [`db\apr_memcache_multgetp`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5401) — Gets multiple values from the server, allocating the values out of p
- [`db\apr_sdbm_fetch`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6252) — Fetch an sdbm record value by key
- [`db\apr_sdbm_firstkey`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6266) — Retrieve the first record key from a dbm
- [`db\apr_sdbm_nextkey`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6292) — Retrieve the next record key from an sdbm

<a id="purpose-write"></a>
## Writing and deletion

Writing associates a key with a value; deletion removes that association. Local DBM stores and network memcache use their own handles and result codes.

| Arguments | Meaning and use |
| --- | --- |
| `mc`, `dbm`, `db` | A DBM/SDBM handle or a memcache client/server, obtained by opening the store or creating the client. |
| `key`, `data_size` | The key selects a record; its value is supplied or returned separately. A DBM datum contains an address and length; memcache uses a separate data size. |
| `baton` | A pool determines allocated-object lifetime; baton/cntxt passes user state to callbacks. |
| `timeout`, `flags` | Store name/type, open mode and permissions. In memcache, timeout/ttl controls item expiry or connection lifetime according to the operation. |

- [`db\apr_dbm_delete`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4586) — Delete a dbm record value by key
- [`db\apr_memcache_delete`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5246) — Deletes a key from a server
- [`db\apr_memcache_set`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5452) — Sets a value by key on the server
- [`db\apr_sdbm_delete`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6239) — Delete an sdbm record value by key

<a id="purpose-storage"></a>
## Storage opening and options

Open a storage file for DBM; create a client and add servers for memcache. Counters, statistics and server selection complement reads and writes.

| Arguments | Meaning and use |
| --- | --- |
| `mc`, `dbm`, `db`, `ms`, `server` | A DBM/SDBM handle or a memcache client/server, obtained by opening the store or creating the client. |
| `key`, `data`, `data_len`, `value`, `data_size` | The key selects a record; its value is supplied or returned separately. A DBM datum contains an address and length; memcache uses a separate data size. |
| `p`, `baton`, `cntxt` | A pool determines allocated-object lifetime; baton/cntxt passes user state to callbacks. |
| `name`, `mode`, `flags`, `type`, `perm`, `timeout`, `perms`, `ttl` | Store name/type, open mode and permissions. In memcache, timeout/ttl controls item expiry or connection lifetime according to the operation. |
| `n`, `host`, `port`, `min`, `smax`, `max`, `max_servers`, `stats` | Server address and connection-pool limits; stats receives statistics. Diagnostics use an error code and a text buffer with explicit capacity. |

- [`db\apr_dbm_close`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4574) — Close a dbm file previously opened by apr_dbm_open
- [`db\apr_dbm_exists`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4599) — Search for a key within the dbm
- [`db\apr_dbm_freedatum`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4639) — Proactively toss any memory associated with the apr_datum_t.
- [`db\apr_dbm_open`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4711) — Open a dbm file by file name
- [`db\apr_dbm_open_ex`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4727) — Open a dbm file by file name and type of DBM
- [`db\apr_dbm_store`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4744) — Store a dbm record value by key
- [`db\apr_memcache_add`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5172) — Adds value by key on the server
- [`db\apr_memcache_add_server`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5203) — Adds a server to a client object
- [`db\apr_memcache_create`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5216) — Creates a new memcached client object
- [`db\apr_memcache_decr`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5231)
- [`db\apr_memcache_disable_server`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5260)
- [`db\apr_memcache_enable_server`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5273) — Enables a Server for use again
- [`db\apr_memcache_hash`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5344) — Creates a crc32 hash used to split keys between servers
- [`db\apr_memcache_hash_crc32`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5358)
- [`db\apr_memcache_hash_default`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5372) — hash compatible with the standard Perl Client.
- [`db\apr_memcache_incr`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5386)
- [`db\apr_memcache_replace`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5416) — Replaces value by key on the server
- [`db\apr_memcache_server_create`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5433) — Creates a new Server Object
- [`db\apr_memcache_stats`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5469) — Query a server for statistics
- [`db\apr_memcache_version`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5483) — Query a server's version
- [`db\apr_sdbm_close`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6227) — Close an sdbm file previously opened by apr_sdbm_open
- [`db\apr_sdbm_lock`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6279) — Lock an sdbm database for concurency of multiple operations
- [`db\apr_sdbm_open`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6305) — Open an sdbm database by file name
- [`db\apr_sdbm_rdonly`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6321)
- [`db\apr_sdbm_store`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6333) — Store an sdbm record value by key
- [`db\apr_sdbm_unlock`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6348) — Release an sdbm lock previously aquired by apr_sdbm_lock

[All operator groups](../operators.en.md)
