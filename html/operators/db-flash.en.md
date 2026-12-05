# Flash databases

Flash databases — the FlashDB library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\flash`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| FlashDB | [Help](../../docs/core_catalog/bindings/storage_extra_flashdb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3) | Embedded key/value and time-series storage with CRC protection for persisted records. |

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

- [`db\flash\fdb_blob_read`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L311)
- [`db\flash\fdb_kv_get`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L351)
- [`db\flash\fdb_kv_get_blob`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L364)
- [`db\flash\fdb_kv_get_obj`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L378)
- [`db\flash\fdb_kv_iterate`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L392)
- [`db\flash\fdb_kv_iterator_init`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L405)
- [`db\flash\fdb_tsl_iter`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L619)
- [`db\flash\fdb_tsl_iter_by_time`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L633)
- [`db\flash\fdb_tsl_iter_reverse`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L649)

<a id="purpose-write"></a>
## Writing and deletion

Keys are updated with values or blobs. Log records have a separate status that can be changed after processing; application callbacks provide flash access.

| Arguments | Meaning and use |
| --- | --- |
| `db`, `key`, `tsl`, `blob` | A FlashDB database, key or current iterator record. A blob describes variable-length data and its available buffer. |
| `value` | A value and its buffer, initial key/value pairs or the store name/path. max_len bounds a TSDB record’s length. |
| `lock`, `unlock`, `status` | Iteration, locking and time callbacks with user data. from/to select a timestamp range, status is the log-record state, and cmd/arg carries a control request. |

- [`db\flash\fdb_kv_set`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L430)
- [`db\flash\fdb_kv_set_blob`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L444)
- [`db\flash\fdb_kv_set_default`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L458)
- [`db\flash\fdb_tsl_set_status`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L690)
- [`db\flash\lmx_fdb_set_callbacks`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L717)

<a id="purpose-storage"></a>
## Storage opening and options

KVDB stores key–value pairs; TSDB stores timestamped records. Initialize each store with its settings and shut it down with the matching operation; CRC supports record integrity.

| Arguments | Meaning and use |
| --- | --- |
| `db`, `blob`, `key`, `kv`, `tsl` | A FlashDB database, key or current iterator record. A blob describes variable-length data and its available buffer. |
| `name`, `path`, `value_buf`, `buf_len`, `buf`, `size`, `default_kv`, `max_len` | A value and its buffer, initial key/value pairs or the store name/path. max_len bounds a TSDB record’s length. |
| `user_data`, `cmd`, `arg`, `get_time`, `status`, `from`, `to`, `timestamp` | Iteration, locking and time callbacks with user data. from/to select a timestamp range, status is the log-record state, and cmd/arg carries a control request. |

- [`db\flash\fdb_blob_make`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L297)
- [`db\flash\fdb_calc_crc32`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L324)
- [`db\flash\fdb_kv_del`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L338)
- [`db\flash\fdb_kv_print`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L418)
- [`db\flash\fdb_kv_to_blob`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L470)
- [`db\flash\fdb_kvdb_check`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L483)
- [`db\flash\fdb_kvdb_control`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L495)
- [`db\flash\fdb_kvdb_deinit`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L509)
- [`db\flash\fdb_kvdb_init`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L521)
- [`db\flash\fdb_tsdb_control`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L537)
- [`db\flash\fdb_tsdb_deinit`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L551)
- [`db\flash\fdb_tsdb_init`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L563)
- [`db\flash\fdb_tsl_append`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L580)
- [`db\flash\fdb_tsl_append_with_ts`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L593)
- [`db\flash\fdb_tsl_clean`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L607)
- [`db\flash\fdb_tsl_max_blob_count`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L663)
- [`db\flash\fdb_tsl_query_count`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L675)
- [`db\flash\fdb_tsl_to_blob`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L704)

<a id="example-capi_53cb14645e095a52"></a>
### Example: `db\flash\fdb_calc_crc32`

Compute the standard CRC-32 of the nine ASCII bytes 123456789, starting a fresh calculation at zero.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_storage_extra_flashdb\capi_53cb14645e095a52(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_crc` | `0` — Initial CRC value for the first call. |
| `arg_buf` | An admitted readable nine-byte buffer containing ASCII 123456789. |
| `arg_size` | `9` — Byte count excluding the source terminator. |

Conditions of this example:

- The input is borrowed read-only; CRC calculation does not open or change a FlashDB database.

The example check expects: `3421780262`.

[LMX example](../../docs/core_catalog/bindings/storage_extra_flashdb.help.lmx#L52) · [LMX test](../../docs/core_catalog/bindings/storage_extra_flashdb.help.lmx#L69)

[All operator groups](../operators.en.md)
