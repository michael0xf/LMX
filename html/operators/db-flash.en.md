# Flash databases

Flash databases — the FlashDB library.

[All operator groups](../operators.en.md)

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

- `db\flash\fdb_blob_read`
- `db\flash\fdb_kv_get`
- `db\flash\fdb_kv_get_blob`
- `db\flash\fdb_kv_get_obj`
- `db\flash\fdb_kv_iterate`
- `db\flash\fdb_kv_iterator_init`
- `db\flash\fdb_tsl_iter`
- `db\flash\fdb_tsl_iter_by_time`
- `db\flash\fdb_tsl_iter_reverse`

<a id="purpose-write"></a>
## Writing and deletion

Keys are updated with values or blobs. Log records have a separate status that can be changed after processing; application callbacks provide flash access.

- `db\flash\fdb_kv_set`
- `db\flash\fdb_kv_set_blob`
- `db\flash\fdb_kv_set_default`
- `db\flash\fdb_tsl_set_status`
- `db\flash\lmx_fdb_set_callbacks`

<a id="purpose-storage"></a>
## Storage opening and options

KVDB stores key–value pairs; TSDB stores timestamped records. Initialize each store with its settings and shut it down with the matching operation; CRC supports record integrity.

- `db\flash\fdb_blob_make`
- `db\flash\fdb_calc_crc32`
- `db\flash\fdb_kv_del`
- `db\flash\fdb_kv_print`
- `db\flash\fdb_kv_to_blob`
- `db\flash\fdb_kvdb_check`
- `db\flash\fdb_kvdb_control`
- `db\flash\fdb_kvdb_deinit`
- `db\flash\fdb_kvdb_init`
- `db\flash\fdb_tsdb_control`
- `db\flash\fdb_tsdb_deinit`
- `db\flash\fdb_tsdb_init`
- `db\flash\fdb_tsl_append`
- `db\flash\fdb_tsl_append_with_ts`
- `db\flash\fdb_tsl_clean`
- `db\flash\fdb_tsl_max_blob_count`
- `db\flash\fdb_tsl_query_count`
- `db\flash\fdb_tsl_to_blob`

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
