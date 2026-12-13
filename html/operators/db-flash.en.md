# Flash databases

Flash databases — the FlashDB library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\flash`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| FlashDB | [Help](../../docs/core_catalog/bindings/storage_extra_flashdb.help.lm2) · [Example](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#example) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L15612) | Embedded key/value and time-series storage with CRC protection for persisted records. |

## Contents

- [Record lookup and reading](#purpose-read)
- [Writing and deletion](#purpose-write)
- [Storage opening and options](#purpose-storage)

<a id="purpose-read"></a>
## Record lookup and reading

FlashDB supports key lookup and iteration over timestamped records. Blob reads take an explicit buffer and report the actual amount of data read.

| Arguments | Meaning and use |
| --- | --- |
| `db`, `key`, `itr`, `blob`, `kv` | A FlashDB database, key or current iterator record. A blob describes variable-length data and its available buffer. |
| `cb`, `cb_arg`, `from`, `to` | Iteration, locking and time callbacks with user data. from/to select a timestamp range, status is the log-record state, and cmd/arg carries a control request. |

- [`db\flash\fdb_blob_read`](../../docs/core_catalog/bindings/db.lm2#L15838)

  Read the blob object in database.

  **Result:** read length

  **Call shape [`fdb_blob_read`](../../docs/core_catalog/bindings/db.lm2#L15838):**

  ```lm2
  db\flash\flashdb\fdb_blob_read(input_db input_blob)
  ```

  **C implementation:** [fdb_utils.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_utils.c&lang=en#line-237)

  Source: [fdb_utils.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_utils.c&lang=en#line-229) · [flashdb.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-46) · [LMX adapter: db.lm2:15829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15829)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_3d736e02188a006b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:46 (flashdb: fdb_blob_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-46) · [LMX adapter: db.lm2:15829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15829)

- [`db\flash\fdb_kv_get`](../../docs/core_catalog/bindings/db.lm2#L15893)

  Get an KV value by key name.

  **Result:** value

  **Call shape [`fdb_kv_get`](../../docs/core_catalog/bindings/db.lm2#L15893):**

  ```lm2
  db\flash\flashdb\fdb_kv_get(input_db input_key)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: this function is NOT supported reentrant
  note: this function is DEPRECATED

  </details>

  **C implementation:** [fdb_kvdb.c:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-792)

  Source: [fdb_kvdb.c:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-781) · [flashdb.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-50) · [LMX adapter: db.lm2:15884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15884)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_3fc2f12d82f1df10).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:50 (flashdb: fdb_kv_get)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-50) · [LMX adapter: db.lm2:15884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15884)

- [`db\flash\fdb_kv_get_blob`](../../docs/core_catalog/bindings/db.lm2#L15960)

  Get a blob KV value by key name.

  **Result:** the actually get size on successful

  **Call shape [`fdb_kv_get_blob`](../../docs/core_catalog/bindings/db.lm2#L15960):**

  ```lm2
  db\flash\flashdb\fdb_kv_get_blob(input_db input_key input_blob)
  ```

  **C implementation:** [fdb_kvdb.c:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-761)

  Source: [fdb_kvdb.c:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-752) · [flashdb.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-52) · [LMX adapter: db.lm2:15949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15949)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_1b5fc2e51410825f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:52 (flashdb: fdb_kv_get_blob)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-52) · [LMX adapter: db.lm2:15949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15949)

- [`db\flash\fdb_kv_get_obj`](../../docs/core_catalog/bindings/db.lm2#L15976)

  Get a KV object by key name

  **Result:** KV object when is not NULL

  **Call shape [`fdb_kv_get_obj`](../../docs/core_catalog/bindings/db.lm2#L15976):**

  ```lm2
  db\flash\flashdb\fdb_kv_get_obj(input_db input_key input_kv)
  ```

  **C implementation:** [fdb_kvdb.c:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-715)

  Source: [fdb_kvdb.c:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-706) · [flashdb.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-54) · [LMX adapter: db.lm2:15965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15965)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_35b1e5bc84f6024a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:54 (flashdb: fdb_kv_get_obj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-54) · [LMX adapter: db.lm2:15965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15965)

- [`db\flash\fdb_kv_iterate`](../../docs/core_catalog/bindings/db.lm2#L16003)

  The KV database iterator.

  **Result:** false if iteration is ended, true if iteration is not ended.

  **Call shape [`fdb_kv_iterate`](../../docs/core_catalog/bindings/db.lm2#L16003):**

  ```lm2
  db\flash\flashdb\fdb_kv_iterate(input_db input_itr)
  ```

  <a id="worked-capi_2ad149b4b16779bc"></a>
  **LMX example · `fdb_kv_iterate`**

  Walk the database using an initialized iterator. Count one entry for every successful step.

  ```lm2
  size_t: count := 0
  while: db\flash\flashdb\fdb_kv_iterate(store iterator)
      count += 1
  ```

  The function returns false once there are no more entries. For an empty database the count stays at zero.

  **C implementation:** [fdb_kvdb.c:1946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1946)

  Source: [fdb_kvdb.c:1938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1938) · [flashdb.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-59) · [LMX adapter: db.lm2:15994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15994)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_2ad149b4b16779bc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:59 (flashdb: fdb_kv_iterate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-59) · [LMX adapter: db.lm2:15994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15994)

- [`db\flash\fdb_kv_iterator_init`](../../docs/core_catalog/bindings/db.lm2#L15990)

  The KV database initialization.

  **Result:** pointer to the iterator initialized.

  **Call shape [`fdb_kv_iterator_init`](../../docs/core_catalog/bindings/db.lm2#L15990):**

  ```lm2
  db\flash\flashdb\fdb_kv_iterator_init(input_db input_itr)
  ```

  **C implementation:** [fdb_kvdb.c:1924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1924)

  Source: [fdb_kvdb.c:1916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1916) · [flashdb.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-58) · [LMX adapter: db.lm2:15981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15981)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_815edbea5ceb9f87).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:58 (flashdb: fdb_kv_iterator_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-58) · [LMX adapter: db.lm2:15981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15981)

- [`db\flash\fdb_tsl_iter`](../../docs/core_catalog/bindings/db.lm2#L16120)

  The TSDB iterator for each TSL.

  **Call shape [`fdb_tsl_iter`](../../docs/core_catalog/bindings/db.lm2#L16120):**

  ```lm2
  db\flash\flashdb\fdb_tsl_iter(input_db input_cb input_cb_arg)
  ```

  **C implementation:** [fdb_tsdb.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-556)

  Source: [fdb_tsdb.c:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-549) · [flashdb.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-64) · [LMX adapter: db.lm2:16111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16111)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_6895792beda91572).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:64 (flashdb: fdb_tsl_iter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-64) · [LMX adapter: db.lm2:16111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16111)

- [`db\flash\fdb_tsl_iter_by_time`](../../docs/core_catalog/bindings/db.lm2#L16089)

  The TSDB iterator for each TSL by timestamp.

  **Call shape [`fdb_tsl_iter_by_time`](../../docs/core_catalog/bindings/db.lm2#L16089):**

  ```lm2
  db\flash\flashdb\fdb_tsl_iter_by_time(input_db input_from input_to input_cb input_cb_arg)
  ```

  **C implementation:** [fdb_tsdb.c:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-691)

  Source: [fdb_tsdb.c:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-682) · [flashdb.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-66) · [LMX adapter: db.lm2:16075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16075)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_7079b27bf2efbd99).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:66 (flashdb: fdb_tsl_iter_by_time)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-66) · [LMX adapter: db.lm2:16075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16075)

- [`db\flash\fdb_tsl_iter_reverse`](../../docs/core_catalog/bindings/db.lm2#L16128)

  The TSDB iterator for each TSL.

  **Call shape [`fdb_tsl_iter_reverse`](../../docs/core_catalog/bindings/db.lm2#L16128):**

  ```lm2
  db\flash\flashdb\fdb_tsl_iter_reverse(input_db input_cb input_cb_arg)
  ```

  **C implementation:** [fdb_tsdb.c:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-606)

  Source: [fdb_tsdb.c:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-599) · [flashdb.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-65) · [LMX adapter: db.lm2:16111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16111)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_6eb072a33ab15218).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:65 (flashdb: fdb_tsl_iter_reverse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-65) · [LMX adapter: db.lm2:16111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16111)

<a id="purpose-write"></a>
## Writing and deletion

Keys are updated with values or blobs. Log records have a separate status that can be changed after processing; application callbacks provide flash access.

| Arguments | Meaning and use |
| --- | --- |
| `db`, `key`, `tsl`, `blob` | A FlashDB database, key or current iterator record. A blob describes variable-length data and its available buffer. |
| `value` | A value and its buffer, initial key/value pairs or the store name/path. max_len bounds a TSDB record’s length. |
| `lock`, `unlock`, `status` | Iteration, locking and time callbacks with user data. from/to select a timestamp range, status is the log-record state, and cmd/arg carries a control request. |

- [`db\flash\fdb_kv_set`](../../docs/core_catalog/bindings/db.lm2#L15909)

  Key-Value API like a KV DB

  **Result:** result

  **Call shape [`fdb_kv_set`](../../docs/core_catalog/bindings/db.lm2#L15909):**

  ```lm2
  db\flash\flashdb\fdb_kv_set(input_db input_key input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set a string KV. If it value is NULL, delete it.
  If not find it in flash, then create it.

  </details>

  **C implementation:** [fdb_kvdb.c:1431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1431)

  Source: [fdb_kvdb.c:1421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1421) · [flashdb.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-48) · [LMX adapter: db.lm2:15898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15898)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_06c2c98d9b511577).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:49 (flashdb: fdb_kv_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-49) · [LMX adapter: db.lm2:15898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15898)

  <a id="scenario-more_data_flashdb_key"></a>
  **Keep a FlashDB setting across reopenings**

  Enable FlashDB’s file mode with four 4096-byte sectors. Store mode=auto and close the database so that reopening checks persisted data.

  ```lm3
  include: "../bindings/db.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/storage_extra_flashdb.lm2"

  FlashdbKey:
      return: int
      run:
          FlashdbNative\Database: database
          db\flash\flashdb\struct_fdb_default_kv: defaults
          Standard\memset(@database, 0, sizeof(database))
          Standard\memset(@defaults, 0, sizeof(defaults))
          uint32_t: sectorSize := 4096
          uint32_t: maximumSize := 16384
          native_bool: fileMode := true
          db\flash\fdb_kvdb_control(@database, FlashdbNative\FDB_KVDB_CTRL_SET_SEC_SIZE(), @sectorSize)
          db\flash\fdb_kvdb_control(@database, FlashdbNative\FDB_KVDB_CTRL_SET_MAX_SIZE(), @maximumSize)
          db\flash\fdb_kvdb_control(@database, FlashdbNative\FDB_KVDB_CTRL_SET_FILE_MODE(), @fileMode)
          Standard\assert(db\flash\fdb_kvdb_init(@database, "example", ".", @defaults, 0) = FlashdbNative\FDB_NO_ERR())
          Standard\assert(db\flash\fdb_kv_set(@database, "mode", "auto") = FlashdbNative\FDB_NO_ERR())
          Standard\assert(db\flash\fdb_kvdb_deinit(@database) = FlashdbNative\FDB_NO_ERR())
          Standard\memset(@database, 0, sizeof(database))
          db\flash\fdb_kvdb_control(@database, FlashdbNative\FDB_KVDB_CTRL_SET_SEC_SIZE(), @sectorSize)
          db\flash\fdb_kvdb_control(@database, FlashdbNative\FDB_KVDB_CTRL_SET_MAX_SIZE(), @maximumSize)
          db\flash\fdb_kvdb_control(@database, FlashdbNative\FDB_KVDB_CTRL_SET_FILE_MODE(), @fileMode)
          Standard\assert(db\flash\fdb_kvdb_init(@database, "example", ".", @defaults, 0) = FlashdbNative\FDB_NO_ERR())
          const: @char: value := db\flash\fdb_kv_get(@database, "mode")
          Standard\assert(value != 0 && Standard\strcmp(value, "auto") = 0)
          Standard\assert(db\flash\fdb_kvdb_check(@database) = FlashdbNative\FDB_NO_ERR() && db\flash\fdb_kvdb_deinit(@database) = FlashdbNative\FDB_NO_ERR())
          [32]char: path
          int: i := 0
          while: i < 4
              Standard\assert(FlashdbNative\storageFileName(path, length(path), i) > 0)
              Standard\remove(@path[0])
              i := i + 1
          Standard\puts("FlashDB after reopen: mode=auto")
          return: 0
  ```

  After reopening, mode is still auto and the database integrity check succeeds. The returned string belongs to the database; read it before closing and remove the example’s files.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_flashdb_key.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_flashdb_key.lm3&lang=en&ref=main#line-1)

- [`db\flash\fdb_kv_set_blob`](../../docs/core_catalog/bindings/db.lm2#L15945)

  Set a blob KV. If it blob value is NULL, delete it. If not find it in flash, then create it.

  **Result:** result

  **Call shape [`fdb_kv_set_blob`](../../docs/core_catalog/bindings/db.lm2#L15945):**

  ```lm2
  db\flash\flashdb\fdb_kv_set_blob(input_db input_key input_blob)
  ```

  **C implementation:** [fdb_kvdb.c:1401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1401)

  Source: [fdb_kvdb.c:1391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1391) · [flashdb.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-51) · [LMX adapter: db.lm2:15934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15934)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_70bb472b684b63b9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:51 (flashdb: fdb_kv_set_blob)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-51) · [LMX adapter: db.lm2:15934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15934)

- [`db\flash\fdb_kv_set_default`](../../docs/core_catalog/bindings/db.lm2#L15692)

  recovery all KV to default.

  **Result:** result

  **Call shape [`fdb_kv_set_default`](../../docs/core_catalog/bindings/db.lm2#L15692):**

  ```lm2
  db\flash\flashdb\fdb_kv_set_default(input_db)
  ```

  <a id="worked-capi_628fca2eb651acab"></a>
  **LMX example · `fdb_kv_set_default`**

  Restore the defaults in a test database after checking the settings. This operation replaces saved entries.

  ```lm2
  db\flash\flashdb\fdb_err_t: status := db\flash\flashdb\fdb_kv_set_default(testStore)
  int: restored := status = 0
  ```

  A zero status confirms that the defaults were restored. The next test can then rely on the initial settings.

  **C implementation:** [fdb_kvdb.c:1494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1494)

  Source: [fdb_kvdb.c:1488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1488) · [flashdb.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-56) · [LMX adapter: db.lm2:15685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15685)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_628fca2eb651acab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:56 (flashdb: fdb_kv_set_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-56) · [LMX adapter: db.lm2:15685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15685)

- [`db\flash\fdb_tsl_set_status`](../../docs/core_catalog/bindings/db.lm2#L16144)

  Set the TSL status.

  **Result:** result

  **Call shape [`fdb_tsl_set_status`](../../docs/core_catalog/bindings/db.lm2#L16144):**

  ```lm2
  db\flash\flashdb\fdb_tsl_set_status(input_db input_tsl input_status)
  ```

  **C implementation:** [fdb_tsdb.c:838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-838)

  Source: [fdb_tsdb.c:829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-829) · [flashdb.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-69) · [LMX adapter: db.lm2:16133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16133)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_42139e95233cfaf0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:69 (flashdb: fdb_tsl_set_status)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-69) · [LMX adapter: db.lm2:16133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16133)

- [`db\flash\lmx_fdb_set_callbacks`](../../docs/core_catalog/bindings/db.lm2#L15852)

  Set before initialization; use native typed fields, never void

  **Call shape [`lmx_fdb_set_callbacks`](../../docs/core_catalog/bindings/db.lm2#L15852):**

  ```lm2
  db\flash\flashdb\lmx_fdb_set_callbacks(input_db input_lock input_unlock)
  ```

  **Implementation in header:** [lmx_flashdb_callbacks.h:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fstorage_extra%2Fconfig%2Flmx_flashdb_callbacks.h&lang=en#line-7) · [LMX adapter: db.lm2:15843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15843)

  Source: [lmx_flashdb_callbacks.h:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fstorage_extra%2Fconfig%2Flmx_flashdb_callbacks.h&lang=en#line-6) · [LMX adapter: db.lm2:15843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15843) · [lmx_flashdb_callbacks.h:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fstorage_extra%2Fconfig%2Flmx_flashdb_callbacks.h&lang=en#line-7) · [LMX adapter: db.lm2:15843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15843)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_7623fd8e8d7d9abc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [Repository: flashdb](https://github.com/armink/FlashDB)

<a id="purpose-storage"></a>
## Storage opening and options

KVDB stores key–value pairs; TSDB stores timestamped records. Initialize each store with its settings and shut it down with the matching operation; CRC supports record integrity.

| Arguments | Meaning and use |
| --- | --- |
| `db`, `blob`, `key`, `kv`, `tsl` | A FlashDB database, key or current iterator record. A blob describes variable-length data and its available buffer. |
| `name`, `path`, `value_buf`, `buf_len`, `buf`, `size`, `default_kv`, `max_len` | A value and its buffer, initial key/value pairs or the store name/path. max_len bounds a TSDB record’s length. |
| `user_data`, `cmd`, `arg`, `get_time`, `status`, `from`, `to`, `timestamp` | Iteration, locking and time callbacks with user data. from/to select a timestamp range, status is the log-record state, and cmd/arg carries a control request. |

- [`db\flash\fdb_blob_make`](../../docs/core_catalog/bindings/db.lm2#L15824)

  blob API

  **Result:** new blob object

  **Call shape [`fdb_blob_make`](../../docs/core_catalog/bindings/db.lm2#L15824):**

  ```lm2
  db\flash\flashdb\fdb_blob_make(input_blob input_value_buf input_buf_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Make a blob object.

  </details>

  **C implementation:** [fdb_utils.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_utils.c&lang=en#line-221)

  Source: [fdb_utils.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_utils.c&lang=en#line-212) · [flashdb.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-44) · [LMX adapter: db.lm2:15813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15813)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_4a16a46d0f1341e9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:45 (flashdb: fdb_blob_make)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-45) · [LMX adapter: db.lm2:15813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15813)

- [`db\flash\fdb_calc_crc32`](../../docs/core_catalog/bindings/db.lm2#L16188)

  fdb_utils.c

  **Result:** calculated CRC32 value

  **Call shape [`fdb_calc_crc32`](../../docs/core_catalog/bindings/db.lm2#L16188):**

  ```lm2
  db\flash\flashdb\fdb_calc_crc32(input_crc input_buf input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Calculate the CRC32 value of a memory buffer.

  </details>

  **C implementation:** [fdb_utils.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_utils.c&lang=en#line-77)

  Source: [fdb_utils.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_utils.c&lang=en#line-68) · [flashdb.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-73) · [LMX adapter: db.lm2:16177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16177)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_53cb14645e095a52).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:74 (flashdb: fdb_calc_crc32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-74) · [LMX adapter: db.lm2:16177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16177)

- [`db\flash\fdb_kv_del`](../../docs/core_catalog/bindings/db.lm2#L15880)

  Delete an KV.

  **Result:** result

  **Call shape [`fdb_kv_del`](../../docs/core_catalog/bindings/db.lm2#L15880):**

  ```lm2
  db\flash\flashdb\fdb_kv_del(input_db input_key)
  ```

  **C implementation:** [fdb_kvdb.c:1337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1337)

  Source: [fdb_kvdb.c:1329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1329) · [flashdb.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-53) · [LMX adapter: db.lm2:15871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15871)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_98e496e51cb69bb3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:53 (flashdb: fdb_kv_del)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-53) · [LMX adapter: db.lm2:15871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15871)

- [`db\flash\fdb_kv_print`](../../docs/core_catalog/bindings/db.lm2#L15715)

  Print all KV.

  **Call shape [`fdb_kv_print`](../../docs/core_catalog/bindings/db.lm2#L15715):**

  ```lm2
  db\flash\flashdb\fdb_kv_print(input_db)
  ```

  **C implementation:** [fdb_kvdb.c:1553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1553)

  Source: [fdb_kvdb.c:1548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1548) · [flashdb.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-57) · [LMX adapter: db.lm2:15710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15710)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_d2bff7ccd8c25c97).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:57 (flashdb: fdb_kv_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-57) · [LMX adapter: db.lm2:15710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15710)

- [`db\flash\fdb_kv_to_blob`](../../docs/core_catalog/bindings/db.lm2#L15866)

  Convert the KV object to blob object

  **Result:** new blob object

  **Call shape [`fdb_kv_to_blob`](../../docs/core_catalog/bindings/db.lm2#L15866):**

  ```lm2
  db\flash\flashdb\fdb_kv_to_blob(input_kv input_blob)
  ```

  **C implementation:** [fdb_kvdb.c:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-743)

  Source: [fdb_kvdb.c:735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-735) · [flashdb.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-55) · [LMX adapter: db.lm2:15857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15857)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_c205c0f8b5997740).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:55 (flashdb: fdb_kv_to_blob)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-55) · [LMX adapter: db.lm2:15857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15857)

- [`db\flash\fdb_kvdb_check`](../../docs/core_catalog/bindings/db.lm2#L15699)

  The database inergrity check

  **Result:** result, FDB_NO_ERR: check OK

  **Call shape [`fdb_kvdb_check`](../../docs/core_catalog/bindings/db.lm2#L15699):**

  ```lm2
  db\flash\flashdb\fdb_kvdb_check(input_db)
  ```

  **C implementation:** [fdb_kvdb.c:2003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-2003)

  Source: [fdb_kvdb.c:1996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1996) · [flashdb.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-37) · [LMX adapter: db.lm2:15685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15685)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_779431ee1686438b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:37 (flashdb: fdb_kvdb_check)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-37) · [LMX adapter: db.lm2:15685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15685)

- [`db\flash\fdb_kvdb_control`](../../docs/core_catalog/bindings/db.lm2#L16017)

  This function will get or set some options of the database

  **Call shape [`fdb_kvdb_control`](../../docs/core_catalog/bindings/db.lm2#L16017):**

  ```lm2
  db\flash\flashdb\fdb_kvdb_control(input_db input_cmd input_arg)
  ```

  **C implementation:** [fdb_kvdb.c:1743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1743)

  Source: [fdb_kvdb.c:1736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1736) · [flashdb.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-36) · [LMX adapter: db.lm2:16008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16008)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_a5f7f34f4267829a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:36 (flashdb: fdb_kvdb_control)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-36) · [LMX adapter: db.lm2:16008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16008)

- [`db\flash\fdb_kvdb_deinit`](../../docs/core_catalog/bindings/db.lm2#L15706)

  The KV database initialization.

  **Result:** result

  **Call shape [`fdb_kvdb_deinit`](../../docs/core_catalog/bindings/db.lm2#L15706):**

  ```lm2
  db\flash\flashdb\fdb_kvdb_deinit(input_db)
  ```

  **C implementation:** [fdb_kvdb.c:1906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1906)

  Source: [fdb_kvdb.c:1899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1899) · [flashdb.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-38) · [LMX adapter: db.lm2:15685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15685)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_6806010c766cf349).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:38 (flashdb: fdb_kvdb_deinit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-38) · [LMX adapter: db.lm2:15685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15685)

- [`db\flash\fdb_kvdb_init`](../../docs/core_catalog/bindings/db.lm2#L15929)

  FlashDB database API

  **Result:** result

  **Call shape [`fdb_kvdb_init`](../../docs/core_catalog/bindings/db.lm2#L15929):**

  ```lm2
  db\flash\flashdb\fdb_kvdb_init(input_db input_name input_path input_default_kv input_user_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The KV database initialization.

  </details>

  **C implementation:** [fdb_kvdb.c:1811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1811)

  Source: [fdb_kvdb.c:1800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1800) · [flashdb.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-33) · [LMX adapter: db.lm2:15914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15914)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_8a77e48d180e5fbd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:34 (flashdb: fdb_kvdb_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-34) · [LMX adapter: db.lm2:15914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15914)

- [`db\flash\fdb_tsdb_control`](../../docs/core_catalog/bindings/db.lm2#L16158)

  This function will get or set some options of the database

  **Call shape [`fdb_tsdb_control`](../../docs/core_catalog/bindings/db.lm2#L16158):**

  ```lm2
  db\flash\flashdb\fdb_tsdb_control(input_db input_cmd input_arg)
  ```

  **C implementation:** [fdb_tsdb.c:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-940)

  Source: [fdb_tsdb.c:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-933) · [flashdb.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-41) · [LMX adapter: db.lm2:16149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16149)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_53d690312f4cd225).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:41 (flashdb: fdb_tsdb_control)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-41) · [LMX adapter: db.lm2:16149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16149)

- [`db\flash\fdb_tsdb_deinit`](../../docs/core_catalog/bindings/db.lm2#L15747)

  The time series database deinitialization.

  **Result:** result

  **Call shape [`fdb_tsdb_deinit`](../../docs/core_catalog/bindings/db.lm2#L15747):**

  ```lm2
  db\flash\flashdb\fdb_tsdb_deinit(input_db)
  ```

  **C implementation:** [fdb_tsdb.c:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-1114)

  Source: [fdb_tsdb.c:1107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-1107) · [flashdb.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-42) · [LMX adapter: db.lm2:15740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15740)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_f2202867f1de65bf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:42 (flashdb: fdb_tsdb_deinit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-42) · [LMX adapter: db.lm2:15740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15740)

- [`db\flash\fdb_tsdb_init`](../../docs/core_catalog/bindings/db.lm2#L16039)

  The time series database initialization.

  **Result:** result

  **Call shape [`fdb_tsdb_init`](../../docs/core_catalog/bindings/db.lm2#L16039):**

  ```lm2
  db\flash\flashdb\fdb_tsdb_init(input_db input_name input_path input_get_time input_max_len input_user_data)
  ```

  **C implementation:** [fdb_tsdb.c:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-1020)

  Source: [fdb_tsdb.c:1008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-1008) · [flashdb.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-39) · [LMX adapter: db.lm2:16022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16022)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_ca803d6e3eef0857).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:39 (flashdb: fdb_tsdb_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-39) · [LMX adapter: db.lm2:16022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16022)

- [`db\flash\fdb_tsl_append`](../../docs/core_catalog/bindings/db.lm2#L16053)

  Time series log API like a TSDB

  **Result:** result

  **Call shape [`fdb_tsl_append`](../../docs/core_catalog/bindings/db.lm2#L16053):**

  ```lm2
  db\flash\flashdb\fdb_tsl_append(input_db input_blob)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Append a new log to TSDB.

  </details>

  **C implementation:** [fdb_tsdb.c:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-509)

  Source: [fdb_tsdb.c:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-501) · [flashdb.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-61) · [LMX adapter: db.lm2:16044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16044)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_623cac68d2242bb3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:62 (flashdb: fdb_tsl_append)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-62) · [LMX adapter: db.lm2:16044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16044)

- [`db\flash\fdb_tsl_append_with_ts`](../../docs/core_catalog/bindings/db.lm2#L16070)

  Append a new log to TSDB with specific timestamp.

  **Result:** result

  **Call shape [`fdb_tsl_append_with_ts`](../../docs/core_catalog/bindings/db.lm2#L16070):**

  ```lm2
  db\flash\flashdb\fdb_tsl_append_with_ts(input_db input_blob input_timestamp)
  ```

  **C implementation:** [fdb_tsdb.c:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-533)

  Source: [fdb_tsdb.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-525) · [flashdb.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-63) · [LMX adapter: db.lm2:16058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16058)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_6bd71d10c64285be).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:63 (flashdb: fdb_tsl_append_with_ts)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-63) · [LMX adapter: db.lm2:16058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16058)

- [`db\flash\fdb_tsl_clean`](../../docs/core_catalog/bindings/db.lm2#L15768)

  Clean all the data in the TSDB.

  **Call shape [`fdb_tsl_clean`](../../docs/core_catalog/bindings/db.lm2#L15768):**

  ```lm2
  db\flash\flashdb\fdb_tsl_clean(input_db)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: It's DANGEROUS. This operation is not reversible.

  </details>

  **C implementation:** [fdb_tsdb.c:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-926)

  Source: [fdb_tsdb.c:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-919) · [flashdb.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-70) · [LMX adapter: db.lm2:15763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15763)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_ab0d367b26e8894d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:70 (flashdb: fdb_tsl_clean)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-70) · [LMX adapter: db.lm2:15763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15763)

- [`db\flash\fdb_tsl_max_blob_count`](../../docs/core_catalog/bindings/db.lm2#L15759)

  Get the maximum number of blobs that a TSL can hold, assuming all blobs are max_len (or FDB_TSDB_FIXED_BLOB_SIZE if defined).

  **Result:** the database capacity

  **Call shape [`fdb_tsl_max_blob_count`](../../docs/core_catalog/bindings/db.lm2#L15759):**

  ```lm2
  db\flash\flashdb\fdb_tsl_max_blob_count(input_db)
  ```

  <a id="worked-capi_f546146fef060058"></a>
  **LMX example · `fdb_tsl_max_blob_count`**

  A log receives one reading per minute. Check whether its total capacity covers a day if each reading uses the maximum allowed space.

  ```lm2
  size_t: minutes := 1440
  size_t: capacity := db\flash\flashdb\fdb_tsl_max_blob_count(logStore)
  int: fullDay := capacity >= minutes
  ```

  One day requires 1,440 entries. The capacity estimate covers the entire log, including space already in use.

  **C implementation:** [fdb_tsdb.c:814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-814)

  Source: [fdb_tsdb.c:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-807) · [flashdb.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-68) · [LMX adapter: db.lm2:15751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15751)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_f546146fef060058).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:68 (flashdb: fdb_tsl_max_blob_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-68) · [LMX adapter: db.lm2:15751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15751)

- [`db\flash\fdb_tsl_query_count`](../../docs/core_catalog/bindings/db.lm2#L16106)

  Query some TSL's count by timestamp and status.

  **Call shape [`fdb_tsl_query_count`](../../docs/core_catalog/bindings/db.lm2#L16106):**

  ```lm2
  db\flash\flashdb\fdb_tsl_query_count(input_db input_from input_to input_status)
  ```

  **C implementation:** [fdb_tsdb.c:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-790)

  Source: [fdb_tsdb.c:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-782) · [flashdb.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-67) · [LMX adapter: db.lm2:16094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16094)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_bd98824c7c76f034).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:67 (flashdb: fdb_tsl_query_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-67) · [LMX adapter: db.lm2:16094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16094)

- [`db\flash\fdb_tsl_to_blob`](../../docs/core_catalog/bindings/db.lm2#L16172)

  Convert the TSL object to blob object

  **Result:** new blob object

  **Call shape [`fdb_tsl_to_blob`](../../docs/core_catalog/bindings/db.lm2#L16172):**

  ```lm2
  db\flash\flashdb\fdb_tsl_to_blob(input_tsl input_blob)
  ```

  **C implementation:** [fdb_tsdb.c:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-857)

  Source: [fdb_tsdb.c:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-849) · [flashdb.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-71) · [LMX adapter: db.lm2:16163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16163)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_b78d80e43a83c1f6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:71 (flashdb: fdb_tsl_to_blob)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-71) · [LMX adapter: db.lm2:16163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16163)

<a id="example-capi_53cb14645e095a52"></a>
### LMX example · `fdb_calc_crc32`

Compute the FlashDB checksum of the nine ASCII bytes `123456789`. Start a new calculation at zero.

```lm2
RecordChecksum:
    const: @: bytes
    return: uint32_t
    run:
        uint32_t: initial := 0
        size_t: count := 9
        return: db\flash\flashdb\fdb_calc_crc32(initial bytes count)
```

The result is `0xCBF43926`. Use the same nine bytes when comparing the record after a read.

[`fdb_calc_crc32`](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_53cb14645e095a52) · [Reference inputs](../../docs/core_catalog/bindings/storage_extra_flashdb.help.lm2#L57) · [Call check](../../docs/core_catalog/bindings/storage_extra_flashdb.help.lm2#L72)

**Practical examples**

- [Keep a FlashDB setting across reopenings](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#scenario-more_data_flashdb_key)
