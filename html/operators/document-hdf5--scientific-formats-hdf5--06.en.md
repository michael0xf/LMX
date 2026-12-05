# HDF5 — hdf5/src/H5VLpublic.h … hdf5/src/H5public.h

[All operator groups](../operators.en.md) · [HDF5](document-hdf5.en.md)

Group: `document\hdf5`.

<a id="library-scientific-formats-hdf5"></a>
## HDF5

Hierarchical scientific datasets distinguish dataspaces from stored arrays; a dataspace describes dimensional extents.

[Library help](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3) · [Operation catalog](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

#### `hdf5/src/H5VLpublic.h`

| Operation | Reference and C signature |
| --- | --- |
| [`document\hdf5\H5VLclose`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5VLpublic.h#L404) | H5VLclose() closes a VOL connector identifier. `H5_DLL herr_t H5VLclose ( hid_t connector_id )` |
| [`document\hdf5\H5VLget_connector_id`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5VLpublic.h#L332) | H5VLget\_connector\_id() retrieves the registered VOL connector identifier for the specified object identifier obj\_id. `H5_DLL hid_t H5VLget_connector_id ( hid_t obj_id )` |
| [`document\hdf5\H5VLget_connector_id_by_name`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5VLpublic.h#L346) | H5VLget\_connector\_id\_by\_name() retrieves the identifier for a registered VOL connector with the name name. `H5_DLL hid_t H5VLget_connector_id_by_name ( const char * name )` |
| [`document\hdf5\H5VLget_connector_id_by_value`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5VLpublic.h#L369) | H5VLget\_connector\_id\_by\_value() retrieves the identifier for a registered VOL connector with the value connector\_value. `H5_DLL hid_t H5VLget_connector_id_by_value ( H5VL_class_value_t connector_value )` |
| [`document\hdf5\H5VLget_connector_name`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5VLpublic.h#L389) | H5VLget\_connector\_name() retrieves up to size elements of the VOL name name associated with the object or file identifier id. `H5_DLL ssize_t H5VLget_connector_name ( hid_t id , char * name , size_t size )` |
| [`document\hdf5\H5VLis_connector_registered_by_name`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5VLpublic.h#L294) | H5VLis\_connector\_registered\_by\_name() tests whether a VOL class has been registered or not, according to the supplied connector name name. `H5_DLL htri_t H5VLis_connector_registered_by_name ( const char * name )` |
| [`document\hdf5\H5VLis_connector_registered_by_value`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5VLpublic.h#L317) | H5VLis\_connector\_registered\_by\_value() tests whether a VOL class has been registered, according to the supplied connector value connector\_value. `H5_DLL htri_t H5VLis_connector_registered_by_value ( H5VL_class_value_t connector_value )` |
| [`document\hdf5\H5VLobject_is_native`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5VLpublic.h#L448) | Determines whether an object ID represents a native VOL connector object. `H5_DLL herr_t H5VLobject_is_native ( hid_t obj_id , bool * is_native )` |
| [`document\hdf5\H5VLquery_optional`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5VLpublic.h#L436) | Determine if a VOL connector supports a particular optional callback operation. `H5_DLL herr_t H5VLquery_optional ( hid_t obj_id , H5VL_subclass_t subcls , int opt_type , uint64_t * flags )` |
| [`document\hdf5\H5VLregister_connector_by_name`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5VLpublic.h#L242) | H5VLregister\_connector\_by\_name() registers a new VOL connector with the name connector\_name as a member of the virtual object layer class. `H5_DLL hid_t H5VLregister_connector_by_name ( const char * connector_name , hid_t vipl_id )` |
| [`document\hdf5\H5VLregister_connector_by_value`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5VLpublic.h#L280) | H5VLregister\_connector\_by\_value() registers a new VOL connector with value connector\_value as a member of the virtual object layer class. `H5_DLL hid_t H5VLregister_connector_by_value ( H5VL_class_value_t connector_value , hid_t vipl_id )` |
| [`document\hdf5\H5VLunregister_connector`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5VLpublic.h#L422) | H5VLunregister\_connector() removes a VOL connector identifier from the library. `H5_DLL herr_t H5VLunregister_connector ( hid_t connector_id )` |

#### `hdf5/src/H5Zdevelop.h`

| Operation | Reference and C signature |
| --- | --- |
| [`document\hdf5\H5Zregister`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Zdevelop.h#L479) | `H5_DLL herr_t H5Zregister ( const void * cls )` |
| [`document\hdf5\H5Zunregister`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Zdevelop.h#L507) | H5Zunregister() unregisters the filter specified in id. `H5_DLL herr_t H5Zunregister ( H5Z_filter_t id )` |

#### `hdf5/src/H5Zpublic.h`

| Operation | Reference and C signature |
| --- | --- |
| [`document\hdf5\H5Zfilter_avail`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Zpublic.h#L309) | H5Zfilter\_avail() determines whether the filter specified in id is available to the application. `H5_DLL htri_t H5Zfilter_avail ( H5Z_filter_t id )` |
| [`document\hdf5\H5Zget_filter_info`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Zpublic.h#L366) | H5Zget\_filter\_info() retrieves information about a filter. `H5_DLL herr_t H5Zget_filter_info ( H5Z_filter_t filter , unsigned int * filter_config_flags )` |

#### `hdf5/src/H5public.h`

| Operation | Reference and C signature |
| --- | --- |
| [`document\hdf5\H5allocate_memory`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L900) | H5allocate\_memory() allocates a memory buffer of size bytes that will later be freed internally by the HDF5 library. `H5_DLL void * H5allocate_memory ( size_t size , bool clear )` |
| [`document\hdf5\H5atclose`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L566) | H5atclose() registers a callback that the HDF5 library will invoke when closing. `H5_DLL herr_t H5atclose ( H5_atclose_func_t func , void * ctx )` |
| [`document\hdf5\H5check_version`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L766) | H5check\_version() verifies that the version of the HDF5 library with which an application was compiled, as indicated by the passed parameters, matches the version of the HDF5 library against which the application is currently linked. `H5_DLL herr_t H5check_version ( unsigned majnum , unsigned minnum , unsigned relnum )` |
| [`document\hdf5\H5close`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L581) | H5close() flushes all data to disk, closes all open HDF5 objects, and cleans up all memory used by the HDF5 library. `H5_DLL herr_t H5close ( void )` |
| [`document\hdf5\H5dont_atexit`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L603) | H5dont\_atexit() indicates to the library that an atexit() cleanup routine should not be installed. `H5_DLL herr_t H5dont_atexit ( void )` |
| [`document\hdf5\H5free_memory`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L841) | H5free\_memory() frees the memory that has been allocated by the caller with H5allocate\_memory() or by the HDF5 library on behalf of the caller. `H5_DLL herr_t H5free_memory ( void * mem )` |
| [`document\hdf5\H5garbage_collect`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L626) | H5garbage\_collect() walks through all garbage collection routines of the library, freeing any unused memory. `H5_DLL herr_t H5garbage_collect ( void )` |
| [`document\hdf5\H5get_free_list_sizes`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L699) | H5get\_free\_list\_sizes() obtains the current size of the different kinds of free lists that the library uses to manage memory. `H5_DLL herr_t H5get_free_list_sizes ( size_t * reg_size , size_t * arr_size , size_t * blk_size , size_t * fac_size )` |
| [`document\hdf5\H5get_libversion`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L716) | H5get\_libversion() retrieves the major, minor, and release numbers of the version of the HDF5 library which is linked to the application. `H5_DLL herr_t H5get_libversion ( unsigned * majnum , unsigned * minnum , unsigned * relnum )` |
| [`document\hdf5\H5is_library_terminating`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L782) | H5is\_library\_terminating() queries whether the HDF5 library is in the process of shutting down. `H5_DLL herr_t H5is_library_terminating ( bool * is_terminating )` |
| [`document\hdf5\H5is_library_threadsafe`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L801) | Determines whether the HDF5 library was built with the thread-safety feature enabled `H5_DLL herr_t H5is_library_threadsafe ( bool * is_ts )` |
| [`document\hdf5\H5open`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L539) | H5open() initializes the HDF5 library. `H5_DLL herr_t H5open ( void )` |
| [`document\hdf5\H5resize_memory`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L977) | H5resize\_memory() takes a pointer to an existing buffer and resizes the buffer to match the value in size. `H5_DLL void * H5resize_memory ( void * mem , size_t size )` |
| [`document\hdf5\H5set_free_list_limits`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L679) | H5set\_free\_list\_limits() sets size limits on all types of free lists. `H5_DLL herr_t H5set_free_list_limits ( int reg_global_lim , int reg_list_lim , int arr_global_lim , int arr_list_lim , int blk_global_lim , int blk_list_lim )` |

[All operator groups](../operators.en.md) · [HDF5](document-hdf5.en.md)
