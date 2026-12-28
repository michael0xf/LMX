# Flash databases

Flash databases — the FlashDB library.

[All operator groups](../operators.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db.flash`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| FlashDB | [Help](../../docs/core_catalog/bindings/storage_extra_flashdb.help.lm2) · [Example](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#example) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L15532) | Embedded key/value and time-series storage with CRC protection for persisted records. |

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

- [`db.flash\fdb_blob_read`](../../docs/core_catalog/bindings/db.lm2#L15629)

  Read the blob object in database.

  **Result:** read length

  **Call shape [`fdb_blob_read`](../../docs/core_catalog/bindings/db.lm2#L15629):**

  ```lm2
  db.flash\flashdb\fdb_blob_read(input_db input_blob)
  ```

  **C implementation:** [fdb_utils.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_utils.c&lang=en#line-237)

  Source: [fdb_utils.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_utils.c&lang=en#line-229) · [flashdb.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-46) · [LMX adapter: db.lm2:15620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15620)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_3d736e02188a006b).

  <a id="reading-method-capi_3d736e02188a006b"></a>

  [Explore: How a key-value store finds data by name](../read.html?doc=html/reading/key-value.en.md&lang=en)

- [`db.flash\fdb_kv_get`](../../docs/core_catalog/bindings/db.lm2#L15683)

  Get an KV value by key name.

  **Result:** value

  **Call shape [`fdb_kv_get`](../../docs/core_catalog/bindings/db.lm2#L15683):**

  ```lm2
  db.flash\flashdb\fdb_kv_get(input_db input_key)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: this function is NOT supported reentrant
  note: this function is DEPRECATED

  </details>

  **C implementation:** [fdb_kvdb.c:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-792)

  Source: [fdb_kvdb.c:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-781) · [flashdb.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-50) · [LMX adapter: db.lm2:15674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15674)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_3fc2f12d82f1df10).

  <a id="reading-method-capi_3fc2f12d82f1df10"></a>

  [Explore: How a key-value store finds data by name](../read.html?doc=html/reading/key-value.en.md&lang=en)

- [`db.flash\fdb_kv_get_blob`](../../docs/core_catalog/bindings/db.lm2#L15748)

  Get a blob KV value by key name.

  **Result:** the actually get size on successful

  **Call shape [`fdb_kv_get_blob`](../../docs/core_catalog/bindings/db.lm2#L15748):**

  ```lm2
  db.flash\flashdb\fdb_kv_get_blob(input_db input_key input_blob)
  ```

  **C implementation:** [fdb_kvdb.c:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-761)

  Source: [fdb_kvdb.c:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-752) · [flashdb.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-52) · [LMX adapter: db.lm2:15737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15737)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_1b5fc2e51410825f).

  <a id="reading-method-capi_1b5fc2e51410825f"></a>

  [Explore: How a key-value store finds data by name](../read.html?doc=html/reading/key-value.en.md&lang=en)

- [`db.flash\fdb_kv_get_obj`](../../docs/core_catalog/bindings/db.lm2#L15764)

  Get a KV object by key name

  **Result:** KV object when is not NULL

  **Call shape [`fdb_kv_get_obj`](../../docs/core_catalog/bindings/db.lm2#L15764):**

  ```lm2
  db.flash\flashdb\fdb_kv_get_obj(input_db input_key input_kv)
  ```

  **C implementation:** [fdb_kvdb.c:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-715)

  Source: [fdb_kvdb.c:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-706) · [flashdb.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-54) · [LMX adapter: db.lm2:15753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15753)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_35b1e5bc84f6024a).

  <a id="reading-method-capi_35b1e5bc84f6024a"></a>

  [Explore: How a key-value store finds data by name](../read.html?doc=html/reading/key-value.en.md&lang=en)

- [`db.flash\fdb_kv_iterate`](../../docs/core_catalog/bindings/db.lm2#L15791)

  The KV database iterator.

  **Result:** false if iteration is ended, true if iteration is not ended.

  **Call shape [`fdb_kv_iterate`](../../docs/core_catalog/bindings/db.lm2#L15791):**

  ```lm2
  db.flash\flashdb\fdb_kv_iterate(input_db input_itr)
  ```

  <a id="worked-capi_2ad149b4b16779bc"></a>
  **LMX example · `fdb_kv_iterate`**

  Walk the database using an initialized iterator. Count one entry for every successful step.

  ```lm2
  count :size_t 0
  while: db.flash\flashdb\fdb_kv_iterate(store iterator)
      count += 1
  ```

  The function returns false once there are no more entries. For an empty database the count stays at zero.

  **C implementation:** [fdb_kvdb.c:1946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1946)

  Source: [fdb_kvdb.c:1938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1938) · [flashdb.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-59) · [LMX adapter: db.lm2:15782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15782)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_2ad149b4b16779bc).

  <a id="reading-method-capi_2ad149b4b16779bc"></a>

  [Explore: How a key-value store finds data by name](../read.html?doc=html/reading/key-value.en.md&lang=en)

- [`db.flash\fdb_kv_iterator_init`](../../docs/core_catalog/bindings/db.lm2#L15778)

  The KV database initialization.

  **Result:** pointer to the iterator initialized.

  **Call shape [`fdb_kv_iterator_init`](../../docs/core_catalog/bindings/db.lm2#L15778):**

  ```lm2
  db.flash\flashdb\fdb_kv_iterator_init(input_db input_itr)
  ```

  **C implementation:** [fdb_kvdb.c:1924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1924)

  Source: [fdb_kvdb.c:1916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1916) · [flashdb.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-58) · [LMX adapter: db.lm2:15769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15769)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_815edbea5ceb9f87).

  <a id="reading-method-capi_815edbea5ceb9f87"></a>

  [Explore: How a key-value store finds data by name](../read.html?doc=html/reading/key-value.en.md&lang=en)

- [`db.flash\fdb_tsl_iter`](../../docs/core_catalog/bindings/db.lm2#L15905)

  The TSDB iterator for each TSL.

  **Call shape [`fdb_tsl_iter`](../../docs/core_catalog/bindings/db.lm2#L15905):**

  ```lm2
  db.flash\flashdb\fdb_tsl_iter(input_db input_cb input_cb_arg)
  ```

  **C implementation:** [fdb_tsdb.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-556)

  Source: [fdb_tsdb.c:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-549) · [flashdb.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-64) · [LMX adapter: db.lm2:15896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15896)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_6895792beda91572).

  <a id="reading-method-capi_6895792beda91572"></a>

  [Explore: How a key-value store finds data by name](../read.html?doc=html/reading/key-value.en.md&lang=en)

- [`db.flash\fdb_tsl_iter_by_time`](../../docs/core_catalog/bindings/db.lm2#L15875)

  The TSDB iterator for each TSL by timestamp.

  **Call shape [`fdb_tsl_iter_by_time`](../../docs/core_catalog/bindings/db.lm2#L15875):**

  ```lm2
  db.flash\flashdb\fdb_tsl_iter_by_time(input_db input_from input_to input_cb input_cb_arg)
  ```

  **C implementation:** [fdb_tsdb.c:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-691)

  Source: [fdb_tsdb.c:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-682) · [flashdb.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-66) · [LMX adapter: db.lm2:15862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15862)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_7079b27bf2efbd99).

  <a id="reading-method-capi_7079b27bf2efbd99"></a>

  [Explore: How a key-value store finds data by name](../read.html?doc=html/reading/key-value.en.md&lang=en)

- [`db.flash\fdb_tsl_iter_reverse`](../../docs/core_catalog/bindings/db.lm2#L15913)

  The TSDB iterator for each TSL.

  **Call shape [`fdb_tsl_iter_reverse`](../../docs/core_catalog/bindings/db.lm2#L15913):**

  ```lm2
  db.flash\flashdb\fdb_tsl_iter_reverse(input_db input_cb input_cb_arg)
  ```

  **C implementation:** [fdb_tsdb.c:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-606)

  Source: [fdb_tsdb.c:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-599) · [flashdb.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-65) · [LMX adapter: db.lm2:15896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15896)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_6eb072a33ab15218).

  <a id="reading-method-capi_6eb072a33ab15218"></a>

  [Explore: How a key-value store finds data by name](../read.html?doc=html/reading/key-value.en.md&lang=en)

<a id="purpose-write"></a>
## Writing and deletion

Keys are updated with values or blobs. Log records have a separate status that can be changed after processing; application callbacks provide flash access.

| Arguments | Meaning and use |
| --- | --- |
| `db`, `key`, `tsl`, `blob` | A FlashDB database, key or current iterator record. A blob describes variable-length data and its available buffer. |
| `value` | A value and its buffer, initial key/value pairs or the store name/path. max_len bounds a TSDB record’s length. |
| `lock`, `unlock`, `status` | Iteration, locking and time callbacks with user data. from/to select a timestamp range, status is the log-record state, and cmd/arg carries a control request. |

- [`db.flash\fdb_kv_set`](../../docs/core_catalog/bindings/db.lm2#L15698)

  Key-Value API like a KV DB

  **Result:** result

  **Call shape [`fdb_kv_set`](../../docs/core_catalog/bindings/db.lm2#L15698):**

  ```lm2
  db.flash\flashdb\fdb_kv_set(input_db input_key input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set a string KV. If it value is NULL, delete it.
  If not find it in flash, then create it.

  </details>

  **C implementation:** [fdb_kvdb.c:1431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1431)

  Source: [fdb_kvdb.c:1421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1421) · [flashdb.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-48) · [LMX adapter: db.lm2:15688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15688)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_06c2c98d9b511577).

  <a id="reading-method-capi_06c2c98d9b511577"></a>

  [Explore: How a key-value store finds data by name](../read.html?doc=html/reading/key-value.en.md&lang=en)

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
          storage_extra_flashdb.Database: database
          defaults :db.flash\flashdb\struct_fdb_default_kv
          standard.memset(@database, 0, sizeof(database))
          standard.memset(@defaults, 0, sizeof(defaults))
          uint32_t:
              sectorSize := 4096
              maximumSize := 16384
          fileMode :native_bool true
          db.flash\fdb_kvdb_control(@database, storage_extra_flashdb.FDB_KVDB_CTRL_SET_SEC_SIZE(), @sectorSize)
          db.flash\fdb_kvdb_control(@database, storage_extra_flashdb.FDB_KVDB_CTRL_SET_MAX_SIZE(), @maximumSize)
          db.flash\fdb_kvdb_control(@database, storage_extra_flashdb.FDB_KVDB_CTRL_SET_FILE_MODE(), @fileMode)
          standard.assert(db.flash\fdb_kvdb_init(@database, "example", ".", @defaults, 0) = storage_extra_flashdb.FDB_NO_ERR())
          standard.assert(db.flash\fdb_kv_set(@database, "mode", "auto") = storage_extra_flashdb.FDB_NO_ERR())
          standard.assert(db.flash\fdb_kvdb_deinit(@database) = storage_extra_flashdb.FDB_NO_ERR())
          standard.memset(@database, 0, sizeof(database))
          db.flash\fdb_kvdb_control(@database, storage_extra_flashdb.FDB_KVDB_CTRL_SET_SEC_SIZE(), @sectorSize)
          db.flash\fdb_kvdb_control(@database, storage_extra_flashdb.FDB_KVDB_CTRL_SET_MAX_SIZE(), @maximumSize)
          db.flash\fdb_kvdb_control(@database, storage_extra_flashdb.FDB_KVDB_CTRL_SET_FILE_MODE(), @fileMode)
          standard.assert(db.flash\fdb_kvdb_init(@database, "example", ".", @defaults, 0) = storage_extra_flashdb.FDB_NO_ERR())
          const: value :@char db.flash\fdb_kv_get(@database, "mode")
          standard.assert(value != 0 && standard.strcmp(value, "auto") = 0)
          standard.assert(db.flash\fdb_kvdb_check(@database) = storage_extra_flashdb.FDB_NO_ERR() && db.flash\fdb_kvdb_deinit(@database) = storage_extra_flashdb.FDB_NO_ERR())
          path :[32]char
          i :int 0
          while: i < 4
              standard.assert(storage_extra_flashdb.storageFileName(path, length(path), i) > 0)
              standard.remove(@path[0])
              i := i + 1
          standard.puts("FlashDB after reopen: mode=auto")
          return: 0
  ```

  After reopening, mode is still auto and the database integrity check succeeds. The returned string belongs to the database; read it before closing and remove the example’s files.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_flashdb_key.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_flashdb_key.lm3&lang=en&ref=main#line-1)

- [`db.flash\fdb_kv_set_blob`](../../docs/core_catalog/bindings/db.lm2#L15733)

  Set a blob KV. If it blob value is NULL, delete it. If not find it in flash, then create it.

  **Result:** result

  **Call shape [`fdb_kv_set_blob`](../../docs/core_catalog/bindings/db.lm2#L15733):**

  ```lm2
  db.flash\flashdb\fdb_kv_set_blob(input_db input_key input_blob)
  ```

  **C implementation:** [fdb_kvdb.c:1401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1401)

  Source: [fdb_kvdb.c:1391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1391) · [flashdb.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-51) · [LMX adapter: db.lm2:15722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15722)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_70bb472b684b63b9).

  <a id="reading-method-capi_70bb472b684b63b9"></a>

  [Explore: How a key-value store finds data by name](../read.html?doc=html/reading/key-value.en.md&lang=en)

- [`db.flash\fdb_kv_set_default`](../../docs/core_catalog/bindings/db.lm2#L15543)

  recovery all KV to default.

  **Result:** result

  **Call shape [`fdb_kv_set_default`](../../docs/core_catalog/bindings/db.lm2#L15543):**

  ```lm2
  db.flash\flashdb\fdb_kv_set_default(input_db)
  ```

  <a id="worked-capi_628fca2eb651acab"></a>
  **LMX example · `fdb_kv_set_default`**

  Restore the defaults in a test database after checking the settings. This operation replaces saved entries.

  ```lm2
  status :db.flash\flashdb\fdb_err_t db.flash\flashdb\fdb_kv_set_default(testStore)
  restored :int (status = 0)
  ```

  A zero status confirms that the defaults were restored. The next test can then rely on the initial settings.

  **C implementation:** [fdb_kvdb.c:1494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1494)

  Source: [fdb_kvdb.c:1488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1488) · [flashdb.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-56) · [LMX adapter: db.lm2:15536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15536)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_628fca2eb651acab).

  <a id="reading-method-capi_628fca2eb651acab"></a>

  [Explore: How a key-value store finds data by name](../read.html?doc=html/reading/key-value.en.md&lang=en)

- [`db.flash\fdb_tsl_set_status`](../../docs/core_catalog/bindings/db.lm2#L15929)

  Set the TSL status.

  **Result:** result

  **Call shape [`fdb_tsl_set_status`](../../docs/core_catalog/bindings/db.lm2#L15929):**

  ```lm2
  db.flash\flashdb\fdb_tsl_set_status(input_db input_tsl input_status)
  ```

  **C implementation:** [fdb_tsdb.c:838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-838)

  Source: [fdb_tsdb.c:829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-829) · [flashdb.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-69) · [LMX adapter: db.lm2:15918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15918)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_42139e95233cfaf0).

  <a id="reading-method-capi_42139e95233cfaf0"></a>

  [Explore: How a key-value store finds data by name](../read.html?doc=html/reading/key-value.en.md&lang=en)

- [`db.flash\lmx_fdb_set_callbacks`](../../docs/core_catalog/bindings/db.lm2#L15642)

  Set before initialization; use native typed fields, never void

  **Call shape [`lmx_fdb_set_callbacks`](../../docs/core_catalog/bindings/db.lm2#L15642):**

  ```lm2
  db.flash\flashdb\lmx_fdb_set_callbacks(input_db input_lock input_unlock)
  ```

  **Implementation in header:** [lmx_flashdb_callbacks.h:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fstorage_extra%2Fconfig%2Flmx_flashdb_callbacks.h&lang=en#line-7) · [LMX adapter: db.lm2:15634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15634)

  Source: [lmx_flashdb_callbacks.h:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fstorage_extra%2Fconfig%2Flmx_flashdb_callbacks.h&lang=en#line-6) · [LMX adapter: db.lm2:15634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15634) · [lmx_flashdb_callbacks.h:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fstorage_extra%2Fconfig%2Flmx_flashdb_callbacks.h&lang=en#line-7) · [LMX adapter: db.lm2:15634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15634)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_7623fd8e8d7d9abc).

  <a id="reading-method-capi_7623fd8e8d7d9abc"></a>

  [Explore: How a key-value store finds data by name](../read.html?doc=html/reading/key-value.en.md&lang=en)

<a id="purpose-storage"></a>
## Storage opening and options

KVDB stores key–value pairs; TSDB stores timestamped records. Initialize each store with its settings and shut it down with the matching operation; CRC supports record integrity.

| Arguments | Meaning and use |
| --- | --- |
| `db`, `blob`, `key`, `kv`, `tsl` | A FlashDB database, key or current iterator record. A blob describes variable-length data and its available buffer. |
| `name`, `path`, `value_buf`, `buf_len`, `buf`, `size`, `default_kv`, `max_len` | A value and its buffer, initial key/value pairs or the store name/path. max_len bounds a TSDB record’s length. |
| `user_data`, `cmd`, `arg`, `get_time`, `status`, `from`, `to`, `timestamp` | Iteration, locking and time callbacks with user data. from/to select a timestamp range, status is the log-record state, and cmd/arg carries a control request. |

- [`db.flash\fdb_blob_make`](../../docs/core_catalog/bindings/db.lm2#L15615)

  blob API

  **Result:** new blob object

  **Call shape [`fdb_blob_make`](../../docs/core_catalog/bindings/db.lm2#L15615):**

  ```lm2
  db.flash\flashdb\fdb_blob_make(input_blob input_value_buf input_buf_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Make a blob object.

  </details>

  **C implementation:** [fdb_utils.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_utils.c&lang=en#line-221)

  Source: [fdb_utils.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_utils.c&lang=en#line-212) · [flashdb.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-44) · [LMX adapter: db.lm2:15604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15604)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_4a16a46d0f1341e9).

  <a id="reading-method-capi_4a16a46d0f1341e9"></a>

  [Explore: How a key-value store finds data by name](../read.html?doc=html/reading/key-value.en.md&lang=en)

- [`db.flash\fdb_calc_crc32`](../../docs/core_catalog/bindings/db.lm2#L15973)

  fdb_utils.c

  **Result:** calculated CRC32 value

  **Call shape [`fdb_calc_crc32`](../../docs/core_catalog/bindings/db.lm2#L15973):**

  ```lm2
  db.flash\flashdb\fdb_calc_crc32(input_crc input_buf input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Calculate the CRC32 value of a memory buffer.

  </details>

  **C implementation:** [fdb_utils.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_utils.c&lang=en#line-77)

  Source: [fdb_utils.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_utils.c&lang=en#line-68) · [flashdb.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-73) · [LMX adapter: db.lm2:15962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15962)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_53cb14645e095a52).

  <a id="reading-method-capi_53cb14645e095a52"></a>

  [Explore: How a key-value store finds data by name](../read.html?doc=html/reading/key-value.en.md&lang=en)

- [`db.flash\fdb_kv_del`](../../docs/core_catalog/bindings/db.lm2#L15670)

  Delete an KV.

  **Result:** result

  **Call shape [`fdb_kv_del`](../../docs/core_catalog/bindings/db.lm2#L15670):**

  ```lm2
  db.flash\flashdb\fdb_kv_del(input_db input_key)
  ```

  **C implementation:** [fdb_kvdb.c:1337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1337)

  Source: [fdb_kvdb.c:1329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1329) · [flashdb.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-53) · [LMX adapter: db.lm2:15661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15661)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_98e496e51cb69bb3).

  <a id="reading-method-capi_98e496e51cb69bb3"></a>

  [Explore: How a key-value store finds data by name](../read.html?doc=html/reading/key-value.en.md&lang=en)

- [`db.flash\fdb_kv_print`](../../docs/core_catalog/bindings/db.lm2#L15566)

  Print all KV.

  **Call shape [`fdb_kv_print`](../../docs/core_catalog/bindings/db.lm2#L15566):**

  ```lm2
  db.flash\flashdb\fdb_kv_print(input_db)
  ```

  **C implementation:** [fdb_kvdb.c:1553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1553)

  Source: [fdb_kvdb.c:1548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1548) · [flashdb.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-57) · [LMX adapter: db.lm2:15561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15561)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_d2bff7ccd8c25c97).

  <a id="reading-method-capi_d2bff7ccd8c25c97"></a>

  [Explore: How a key-value store finds data by name](../read.html?doc=html/reading/key-value.en.md&lang=en)

- [`db.flash\fdb_kv_to_blob`](../../docs/core_catalog/bindings/db.lm2#L15656)

  Convert the KV object to blob object

  **Result:** new blob object

  **Call shape [`fdb_kv_to_blob`](../../docs/core_catalog/bindings/db.lm2#L15656):**

  ```lm2
  db.flash\flashdb\fdb_kv_to_blob(input_kv input_blob)
  ```

  **C implementation:** [fdb_kvdb.c:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-743)

  Source: [fdb_kvdb.c:735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-735) · [flashdb.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-55) · [LMX adapter: db.lm2:15647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15647)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_c205c0f8b5997740).

  <a id="reading-method-capi_c205c0f8b5997740"></a>

  [Explore: How a key-value store finds data by name](../read.html?doc=html/reading/key-value.en.md&lang=en)

- [`db.flash\fdb_kvdb_check`](../../docs/core_catalog/bindings/db.lm2#L15550)

  The database inergrity check

  **Result:** result, FDB_NO_ERR: check OK

  **Call shape [`fdb_kvdb_check`](../../docs/core_catalog/bindings/db.lm2#L15550):**

  ```lm2
  db.flash\flashdb\fdb_kvdb_check(input_db)
  ```

  **C implementation:** [fdb_kvdb.c:2003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-2003)

  Source: [fdb_kvdb.c:1996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1996) · [flashdb.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-37) · [LMX adapter: db.lm2:15536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15536)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_779431ee1686438b).

  <a id="reading-method-capi_779431ee1686438b"></a>

  [Explore: How a key-value store finds data by name](../read.html?doc=html/reading/key-value.en.md&lang=en)

- [`db.flash\fdb_kvdb_control`](../../docs/core_catalog/bindings/db.lm2#L15805)

  This function will get or set some options of the database

  **Call shape [`fdb_kvdb_control`](../../docs/core_catalog/bindings/db.lm2#L15805):**

  ```lm2
  db.flash\flashdb\fdb_kvdb_control(input_db input_cmd input_arg)
  ```

  **C implementation:** [fdb_kvdb.c:1743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1743)

  Source: [fdb_kvdb.c:1736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1736) · [flashdb.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-36) · [LMX adapter: db.lm2:15796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15796)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_a5f7f34f4267829a).

  <a id="reading-method-capi_a5f7f34f4267829a"></a>

  [Explore: How a key-value store finds data by name](../read.html?doc=html/reading/key-value.en.md&lang=en)

- [`db.flash\fdb_kvdb_deinit`](../../docs/core_catalog/bindings/db.lm2#L15557)

  The KV database initialization.

  **Result:** result

  **Call shape [`fdb_kvdb_deinit`](../../docs/core_catalog/bindings/db.lm2#L15557):**

  ```lm2
  db.flash\flashdb\fdb_kvdb_deinit(input_db)
  ```

  **C implementation:** [fdb_kvdb.c:1906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1906)

  Source: [fdb_kvdb.c:1899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1899) · [flashdb.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-38) · [LMX adapter: db.lm2:15536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15536)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_6806010c766cf349).

  <a id="reading-method-capi_6806010c766cf349"></a>

  [Explore: How a key-value store finds data by name](../read.html?doc=html/reading/key-value.en.md&lang=en)

- [`db.flash\fdb_kvdb_init`](../../docs/core_catalog/bindings/db.lm2#L15717)

  FlashDB database API

  **Result:** result

  **Call shape [`fdb_kvdb_init`](../../docs/core_catalog/bindings/db.lm2#L15717):**

  ```lm2
  db.flash\flashdb\fdb_kvdb_init(input_db input_name input_path input_default_kv input_user_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The KV database initialization.

  </details>

  **C implementation:** [fdb_kvdb.c:1811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1811)

  Source: [fdb_kvdb.c:1800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1800) · [flashdb.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-33) · [LMX adapter: db.lm2:15703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15703)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_8a77e48d180e5fbd).

  <a id="reading-method-capi_8a77e48d180e5fbd"></a>

  [Explore: How a key-value store finds data by name](../read.html?doc=html/reading/key-value.en.md&lang=en)

- [`db.flash\fdb_tsdb_control`](../../docs/core_catalog/bindings/db.lm2#L15943)

  This function will get or set some options of the database

  **Call shape [`fdb_tsdb_control`](../../docs/core_catalog/bindings/db.lm2#L15943):**

  ```lm2
  db.flash\flashdb\fdb_tsdb_control(input_db input_cmd input_arg)
  ```

  **C implementation:** [fdb_tsdb.c:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-940)

  Source: [fdb_tsdb.c:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-933) · [flashdb.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-41) · [LMX adapter: db.lm2:15934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15934)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_53d690312f4cd225).

  <a id="reading-method-capi_53d690312f4cd225"></a>

  [Explore: How a key-value store finds data by name](../read.html?doc=html/reading/key-value.en.md&lang=en)

- [`db.flash\fdb_tsdb_deinit`](../../docs/core_catalog/bindings/db.lm2#L15578)

  The time series database deinitialization.

  **Result:** result

  **Call shape [`fdb_tsdb_deinit`](../../docs/core_catalog/bindings/db.lm2#L15578):**

  ```lm2
  db.flash\flashdb\fdb_tsdb_deinit(input_db)
  ```

  **C implementation:** [fdb_tsdb.c:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-1114)

  Source: [fdb_tsdb.c:1107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-1107) · [flashdb.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-42) · [LMX adapter: db.lm2:15571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15571)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_f2202867f1de65bf).

  <a id="reading-method-capi_f2202867f1de65bf"></a>

  [Explore: How a key-value store finds data by name](../read.html?doc=html/reading/key-value.en.md&lang=en)

- [`db.flash\fdb_tsdb_init`](../../docs/core_catalog/bindings/db.lm2#L15826)

  The time series database initialization.

  **Result:** result

  **Call shape [`fdb_tsdb_init`](../../docs/core_catalog/bindings/db.lm2#L15826):**

  ```lm2
  db.flash\flashdb\fdb_tsdb_init(input_db input_name input_path input_get_time input_max_len input_user_data)
  ```

  **C implementation:** [fdb_tsdb.c:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-1020)

  Source: [fdb_tsdb.c:1008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-1008) · [flashdb.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-39) · [LMX adapter: db.lm2:15810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15810)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_ca803d6e3eef0857).

  <a id="reading-method-capi_ca803d6e3eef0857"></a>

  [Explore: How a key-value store finds data by name](../read.html?doc=html/reading/key-value.en.md&lang=en)

- [`db.flash\fdb_tsl_append`](../../docs/core_catalog/bindings/db.lm2#L15840)

  Time series log API like a TSDB

  **Result:** result

  **Call shape [`fdb_tsl_append`](../../docs/core_catalog/bindings/db.lm2#L15840):**

  ```lm2
  db.flash\flashdb\fdb_tsl_append(input_db input_blob)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Append a new log to TSDB.

  </details>

  **C implementation:** [fdb_tsdb.c:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-509)

  Source: [fdb_tsdb.c:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-501) · [flashdb.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-61) · [LMX adapter: db.lm2:15831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15831)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_623cac68d2242bb3).

  <a id="reading-method-capi_623cac68d2242bb3"></a>

  [Explore: How a key-value store finds data by name](../read.html?doc=html/reading/key-value.en.md&lang=en)

- [`db.flash\fdb_tsl_append_with_ts`](../../docs/core_catalog/bindings/db.lm2#L15857)

  Append a new log to TSDB with specific timestamp.

  **Result:** result

  **Call shape [`fdb_tsl_append_with_ts`](../../docs/core_catalog/bindings/db.lm2#L15857):**

  ```lm2
  db.flash\flashdb\fdb_tsl_append_with_ts(input_db input_blob input_timestamp)
  ```

  **C implementation:** [fdb_tsdb.c:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-533)

  Source: [fdb_tsdb.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-525) · [flashdb.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-63) · [LMX adapter: db.lm2:15845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15845)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_6bd71d10c64285be).

  <a id="reading-method-capi_6bd71d10c64285be"></a>

  [Explore: How a key-value store finds data by name](../read.html?doc=html/reading/key-value.en.md&lang=en)

- [`db.flash\fdb_tsl_clean`](../../docs/core_catalog/bindings/db.lm2#L15599)

  Clean all the data in the TSDB.

  **Call shape [`fdb_tsl_clean`](../../docs/core_catalog/bindings/db.lm2#L15599):**

  ```lm2
  db.flash\flashdb\fdb_tsl_clean(input_db)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: It's DANGEROUS. This operation is not reversible.

  </details>

  **C implementation:** [fdb_tsdb.c:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-926)

  Source: [fdb_tsdb.c:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-919) · [flashdb.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-70) · [LMX adapter: db.lm2:15594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15594)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_ab0d367b26e8894d).

  <a id="reading-method-capi_ab0d367b26e8894d"></a>

  [Explore: How a key-value store finds data by name](../read.html?doc=html/reading/key-value.en.md&lang=en)

- [`db.flash\fdb_tsl_max_blob_count`](../../docs/core_catalog/bindings/db.lm2#L15590)

  Get the maximum number of blobs that a TSL can hold, assuming all blobs are max_len (or FDB_TSDB_FIXED_BLOB_SIZE if defined).

  **Result:** the database capacity

  **Call shape [`fdb_tsl_max_blob_count`](../../docs/core_catalog/bindings/db.lm2#L15590):**

  ```lm2
  db.flash\flashdb\fdb_tsl_max_blob_count(input_db)
  ```

  <a id="worked-capi_f546146fef060058"></a>
  **LMX example · `fdb_tsl_max_blob_count`**

  A log receives one reading per minute. Check whether its total capacity covers a day if each reading uses the maximum allowed space.

  ```lm2
  size_t:
      minutes := 1440, capacity := db.flash\flashdb\fdb_tsl_max_blob_count(logStore)
  fullDay :int (capacity >= minutes)
  ```

  One day requires 1,440 entries. The capacity estimate covers the entire log, including space already in use.

  **C implementation:** [fdb_tsdb.c:814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-814)

  Source: [fdb_tsdb.c:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-807) · [flashdb.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-68) · [LMX adapter: db.lm2:15582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15582)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_f546146fef060058).

  <a id="reading-method-capi_f546146fef060058"></a>

  [Explore: How a key-value store finds data by name](../read.html?doc=html/reading/key-value.en.md&lang=en)

- [`db.flash\fdb_tsl_query_count`](../../docs/core_catalog/bindings/db.lm2#L15891)

  Query some TSL's count by timestamp and status.

  **Call shape [`fdb_tsl_query_count`](../../docs/core_catalog/bindings/db.lm2#L15891):**

  ```lm2
  db.flash\flashdb\fdb_tsl_query_count(input_db input_from input_to input_status)
  ```

  **C implementation:** [fdb_tsdb.c:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-790)

  Source: [fdb_tsdb.c:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-782) · [flashdb.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-67) · [LMX adapter: db.lm2:15880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15880)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_bd98824c7c76f034).

  <a id="reading-method-capi_bd98824c7c76f034"></a>

  [Explore: How a key-value store finds data by name](../read.html?doc=html/reading/key-value.en.md&lang=en)

- [`db.flash\fdb_tsl_to_blob`](../../docs/core_catalog/bindings/db.lm2#L15957)

  Convert the TSL object to blob object

  **Result:** new blob object

  **Call shape [`fdb_tsl_to_blob`](../../docs/core_catalog/bindings/db.lm2#L15957):**

  ```lm2
  db.flash\flashdb\fdb_tsl_to_blob(input_tsl input_blob)
  ```

  **C implementation:** [fdb_tsdb.c:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-857)

  Source: [fdb_tsdb.c:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-849) · [flashdb.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-71) · [LMX adapter: db.lm2:15948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15948)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_b78d80e43a83c1f6).

  <a id="reading-method-capi_b78d80e43a83c1f6"></a>

  [Explore: How a key-value store finds data by name](../read.html?doc=html/reading/key-value.en.md&lang=en)

<a id="example-capi_53cb14645e095a52"></a>
### LMX example · `fdb_calc_crc32`

Compute the FlashDB checksum of the nine ASCII bytes `123456789`. Start a new calculation at zero.

```lm2
RecordChecksum:
    const: bytes :@
    return: uint32_t
    run:
        initial :uint32_t 0
        count :size_t 9
        return: db.flash\flashdb\fdb_calc_crc32(initial bytes count)
```

The result is `0xCBF43926`. Use the same nine bytes when comparing the record after a read.

[`fdb_calc_crc32`](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#method-capi_53cb14645e095a52) · [Reference inputs](../../docs/core_catalog/bindings/storage_extra_flashdb.help.lm2#L57) · [Call check](../../docs/core_catalog/bindings/storage_extra_flashdb.help.lm2#L72)

**Practical examples**

- [Keep a FlashDB setting across reopenings](../../docs/core_catalog/bindings/help/storage_extra_flashdb.md#scenario-more_data_flashdb_key)
