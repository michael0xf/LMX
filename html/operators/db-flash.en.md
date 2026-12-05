# Flash databases

Flash databases — the FlashDB library.

[All operator groups](../operators.en.md)

Group: `db\flash`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| FlashDB | [Help](../../docs/core_catalog/bindings/storage_extra_flashdb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3) | [Catalog](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx) |

## Contents

- [Record lookup and reading](#purpose-read)
- [Writing and deletion](#purpose-write)
- [Storage opening and options](#purpose-storage)

<a id="purpose-read"></a>
## Record lookup and reading

- [`db\flash\fdb_blob_read`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L51)
- [`db\flash\fdb_kv_get`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L55)
- [`db\flash\fdb_kv_get_blob`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L56)
- [`db\flash\fdb_kv_get_obj`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L57)
- [`db\flash\fdb_kv_iterate`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L58)
- [`db\flash\fdb_kv_iterator_init`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L59)
- [`db\flash\fdb_tsl_iter`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L76)
- [`db\flash\fdb_tsl_iter_by_time`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L77)
- [`db\flash\fdb_tsl_iter_reverse`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L78)

<a id="purpose-write"></a>
## Writing and deletion

- [`db\flash\fdb_kv_set`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L61)
- [`db\flash\fdb_kv_set_blob`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L62)
- [`db\flash\fdb_kv_set_default`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L63)
- [`db\flash\fdb_tsl_set_status`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L81)
- [`db\flash\lmx_fdb_set_callbacks`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L84)

<a id="purpose-storage"></a>
## Storage opening and options

- [`db\flash\fdb_blob_make`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L50)
- [`db\flash\fdb_calc_crc32`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L52)
- [`db\flash\fdb_kv_del`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L54)
- [`db\flash\fdb_kv_print`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L60)
- [`db\flash\fdb_kv_to_blob`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L64)
- [`db\flash\fdb_kvdb_check`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L65)
- [`db\flash\fdb_kvdb_control`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L66)
- [`db\flash\fdb_kvdb_deinit`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L67)
- [`db\flash\fdb_kvdb_init`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L68)
- [`db\flash\fdb_tsdb_control`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L69)
- [`db\flash\fdb_tsdb_deinit`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L70)
- [`db\flash\fdb_tsdb_init`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L71)
- [`db\flash\fdb_tsl_append`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L72)
- [`db\flash\fdb_tsl_append_with_ts`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L73)
- [`db\flash\fdb_tsl_clean`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L75)
- [`db\flash\fdb_tsl_max_blob_count`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L79)
- [`db\flash\fdb_tsl_query_count`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L80)
- [`db\flash\fdb_tsl_to_blob`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L82)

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

[Example and result check](../../docs/core_catalog/bindings/storage_extra_flashdb.help.lmx)

[All operator groups](../operators.en.md)
