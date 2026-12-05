# Data stores

Data stores — the Apache APR-util library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L8) | Additional APR services: encoding, containers, XML and data access. |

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

- [`db\dbm_fetch`](../../docs/core_catalog/bindings/db.lm2#L119) — Fetch a dbm record value by key
- [`db\dbm_firstkey`](../../docs/core_catalog/bindings/db.lm2#L397) — Retrieve the first record key from a dbm
- [`db\dbm_get_usednames`](../../docs/core_catalog/bindings/db.lm2#L494) — If the specified file/path were passed to apr_dbm_open(), return the actual file/path names which would be (created and) used.
- [`db\dbm_get_usednames_ex`](../../docs/core_catalog/bindings/db.lm2#L508) — If the specified file/path were passed to apr_dbm_open(), return the actual file/path names which would be (created and) used.
- [`db\dbm_geterror`](../../docs/core_catalog/bindings/db.lm2#L211) — Report more information when an apr_dbm function fails.
- [`db\dbm_nextkey`](../../docs/core_catalog/bindings/db.lm2#L402) — Retrieve the next record key from a dbm
- [`db\memcache_add_multget_key`](../../docs/core_catalog/bindings/db.lm2#L340) — Add a key to a hash for a multiget query if the hash (*value) is NULL it will be created
- [`db\memcache_find_server`](../../docs/core_catalog/bindings/db.lm2#L185) — Finds a Server object based on a hostname/port pair
- [`db\memcache_find_server_hash`](../../docs/core_catalog/bindings/db.lm2#L65) — Picks a server based on a hash
- [`db\memcache_find_server_hash_default`](../../docs/core_catalog/bindings/db.lm2#L149) — server selection compatible with the standard Perl Client.
- [`db\memcache_getp`](../../docs/core_catalog/bindings/db.lm2#L433) — Gets a value from the server, allocating the value out of p
- [`db\memcache_multgetp`](../../docs/core_catalog/bindings/db.lm2#L457) — Gets multiple values from the server, allocating the values out of p
- [`db\sdbm_fetch`](../../docs/core_catalog/bindings/db.lm2#L161) — Fetch an sdbm record value by key
- [`db\sdbm_firstkey`](../../docs/core_catalog/bindings/db.lm2#L371) — Retrieve the first record key from a dbm
- [`db\sdbm_nextkey`](../../docs/core_catalog/bindings/db.lm2#L376) — Retrieve the next record key from an sdbm

<a id="purpose-write"></a>
## Writing and deletion

Writing associates a key with a value; deletion removes that association. Local DBM stores and network memcache use their own handles and result codes.

| Arguments | Meaning and use |
| --- | --- |
| `mc`, `dbm`, `db` | A DBM/SDBM handle or a memcache client/server, obtained by opening the store or creating the client. |
| `key`, `data_size` | The key selects a record; its value is supplied or returned separately. A DBM datum contains an address and length; memcache uses a separate data size. |
| `baton` | A pool determines allocated-object lifetime; baton/cntxt passes user state to callbacks. |
| `timeout`, `flags` | Store name/type, open mode and permissions. In memcache, timeout/ttl controls item expiry or connection lifetime according to the operation. |

- [`db\dbm_delete`](../../docs/core_catalog/bindings/db.lm2#L49) — Delete a dbm record value by key
- [`db\memcache_delete`](../../docs/core_catalog/bindings/db.lm2#L197) — Deletes a key from a server
- [`db\memcache_set`](../../docs/core_catalog/bindings/db.lm2#L300) — Sets a value by key on the server
- [`db\sdbm_delete`](../../docs/core_catalog/bindings/db.lm2#L27) — Delete an sdbm record value by key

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

- [`db\dbm_close`](../../docs/core_catalog/bindings/db.lm2#L386) — Close a dbm file previously opened by apr_dbm_open
- [`db\dbm_exists`](../../docs/core_catalog/bindings/db.lm2#L54) — Search for a key within the dbm
- [`db\dbm_freedatum`](../../docs/core_catalog/bindings/db.lm2#L38) — Proactively toss any memory associated with the apr_datum_t.
- [`db\dbm_open`](../../docs/core_catalog/bindings/db.lm2#L256) — Open a dbm file by file name
- [`db\dbm_open_ex`](../../docs/core_catalog/bindings/db.lm2#L227) — Open a dbm file by file name and type of DBM
- [`db\dbm_store`](../../docs/core_catalog/bindings/db.lm2#L106) — Store a dbm record value by key
- [`db\memcache_add`](../../docs/core_catalog/bindings/db.lm2#L290) — Adds value by key on the server
- [`db\memcache_add_server`](../../docs/core_catalog/bindings/db.lm2#L444) — Adds a server to a client object
- [`db\memcache_create`](../../docs/core_catalog/bindings/db.lm2#L93) — Creates a new memcached client object
- [`db\memcache_decr`](../../docs/core_catalog/bindings/db.lm2#L314)
- [`db\memcache_disable_server`](../../docs/core_catalog/bindings/db.lm2#L413)
- [`db\memcache_enable_server`](../../docs/core_catalog/bindings/db.lm2#L418) — Enables a Server for use again
- [`db\memcache_hash`](../../docs/core_catalog/bindings/db.lm2#L173) — Creates a crc32 hash used to split keys between servers
- [`db\memcache_hash_crc32`](../../docs/core_catalog/bindings/db.lm2#L132)
- [`db\memcache_hash_default`](../../docs/core_catalog/bindings/db.lm2#L137) — hash compatible with the standard Perl Client.
- [`db\memcache_incr`](../../docs/core_catalog/bindings/db.lm2#L327)
- [`db\memcache_replace`](../../docs/core_catalog/bindings/db.lm2#L295) — Replaces value by key on the server
- [`db\memcache_server_create`](../../docs/core_catalog/bindings/db.lm2#L274) — Creates a new Server Object
- [`db\memcache_stats`](../../docs/core_catalog/bindings/db.lm2#L481) — Query a server for statistics
- [`db\memcache_version`](../../docs/core_catalog/bindings/db.lm2#L469) — Query a server's version
- [`db\sdbm_close`](../../docs/core_catalog/bindings/db.lm2#L350) — Close an sdbm file previously opened by apr_sdbm_open
- [`db\sdbm_lock`](../../docs/core_catalog/bindings/db.lm2#L15) — Lock an sdbm database for concurency of multiple operations
- [`db\sdbm_open`](../../docs/core_catalog/bindings/db.lm2#L242) — Open an sdbm database by file name
- [`db\sdbm_rdonly`](../../docs/core_catalog/bindings/db.lm2#L355)
- [`db\sdbm_store`](../../docs/core_catalog/bindings/db.lm2#L79) — Store an sdbm record value by key
- [`db\sdbm_unlock`](../../docs/core_catalog/bindings/db.lm2#L360) — Release an sdbm lock previously aquired by apr_sdbm_lock

[All operator groups](../operators.en.md)
