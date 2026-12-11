# Flash databases

Flash databases — the FlashDB library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\flash`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| FlashDB | [Help](../../docs/core_catalog/bindings/storage_extra_flashdb.help.lm2) · [Example](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#example) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L15927) | Embedded key/value and time-series storage with CRC protection for persisted records. |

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

- [`db\flash\fdb_blob_read`](../../docs/core_catalog/bindings/db.lm2#L16153)

  Read the blob object in database.

  **Result:** read length

  **Call shape [`fdb_blob_read`](../../docs/core_catalog/bindings/db.lm2#L16153):**

  ```lm2
  db\flash\flashdb\fdb_blob_read(input_db input_blob)
  ```

  **C implementation:** [fdb_utils.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_utils.c&lang=en#line-237)

  Source: [fdb_utils.c:229](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_utils.c#L229) · [flashdb.h:46](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_3d736e02188a006b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [Repository: flashdb: fdb_blob_read](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L46)

- [`db\flash\fdb_kv_get`](../../docs/core_catalog/bindings/db.lm2#L16208)

  Get an KV value by key name.

  **Result:** value

  **Call shape [`fdb_kv_get`](../../docs/core_catalog/bindings/db.lm2#L16208):**

  ```lm2
  db\flash\flashdb\fdb_kv_get(input_db input_key)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: this function is NOT supported reentrant
  note: this function is DEPRECATED

  </details>

  **C implementation:** [fdb_kvdb.c:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-792)

  Source: [fdb_kvdb.c:781](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L781) · [flashdb.h:50](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_3fc2f12d82f1df10).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [Repository: flashdb: fdb_kv_get](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L50)

- [`db\flash\fdb_kv_get_blob`](../../docs/core_catalog/bindings/db.lm2#L16275)

  Get a blob KV value by key name.

  **Result:** the actually get size on successful

  **Call shape [`fdb_kv_get_blob`](../../docs/core_catalog/bindings/db.lm2#L16275):**

  ```lm2
  db\flash\flashdb\fdb_kv_get_blob(input_db input_key input_blob)
  ```

  **C implementation:** [fdb_kvdb.c:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-761)

  Source: [fdb_kvdb.c:752](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L752) · [flashdb.h:52](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_1b5fc2e51410825f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [Repository: flashdb: fdb_kv_get_blob](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L52)

- [`db\flash\fdb_kv_get_obj`](../../docs/core_catalog/bindings/db.lm2#L16291)

  Get a KV object by key name

  **Result:** KV object when is not NULL

  **Call shape [`fdb_kv_get_obj`](../../docs/core_catalog/bindings/db.lm2#L16291):**

  ```lm2
  db\flash\flashdb\fdb_kv_get_obj(input_db input_key input_kv)
  ```

  **C implementation:** [fdb_kvdb.c:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-715)

  Source: [fdb_kvdb.c:706](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L706) · [flashdb.h:54](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_35b1e5bc84f6024a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [Repository: flashdb: fdb_kv_get_obj](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L54)

- [`db\flash\fdb_kv_iterate`](../../docs/core_catalog/bindings/db.lm2#L16318)

  The KV database iterator.

  **Result:** false if iteration is ended, true if iteration is not ended.

  **Call shape [`fdb_kv_iterate`](../../docs/core_catalog/bindings/db.lm2#L16318):**

  ```lm2
  db\flash\flashdb\fdb_kv_iterate(input_db input_itr)
  ```

  <a id="worked-capi_2ad149b4b16779bc"></a>
  **LMX example · `fdb_kv_iterate`**

  Walk the database using an initialized iterator. Count one entry for every successful step.

  ```lm2
  size_t: count 0
  while: db\flash\flashdb\fdb_kv_iterate(store iterator)
      count += 1
  ```

  The function returns false once there are no more entries. For an empty database the count stays at zero.

  **C implementation:** [fdb_kvdb.c:1946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1946)

  Source: [fdb_kvdb.c:1938](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1938) · [flashdb.h:59](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_2ad149b4b16779bc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [Repository: flashdb: fdb_kv_iterate](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L59)

- [`db\flash\fdb_kv_iterator_init`](../../docs/core_catalog/bindings/db.lm2#L16305)

  The KV database initialization.

  **Result:** pointer to the iterator initialized.

  **Call shape [`fdb_kv_iterator_init`](../../docs/core_catalog/bindings/db.lm2#L16305):**

  ```lm2
  db\flash\flashdb\fdb_kv_iterator_init(input_db input_itr)
  ```

  **C implementation:** [fdb_kvdb.c:1924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1924)

  Source: [fdb_kvdb.c:1916](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1916) · [flashdb.h:58](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_815edbea5ceb9f87).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [Repository: flashdb: fdb_kv_iterator_init](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L58)

- [`db\flash\fdb_tsl_iter`](../../docs/core_catalog/bindings/db.lm2#L16434)

  The TSDB iterator for each TSL.

  **Call shape [`fdb_tsl_iter`](../../docs/core_catalog/bindings/db.lm2#L16434):**

  ```lm2
  db\flash\flashdb\fdb_tsl_iter(input_db input_cb input_cb_arg)
  ```

  **C implementation:** [fdb_tsdb.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-556)

  Source: [fdb_tsdb.c:549](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L549) · [flashdb.h:64](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_6895792beda91572).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [Repository: flashdb: fdb_tsl_iter](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L64)

- [`db\flash\fdb_tsl_iter_by_time`](../../docs/core_catalog/bindings/db.lm2#L16403)

  The TSDB iterator for each TSL by timestamp.

  **Call shape [`fdb_tsl_iter_by_time`](../../docs/core_catalog/bindings/db.lm2#L16403):**

  ```lm2
  db\flash\flashdb\fdb_tsl_iter_by_time(input_db input_from input_to input_cb input_cb_arg)
  ```

  **C implementation:** [fdb_tsdb.c:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-691)

  Source: [fdb_tsdb.c:682](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L682) · [flashdb.h:66](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_7079b27bf2efbd99).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [Repository: flashdb: fdb_tsl_iter_by_time](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L66)

- [`db\flash\fdb_tsl_iter_reverse`](../../docs/core_catalog/bindings/db.lm2#L16442)

  The TSDB iterator for each TSL.

  **Call shape [`fdb_tsl_iter_reverse`](../../docs/core_catalog/bindings/db.lm2#L16442):**

  ```lm2
  db\flash\flashdb\fdb_tsl_iter_reverse(input_db input_cb input_cb_arg)
  ```

  **C implementation:** [fdb_tsdb.c:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-606)

  Source: [fdb_tsdb.c:599](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L599) · [flashdb.h:65](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_6eb072a33ab15218).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [Repository: flashdb: fdb_tsl_iter_reverse](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L65)

<a id="purpose-write"></a>
## Writing and deletion

Keys are updated with values or blobs. Log records have a separate status that can be changed after processing; application callbacks provide flash access.

| Arguments | Meaning and use |
| --- | --- |
| `db`, `key`, `tsl`, `blob` | A FlashDB database, key or current iterator record. A blob describes variable-length data and its available buffer. |
| `value` | A value and its buffer, initial key/value pairs or the store name/path. max_len bounds a TSDB record’s length. |
| `lock`, `unlock`, `status` | Iteration, locking and time callbacks with user data. from/to select a timestamp range, status is the log-record state, and cmd/arg carries a control request. |

- [`db\flash\fdb_kv_set`](../../docs/core_catalog/bindings/db.lm2#L16224)

  Key-Value API like a KV DB

  **Result:** result

  **Call shape [`fdb_kv_set`](../../docs/core_catalog/bindings/db.lm2#L16224):**

  ```lm2
  db\flash\flashdb\fdb_kv_set(input_db input_key input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set a string KV. If it value is NULL, delete it.
  If not find it in flash, then create it.

  </details>

  **C implementation:** [fdb_kvdb.c:1431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1431)

  Source: [fdb_kvdb.c:1421](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1421) · [flashdb.h:48](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_06c2c98d9b511577).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [Repository: flashdb: fdb_kv_set](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L49)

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
          uint32_t: sectorSize 4096
          uint32_t: maximumSize 16384
          native_bool: fileMode true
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
          const_char_ptr: value db\flash\fdb_kv_get(@database, "mode")
          Standard\assert(value != 0 && Standard\strcmp(value, "auto") = 0)
          Standard\assert(db\flash\fdb_kvdb_check(@database) = FlashdbNative\FDB_NO_ERR() && db\flash\fdb_kvdb_deinit(@database) = FlashdbNative\FDB_NO_ERR())
          [32]char: path
          int: i 0
          while: i < 4
              Standard\assert(FlashdbNative\storageFileName(@path[0], 32, i) > 0)
              Standard\remove(@path[0])
              i := i + 1
          Standard\puts("FlashDB after reopen: mode=auto")
          return: 0
  ```

  After reopening, mode is still auto and the database integrity check succeeds. The returned string belongs to the database; read it before closing and remove the example’s files.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_flashdb_key.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_flashdb_key.lm3&lang=en&ref=main#line-1)

- [`db\flash\fdb_kv_set_blob`](../../docs/core_catalog/bindings/db.lm2#L16260)

  Set a blob KV. If it blob value is NULL, delete it. If not find it in flash, then create it.

  **Result:** result

  **Call shape [`fdb_kv_set_blob`](../../docs/core_catalog/bindings/db.lm2#L16260):**

  ```lm2
  db\flash\flashdb\fdb_kv_set_blob(input_db input_key input_blob)
  ```

  **C implementation:** [fdb_kvdb.c:1401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1401)

  Source: [fdb_kvdb.c:1391](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1391) · [flashdb.h:51](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_70bb472b684b63b9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [Repository: flashdb: fdb_kv_set_blob](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L51)

- [`db\flash\fdb_kv_set_default`](../../docs/core_catalog/bindings/db.lm2#L16007)

  recovery all KV to default.

  **Result:** result

  **Call shape [`fdb_kv_set_default`](../../docs/core_catalog/bindings/db.lm2#L16007):**

  ```lm2
  db\flash\flashdb\fdb_kv_set_default(input_db)
  ```

  <a id="worked-capi_628fca2eb651acab"></a>
  **LMX example · `fdb_kv_set_default`**

  Restore the defaults in a test database after checking the settings. This operation replaces saved entries.

  ```lm2
  db\flash\flashdb\fdb_err_t: status db\flash\flashdb\fdb_kv_set_default(testStore)
  int: restored status = 0
  ```

  A zero status confirms that the defaults were restored. The next test can then rely on the initial settings.

  **C implementation:** [fdb_kvdb.c:1494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1494)

  Source: [fdb_kvdb.c:1488](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1488) · [flashdb.h:56](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_628fca2eb651acab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [Repository: flashdb: fdb_kv_set_default](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L56)

- [`db\flash\fdb_tsl_set_status`](../../docs/core_catalog/bindings/db.lm2#L16458)

  Set the TSL status.

  **Result:** result

  **Call shape [`fdb_tsl_set_status`](../../docs/core_catalog/bindings/db.lm2#L16458):**

  ```lm2
  db\flash\flashdb\fdb_tsl_set_status(input_db input_tsl input_status)
  ```

  **C implementation:** [fdb_tsdb.c:838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-838)

  Source: [fdb_tsdb.c:829](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L829) · [flashdb.h:69](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_42139e95233cfaf0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [Repository: flashdb: fdb_tsl_set_status](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L69)

- [`db\flash\lmx_fdb_set_callbacks`](../../docs/core_catalog/bindings/db.lm2#L16167)

  Set before initialization; use native typed fields, never void

  **Call shape [`lmx_fdb_set_callbacks`](../../docs/core_catalog/bindings/db.lm2#L16167):**

  ```lm2
  db\flash\flashdb\lmx_fdb_set_callbacks(input_db input_lock input_unlock)
  ```

  **Implementation in header:** [lmx_flashdb_callbacks.h:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fstorage_extra%2Fconfig%2Flmx_flashdb_callbacks.h&lang=en#line-7)

  Source: [lmx_flashdb_callbacks.h:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/storage_extra/config/lmx_flashdb_callbacks.h#L6) · [lmx_flashdb_callbacks.h:7](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/storage_extra/config/lmx_flashdb_callbacks.h#L7)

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

- [`db\flash\fdb_blob_make`](../../docs/core_catalog/bindings/db.lm2#L16139)

  blob API

  **Result:** new blob object

  **Call shape [`fdb_blob_make`](../../docs/core_catalog/bindings/db.lm2#L16139):**

  ```lm2
  db\flash\flashdb\fdb_blob_make(input_blob input_value_buf input_buf_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Make a blob object.

  </details>

  **C implementation:** [fdb_utils.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_utils.c&lang=en#line-221)

  Source: [fdb_utils.c:212](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_utils.c#L212) · [flashdb.h:44](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_4a16a46d0f1341e9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [Repository: flashdb: fdb_blob_make](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L45)

- [`db\flash\fdb_calc_crc32`](../../docs/core_catalog/bindings/db.lm2#L16502)

  fdb_utils.c

  **Result:** calculated CRC32 value

  **Call shape [`fdb_calc_crc32`](../../docs/core_catalog/bindings/db.lm2#L16502):**

  ```lm2
  db\flash\flashdb\fdb_calc_crc32(input_crc input_buf input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Calculate the CRC32 value of a memory buffer.

  </details>

  **C implementation:** [fdb_utils.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_utils.c&lang=en#line-77)

  Source: [fdb_utils.c:68](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_utils.c#L68) · [flashdb.h:73](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_53cb14645e095a52).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [Repository: flashdb: fdb_calc_crc32](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L74)

- [`db\flash\fdb_kv_del`](../../docs/core_catalog/bindings/db.lm2#L16195)

  Delete an KV.

  **Result:** result

  **Call shape [`fdb_kv_del`](../../docs/core_catalog/bindings/db.lm2#L16195):**

  ```lm2
  db\flash\flashdb\fdb_kv_del(input_db input_key)
  ```

  **C implementation:** [fdb_kvdb.c:1337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1337)

  Source: [fdb_kvdb.c:1329](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1329) · [flashdb.h:53](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_98e496e51cb69bb3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [Repository: flashdb: fdb_kv_del](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L53)

- [`db\flash\fdb_kv_print`](../../docs/core_catalog/bindings/db.lm2#L16030)

  Print all KV.

  **Call shape [`fdb_kv_print`](../../docs/core_catalog/bindings/db.lm2#L16030):**

  ```lm2
  db\flash\flashdb\fdb_kv_print(input_db)
  ```

  **C implementation:** [fdb_kvdb.c:1553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1553)

  Source: [fdb_kvdb.c:1548](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1548) · [flashdb.h:57](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_d2bff7ccd8c25c97).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [Repository: flashdb: fdb_kv_print](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L57)

- [`db\flash\fdb_kv_to_blob`](../../docs/core_catalog/bindings/db.lm2#L16181)

  Convert the KV object to blob object

  **Result:** new blob object

  **Call shape [`fdb_kv_to_blob`](../../docs/core_catalog/bindings/db.lm2#L16181):**

  ```lm2
  db\flash\flashdb\fdb_kv_to_blob(input_kv input_blob)
  ```

  **C implementation:** [fdb_kvdb.c:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-743)

  Source: [fdb_kvdb.c:735](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L735) · [flashdb.h:55](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_c205c0f8b5997740).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [Repository: flashdb: fdb_kv_to_blob](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L55)

- [`db\flash\fdb_kvdb_check`](../../docs/core_catalog/bindings/db.lm2#L16014)

  The database inergrity check

  **Result:** result, FDB_NO_ERR: check OK

  **Call shape [`fdb_kvdb_check`](../../docs/core_catalog/bindings/db.lm2#L16014):**

  ```lm2
  db\flash\flashdb\fdb_kvdb_check(input_db)
  ```

  **C implementation:** [fdb_kvdb.c:2003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-2003)

  Source: [fdb_kvdb.c:1996](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1996) · [flashdb.h:37](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_779431ee1686438b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [Repository: flashdb: fdb_kvdb_check](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L37)

- [`db\flash\fdb_kvdb_control`](../../docs/core_catalog/bindings/db.lm2#L16332)

  This function will get or set some options of the database

  **Call shape [`fdb_kvdb_control`](../../docs/core_catalog/bindings/db.lm2#L16332):**

  ```lm2
  db\flash\flashdb\fdb_kvdb_control(input_db input_cmd input_arg)
  ```

  **C implementation:** [fdb_kvdb.c:1743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1743)

  Source: [fdb_kvdb.c:1736](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1736) · [flashdb.h:36](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_a5f7f34f4267829a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [Repository: flashdb: fdb_kvdb_control](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L36)

- [`db\flash\fdb_kvdb_deinit`](../../docs/core_catalog/bindings/db.lm2#L16021)

  The KV database initialization.

  **Result:** result

  **Call shape [`fdb_kvdb_deinit`](../../docs/core_catalog/bindings/db.lm2#L16021):**

  ```lm2
  db\flash\flashdb\fdb_kvdb_deinit(input_db)
  ```

  **C implementation:** [fdb_kvdb.c:1906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1906)

  Source: [fdb_kvdb.c:1899](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1899) · [flashdb.h:38](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_6806010c766cf349).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [Repository: flashdb: fdb_kvdb_deinit](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L38)

- [`db\flash\fdb_kvdb_init`](../../docs/core_catalog/bindings/db.lm2#L16244)

  FlashDB database API

  **Result:** result

  **Call shape [`fdb_kvdb_init`](../../docs/core_catalog/bindings/db.lm2#L16244):**

  ```lm2
  db\flash\flashdb\fdb_kvdb_init(input_db input_name input_path input_default_kv input_user_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The KV database initialization.

  </details>

  **C implementation:** [fdb_kvdb.c:1811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1811)

  Source: [fdb_kvdb.c:1800](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1800) · [flashdb.h:33](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_8a77e48d180e5fbd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [Repository: flashdb: fdb_kvdb_init](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L34)

- [`db\flash\fdb_tsdb_control`](../../docs/core_catalog/bindings/db.lm2#L16472)

  This function will get or set some options of the database

  **Call shape [`fdb_tsdb_control`](../../docs/core_catalog/bindings/db.lm2#L16472):**

  ```lm2
  db\flash\flashdb\fdb_tsdb_control(input_db input_cmd input_arg)
  ```

  **C implementation:** [fdb_tsdb.c:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-940)

  Source: [fdb_tsdb.c:933](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L933) · [flashdb.h:41](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_53d690312f4cd225).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [Repository: flashdb: fdb_tsdb_control](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L41)

- [`db\flash\fdb_tsdb_deinit`](../../docs/core_catalog/bindings/db.lm2#L16062)

  The time series database deinitialization.

  **Result:** result

  **Call shape [`fdb_tsdb_deinit`](../../docs/core_catalog/bindings/db.lm2#L16062):**

  ```lm2
  db\flash\flashdb\fdb_tsdb_deinit(input_db)
  ```

  **C implementation:** [fdb_tsdb.c:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-1114)

  Source: [fdb_tsdb.c:1107](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L1107) · [flashdb.h:42](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_f2202867f1de65bf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [Repository: flashdb: fdb_tsdb_deinit](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L42)

- [`db\flash\fdb_tsdb_init`](../../docs/core_catalog/bindings/db.lm2#L16354)

  The time series database initialization.

  **Result:** result

  **Call shape [`fdb_tsdb_init`](../../docs/core_catalog/bindings/db.lm2#L16354):**

  ```lm2
  db\flash\flashdb\fdb_tsdb_init(input_db input_name input_path input_get_time input_max_len input_user_data)
  ```

  **C implementation:** [fdb_tsdb.c:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-1020)

  Source: [fdb_tsdb.c:1008](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L1008) · [flashdb.h:39](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_ca803d6e3eef0857).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [Repository: flashdb: fdb_tsdb_init](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L39)

- [`db\flash\fdb_tsl_append`](../../docs/core_catalog/bindings/db.lm2#L16368)

  Time series log API like a TSDB

  **Result:** result

  **Call shape [`fdb_tsl_append`](../../docs/core_catalog/bindings/db.lm2#L16368):**

  ```lm2
  db\flash\flashdb\fdb_tsl_append(input_db input_blob)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Append a new log to TSDB.

  </details>

  **C implementation:** [fdb_tsdb.c:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-509)

  Source: [fdb_tsdb.c:501](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L501) · [flashdb.h:61](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_623cac68d2242bb3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [Repository: flashdb: fdb_tsl_append](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L62)

- [`db\flash\fdb_tsl_append_with_ts`](../../docs/core_catalog/bindings/db.lm2#L16384)

  Append a new log to TSDB with specific timestamp.

  **Result:** result

  **Call shape [`fdb_tsl_append_with_ts`](../../docs/core_catalog/bindings/db.lm2#L16384):**

  ```lm2
  db\flash\flashdb\fdb_tsl_append_with_ts(input_db input_blob input_timestamp)
  ```

  **C implementation:** [fdb_tsdb.c:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-533)

  Source: [fdb_tsdb.c:525](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L525) · [flashdb.h:63](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_6bd71d10c64285be).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [Repository: flashdb: fdb_tsl_append_with_ts](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L63)

- [`db\flash\fdb_tsl_clean`](../../docs/core_catalog/bindings/db.lm2#L16083)

  Clean all the data in the TSDB.

  **Call shape [`fdb_tsl_clean`](../../docs/core_catalog/bindings/db.lm2#L16083):**

  ```lm2
  db\flash\flashdb\fdb_tsl_clean(input_db)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: It's DANGEROUS. This operation is not reversible.

  </details>

  **C implementation:** [fdb_tsdb.c:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-926)

  Source: [fdb_tsdb.c:919](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L919) · [flashdb.h:70](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_ab0d367b26e8894d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [Repository: flashdb: fdb_tsl_clean](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L70)

- [`db\flash\fdb_tsl_max_blob_count`](../../docs/core_catalog/bindings/db.lm2#L16074)

  Get the maximum number of blobs that a TSL can hold, assuming all blobs are max_len (or FDB_TSDB_FIXED_BLOB_SIZE if defined).

  **Result:** the database capacity

  **Call shape [`fdb_tsl_max_blob_count`](../../docs/core_catalog/bindings/db.lm2#L16074):**

  ```lm2
  db\flash\flashdb\fdb_tsl_max_blob_count(input_db)
  ```

  <a id="worked-capi_f546146fef060058"></a>
  **LMX example · `fdb_tsl_max_blob_count`**

  A log receives one reading per minute. Check whether its total capacity covers a day if each reading uses the maximum allowed space.

  ```lm2
  size_t: minutes 1440
  size_t: capacity db\flash\flashdb\fdb_tsl_max_blob_count(logStore)
  int: fullDay capacity >= minutes
  ```

  One day requires 1,440 entries. The capacity estimate covers the entire log, including space already in use.

  **C implementation:** [fdb_tsdb.c:814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-814)

  Source: [fdb_tsdb.c:807](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L807) · [flashdb.h:68](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_f546146fef060058).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [Repository: flashdb: fdb_tsl_max_blob_count](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L68)

- [`db\flash\fdb_tsl_query_count`](../../docs/core_catalog/bindings/db.lm2#L16420)

  Query some TSL's count by timestamp and status.

  **Call shape [`fdb_tsl_query_count`](../../docs/core_catalog/bindings/db.lm2#L16420):**

  ```lm2
  db\flash\flashdb\fdb_tsl_query_count(input_db input_from input_to input_status)
  ```

  **C implementation:** [fdb_tsdb.c:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-790)

  Source: [fdb_tsdb.c:782](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L782) · [flashdb.h:67](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_bd98824c7c76f034).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [Repository: flashdb: fdb_tsl_query_count](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L67)

- [`db\flash\fdb_tsl_to_blob`](../../docs/core_catalog/bindings/db.lm2#L16486)

  Convert the TSL object to blob object

  **Result:** new blob object

  **Call shape [`fdb_tsl_to_blob`](../../docs/core_catalog/bindings/db.lm2#L16486):**

  ```lm2
  db\flash\flashdb\fdb_tsl_to_blob(input_tsl input_blob)
  ```

  **C implementation:** [fdb_tsdb.c:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-857)

  Source: [fdb_tsdb.c:849](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L849) · [flashdb.h:71](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_b78d80e43a83c1f6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [Repository: flashdb: fdb_tsl_to_blob](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L71)

<a id="example-capi_53cb14645e095a52"></a>
### LMX example · `fdb_calc_crc32`

Compute the FlashDB checksum of the nine ASCII bytes `123456789`. Start a new calculation at zero.

```lm2
RecordChecksum:
    const_void_ptr: bytes
    return: uint32_t
    run:
        uint32_t: initial 0
        size_t: count 9
        return: db\flash\flashdb\fdb_calc_crc32(initial bytes count)
```

The result is `0xCBF43926`. Use the same nine bytes when comparing the record after a read.

[`fdb_calc_crc32`](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_53cb14645e095a52) · [Reference inputs](../../docs/core_catalog/bindings/storage_extra_flashdb.help.lm2#L57) · [Call check](../../docs/core_catalog/bindings/storage_extra_flashdb.help.lm2#L72)

**Practical examples**

- [Keep a FlashDB setting across reopenings](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#scenario-more_data_flashdb_key)
