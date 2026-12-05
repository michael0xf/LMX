# Files and drivers

Files and drivers — the HDF5 library.

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\hdf5`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| HDF5 | [Help](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L45841) | Reading and writing hierarchical datasets, multidimensional arrays and metadata. |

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

- [`document\hdf5\H5Fclear_elink_file_cache`](../../docs/core_catalog/bindings/document.lm2#L55869) — H5Fclear_elink_file_cache() evicts all the cached child files in the specified file's external file cache, causing them to be closed if there is nothing else holding them open.
- [`document\hdf5\H5Fclose`](../../docs/core_catalog/bindings/document.lm2#L55874) — H5Fclose() terminates access to an HDF5 file (specified by file_id) by flushing all data to storage.
- [`document\hdf5\H5Fclose_async`](../../docs/core_catalog/bindings/document.lm2#L47294)
- [`document\hdf5\H5Fcreate`](../../docs/core_catalog/bindings/document.lm2#L48490) — H5Fcreate() is the primary function for creating HDF5 files; it creates a new HDF5 file with the specified name and property lists.
- [`document\hdf5\H5Fcreate_async`](../../docs/core_catalog/bindings/document.lm2#L46868)
- [`document\hdf5\H5Fflush`](../../docs/core_catalog/bindings/document.lm2#L49140) — H5Fflush() causes all buffers associated with a file to be immediately flushed to storage without removing the data from the cache.
- [`document\hdf5\H5Fflush_async`](../../docs/core_catalog/bindings/document.lm2#L46778)
- [`document\hdf5\H5Fformat_convert`](../../docs/core_catalog/bindings/document.lm2#L55859)
- [`document\hdf5\H5Fget_access_plist`](../../docs/core_catalog/bindings/document.lm2#L55879) — H5Fget_access_plist() returns the file access property list identifier of the specified file.
- [`document\hdf5\H5Fget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L55884)
- [`document\hdf5\H5Fget_dset_no_attrs_hint`](../../docs/core_catalog/bindings/document.lm2#L50246) — H5Fget_dset_no_attrs_hint() retrieves the no dataset attributes hint setting for the file specified by the file identifier file_id.
- [`document\hdf5\H5Fget_eoa`](../../docs/core_catalog/bindings/document.lm2#L50180) — H5Fget_eoa() retrieves the file's EOA and returns it in the parameter eoa.
- [`document\hdf5\H5Fget_file_image`](../../docs/core_catalog/bindings/document.lm2#L53257) — H5Fget_file_image() retrieves a copy of the image of an existing, open file.
- [`document\hdf5\H5Fget_fileno`](../../docs/core_catalog/bindings/document.lm2#L50191)
- [`document\hdf5\H5Fget_filesize`](../../docs/core_catalog/bindings/document.lm2#L50257) — H5Fget_filesize() returns the size of the HDF5 file specified by file_id.
- [`document\hdf5\H5Fget_free_sections`](../../docs/core_catalog/bindings/document.lm2#L49649) — H5Fget_free_sections() retrieves free-space section information for the free-space manager with type that is associated with file file_id.
- [`document\hdf5\H5Fget_freespace`](../../docs/core_catalog/bindings/document.lm2#L55889) — Returns the amount of free space in a file (in bytes)
- [`document\hdf5\H5Fget_info1`](../../docs/core_catalog/bindings/document.lm2#L50413)
- [`document\hdf5\H5Fget_info2`](../../docs/core_catalog/bindings/document.lm2#L50418) — H5Fget_info2() returns global information for the file associated with the object identifier obj_id in the H5F_info2_t struct named file_info.
- [`document\hdf5\H5Fget_intent`](../../docs/core_catalog/bindings/document.lm2#L50235) — Determines the read/write or read-only status of a file
- [`document\hdf5\H5Fget_mdc_config`](../../docs/core_catalog/bindings/document.lm2#L50164)
- [`document\hdf5\H5Fget_mdc_hit_rate`](../../docs/core_catalog/bindings/document.lm2#L50213) — H5Fget_mdc_hit_rate() queries the metadata cache of the target file to obtain its hit rate \TText{(cache hits / (cache hits + cache misses))} since the last time hit rate statistics were reset.
- [`document\hdf5\H5Fget_mdc_image_info`](../../docs/core_catalog/bindings/document.lm2#L52618) — Obtains information about a cache image if it exists
- [`document\hdf5\H5Fget_mdc_logging_status`](../../docs/core_catalog/bindings/document.lm2#L52630) — Gets the current metadata cache logging status
- [`document\hdf5\H5Fget_mdc_size`](../../docs/core_catalog/bindings/document.lm2#L52403) — H5Fget_mdc_size() queries the metadata cache of the target file for the desired size information, and returns this information in the locations indicated by the pointer parameters.
- [`document\hdf5\H5Fget_metadata_read_retry_info`](../../docs/core_catalog/bindings/document.lm2#L50224) — H5Fget_metadata_read_retry_info() retrieves information regarding the number of read retries for metadata entries with checksum for the file file_id.
- [`document\hdf5\H5Fget_mpi_atomicity`](../../docs/core_catalog/bindings/document.lm2#L50202) — H5Fget_mpi_atomicity() retrieves the current consistency semantics mode for data access for the file file_id.
- [`document\hdf5\H5Fget_name`](../../docs/core_catalog/bindings/document.lm2#L53310) — H5Fget_name() retrieves the name of the file to which the object obj_id belongs.
- [`document\hdf5\H5Fget_obj_count`](../../docs/core_catalog/bindings/document.lm2#L54570) — Returns the number of open object identifiers for an open file
- [`document\hdf5\H5Fget_obj_ids`](../../docs/core_catalog/bindings/document.lm2#L54915) — Returns a list of open object identifiers
- [`document\hdf5\H5Fget_page_buffering_stats`](../../docs/core_catalog/bindings/document.lm2#L49041) — H5Fget_page_buffering_stats() retrieves page buffering statistics such as the number of metadata and raw data accesses (accesses), hits (hits), misses (misses), evictions (evictions), and accesses that bypass the page buffer (bypasses).
- [`document\hdf5\H5Fget_vfd_handle`](../../docs/core_catalog/bindings/document.lm2#L53775) — Returns pointer to the file handle from the virtual file driver
- [`document\hdf5\H5Fincrement_filesize`](../../docs/core_catalog/bindings/document.lm2#L54340) — H5Fincrement_filesize() sets the file's EOA to the maximum of (EOA, EOF) + increment.
- [`document\hdf5\H5Fis_accessible`](../../docs/core_catalog/bindings/document.lm2#L47683) — H5Fis_accessible() checks if the file specified by container_name can be opened with the file access property list fapl_id.
- [`document\hdf5\H5Fis_hdf5`](../../docs/core_catalog/bindings/document.lm2#L55356)
- [`document\hdf5\H5Fmount`](../../docs/core_catalog/bindings/document.lm2#L51589) — H5Fmount() mounts the file specified by child onto the object specified by loc and name using the mount properties plist If the object specified by loc is a dataset, named datatype or attribute, then the file will be mounted at the location where the attribute, dataset, or named datatype is attached.
- [`document\hdf5\H5Fopen`](../../docs/core_catalog/bindings/document.lm2#L48460) — H5Fopen() is the primary function for accessing existing HDF5 files.
- [`document\hdf5\H5Fopen_async`](../../docs/core_catalog/bindings/document.lm2#L46850)
- [`document\hdf5\H5Freopen`](../../docs/core_catalog/bindings/document.lm2#L55894) — H5Freopen() returns a new file identifier for an already-open HDF5 file, as specified by file_id.
- [`document\hdf5\H5Freopen_async`](../../docs/core_catalog/bindings/document.lm2#L47299)
- [`document\hdf5\H5Freset_mdc_hit_rate_stats`](../../docs/core_catalog/bindings/document.lm2#L55899) — Resets hit rate statistics counters for the target file
- [`document\hdf5\H5Freset_page_buffering_stats`](../../docs/core_catalog/bindings/document.lm2#L55904) — H5Freset_page_buffering_stats() resets the page buffer statistics for a specified file identifier file_id.
- [`document\hdf5\H5Fset_dset_no_attrs_hint`](../../docs/core_catalog/bindings/document.lm2#L48586) — H5Fset_dset_no_attrs_hint() sets the no dataset attributes hint setting for the file specified by the file identifier file_id.
- [`document\hdf5\H5Fset_latest_format`](../../docs/core_catalog/bindings/document.lm2#L48575)
- [`document\hdf5\H5Fset_libver_bounds`](../../docs/core_catalog/bindings/document.lm2#L49611) — H5Fset_libver_bounds() enables the switch of version bounds setting for an open file associated with file_id.
- [`document\hdf5\H5Fset_mdc_config`](../../docs/core_catalog/bindings/document.lm2#L50169) — H5Fset_mdc_config() attempts to configure the file's metadata cache according configuration supplied in config_ptr.
- [`document\hdf5\H5Fset_mpi_atomicity`](../../docs/core_catalog/bindings/document.lm2#L48564) — Sets the MPI atomicity mode
- [`document\hdf5\H5Fstart_mdc_logging`](../../docs/core_catalog/bindings/document.lm2#L55909) — Starts logging metadata cache events if logging was previously enabled
- [`document\hdf5\H5Fstart_swmr_write`](../../docs/core_catalog/bindings/document.lm2#L55914) — H5Fstart_swmr_write() will activate SWMR writing mode for a file associated with file_id.
- [`document\hdf5\H5Fstop_mdc_logging`](../../docs/core_catalog/bindings/document.lm2#L55919) — Stops logging metadata cache events if logging was previously enabled and is currently ongoing
- [`document\hdf5\H5Funmount`](../../docs/core_catalog/bindings/document.lm2#L50333) — Un-mounts an HDF5 file
- [`document\hdf5\H5free_memory`](../../docs/core_catalog/bindings/document.lm2#L55419) — H5free_memory() frees the memory that has been allocated by the caller with H5allocate_memory() or by the HDF5 library on behalf of the caller.

### File drivers

| Arguments | Meaning and use |
| --- | --- |
| `file_id` | An open HDF5 object ID. Loc_id supplies the object relative to which a name is resolved; other IDs directly select a file, dataset, attribute or group. |
| `name`, `filename` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `dxpl_id`, `fapl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `file`, `bufs`, `count`, `offsets`, `element_sizes`, `size`, `addr`, `buf` | A file-driver object and physical I/O ranges. Vector variants take parallel address, size and buffer arrays with a shared count. |

- [`document\hdf5\H5FDalloc`](../../docs/core_catalog/bindings/document.lm2#L46215)
- [`document\hdf5\H5FDclose`](../../docs/core_catalog/bindings/document.lm2#L55341)
- [`document\hdf5\H5FDcmp`](../../docs/core_catalog/bindings/document.lm2#L55320)
- [`document\hdf5\H5FDctl`](../../docs/core_catalog/bindings/document.lm2#L48430)
- [`document\hdf5\H5FDdelete`](../../docs/core_catalog/bindings/document.lm2#L47705)
- [`document\hdf5\H5FDdriver_query`](../../docs/core_catalog/bindings/document.lm2#L49835) — Allows querying a VFD ID for features before the file is opened
- [`document\hdf5\H5FDflush`](../../docs/core_catalog/bindings/document.lm2#L47756)
- [`document\hdf5\H5FDfree`](../../docs/core_catalog/bindings/document.lm2#L46201)
- [`document\hdf5\H5FDget_eoa`](../../docs/core_catalog/bindings/document.lm2#L46159)
- [`document\hdf5\H5FDget_eof`](../../docs/core_catalog/bindings/document.lm2#L46164)
- [`document\hdf5\H5FDget_vfd_handle`](../../docs/core_catalog/bindings/document.lm2#L48154)
- [`document\hdf5\H5FDis_driver_registered_by_name`](../../docs/core_catalog/bindings/document.lm2#L55309)
- [`document\hdf5\H5FDis_driver_registered_by_value`](../../docs/core_catalog/bindings/document.lm2#L45883)
- [`document\hdf5\H5FDlock`](../../docs/core_catalog/bindings/document.lm2#L46147)
- [`document\hdf5\H5FDonion_get_revision_count`](../../docs/core_catalog/bindings/document.lm2#L48166) — H5FDonion_get_revision_count() returns the number of revisions for an onion file.
- [`document\hdf5\H5FDopen`](../../docs/core_catalog/bindings/document.lm2#L48519)
- [`document\hdf5\H5FDquery`](../../docs/core_catalog/bindings/document.lm2#L55331)
- [`document\hdf5\H5FDread`](../../docs/core_catalog/bindings/document.lm2#L46231)
- [`document\hdf5\H5FDread_from_selection`](../../docs/core_catalog/bindings/document.lm2#L46298)
- [`document\hdf5\H5FDread_selection`](../../docs/core_catalog/bindings/document.lm2#L46321)
- [`document\hdf5\H5FDread_vector`](../../docs/core_catalog/bindings/document.lm2#L48345)
- [`document\hdf5\H5FDread_vector_from_selection`](../../docs/core_catalog/bindings/document.lm2#L46326)
- [`document\hdf5\H5FDregister`](../../docs/core_catalog/bindings/document.lm2#L55252)
- [`document\hdf5\H5FDset_eoa`](../../docs/core_catalog/bindings/document.lm2#L46349)
- [`document\hdf5\H5FDsubfiling_get_file_mapping`](../../docs/core_catalog/bindings/document.lm2#L52606) — H5FDsubfiling_get_file_mapping() retrieves the names of all physical subfiles that collectively make up a logical HDF5 file using the subfiling Virtual File Driver (VFD).
- [`document\hdf5\H5FDtruncate`](../../docs/core_catalog/bindings/document.lm2#L47761)
- [`document\hdf5\H5FDunlock`](../../docs/core_catalog/bindings/document.lm2#L55346)
- [`document\hdf5\H5FDunregister`](../../docs/core_catalog/bindings/document.lm2#L55676)
- [`document\hdf5\H5FDwrite`](../../docs/core_catalog/bindings/document.lm2#L46236)
- [`document\hdf5\H5FDwrite_from_selection`](../../docs/core_catalog/bindings/document.lm2#L46303)
- [`document\hdf5\H5FDwrite_selection`](../../docs/core_catalog/bindings/document.lm2#L46331)
- [`document\hdf5\H5FDwrite_vector`](../../docs/core_catalog/bindings/document.lm2#L48350)
- [`document\hdf5\H5FDwrite_vector_from_selection`](../../docs/core_catalog/bindings/document.lm2#L46336)
- [`document\hdf5\H5Fdelete`](../../docs/core_catalog/bindings/document.lm2#L47694) — H5Fdelete() deletes an HDF5 file filename with a file access property list fapl_id.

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

- [`document\hdf5\H5VLattr_close`](../../docs/core_catalog/bindings/document.lm2#L47806)
- [`document\hdf5\H5VLattr_create`](../../docs/core_catalog/bindings/document.lm2#L46393)
- [`document\hdf5\H5VLattr_get`](../../docs/core_catalog/bindings/document.lm2#L48086)
- [`document\hdf5\H5VLattr_open`](../../docs/core_catalog/bindings/document.lm2#L46429)
- [`document\hdf5\H5VLattr_optional`](../../docs/core_catalog/bindings/document.lm2#L48091)
- [`document\hdf5\H5VLattr_optional_op`](../../docs/core_catalog/bindings/document.lm2#L47458)
- [`document\hdf5\H5VLattr_read`](../../docs/core_catalog/bindings/document.lm2#L47874)
- [`document\hdf5\H5VLattr_specific`](../../docs/core_catalog/bindings/document.lm2#L46551)
- [`document\hdf5\H5VLattr_write`](../../docs/core_catalog/bindings/document.lm2#L47879)
- [`document\hdf5\H5VLblob_get`](../../docs/core_catalog/bindings/document.lm2#L47968)
- [`document\hdf5\H5VLblob_optional`](../../docs/core_catalog/bindings/document.lm2#L47995)
- [`document\hdf5\H5VLblob_put`](../../docs/core_catalog/bindings/document.lm2#L47777)
- [`document\hdf5\H5VLblob_specific`](../../docs/core_catalog/bindings/document.lm2#L48000)
- [`document\hdf5\H5VLdataset_close`](../../docs/core_catalog/bindings/document.lm2#L47819)
- [`document\hdf5\H5VLdataset_create`](../../docs/core_catalog/bindings/document.lm2#L46535)
- [`document\hdf5\H5VLdataset_get`](../../docs/core_catalog/bindings/document.lm2#L48044)
- [`document\hdf5\H5VLdataset_open`](../../docs/core_catalog/bindings/document.lm2#L46445)
- [`document\hdf5\H5VLdataset_optional`](../../docs/core_catalog/bindings/document.lm2#L48096)
- [`document\hdf5\H5VLdataset_optional_op`](../../docs/core_catalog/bindings/document.lm2#L47474)
- [`document\hdf5\H5VLdataset_read`](../../docs/core_catalog/bindings/document.lm2#L55038)
- [`document\hdf5\H5VLdataset_specific`](../../docs/core_catalog/bindings/document.lm2#L48101)
- [`document\hdf5\H5VLdataset_write`](../../docs/core_catalog/bindings/document.lm2#L55043)
- [`document\hdf5\H5VLdatatype_close`](../../docs/core_catalog/bindings/document.lm2#L47832)
- [`document\hdf5\H5VLdatatype_commit`](../../docs/core_catalog/bindings/document.lm2#L46412)
- [`document\hdf5\H5VLdatatype_get`](../../docs/core_catalog/bindings/document.lm2#L48058)
- [`document\hdf5\H5VLdatatype_open`](../../docs/core_catalog/bindings/document.lm2#L46477)
- [`document\hdf5\H5VLdatatype_optional`](../../docs/core_catalog/bindings/document.lm2#L48106)
- [`document\hdf5\H5VLdatatype_optional_op`](../../docs/core_catalog/bindings/document.lm2#L47623)
- [`document\hdf5\H5VLdatatype_specific`](../../docs/core_catalog/bindings/document.lm2#L48111)

### Forwarding file and tree operations

| Arguments | Meaning and use |
| --- | --- |
| `loc_id`, `obj_id`, `file_id`, `group_id` | An open HDF5 object ID. Loc_id supplies the object relative to which a name is resolved; other IDs directly select a file, dataset, attribute or group. |
| `name`, `src_name`, `dst_name` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `dxpl_id`, `lapl_id`, `lcpl_id`, `fapl_id`, `gapl_id`, `fcpl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `req`, `es_id` | An event set or asynchronous request; wait/cancel reports state and counts of pending/not-cancelled operations. Timeout bounds the wait as specified by HDF5. |
| `req`, `connector_id`, `args`, `obj`, `loc_params`, `file`, `grp` | A VOL connector, its object and operation arguments. Loc_params selects an object by the connector’s addressing mode; req receives an asynchronous request where one is created. |

- [`document\hdf5\H5VLfile_close`](../../docs/core_catalog/bindings/document.lm2#L47845)
- [`document\hdf5\H5VLfile_create`](../../docs/core_catalog/bindings/document.lm2#L48476)
- [`document\hdf5\H5VLfile_get`](../../docs/core_catalog/bindings/document.lm2#L48072)
- [`document\hdf5\H5VLfile_open`](../../docs/core_catalog/bindings/document.lm2#L48505)
- [`document\hdf5\H5VLfile_optional`](../../docs/core_catalog/bindings/document.lm2#L48116)
- [`document\hdf5\H5VLfile_optional_op`](../../docs/core_catalog/bindings/document.lm2#L47490)
- [`document\hdf5\H5VLfile_specific`](../../docs/core_catalog/bindings/document.lm2#L48121)
- [`document\hdf5\H5VLgroup_close`](../../docs/core_catalog/bindings/document.lm2#L47858)
- [`document\hdf5\H5VLgroup_create`](../../docs/core_catalog/bindings/document.lm2#L46633)
- [`document\hdf5\H5VLgroup_get`](../../docs/core_catalog/bindings/document.lm2#L48126)
- [`document\hdf5\H5VLgroup_open`](../../docs/core_catalog/bindings/document.lm2#L46461)
- [`document\hdf5\H5VLgroup_optional`](../../docs/core_catalog/bindings/document.lm2#L48131)
- [`document\hdf5\H5VLgroup_optional_op`](../../docs/core_catalog/bindings/document.lm2#L47506)
- [`document\hdf5\H5VLgroup_specific`](../../docs/core_catalog/bindings/document.lm2#L48136)
- [`document\hdf5\H5VLlink_copy`](../../docs/core_catalog/bindings/document.lm2#L46368)
- [`document\hdf5\H5VLlink_create`](../../docs/core_catalog/bindings/document.lm2#L46614)
- [`document\hdf5\H5VLlink_get`](../../docs/core_catalog/bindings/document.lm2#L46556)
- [`document\hdf5\H5VLlink_move`](../../docs/core_catalog/bindings/document.lm2#L46373)
- [`document\hdf5\H5VLlink_optional`](../../docs/core_catalog/bindings/document.lm2#L46561)
- [`document\hdf5\H5VLlink_optional_op`](../../docs/core_catalog/bindings/document.lm2#L47011)
- [`document\hdf5\H5VLlink_specific`](../../docs/core_catalog/bindings/document.lm2#L46566)
- [`document\hdf5\H5VLobject`](../../docs/core_catalog/bindings/document.lm2#L56124)
- [`document\hdf5\H5VLobject_copy`](../../docs/core_catalog/bindings/document.lm2#L46498)
- [`document\hdf5\H5VLobject_get`](../../docs/core_catalog/bindings/document.lm2#L46571)
- [`document\hdf5\H5VLobject_is_native`](../../docs/core_catalog/bindings/document.lm2#L50429) — Determines whether an object ID represents a native VOL connector object.
- [`document\hdf5\H5VLobject_open`](../../docs/core_catalog/bindings/document.lm2#L46596)
- [`document\hdf5\H5VLobject_optional`](../../docs/core_catalog/bindings/document.lm2#L46576)
- [`document\hdf5\H5VLobject_optional_op`](../../docs/core_catalog/bindings/document.lm2#L47016)
- [`document\hdf5\H5VLobject_specific`](../../docs/core_catalog/bindings/document.lm2#L46581)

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

- [`document\hdf5\H5VLclose`](../../docs/core_catalog/bindings/document.lm2#L55635) — H5VLclose() closes a VOL connector identifier.
- [`document\hdf5\H5VLclose_lib_context`](../../docs/core_catalog/bindings/document.lm2#L55284) — Closes the internal state of the HDF5 library.
- [`document\hdf5\H5VLcmp_connector_cls`](../../docs/core_catalog/bindings/document.lm2#L48287)
- [`document\hdf5\H5VLcmp_connector_info`](../../docs/core_catalog/bindings/document.lm2#L47982)
- [`document\hdf5\H5VLconnector_info_to_str`](../../docs/core_catalog/bindings/document.lm2#L48190)
- [`document\hdf5\H5VLconnector_str_to_info`](../../docs/core_catalog/bindings/document.lm2#L48260)
- [`document\hdf5\H5VLcopy_connector_info`](../../docs/core_catalog/bindings/document.lm2#L52486)
- [`document\hdf5\H5VLfind_opt_operation`](../../docs/core_catalog/bindings/document.lm2#L46118)
- [`document\hdf5\H5VLfree_connector_info`](../../docs/core_catalog/bindings/document.lm2#L49720)
- [`document\hdf5\H5VLfree_lib_state`](../../docs/core_catalog/bindings/document.lm2#L55529)
- [`document\hdf5\H5VLfree_wrap_ctx`](../../docs/core_catalog/bindings/document.lm2#L47743)
- [`document\hdf5\H5VLget_cap_flags`](../../docs/core_catalog/bindings/document.lm2#L49698)
- [`document\hdf5\H5VLget_connector_id`](../../docs/core_catalog/bindings/document.lm2#L56119) — H5VLget_connector_id() retrieves the registered VOL connector identifier for the specified object identifier obj_id.
- [`document\hdf5\H5VLget_connector_id_by_name`](../../docs/core_catalog/bindings/document.lm2#L55429) — H5VLget_connector_id_by_name() retrieves the identifier for a registered VOL connector with the name name.
- [`document\hdf5\H5VLget_connector_id_by_value`](../../docs/core_catalog/bindings/document.lm2#L45868) — H5VLget_connector_id_by_value() retrieves the identifier for a registered VOL connector with the value connector_value.
- [`document\hdf5\H5VLget_connector_name`](../../docs/core_catalog/bindings/document.lm2#L53274) — H5VLget_connector_name() retrieves up to size elements of the VOL name name associated with the object or file identifier id.
- [`document\hdf5\H5VLget_file_type`](../../docs/core_catalog/bindings/document.lm2#L48299)
- [`document\hdf5\H5VLget_object`](../../docs/core_catalog/bindings/document.lm2#L47716)
- [`document\hdf5\H5VLget_value`](../../docs/core_catalog/bindings/document.lm2#L49709)
- [`document\hdf5\H5VLget_wrap_ctx`](../../docs/core_catalog/bindings/document.lm2#L48202)
- [`document\hdf5\H5VLinitialize`](../../docs/core_catalog/bindings/document.lm2#L55656)
- [`document\hdf5\H5VLintrospect_get_cap_flags`](../../docs/core_catalog/bindings/document.lm2#L48178)
- [`document\hdf5\H5VLintrospect_get_conn_cls`](../../docs/core_catalog/bindings/document.lm2#L47937)
- [`document\hdf5\H5VLintrospect_opt_query`](../../docs/core_catalog/bindings/document.lm2#L47792)
- [`document\hdf5\H5VLis_connector_registered_by_name`](../../docs/core_catalog/bindings/document.lm2#L55434) — H5VLis_connector_registered_by_name() tests whether a VOL class has been registered or not, according to the supplied connector name name.
- [`document\hdf5\H5VLis_connector_registered_by_value`](../../docs/core_catalog/bindings/document.lm2#L45873) — H5VLis_connector_registered_by_value() tests whether a VOL class has been registered, according to the supplied connector value connector_value.
- [`document\hdf5\H5VLnative_addr_to_token`](../../docs/core_catalog/bindings/document.lm2#L54419) — Convert a haddr_t address to a native VOL connector token
- [`document\hdf5\H5VLnative_token_to_addr`](../../docs/core_catalog/bindings/document.lm2#L49499) — Convert a native VOL connector token to a haddr_t address
- [`document\hdf5\H5VLopen_lib_context`](../../docs/core_catalog/bindings/document.lm2#L55289) — Opens a new internal context for the HDF5 library.
- [`document\hdf5\H5VLoptional`](../../docs/core_catalog/bindings/document.lm2#L48141)
- [`document\hdf5\H5VLquery_optional`](../../docs/core_catalog/bindings/document.lm2#L49335) — Determine if a VOL connector supports a particular optional callback operation.
- [`document\hdf5\H5VLregister_connector`](../../docs/core_catalog/bindings/document.lm2#L47661) — H5VLregister_connector() registers a new VOL connector as a member of the virtual object layer class.
- [`document\hdf5\H5VLregister_connector_by_name`](../../docs/core_catalog/bindings/document.lm2#L47672) — H5VLregister_connector_by_name() registers a new VOL connector with the name connector_name as a member of the virtual object layer class.
- [`document\hdf5\H5VLregister_connector_by_value`](../../docs/core_catalog/bindings/document.lm2#L45950) — H5VLregister_connector_by_value() registers a new VOL connector with value connector_value as a member of the virtual object layer class.
- [`document\hdf5\H5VLregister_opt_operation`](../../docs/core_catalog/bindings/document.lm2#L46123)
- [`document\hdf5\H5VLrequest_cancel`](../../docs/core_catalog/bindings/document.lm2#L48248)
- [`document\hdf5\H5VLrequest_free`](../../docs/core_catalog/bindings/document.lm2#L47732)
- [`document\hdf5\H5VLrequest_notify`](../../docs/core_catalog/bindings/document.lm2#L48014)
- [`document\hdf5\H5VLrequest_optional`](../../docs/core_catalog/bindings/document.lm2#L48226)
- [`document\hdf5\H5VLrequest_optional_op`](../../docs/core_catalog/bindings/document.lm2#L48231)
- [`document\hdf5\H5VLrequest_specific`](../../docs/core_catalog/bindings/document.lm2#L48236)
- [`document\hdf5\H5VLrequest_wait`](../../docs/core_catalog/bindings/document.lm2#L48364)
- [`document\hdf5\H5VLrestore_lib_state`](../../docs/core_catalog/bindings/document.lm2#L55534)
- [`document\hdf5\H5VLretrieve_lib_state`](../../docs/core_catalog/bindings/document.lm2#L55539)
- [`document\hdf5\H5VLterminate`](../../docs/core_catalog/bindings/document.lm2#L55640)
- [`document\hdf5\H5VLtoken_cmp`](../../docs/core_catalog/bindings/document.lm2#L47923)
- [`document\hdf5\H5VLtoken_from_str`](../../docs/core_catalog/bindings/document.lm2#L46279)
- [`document\hdf5\H5VLtoken_to_str`](../../docs/core_catalog/bindings/document.lm2#L46265)
- [`document\hdf5\H5VLunregister_connector`](../../docs/core_catalog/bindings/document.lm2#L55645) — H5VLunregister_connector() removes a VOL connector identifier from the library.
- [`document\hdf5\H5VLunregister_opt_operation`](../../docs/core_catalog/bindings/document.lm2#L46049)
- [`document\hdf5\H5VLunwrap_object`](../../docs/core_catalog/bindings/document.lm2#L47721)
- [`document\hdf5\H5VLwrap_object`](../../docs/core_catalog/bindings/document.lm2#L46250)
- [`document\hdf5\H5VLwrap_register`](../../docs/core_catalog/bindings/document.lm2#L46175) — Wrap an internal object with a "wrap context" and register an hid_t for the resulting object.

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)
