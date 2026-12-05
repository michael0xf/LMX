# APR-util

[All operator groups](../operators.en.md) · [SQL](db-sql.en.md)

Group: `db\sql`.

<a id="library-platform-extra-apr-util"></a>
## APR-util

Companion utilities for APR include Base64 encoding with explicit destination sizing.

[Library help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) · [Operation catalog](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`db\sql\apr_dbd_check_conn`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L193) | `APU_DECLARE ( int ) apr_dbd_check_conn ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle )` |
| [`db\sql\apr_dbd_close`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L165) | `APU_DECLARE ( apr_status_t ) apr_dbd_close ( const apr_dbd_driver_t * driver , apr_dbd_t * handle )` |
| [`db\sql\apr_dbd_datum_get`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L539) | `APU_DECLARE ( apr_status_t ) apr_dbd_datum_get ( const apr_dbd_driver_t * driver , apr_dbd_row_t * row , int col , apr_dbd_type_e type , void * data )` |
| [`db\sql\apr_dbd_error`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L352) | `APU_DECLARE ( const char * ) apr_dbd_error ( const apr_dbd_driver_t * driver , apr_dbd_t * handle , int errnum )` |
| [`db\sql\apr_dbd_escape`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L363) | `APU_DECLARE ( const char * ) apr_dbd_escape ( const apr_dbd_driver_t * driver , apr_pool_t * pool , const char * string , apr_dbd_t * handle )` |
| [`db\sql\apr_dbd_get_driver`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L105) | `APU_DECLARE ( apr_status_t ) apr_dbd_get_driver ( apr_pool_t * pool , const char * name , const apr_dbd_driver_t * * driver )` |
| [`db\sql\apr_dbd_get_entry`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L330) | `APU_DECLARE ( const char * ) apr_dbd_get_entry ( const apr_dbd_driver_t * driver , apr_dbd_row_t * row , int col )` |
| [`db\sql\apr_dbd_get_name`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L340) | `APU_DECLARE ( const char * ) apr_dbd_get_name ( const apr_dbd_driver_t * driver , apr_dbd_results_t * res , int col )` |
| [`db\sql\apr_dbd_get_row`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L319) | `APU_DECLARE ( int ) apr_dbd_get_row ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_results_t * res , apr_dbd_row_t * * row , int rownum )` |
| [`db\sql\apr_dbd_init`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L93) | `APU_DECLARE ( apr_status_t ) apr_dbd_init ( apr_pool_t * pool )` |
| [`db\sql\apr_dbd_name`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L175) | `APU_DECLARE ( const char * ) apr_dbd_name ( const apr_dbd_driver_t * driver )` |
| [`db\sql\apr_dbd_native_handle`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L183) | `APU_DECLARE ( void * ) apr_dbd_native_handle ( const apr_dbd_driver_t * driver , apr_dbd_t * handle )` |
| [`db\sql\apr_dbd_num_cols`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L296) | `APU_DECLARE ( int ) apr_dbd_num_cols ( const apr_dbd_driver_t * driver , apr_dbd_results_t * res )` |
| [`db\sql\apr_dbd_num_tuples`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L306) | `APU_DECLARE ( int ) apr_dbd_num_tuples ( const apr_dbd_driver_t * driver , apr_dbd_results_t * res )` |
| [`db\sql\apr_dbd_open`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L155) | `APU_DECLARE ( apr_status_t ) apr_dbd_open ( const apr_dbd_driver_t * driver , apr_pool_t * pool , const char * params , apr_dbd_t * * handle )` |
| [`db\sql\apr_dbd_open_ex`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L140) | `APU_DECLARE ( apr_status_t ) apr_dbd_open_ex ( const apr_dbd_driver_t * driver , apr_pool_t * pool , const char * params , apr_dbd_t * * handle , const char * * error )` |
| [`db\sql\apr_dbd_pbquery`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L476) | `APU_DECLARE ( int ) apr_dbd_pbquery ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , int * nrows , apr_dbd_prepared_t * statement , const void * * args )` |
| [`db\sql\apr_dbd_pbselect`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L492) | `APU_DECLARE ( int ) apr_dbd_pbselect ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , apr_dbd_results_t * * res , apr_dbd_prepared_t * statement , int random , const void * * args )` |
| [`db\sql\apr_dbd_pquery`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L412) | `APU_DECLARE ( int ) apr_dbd_pquery ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , int * nrows , apr_dbd_prepared_t * statement , int nargs , const char * * args )` |
| [`db\sql\apr_dbd_prepare`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L395) | `APU_DECLARE ( int ) apr_dbd_prepare ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , const char * query , const char * label , apr_dbd_prepared_t * * statement )` |
| [`db\sql\apr_dbd_pselect`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L429) | `APU_DECLARE ( int ) apr_dbd_pselect ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , apr_dbd_results_t * * res , apr_dbd_prepared_t * statement , int random , int nargs , const char * * args )` |
| [`db\sql\apr_dbd_pvbquery`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L508) | `APU_DECLARE_NONSTD ( int ) apr_dbd_pvbquery ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , int * nrows , apr_dbd_prepared_t * statement , ... )` |
| [`db\sql\apr_dbd_pvbselect`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L524) | `APU_DECLARE_NONSTD ( int ) apr_dbd_pvbselect ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , apr_dbd_results_t * * res , apr_dbd_prepared_t * statement , int random , ... )` |
| [`db\sql\apr_dbd_pvquery`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L444) | `APU_DECLARE_NONSTD ( int ) apr_dbd_pvquery ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , int * nrows , apr_dbd_prepared_t * statement , ... )` |
| [`db\sql\apr_dbd_pvselect`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L460) | `APU_DECLARE_NONSTD ( int ) apr_dbd_pvselect ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , apr_dbd_results_t * * res , apr_dbd_prepared_t * statement , int random , ... )` |
| [`db\sql\apr_dbd_query`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L271) | `APU_DECLARE ( int ) apr_dbd_query ( const apr_dbd_driver_t * driver , apr_dbd_t * handle , int * nrows , const char * statement )` |
| [`db\sql\apr_dbd_select`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L286) | `APU_DECLARE ( int ) apr_dbd_select ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , apr_dbd_results_t * * res , const char * statement , int random )` |
| [`db\sql\apr_dbd_set_dbname`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L204) | `APU_DECLARE ( int ) apr_dbd_set_dbname ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , const char * name )` |
| [`db\sql\apr_dbd_transaction_end`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L235) | `APU_DECLARE ( int ) apr_dbd_transaction_end ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_transaction_t * trans )` |
| [`db\sql\apr_dbd_transaction_mode_get`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L249) | `APU_DECLARE ( int ) apr_dbd_transaction_mode_get ( const apr_dbd_driver_t * driver , apr_dbd_transaction_t * trans )` |
| [`db\sql\apr_dbd_transaction_mode_set`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L259) | `APU_DECLARE ( int ) apr_dbd_transaction_mode_set ( const apr_dbd_driver_t * driver , apr_dbd_transaction_t * trans , int mode )` |
| [`db\sql\apr_dbd_transaction_start`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L221) | `APU_DECLARE ( int ) apr_dbd_transaction_start ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , apr_dbd_transaction_t * * trans )` |

[All operator groups](../operators.en.md) · [SQL](db-sql.en.md)
