# Data stores

Use the [common LMX interface](db-client.en.md) to read a row from MySQL or PostgreSQL and retrieve a document from MongoDB. Apache APR-util provides access to key-value stores.

[MySQL](db-mysql.en.md) · [PostgreSQL](db-postgresql.en.md) · [MongoDB](db-mongodb.en.md)

[All operator groups](../operators.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#example) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L9) | Additional APR services: encoding, containers, XML and data access. |

## Related groups

- [Document databases](db-document.en.md) — `db.document`.
- [Flash databases](db-flash.en.md) — `db.flash`.
- [Redis access](db-redis.en.md) — `db.redis`.
- [SQL databases](db-sql.en.md) — `db.sql`.
- [Vector search in SQL](db-sql-vector.en.md) — `db.sql\vector`.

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

- [`db.dbm_fetch`](../../docs/core_catalog/bindings/db.lm2#L274)

  Fetch a dbm record value by key

  **Call shape [`apr_dbm_fetch`](../../docs/core_catalog/bindings/db.lm2#L274):**

  ```lm2
  db.apr_util\dbm_fetch(input_dbm input_key input_pvalue)
  ```

  **C implementation:** [apr_dbm.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-220)

  Source: [apr_dbm.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-121) · [LMX adapter: db.lm2:264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-264) · [apr_dbm.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-127) · [LMX adapter: db.lm2:264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-264)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_7f2bb196cb2228e3).

  <a id="reading-method-capi_7f2bb196cb2228e3"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`db.dbm_firstkey`](../../docs/core_catalog/bindings/db.lm2#L287)

  Retrieve the first record key from a dbm

  **Call shape [`apr_dbm_firstkey`](../../docs/core_catalog/bindings/db.lm2#L287):**

  ```lm2
  db.apr_util\dbm_firstkey(input_dbm input_pkey)
  ```

  **C implementation:** [apr_dbm.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-242)

  Source: [apr_dbm.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-153) · [LMX adapter: db.lm2:279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-279) · [apr_dbm.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-158) · [LMX adapter: db.lm2:279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-279)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_512008832dec1efe).

  <a id="reading-method-capi_512008832dec1efe"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`db.dbm_get_usednames`](../../docs/core_catalog/bindings/db.lm2#L630)

  If the specified file/path were passed to apr_dbm_open(), return the actual file/path names which would be (created and) used. At most, two files may be used; used2 may be NULL if only one file is used. The dbm file(s) don't need to exist. This function only manipulates the pathnames.

  **Call shape [`apr_dbm_get_usednames`](../../docs/core_catalog/bindings/db.lm2#L630):**

  ```lm2
  db.apr_util\dbm_get_usednames(input_pool input_pathname input_used1 input_used2)
  ```

  **C implementation:** [apr_dbm.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-288)

  Source: [apr_dbm.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-205) · [LMX adapter: db.lm2:617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-617) · [apr_dbm.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-217) · [LMX adapter: db.lm2:617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-617)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_d05e60315cfecc43).

  <a id="reading-method-capi_d05e60315cfecc43"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`db.dbm_get_usednames_ex`](../../docs/core_catalog/bindings/db.lm2#L612)

  If the specified file/path were passed to apr_dbm_open(), return the actual file/path names which would be (created and) used. At most, two files may be used; used2 may be NULL if only one file is used. The dbm file(s) don't need to exist. This function only manipulates the pathnames.

  **Result:** An error if the specified type is invalid.

  **Call shape [`apr_dbm_get_usednames_ex`](../../docs/core_catalog/bindings/db.lm2#L612):**

  ```lm2
  db.apr_util\dbm_get_usednames_ex(input_pool input_type input_pathname input_used1 input_used2)
  ```

  **C implementation:** [apr_dbm.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-272)

  Source: [apr_dbm.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-185) · [LMX adapter: db.lm2:596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-596) · [apr_dbm.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-199) · [LMX adapter: db.lm2:596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-596)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_97f5c7a50d6273a9).

  <a id="reading-method-capi_97f5c7a50d6273a9"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`db.dbm_geterror`](../../docs/core_catalog/bindings/db.lm2#L312)

  Report more information when an apr_dbm function fails.

  **Result:** The errbuf parameter, for convenience.

  **Call shape [`apr_dbm_geterror`](../../docs/core_catalog/bindings/db.lm2#L312):**

  ```lm2
  db.apr_util\dbm_geterror(input_dbm input_errcode input_errbuf input_errbufsize)
  ```

  **C implementation:** [apr_dbm.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-257)

  Source: [apr_dbm.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-174) · [LMX adapter: db.lm2:299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-299) · [apr_dbm.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-183) · [LMX adapter: db.lm2:299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-299)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_0f108be064c1a753).

  <a id="reading-method-capi_0f108be064c1a753"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`db.dbm_nextkey`](../../docs/core_catalog/bindings/db.lm2#L294)

  Retrieve the next record key from a dbm

  **Call shape [`apr_dbm_nextkey`](../../docs/core_catalog/bindings/db.lm2#L294):**

  ```lm2
  db.apr_util\dbm_nextkey(input_dbm input_pkey)
  ```

  **C implementation:** [apr_dbm.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-247)

  Source: [apr_dbm.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-160) · [LMX adapter: db.lm2:279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-279) · [apr_dbm.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-165) · [LMX adapter: db.lm2:279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-279)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_0e2e91b990ac8996).

  <a id="reading-method-capi_0e2e91b990ac8996"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`db.memcache_add_multget_key`](../../docs/core_catalog/bindings/db.lm2#L644)

  Add a key to a hash for a multiget query if the hash (*value) is NULL it will be created

  **Call shape [`apr_memcache_add_multget_key`](../../docs/core_catalog/bindings/db.lm2#L644):**

  ```lm2
  db.apr_util\memcache_add_multget_key(input_data_pool input_key input_values)
  ```

  **C implementation:** [apr_memcache.c:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-1147)

  Source: [apr_memcache.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-255) · [LMX adapter: db.lm2:635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-635) · [apr_memcache.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-263) · [LMX adapter: db.lm2:635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-635)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_dc65b67bace5e8c0).

  <a id="reading-method-capi_dc65b67bace5e8c0"></a>

  [Explore: How a program allocates memory and releases it after use](../read.html?doc=html/reading/memory.en.md&lang=en)

- [`db.memcache_find_server`](../../docs/core_catalog/bindings/db.lm2#L405)

  Finds a Server object based on a hostname/port pair

  **Result:** Server with matching Hostname and Port, or NULL if none was found.

  **Call shape [`apr_memcache_find_server`](../../docs/core_catalog/bindings/db.lm2#L405):**

  ```lm2
  db.apr_util\memcache_find_server(input_mc input_host input_port)
  ```

  **C implementation:** [apr_memcache.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-210)

  Source: [apr_memcache.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-176) · [LMX adapter: db.lm2:394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-394) · [apr_memcache.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-183) · [LMX adapter: db.lm2:394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-394)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_456f4df0fd1e0324).

  <a id="reading-method-capi_456f4df0fd1e0324"></a>

  [Explore: How a program allocates memory and releases it after use](../read.html?doc=html/reading/memory.en.md&lang=en)

- [`db.memcache_find_server_hash`](../../docs/core_catalog/bindings/db.lm2#L356)

  Picks a server based on a hash

  **Result:** server that controls specified hash

  **Call shape [`apr_memcache_find_server_hash`](../../docs/core_catalog/bindings/db.lm2#L356):**

  ```lm2
  db.apr_util\memcache_find_server_hash(input_mc input_hash)
  ```

  <a id="worked-capi_2b6d3fc64f9f5bce"></a>
  **LMX example · `apr_memcache_find_server_hash`**

  Save the address returned by `memcache_find_server_hash` and check it before accessing the data.

  ```lm2
  address :@db.apr_util\apr_memcache_server_t db.apr_util\memcache_find_server_hash(mc hash)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  see: apr_memcache_hash

  </details>

  **C implementation:** [apr_memcache.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-149)

  Source: [apr_memcache.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-147) · [LMX adapter: db.lm2:347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-347) · [apr_memcache.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-154) · [LMX adapter: db.lm2:347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-347)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_2b6d3fc64f9f5bce).

  <a id="reading-method-capi_2b6d3fc64f9f5bce"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`db.memcache_find_server_hash_default`](../../docs/core_catalog/bindings/db.lm2#L209)

  server selection compatible with the standard Perl Client.

  **Call shape [`apr_memcache_find_server_hash_default`](../../docs/core_catalog/bindings/db.lm2#L209):**

  ```lm2
  db.apr_util\memcache_find_server_hash_default(input_baton input_mc input_hash)
  ```

  **C implementation:** [apr_memcache.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-160)

  Source: [apr_memcache.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-157) · [LMX adapter: db.lm2:198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-198) · [apr_memcache.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-160) · [LMX adapter: db.lm2:198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-198)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_9d170f44d549ae52).

  <a id="reading-method-capi_9d170f44d549ae52"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`db.memcache_getp`](../../docs/core_catalog/bindings/db.lm2#L535)

  Gets a value from the server, allocating the value out of p

  **Call shape [`apr_memcache_getp`](../../docs/core_catalog/bindings/db.lm2#L535):**

  ```lm2
  db.apr_util\memcache_getp(input_mc input_p input_key input_baton input_len input_flags)
  ```

  **C implementation:** [apr_memcache.c:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-757)

  Source: [apr_memcache.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-237) · [LMX adapter: db.lm2:519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-519) · [apr_memcache.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-247) · [LMX adapter: db.lm2:519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-519)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_7faa0608d08e93a9).

  <a id="reading-method-capi_7faa0608d08e93a9"></a>

  [Explore: How a program allocates memory and releases it after use](../read.html?doc=html/reading/memory.en.md&lang=en)

- [`db.memcache_multgetp`](../../docs/core_catalog/bindings/db.lm2#L552)

  Gets multiple values from the server, allocating the values out of p

  **Call shape [`apr_memcache_multgetp`](../../docs/core_catalog/bindings/db.lm2#L552):**

  ```lm2
  db.apr_util\memcache_multgetp(input_mc input_temp_pool input_data_pool input_values)
  ```

  **C implementation:** [apr_memcache.c:1206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-1206)

  Source: [apr_memcache.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-267) · [LMX adapter: db.lm2:540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-540) · [apr_memcache.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-277) · [LMX adapter: db.lm2:540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-540)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_b2fee75698c739e2).

  <a id="reading-method-capi_b2fee75698c739e2"></a>

  [Explore: How a program allocates memory and releases it after use](../read.html?doc=html/reading/memory.en.md&lang=en)

- [`db.sdbm_fetch`](../../docs/core_catalog/bindings/db.lm2#L727)

  Fetch an sdbm record value by key

  **Call shape [`apr_sdbm_fetch`](../../docs/core_catalog/bindings/db.lm2#L727):**

  ```lm2
  db.apr_util\sdbm_fetch(input_db input_value input_key)
  ```

  **C implementation:** [sdbm.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=en#line-186)

  Source: [apr_sdbm.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-119) · [LMX adapter: db.lm2:717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-717) · [apr_sdbm.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-125) · [LMX adapter: db.lm2:717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-717)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_03c75b7017e169b0).

  <a id="reading-method-capi_03c75b7017e169b0"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`db.sdbm_firstkey`](../../docs/core_catalog/bindings/db.lm2#L705)

  Retrieve the first record key from a dbm The keys returned are not ordered. To traverse the list of keys for an sdbm opened with APR_SHARELOCK, the caller must use apr_sdbm_lock prior to retrieving the first record, and hold the lock until after the last call to apr_sdbm_nextkey.

  **Call shape [`apr_sdbm_firstkey`](../../docs/core_catalog/bindings/db.lm2#L705):**

  ```lm2
  db.apr_util\sdbm_firstkey(input_db input_key)
  ```

  **C implementation:** [sdbm.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=en#line-405)

  Source: [apr_sdbm.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-152) · [LMX adapter: db.lm2:695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-695) · [apr_sdbm.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-161) · [LMX adapter: db.lm2:695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-695)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_95d188689366ea65).

  <a id="reading-method-capi_95d188689366ea65"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`db.sdbm_nextkey`](../../docs/core_catalog/bindings/db.lm2#L712)

  Retrieve the next record key from an sdbm

  **Call shape [`apr_sdbm_nextkey`](../../docs/core_catalog/bindings/db.lm2#L712):**

  ```lm2
  db.apr_util\sdbm_nextkey(input_db input_key)
  ```

  **C implementation:** [sdbm.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=en#line-427)

  Source: [apr_sdbm.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-163) · [LMX adapter: db.lm2:695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-695) · [apr_sdbm.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-168) · [LMX adapter: db.lm2:695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-695)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_9d0f48b2143b074c).

  <a id="reading-method-capi_9d0f48b2143b074c"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

<a id="purpose-write"></a>
## Writing and deletion

Writing associates a key with a value; deletion removes that association. Local DBM stores and network memcache use their own handles and result codes.

| Arguments | Meaning and use |
| --- | --- |
| `mc`, `dbm`, `db` | A DBM/SDBM handle or a memcache client/server, obtained by opening the store or creating the client. |
| `key`, `data_size` | The key selects a record; its value is supplied or returned separately. A DBM datum contains an address and length; memcache uses a separate data size. |
| `baton` | A pool determines allocated-object lifetime; baton/cntxt passes user state to callbacks. |
| `timeout`, `flags` | Store name/type, open mode and permissions. In memcache, timeout/ttl controls item expiry or connection lifetime according to the operation. |

- [`db.dbm_delete`](../../docs/core_catalog/bindings/db.lm2#L233)

  Delete a dbm record value by key It is not an error to delete a non-existent record.

  **Call shape [`apr_dbm_delete`](../../docs/core_catalog/bindings/db.lm2#L233):**

  ```lm2
  db.apr_util\dbm_delete(input_dbm input_key)
  ```

  <a id="worked-capi_24b7bb54c796a78b"></a>
  **LMX example · `apr_dbm_delete`**

  Call `dbm_delete` once and compare the status with the one expected for this case.

  ```lm2
  observed :db.apr_util\apr_status_t db.apr_util\dbm_delete(dbm key)
  matched :int (observed = expectedStatus)
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [apr_dbm.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-232)

  Source: [apr_dbm.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-138) · [LMX adapter: db.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-225) · [apr_dbm.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-144) · [LMX adapter: db.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-225)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_24b7bb54c796a78b).

  <a id="reading-method-capi_24b7bb54c796a78b"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`db.memcache_delete`](../../docs/core_catalog/bindings/db.lm2#L420)

  Deletes a key from a server

  **Call shape [`apr_memcache_delete`](../../docs/core_catalog/bindings/db.lm2#L420):**

  ```lm2
  db.apr_util\memcache_delete(input_mc input_key input_timeout)
  ```

  **C implementation:** [apr_memcache.c:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-889)

  Source: [apr_memcache.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-333) · [LMX adapter: db.lm2:410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-410) · [apr_memcache.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-339) · [LMX adapter: db.lm2:410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-410)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_7da03f3e2e1c21e3).

  <a id="reading-method-capi_7da03f3e2e1c21e3"></a>

  [Explore: How a program allocates memory and releases it after use](../read.html?doc=html/reading/memory.en.md&lang=en)

- [`db.memcache_set`](../../docs/core_catalog/bindings/db.lm2#L482)

  Sets a value by key on the server

  **Call shape [`apr_memcache_set`](../../docs/core_catalog/bindings/db.lm2#L482):**

  ```lm2
  db.apr_util\memcache_set(input_mc input_key input_baton input_data_size input_timeout input_flags)
  ```

  **C implementation:** [apr_memcache.c:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-691)

  Source: [apr_memcache.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-282) · [LMX adapter: db.lm2:442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-442) · [apr_memcache.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-291) · [LMX adapter: db.lm2:442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-442)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_7c4ba6470f4f3f72).

  <a id="reading-method-capi_7c4ba6470f4f3f72"></a>

  [Explore: How a program allocates memory and releases it after use](../read.html?doc=html/reading/memory.en.md&lang=en)

- [`db.sdbm_delete`](../../docs/core_catalog/bindings/db.lm2#L674)

  Delete an sdbm record value by key It is not an error to delete a non-existent record.

  **Call shape [`apr_sdbm_delete`](../../docs/core_catalog/bindings/db.lm2#L674):**

  ```lm2
  db.apr_util\sdbm_delete(input_db input_key)
  ```

  **C implementation:** [sdbm.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=en#line-218)

  Source: [apr_sdbm.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-143) · [LMX adapter: db.lm2:666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-666) · [apr_sdbm.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-149) · [LMX adapter: db.lm2:666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-666)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_51e17f8493138e3d).

  <a id="reading-method-capi_51e17f8493138e3d"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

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

- [`db.dbm_close`](../../docs/core_catalog/bindings/db.lm2#L808)

  Close a dbm file previously opened by apr_dbm_open

  **Call shape [`apr_dbm_close`](../../docs/core_catalog/bindings/db.lm2#L808):**

  ```lm2
  db.apr_util\dbm_close(input_dbm)
  ```

  **C implementation:** [apr_dbm.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-215)

  Source: [apr_dbm.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-115) · [LMX adapter: db.lm2:803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-803) · [apr_dbm.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-119) · [LMX adapter: db.lm2:803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-803)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_7026fee57f8e0ae9).

  <a id="reading-method-capi_7026fee57f8e0ae9"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`db.dbm_exists`](../../docs/core_catalog/bindings/db.lm2#L245)

  Search for a key within the dbm

  **Call shape [`apr_dbm_exists`](../../docs/core_catalog/bindings/db.lm2#L245):**

  ```lm2
  db.apr_util\dbm_exists(input_dbm input_key)
  ```

  **C implementation:** [apr_dbm.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-237)

  Source: [apr_dbm.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-146) · [LMX adapter: db.lm2:237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-237) · [apr_dbm.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-151) · [LMX adapter: db.lm2:237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-237)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_edb335f19c671368).

  <a id="reading-method-capi_edb335f19c671368"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`db.dbm_freedatum`](../../docs/core_catalog/bindings/db.lm2#L221)

  Proactively toss any memory associated with the apr_datum_t.

  **Call shape [`apr_dbm_freedatum`](../../docs/core_catalog/bindings/db.lm2#L221):**

  ```lm2
  db.apr_util\dbm_freedatum(input_dbm input_data)
  ```

  **C implementation:** [apr_dbm.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-252)

  Source: [apr_dbm.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-167) · [LMX adapter: db.lm2:214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-214) · [apr_dbm.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-172) · [LMX adapter: db.lm2:214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-214)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_606fbf4113556aaa).

  <a id="reading-method-capi_606fbf4113556aaa"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`db.dbm_open`](../../docs/core_catalog/bindings/db.lm2#L749)

  Open a dbm file by file name The dbm name may not be a true file name, as many dbm packages append suffixes for seperate data and index files.

  **Call shape [`apr_dbm_open`](../../docs/core_catalog/bindings/db.lm2#L749):**

  ```lm2
  db.apr_util\dbm_open(input_dbm input_name input_mode input_perm input_cntxt)
  ```

  **C implementation:** [apr_dbm.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-208)

  Source: [apr_dbm.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-95) · [LMX adapter: db.lm2:732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-732) · [apr_dbm.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-111) · [LMX adapter: db.lm2:732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-732)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_fdf570a0e1102c99).

  <a id="reading-method-capi_fdf570a0e1102c99"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`db.dbm_open_ex`](../../docs/core_catalog/bindings/db.lm2#L775)

  Open a dbm file by file name and type of DBM The dbm name may not be a true file name, as many dbm packages append suffixes for seperate data and index files. In apr-util 0.9 and 1.x, the type arg was case insensitive. This was highly inefficient, and as of 2.x the dbm name must be provided in the correct case (lower case for all bundled providers)

  **Call shape [`apr_dbm_open_ex`](../../docs/core_catalog/bindings/db.lm2#L775):**

  ```lm2
  db.apr_util\dbm_open_ex(input_dbm input_type input_name input_mode input_perm input_cntxt)
  ```

  **C implementation:** [apr_dbm.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-193)

  Source: [apr_dbm.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-61) · [LMX adapter: db.lm2:754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-754) · [apr_dbm.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-89) · [LMX adapter: db.lm2:754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-754)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_44e6098ad66969fb).

  <a id="reading-method-capi_44e6098ad66969fb"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`db.dbm_store`](../../docs/core_catalog/bindings/db.lm2#L259)

  Store a dbm record value by key

  **Call shape [`apr_dbm_store`](../../docs/core_catalog/bindings/db.lm2#L259):**

  ```lm2
  db.apr_util\dbm_store(input_dbm input_key input_value)
  ```

  **C implementation:** [apr_dbm.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-226)

  Source: [apr_dbm.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-129) · [LMX adapter: db.lm2:250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-250) · [apr_dbm.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-135) · [LMX adapter: db.lm2:250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-250)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_759a2985990f25c3).

  <a id="reading-method-capi_759a2985990f25c3"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`db.memcache_add`](../../docs/core_catalog/bindings/db.lm2#L459)

  Adds value by key on the server

  **Result:** APR_SUCCESS if the key was added, APR_EEXIST if the key
  already exists on the server.

  **Call shape [`apr_memcache_add`](../../docs/core_catalog/bindings/db.lm2#L459):**

  ```lm2
  db.apr_util\memcache_add(input_mc input_key input_baton input_data_size input_timeout input_flags)
  ```

  **C implementation:** [apr_memcache.c:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-706)

  Source: [apr_memcache.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-298) · [LMX adapter: db.lm2:442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-442) · [apr_memcache.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-309) · [LMX adapter: db.lm2:442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-442)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_95b2ceac299340d7).

  <a id="reading-method-capi_95b2ceac299340d7"></a>

  [Explore: How a program allocates memory and releases it after use](../read.html?doc=html/reading/memory.en.md&lang=en)

- [`db.memcache_add_server`](../../docs/core_catalog/bindings/db.lm2#L514)

  Adds a server to a client object Adding servers is not thread safe, and should be done once at startup.

  **Call shape [`apr_memcache_add_server`](../../docs/core_catalog/bindings/db.lm2#L514):**

  ```lm2
  db.apr_util\memcache_add_server(input_mc input_server)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: Changing servers after startup may cause keys to go to
  different servers.

  </details>

  **C implementation:** [apr_memcache.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-132)

  Source: [apr_memcache.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-164) · [LMX adapter: db.lm2:506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-506) · [apr_memcache.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-172) · [LMX adapter: db.lm2:506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-506)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_92aa75cf9e6612c8).

  <a id="reading-method-capi_92aa75cf9e6612c8"></a>

  [Explore: How a program allocates memory and releases it after use](../read.html?doc=html/reading/memory.en.md&lang=en)

- [`db.memcache_create`](../../docs/core_catalog/bindings/db.lm2#L569)

  Creates a new memcached client object

  **Call shape [`apr_memcache_create`](../../docs/core_catalog/bindings/db.lm2#L569):**

  ```lm2
  db.apr_util\memcache_create(input_p input_max_servers input_flags input_mc)
  ```

  **C implementation:** [apr_memcache.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-448)

  Source: [apr_memcache.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-225) · [LMX adapter: db.lm2:557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-557) · [apr_memcache.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-232) · [LMX adapter: db.lm2:557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-557)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_64982c7826ce7213).

  <a id="reading-method-capi_64982c7826ce7213"></a>

  [Explore: How a program allocates memory and releases it after use](../read.html?doc=html/reading/memory.en.md&lang=en)

- [`db.memcache_decr`](../../docs/core_catalog/bindings/db.lm2#L373)

  Decrements a value

  **Call shape [`apr_memcache_decr`](../../docs/core_catalog/bindings/db.lm2#L373):**

  ```lm2
  db.apr_util\memcache_decr(input_mc input_key input_n input_new_value)
  ```

  **C implementation:** [apr_memcache.c:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-1043)

  Source: [apr_memcache.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-355) · [LMX adapter: db.lm2:361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-361) · [apr_memcache.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-362) · [LMX adapter: db.lm2:361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-361)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_603189dd797aa704).

  <a id="reading-method-capi_603189dd797aa704"></a>

  [Explore: How a program allocates memory and releases it after use](../read.html?doc=html/reading/memory.en.md&lang=en)

- [`db.memcache_disable_server`](../../docs/core_catalog/bindings/db.lm2#L495)

  Disable a Server

  **Call shape [`apr_memcache_disable_server`](../../docs/core_catalog/bindings/db.lm2#L495):**

  ```lm2
  db.apr_util\memcache_disable_server(input_mc input_ms)
  ```

  **C implementation:** [apr_memcache.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-283)

  Source: [apr_memcache.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-196) · [LMX adapter: db.lm2:487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-487) · [apr_memcache.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-201) · [LMX adapter: db.lm2:487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-487)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_77abd9a50fb77688).

  <a id="reading-method-capi_77abd9a50fb77688"></a>

  [Explore: How a program allocates memory and releases it after use](../read.html?doc=html/reading/memory.en.md&lang=en)

- [`db.memcache_enable_server`](../../docs/core_catalog/bindings/db.lm2#L502)

  Enables a Server for use again

  **Call shape [`apr_memcache_enable_server`](../../docs/core_catalog/bindings/db.lm2#L502):**

  ```lm2
  db.apr_util\memcache_enable_server(input_mc input_ms)
  ```

  **C implementation:** [apr_memcache.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-271)

  Source: [apr_memcache.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-187) · [LMX adapter: db.lm2:487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-487) · [apr_memcache.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-192) · [LMX adapter: db.lm2:487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-487)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_29c17075638c577f).

  <a id="reading-method-capi_29c17075638c577f"></a>

  [Explore: How a program allocates memory and releases it after use](../read.html?doc=html/reading/memory.en.md&lang=en)

- [`db.memcache_hash`](../../docs/core_catalog/bindings/db.lm2#L437)

  Creates a crc32 hash used to split keys between servers The crc32 hash is not compatible with old memcached clients.

  **Result:** crc32 hash of data

  **Call shape [`apr_memcache_hash`](../../docs/core_catalog/bindings/db.lm2#L437):**

  ```lm2
  db.apr_util\memcache_hash(input_mc input_data input_data_len)
  ```

  <a id="worked-capi_8c3eacb21d55add6"></a>
  **LMX example · `apr_memcache_hash`**

  Collect the inputs of `memcache_hash` in one method description.

  ```lm2
  ReadMemcacheHash:
      mc :@db.apr_util\apr_memcache_t
      const: data :@char
      const: data_len :db.apr_util\apr_size_t
      return: db.apr_util\apr_uint32_t
      run:
          return: db.apr_util\memcache_hash(mc data data_len)
  ```

  Calling `run` yields a `apr_uint32_t` value that another method of the same input type can receive.

  **C implementation:** [apr_memcache.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-566)

  Source: [apr_memcache.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-121) · [LMX adapter: db.lm2:425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-425) · [apr_memcache.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-129) · [LMX adapter: db.lm2:425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-425)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_8c3eacb21d55add6).

  <a id="reading-method-capi_8c3eacb21d55add6"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`db.memcache_hash_crc32`](../../docs/core_catalog/bindings/db.lm2#L184)

  Pure CRC32 Hash. Used by some clients.

  **Call shape [`apr_memcache_hash_crc32`](../../docs/core_catalog/bindings/db.lm2#L184):**

  ```lm2
  db.apr_util\memcache_hash_crc32(input_baton input_data input_data_len)
  ```

  **C implementation:** [apr_memcache.c:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-542)

  Source: [apr_memcache.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-133) · [LMX adapter: db.lm2:173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-173) · [apr_memcache.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-136) · [LMX adapter: db.lm2:173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-173)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_794037e333283ba7).

  <a id="reading-method-capi_794037e333283ba7"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`db.memcache_hash_default`](../../docs/core_catalog/bindings/db.lm2#L193)

  hash compatible with the standard Perl Client.

  **Call shape [`apr_memcache_hash_default`](../../docs/core_catalog/bindings/db.lm2#L193):**

  ```lm2
  db.apr_util\memcache_hash_default(input_baton input_data input_data_len)
  ```

  **C implementation:** [apr_memcache.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-556)

  Source: [apr_memcache.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-140) · [LMX adapter: db.lm2:173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-173) · [apr_memcache.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-143) · [LMX adapter: db.lm2:173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-173)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_f9653edc442fba7e).

  <a id="reading-method-capi_f9653edc442fba7e"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`db.memcache_incr`](../../docs/core_catalog/bindings/db.lm2#L389)

  Increments a value

  **Call shape [`apr_memcache_incr`](../../docs/core_catalog/bindings/db.lm2#L389):**

  ```lm2
  db.apr_util\memcache_incr(input_mc input_key input_n input_nv)
  ```

  **C implementation:** [apr_memcache.c:1028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-1028)

  Source: [apr_memcache.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-343) · [LMX adapter: db.lm2:377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-377) · [apr_memcache.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-350) · [LMX adapter: db.lm2:377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-377)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_85cb906e34078fa8).

  <a id="reading-method-capi_85cb906e34078fa8"></a>

  [Explore: How a program allocates memory and releases it after use](../read.html?doc=html/reading/memory.en.md&lang=en)

- [`db.memcache_replace`](../../docs/core_catalog/bindings/db.lm2#L471)

  Replaces value by key on the server

  **Result:** APR_SUCCESS if the key was added, APR_EEXIST if the key
  did not exist on the server.

  **Call shape [`apr_memcache_replace`](../../docs/core_catalog/bindings/db.lm2#L471):**

  ```lm2
  db.apr_util\memcache_replace(input_mc input_key input_baton input_data_size input_timeout input_flags)
  ```

  **C implementation:** [apr_memcache.c:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-721)

  Source: [apr_memcache.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-316) · [LMX adapter: db.lm2:442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-442) · [apr_memcache.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-327) · [LMX adapter: db.lm2:442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-442)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_72ee629275c2064b).

  <a id="reading-method-capi_72ee629275c2064b"></a>

  [Explore: How a program allocates memory and releases it after use](../read.html?doc=html/reading/memory.en.md&lang=en)

- [`db.memcache_server_create`](../../docs/core_catalog/bindings/db.lm2#L591)

  Creates a new Server Object min, smax, and max are only used when APR_HAS_THREADS

  **Call shape [`apr_memcache_server_create`](../../docs/core_catalog/bindings/db.lm2#L591):**

  ```lm2
  db.apr_util\memcache_server_create(input_p input_host input_port input_min input_smax input_max input_ttl input_ns)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: apr_reslist_create

  </details>

  **C implementation:** [apr_memcache.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-399)

  Source: [apr_memcache.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-204) · [LMX adapter: db.lm2:574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-574) · [apr_memcache.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-217) · [LMX adapter: db.lm2:574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-574)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_6b395613eb883ed7).

  <a id="reading-method-capi_6b395613eb883ed7"></a>

  [Explore: How a program allocates memory and releases it after use](../read.html?doc=html/reading/memory.en.md&lang=en)

- [`db.memcache_stats`](../../docs/core_catalog/bindings/db.lm2#L327)

  Query a server for statistics

  **Call shape [`apr_memcache_stats`](../../docs/core_catalog/bindings/db.lm2#L327):**

  ```lm2
  db.apr_util\memcache_stats(input_ms input_p input_stats)
  ```

  **C implementation:** [apr_memcache.c:1687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-1687)

  Source: [apr_memcache.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-427) · [LMX adapter: db.lm2:317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-317) · [apr_memcache.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-433) · [LMX adapter: db.lm2:317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-317)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_8980fbd56ecd6fa2).

  <a id="reading-method-capi_8980fbd56ecd6fa2"></a>

  [Explore: How a program allocates memory and releases it after use](../read.html?doc=html/reading/memory.en.md&lang=en)

- [`db.memcache_version`](../../docs/core_catalog/bindings/db.lm2#L342)

  Query a server's version

  **Call shape [`apr_memcache_version`](../../docs/core_catalog/bindings/db.lm2#L342):**

  ```lm2
  db.apr_util\memcache_version(input_ms input_p input_baton)
  ```

  **C implementation:** [apr_memcache.c:1059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-1059)

  Source: [apr_memcache.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-367) · [LMX adapter: db.lm2:332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-332) · [apr_memcache.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-374) · [LMX adapter: db.lm2:332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-332)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_04c4c2555bbefdf2).

  <a id="reading-method-capi_04c4c2555bbefdf2"></a>

  [Explore: How a program allocates memory and releases it after use](../read.html?doc=html/reading/memory.en.md&lang=en)

- [`db.sdbm_close`](../../docs/core_catalog/bindings/db.lm2#L819)

  Close an sdbm file previously opened by apr_sdbm_open

  **Call shape [`apr_sdbm_close`](../../docs/core_catalog/bindings/db.lm2#L819):**

  ```lm2
  db.apr_util\sdbm_close(input_db)
  ```

  **C implementation:** [sdbm.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=en#line-181)

  Source: [apr_sdbm.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-90) · [LMX adapter: db.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-813) · [apr_sdbm.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-94) · [LMX adapter: db.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-813)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_b3631c9a235488a1).

  <a id="reading-method-capi_b3631c9a235488a1"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`db.sdbm_lock`](../../docs/core_catalog/bindings/db.lm2#L690)

  Lock an sdbm database for concurency of multiple operations Calls to apr_sdbm_lock may be nested. All apr_sdbm functions perform implicit locking. Since an APR_FLOCK_SHARED lock cannot be portably promoted to an APR_FLOCK_EXCLUSIVE lock, apr_sdbm_store and apr_sdbm_delete calls will fail if an APR_FLOCK_SHARED lock is held. The apr_sdbm_lock call requires the database to be opened with the APR_SHARELOCK mode value.

  **Call shape [`apr_sdbm_lock`](../../docs/core_catalog/bindings/db.lm2#L690):**

  ```lm2
  db.apr_util\sdbm_lock(input_db input_type)
  ```

  **C implementation:** [sdbm_lock.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm_lock.c&lang=en#line-25)

  Source: [apr_sdbm.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-96) · [LMX adapter: db.lm2:679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-679) · [apr_sdbm.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-111) · [LMX adapter: db.lm2:679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-679)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_1a689573b3ef2860).

  <a id="reading-method-capi_1a689573b3ef2860"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`db.sdbm_open`](../../docs/core_catalog/bindings/db.lm2#L798)

  Open an sdbm database by file name The sdbm name is not a true file name, as sdbm appends suffixes for seperate data and index files.

  **Call shape [`apr_sdbm_open`](../../docs/core_catalog/bindings/db.lm2#L798):**

  ```lm2
  db.apr_util\sdbm_open(input_db input_name input_mode input_perms input_p)
  ```

  **C implementation:** [sdbm.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=en#line-171)

  Source: [apr_sdbm.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-68) · [LMX adapter: db.lm2:780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-780) · [apr_sdbm.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-86) · [LMX adapter: db.lm2:780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-780)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_6bb49cc1a685f934).

  <a id="reading-method-capi_6bb49cc1a685f934"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`db.sdbm_rdonly`](../../docs/core_catalog/bindings/db.lm2#L835)

  Returns true if the sdbm database opened for read-only access

  **Call shape [`apr_sdbm_rdonly`](../../docs/core_catalog/bindings/db.lm2#L835):**

  ```lm2
  db.apr_util\sdbm_rdonly(input_db)
  ```

  **C implementation:** [sdbm.c:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=en#line-577)

  Source: [apr_sdbm.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-170) · [LMX adapter: db.lm2:829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-829) · [apr_sdbm.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-174) · [LMX adapter: db.lm2:829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-829)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_abf2b51056f12322).

  <a id="reading-method-capi_abf2b51056f12322"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`db.sdbm_store`](../../docs/core_catalog/bindings/db.lm2#L661)

  Store an sdbm record value by key

  **Call shape [`apr_sdbm_store`](../../docs/core_catalog/bindings/db.lm2#L661):**

  ```lm2
  db.apr_util\sdbm_store(input_db input_key input_value input_opt)
  ```

  **C implementation:** [sdbm.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=en#line-244)

  Source: [apr_sdbm.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-129) · [LMX adapter: db.lm2:649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-649) · [apr_sdbm.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-140) · [LMX adapter: db.lm2:649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-649)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_eef53e8a725c1929).

  <a id="reading-method-capi_eef53e8a725c1929"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`db.sdbm_unlock`](../../docs/core_catalog/bindings/db.lm2#L825)

  Release an sdbm lock previously aquired by apr_sdbm_lock

  **Call shape [`apr_sdbm_unlock`](../../docs/core_catalog/bindings/db.lm2#L825):**

  ```lm2
  db.apr_util\sdbm_unlock(input_db)
  ```

  **C implementation:** [sdbm_lock.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm_lock.c&lang=en#line-71)

  Source: [apr_sdbm.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-113) · [LMX adapter: db.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-813) · [apr_sdbm.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-117) · [LMX adapter: db.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-813)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_a72d9ada74410c64).

  <a id="reading-method-capi_a72d9ada74410c64"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

[All operator groups](../operators.en.md)
