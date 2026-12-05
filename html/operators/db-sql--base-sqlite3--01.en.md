# SQLite — sqlite3/sqlite3.h: sqlite3_activate_cerod … sqlite3_strnicmp

[All operator groups](../operators.en.md) · [SQL](db-sql.en.md)

Group: `db\sql`.

<a id="library-base-sqlite3"></a>
## SQLite

Embedded SQL databases, statements, transactions and extension APIs. Finalize statements and close database handles after dependent resources are released.

[Library help](../../docs/core_catalog/bindings/base_sqlite3.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/base_sqlite3.lm3) · [Operation catalog](../../docs/core_catalog/catalog/base_sqlite3.lmx)

### Example

Read the exact version number of this SQLite snapshot.

```lmx
Examples:
    usage:
        return: int
        run:
            return: C99Direct_capi_606884d65faa1050\invoke()
```

The example check expects: `3054001`.

[Example, result check and source references](../../docs/core_catalog/bindings/base_sqlite3.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`db\sql\sqlite3_activate_cerod`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6835) | `SQLITE_API void sqlite3_activate_cerod ( const char * zPassPhrase )` |
| [`db\sql\sqlite3_aggregate_context`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6303) | Obtain Aggregate Function Context `SQLITE_API void * sqlite3_aggregate_context ( sqlite3_context * , int nBytes )` |
| [`db\sql\sqlite3_aggregate_count`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6052) | `SQLITE_API SQLITE_DEPRECATED int sqlite3_aggregate_count ( sqlite3_context * )` |
| [`db\sql\sqlite3_auto_extension`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7693) | `SQLITE_API int sqlite3_auto_extension ( void ( * xEntryPoint ) ( void ) )` |
| [`db\sql\sqlite3_autovacuum_pages`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7272) | Autovacuum Compaction Amount Callback `SQLITE_API int sqlite3_autovacuum_pages ( sqlite3 * db , unsigned int ( * ) ( void * , const char * , unsigned int , unsigned int , unsigned int ) , void * , void ( * ) ( void * ) )` |
| [`db\sql\sqlite3_backup_finish`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9843) | `SQLITE_API int sqlite3_backup_finish ( sqlite3_backup * p )` |
| [`db\sql\sqlite3_backup_init`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9836) | `SQLITE_API sqlite3_backup * sqlite3_backup_init ( sqlite3 * pDest , const char * zDestName , sqlite3 * pSource , const char * zSourceName )` |
| [`db\sql\sqlite3_backup_pagecount`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9845) | `SQLITE_API int sqlite3_backup_pagecount ( sqlite3_backup * p )` |
| [`db\sql\sqlite3_backup_remaining`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9844) | `SQLITE_API int sqlite3_backup_remaining ( sqlite3_backup * p )` |
| [`db\sql\sqlite3_backup_step`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9842) | `SQLITE_API int sqlite3_backup_step ( sqlite3_backup * p , int nPage )` |
| [`db\sql\sqlite3_bind_blob`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5058) | `SQLITE_API int sqlite3_bind_blob ( sqlite3_stmt * , int , const void * , int n , void ( * ) ( void * ) )` |
| [`db\sql\sqlite3_bind_blob64`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5059) | `SQLITE_API int sqlite3_bind_blob64 ( sqlite3_stmt * , int , const void * , sqlite3_uint64 , void ( * ) ( void * ) )` |
| [`db\sql\sqlite3_bind_double`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5061) | `SQLITE_API int sqlite3_bind_double ( sqlite3_stmt * , int , double )` |
| [`db\sql\sqlite3_bind_int`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5062) | `SQLITE_API int sqlite3_bind_int ( sqlite3_stmt * , int , int )` |
| [`db\sql\sqlite3_bind_int64`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5063) | `SQLITE_API int sqlite3_bind_int64 ( sqlite3_stmt * , int , sqlite3_int64 )` |
| [`db\sql\sqlite3_bind_null`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5064) | `SQLITE_API int sqlite3_bind_null ( sqlite3_stmt * , int )` |
| [`db\sql\sqlite3_bind_parameter_count`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5093) | Number Of SQL Parameters `SQLITE_API int sqlite3_bind_parameter_count ( sqlite3_stmt * )` |
| [`db\sql\sqlite3_bind_parameter_index`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5139) | Index Of A Parameter With A Given Name `SQLITE_API int sqlite3_bind_parameter_index ( sqlite3_stmt * , const char * zName )` |
| [`db\sql\sqlite3_bind_parameter_name`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5121) | Name Of A Host Parameter `SQLITE_API const char * sqlite3_bind_parameter_name ( sqlite3_stmt * , int )` |
| [`db\sql\sqlite3_bind_pointer`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5070) | `SQLITE_API int sqlite3_bind_pointer ( sqlite3_stmt * , int , void * , const char * , void ( * ) ( void * ) )` |
| [`db\sql\sqlite3_bind_text`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5065) | `SQLITE_API int sqlite3_bind_text ( sqlite3_stmt * , int , const char * , int , void ( * ) ( void * ) )` |
| [`db\sql\sqlite3_bind_text16`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5066) | `SQLITE_API int sqlite3_bind_text16 ( sqlite3_stmt * , int , const void * , int , void ( * ) ( void * ) )` |
| [`db\sql\sqlite3_bind_text64`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5067) | `SQLITE_API int sqlite3_bind_text64 ( sqlite3_stmt * , int , const char * , sqlite3_uint64 , void ( * ) ( void * ) , unsigned char encoding )` |
| [`db\sql\sqlite3_bind_value`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5069) | `SQLITE_API int sqlite3_bind_value ( sqlite3_stmt * , int , const sqlite3_value * )` |
| [`db\sql\sqlite3_bind_zeroblob`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5071) | `SQLITE_API int sqlite3_bind_zeroblob ( sqlite3_stmt * , int , int n )` |
| [`db\sql\sqlite3_bind_zeroblob64`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5072) | `SQLITE_API int sqlite3_bind_zeroblob64 ( sqlite3_stmt * , int , sqlite3_uint64 )` |
| [`db\sql\sqlite3_blob_bytes`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8292) | Return The Size Of An Open BLOB `SQLITE_API int sqlite3_blob_bytes ( sqlite3_blob * )` |
| [`db\sql\sqlite3_blob_close`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8276) | Close A BLOB Handle `SQLITE_API int sqlite3_blob_close ( sqlite3_blob * )` |
| [`db\sql\sqlite3_blob_open`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8220) | Open A BLOB For Incremental I/O `SQLITE_API int sqlite3_blob_open ( sqlite3 * , const char * zDb , const char * zTable , const char * zColumn , sqlite3_int64 iRow , int flags , sqlite3_blob * * ppBlob )` |
| [`db\sql\sqlite3_blob_read`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8321) | Read Data From A BLOB Incrementally `SQLITE_API int sqlite3_blob_read ( sqlite3_blob * , void * Z , int N , int iOffset )` |
| [`db\sql\sqlite3_blob_reopen`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8253) | Move a BLOB Handle to a New Row `SQLITE_API int sqlite3_blob_reopen ( sqlite3_blob * , sqlite3_int64 )` |
| [`db\sql\sqlite3_blob_write`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8363) | Write Data Into A BLOB Incrementally `SQLITE_API int sqlite3_blob_write ( sqlite3_blob * , const void * z , int n , int iOffset )` |
| [`db\sql\sqlite3_busy_handler`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3068) | `SQLITE_API int sqlite3_busy_handler ( sqlite3 * , int ( * ) ( void * , int ) , void * )` |
| [`db\sql\sqlite3_busy_timeout`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3091) | Set A Busy Timeout `SQLITE_API int sqlite3_busy_timeout ( sqlite3 * , int ms )` |
| [`db\sql\sqlite3_cancel_auto_extension`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7705) | `SQLITE_API int sqlite3_cancel_auto_extension ( void ( * xEntryPoint ) ( void ) )` |
| [`db\sql\sqlite3_carray_bind`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11413) | `SQLITE_API int sqlite3_carray_bind ( sqlite3_stmt * pStmt , int i , void * aData , int nData , int mFlags , void ( * xDel ) ( void * ) )` |
| [`db\sql\sqlite3_carray_bind_v2`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11404) | Bind array values to the CARRAY table-valued function `SQLITE_API int sqlite3_carray_bind_v2 ( sqlite3_stmt * pStmt , int i , void * aData , int nData , int mFlags , void ( * xDel ) ( void * ) , void * pDel )` |
| [`db\sql\sqlite3_changes`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2870) | Count The Number Of Rows Modified `SQLITE_API int sqlite3_changes ( sqlite3 * )` |
| [`db\sql\sqlite3_changes64`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2871) | `SQLITE_API sqlite3_int64 sqlite3_changes64 ( sqlite3 * )` |
| [`db\sql\sqlite3_clear_bindings`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5149) | Reset All Bindings On A Prepared Statement `SQLITE_API int sqlite3_clear_bindings ( sqlite3_stmt * )` |
| [`db\sql\sqlite3_close`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L356) | Closing A Database Connection `SQLITE_API int sqlite3_close ( sqlite3 * )` |
| [`db\sql\sqlite3_close_v2`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L357) | `SQLITE_API int sqlite3_close_v2 ( sqlite3 * )` |
| [`db\sql\sqlite3_collation_needed`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6819) | Collation Needed Callbacks `SQLITE_API int sqlite3_collation_needed ( sqlite3 * , void * , void ( * ) ( void * , sqlite3 * , int eTextRep , const char * ) )` |
| [`db\sql\sqlite3_collation_needed16`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6824) | `SQLITE_API int sqlite3_collation_needed16 ( sqlite3 * , void * , void ( * ) ( void * , sqlite3 * , int eTextRep , const void * ) )` |
| [`db\sql\sqlite3_column_blob`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5629) | `SQLITE_API const void * sqlite3_column_blob ( sqlite3_stmt * , int iCol )` |
| [`db\sql\sqlite3_column_bytes`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5636) | `SQLITE_API int sqlite3_column_bytes ( sqlite3_stmt * , int iCol )` |
| [`db\sql\sqlite3_column_bytes16`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5637) | `SQLITE_API int sqlite3_column_bytes16 ( sqlite3_stmt * , int iCol )` |
| [`db\sql\sqlite3_column_count`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5165) | Number Of Columns In A Result Set `SQLITE_API int sqlite3_column_count ( sqlite3_stmt * pStmt )` |
| [`db\sql\sqlite3_column_database_name`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5239) | Source Of Data In A Query Result `SQLITE_API const char * sqlite3_column_database_name ( sqlite3_stmt * , int )` |
| [`db\sql\sqlite3_column_database_name16`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5240) | `SQLITE_API const void * sqlite3_column_database_name16 ( sqlite3_stmt * , int )` |
| [`db\sql\sqlite3_column_decltype`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5276) | Declared Datatype Of A Query Result `SQLITE_API const char * sqlite3_column_decltype ( sqlite3_stmt * , int )` |
| [`db\sql\sqlite3_column_decltype16`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5277) | `SQLITE_API const void * sqlite3_column_decltype16 ( sqlite3_stmt * , int )` |
| [`db\sql\sqlite3_column_double`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5630) | `SQLITE_API double sqlite3_column_double ( sqlite3_stmt * , int iCol )` |
| [`db\sql\sqlite3_column_int`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5631) | `SQLITE_API int sqlite3_column_int ( sqlite3_stmt * , int iCol )` |
| [`db\sql\sqlite3_column_int64`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5632) | `SQLITE_API sqlite3_int64 sqlite3_column_int64 ( sqlite3_stmt * , int iCol )` |
| [`db\sql\sqlite3_column_name`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5194) | Column Names In A Result Set `SQLITE_API const char * sqlite3_column_name ( sqlite3_stmt * , int N )` |
| [`db\sql\sqlite3_column_name16`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5195) | `SQLITE_API const void * sqlite3_column_name16 ( sqlite3_stmt * , int N )` |
| [`db\sql\sqlite3_column_origin_name`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5243) | `SQLITE_API const char * sqlite3_column_origin_name ( sqlite3_stmt * , int )` |
| [`db\sql\sqlite3_column_origin_name16`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5244) | `SQLITE_API const void * sqlite3_column_origin_name16 ( sqlite3_stmt * , int )` |
| [`db\sql\sqlite3_column_table_name`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5241) | `SQLITE_API const char * sqlite3_column_table_name ( sqlite3_stmt * , int )` |
| [`db\sql\sqlite3_column_table_name16`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5242) | `SQLITE_API const void * sqlite3_column_table_name16 ( sqlite3_stmt * , int )` |
| [`db\sql\sqlite3_column_text`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5633) | `SQLITE_API const unsigned char * sqlite3_column_text ( sqlite3_stmt * , int iCol )` |
| [`db\sql\sqlite3_column_text16`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5634) | `SQLITE_API const void * sqlite3_column_text16 ( sqlite3_stmt * , int iCol )` |
| [`db\sql\sqlite3_column_type`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5638) | `SQLITE_API int sqlite3_column_type ( sqlite3_stmt * , int iCol )` |
| [`db\sql\sqlite3_column_value`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5635) | `SQLITE_API sqlite3_value * sqlite3_column_value ( sqlite3_stmt * , int iCol )` |
| [`db\sql\sqlite3_commit_hook`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7211) | `SQLITE_API void * sqlite3_commit_hook ( sqlite3 * , int ( * ) ( void * ) , void * )` |
| [`db\sql\sqlite3_compileoption_get`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L217) | `SQLITE_API const char * sqlite3_compileoption_get ( int N )` |
| [`db\sql\sqlite3_compileoption_used`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L216) | `SQLITE_API int sqlite3_compileoption_used ( const char * zOptName )` |
| [`db\sql\sqlite3_complete`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3005) | Determine If An SQL Statement Is Complete `SQLITE_API int sqlite3_complete ( const char * sql )` |
| [`db\sql\sqlite3_complete16`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3006) | `SQLITE_API int sqlite3_complete16 ( const void * sql )` |
| [`db\sql\sqlite3_config`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L1729) | Configuring The SQLite Library `SQLITE_API int sqlite3_config ( int , ... )` |
| [`db\sql\sqlite3_context_db_handle`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6330) | Database Connection For Functions `SQLITE_API sqlite3 * sqlite3_context_db_handle ( sqlite3_context * )` |
| [`db\sql\sqlite3_create_collation`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6769) | Define New Collating Sequences `SQLITE_API int sqlite3_create_collation ( sqlite3 * , const char * zName , int eTextRep , void * pArg , int ( * xCompare ) ( void * , int , const void * , int , const void * ) )` |
| [`db\sql\sqlite3_create_collation16`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6784) | `SQLITE_API int sqlite3_create_collation16 ( sqlite3 * , const void * zName , int eTextRep , void * pArg , int ( * xCompare ) ( void * , int , const void * , int , const void * ) )` |
| [`db\sql\sqlite3_create_collation_v2`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6776) | `SQLITE_API int sqlite3_create_collation_v2 ( sqlite3 * , const char * zName , int eTextRep , void * pArg , int ( * xCompare ) ( void * , int , const void * , int , const void * ) , void ( * xDestroy ) ( void * ) )` |
| [`db\sql\sqlite3_create_filename`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4208) | Create and Destroy VFS Filenames `SQLITE_API sqlite3_filename sqlite3_create_filename ( const char * zDatabase , const char * zJournal , const char * zWal , int nParam , const char * * azParam )` |
| [`db\sql\sqlite3_create_function`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5831) | Create Or Redefine SQL Functions `SQLITE_API int sqlite3_create_function ( sqlite3 * db , const char * zFunctionName , int nArg , int eTextRep , void * pApp , void ( * xFunc ) ( sqlite3_context * , int , sqlite3_value * * ) , void ( * xStep ) ( sqlite3_context * , int , sqlite3_value * * ) , void ( * xFinal ) ( sqlite3_context * ) )` |
| [`db\sql\sqlite3_create_function16`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5841) | `SQLITE_API int sqlite3_create_function16 ( sqlite3 * db , const void * zFunctionName , int nArg , int eTextRep , void * pApp , void ( * xFunc ) ( sqlite3_context * , int , sqlite3_value * * ) , void ( * xStep ) ( sqlite3_context * , int , sqlite3_value * * ) , void ( * xFinal ) ( sqlite3_context * ) )` |
| [`db\sql\sqlite3_create_function_v2`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5851) | `SQLITE_API int sqlite3_create_function_v2 ( sqlite3 * db , const char * zFunctionName , int nArg , int eTextRep , void * pApp , void ( * xFunc ) ( sqlite3_context * , int , sqlite3_value * * ) , void ( * xStep ) ( sqlite3_context * , int , sqlite3_value * * ) , void ( * xFinal ) ( sqlite3_context * ) , void ( * xDestroy ) ( void * ) )` |
| [`db\sql\sqlite3_create_module`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8016) | Register A Virtual Table Implementation `SQLITE_API int sqlite3_create_module ( sqlite3 * db , const char * zName , const sqlite3_module * p , void * pClientData )` |
| [`db\sql\sqlite3_create_module_v2`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8022) | `SQLITE_API int sqlite3_create_module_v2 ( sqlite3 * db , const char * zName , const sqlite3_module * p , void * pClientData , void ( * xDestroy ) ( void * ) )` |
| [`db\sql\sqlite3_create_window_function`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5862) | `SQLITE_API int sqlite3_create_window_function ( sqlite3 * db , const char * zFunctionName , int nArg , int eTextRep , void * pApp , void ( * xStep ) ( sqlite3_context * , int , sqlite3_value * * ) , void ( * xFinal ) ( sqlite3_context * ) , void ( * xValue ) ( sqlite3_context * ) , void ( * xInverse ) ( sqlite3_context * , int , sqlite3_value * * ) , void ( * xDestroy ) ( void * ) )` |
| [`db\sql\sqlite3_data_count`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5382) | Number of columns in a result set `SQLITE_API int sqlite3_data_count ( sqlite3_stmt * pStmt )` |
| [`db\sql\sqlite3_database_file_object`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4161) | Database File Corresponding To A Journal `SQLITE_API sqlite3_file * sqlite3_database_file_object ( const char * )` |
| [`db\sql\sqlite3_db_cacheflush`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10888) | Flush caches to disk mid-transaction `SQLITE_API int sqlite3_db_cacheflush ( sqlite3 * )` |
| [`db\sql\sqlite3_db_config`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L1748) | Configure database connections `SQLITE_API int sqlite3_db_config ( sqlite3 * , int op , ... )` |
| [`db\sql\sqlite3_db_filename`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7085) | Return The Filename For A Database Connection `SQLITE_API sqlite3_filename sqlite3_db_filename ( sqlite3 * db , const char * zDbName )` |
| [`db\sql\sqlite3_db_handle`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7031) | Find The Database Handle Of A Prepared Statement `SQLITE_API sqlite3 * sqlite3_db_handle ( sqlite3_stmt * )` |
| [`db\sql\sqlite3_db_mutex`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8666) | Retrieve the mutex for a database connection `SQLITE_API sqlite3_mutex * sqlite3_db_mutex ( sqlite3 * )` |
| [`db\sql\sqlite3_db_name`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7053) | Return The Schema Name For A Database Connection `SQLITE_API const char * sqlite3_db_name ( sqlite3 * db , int N )` |
| [`db\sql\sqlite3_db_readonly`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7095) | Determine if a database is read-only `SQLITE_API int sqlite3_db_readonly ( sqlite3 * db , const char * zDbName )` |
| [`db\sql\sqlite3_db_release_memory`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7417) | Free Memory Used By A Database Connection `SQLITE_API int sqlite3_db_release_memory ( sqlite3 * )` |
| [`db\sql\sqlite3_db_status`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9151) | `SQLITE_API int sqlite3_db_status ( sqlite3 * , int op , int * pCur , int * pHiwtr , int resetFlg )` |
| [`db\sql\sqlite3_db_status64`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9152) | `SQLITE_API int sqlite3_db_status64 ( sqlite3 * , int , sqlite3_int64 * , sqlite3_int64 * , int )` |
| [`db\sql\sqlite3_declare_vtab`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8102) | Declare The Schema Of A Virtual Table `SQLITE_API int sqlite3_declare_vtab ( sqlite3 * , const char * zSQL )` |
| [`db\sql\sqlite3_deserialize`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11340) | Deserialize a database `SQLITE_API int sqlite3_deserialize ( sqlite3 * db , const char * zSchema , unsigned char * pData , sqlite3_int64 szDb , sqlite3_int64 szBuf , unsigned mFlags )` |
| [`db\sql\sqlite3_drop_modules`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8042) | Remove Unnecessary Virtual Table Implementations `SQLITE_API int sqlite3_drop_modules ( sqlite3 * db , const char * * azKeep )` |
| [`db\sql\sqlite3_enable_load_extension`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7655) | Enable Or Disable Extension Loading `SQLITE_API int sqlite3_enable_load_extension ( sqlite3 * db , int onoff )` |
| [`db\sql\sqlite3_enable_shared_cache`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7387) | Enable Or Disable Shared Pager Cache `SQLITE_API int sqlite3_enable_shared_cache ( int )` |
| [`db\sql\sqlite3_errcode`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4281) | Error Codes And Messages `SQLITE_API int sqlite3_errcode ( sqlite3 * db )` |
| [`db\sql\sqlite3_errmsg`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4283) | `SQLITE_API const char * sqlite3_errmsg ( sqlite3 * )` |
| [`db\sql\sqlite3_errmsg16`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4284) | `SQLITE_API const void * sqlite3_errmsg16 ( sqlite3 * )` |
| [`db\sql\sqlite3_error_offset`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4286) | `SQLITE_API int sqlite3_error_offset ( sqlite3 * db )` |
| [`db\sql\sqlite3_errstr`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4285) | `SQLITE_API const char * sqlite3_errstr ( int )` |
| [`db\sql\sqlite3_exec`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L430) | One-Step Query Execution Interface `SQLITE_API int sqlite3_exec ( sqlite3 * , const char * sql , int ( * callback ) ( void * , int , char * * , char * * ) , void * , char * * errmsg )` |
| [`db\sql\sqlite3_expanded_sql`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4731) | `SQLITE_API char * sqlite3_expanded_sql ( sqlite3_stmt * pStmt )` |
| [`db\sql\sqlite3_expired`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6053) | `SQLITE_API SQLITE_DEPRECATED int sqlite3_expired ( sqlite3_stmt * )` |
| [`db\sql\sqlite3_extended_errcode`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4282) | `SQLITE_API int sqlite3_extended_errcode ( sqlite3 * db )` |
| [`db\sql\sqlite3_extended_result_codes`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2733) | Enable Or Disable Extended Result Codes `SQLITE_API int sqlite3_extended_result_codes ( sqlite3 * , int onoff )` |
| [`db\sql\sqlite3_file_control`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8709) | Low-Level Control Of Database Files `SQLITE_API int sqlite3_file_control ( sqlite3 * , const char * zDbName , int op , void * )` |
| [`db\sql\sqlite3_filename_database`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4140) | Translate filenames `SQLITE_API const char * sqlite3_filename_database ( sqlite3_filename )` |
| [`db\sql\sqlite3_filename_journal`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4141) | `SQLITE_API const char * sqlite3_filename_journal ( sqlite3_filename )` |
| [`db\sql\sqlite3_filename_wal`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4142) | `SQLITE_API const char * sqlite3_filename_wal ( sqlite3_filename )` |
| [`db\sql\sqlite3_finalize`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5666) | Destroy A Prepared Statement Object `SQLITE_API int sqlite3_finalize ( sqlite3_stmt * pStmt )` |
| [`db\sql\sqlite3_free`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3338) | `SQLITE_API void sqlite3_free ( void * )` |
| [`db\sql\sqlite3_free_filename`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4215) | `SQLITE_API void sqlite3_free_filename ( sqlite3_filename )` |
| [`db\sql\sqlite3_free_table`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3212) | `SQLITE_API void sqlite3_free_table ( char * * result )` |
| [`db\sql\sqlite3_get_autocommit`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7018) | Test For Auto-Commit Mode `SQLITE_API int sqlite3_get_autocommit ( sqlite3 * )` |
| [`db\sql\sqlite3_get_auxdata`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6399) | Function Auxiliary Data `SQLITE_API void * sqlite3_get_auxdata ( sqlite3_context * , int N )` |
| [`db\sql\sqlite3_get_clientdata`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6460) | Database Connection Client Data `SQLITE_API void * sqlite3_get_clientdata ( sqlite3 * , const char * )` |
| [`db\sql\sqlite3_get_table`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3204) | Convenience Routines For Running Queries `SQLITE_API int sqlite3_get_table ( sqlite3 * db , const char * zSql , char * * * pazResult , int * pnRow , int * pnColumn , char * * pzErrmsg )` |
| [`db\sql\sqlite3_global_recover`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6055) | `SQLITE_API SQLITE_DEPRECATED int sqlite3_global_recover ( void )` |
| [`db\sql\sqlite3_hard_heap_limit64`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7484) | `SQLITE_API sqlite3_int64 sqlite3_hard_heap_limit64 ( sqlite3_int64 N )` |
| [`db\sql\sqlite3_incomplete`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3007) | `SQLITE_API sqlite3_int64 sqlite3_incomplete ( const char * sql )` |
| [`db\sql\sqlite3_initialize`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L1689) | Initialize The SQLite Library `SQLITE_API int sqlite3_initialize ( void )` |
| [`db\sql\sqlite3_interrupt`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2954) | Interrupt A Long-Running Query `SQLITE_API void sqlite3_interrupt ( sqlite3 * )` |
| [`db\sql\sqlite3_is_interrupted`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2955) | `SQLITE_API int sqlite3_is_interrupted ( sqlite3 * )` |
| [`db\sql\sqlite3_keyword_check`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8829) | `SQLITE_API int sqlite3_keyword_check ( const char * , int )` |
| [`db\sql\sqlite3_keyword_count`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8827) | SQL Keyword Checking `SQLITE_API int sqlite3_keyword_count ( void )` |
| [`db\sql\sqlite3_keyword_name`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8828) | `SQLITE_API int sqlite3_keyword_name ( int , const char * * , int * )` |
| [`db\sql\sqlite3_last_insert_rowid`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2795) | Last Insert Rowid `SQLITE_API sqlite3_int64 sqlite3_last_insert_rowid ( sqlite3 * )` |
| [`db\sql\sqlite3_libversion`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L189) | `SQLITE_API const char * sqlite3_libversion ( void )` |
| [`db\sql\sqlite3_libversion_number`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L191) | `SQLITE_API int sqlite3_libversion_number ( void )` |
| [`db\sql\sqlite3_limit`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4382) | Run-time Limits `SQLITE_API int sqlite3_limit ( sqlite3 * , int id , int newVal )` |
| [`db\sql\sqlite3_load_extension`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7623) | Load An Extension `SQLITE_API int sqlite3_load_extension ( sqlite3 * db , const char * zFile , const char * zProc , char * * pzErrMsg )` |
| [`db\sql\sqlite3_log`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10041) | Error Logging Interface `SQLITE_API void sqlite3_log ( int iErrCode , const char * zFormat , ... )` |
| [`db\sql\sqlite3_malloc`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3334) | Memory Allocation Subsystem `SQLITE_API void * sqlite3_malloc ( int )` |
| [`db\sql\sqlite3_malloc64`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3335) | `SQLITE_API void * sqlite3_malloc64 ( sqlite3_uint64 )` |
| [`db\sql\sqlite3_memory_alarm`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6057) | `SQLITE_API SQLITE_DEPRECATED int sqlite3_memory_alarm ( void ( * ) ( void * , sqlite3_int64 , int ) , void * , sqlite3_int64 )` |
| [`db\sql\sqlite3_memory_highwater`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3365) | `SQLITE_API sqlite3_int64 sqlite3_memory_highwater ( int resetFlag )` |
| [`db\sql\sqlite3_memory_used`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3364) | Memory Allocator Statistics `SQLITE_API sqlite3_int64 sqlite3_memory_used ( void )` |
| [`db\sql\sqlite3_mprintf`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3254) | Formatted String Printing Functions `SQLITE_API char * sqlite3_mprintf ( const char * , ... )` |
| [`db\sql\sqlite3_msize`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3339) | `SQLITE_API sqlite3_uint64 sqlite3_msize ( void * )` |
| [`db\sql\sqlite3_mutex_alloc`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8507) | Mutexes `SQLITE_API sqlite3_mutex * sqlite3_mutex_alloc ( int )` |
| [`db\sql\sqlite3_mutex_enter`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8509) | `SQLITE_API void sqlite3_mutex_enter ( sqlite3_mutex * )` |
| [`db\sql\sqlite3_mutex_free`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8508) | `SQLITE_API void sqlite3_mutex_free ( sqlite3_mutex * )` |
| [`db\sql\sqlite3_mutex_held`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8621) | `SQLITE_API int sqlite3_mutex_held ( sqlite3_mutex * )` |
| [`db\sql\sqlite3_mutex_leave`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8511) | `SQLITE_API void sqlite3_mutex_leave ( sqlite3_mutex * )` |
| [`db\sql\sqlite3_mutex_notheld`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8622) | `SQLITE_API int sqlite3_mutex_notheld ( sqlite3_mutex * )` |
| [`db\sql\sqlite3_mutex_try`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8510) | `SQLITE_API int sqlite3_mutex_try ( sqlite3_mutex * )` |
| [`db\sql\sqlite3_next_stmt`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7162) | Find the next prepared statement `SQLITE_API sqlite3_stmt * sqlite3_next_stmt ( sqlite3 * pDb , sqlite3_stmt * pStmt )` |
| [`db\sql\sqlite3_normalized_sql`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4733) | `SQLITE_API const char * sqlite3_normalized_sql ( sqlite3_stmt * pStmt )` |
| [`db\sql\sqlite3_open`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4028) | `SQLITE_API int sqlite3_open ( const char * filename , sqlite3 * * ppDb )` |
| [`db\sql\sqlite3_open16`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4032) | `SQLITE_API int sqlite3_open16 ( const void * filename , sqlite3 * * ppDb )` |
| [`db\sql\sqlite3_open_v2`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4036) | `SQLITE_API int sqlite3_open_v2 ( const char * filename , sqlite3 * * ppDb , int flags , const char * zVfs )` |
| [`db\sql\sqlite3_os_end`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L1692) | `SQLITE_API int sqlite3_os_end ( void )` |
| [`db\sql\sqlite3_os_init`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L1691) | `SQLITE_API int sqlite3_os_init ( void )` |
| [`db\sql\sqlite3_overload_function`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8121) | Overload A Function For A Virtual Table `SQLITE_API int sqlite3_overload_function ( sqlite3 * , const char * zFuncName , int nArg )` |
| [`db\sql\sqlite3_prepare`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4644) | Compiling An SQL Statement `SQLITE_API int sqlite3_prepare ( sqlite3 * db , const char * zSql , int nByte , sqlite3_stmt * * ppStmt , const char * * pzTail )` |
| [`db\sql\sqlite3_prepare16`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4666) | `SQLITE_API int sqlite3_prepare16 ( sqlite3 * db , const void * zSql , int nByte , sqlite3_stmt * * ppStmt , const void * * pzTail )` |
| [`db\sql\sqlite3_prepare16_v2`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4673) | `SQLITE_API int sqlite3_prepare16_v2 ( sqlite3 * db , const void * zSql , int nByte , sqlite3_stmt * * ppStmt , const void * * pzTail )` |
| [`db\sql\sqlite3_prepare16_v3`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4680) | `SQLITE_API int sqlite3_prepare16_v3 ( sqlite3 * db , const void * zSql , int nByte , unsigned int prepFlags , sqlite3_stmt * * ppStmt , const void * * pzTail )` |
| [`db\sql\sqlite3_prepare_v2`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4651) | `SQLITE_API int sqlite3_prepare_v2 ( sqlite3 * db , const char * zSql , int nByte , sqlite3_stmt * * ppStmt , const char * * pzTail )` |
| [`db\sql\sqlite3_prepare_v3`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4658) | `SQLITE_API int sqlite3_prepare_v3 ( sqlite3 * db , const char * zSql , int nByte , unsigned int prepFlags , sqlite3_stmt * * ppStmt , const char * * pzTail )` |
| [`db\sql\sqlite3_preupdate_blobwrite`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11004) | `SQLITE_API int sqlite3_preupdate_blobwrite ( sqlite3 * )` |
| [`db\sql\sqlite3_preupdate_count`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11001) | `SQLITE_API int sqlite3_preupdate_count ( sqlite3 * )` |
| [`db\sql\sqlite3_preupdate_depth`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11002) | `SQLITE_API int sqlite3_preupdate_depth ( sqlite3 * )` |
| [`db\sql\sqlite3_preupdate_hook`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10987) | `SQLITE_API void * sqlite3_preupdate_hook ( sqlite3 * db , void ( * xPreUpdate ) ( void * pCtx , sqlite3 * db , int op , char const * zDb , char const * zName , sqlite3_int64 iKey1 , sqlite3_int64 iKey2 ) , void * )` |
| [`db\sql\sqlite3_preupdate_new`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11003) | `SQLITE_API int sqlite3_preupdate_new ( sqlite3 * , int , sqlite3_value * * )` |
| [`db\sql\sqlite3_preupdate_old`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11000) | `SQLITE_API int sqlite3_preupdate_old ( sqlite3 * , int , sqlite3_value * * )` |
| [`db\sql\sqlite3_profile`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3611) | `SQLITE_API SQLITE_DEPRECATED void * sqlite3_profile ( sqlite3 * , void ( * xProfile ) ( void * , const char * , sqlite3_uint64 ) , void * )` |
| [`db\sql\sqlite3_progress_handler`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3748) | `SQLITE_API void sqlite3_progress_handler ( sqlite3 * , int , int ( * ) ( void * ) , void * )` |
| [`db\sql\sqlite3_randomness`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3388) | Pseudo-Random Number Generator `SQLITE_API void sqlite3_randomness ( int N , void * P )` |
| [`db\sql\sqlite3_realloc`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3336) | `SQLITE_API void * sqlite3_realloc ( void * , int )` |
| [`db\sql\sqlite3_realloc64`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3337) | `SQLITE_API void * sqlite3_realloc64 ( void * , sqlite3_uint64 )` |
| [`db\sql\sqlite3_release_memory`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7403) | Attempt To Free Heap Memory `SQLITE_API int sqlite3_release_memory ( int )` |
| [`db\sql\sqlite3_reset`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5705) | Reset A Prepared Statement Object `SQLITE_API int sqlite3_reset ( sqlite3_stmt * pStmt )` |
| [`db\sql\sqlite3_reset_auto_extension`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7713) | Reset Automatic Extension Loading `SQLITE_API void sqlite3_reset_auto_extension ( void )` |
| [`db\sql\sqlite3_result_blob`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6636) | `SQLITE_API void sqlite3_result_blob ( sqlite3_context * , const void * , int , void ( * ) ( void * ) )` |
| [`db\sql\sqlite3_result_blob64`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6637) | `SQLITE_API void sqlite3_result_blob64 ( sqlite3_context * , const void * , sqlite3_uint64 , void ( * ) ( void * ) )` |
| [`db\sql\sqlite3_result_double`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6639) | `SQLITE_API void sqlite3_result_double ( sqlite3_context * , double )` |
| [`db\sql\sqlite3_result_error`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6640) | `SQLITE_API void sqlite3_result_error ( sqlite3_context * , const char * , int )` |
| [`db\sql\sqlite3_result_error16`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6641) | `SQLITE_API void sqlite3_result_error16 ( sqlite3_context * , const void * , int )` |
| [`db\sql\sqlite3_result_error_code`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6644) | `SQLITE_API void sqlite3_result_error_code ( sqlite3_context * , int )` |
| [`db\sql\sqlite3_result_error_nomem`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6643) | `SQLITE_API void sqlite3_result_error_nomem ( sqlite3_context * )` |
| [`db\sql\sqlite3_result_error_toobig`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6642) | `SQLITE_API void sqlite3_result_error_toobig ( sqlite3_context * )` |
| [`db\sql\sqlite3_result_int`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6645) | `SQLITE_API void sqlite3_result_int ( sqlite3_context * , int )` |
| [`db\sql\sqlite3_result_int64`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6646) | `SQLITE_API void sqlite3_result_int64 ( sqlite3_context * , sqlite3_int64 )` |
| [`db\sql\sqlite3_result_null`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6647) | `SQLITE_API void sqlite3_result_null ( sqlite3_context * )` |
| [`db\sql\sqlite3_result_pointer`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6655) | `SQLITE_API void sqlite3_result_pointer ( sqlite3_context * , void * , const char * , void ( * ) ( void * ) )` |
| [`db\sql\sqlite3_result_str`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8918) | Return A Dynamic String From an SQL Function `SQLITE_API void sqlite3_result_str ( sqlite3_context * , sqlite3_str * , int )` |
| [`db\sql\sqlite3_result_subtype`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6686) | `SQLITE_API void sqlite3_result_subtype ( sqlite3_context * , unsigned int )` |
| [`db\sql\sqlite3_result_text`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6648) | `SQLITE_API void sqlite3_result_text ( sqlite3_context * , const char * , int , void ( * ) ( void * ) )` |
| [`db\sql\sqlite3_result_text16`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6651) | `SQLITE_API void sqlite3_result_text16 ( sqlite3_context * , const void * , int , void ( * ) ( void * ) )` |
| [`db\sql\sqlite3_result_text16be`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6653) | `SQLITE_API void sqlite3_result_text16be ( sqlite3_context * , const void * , int , void ( * ) ( void * ) )` |
| [`db\sql\sqlite3_result_text16le`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6652) | `SQLITE_API void sqlite3_result_text16le ( sqlite3_context * , const void * , int , void ( * ) ( void * ) )` |
| [`db\sql\sqlite3_result_text64`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6649) | `SQLITE_API void sqlite3_result_text64 ( sqlite3_context * , const char * z , sqlite3_uint64 n , void ( * ) ( void * ) , unsigned char encoding )` |
| [`db\sql\sqlite3_result_value`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6654) | `SQLITE_API void sqlite3_result_value ( sqlite3_context * , sqlite3_value * )` |
| [`db\sql\sqlite3_result_zeroblob`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6656) | `SQLITE_API void sqlite3_result_zeroblob ( sqlite3_context * , int n )` |
| [`db\sql\sqlite3_result_zeroblob64`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6657) | `SQLITE_API int sqlite3_result_zeroblob64 ( sqlite3_context * , sqlite3_uint64 n )` |
| [`db\sql\sqlite3_rollback_hook`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7212) | `SQLITE_API void * sqlite3_rollback_hook ( sqlite3 * , void ( * ) ( void * ) , void * )` |
| [`db\sql\sqlite3_rtree_geometry_callback`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11509) | `SQLITE_API int sqlite3_rtree_geometry_callback ( sqlite3 * db , const char * zGeom , int ( * xGeom ) ( sqlite3_rtree_geometry * , int , sqlite3_rtree_dbl * , int * ) , void * pContext )` |
| [`db\sql\sqlite3_rtree_query_callback`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11535) | `SQLITE_API int sqlite3_rtree_query_callback ( sqlite3 * db , const char * zQueryFunc , int ( * xQueryFunc ) ( sqlite3_rtree_query_info * ) , void * pContext , void ( * xDestructor ) ( void * ) )` |
| [`db\sql\sqlite3_serialize`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11262) | Serialize a database `SQLITE_API unsigned char * sqlite3_serialize ( sqlite3 * db , const char * zSchema , sqlite3_int64 * piSize , unsigned int mFlags )` |
| [`db\sql\sqlite3_set_authorizer`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3491) | Compile-Time Authorization Callbacks `SQLITE_API int sqlite3_set_authorizer ( sqlite3 * , int ( * xAuth ) ( void * , int , const char * , const char * , const char * , const char * ) , void * pUserData )` |
| [`db\sql\sqlite3_set_auxdata`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6400) | `SQLITE_API void sqlite3_set_auxdata ( sqlite3_context * , int N , void * , void ( * ) ( void * ) )` |
| [`db\sql\sqlite3_set_clientdata`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6461) | `SQLITE_API int sqlite3_set_clientdata ( sqlite3 * , const char * , void * , void ( * ) ( void * ) )` |
| [`db\sql\sqlite3_set_errmsg`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4314) | Set Error Code And Message `SQLITE_API int sqlite3_set_errmsg ( sqlite3 * db , int errcode , const char * zErrMsg )` |
| [`db\sql\sqlite3_set_last_insert_rowid`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2805) | Set the Last Insert Rowid value. `SQLITE_API void sqlite3_set_last_insert_rowid ( sqlite3 * , sqlite3_int64 )` |
| [`db\sql\sqlite3_setlk_timeout`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3124) | Set the Setlk Timeout `SQLITE_API int sqlite3_setlk_timeout ( sqlite3 * , int ms , int flags )` |
| [`db\sql\sqlite3_shutdown`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L1690) | `SQLITE_API int sqlite3_shutdown ( void )` |
| [`db\sql\sqlite3_sleep`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6864) | Suspend Execution For A Short Time `SQLITE_API int sqlite3_sleep ( int )` |
| [`db\sql\sqlite3_snapshot_cmp`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11188) | Compare the ages of two snapshot handles. `SQLITE_API int sqlite3_snapshot_cmp ( sqlite3_snapshot * p1 , sqlite3_snapshot * p2 )` |
| [`db\sql\sqlite3_snapshot_free`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11161) | Destroy a snapshot `SQLITE_API void sqlite3_snapshot_free ( sqlite3_snapshot * )` |
| [`db\sql\sqlite3_snapshot_get`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11095) | Record A Database Snapshot `SQLITE_API int sqlite3_snapshot_get ( sqlite3 * db , const char * zSchema , sqlite3_snapshot * * ppSnapshot )` |
| [`db\sql\sqlite3_snapshot_open`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11144) | Start a read transaction on an historical snapshot `SQLITE_API int sqlite3_snapshot_open ( sqlite3 * db , const char * zSchema , sqlite3_snapshot * pSnapshot )` |
| [`db\sql\sqlite3_snapshot_recover`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11216) | Recover snapshots from a wal file `SQLITE_API int sqlite3_snapshot_recover ( sqlite3 * db , const char * zDb )` |
| [`db\sql\sqlite3_snprintf`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3256) | `SQLITE_API char * sqlite3_snprintf ( int , char * , const char * , ... )` |
| [`db\sql\sqlite3_soft_heap_limit`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7495) | `SQLITE_API SQLITE_DEPRECATED void sqlite3_soft_heap_limit ( int N )` |
| [`db\sql\sqlite3_soft_heap_limit64`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7483) | Impose A Limit On Heap Size `SQLITE_API sqlite3_int64 sqlite3_soft_heap_limit64 ( sqlite3_int64 N )` |
| [`db\sql\sqlite3_sourceid`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L190) | `SQLITE_API const char * sqlite3_sourceid ( void )` |
| [`db\sql\sqlite3_sql`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4730) | Retrieving Statement SQL `SQLITE_API const char * sqlite3_sql ( sqlite3_stmt * pStmt )` |
| [`db\sql\sqlite3_status`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9033) | SQLite Runtime Status `SQLITE_API int sqlite3_status ( int op , int * pCurrent , int * pHighwater , int resetFlag )` |
| [`db\sql\sqlite3_status64`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9034) | `SQLITE_API int sqlite3_status64 ( int op , sqlite3_int64 * pCurrent , sqlite3_int64 * pHighwater , int resetFlag )` |
| [`db\sql\sqlite3_step`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5361) | Evaluate An SQL Statement `SQLITE_API int sqlite3_step ( sqlite3_stmt * )` |
| [`db\sql\sqlite3_stmt_busy`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4851) | Determine If A Prepared Statement Has Been Reset `SQLITE_API int sqlite3_stmt_busy ( sqlite3_stmt * )` |
| [`db\sql\sqlite3_stmt_explain`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4830) | Change The EXPLAIN Setting For A Prepared Statement `SQLITE_API int sqlite3_stmt_explain ( sqlite3_stmt * pStmt , int eMode )` |
| [`db\sql\sqlite3_stmt_isexplain`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4795) | Query The EXPLAIN Setting For A Prepared Statement `SQLITE_API int sqlite3_stmt_isexplain ( sqlite3_stmt * pStmt )` |
| [`db\sql\sqlite3_stmt_readonly`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4783) | Determine If An SQL Statement Writes The Database `SQLITE_API int sqlite3_stmt_readonly ( sqlite3_stmt * pStmt )` |
| [`db\sql\sqlite3_stmt_scanstatus`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10826) | Prepared Statement Scan Status `SQLITE_API int sqlite3_stmt_scanstatus ( sqlite3_stmt * pStmt , int idx , int iScanStatusOp , void * pOut )` |
| [`db\sql\sqlite3_stmt_scanstatus_reset`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10855) | Zero Scan-Status Counters `SQLITE_API void sqlite3_stmt_scanstatus_reset ( sqlite3_stmt * )` |
| [`db\sql\sqlite3_stmt_scanstatus_v2`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10832) | `SQLITE_API int sqlite3_stmt_scanstatus_v2 ( sqlite3_stmt * pStmt , int idx , int iScanStatusOp , int flags , void * pOut )` |
| [`db\sql\sqlite3_stmt_status`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9324) | Prepared Statement Status `SQLITE_API int sqlite3_stmt_status ( sqlite3_stmt * , int op , int resetFlg )` |
| [`db\sql\sqlite3_str_append`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8968) | `SQLITE_API void sqlite3_str_append ( sqlite3_str * , const char * zIn , int N )` |
| [`db\sql\sqlite3_str_appendall`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8969) | `SQLITE_API void sqlite3_str_appendall ( sqlite3_str * , const char * zIn )` |
| [`db\sql\sqlite3_str_appendchar`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8970) | `SQLITE_API void sqlite3_str_appendchar ( sqlite3_str * , int N , char C )` |
| [`db\sql\sqlite3_str_appendf`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8966) | Add Content To A Dynamic String `SQLITE_API void sqlite3_str_appendf ( sqlite3_str * , const char * zFormat , ... )` |
| [`db\sql\sqlite3_str_errcode`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9003) | Status Of A Dynamic String `SQLITE_API int sqlite3_str_errcode ( sqlite3_str * )` |
| [`db\sql\sqlite3_str_finish`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8893) | Finalize A Dynamic String `SQLITE_API char * sqlite3_str_finish ( sqlite3_str * )` |
| [`db\sql\sqlite3_str_free`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8894) | `SQLITE_API void sqlite3_str_free ( sqlite3_str * )` |
| [`db\sql\sqlite3_str_length`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9004) | `SQLITE_API int sqlite3_str_length ( sqlite3_str * )` |
| [`db\sql\sqlite3_str_new`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8874) | Create A New Dynamic String Object `SQLITE_API sqlite3_str * sqlite3_str_new ( sqlite3 * )` |
| [`db\sql\sqlite3_str_reset`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8971) | `SQLITE_API void sqlite3_str_reset ( sqlite3_str * )` |
| [`db\sql\sqlite3_str_truncate`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8972) | `SQLITE_API void sqlite3_str_truncate ( sqlite3_str * , int N )` |
| [`db\sql\sqlite3_str_value`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9005) | `SQLITE_API char * sqlite3_str_value ( sqlite3_str * )` |
| [`db\sql\sqlite3_str_vappendf`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8967) | `SQLITE_API void sqlite3_str_vappendf ( sqlite3_str * , const char * zFormat , va_list )` |
| [`db\sql\sqlite3_strglob`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9995) | String Globbing `SQLITE_API int sqlite3_strglob ( const char * zGlob , const char * zStr )` |
| [`db\sql\sqlite3_stricmp`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9977) | String Comparison `SQLITE_API int sqlite3_stricmp ( const char * , const char * )` |
| [`db\sql\sqlite3_strlike`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10018) | String LIKE Matching `SQLITE_API int sqlite3_strlike ( const char * zGlob , const char * zStr , unsigned int cEsc )` |
| [`db\sql\sqlite3_strnicmp`](../../third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9978) | `SQLITE_API int sqlite3_strnicmp ( const char * , const char * , int )` |

[All operator groups](../operators.en.md) · [SQL](db-sql.en.md)
