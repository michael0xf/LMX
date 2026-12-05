# Flash databases

[All operator groups](../operators.en.md)

Group: `db\flash`.

<a id="library-storage-extra-flashdb"></a>
## flashdb

Embedded key/value and time-series storage with CRC protection for persisted records.

[Library help](../../docs/core_catalog/bindings/storage_extra_flashdb.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3) · [Operation catalog](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx)

### Example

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

[Example, result check and source references](../../docs/core_catalog/bindings/storage_extra_flashdb.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

#### `lmx_flashdb_callbacks.h`

| Operation | Reference and C signature |
| --- | --- |
| [`db\flash\lmx_fdb_set_callbacks`](../../third_party/lmx_c99_compact/extensions/storage_extra/config/lmx_flashdb_callbacks.h#L7) | `static inline void lmx_fdb_set_callbacks ( fdb_db_t db , lmx_fdb_callback lock , lmx_fdb_callback unlock )` |

#### `flashdb/inc/flashdb.h`

| Operation | Reference and C signature |
| --- | --- |
| [`db\flash\fdb_blob_make`](../../third_party/lmx_c99_compact/vendor/flashdb/inc/flashdb.h#L45) | `fdb_blob_t fdb_blob_make ( fdb_blob_t blob , const void * value_buf , size_t buf_len )` |
| [`db\flash\fdb_blob_read`](../../third_party/lmx_c99_compact/vendor/flashdb/inc/flashdb.h#L46) | `size_t fdb_blob_read ( fdb_db_t db , fdb_blob_t blob )` |
| [`db\flash\fdb_calc_crc32`](../../third_party/lmx_c99_compact/vendor/flashdb/inc/flashdb.h#L74) | `uint32_t fdb_calc_crc32 ( uint32_t crc , const void * buf , size_t size )` |
| [`db\flash\fdb_kv_del`](../../third_party/lmx_c99_compact/vendor/flashdb/inc/flashdb.h#L53) | `fdb_err_t fdb_kv_del ( fdb_kvdb_t db , const char * key )` |
| [`db\flash\fdb_kv_get`](../../third_party/lmx_c99_compact/vendor/flashdb/inc/flashdb.h#L50) | `char * fdb_kv_get ( fdb_kvdb_t db , const char * key )` |
| [`db\flash\fdb_kv_get_blob`](../../third_party/lmx_c99_compact/vendor/flashdb/inc/flashdb.h#L52) | `size_t fdb_kv_get_blob ( fdb_kvdb_t db , const char * key , fdb_blob_t blob )` |
| [`db\flash\fdb_kv_get_obj`](../../third_party/lmx_c99_compact/vendor/flashdb/inc/flashdb.h#L54) | `fdb_kv_t fdb_kv_get_obj ( fdb_kvdb_t db , const char * key , fdb_kv_t kv )` |
| [`db\flash\fdb_kv_iterate`](../../third_party/lmx_c99_compact/vendor/flashdb/inc/flashdb.h#L59) | `bool fdb_kv_iterate ( fdb_kvdb_t db , fdb_kv_iterator_t itr )` |
| [`db\flash\fdb_kv_iterator_init`](../../third_party/lmx_c99_compact/vendor/flashdb/inc/flashdb.h#L58) | `fdb_kv_iterator_t fdb_kv_iterator_init ( fdb_kvdb_t db , fdb_kv_iterator_t itr )` |
| [`db\flash\fdb_kv_print`](../../third_party/lmx_c99_compact/vendor/flashdb/inc/flashdb.h#L57) | `void fdb_kv_print ( fdb_kvdb_t db )` |
| [`db\flash\fdb_kv_set`](../../third_party/lmx_c99_compact/vendor/flashdb/inc/flashdb.h#L49) | `fdb_err_t fdb_kv_set ( fdb_kvdb_t db , const char * key , const char * value )` |
| [`db\flash\fdb_kv_set_blob`](../../third_party/lmx_c99_compact/vendor/flashdb/inc/flashdb.h#L51) | `fdb_err_t fdb_kv_set_blob ( fdb_kvdb_t db , const char * key , fdb_blob_t blob )` |
| [`db\flash\fdb_kv_set_default`](../../third_party/lmx_c99_compact/vendor/flashdb/inc/flashdb.h#L56) | `fdb_err_t fdb_kv_set_default ( fdb_kvdb_t db )` |
| [`db\flash\fdb_kv_to_blob`](../../third_party/lmx_c99_compact/vendor/flashdb/inc/flashdb.h#L55) | `fdb_blob_t fdb_kv_to_blob ( fdb_kv_t kv , fdb_blob_t blob )` |
| [`db\flash\fdb_kvdb_check`](../../third_party/lmx_c99_compact/vendor/flashdb/inc/flashdb.h#L37) | `fdb_err_t fdb_kvdb_check ( fdb_kvdb_t db )` |
| [`db\flash\fdb_kvdb_control`](../../third_party/lmx_c99_compact/vendor/flashdb/inc/flashdb.h#L36) | `void fdb_kvdb_control ( fdb_kvdb_t db , int cmd , void * arg )` |
| [`db\flash\fdb_kvdb_deinit`](../../third_party/lmx_c99_compact/vendor/flashdb/inc/flashdb.h#L38) | `fdb_err_t fdb_kvdb_deinit ( fdb_kvdb_t db )` |
| [`db\flash\fdb_kvdb_init`](../../third_party/lmx_c99_compact/vendor/flashdb/inc/flashdb.h#L34) | `fdb_err_t fdb_kvdb_init ( fdb_kvdb_t db , const char * name , const char * path , struct fdb_default_kv * default_kv , void * user_data )` |
| [`db\flash\fdb_tsdb_control`](../../third_party/lmx_c99_compact/vendor/flashdb/inc/flashdb.h#L41) | `void fdb_tsdb_control ( fdb_tsdb_t db , int cmd , void * arg )` |
| [`db\flash\fdb_tsdb_deinit`](../../third_party/lmx_c99_compact/vendor/flashdb/inc/flashdb.h#L42) | `fdb_err_t fdb_tsdb_deinit ( fdb_tsdb_t db )` |
| [`db\flash\fdb_tsdb_init`](../../third_party/lmx_c99_compact/vendor/flashdb/inc/flashdb.h#L39) | `fdb_err_t fdb_tsdb_init ( fdb_tsdb_t db , const char * name , const char * path , fdb_get_time get_time , size_t max_len , void * user_data )` |
| [`db\flash\fdb_tsl_append`](../../third_party/lmx_c99_compact/vendor/flashdb/inc/flashdb.h#L62) | `fdb_err_t fdb_tsl_append ( fdb_tsdb_t db , fdb_blob_t blob )` |
| [`db\flash\fdb_tsl_append_with_ts`](../../third_party/lmx_c99_compact/vendor/flashdb/inc/flashdb.h#L63) | `fdb_err_t fdb_tsl_append_with_ts ( fdb_tsdb_t db , fdb_blob_t blob , fdb_time_t timestamp )` |
| [`db\flash\fdb_tsl_clean`](../../third_party/lmx_c99_compact/vendor/flashdb/inc/flashdb.h#L70) | `void fdb_tsl_clean ( fdb_tsdb_t db )` |
| [`db\flash\fdb_tsl_iter`](../../third_party/lmx_c99_compact/vendor/flashdb/inc/flashdb.h#L64) | `void fdb_tsl_iter ( fdb_tsdb_t db , fdb_tsl_cb cb , void * cb_arg )` |
| [`db\flash\fdb_tsl_iter_by_time`](../../third_party/lmx_c99_compact/vendor/flashdb/inc/flashdb.h#L66) | `void fdb_tsl_iter_by_time ( fdb_tsdb_t db , fdb_time_t from , fdb_time_t to , fdb_tsl_cb cb , void * cb_arg )` |
| [`db\flash\fdb_tsl_iter_reverse`](../../third_party/lmx_c99_compact/vendor/flashdb/inc/flashdb.h#L65) | `void fdb_tsl_iter_reverse ( fdb_tsdb_t db , fdb_tsl_cb cb , void * cb_arg )` |
| [`db\flash\fdb_tsl_max_blob_count`](../../third_party/lmx_c99_compact/vendor/flashdb/inc/flashdb.h#L68) | `size_t fdb_tsl_max_blob_count ( fdb_tsdb_t db )` |
| [`db\flash\fdb_tsl_query_count`](../../third_party/lmx_c99_compact/vendor/flashdb/inc/flashdb.h#L67) | `size_t fdb_tsl_query_count ( fdb_tsdb_t db , fdb_time_t from , fdb_time_t to , fdb_tsl_status_t status )` |
| [`db\flash\fdb_tsl_set_status`](../../third_party/lmx_c99_compact/vendor/flashdb/inc/flashdb.h#L69) | `fdb_err_t fdb_tsl_set_status ( fdb_tsdb_t db , fdb_tsl_t tsl , fdb_tsl_status_t status )` |
| [`db\flash\fdb_tsl_to_blob`](../../third_party/lmx_c99_compact/vendor/flashdb/inc/flashdb.h#L71) | `fdb_blob_t fdb_tsl_to_blob ( fdb_tsl_t tsl , fdb_blob_t blob )` |

[All operator groups](../operators.en.md)
