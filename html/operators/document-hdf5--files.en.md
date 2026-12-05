# Files and drivers

Files and drivers — the HDF5 library.

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\hdf5`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| HDF5 | [Help](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L50922) | Reading and writing hierarchical datasets, multidimensional arrays and metadata. |

<a id="purpose-files"></a>
## Files and drivers

Open or create a file, perform operations, then close it. A VFD implements physical data access; VOL connects the HDF5 object interface to a selected storage implementation.

### Open files and their properties

| Arguments | Meaning and use |
| --- | --- |
| `file_id`, `obj_id`, `loc_id`, `object_id` | An open HDF5 object ID. Loc_id supplies the object relative to which a name is resolved; other IDs directly select a file, dataset, attribute or group. |
| `filename`, `name` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `fapl_id`, `fcpl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `es_id` | An event set or asynchronous request; wait/cancel reports state and counts of pending/not-cancelled operations. Timeout bounds the wait as specified by HDF5. |
| `flags`, `scope`, `file_info`, `config_ptr`, `intent`, `buf_ptr`, `buf_len` | Open/flush mode, file information and cache settings. A file-image buffer is accompanied by its length. |

- [`document\hdf5\H5Fclear_elink_file_cache`](../../docs/core_catalog/bindings/document.lm2#L72820) — H5Fclear_elink_file_cache() evicts all the cached child files in the specified file's external file cache, causing them to be closed if there is nothing else holding them open.
- [`document\hdf5\H5Fclose`](../../docs/core_catalog/bindings/document.lm2#L72821) — H5Fclose() terminates access to an HDF5 file (specified by file_id) by flushing all data to storage.
- [`document\hdf5\H5Fclose_async`](../../docs/core_catalog/bindings/document.lm2#L72822)
- [`document\hdf5\H5Fcreate`](../../docs/core_catalog/bindings/document.lm2#L72823) — H5Fcreate() is the primary function for creating HDF5 files; it creates a new HDF5 file with the specified name and property lists.
- [`document\hdf5\H5Fcreate_async`](../../docs/core_catalog/bindings/document.lm2#L72824)
- [`document\hdf5\H5Fflush`](../../docs/core_catalog/bindings/document.lm2#L72826) — H5Fflush() causes all buffers associated with a file to be immediately flushed to storage without removing the data from the cache.
- [`document\hdf5\H5Fflush_async`](../../docs/core_catalog/bindings/document.lm2#L72827)
- [`document\hdf5\H5Fformat_convert`](../../docs/core_catalog/bindings/document.lm2#L72828)
- [`document\hdf5\H5Fget_access_plist`](../../docs/core_catalog/bindings/document.lm2#L72829) — H5Fget_access_plist() returns the file access property list identifier of the specified file.
- [`document\hdf5\H5Fget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L72830)
- [`document\hdf5\H5Fget_dset_no_attrs_hint`](../../docs/core_catalog/bindings/document.lm2#L72831) — H5Fget_dset_no_attrs_hint() retrieves the no dataset attributes hint setting for the file specified by the file identifier file_id.
- [`document\hdf5\H5Fget_eoa`](../../docs/core_catalog/bindings/document.lm2#L72832) — H5Fget_eoa() retrieves the file's EOA and returns it in the parameter eoa.
- [`document\hdf5\H5Fget_file_image`](../../docs/core_catalog/bindings/document.lm2#L72833) — H5Fget_file_image() retrieves a copy of the image of an existing, open file.
- [`document\hdf5\H5Fget_fileno`](../../docs/core_catalog/bindings/document.lm2#L72834)
- [`document\hdf5\H5Fget_filesize`](../../docs/core_catalog/bindings/document.lm2#L72835) — H5Fget_filesize() returns the size of the HDF5 file specified by file_id.
- [`document\hdf5\H5Fget_free_sections`](../../docs/core_catalog/bindings/document.lm2#L72836) — H5Fget_free_sections() retrieves free-space section information for the free-space manager with type that is associated with file file_id.
- [`document\hdf5\H5Fget_freespace`](../../docs/core_catalog/bindings/document.lm2#L72837) — Returns the amount of free space in a file (in bytes)
- [`document\hdf5\H5Fget_info1`](../../docs/core_catalog/bindings/document.lm2#L72838)
- [`document\hdf5\H5Fget_info2`](../../docs/core_catalog/bindings/document.lm2#L72839) — H5Fget_info2() returns global information for the file associated with the object identifier obj_id in the H5F_info2_t struct named file_info.
- [`document\hdf5\H5Fget_intent`](../../docs/core_catalog/bindings/document.lm2#L72840) — Determines the read/write or read-only status of a file
- [`document\hdf5\H5Fget_mdc_config`](../../docs/core_catalog/bindings/document.lm2#L72841)
- [`document\hdf5\H5Fget_mdc_hit_rate`](../../docs/core_catalog/bindings/document.lm2#L72842) — H5Fget_mdc_hit_rate() queries the metadata cache of the target file to obtain its hit rate \TText{(cache hits / (cache hits + cache misses))} since the last time hit rate statistics were reset.
- [`document\hdf5\H5Fget_mdc_image_info`](../../docs/core_catalog/bindings/document.lm2#L72843) — Obtains information about a cache image if it exists
- [`document\hdf5\H5Fget_mdc_logging_status`](../../docs/core_catalog/bindings/document.lm2#L72844) — Gets the current metadata cache logging status
- [`document\hdf5\H5Fget_mdc_size`](../../docs/core_catalog/bindings/document.lm2#L72845) — H5Fget_mdc_size() queries the metadata cache of the target file for the desired size information, and returns this information in the locations indicated by the pointer parameters.
- [`document\hdf5\H5Fget_metadata_read_retry_info`](../../docs/core_catalog/bindings/document.lm2#L72846) — H5Fget_metadata_read_retry_info() retrieves information regarding the number of read retries for metadata entries with checksum for the file file_id.
- [`document\hdf5\H5Fget_mpi_atomicity`](../../docs/core_catalog/bindings/document.lm2#L72847) — H5Fget_mpi_atomicity() retrieves the current consistency semantics mode for data access for the file file_id.
- [`document\hdf5\H5Fget_name`](../../docs/core_catalog/bindings/document.lm2#L72848) — H5Fget_name() retrieves the name of the file to which the object obj_id belongs.
- [`document\hdf5\H5Fget_obj_count`](../../docs/core_catalog/bindings/document.lm2#L72849) — Returns the number of open object identifiers for an open file
- [`document\hdf5\H5Fget_obj_ids`](../../docs/core_catalog/bindings/document.lm2#L72850) — Returns a list of open object identifiers
- [`document\hdf5\H5Fget_page_buffering_stats`](../../docs/core_catalog/bindings/document.lm2#L72851) — H5Fget_page_buffering_stats() retrieves page buffering statistics such as the number of metadata and raw data accesses (accesses), hits (hits), misses (misses), evictions (evictions), and accesses that bypass the page buffer (bypasses).
- [`document\hdf5\H5Fget_vfd_handle`](../../docs/core_catalog/bindings/document.lm2#L72852) — Returns pointer to the file handle from the virtual file driver
- [`document\hdf5\H5Fincrement_filesize`](../../docs/core_catalog/bindings/document.lm2#L72853) — H5Fincrement_filesize() sets the file's EOA to the maximum of (EOA, EOF) + increment.
- [`document\hdf5\H5Fis_accessible`](../../docs/core_catalog/bindings/document.lm2#L72854) — H5Fis_accessible() checks if the file specified by container_name can be opened with the file access property list fapl_id.
- [`document\hdf5\H5Fis_hdf5`](../../docs/core_catalog/bindings/document.lm2#L72855)
- [`document\hdf5\H5Fmount`](../../docs/core_catalog/bindings/document.lm2#L72856) — H5Fmount() mounts the file specified by child onto the object specified by loc and name using the mount properties plist If the object specified by loc is a dataset, named datatype or attribute, then the file will be mounted at the location where the attribute, dataset, or named datatype is attached.
- [`document\hdf5\H5Fopen`](../../docs/core_catalog/bindings/document.lm2#L72857) — H5Fopen() is the primary function for accessing existing HDF5 files.
- [`document\hdf5\H5Fopen_async`](../../docs/core_catalog/bindings/document.lm2#L72858)
- [`document\hdf5\H5Freopen`](../../docs/core_catalog/bindings/document.lm2#L72859) — H5Freopen() returns a new file identifier for an already-open HDF5 file, as specified by file_id.
- [`document\hdf5\H5Freopen_async`](../../docs/core_catalog/bindings/document.lm2#L72860)
- [`document\hdf5\H5Freset_mdc_hit_rate_stats`](../../docs/core_catalog/bindings/document.lm2#L72861) — Resets hit rate statistics counters for the target file
- [`document\hdf5\H5Freset_page_buffering_stats`](../../docs/core_catalog/bindings/document.lm2#L72862) — H5Freset_page_buffering_stats() resets the page buffer statistics for a specified file identifier file_id.
- [`document\hdf5\H5Fset_dset_no_attrs_hint`](../../docs/core_catalog/bindings/document.lm2#L72863) — H5Fset_dset_no_attrs_hint() sets the no dataset attributes hint setting for the file specified by the file identifier file_id.
- [`document\hdf5\H5Fset_latest_format`](../../docs/core_catalog/bindings/document.lm2#L72864)
- [`document\hdf5\H5Fset_libver_bounds`](../../docs/core_catalog/bindings/document.lm2#L72865) — H5Fset_libver_bounds() enables the switch of version bounds setting for an open file associated with file_id.
- [`document\hdf5\H5Fset_mdc_config`](../../docs/core_catalog/bindings/document.lm2#L72866) — H5Fset_mdc_config() attempts to configure the file's metadata cache according configuration supplied in config_ptr.
- [`document\hdf5\H5Fset_mpi_atomicity`](../../docs/core_catalog/bindings/document.lm2#L72867) — Sets the MPI atomicity mode
- [`document\hdf5\H5Fstart_mdc_logging`](../../docs/core_catalog/bindings/document.lm2#L72868) — Starts logging metadata cache events if logging was previously enabled
- [`document\hdf5\H5Fstart_swmr_write`](../../docs/core_catalog/bindings/document.lm2#L72869) — H5Fstart_swmr_write() will activate SWMR writing mode for a file associated with file_id.
- [`document\hdf5\H5Fstop_mdc_logging`](../../docs/core_catalog/bindings/document.lm2#L72870) — Stops logging metadata cache events if logging was previously enabled and is currently ongoing
- [`document\hdf5\H5Funmount`](../../docs/core_catalog/bindings/document.lm2#L72871) — Un-mounts an HDF5 file
- [`document\hdf5\H5free_memory`](../../docs/core_catalog/bindings/document.lm2#L73645) — H5free_memory() frees the memory that has been allocated by the caller with H5allocate_memory() or by the HDF5 library on behalf of the caller.

### File drivers

| Arguments | Meaning and use |
| --- | --- |
| `file_id` | An open HDF5 object ID. Loc_id supplies the object relative to which a name is resolved; other IDs directly select a file, dataset, attribute or group. |
| `name`, `filename` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `dxpl_id`, `fapl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `file`, `bufs`, `count`, `offsets`, `element_sizes`, `size`, `addr`, `buf` | A file-driver object and physical I/O ranges. Vector variants take parallel address, size and buffer arrays with a shared count. |

- [`document\hdf5\H5FDalloc`](../../docs/core_catalog/bindings/document.lm2#L72787)
- [`document\hdf5\H5FDclose`](../../docs/core_catalog/bindings/document.lm2#L72788)
- [`document\hdf5\H5FDcmp`](../../docs/core_catalog/bindings/document.lm2#L72789)
- [`document\hdf5\H5FDctl`](../../docs/core_catalog/bindings/document.lm2#L72790)
- [`document\hdf5\H5FDdelete`](../../docs/core_catalog/bindings/document.lm2#L72791)
- [`document\hdf5\H5FDdriver_query`](../../docs/core_catalog/bindings/document.lm2#L72792) — Allows querying a VFD ID for features before the file is opened
- [`document\hdf5\H5FDflush`](../../docs/core_catalog/bindings/document.lm2#L72793)
- [`document\hdf5\H5FDfree`](../../docs/core_catalog/bindings/document.lm2#L72794)
- [`document\hdf5\H5FDget_eoa`](../../docs/core_catalog/bindings/document.lm2#L72795)
- [`document\hdf5\H5FDget_eof`](../../docs/core_catalog/bindings/document.lm2#L72796)
- [`document\hdf5\H5FDget_vfd_handle`](../../docs/core_catalog/bindings/document.lm2#L72797)
- [`document\hdf5\H5FDis_driver_registered_by_name`](../../docs/core_catalog/bindings/document.lm2#L72798)
- [`document\hdf5\H5FDis_driver_registered_by_value`](../../docs/core_catalog/bindings/document.lm2#L72799)
- [`document\hdf5\H5FDlock`](../../docs/core_catalog/bindings/document.lm2#L72800)
- [`document\hdf5\H5FDonion_get_revision_count`](../../docs/core_catalog/bindings/document.lm2#L72801) — H5FDonion_get_revision_count() returns the number of revisions for an onion file.
- [`document\hdf5\H5FDopen`](../../docs/core_catalog/bindings/document.lm2#L72802)
- [`document\hdf5\H5FDquery`](../../docs/core_catalog/bindings/document.lm2#L72803)
- [`document\hdf5\H5FDread`](../../docs/core_catalog/bindings/document.lm2#L72804)
- [`document\hdf5\H5FDread_from_selection`](../../docs/core_catalog/bindings/document.lm2#L72805)
- [`document\hdf5\H5FDread_selection`](../../docs/core_catalog/bindings/document.lm2#L72806)
- [`document\hdf5\H5FDread_vector`](../../docs/core_catalog/bindings/document.lm2#L72807)
- [`document\hdf5\H5FDread_vector_from_selection`](../../docs/core_catalog/bindings/document.lm2#L72808)
- [`document\hdf5\H5FDregister`](../../docs/core_catalog/bindings/document.lm2#L72809)
- [`document\hdf5\H5FDset_eoa`](../../docs/core_catalog/bindings/document.lm2#L72810)
- [`document\hdf5\H5FDsubfiling_get_file_mapping`](../../docs/core_catalog/bindings/document.lm2#L72811) — H5FDsubfiling_get_file_mapping() retrieves the names of all physical subfiles that collectively make up a logical HDF5 file using the subfiling Virtual File Driver (VFD).
- [`document\hdf5\H5FDtruncate`](../../docs/core_catalog/bindings/document.lm2#L72812)
- [`document\hdf5\H5FDunlock`](../../docs/core_catalog/bindings/document.lm2#L72813)
- [`document\hdf5\H5FDunregister`](../../docs/core_catalog/bindings/document.lm2#L72814)
- [`document\hdf5\H5FDwrite`](../../docs/core_catalog/bindings/document.lm2#L72815)
- [`document\hdf5\H5FDwrite_from_selection`](../../docs/core_catalog/bindings/document.lm2#L72816)
- [`document\hdf5\H5FDwrite_selection`](../../docs/core_catalog/bindings/document.lm2#L72817)
- [`document\hdf5\H5FDwrite_vector`](../../docs/core_catalog/bindings/document.lm2#L72818)
- [`document\hdf5\H5FDwrite_vector_from_selection`](../../docs/core_catalog/bindings/document.lm2#L72819)
- [`document\hdf5\H5Fdelete`](../../docs/core_catalog/bindings/document.lm2#L72825) — H5Fdelete() deletes an HDF5 file filename with a file access property list fapl_id.

### Forwarding data operations to connectors

| Arguments | Meaning and use |
| --- | --- |
| `dset_id`, `attr_id` | An open HDF5 object ID. Loc_id supplies the object relative to which a name is resolved; other IDs directly select a file, dataset, attribute or group. |
| `name`, `attr_name` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `type_id`, `dtype_id`, `mem_type_id` | A datatype ID. Mem_type_id describes the in-memory representation separately from a dataset’s stored datatype. |
| `space_id`, `mem_space_id`, `file_space_id` | A dataspace/selection: rank/dims describes shape, and start/stride/count/block defines a hyperslab. Mem_space_id and file_space_id map selected memory and file elements. |
| `dxpl_id`, `plist_id`, `dapl_id`, `lcpl_id`, `aapl_id`, `dcpl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `ctx` | An iteration/conversion callback and its user state. The callback receives current-object information according to its contract. |
| `req`, `es_id` | An event set or asynchronous request; wait/cancel reports state and counts of pending/not-cancelled operations. Timeout bounds the wait as specified by HDF5. |
| `connector_id`, `req`, `obj`, `args`, `loc_params`, `dset`, `attr`, `dt` | A VOL connector, its object and operation arguments. Loc_params selects an object by the connector’s addressing mode; req receives an asynchronous request where one is created. |

- [`document\hdf5\H5VLattr_close`](../../docs/core_catalog/bindings/document.lm2#L73525)
- [`document\hdf5\H5VLattr_create`](../../docs/core_catalog/bindings/document.lm2#L73526)
- [`document\hdf5\H5VLattr_get`](../../docs/core_catalog/bindings/document.lm2#L73527)
- [`document\hdf5\H5VLattr_open`](../../docs/core_catalog/bindings/document.lm2#L73528)
- [`document\hdf5\H5VLattr_optional`](../../docs/core_catalog/bindings/document.lm2#L73529)
- [`document\hdf5\H5VLattr_optional_op`](../../docs/core_catalog/bindings/document.lm2#L73530)
- [`document\hdf5\H5VLattr_read`](../../docs/core_catalog/bindings/document.lm2#L73531)
- [`document\hdf5\H5VLattr_specific`](../../docs/core_catalog/bindings/document.lm2#L73532)
- [`document\hdf5\H5VLattr_write`](../../docs/core_catalog/bindings/document.lm2#L73533)
- [`document\hdf5\H5VLblob_get`](../../docs/core_catalog/bindings/document.lm2#L73534)
- [`document\hdf5\H5VLblob_optional`](../../docs/core_catalog/bindings/document.lm2#L73535)
- [`document\hdf5\H5VLblob_put`](../../docs/core_catalog/bindings/document.lm2#L73536)
- [`document\hdf5\H5VLblob_specific`](../../docs/core_catalog/bindings/document.lm2#L73537)
- [`document\hdf5\H5VLdataset_close`](../../docs/core_catalog/bindings/document.lm2#L73545)
- [`document\hdf5\H5VLdataset_create`](../../docs/core_catalog/bindings/document.lm2#L73546)
- [`document\hdf5\H5VLdataset_get`](../../docs/core_catalog/bindings/document.lm2#L73547)
- [`document\hdf5\H5VLdataset_open`](../../docs/core_catalog/bindings/document.lm2#L73548)
- [`document\hdf5\H5VLdataset_optional`](../../docs/core_catalog/bindings/document.lm2#L73549)
- [`document\hdf5\H5VLdataset_optional_op`](../../docs/core_catalog/bindings/document.lm2#L73550)
- [`document\hdf5\H5VLdataset_read`](../../docs/core_catalog/bindings/document.lm2#L73551)
- [`document\hdf5\H5VLdataset_specific`](../../docs/core_catalog/bindings/document.lm2#L73552)
- [`document\hdf5\H5VLdataset_write`](../../docs/core_catalog/bindings/document.lm2#L73553)
- [`document\hdf5\H5VLdatatype_close`](../../docs/core_catalog/bindings/document.lm2#L73554)
- [`document\hdf5\H5VLdatatype_commit`](../../docs/core_catalog/bindings/document.lm2#L73555)
- [`document\hdf5\H5VLdatatype_get`](../../docs/core_catalog/bindings/document.lm2#L73556)
- [`document\hdf5\H5VLdatatype_open`](../../docs/core_catalog/bindings/document.lm2#L73557)
- [`document\hdf5\H5VLdatatype_optional`](../../docs/core_catalog/bindings/document.lm2#L73558)
- [`document\hdf5\H5VLdatatype_optional_op`](../../docs/core_catalog/bindings/document.lm2#L73559)
- [`document\hdf5\H5VLdatatype_specific`](../../docs/core_catalog/bindings/document.lm2#L73560)

### Forwarding file and tree operations

| Arguments | Meaning and use |
| --- | --- |
| `loc_id`, `obj_id`, `file_id`, `group_id` | An open HDF5 object ID. Loc_id supplies the object relative to which a name is resolved; other IDs directly select a file, dataset, attribute or group. |
| `name`, `src_name`, `dst_name` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `dxpl_id`, `lapl_id`, `lcpl_id`, `fapl_id`, `gapl_id`, `fcpl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `req`, `es_id` | An event set or asynchronous request; wait/cancel reports state and counts of pending/not-cancelled operations. Timeout bounds the wait as specified by HDF5. |
| `req`, `connector_id`, `args`, `obj`, `loc_params`, `file`, `grp` | A VOL connector, its object and operation arguments. Loc_params selects an object by the connector’s addressing mode; req receives an asynchronous request where one is created. |

- [`document\hdf5\H5VLfile_close`](../../docs/core_catalog/bindings/document.lm2#L73561)
- [`document\hdf5\H5VLfile_create`](../../docs/core_catalog/bindings/document.lm2#L73562)
- [`document\hdf5\H5VLfile_get`](../../docs/core_catalog/bindings/document.lm2#L73563)
- [`document\hdf5\H5VLfile_open`](../../docs/core_catalog/bindings/document.lm2#L73564)
- [`document\hdf5\H5VLfile_optional`](../../docs/core_catalog/bindings/document.lm2#L73565)
- [`document\hdf5\H5VLfile_optional_op`](../../docs/core_catalog/bindings/document.lm2#L73566)
- [`document\hdf5\H5VLfile_specific`](../../docs/core_catalog/bindings/document.lm2#L73567)
- [`document\hdf5\H5VLgroup_close`](../../docs/core_catalog/bindings/document.lm2#L73581)
- [`document\hdf5\H5VLgroup_create`](../../docs/core_catalog/bindings/document.lm2#L73582)
- [`document\hdf5\H5VLgroup_get`](../../docs/core_catalog/bindings/document.lm2#L73583)
- [`document\hdf5\H5VLgroup_open`](../../docs/core_catalog/bindings/document.lm2#L73584)
- [`document\hdf5\H5VLgroup_optional`](../../docs/core_catalog/bindings/document.lm2#L73585)
- [`document\hdf5\H5VLgroup_optional_op`](../../docs/core_catalog/bindings/document.lm2#L73586)
- [`document\hdf5\H5VLgroup_specific`](../../docs/core_catalog/bindings/document.lm2#L73587)
- [`document\hdf5\H5VLlink_copy`](../../docs/core_catalog/bindings/document.lm2#L73594)
- [`document\hdf5\H5VLlink_create`](../../docs/core_catalog/bindings/document.lm2#L73595)
- [`document\hdf5\H5VLlink_get`](../../docs/core_catalog/bindings/document.lm2#L73596)
- [`document\hdf5\H5VLlink_move`](../../docs/core_catalog/bindings/document.lm2#L73597)
- [`document\hdf5\H5VLlink_optional`](../../docs/core_catalog/bindings/document.lm2#L73598)
- [`document\hdf5\H5VLlink_optional_op`](../../docs/core_catalog/bindings/document.lm2#L73599)
- [`document\hdf5\H5VLlink_specific`](../../docs/core_catalog/bindings/document.lm2#L73600)
- [`document\hdf5\H5VLobject`](../../docs/core_catalog/bindings/document.lm2#L73603)
- [`document\hdf5\H5VLobject_copy`](../../docs/core_catalog/bindings/document.lm2#L73604)
- [`document\hdf5\H5VLobject_get`](../../docs/core_catalog/bindings/document.lm2#L73605)
- [`document\hdf5\H5VLobject_is_native`](../../docs/core_catalog/bindings/document.lm2#L73606) — Determines whether an object ID represents a native VOL connector object.
- [`document\hdf5\H5VLobject_open`](../../docs/core_catalog/bindings/document.lm2#L73607)
- [`document\hdf5\H5VLobject_optional`](../../docs/core_catalog/bindings/document.lm2#L73608)
- [`document\hdf5\H5VLobject_optional_op`](../../docs/core_catalog/bindings/document.lm2#L73609)
- [`document\hdf5\H5VLobject_specific`](../../docs/core_catalog/bindings/document.lm2#L73610)

### Connector registration, state and requests

| Arguments | Meaning and use |
| --- | --- |
| `loc_id`, `obj_id` | An open HDF5 object ID. Loc_id supplies the object relative to which a name is resolved; other IDs directly select a file, dataset, attribute or group. |
| `name` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `dtype_id` | A datatype ID. Mem_type_id describes the in-memory representation separately from a dataset’s stored datatype. |
| `dxpl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `ctx` | An iteration/conversion callback and its user state. The callback receives current-object information according to its contract. |
| `req`, `status`, `timeout` | An event set or asynchronous request; wait/cancel reports state and counts of pending/not-cancelled operations. Timeout bounds the wait as specified by HDF5. |
| `connector_id`, `obj`, `req`, `args` | A VOL connector, its object and operation arguments. Loc_params selects an object by the connector’s addressing mode; req receives an asynchronous request where one is created. |
| `subcls`, `token`, `info`, `state`, `wrap_ctx`, `op_name`, `context`, `token_str` | Connector information/state, wrapping context and an object token. Cap_flags describes capabilities; op_name/op_val registers or locates an optional operation. |

- [`document\hdf5\H5VLclose`](../../docs/core_catalog/bindings/document.lm2#L73538) — H5VLclose() closes a VOL connector identifier.
- [`document\hdf5\H5VLclose_lib_context`](../../docs/core_catalog/bindings/document.lm2#L73539) — Closes the internal state of the HDF5 library.
- [`document\hdf5\H5VLcmp_connector_cls`](../../docs/core_catalog/bindings/document.lm2#L73540)
- [`document\hdf5\H5VLcmp_connector_info`](../../docs/core_catalog/bindings/document.lm2#L73541)
- [`document\hdf5\H5VLconnector_info_to_str`](../../docs/core_catalog/bindings/document.lm2#L73542)
- [`document\hdf5\H5VLconnector_str_to_info`](../../docs/core_catalog/bindings/document.lm2#L73543)
- [`document\hdf5\H5VLcopy_connector_info`](../../docs/core_catalog/bindings/document.lm2#L73544)
- [`document\hdf5\H5VLfind_opt_operation`](../../docs/core_catalog/bindings/document.lm2#L73568)
- [`document\hdf5\H5VLfree_connector_info`](../../docs/core_catalog/bindings/document.lm2#L73569)
- [`document\hdf5\H5VLfree_lib_state`](../../docs/core_catalog/bindings/document.lm2#L73570)
- [`document\hdf5\H5VLfree_wrap_ctx`](../../docs/core_catalog/bindings/document.lm2#L73571)
- [`document\hdf5\H5VLget_cap_flags`](../../docs/core_catalog/bindings/document.lm2#L73572)
- [`document\hdf5\H5VLget_connector_id`](../../docs/core_catalog/bindings/document.lm2#L73573) — H5VLget_connector_id() retrieves the registered VOL connector identifier for the specified object identifier obj_id.
- [`document\hdf5\H5VLget_connector_id_by_name`](../../docs/core_catalog/bindings/document.lm2#L73574) — H5VLget_connector_id_by_name() retrieves the identifier for a registered VOL connector with the name name.
- [`document\hdf5\H5VLget_connector_id_by_value`](../../docs/core_catalog/bindings/document.lm2#L73575) — H5VLget_connector_id_by_value() retrieves the identifier for a registered VOL connector with the value connector_value.
- [`document\hdf5\H5VLget_connector_name`](../../docs/core_catalog/bindings/document.lm2#L73576) — H5VLget_connector_name() retrieves up to size elements of the VOL name name associated with the object or file identifier id.
- [`document\hdf5\H5VLget_file_type`](../../docs/core_catalog/bindings/document.lm2#L73577)
- [`document\hdf5\H5VLget_object`](../../docs/core_catalog/bindings/document.lm2#L73578)
- [`document\hdf5\H5VLget_value`](../../docs/core_catalog/bindings/document.lm2#L73579)
- [`document\hdf5\H5VLget_wrap_ctx`](../../docs/core_catalog/bindings/document.lm2#L73580)
- [`document\hdf5\H5VLinitialize`](../../docs/core_catalog/bindings/document.lm2#L73588)
- [`document\hdf5\H5VLintrospect_get_cap_flags`](../../docs/core_catalog/bindings/document.lm2#L73589)
- [`document\hdf5\H5VLintrospect_get_conn_cls`](../../docs/core_catalog/bindings/document.lm2#L73590)
- [`document\hdf5\H5VLintrospect_opt_query`](../../docs/core_catalog/bindings/document.lm2#L73591)
- [`document\hdf5\H5VLis_connector_registered_by_name`](../../docs/core_catalog/bindings/document.lm2#L73592) — H5VLis_connector_registered_by_name() tests whether a VOL class has been registered or not, according to the supplied connector name name.
- [`document\hdf5\H5VLis_connector_registered_by_value`](../../docs/core_catalog/bindings/document.lm2#L73593) — H5VLis_connector_registered_by_value() tests whether a VOL class has been registered, according to the supplied connector value connector_value.
- [`document\hdf5\H5VLnative_addr_to_token`](../../docs/core_catalog/bindings/document.lm2#L73601) — Convert a haddr_t address to a native VOL connector token
- [`document\hdf5\H5VLnative_token_to_addr`](../../docs/core_catalog/bindings/document.lm2#L73602) — Convert a native VOL connector token to a haddr_t address
- [`document\hdf5\H5VLopen_lib_context`](../../docs/core_catalog/bindings/document.lm2#L73611) — Opens a new internal context for the HDF5 library.
- [`document\hdf5\H5VLoptional`](../../docs/core_catalog/bindings/document.lm2#L73612)
- [`document\hdf5\H5VLquery_optional`](../../docs/core_catalog/bindings/document.lm2#L73613) — Determine if a VOL connector supports a particular optional callback operation.
- [`document\hdf5\H5VLregister_connector`](../../docs/core_catalog/bindings/document.lm2#L73614) — H5VLregister_connector() registers a new VOL connector as a member of the virtual object layer class.
- [`document\hdf5\H5VLregister_connector_by_name`](../../docs/core_catalog/bindings/document.lm2#L73615) — H5VLregister_connector_by_name() registers a new VOL connector with the name connector_name as a member of the virtual object layer class.
- [`document\hdf5\H5VLregister_connector_by_value`](../../docs/core_catalog/bindings/document.lm2#L73616) — H5VLregister_connector_by_value() registers a new VOL connector with value connector_value as a member of the virtual object layer class.
- [`document\hdf5\H5VLregister_opt_operation`](../../docs/core_catalog/bindings/document.lm2#L73617)
- [`document\hdf5\H5VLrequest_cancel`](../../docs/core_catalog/bindings/document.lm2#L73618)
- [`document\hdf5\H5VLrequest_free`](../../docs/core_catalog/bindings/document.lm2#L73619)
- [`document\hdf5\H5VLrequest_notify`](../../docs/core_catalog/bindings/document.lm2#L73620)
- [`document\hdf5\H5VLrequest_optional`](../../docs/core_catalog/bindings/document.lm2#L73621)
- [`document\hdf5\H5VLrequest_optional_op`](../../docs/core_catalog/bindings/document.lm2#L73622)
- [`document\hdf5\H5VLrequest_specific`](../../docs/core_catalog/bindings/document.lm2#L73623)
- [`document\hdf5\H5VLrequest_wait`](../../docs/core_catalog/bindings/document.lm2#L73624)
- [`document\hdf5\H5VLrestore_lib_state`](../../docs/core_catalog/bindings/document.lm2#L73625)
- [`document\hdf5\H5VLretrieve_lib_state`](../../docs/core_catalog/bindings/document.lm2#L73626)
- [`document\hdf5\H5VLterminate`](../../docs/core_catalog/bindings/document.lm2#L73627)
- [`document\hdf5\H5VLtoken_cmp`](../../docs/core_catalog/bindings/document.lm2#L73628)
- [`document\hdf5\H5VLtoken_from_str`](../../docs/core_catalog/bindings/document.lm2#L73629)
- [`document\hdf5\H5VLtoken_to_str`](../../docs/core_catalog/bindings/document.lm2#L73630)
- [`document\hdf5\H5VLunregister_connector`](../../docs/core_catalog/bindings/document.lm2#L73631) — H5VLunregister_connector() removes a VOL connector identifier from the library.
- [`document\hdf5\H5VLunregister_opt_operation`](../../docs/core_catalog/bindings/document.lm2#L73632)
- [`document\hdf5\H5VLunwrap_object`](../../docs/core_catalog/bindings/document.lm2#L73633)
- [`document\hdf5\H5VLwrap_object`](../../docs/core_catalog/bindings/document.lm2#L73634)
- [`document\hdf5\H5VLwrap_register`](../../docs/core_catalog/bindings/document.lm2#L73635) — Wrap an internal object with a "wrap context" and register an hid_t for the resulting object.

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)
