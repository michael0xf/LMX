# Files and drivers

Files and drivers — the HDF5 library.

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)

Group: `document\hdf5`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| HDF5 | [Help](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3) | Reading and writing hierarchical datasets, multidimensional arrays and metadata. |

<a id="purpose-files"></a>
## Files and drivers

Open or create a file, perform operations, then close it. A VFD implements physical data access; VOL connects the HDF5 object interface to a selected storage implementation.

### Open files and their properties

- `document\hdf5\H5Fclear_elink_file_cache` — H5Fclear_elink_file_cache() evicts all the cached child files in the specified file's external file cache, causing them to be closed if there is nothing else holding them open.
- `document\hdf5\H5Fclose` — H5Fclose() terminates access to an HDF5 file (specified by file_id) by flushing all data to storage.
- `document\hdf5\H5Fclose_async`
- `document\hdf5\H5Fcreate` — H5Fcreate() is the primary function for creating HDF5 files; it creates a new HDF5 file with the specified name and property lists.
- `document\hdf5\H5Fcreate_async`
- `document\hdf5\H5Fflush` — H5Fflush() causes all buffers associated with a file to be immediately flushed to storage without removing the data from the cache.
- `document\hdf5\H5Fflush_async`
- `document\hdf5\H5Fformat_convert`
- `document\hdf5\H5Fget_access_plist` — H5Fget_access_plist() returns the file access property list identifier of the specified file.
- `document\hdf5\H5Fget_create_plist`
- `document\hdf5\H5Fget_dset_no_attrs_hint` — H5Fget_dset_no_attrs_hint() retrieves the no dataset attributes hint setting for the file specified by the file identifier file_id.
- `document\hdf5\H5Fget_eoa` — H5Fget_eoa() retrieves the file's EOA and returns it in the parameter eoa.
- `document\hdf5\H5Fget_file_image` — H5Fget_file_image() retrieves a copy of the image of an existing, open file.
- `document\hdf5\H5Fget_fileno`
- `document\hdf5\H5Fget_filesize` — H5Fget_filesize() returns the size of the HDF5 file specified by file_id.
- `document\hdf5\H5Fget_free_sections` — H5Fget_free_sections() retrieves free-space section information for the free-space manager with type that is associated with file file_id.
- `document\hdf5\H5Fget_freespace` — Returns the amount of free space in a file (in bytes)
- `document\hdf5\H5Fget_info1`
- `document\hdf5\H5Fget_info2` — H5Fget_info2() returns global information for the file associated with the object identifier obj_id in the H5F_info2_t struct named file_info.
- `document\hdf5\H5Fget_intent` — Determines the read/write or read-only status of a file
- `document\hdf5\H5Fget_mdc_config`
- `document\hdf5\H5Fget_mdc_hit_rate` — H5Fget_mdc_hit_rate() queries the metadata cache of the target file to obtain its hit rate \TText{(cache hits / (cache hits + cache misses))} since the last time hit rate statistics were reset.
- `document\hdf5\H5Fget_mdc_image_info` — Obtains information about a cache image if it exists
- `document\hdf5\H5Fget_mdc_logging_status` — Gets the current metadata cache logging status
- `document\hdf5\H5Fget_mdc_size` — H5Fget_mdc_size() queries the metadata cache of the target file for the desired size information, and returns this information in the locations indicated by the pointer parameters.
- `document\hdf5\H5Fget_metadata_read_retry_info` — H5Fget_metadata_read_retry_info() retrieves information regarding the number of read retries for metadata entries with checksum for the file file_id.
- `document\hdf5\H5Fget_mpi_atomicity` — H5Fget_mpi_atomicity() retrieves the current consistency semantics mode for data access for the file file_id.
- `document\hdf5\H5Fget_name` — H5Fget_name() retrieves the name of the file to which the object obj_id belongs.
- `document\hdf5\H5Fget_obj_count` — Returns the number of open object identifiers for an open file
- `document\hdf5\H5Fget_obj_ids` — Returns a list of open object identifiers
- `document\hdf5\H5Fget_page_buffering_stats` — H5Fget_page_buffering_stats() retrieves page buffering statistics such as the number of metadata and raw data accesses (accesses), hits (hits), misses (misses), evictions (evictions), and accesses that bypass the page buffer (bypasses).
- `document\hdf5\H5Fget_vfd_handle` — Returns pointer to the file handle from the virtual file driver
- `document\hdf5\H5Fincrement_filesize` — H5Fincrement_filesize() sets the file's EOA to the maximum of (EOA, EOF) + increment.
- `document\hdf5\H5Fis_accessible` — H5Fis_accessible() checks if the file specified by container_name can be opened with the file access property list fapl_id.
- `document\hdf5\H5Fis_hdf5`
- `document\hdf5\H5Fmount` — H5Fmount() mounts the file specified by child onto the object specified by loc and name using the mount properties plist If the object specified by loc is a dataset, named datatype or attribute, then the file will be mounted at the location where the attribute, dataset, or named datatype is attached.
- `document\hdf5\H5Fopen` — H5Fopen() is the primary function for accessing existing HDF5 files.
- `document\hdf5\H5Fopen_async`
- `document\hdf5\H5Freopen` — H5Freopen() returns a new file identifier for an already-open HDF5 file, as specified by file_id.
- `document\hdf5\H5Freopen_async`
- `document\hdf5\H5Freset_mdc_hit_rate_stats` — Resets hit rate statistics counters for the target file
- `document\hdf5\H5Freset_page_buffering_stats` — H5Freset_page_buffering_stats() resets the page buffer statistics for a specified file identifier file_id.
- `document\hdf5\H5Fset_dset_no_attrs_hint` — H5Fset_dset_no_attrs_hint() sets the no dataset attributes hint setting for the file specified by the file identifier file_id.
- `document\hdf5\H5Fset_latest_format`
- `document\hdf5\H5Fset_libver_bounds` — H5Fset_libver_bounds() enables the switch of version bounds setting for an open file associated with file_id.
- `document\hdf5\H5Fset_mdc_config` — H5Fset_mdc_config() attempts to configure the file's metadata cache according configuration supplied in config_ptr.
- `document\hdf5\H5Fset_mpi_atomicity` — Sets the MPI atomicity mode
- `document\hdf5\H5Fstart_mdc_logging` — Starts logging metadata cache events if logging was previously enabled
- `document\hdf5\H5Fstart_swmr_write` — H5Fstart_swmr_write() will activate SWMR writing mode for a file associated with file_id.
- `document\hdf5\H5Fstop_mdc_logging` — Stops logging metadata cache events if logging was previously enabled and is currently ongoing
- `document\hdf5\H5Funmount` — Un-mounts an HDF5 file
- `document\hdf5\H5free_memory` — H5free_memory() frees the memory that has been allocated by the caller with H5allocate_memory() or by the HDF5 library on behalf of the caller.

### File drivers

- `document\hdf5\H5FDalloc`
- `document\hdf5\H5FDclose`
- `document\hdf5\H5FDcmp`
- `document\hdf5\H5FDctl`
- `document\hdf5\H5FDdelete`
- `document\hdf5\H5FDdriver_query` — Allows querying a VFD ID for features before the file is opened
- `document\hdf5\H5FDflush`
- `document\hdf5\H5FDfree`
- `document\hdf5\H5FDget_eoa`
- `document\hdf5\H5FDget_eof`
- `document\hdf5\H5FDget_vfd_handle`
- `document\hdf5\H5FDis_driver_registered_by_name`
- `document\hdf5\H5FDis_driver_registered_by_value`
- `document\hdf5\H5FDlock`
- `document\hdf5\H5FDonion_get_revision_count` — H5FDonion_get_revision_count() returns the number of revisions for an onion file.
- `document\hdf5\H5FDopen`
- `document\hdf5\H5FDquery`
- `document\hdf5\H5FDread`
- `document\hdf5\H5FDread_from_selection`
- `document\hdf5\H5FDread_selection`
- `document\hdf5\H5FDread_vector`
- `document\hdf5\H5FDread_vector_from_selection`
- `document\hdf5\H5FDregister`
- `document\hdf5\H5FDset_eoa`
- `document\hdf5\H5FDsubfiling_get_file_mapping` — H5FDsubfiling_get_file_mapping() retrieves the names of all physical subfiles that collectively make up a logical HDF5 file using the subfiling Virtual File Driver (VFD).
- `document\hdf5\H5FDtruncate`
- `document\hdf5\H5FDunlock`
- `document\hdf5\H5FDunregister`
- `document\hdf5\H5FDwrite`
- `document\hdf5\H5FDwrite_from_selection`
- `document\hdf5\H5FDwrite_selection`
- `document\hdf5\H5FDwrite_vector`
- `document\hdf5\H5FDwrite_vector_from_selection`
- `document\hdf5\H5Fdelete` — H5Fdelete() deletes an HDF5 file filename with a file access property list fapl_id.

### Forwarding data operations to connectors

- `document\hdf5\H5VLattr_close`
- `document\hdf5\H5VLattr_create`
- `document\hdf5\H5VLattr_get`
- `document\hdf5\H5VLattr_open`
- `document\hdf5\H5VLattr_optional`
- `document\hdf5\H5VLattr_optional_op`
- `document\hdf5\H5VLattr_read`
- `document\hdf5\H5VLattr_specific`
- `document\hdf5\H5VLattr_write`
- `document\hdf5\H5VLblob_get`
- `document\hdf5\H5VLblob_optional`
- `document\hdf5\H5VLblob_put`
- `document\hdf5\H5VLblob_specific`
- `document\hdf5\H5VLdataset_close`
- `document\hdf5\H5VLdataset_create`
- `document\hdf5\H5VLdataset_get`
- `document\hdf5\H5VLdataset_open`
- `document\hdf5\H5VLdataset_optional`
- `document\hdf5\H5VLdataset_optional_op`
- `document\hdf5\H5VLdataset_read`
- `document\hdf5\H5VLdataset_specific`
- `document\hdf5\H5VLdataset_write`
- `document\hdf5\H5VLdatatype_close`
- `document\hdf5\H5VLdatatype_commit`
- `document\hdf5\H5VLdatatype_get`
- `document\hdf5\H5VLdatatype_open`
- `document\hdf5\H5VLdatatype_optional`
- `document\hdf5\H5VLdatatype_optional_op`
- `document\hdf5\H5VLdatatype_specific`

### Forwarding file and tree operations

- `document\hdf5\H5VLfile_close`
- `document\hdf5\H5VLfile_create`
- `document\hdf5\H5VLfile_get`
- `document\hdf5\H5VLfile_open`
- `document\hdf5\H5VLfile_optional`
- `document\hdf5\H5VLfile_optional_op`
- `document\hdf5\H5VLfile_specific`
- `document\hdf5\H5VLgroup_close`
- `document\hdf5\H5VLgroup_create`
- `document\hdf5\H5VLgroup_get`
- `document\hdf5\H5VLgroup_open`
- `document\hdf5\H5VLgroup_optional`
- `document\hdf5\H5VLgroup_optional_op`
- `document\hdf5\H5VLgroup_specific`
- `document\hdf5\H5VLlink_copy`
- `document\hdf5\H5VLlink_create`
- `document\hdf5\H5VLlink_get`
- `document\hdf5\H5VLlink_move`
- `document\hdf5\H5VLlink_optional`
- `document\hdf5\H5VLlink_optional_op`
- `document\hdf5\H5VLlink_specific`
- `document\hdf5\H5VLobject`
- `document\hdf5\H5VLobject_copy`
- `document\hdf5\H5VLobject_get`
- `document\hdf5\H5VLobject_is_native` — Determines whether an object ID represents a native VOL connector object.
- `document\hdf5\H5VLobject_open`
- `document\hdf5\H5VLobject_optional`
- `document\hdf5\H5VLobject_optional_op`
- `document\hdf5\H5VLobject_specific`

### Connector registration, state and requests

- `document\hdf5\H5VLclose` — H5VLclose() closes a VOL connector identifier.
- `document\hdf5\H5VLclose_lib_context` — Closes the internal state of the HDF5 library.
- `document\hdf5\H5VLcmp_connector_cls`
- `document\hdf5\H5VLcmp_connector_info`
- `document\hdf5\H5VLconnector_info_to_str`
- `document\hdf5\H5VLconnector_str_to_info`
- `document\hdf5\H5VLcopy_connector_info`
- `document\hdf5\H5VLfind_opt_operation`
- `document\hdf5\H5VLfree_connector_info`
- `document\hdf5\H5VLfree_lib_state`
- `document\hdf5\H5VLfree_wrap_ctx`
- `document\hdf5\H5VLget_cap_flags`
- `document\hdf5\H5VLget_connector_id` — H5VLget_connector_id() retrieves the registered VOL connector identifier for the specified object identifier obj_id.
- `document\hdf5\H5VLget_connector_id_by_name` — H5VLget_connector_id_by_name() retrieves the identifier for a registered VOL connector with the name name.
- `document\hdf5\H5VLget_connector_id_by_value` — H5VLget_connector_id_by_value() retrieves the identifier for a registered VOL connector with the value connector_value.
- `document\hdf5\H5VLget_connector_name` — H5VLget_connector_name() retrieves up to size elements of the VOL name name associated with the object or file identifier id.
- `document\hdf5\H5VLget_file_type`
- `document\hdf5\H5VLget_object`
- `document\hdf5\H5VLget_value`
- `document\hdf5\H5VLget_wrap_ctx`
- `document\hdf5\H5VLinitialize`
- `document\hdf5\H5VLintrospect_get_cap_flags`
- `document\hdf5\H5VLintrospect_get_conn_cls`
- `document\hdf5\H5VLintrospect_opt_query`
- `document\hdf5\H5VLis_connector_registered_by_name` — H5VLis_connector_registered_by_name() tests whether a VOL class has been registered or not, according to the supplied connector name name.
- `document\hdf5\H5VLis_connector_registered_by_value` — H5VLis_connector_registered_by_value() tests whether a VOL class has been registered, according to the supplied connector value connector_value.
- `document\hdf5\H5VLnative_addr_to_token` — Convert a haddr_t address to a native VOL connector token
- `document\hdf5\H5VLnative_token_to_addr` — Convert a native VOL connector token to a haddr_t address
- `document\hdf5\H5VLopen_lib_context` — Opens a new internal context for the HDF5 library.
- `document\hdf5\H5VLoptional`
- `document\hdf5\H5VLquery_optional` — Determine if a VOL connector supports a particular optional callback operation.
- `document\hdf5\H5VLregister_connector` — H5VLregister_connector() registers a new VOL connector as a member of the virtual object layer class.
- `document\hdf5\H5VLregister_connector_by_name` — H5VLregister_connector_by_name() registers a new VOL connector with the name connector_name as a member of the virtual object layer class.
- `document\hdf5\H5VLregister_connector_by_value` — H5VLregister_connector_by_value() registers a new VOL connector with value connector_value as a member of the virtual object layer class.
- `document\hdf5\H5VLregister_opt_operation`
- `document\hdf5\H5VLrequest_cancel`
- `document\hdf5\H5VLrequest_free`
- `document\hdf5\H5VLrequest_notify`
- `document\hdf5\H5VLrequest_optional`
- `document\hdf5\H5VLrequest_optional_op`
- `document\hdf5\H5VLrequest_specific`
- `document\hdf5\H5VLrequest_wait`
- `document\hdf5\H5VLrestore_lib_state`
- `document\hdf5\H5VLretrieve_lib_state`
- `document\hdf5\H5VLterminate`
- `document\hdf5\H5VLtoken_cmp`
- `document\hdf5\H5VLtoken_from_str`
- `document\hdf5\H5VLtoken_to_str`
- `document\hdf5\H5VLunregister_connector` — H5VLunregister_connector() removes a VOL connector identifier from the library.
- `document\hdf5\H5VLunregister_opt_operation`
- `document\hdf5\H5VLunwrap_object`
- `document\hdf5\H5VLwrap_object`
- `document\hdf5\H5VLwrap_register` — Wrap an internal object with a "wrap context" and register an hid_t for the resulting object.

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)
