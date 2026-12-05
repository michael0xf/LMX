# Files and drivers

Files and drivers — the HDF5 library.

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\hdf5`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| HDF5 | [Help](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3) | Reading and writing hierarchical datasets, multidimensional arrays and metadata. |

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

- [`document\hdf5\H5Fclear_elink_file_cache`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12153) — H5Fclear_elink_file_cache() evicts all the cached child files in the specified file's external file cache, causing them to be closed if there is nothing else holding them open.
- [`document\hdf5\H5Fclose`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12165) — H5Fclose() terminates access to an HDF5 file (specified by file_id) by flushing all data to storage.
- [`document\hdf5\H5Fclose_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12177)
- [`document\hdf5\H5Fcreate`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12193) — H5Fcreate() is the primary function for creating HDF5 files; it creates a new HDF5 file with the specified name and property lists.
- [`document\hdf5\H5Fcreate_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12208)
- [`document\hdf5\H5Fflush`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12240) — H5Fflush() causes all buffers associated with a file to be immediately flushed to storage without removing the data from the cache.
- [`document\hdf5\H5Fflush_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12253)
- [`document\hdf5\H5Fformat_convert`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12270)
- [`document\hdf5\H5Fget_access_plist`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12282) — H5Fget_access_plist() returns the file access property list identifier of the specified file.
- [`document\hdf5\H5Fget_create_plist`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12294)
- [`document\hdf5\H5Fget_dset_no_attrs_hint`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12306) — H5Fget_dset_no_attrs_hint() retrieves the no dataset attributes hint setting for the file specified by the file identifier file_id.
- [`document\hdf5\H5Fget_eoa`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12319) — H5Fget_eoa() retrieves the file's EOA and returns it in the parameter eoa.
- [`document\hdf5\H5Fget_file_image`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12332) — H5Fget_file_image() retrieves a copy of the image of an existing, open file.
- [`document\hdf5\H5Fget_fileno`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12346)
- [`document\hdf5\H5Fget_filesize`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12359) — H5Fget_filesize() returns the size of the HDF5 file specified by file_id.
- [`document\hdf5\H5Fget_free_sections`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12372) — H5Fget_free_sections() retrieves free-space section information for the free-space manager with type that is associated with file file_id.
- [`document\hdf5\H5Fget_freespace`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12387) — Returns the amount of free space in a file (in bytes)
- [`document\hdf5\H5Fget_info1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12399)
- [`document\hdf5\H5Fget_info2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12412) — H5Fget_info2() returns global information for the file associated with the object identifier obj_id in the H5F_info2_t struct named file_info.
- [`document\hdf5\H5Fget_intent`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12425) — Determines the read/write or read-only status of a file
- [`document\hdf5\H5Fget_mdc_config`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12438)
- [`document\hdf5\H5Fget_mdc_hit_rate`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12451) — H5Fget_mdc_hit_rate() queries the metadata cache of the target file to obtain its hit rate \TText{(cache hits / (cache hits + cache misses))} since the last time hit rate statistics were reset.
- [`document\hdf5\H5Fget_mdc_image_info`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12464) — Obtains information about a cache image if it exists
- [`document\hdf5\H5Fget_mdc_logging_status`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12478) — Gets the current metadata cache logging status
- [`document\hdf5\H5Fget_mdc_size`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12492) — H5Fget_mdc_size() queries the metadata cache of the target file for the desired size information, and returns this information in the locations indicated by the pointer parameters.
- [`document\hdf5\H5Fget_metadata_read_retry_info`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12508) — H5Fget_metadata_read_retry_info() retrieves information regarding the number of read retries for metadata entries with checksum for the file file_id.
- [`document\hdf5\H5Fget_mpi_atomicity`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12521) — H5Fget_mpi_atomicity() retrieves the current consistency semantics mode for data access for the file file_id.
- [`document\hdf5\H5Fget_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12534) — H5Fget_name() retrieves the name of the file to which the object obj_id belongs.
- [`document\hdf5\H5Fget_obj_count`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12548) — Returns the number of open object identifiers for an open file
- [`document\hdf5\H5Fget_obj_ids`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12561) — Returns a list of open object identifiers
- [`document\hdf5\H5Fget_page_buffering_stats`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12576) — H5Fget_page_buffering_stats() retrieves page buffering statistics such as the number of metadata and raw data accesses (accesses), hits (hits), misses (misses), evictions (evictions), and accesses that bypass the page buffer (bypasses).
- [`document\hdf5\H5Fget_vfd_handle`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12593) — Returns pointer to the file handle from the virtual file driver
- [`document\hdf5\H5Fincrement_filesize`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12607) — H5Fincrement_filesize() sets the file's EOA to the maximum of (EOA, EOF) + increment.
- [`document\hdf5\H5Fis_accessible`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12620) — H5Fis_accessible() checks if the file specified by container_name can be opened with the file access property list fapl_id.
- [`document\hdf5\H5Fis_hdf5`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12633)
- [`document\hdf5\H5Fmount`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12645) — H5Fmount() mounts the file specified by child onto the object specified by loc and name using the mount properties plist If the object specified by loc is a dataset, named datatype or attribute, then the file will be mounted at the location where the attribute, dataset, or named datatype is attached.
- [`document\hdf5\H5Fopen`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12660) — H5Fopen() is the primary function for accessing existing HDF5 files.
- [`document\hdf5\H5Fopen_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12674)
- [`document\hdf5\H5Freopen`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12692) — H5Freopen() returns a new file identifier for an already-open HDF5 file, as specified by file_id.
- [`document\hdf5\H5Freopen_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12704)
- [`document\hdf5\H5Freset_mdc_hit_rate_stats`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12720) — Resets hit rate statistics counters for the target file
- [`document\hdf5\H5Freset_page_buffering_stats`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12732) — H5Freset_page_buffering_stats() resets the page buffer statistics for a specified file identifier file_id.
- [`document\hdf5\H5Fset_dset_no_attrs_hint`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12744) — H5Fset_dset_no_attrs_hint() sets the no dataset attributes hint setting for the file specified by the file identifier file_id.
- [`document\hdf5\H5Fset_latest_format`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12757)
- [`document\hdf5\H5Fset_libver_bounds`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12770) — H5Fset_libver_bounds() enables the switch of version bounds setting for an open file associated with file_id.
- [`document\hdf5\H5Fset_mdc_config`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12784) — H5Fset_mdc_config() attempts to configure the file's metadata cache according configuration supplied in config_ptr.
- [`document\hdf5\H5Fset_mpi_atomicity`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12797) — Sets the MPI atomicity mode
- [`document\hdf5\H5Fstart_mdc_logging`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12810) — Starts logging metadata cache events if logging was previously enabled
- [`document\hdf5\H5Fstart_swmr_write`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12822) — H5Fstart_swmr_write() will activate SWMR writing mode for a file associated with file_id.
- [`document\hdf5\H5Fstop_mdc_logging`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12834) — Stops logging metadata cache events if logging was previously enabled and is currently ongoing
- [`document\hdf5\H5Funmount`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12846) — Un-mounts an HDF5 file
- [`document\hdf5\H5free_memory`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24465) — H5free_memory() frees the memory that has been allocated by the caller with H5allocate_memory() or by the HDF5 library on behalf of the caller.

### File drivers

| Arguments | Meaning and use |
| --- | --- |
| `file_id` | An open HDF5 object ID. Loc_id supplies the object relative to which a name is resolved; other IDs directly select a file, dataset, attribute or group. |
| `name`, `filename` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `dxpl_id`, `fapl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `file`, `bufs`, `count`, `offsets`, `element_sizes`, `size`, `addr`, `buf` | A file-driver object and physical I/O ranges. Vector variants take parallel address, size and buffer arrays with a shared count. |

- [`document\hdf5\H5FDalloc`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11654)
- [`document\hdf5\H5FDclose`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11669)
- [`document\hdf5\H5FDcmp`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11681)
- [`document\hdf5\H5FDctl`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11694)
- [`document\hdf5\H5FDdelete`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11710)
- [`document\hdf5\H5FDdriver_query`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11723) — Allows querying a VFD ID for features before the file is opened
- [`document\hdf5\H5FDflush`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11736)
- [`document\hdf5\H5FDfree`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11750)
- [`document\hdf5\H5FDget_eoa`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11766)
- [`document\hdf5\H5FDget_eof`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11779)
- [`document\hdf5\H5FDget_vfd_handle`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11792)
- [`document\hdf5\H5FDis_driver_registered_by_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11806)
- [`document\hdf5\H5FDis_driver_registered_by_value`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11818)
- [`document\hdf5\H5FDlock`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11830)
- [`document\hdf5\H5FDonion_get_revision_count`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11843) — H5FDonion_get_revision_count() returns the number of revisions for an onion file.
- [`document\hdf5\H5FDopen`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11857)
- [`document\hdf5\H5FDquery`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11872)
- [`document\hdf5\H5FDread`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11885)
- [`document\hdf5\H5FDread_from_selection`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11902)
- [`document\hdf5\H5FDread_selection`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11922)
- [`document\hdf5\H5FDread_vector`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11942)
- [`document\hdf5\H5FDread_vector_from_selection`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11960)
- [`document\hdf5\H5FDregister`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11980)
- [`document\hdf5\H5FDset_eoa`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11992)
- [`document\hdf5\H5FDsubfiling_get_file_mapping`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12006) — H5FDsubfiling_get_file_mapping() retrieves the names of all physical subfiles that collectively make up a logical HDF5 file using the subfiling Virtual File Driver (VFD).
- [`document\hdf5\H5FDtruncate`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12020)
- [`document\hdf5\H5FDunlock`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12034)
- [`document\hdf5\H5FDunregister`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12046)
- [`document\hdf5\H5FDwrite`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12058)
- [`document\hdf5\H5FDwrite_from_selection`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12075)
- [`document\hdf5\H5FDwrite_selection`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12095)
- [`document\hdf5\H5FDwrite_vector`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12115)
- [`document\hdf5\H5FDwrite_vector_from_selection`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12133)
- [`document\hdf5\H5Fdelete`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12227) — H5Fdelete() deletes an HDF5 file filename with a file access property list fapl_id.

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

- [`document\hdf5\H5VLattr_close`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22637)
- [`document\hdf5\H5VLattr_create`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22652)
- [`document\hdf5\H5VLattr_get`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22673)
- [`document\hdf5\H5VLattr_open`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22689)
- [`document\hdf5\H5VLattr_optional`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22707)
- [`document\hdf5\H5VLattr_optional_op`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22723)
- [`document\hdf5\H5VLattr_read`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22741)
- [`document\hdf5\H5VLattr_specific`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22758)
- [`document\hdf5\H5VLattr_write`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22775)
- [`document\hdf5\H5VLblob_get`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22792)
- [`document\hdf5\H5VLblob_optional`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22809)
- [`document\hdf5\H5VLblob_put`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22824)
- [`document\hdf5\H5VLblob_specific`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22841)
- [`document\hdf5\H5VLdataset_close`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22951)
- [`document\hdf5\H5VLdataset_create`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22966)
- [`document\hdf5\H5VLdataset_get`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22988)
- [`document\hdf5\H5VLdataset_open`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23004)
- [`document\hdf5\H5VLdataset_optional`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23022)
- [`document\hdf5\H5VLdataset_optional_op`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23038)
- [`document\hdf5\H5VLdataset_read`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23056)
- [`document\hdf5\H5VLdataset_specific`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23076)
- [`document\hdf5\H5VLdataset_write`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23092)
- [`document\hdf5\H5VLdatatype_close`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23112)
- [`document\hdf5\H5VLdatatype_commit`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23127)
- [`document\hdf5\H5VLdatatype_get`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23148)
- [`document\hdf5\H5VLdatatype_open`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23164)
- [`document\hdf5\H5VLdatatype_optional`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23182)
- [`document\hdf5\H5VLdatatype_optional_op`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23198)
- [`document\hdf5\H5VLdatatype_specific`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23216)

### Forwarding file and tree operations

| Arguments | Meaning and use |
| --- | --- |
| `loc_id`, `obj_id`, `file_id`, `group_id` | An open HDF5 object ID. Loc_id supplies the object relative to which a name is resolved; other IDs directly select a file, dataset, attribute or group. |
| `name`, `src_name`, `dst_name` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `dxpl_id`, `lapl_id`, `lcpl_id`, `fapl_id`, `gapl_id`, `fcpl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `req`, `es_id` | An event set or asynchronous request; wait/cancel reports state and counts of pending/not-cancelled operations. Timeout bounds the wait as specified by HDF5. |
| `req`, `connector_id`, `args`, `obj`, `loc_params`, `file`, `grp` | A VOL connector, its object and operation arguments. Loc_params selects an object by the connector’s addressing mode; req receives an asynchronous request where one is created. |

- [`document\hdf5\H5VLfile_close`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23232)
- [`document\hdf5\H5VLfile_create`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23247)
- [`document\hdf5\H5VLfile_get`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23264)
- [`document\hdf5\H5VLfile_open`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23280)
- [`document\hdf5\H5VLfile_optional`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23296)
- [`document\hdf5\H5VLfile_optional_op`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23312)
- [`document\hdf5\H5VLfile_specific`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23330)
- [`document\hdf5\H5VLgroup_close`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23515)
- [`document\hdf5\H5VLgroup_create`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23530)
- [`document\hdf5\H5VLgroup_get`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23550)
- [`document\hdf5\H5VLgroup_open`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23566)
- [`document\hdf5\H5VLgroup_optional`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23584)
- [`document\hdf5\H5VLgroup_optional_op`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23600)
- [`document\hdf5\H5VLgroup_specific`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23618)
- [`document\hdf5\H5VLlink_copy`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23716)
- [`document\hdf5\H5VLlink_create`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23736)
- [`document\hdf5\H5VLlink_get`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23755)
- [`document\hdf5\H5VLlink_move`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23772)
- [`document\hdf5\H5VLlink_optional`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23792)
- [`document\hdf5\H5VLlink_optional_op`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23809)
- [`document\hdf5\H5VLlink_specific`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23829)
- [`document\hdf5\H5VLobject`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23874)
- [`document\hdf5\H5VLobject_copy`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23886)
- [`document\hdf5\H5VLobject_get`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23908)
- [`document\hdf5\H5VLobject_is_native`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23925) — Determines whether an object ID represents a native VOL connector object.
- [`document\hdf5\H5VLobject_open`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23938)
- [`document\hdf5\H5VLobject_optional`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23955)
- [`document\hdf5\H5VLobject_optional_op`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23972)
- [`document\hdf5\H5VLobject_specific`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23992)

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

- [`document\hdf5\H5VLclose`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22856) — H5VLclose() closes a VOL connector identifier.
- [`document\hdf5\H5VLclose_lib_context`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22868) — Closes the internal state of the HDF5 library.
- [`document\hdf5\H5VLcmp_connector_cls`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22880)
- [`document\hdf5\H5VLcmp_connector_info`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22894)
- [`document\hdf5\H5VLconnector_info_to_str`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22909)
- [`document\hdf5\H5VLconnector_str_to_info`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22923)
- [`document\hdf5\H5VLcopy_connector_info`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22937)
- [`document\hdf5\H5VLfind_opt_operation`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23346)
- [`document\hdf5\H5VLfree_connector_info`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23360)
- [`document\hdf5\H5VLfree_lib_state`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23373)
- [`document\hdf5\H5VLfree_wrap_ctx`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23385)
- [`document\hdf5\H5VLget_cap_flags`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23398)
- [`document\hdf5\H5VLget_connector_id`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23411) — H5VLget_connector_id() retrieves the registered VOL connector identifier for the specified object identifier obj_id.
- [`document\hdf5\H5VLget_connector_id_by_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23423) — H5VLget_connector_id_by_name() retrieves the identifier for a registered VOL connector with the name name.
- [`document\hdf5\H5VLget_connector_id_by_value`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23435) — H5VLget_connector_id_by_value() retrieves the identifier for a registered VOL connector with the value connector_value.
- [`document\hdf5\H5VLget_connector_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23447) — H5VLget_connector_name() retrieves up to size elements of the VOL name name associated with the object or file identifier id.
- [`document\hdf5\H5VLget_file_type`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23461)
- [`document\hdf5\H5VLget_object`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23475)
- [`document\hdf5\H5VLget_value`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23488)
- [`document\hdf5\H5VLget_wrap_ctx`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23501)
- [`document\hdf5\H5VLinitialize`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23634)
- [`document\hdf5\H5VLintrospect_get_cap_flags`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23647)
- [`document\hdf5\H5VLintrospect_get_conn_cls`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23661)
- [`document\hdf5\H5VLintrospect_opt_query`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23676)
- [`document\hdf5\H5VLis_connector_registered_by_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23692) — H5VLis_connector_registered_by_name() tests whether a VOL class has been registered or not, according to the supplied connector name name.
- [`document\hdf5\H5VLis_connector_registered_by_value`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23704) — H5VLis_connector_registered_by_value() tests whether a VOL class has been registered, according to the supplied connector value connector_value.
- [`document\hdf5\H5VLnative_addr_to_token`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23846) — Convert a haddr_t address to a native VOL connector token
- [`document\hdf5\H5VLnative_token_to_addr`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23860) — Convert a native VOL connector token to a haddr_t address
- [`document\hdf5\H5VLopen_lib_context`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24009) — Opens a new internal context for the HDF5 library.
- [`document\hdf5\H5VLoptional`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24021)
- [`document\hdf5\H5VLquery_optional`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24037) — Determine if a VOL connector supports a particular optional callback operation.
- [`document\hdf5\H5VLregister_connector`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24052) — H5VLregister_connector() registers a new VOL connector as a member of the virtual object layer class.
- [`document\hdf5\H5VLregister_connector_by_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24065) — H5VLregister_connector_by_name() registers a new VOL connector with the name connector_name as a member of the virtual object layer class.
- [`document\hdf5\H5VLregister_connector_by_value`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24078) — H5VLregister_connector_by_value() registers a new VOL connector with value connector_value as a member of the virtual object layer class.
- [`document\hdf5\H5VLregister_opt_operation`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24091)
- [`document\hdf5\H5VLrequest_cancel`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24105)
- [`document\hdf5\H5VLrequest_free`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24119)
- [`document\hdf5\H5VLrequest_notify`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24132)
- [`document\hdf5\H5VLrequest_optional`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24147)
- [`document\hdf5\H5VLrequest_optional_op`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24161)
- [`document\hdf5\H5VLrequest_specific`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24175)
- [`document\hdf5\H5VLrequest_wait`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24189)
- [`document\hdf5\H5VLrestore_lib_state`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24204)
- [`document\hdf5\H5VLretrieve_lib_state`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24216)
- [`document\hdf5\H5VLterminate`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24228)
- [`document\hdf5\H5VLtoken_cmp`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24240)
- [`document\hdf5\H5VLtoken_from_str`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24256)
- [`document\hdf5\H5VLtoken_to_str`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24272)
- [`document\hdf5\H5VLunregister_connector`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24288) — H5VLunregister_connector() removes a VOL connector identifier from the library.
- [`document\hdf5\H5VLunregister_opt_operation`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24300)
- [`document\hdf5\H5VLunwrap_object`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24313)
- [`document\hdf5\H5VLwrap_object`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24326)
- [`document\hdf5\H5VLwrap_register`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24341) — Wrap an internal object with a "wrap context" and register an hid_t for the resulting object.

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)
