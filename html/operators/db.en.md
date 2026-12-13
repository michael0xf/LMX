# Data stores

Data stores — the Apache APR-util library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#example) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L10) | Additional APR services: encoding, containers, XML and data access. |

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

- [`db\dbm_fetch`](../../docs/core_catalog/bindings/db.lm2#L275)

  Fetch a dbm record value by key

  **Call shape [`apr_dbm_fetch`](../../docs/core_catalog/bindings/db.lm2#L275):**

  ```lm2
  db\apr_util\dbm_fetch(input_dbm input_key input_pvalue)
  ```

  **C implementation:** [apr_dbm.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-220)

  Source: [apr_dbm.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-121) · [LMX adapter: db.lm2:265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-265) · [apr_dbm.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-127) · [LMX adapter: db.lm2:265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-265)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_7f2bb196cb2228e3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\dbm_firstkey`](../../docs/core_catalog/bindings/db.lm2#L288)

  Retrieve the first record key from a dbm

  **Call shape [`apr_dbm_firstkey`](../../docs/core_catalog/bindings/db.lm2#L288):**

  ```lm2
  db\apr_util\dbm_firstkey(input_dbm input_pkey)
  ```

  **C implementation:** [apr_dbm.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-242)

  Source: [apr_dbm.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-153) · [LMX adapter: db.lm2:280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-280) · [apr_dbm.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-158) · [LMX adapter: db.lm2:280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-280)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_512008832dec1efe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\dbm_get_usednames`](../../docs/core_catalog/bindings/db.lm2#L638)

  If the specified file/path were passed to apr_dbm_open(), return the actual file/path names which would be (created and) used. At most, two files may be used; used2 may be NULL if only one file is used. The dbm file(s) don't need to exist. This function only manipulates the pathnames.

  **Call shape [`apr_dbm_get_usednames`](../../docs/core_catalog/bindings/db.lm2#L638):**

  ```lm2
  db\apr_util\dbm_get_usednames(input_pool input_pathname input_used1 input_used2)
  ```

  **C implementation:** [apr_dbm.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-288)

  Source: [apr_dbm.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-205) · [LMX adapter: db.lm2:624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-624) · [apr_dbm.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-217) · [LMX adapter: db.lm2:624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-624)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_d05e60315cfecc43).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\dbm_get_usednames_ex`](../../docs/core_catalog/bindings/db.lm2#L619)

  If the specified file/path were passed to apr_dbm_open(), return the actual file/path names which would be (created and) used. At most, two files may be used; used2 may be NULL if only one file is used. The dbm file(s) don't need to exist. This function only manipulates the pathnames.

  **Result:** An error if the specified type is invalid.

  **Call shape [`apr_dbm_get_usednames_ex`](../../docs/core_catalog/bindings/db.lm2#L619):**

  ```lm2
  db\apr_util\dbm_get_usednames_ex(input_pool input_type input_pathname input_used1 input_used2)
  ```

  **C implementation:** [apr_dbm.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-272)

  Source: [apr_dbm.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-185) · [LMX adapter: db.lm2:601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-601) · [apr_dbm.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-199) · [LMX adapter: db.lm2:601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-601)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_97f5c7a50d6273a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\dbm_geterror`](../../docs/core_catalog/bindings/db.lm2#L313)

  Report more information when an apr_dbm function fails.

  **Result:** The errbuf parameter, for convenience.

  **Call shape [`apr_dbm_geterror`](../../docs/core_catalog/bindings/db.lm2#L313):**

  ```lm2
  db\apr_util\dbm_geterror(input_dbm input_errcode input_errbuf input_errbufsize)
  ```

  **C implementation:** [apr_dbm.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-257)

  Source: [apr_dbm.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-174) · [LMX adapter: db.lm2:300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-300) · [apr_dbm.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-183) · [LMX adapter: db.lm2:300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-300)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_0f108be064c1a753).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\dbm_nextkey`](../../docs/core_catalog/bindings/db.lm2#L295)

  Retrieve the next record key from a dbm

  **Call shape [`apr_dbm_nextkey`](../../docs/core_catalog/bindings/db.lm2#L295):**

  ```lm2
  db\apr_util\dbm_nextkey(input_dbm input_pkey)
  ```

  **C implementation:** [apr_dbm.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-247)

  Source: [apr_dbm.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-160) · [LMX adapter: db.lm2:280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-280) · [apr_dbm.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-165) · [LMX adapter: db.lm2:280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-280)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_0e2e91b990ac8996).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_add_multget_key`](../../docs/core_catalog/bindings/db.lm2#L652)

  Add a key to a hash for a multiget query if the hash (*value) is NULL it will be created

  **Call shape [`apr_memcache_add_multget_key`](../../docs/core_catalog/bindings/db.lm2#L652):**

  ```lm2
  db\apr_util\memcache_add_multget_key(input_data_pool input_key input_values)
  ```

  **C implementation:** [apr_memcache.c:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-1147)

  Source: [apr_memcache.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-255) · [LMX adapter: db.lm2:643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-643) · [apr_memcache.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-263) · [LMX adapter: db.lm2:643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-643)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_dc65b67bace5e8c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_find_server`](../../docs/core_catalog/bindings/db.lm2#L406)

  Finds a Server object based on a hostname/port pair

  **Result:** Server with matching Hostname and Port, or NULL if none was found.

  **Call shape [`apr_memcache_find_server`](../../docs/core_catalog/bindings/db.lm2#L406):**

  ```lm2
  db\apr_util\memcache_find_server(input_mc input_host input_port)
  ```

  **C implementation:** [apr_memcache.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-210)

  Source: [apr_memcache.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-176) · [LMX adapter: db.lm2:395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-395) · [apr_memcache.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-183) · [LMX adapter: db.lm2:395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-395)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_456f4df0fd1e0324).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_find_server_hash`](../../docs/core_catalog/bindings/db.lm2#L357)

  Picks a server based on a hash

  **Result:** server that controls specified hash

  **Call shape [`apr_memcache_find_server_hash`](../../docs/core_catalog/bindings/db.lm2#L357):**

  ```lm2
  db\apr_util\memcache_find_server_hash(input_mc input_hash)
  ```

  <a id="worked-capi_2b6d3fc64f9f5bce"></a>
  **LMX example · `apr_memcache_find_server_hash`**

  Save the address returned by `memcache_find_server_hash` and check it before accessing the data.

  ```lm2
  @db\apr_util\apr_memcache_server_t: address := db\apr_util\memcache_find_server_hash(mc hash)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  see: apr_memcache_hash

  </details>

  **C implementation:** [apr_memcache.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-149)

  Source: [apr_memcache.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-147) · [LMX adapter: db.lm2:348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-348) · [apr_memcache.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-154) · [LMX adapter: db.lm2:348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-348)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_2b6d3fc64f9f5bce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_find_server_hash_default`](../../docs/core_catalog/bindings/db.lm2#L209)

  server selection compatible with the standard Perl Client.

  **Call shape [`apr_memcache_find_server_hash_default`](../../docs/core_catalog/bindings/db.lm2#L209):**

  ```lm2
  db\apr_util\memcache_find_server_hash_default(input_baton input_mc input_hash)
  ```

  **C implementation:** [apr_memcache.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-160)

  Source: [apr_memcache.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-157) · [LMX adapter: db.lm2:198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-198) · [apr_memcache.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-160) · [LMX adapter: db.lm2:198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-198)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_9d170f44d549ae52).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_getp`](../../docs/core_catalog/bindings/db.lm2#L536)

  Gets a value from the server, allocating the value out of p

  **Call shape [`apr_memcache_getp`](../../docs/core_catalog/bindings/db.lm2#L536):**

  ```lm2
  db\apr_util\memcache_getp(input_mc input_p input_key input_baton input_len input_flags)
  ```

  **C implementation:** [apr_memcache.c:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-757)

  Source: [apr_memcache.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-237) · [LMX adapter: db.lm2:520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-520) · [apr_memcache.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-247) · [LMX adapter: db.lm2:520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-520)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_7faa0608d08e93a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_multgetp`](../../docs/core_catalog/bindings/db.lm2#L554)

  Gets multiple values from the server, allocating the values out of p

  **Call shape [`apr_memcache_multgetp`](../../docs/core_catalog/bindings/db.lm2#L554):**

  ```lm2
  db\apr_util\memcache_multgetp(input_mc input_temp_pool input_data_pool input_values)
  ```

  **C implementation:** [apr_memcache.c:1206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-1206)

  Source: [apr_memcache.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-267) · [LMX adapter: db.lm2:541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-541) · [apr_memcache.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-277) · [LMX adapter: db.lm2:541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-541)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_b2fee75698c739e2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sdbm_fetch`](../../docs/core_catalog/bindings/db.lm2#L736)

  Fetch an sdbm record value by key

  **Call shape [`apr_sdbm_fetch`](../../docs/core_catalog/bindings/db.lm2#L736):**

  ```lm2
  db\apr_util\sdbm_fetch(input_db input_value input_key)
  ```

  **C implementation:** [sdbm.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=en#line-186)

  Source: [apr_sdbm.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-119) · [LMX adapter: db.lm2:726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-726) · [apr_sdbm.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-125) · [LMX adapter: db.lm2:726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-726)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_03c75b7017e169b0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sdbm_firstkey`](../../docs/core_catalog/bindings/db.lm2#L714)

  Retrieve the first record key from a dbm The keys returned are not ordered. To traverse the list of keys for an sdbm opened with APR_SHARELOCK, the caller must use apr_sdbm_lock prior to retrieving the first record, and hold the lock until after the last call to apr_sdbm_nextkey.

  **Call shape [`apr_sdbm_firstkey`](../../docs/core_catalog/bindings/db.lm2#L714):**

  ```lm2
  db\apr_util\sdbm_firstkey(input_db input_key)
  ```

  **C implementation:** [sdbm.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=en#line-405)

  Source: [apr_sdbm.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-152) · [LMX adapter: db.lm2:704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-704) · [apr_sdbm.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-161) · [LMX adapter: db.lm2:704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-704)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_95d188689366ea65).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sdbm_nextkey`](../../docs/core_catalog/bindings/db.lm2#L721)

  Retrieve the next record key from an sdbm

  **Call shape [`apr_sdbm_nextkey`](../../docs/core_catalog/bindings/db.lm2#L721):**

  ```lm2
  db\apr_util\sdbm_nextkey(input_db input_key)
  ```

  **C implementation:** [sdbm.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=en#line-427)

  Source: [apr_sdbm.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-163) · [LMX adapter: db.lm2:704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-704) · [apr_sdbm.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-168) · [LMX adapter: db.lm2:704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-704)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_9d0f48b2143b074c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

<a id="purpose-write"></a>
## Writing and deletion

Writing associates a key with a value; deletion removes that association. Local DBM stores and network memcache use their own handles and result codes.

| Arguments | Meaning and use |
| --- | --- |
| `mc`, `dbm`, `db` | A DBM/SDBM handle or a memcache client/server, obtained by opening the store or creating the client. |
| `key`, `data_size` | The key selects a record; its value is supplied or returned separately. A DBM datum contains an address and length; memcache uses a separate data size. |
| `baton` | A pool determines allocated-object lifetime; baton/cntxt passes user state to callbacks. |
| `timeout`, `flags` | Store name/type, open mode and permissions. In memcache, timeout/ttl controls item expiry or connection lifetime according to the operation. |

- [`db\dbm_delete`](../../docs/core_catalog/bindings/db.lm2#L233)

  Delete a dbm record value by key It is not an error to delete a non-existent record.

  **Call shape [`apr_dbm_delete`](../../docs/core_catalog/bindings/db.lm2#L233):**

  ```lm2
  db\apr_util\dbm_delete(input_dbm input_key)
  ```

  <a id="worked-capi_24b7bb54c796a78b"></a>
  **LMX example · `apr_dbm_delete`**

  Call `dbm_delete` once and compare the status with the one expected for this case.

  ```lm2
  db\apr_util\apr_status_t: observed := db\apr_util\dbm_delete(dbm key)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [apr_dbm.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-232)

  Source: [apr_dbm.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-138) · [LMX adapter: db.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-225) · [apr_dbm.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-144) · [LMX adapter: db.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-225)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_24b7bb54c796a78b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_delete`](../../docs/core_catalog/bindings/db.lm2#L421)

  Deletes a key from a server

  **Call shape [`apr_memcache_delete`](../../docs/core_catalog/bindings/db.lm2#L421):**

  ```lm2
  db\apr_util\memcache_delete(input_mc input_key input_timeout)
  ```

  **C implementation:** [apr_memcache.c:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-889)

  Source: [apr_memcache.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-333) · [LMX adapter: db.lm2:411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-411) · [apr_memcache.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-339) · [LMX adapter: db.lm2:411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-411)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_7da03f3e2e1c21e3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_set`](../../docs/core_catalog/bindings/db.lm2#L483)

  Sets a value by key on the server

  **Call shape [`apr_memcache_set`](../../docs/core_catalog/bindings/db.lm2#L483):**

  ```lm2
  db\apr_util\memcache_set(input_mc input_key input_baton input_data_size input_timeout input_flags)
  ```

  **C implementation:** [apr_memcache.c:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-691)

  Source: [apr_memcache.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-282) · [LMX adapter: db.lm2:443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-443) · [apr_memcache.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-291) · [LMX adapter: db.lm2:443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-443)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_7c4ba6470f4f3f72).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sdbm_delete`](../../docs/core_catalog/bindings/db.lm2#L683)

  Delete an sdbm record value by key It is not an error to delete a non-existent record.

  **Call shape [`apr_sdbm_delete`](../../docs/core_catalog/bindings/db.lm2#L683):**

  ```lm2
  db\apr_util\sdbm_delete(input_db input_key)
  ```

  **C implementation:** [sdbm.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=en#line-218)

  Source: [apr_sdbm.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-143) · [LMX adapter: db.lm2:675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-675) · [apr_sdbm.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-149) · [LMX adapter: db.lm2:675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-675)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_51e17f8493138e3d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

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

- [`db\dbm_close`](../../docs/core_catalog/bindings/db.lm2#L818)

  Close a dbm file previously opened by apr_dbm_open

  **Call shape [`apr_dbm_close`](../../docs/core_catalog/bindings/db.lm2#L818):**

  ```lm2
  db\apr_util\dbm_close(input_dbm)
  ```

  **C implementation:** [apr_dbm.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-215)

  Source: [apr_dbm.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-115) · [LMX adapter: db.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-813) · [apr_dbm.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-119) · [LMX adapter: db.lm2:813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-813)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_7026fee57f8e0ae9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\dbm_exists`](../../docs/core_catalog/bindings/db.lm2#L245)

  Search for a key within the dbm

  **Call shape [`apr_dbm_exists`](../../docs/core_catalog/bindings/db.lm2#L245):**

  ```lm2
  db\apr_util\dbm_exists(input_dbm input_key)
  ```

  **C implementation:** [apr_dbm.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-237)

  Source: [apr_dbm.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-146) · [LMX adapter: db.lm2:237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-237) · [apr_dbm.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-151) · [LMX adapter: db.lm2:237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-237)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_edb335f19c671368).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\dbm_freedatum`](../../docs/core_catalog/bindings/db.lm2#L221)

  Proactively toss any memory associated with the apr_datum_t.

  **Call shape [`apr_dbm_freedatum`](../../docs/core_catalog/bindings/db.lm2#L221):**

  ```lm2
  db\apr_util\dbm_freedatum(input_dbm input_data)
  ```

  **C implementation:** [apr_dbm.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-252)

  Source: [apr_dbm.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-167) · [LMX adapter: db.lm2:214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-214) · [apr_dbm.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-172) · [LMX adapter: db.lm2:214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-214)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_606fbf4113556aaa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\dbm_open`](../../docs/core_catalog/bindings/db.lm2#L758)

  Open a dbm file by file name The dbm name may not be a true file name, as many dbm packages append suffixes for seperate data and index files.

  **Call shape [`apr_dbm_open`](../../docs/core_catalog/bindings/db.lm2#L758):**

  ```lm2
  db\apr_util\dbm_open(input_dbm input_name input_mode input_perm input_cntxt)
  ```

  **C implementation:** [apr_dbm.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-208)

  Source: [apr_dbm.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-95) · [LMX adapter: db.lm2:741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-741) · [apr_dbm.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-111) · [LMX adapter: db.lm2:741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-741)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_fdf570a0e1102c99).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\dbm_open_ex`](../../docs/core_catalog/bindings/db.lm2#L785)

  Open a dbm file by file name and type of DBM The dbm name may not be a true file name, as many dbm packages append suffixes for seperate data and index files. In apr-util 0.9 and 1.x, the type arg was case insensitive. This was highly inefficient, and as of 2.x the dbm name must be provided in the correct case (lower case for all bundled providers)

  **Call shape [`apr_dbm_open_ex`](../../docs/core_catalog/bindings/db.lm2#L785):**

  ```lm2
  db\apr_util\dbm_open_ex(input_dbm input_type input_name input_mode input_perm input_cntxt)
  ```

  **C implementation:** [apr_dbm.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-193)

  Source: [apr_dbm.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-61) · [LMX adapter: db.lm2:763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-763) · [apr_dbm.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-89) · [LMX adapter: db.lm2:763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-763)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_44e6098ad66969fb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\dbm_store`](../../docs/core_catalog/bindings/db.lm2#L260)

  Store a dbm record value by key

  **Call shape [`apr_dbm_store`](../../docs/core_catalog/bindings/db.lm2#L260):**

  ```lm2
  db\apr_util\dbm_store(input_dbm input_key input_value)
  ```

  **C implementation:** [apr_dbm.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-226)

  Source: [apr_dbm.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-129) · [LMX adapter: db.lm2:250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-250) · [apr_dbm.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-135) · [LMX adapter: db.lm2:250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-250)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_759a2985990f25c3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_add`](../../docs/core_catalog/bindings/db.lm2#L460)

  Adds value by key on the server

  **Result:** APR_SUCCESS if the key was added, APR_EEXIST if the key
  already exists on the server.

  **Call shape [`apr_memcache_add`](../../docs/core_catalog/bindings/db.lm2#L460):**

  ```lm2
  db\apr_util\memcache_add(input_mc input_key input_baton input_data_size input_timeout input_flags)
  ```

  **C implementation:** [apr_memcache.c:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-706)

  Source: [apr_memcache.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-298) · [LMX adapter: db.lm2:443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-443) · [apr_memcache.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-309) · [LMX adapter: db.lm2:443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-443)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_95b2ceac299340d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_add_server`](../../docs/core_catalog/bindings/db.lm2#L515)

  Adds a server to a client object Adding servers is not thread safe, and should be done once at startup.

  **Call shape [`apr_memcache_add_server`](../../docs/core_catalog/bindings/db.lm2#L515):**

  ```lm2
  db\apr_util\memcache_add_server(input_mc input_server)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: Changing servers after startup may cause keys to go to
  different servers.

  </details>

  **C implementation:** [apr_memcache.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-132)

  Source: [apr_memcache.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-164) · [LMX adapter: db.lm2:507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-507) · [apr_memcache.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-172) · [LMX adapter: db.lm2:507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-507)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_92aa75cf9e6612c8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_create`](../../docs/core_catalog/bindings/db.lm2#L571)

  Creates a new memcached client object

  **Call shape [`apr_memcache_create`](../../docs/core_catalog/bindings/db.lm2#L571):**

  ```lm2
  db\apr_util\memcache_create(input_p input_max_servers input_flags input_mc)
  ```

  **C implementation:** [apr_memcache.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-448)

  Source: [apr_memcache.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-225) · [LMX adapter: db.lm2:559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-559) · [apr_memcache.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-232) · [LMX adapter: db.lm2:559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-559)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_64982c7826ce7213).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_decr`](../../docs/core_catalog/bindings/db.lm2#L374)

  Decrements a value

  **Call shape [`apr_memcache_decr`](../../docs/core_catalog/bindings/db.lm2#L374):**

  ```lm2
  db\apr_util\memcache_decr(input_mc input_key input_n input_new_value)
  ```

  **C implementation:** [apr_memcache.c:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-1043)

  Source: [apr_memcache.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-355) · [LMX adapter: db.lm2:362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-362) · [apr_memcache.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-362) · [LMX adapter: db.lm2:362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-362)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_603189dd797aa704).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_disable_server`](../../docs/core_catalog/bindings/db.lm2#L496)

  Disable a Server

  **Call shape [`apr_memcache_disable_server`](../../docs/core_catalog/bindings/db.lm2#L496):**

  ```lm2
  db\apr_util\memcache_disable_server(input_mc input_ms)
  ```

  **C implementation:** [apr_memcache.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-283)

  Source: [apr_memcache.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-196) · [LMX adapter: db.lm2:488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-488) · [apr_memcache.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-201) · [LMX adapter: db.lm2:488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-488)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_77abd9a50fb77688).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_enable_server`](../../docs/core_catalog/bindings/db.lm2#L503)

  Enables a Server for use again

  **Call shape [`apr_memcache_enable_server`](../../docs/core_catalog/bindings/db.lm2#L503):**

  ```lm2
  db\apr_util\memcache_enable_server(input_mc input_ms)
  ```

  **C implementation:** [apr_memcache.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-271)

  Source: [apr_memcache.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-187) · [LMX adapter: db.lm2:488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-488) · [apr_memcache.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-192) · [LMX adapter: db.lm2:488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-488)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_29c17075638c577f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_hash`](../../docs/core_catalog/bindings/db.lm2#L438)

  Creates a crc32 hash used to split keys between servers The crc32 hash is not compatible with old memcached clients.

  **Result:** crc32 hash of data

  **Call shape [`apr_memcache_hash`](../../docs/core_catalog/bindings/db.lm2#L438):**

  ```lm2
  db\apr_util\memcache_hash(input_mc input_data input_data_len)
  ```

  <a id="worked-capi_8c3eacb21d55add6"></a>
  **LMX example · `apr_memcache_hash`**

  Collect the inputs of `memcache_hash` in one method description.

  ```lm2
  ReadMemcacheHash:
      @db\apr_util\apr_memcache_t: mc
      const: @char: data
      const: db\apr_util\apr_size_t: data_len
      return: db\apr_util\apr_uint32_t
      run:
          return: db\apr_util\memcache_hash(mc data data_len)
  ```

  Calling `run` yields a `apr_uint32_t` value that another method of the same input type can receive.

  **C implementation:** [apr_memcache.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-566)

  Source: [apr_memcache.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-121) · [LMX adapter: db.lm2:426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-426) · [apr_memcache.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-129) · [LMX adapter: db.lm2:426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-426)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_8c3eacb21d55add6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_hash_crc32`](../../docs/core_catalog/bindings/db.lm2#L184)

  Pure CRC32 Hash. Used by some clients.

  **Call shape [`apr_memcache_hash_crc32`](../../docs/core_catalog/bindings/db.lm2#L184):**

  ```lm2
  db\apr_util\memcache_hash_crc32(input_baton input_data input_data_len)
  ```

  **C implementation:** [apr_memcache.c:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-542)

  Source: [apr_memcache.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-133) · [LMX adapter: db.lm2:173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-173) · [apr_memcache.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-136) · [LMX adapter: db.lm2:173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-173)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_794037e333283ba7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_hash_default`](../../docs/core_catalog/bindings/db.lm2#L193)

  hash compatible with the standard Perl Client.

  **Call shape [`apr_memcache_hash_default`](../../docs/core_catalog/bindings/db.lm2#L193):**

  ```lm2
  db\apr_util\memcache_hash_default(input_baton input_data input_data_len)
  ```

  **C implementation:** [apr_memcache.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-556)

  Source: [apr_memcache.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-140) · [LMX adapter: db.lm2:173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-173) · [apr_memcache.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-143) · [LMX adapter: db.lm2:173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-173)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_f9653edc442fba7e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_incr`](../../docs/core_catalog/bindings/db.lm2#L390)

  Increments a value

  **Call shape [`apr_memcache_incr`](../../docs/core_catalog/bindings/db.lm2#L390):**

  ```lm2
  db\apr_util\memcache_incr(input_mc input_key input_n input_nv)
  ```

  **C implementation:** [apr_memcache.c:1028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-1028)

  Source: [apr_memcache.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-343) · [LMX adapter: db.lm2:378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-378) · [apr_memcache.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-350) · [LMX adapter: db.lm2:378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-378)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_85cb906e34078fa8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_replace`](../../docs/core_catalog/bindings/db.lm2#L472)

  Replaces value by key on the server

  **Result:** APR_SUCCESS if the key was added, APR_EEXIST if the key
  did not exist on the server.

  **Call shape [`apr_memcache_replace`](../../docs/core_catalog/bindings/db.lm2#L472):**

  ```lm2
  db\apr_util\memcache_replace(input_mc input_key input_baton input_data_size input_timeout input_flags)
  ```

  **C implementation:** [apr_memcache.c:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-721)

  Source: [apr_memcache.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-316) · [LMX adapter: db.lm2:443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-443) · [apr_memcache.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-327) · [LMX adapter: db.lm2:443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-443)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_72ee629275c2064b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_server_create`](../../docs/core_catalog/bindings/db.lm2#L596)

  Creates a new Server Object min, smax, and max are only used when APR_HAS_THREADS

  **Call shape [`apr_memcache_server_create`](../../docs/core_catalog/bindings/db.lm2#L596):**

  ```lm2
  db\apr_util\memcache_server_create(input_p input_host input_port input_min input_smax input_max input_ttl input_ns)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: apr_reslist_create

  </details>

  **C implementation:** [apr_memcache.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-399)

  Source: [apr_memcache.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-204) · [LMX adapter: db.lm2:576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-576) · [apr_memcache.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-217) · [LMX adapter: db.lm2:576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-576)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_6b395613eb883ed7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_stats`](../../docs/core_catalog/bindings/db.lm2#L328)

  Query a server for statistics

  **Call shape [`apr_memcache_stats`](../../docs/core_catalog/bindings/db.lm2#L328):**

  ```lm2
  db\apr_util\memcache_stats(input_ms input_p input_stats)
  ```

  **C implementation:** [apr_memcache.c:1687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-1687)

  Source: [apr_memcache.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-427) · [LMX adapter: db.lm2:318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-318) · [apr_memcache.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-433) · [LMX adapter: db.lm2:318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-318)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_8980fbd56ecd6fa2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_version`](../../docs/core_catalog/bindings/db.lm2#L343)

  Query a server's version

  **Call shape [`apr_memcache_version`](../../docs/core_catalog/bindings/db.lm2#L343):**

  ```lm2
  db\apr_util\memcache_version(input_ms input_p input_baton)
  ```

  **C implementation:** [apr_memcache.c:1059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-1059)

  Source: [apr_memcache.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-367) · [LMX adapter: db.lm2:333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-333) · [apr_memcache.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-374) · [LMX adapter: db.lm2:333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-333)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_04c4c2555bbefdf2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sdbm_close`](../../docs/core_catalog/bindings/db.lm2#L829)

  Close an sdbm file previously opened by apr_sdbm_open

  **Call shape [`apr_sdbm_close`](../../docs/core_catalog/bindings/db.lm2#L829):**

  ```lm2
  db\apr_util\sdbm_close(input_db)
  ```

  **C implementation:** [sdbm.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=en#line-181)

  Source: [apr_sdbm.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-90) · [LMX adapter: db.lm2:823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-823) · [apr_sdbm.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-94) · [LMX adapter: db.lm2:823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-823)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_b3631c9a235488a1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sdbm_lock`](../../docs/core_catalog/bindings/db.lm2#L699)

  Lock an sdbm database for concurency of multiple operations Calls to apr_sdbm_lock may be nested. All apr_sdbm functions perform implicit locking. Since an APR_FLOCK_SHARED lock cannot be portably promoted to an APR_FLOCK_EXCLUSIVE lock, apr_sdbm_store and apr_sdbm_delete calls will fail if an APR_FLOCK_SHARED lock is held. The apr_sdbm_lock call requires the database to be opened with the APR_SHARELOCK mode value.

  **Call shape [`apr_sdbm_lock`](../../docs/core_catalog/bindings/db.lm2#L699):**

  ```lm2
  db\apr_util\sdbm_lock(input_db input_type)
  ```

  **C implementation:** [sdbm_lock.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm_lock.c&lang=en#line-25)

  Source: [apr_sdbm.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-96) · [LMX adapter: db.lm2:688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-688) · [apr_sdbm.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-111) · [LMX adapter: db.lm2:688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-688)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_1a689573b3ef2860).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sdbm_open`](../../docs/core_catalog/bindings/db.lm2#L808)

  Open an sdbm database by file name The sdbm name is not a true file name, as sdbm appends suffixes for seperate data and index files.

  **Call shape [`apr_sdbm_open`](../../docs/core_catalog/bindings/db.lm2#L808):**

  ```lm2
  db\apr_util\sdbm_open(input_db input_name input_mode input_perms input_p)
  ```

  **C implementation:** [sdbm.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=en#line-171)

  Source: [apr_sdbm.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-68) · [LMX adapter: db.lm2:790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-790) · [apr_sdbm.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-86) · [LMX adapter: db.lm2:790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-790)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_6bb49cc1a685f934).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sdbm_rdonly`](../../docs/core_catalog/bindings/db.lm2#L845)

  Returns true if the sdbm database opened for read-only access

  **Call shape [`apr_sdbm_rdonly`](../../docs/core_catalog/bindings/db.lm2#L845):**

  ```lm2
  db\apr_util\sdbm_rdonly(input_db)
  ```

  **C implementation:** [sdbm.c:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=en#line-577)

  Source: [apr_sdbm.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-170) · [LMX adapter: db.lm2:839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-839) · [apr_sdbm.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-174) · [LMX adapter: db.lm2:839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-839)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_abf2b51056f12322).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sdbm_store`](../../docs/core_catalog/bindings/db.lm2#L670)

  Store an sdbm record value by key

  **Call shape [`apr_sdbm_store`](../../docs/core_catalog/bindings/db.lm2#L670):**

  ```lm2
  db\apr_util\sdbm_store(input_db input_key input_value input_opt)
  ```

  **C implementation:** [sdbm.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=en#line-244)

  Source: [apr_sdbm.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-129) · [LMX adapter: db.lm2:657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-657) · [apr_sdbm.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-140) · [LMX adapter: db.lm2:657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-657)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_eef53e8a725c1929).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sdbm_unlock`](../../docs/core_catalog/bindings/db.lm2#L835)

  Release an sdbm lock previously aquired by apr_sdbm_lock

  **Call shape [`apr_sdbm_unlock`](../../docs/core_catalog/bindings/db.lm2#L835):**

  ```lm2
  db\apr_util\sdbm_unlock(input_db)
  ```

  **C implementation:** [sdbm_lock.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm_lock.c&lang=en#line-71)

  Source: [apr_sdbm.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-113) · [LMX adapter: db.lm2:823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-823) · [apr_sdbm.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-117) · [LMX adapter: db.lm2:823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-823)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_a72d9ada74410c64).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

[All operator groups](../operators.en.md)
