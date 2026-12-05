# Access and storage properties

Access and storage properties — the HDF5 library.

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\hdf5`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| HDF5 | [Help](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L45841) | Reading and writing hierarchical datasets, multidimensional arrays and metadata. |

<a id="purpose-properties"></a>
## Access and storage properties

A property list configures creation, access or data transfer. Choose its class, set options and pass it to the matching operation; chunks, filters and caches control different aspects of storage.

### Sequential packet tables

| Arguments | Meaning and use |
| --- | --- |
| `table_id`, `loc_id` | An open HDF5 object ID. Loc_id supplies the object relative to which a name is resolved; other IDs directly select a file, dataset, attribute or group. |
| `dset_name` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `dtype_id` | A datatype ID. Mem_type_id describes the in-memory representation separately from a dataset’s stored datatype. |
| `plist_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `table_id`, `nrecords`, `data`, `pt_index`, `chunk_size`, `start`, `buff`, `bufflen` | Packet table, starting record and record count to transfer. The buffer holds records; chunk_size and compression configure storage at creation. |

- [`document\hdf5\H5PTappend`](../../docs/core_catalog/bindings/document.lm2#L54125) — Appends packets to the end of a packet table.
- [`document\hdf5\H5PTclose`](../../docs/core_catalog/bindings/document.lm2#L56461) — Closes an open packet table.
- [`document\hdf5\H5PTcreate`](../../docs/core_catalog/bindings/document.lm2#L52009) — Creates a packet table to store fixed-length or variable-length packets.
- [`document\hdf5\H5PTcreate_fl`](../../docs/core_catalog/bindings/document.lm2#L51447)
- [`document\hdf5\H5PTcreate_index`](../../docs/core_catalog/bindings/document.lm2#L56466) — Resets a packet table's index to the first packet.
- [`document\hdf5\H5PTfree_vlen_buff`](../../docs/core_catalog/bindings/document.lm2#L54113) — Releases memory allocated in the process of reading variable-length packets.
- [`document\hdf5\H5PTget_dataset`](../../docs/core_catalog/bindings/document.lm2#L56471) — Returns the backend dataset of this packet table.
- [`document\hdf5\H5PTget_index`](../../docs/core_catalog/bindings/document.lm2#L50910) — Gets the current record index for a packet table.
- [`document\hdf5\H5PTget_next`](../../docs/core_catalog/bindings/document.lm2#L54130) — Reads packets from a packet table starting at the current index.
- [`document\hdf5\H5PTget_num_packets`](../../docs/core_catalog/bindings/document.lm2#L50899) — Returns the number of packets in a packet table.
- [`document\hdf5\H5PTget_type`](../../docs/core_catalog/bindings/document.lm2#L56476) — Returns the backend datatype of this packet table.
- [`document\hdf5\H5PTis_valid`](../../docs/core_catalog/bindings/document.lm2#L56481) — Determines whether an identifier points to a packet table.
- [`document\hdf5\H5PTis_varlen`](../../docs/core_catalog/bindings/document.lm2#L56486) — Determines whether a packet table contains variable-length or fixed-length packets.
- [`document\hdf5\H5PTopen`](../../docs/core_catalog/bindings/document.lm2#L50301) — H5PTopen() opens an existing packet table in the file or group specified by loc_id. dset_name is the name of the packet table and is used to identify it in the file.
- [`document\hdf5\H5PTread_packets`](../../docs/core_catalog/bindings/document.lm2#L54474) — Reads a number of packets from a packet table.
- [`document\hdf5\H5PTset_index`](../../docs/core_catalog/bindings/document.lm2#L54406) — Sets a packet table's index.

### Driver selection and parallel access

| Arguments | Meaning and use |
| --- | --- |
| `fapl_id`, `plist_id`, `dxpl_id`, `lapl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `fa`, `fa_out`, `block_size`, `comm`, `info`, `xfer_mode`, `driver_config`, `config_ptr` | MPI communicator/Info, I/O mode and file-driver settings. Get variants return settings through the corresponding result, while set variants receive them. |

- [`document\hdf5\H5Pget_driver`](../../docs/core_catalog/bindings/document.lm2#L56219) — H5Pget_driver() returns the identifier of the low-level file driver associated with the file access property list or data transfer property list plist_id.
- [`document\hdf5\H5Pget_driver_config_str`](../../docs/core_catalog/bindings/document.lm2#L53245) — H5Pget_driver_config_str() retrieves a string representation of the configuration for the driver set on the given FAPL.
- [`document\hdf5\H5Pget_driver_info`](../../docs/core_catalog/bindings/document.lm2#L56224) — H5Pget_driver_info() returns a pointer to file driver-specific information for the low-level driver associated with the file access or data transfer property list plist_id.
- [`document\hdf5\H5Pget_dxpl_mpio`](../../docs/core_catalog/bindings/document.lm2#L49868) — H5Pget_dxpl_mpio() queries the data transfer mode currently set in the data transfer property list dxpl_id.
- [`document\hdf5\H5Pget_elink_fapl`](../../docs/core_catalog/bindings/document.lm2#L56000)
- [`document\hdf5\H5Pget_fapl_core`](../../docs/core_catalog/bindings/document.lm2#L52558) — H5Pget_fapl_core() queries the #H5FD_CORE driver properties as set by H5Pset_fapl_core().
- [`document\hdf5\H5Pget_fapl_direct`](../../docs/core_catalog/bindings/document.lm2#L51672) — H5Pget_fapl_direct() retrieves the required memory alignment (alignment), file system block size (block_size), and copy buffer size (cbuf_size) settings for the direct I/O driver, #H5FD_DIRECT, from the file access property list fapl_id.
- [`document\hdf5\H5Pget_fapl_family`](../../docs/core_catalog/bindings/document.lm2#L53068) — H5Pget_fapl_family() returns file access property list for use with the family driver.
- [`document\hdf5\H5Pget_fapl_hdfs`](../../docs/core_catalog/bindings/document.lm2#L50052) — H5Pget_fapl_hdfs() queries the #H5FD_HDFS driver properties as set by H5Pset_fapl_hdfs().
- [`document\hdf5\H5Pget_fapl_ioc`](../../docs/core_catalog/bindings/document.lm2#L49961) — H5Pget_fapl_ioc() queries the specified File Access Property List for #H5FD_IOC driver properties as set by H5Pset_fapl_ioc().
- [`document\hdf5\H5Pget_fapl_mirror`](../../docs/core_catalog/bindings/document.lm2#L50057) — H5Pget_fapl_mirror() queries the #H5FD_MIRROR driver properties as set by H5Pset_fapl_mirror().
- [`document\hdf5\H5Pget_fapl_mpio`](../../docs/core_catalog/bindings/document.lm2#L55834) — Returns MPI IO communicator information
- [`document\hdf5\H5Pget_fapl_multi`](../../docs/core_catalog/bindings/document.lm2#L51122) — H5Pget_fapl_multi() returns information about the multi-file access property list.
- [`document\hdf5\H5Pget_fapl_onion`](../../docs/core_catalog/bindings/document.lm2#L50062) — H5Pget_fapl_onion() retrieves the structure H5FD_onion_fapl_info_t from the file access property list that is set for the onion VFD driver.
- [`document\hdf5\H5Pget_fapl_ros3`](../../docs/core_catalog/bindings/document.lm2#L50067) — Queries a File Access Property List for #H5FD_ROS3 file driver properties.
- [`document\hdf5\H5Pget_fapl_ros3_block_caching`](../../docs/core_catalog/bindings/document.lm2#L51659) — Queries a File Access Property List for #H5FD_ROS3 I/O block caching parameters.
- [`document\hdf5\H5Pget_fapl_ros3_endpoint`](../../docs/core_catalog/bindings/document.lm2#L54089) — Queries a File Access Property List for #H5FD_ROS3 file driver endpoint url.
- [`document\hdf5\H5Pget_fapl_ros3_token`](../../docs/core_catalog/bindings/document.lm2#L54101) — Queries a File Access Property List for #H5FD_ROS3 file driver session/security token.
- [`document\hdf5\H5Pget_fapl_splitter`](../../docs/core_catalog/bindings/document.lm2#L49977) — Gets splitter driver properties from the the file access property list
- [`document\hdf5\H5Pget_fapl_subfiling`](../../docs/core_catalog/bindings/document.lm2#L49966) — H5Pget_fapl_subfiling() queries the specified File Access Property List for #H5FD_SUBFILING driver properties as set by H5Pset_fapl_subfiling().
- [`document\hdf5\H5Pget_mpio_actual_chunk_opt_mode`](../../docs/core_catalog/bindings/document.lm2#L50484) — H5Pget_mpio_actual_chunk_opt_mode() retrieves the type of chunk optimization performed when collective I/O was requested.
- [`document\hdf5\H5Pget_mpio_actual_io_mode`](../../docs/core_catalog/bindings/document.lm2#L50495) — H5Pget_mpio_actual_io_mode() retrieves the type of I/O performed on the selection of the current process.
- [`document\hdf5\H5Pget_mpio_no_collective_cause`](../../docs/core_catalog/bindings/document.lm2#L52881) — H5Pget_mpio_no_collective_cause() serves two purposes.
- [`document\hdf5\H5Pset_driver`](../../docs/core_catalog/bindings/document.lm2#L53787) — H5Pset_driver() sets the file driver, driver_id, for a file access or data transfer property list, plist_id, and supplies an optional struct containing the driver-specific properties, driver_info.
- [`document\hdf5\H5Pset_driver_by_name`](../../docs/core_catalog/bindings/document.lm2#L52821) — H5Pset_driver_by_name() sets the file driver, by the name driver_name, for a file access or data transfer property list, plist_id, and supplies an optional string containing the driver-specific properties, driver_config.
- [`document\hdf5\H5Pset_driver_by_value`](../../docs/core_catalog/bindings/document.lm2#L48777) — H5Pset_driver_by_value() sets the file driver, by the value driver_value, for a file access or data transfer property list, plist_id, and supplies an optional string containing the driver-specific properties, driver_config.
- [`document\hdf5\H5Pset_dxpl_mpio`](../../docs/core_catalog/bindings/document.lm2#L49080) — H5Pset_dxpl_mpio() sets the data transfer property list dxpl_id to use transfer mode xfer_mode.
- [`document\hdf5\H5Pset_dxpl_mpio_chunk_opt`](../../docs/core_catalog/bindings/document.lm2#L49064) — H5Pset_dxpl_mpio_chunk_opt() specifies whether I/O is to be performed as linked-chunk I/O or as multi-chunk I/O.
- [`document\hdf5\H5Pset_dxpl_mpio_chunk_opt_num`](../../docs/core_catalog/bindings/document.lm2#L54537) — H5Pset_dxpl_mpio_chunk_opt_num() sets a numeric threshold for the use of linked-chunk I/O.
- [`document\hdf5\H5Pset_dxpl_mpio_chunk_opt_ratio`](../../docs/core_catalog/bindings/document.lm2#L54548) — H5Pset_dxpl_mpio_chunk_opt_ratio() sets a threshold for the use of collective I/O based on the ratio of processes with collective access to a dataset with chunked storage.
- [`document\hdf5\H5Pset_dxpl_mpio_collective_opt`](../../docs/core_catalog/bindings/document.lm2#L49069) — H5Pset_dxpl_mpio_collective_opt() sets the data transfer property list dxpl_id to use transfer mode opt_mode when performing I/O.
- [`document\hdf5\H5Pset_elink_fapl`](../../docs/core_catalog/bindings/document.lm2#L56011) — H5Pset_elink_fapl() sets the file access property list, fapl_id, to be used when accessing the target file of an external link associated with lapl_id.
- [`document\hdf5\H5Pset_fapl_core`](../../docs/core_catalog/bindings/document.lm2#L54050) — H5Pset_fapl_core() modifies the file access property list to use the #H5FD_CORE driver.
- [`document\hdf5\H5Pset_fapl_direct`](../../docs/core_catalog/bindings/document.lm2#L54247) — H5Pset_fapl_direct() sets the file access property list, fapl_id, to use the direct I/O driver, #H5FD_DIRECT.
- [`document\hdf5\H5Pset_fapl_family`](../../docs/core_catalog/bindings/document.lm2#L54460) — H5Pset_fapl_family() sets the file access property list identifier, fapl_id, to use the family driver.
- [`document\hdf5\H5Pset_fapl_hdfs`](../../docs/core_catalog/bindings/document.lm2#L50026) — H5Pset_fapl_hdfs() modifies the file access property list to use the #H5FD_HDFS driver.
- [`document\hdf5\H5Pset_fapl_ioc`](../../docs/core_catalog/bindings/document.lm2#L50148) — H5Pset_fapl_ioc() modifies the File Access Property List to use the #H5FD_IOC driver.
- [`document\hdf5\H5Pset_fapl_log`](../../docs/core_catalog/bindings/document.lm2#L53469)
- [`document\hdf5\H5Pset_fapl_mirror`](../../docs/core_catalog/bindings/document.lm2#L50031) — H5Pset_fapl_mirror() modifies the file access property list to use the #H5FD_MIRROR driver.
- [`document\hdf5\H5Pset_fapl_mpio`](../../docs/core_catalog/bindings/document.lm2#L55844) — H5Pset_fapl_mpio() stores the user-supplied MPI IO parameters comm, for communicator, and info, for information, in the file access property list fapl_id.
- [`document\hdf5\H5Pset_fapl_multi`](../../docs/core_catalog/bindings/document.lm2#L52333) — H5Pset_fapl_multi() sets the file access property list fapl_id to use the multi-file driver.
- [`document\hdf5\H5Pset_fapl_onion`](../../docs/core_catalog/bindings/document.lm2#L50036) — H5Pset_fapl_onion() sets the structure H5FD_onion_fapl_info_t for the file access property list that is set for the onion VFD driver.
- [`document\hdf5\H5Pset_fapl_ros3`](../../docs/core_catalog/bindings/document.lm2#L50041) — Modifies the specified File Access Property List to use the #H5FD_ROS3 driver.
- [`document\hdf5\H5Pset_fapl_ros3_block_caching`](../../docs/core_catalog/bindings/document.lm2#L54202) — H5Pset_fapl_ros3_block_caching() sets parameters that control how the #H5FD_ROS3 driver caches I/O to reduce requests to S3.
- [`document\hdf5\H5Pset_fapl_ros3_endpoint`](../../docs/core_catalog/bindings/document.lm2#L50004) — H5Pset_fapl_ros3_endpoint() modifies an existing File Access Property List which is used by #H5FD_ROS3 driver by adding or updating the endpoint URL of the property list.
- [`document\hdf5\H5Pset_fapl_ros3_token`](../../docs/core_catalog/bindings/document.lm2#L50126) — H5Pset_fapl_ros3_token() modifies an existing File Access Property List which is used by #H5FD_ROS3 driver by adding or updating the session/security token of the property list.
- [`document\hdf5\H5Pset_fapl_sec2`](../../docs/core_catalog/bindings/document.lm2#L55812) — H5Pset_fapl_sec2() modifies the file access property list to use the #H5FD_SEC2 driver.
- [`document\hdf5\H5Pset_fapl_split`](../../docs/core_catalog/bindings/document.lm2#L52024) — H5Pset_fapl_split() is a compatibility function that enables the multi-file driver to emulate the split driver from HDF5 Releases 1.0 and 1.2.
- [`document\hdf5\H5Pset_fapl_splitter`](../../docs/core_catalog/bindings/document.lm2#L49982) — H5Pset_fapl_splitter() sets the file access property list identifier, fapl_id, to use the splitter driver.
- [`document\hdf5\H5Pset_fapl_stdio`](../../docs/core_catalog/bindings/document.lm2#L55817) — H5Pset_fapl_stdio() modifies the file access property list to use the stdio VFD, which uses I/O calls from stdio.h.
- [`document\hdf5\H5Pset_fapl_subfiling`](../../docs/core_catalog/bindings/document.lm2#L50153) — H5Pset_fapl_subfiling() modifies the File Access Property List to use the #H5FD_SUBFILING driver.
- [`document\hdf5\H5Pset_fapl_windows`](../../docs/core_catalog/bindings/document.lm2#L55822) — H5Pset_fapl_windows() sets the default HDF5 Windows I/O driver on Windows systems.

### Layout, chunks and filters

| Arguments | Meaning and use |
| --- | --- |
| `name` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `type_id` | A datatype ID. Mem_type_id describes the in-memory representation separately from a dataset’s stored datatype. |
| `plist_id`, `dcpl_id`, `dapl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `op_data`, `func` | An iteration/conversion callback and its user state. The callback receives current-object information according to its contract. |
| `cd_nelmts`, `cd_values`, `flags`, `filter`, `dim`, `fill_time`, `alloc_time`, `value` | Chunk dimensions, filter and parameter array, compression level and fill/allocation mode. Supply a fill value with its type_id. |

- [`document\hdf5\H5Pall_filters_avail`](../../docs/core_catalog/bindings/document.lm2#L56189) — H5Pall_filters_avail() verifies that all of the filters set in the dataset or group creation property list plist_id are currently available.
- [`document\hdf5\H5Pfill_value_defined`](../../docs/core_catalog/bindings/document.lm2#L50473) — H5Pfill_value_defined() determines whether a fill value is defined in the dataset creation property list plist.
- [`document\hdf5\H5Pget_alloc_time`](../../docs/core_catalog/bindings/document.lm2#L50517) — H5Pget_alloc_time() retrieves the timing for allocating storage space for a dataset's raw data.
- [`document\hdf5\H5Pget_chunk`](../../docs/core_catalog/bindings/document.lm2#L48725) — H5Pget_chunk() retrieves the size of chunks for the raw data of a chunked layout dataset.
- [`document\hdf5\H5Pget_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L51646) — H5Pget_chunk_cache() retrieves the number of chunk slots in the raw data chunk cache hash table, the maximum possible number of bytes in the raw data chunk cache, and the preemption policy value.
- [`document\hdf5\H5Pget_chunk_opts`](../../docs/core_catalog/bindings/document.lm2#L50778) — H5Pget_chunk_opts() retrieves the edge chunk option setting stored in the dataset creation property list plist_id.
- [`document\hdf5\H5Pget_external`](../../docs/core_catalog/bindings/document.lm2#L54901) — H5Pget_external() returns information about an external file.
- [`document\hdf5\H5Pget_external_count`](../../docs/core_catalog/bindings/document.lm2#L56234) — H5Pget_external_count() returns the number of external files for the specified dataset.
- [`document\hdf5\H5Pget_fill_time`](../../docs/core_catalog/bindings/document.lm2#L50647) — H5Pget_fill_time() examines the dataset creation property list plist_id to determine when fill values are to be written to a dataset.
- [`document\hdf5\H5Pget_fill_value`](../../docs/core_catalog/bindings/document.lm2#L53811) — H5Pget_fill_value() returns the dataset fill value defined in the dataset creation property list plist_id.
- [`document\hdf5\H5Pget_filter1`](../../docs/core_catalog/bindings/document.lm2#L54853)
- [`document\hdf5\H5Pget_filter2`](../../docs/core_catalog/bindings/document.lm2#L54871) — H5Pget_filter2() returns information about a filter specified by its filter number, in a filter pipeline specified by the property list with which it is associated.
- [`document\hdf5\H5Pget_filter_by_id1`](../../docs/core_catalog/bindings/document.lm2#L48794)
- [`document\hdf5\H5Pget_filter_by_id2`](../../docs/core_catalog/bindings/document.lm2#L48812) — H5Pget_filter_by_id2() returns information about the filter specified in filter_id, a filter identifier.
- [`document\hdf5\H5Pget_layout`](../../docs/core_catalog/bindings/document.lm2#L56239) — H5Pget_layout() returns the layout of the raw data for a dataset.
- [`document\hdf5\H5Pget_nfilters`](../../docs/core_catalog/bindings/document.lm2#L56244) — H5Pget_nfilters() returns the number of filters defined in the filter pipeline associated with the property list plist_id.
- [`document\hdf5\H5Pget_virtual_count`](../../docs/core_catalog/bindings/document.lm2#L49769) — H5Pget_virtual_count() gets the number of mappings for a virtual dataset that has the creation property list specified by dcpl_id.
- [`document\hdf5\H5Pget_virtual_dsetname`](../../docs/core_catalog/bindings/document.lm2#L54158) — H5Pget_virtual_dsetname() takes the dataset creation property list for the virtual dataset, dcpl_id, the mapping index, index, the size of the dataset name for a source dataset, size, and retrieves the name of the source dataset used in the mapping.
- [`document\hdf5\H5Pget_virtual_filename`](../../docs/core_catalog/bindings/document.lm2#L54163) — H5Pget_virtual_filename() takes the dataset creation property list for the virtual dataset, dcpl_id, the mapping index, index, the size of the filename for a source dataset, size, and retrieves the name of the file for a source dataset used in the mapping.
- [`document\hdf5\H5Pget_virtual_prefix`](../../docs/core_catalog/bindings/document.lm2#L53209) — H5Pget_virtual_prefix() retrieves the prefix applied to the path of any VDS source files traversed.
- [`document\hdf5\H5Pget_virtual_printf_gap`](../../docs/core_catalog/bindings/document.lm2#L49731) — H5Pget_virtual_printf_gap() returns the maximum number of missing printf-style files and/or datasets for determining the extent of an unlimited virtual dataaset, gap_size, using the access property list for the virtual dataset, dapl_id.
- [`document\hdf5\H5Pget_virtual_spatial_tree`](../../docs/core_catalog/bindings/document.lm2#L49791) — H5Pget_virtual_spatial_tree() retrieves the use spatial tree flag setting for the dataset creation property list dcpl_id.
- [`document\hdf5\H5Pget_virtual_srcspace`](../../docs/core_catalog/bindings/document.lm2#L53933) — H5Pget_virtual_srcspace() takes the dataset creation property list for the virtual dataset, dcpl_id, and the mapping index, index, and returns a dataspace identifier for the selection within the source dataset used in the mapping.
- [`document\hdf5\H5Pget_virtual_view`](../../docs/core_catalog/bindings/document.lm2#L49758) — H5Pget_virtual_view() takes the virtual dataset access property list, dapl_id, and retrieves the flag, view, set by the H5Pset_virtual_view() call.
- [`document\hdf5\H5Pget_virtual_vspace`](../../docs/core_catalog/bindings/document.lm2#L53938) — H5Pget_virtual_vspace() takes the dataset creation property list for the virtual dataset, dcpl_id, and the mapping index, index, and returns a dataspace identifier for the selection within the virtual dataset used in the mapping.
- [`document\hdf5\H5Pmodify_filter`](../../docs/core_catalog/bindings/document.lm2#L48842) — H5Pmodify_filter() modifies the specified filter in the filter pipeline. plist_id must be a dataset or group creation property list.
- [`document\hdf5\H5Premove_filter`](../../docs/core_catalog/bindings/document.lm2#L48712) — H5Premove_filter() removes the specified filter from the filter pipeline in the dataset or group creation property list plist_id.
- [`document\hdf5\H5Pset_alloc_time`](../../docs/core_catalog/bindings/document.lm2#L49151) — H5Pset_alloc_time() sets up the timing for the allocation of storage space for a dataset's raw data.
- [`document\hdf5\H5Pset_chunk`](../../docs/core_catalog/bindings/document.lm2#L48737) — H5Pset_chunk() sets the size of the chunks used to store a chunked layout dataset.
- [`document\hdf5\H5Pset_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L54216) — H5Pset_chunk_cache() sets the number of elements, the total number of bytes, and the preemption policy value in the raw data chunk cache on a dataset access property list.
- [`document\hdf5\H5Pset_chunk_opts`](../../docs/core_catalog/bindings/document.lm2#L54696) — H5Pset_chunk_opts() sets the edge chunk option in the dataset creation property list dcpl_id.
- [`document\hdf5\H5Pset_deflate`](../../docs/core_catalog/bindings/document.lm2#L54674) — H5Pset_deflate() sets the deflate compression method and the compression level, level, for a dataset or group creation property list, plist_id.
- [`document\hdf5\H5Pset_external`](../../docs/core_catalog/bindings/document.lm2#L52317) — Adds an external file to the list of external files
- [`document\hdf5\H5Pset_fill_time`](../../docs/core_catalog/bindings/document.lm2#L49184) — H5Pset_fill_time() sets up the timing for writing fill values to a dataset.
- [`document\hdf5\H5Pset_fill_value`](../../docs/core_catalog/bindings/document.lm2#L53816) — H5Pset_fill_value() sets the fill value for a dataset in the dataset creation property list. value is interpreted as being of datatype type_id.
- [`document\hdf5\H5Pset_filter`](../../docs/core_catalog/bindings/document.lm2#L48847)
- [`document\hdf5\H5Pset_filter_callback`](../../docs/core_catalog/bindings/document.lm2#L48928)
- [`document\hdf5\H5Pset_fletcher32`](../../docs/core_catalog/bindings/document.lm2#L56254) — H5Pset_fletcher32() sets the Fletcher32 checksum filter in the dataset or group creation property list plist_id.
- [`document\hdf5\H5Pset_layout`](../../docs/core_catalog/bindings/document.lm2#L49195) — H5Pset_layout() sets the type of storage used to store the raw data for a dataset.
- [`document\hdf5\H5Pset_scaleoffset`](../../docs/core_catalog/bindings/document.lm2#L49321) — H5Pset_scaleoffset() sets the scale-offset filter, #H5Z_FILTER_SCALEOFFSET, for a dataset.
- [`document\hdf5\H5Pset_shuffle`](../../docs/core_catalog/bindings/document.lm2#L56264) — H5Pset_shuffle() sets the shuffle filter, #H5Z_FILTER_SHUFFLE, in the dataset creation property list plist_id.
- [`document\hdf5\H5Pset_szip`](../../docs/core_catalog/bindings/document.lm2#L54981)
- [`document\hdf5\H5Pset_virtual`](../../docs/core_catalog/bindings/document.lm2#L53595) — H5Pset_virtual() maps elements of the virtual dataset (VDS) described by the virtual dataspace identifier vspace_id to the elements of the source dataset described by the source dataset dataspace identifier src_space_id.
- [`document\hdf5\H5Pset_virtual_prefix`](../../docs/core_catalog/bindings/document.lm2#L49747) — H5Pset_virtual_prefix() sets the prefix to be applied to the path of any VDS source files traversed.
- [`document\hdf5\H5Pset_virtual_printf_gap`](../../docs/core_catalog/bindings/document.lm2#L54302) — H5Pset_virtual_printf_gap() sets the access property list for the virtual dataset, dapl_id, to instruct the library to stop looking for the mapped data stored in the files and/or datasets with the printf-style names after not finding gap_size files and/or datasets.
- [`document\hdf5\H5Pset_virtual_spatial_tree`](../../docs/core_catalog/bindings/document.lm2#L48542) — H5Pset_virtual_spatial_tree() sets the use-tree flag for the dataset creation property list dcpl_id.
- [`document\hdf5\H5Pset_virtual_view`](../../docs/core_catalog/bindings/document.lm2#L49053) — H5Pset_virtual_view() takes the access property list for the virtual dataset, dapl_id, and the flag, view, and sets the VDS view according to the flag value.

### Caches and buffering

| Arguments | Meaning and use |
| --- | --- |
| `plist_id`, `fapl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `size`, `rdcc_nslots`, `rdcc_nbytes`, `rdcc_w0`, `threshold`, `alignment`, `tconv`, `bkg` | Cache/buffer capacity, hash-slot count and eviction policy; threshold/alignment controls alignment, while tconv/bkg supplies datatype-conversion workspace. |

- [`document\hdf5\H5Pget_alignment`](../../docs/core_catalog/bindings/document.lm2#L52582) — H5Pget_alignment() retrieves the current settings for alignment properties from a file access property list.
- [`document\hdf5\H5Pget_all_coll_metadata_ops`](../../docs/core_catalog/bindings/document.lm2#L50702) — H5Pget_all_coll_metadata_ops() retrieves the collective metadata read setting from the access property list plist_id into is_collective.
- [`document\hdf5\H5Pget_buffer`](../../docs/core_catalog/bindings/document.lm2#L52975) — H5Pget_buffer() reads values previously set with H5Pset_buffer().
- [`document\hdf5\H5Pget_cache`](../../docs/core_catalog/bindings/document.lm2#L52473) — H5Pget_cache() retrieves the maximum possible number of elements in the raw data chunk cache, the maximum possible number of bytes in the raw data chunk cache, and the preemption policy value.
- [`document\hdf5\H5Pget_coll_metadata_write`](../../docs/core_catalog/bindings/document.lm2#L50707) — H5Pget_coll_metadata_write() retrieves the collective metadata write setting from the file access property into is_collective.
- [`document\hdf5\H5Pget_elink_file_cache_size`](../../docs/core_catalog/bindings/document.lm2#L50614) — H5Pget_elink_file_cache_size() retrieves the number of files that can be held open in an external link open file cache.
- [`document\hdf5\H5Pget_file_space_page_size`](../../docs/core_catalog/bindings/document.lm2#L50669) — H5Pget_file_space_page_size() retrieves the file space page size for paged aggregation in the parameter fsp_size.
- [`document\hdf5\H5Pget_meta_block_size`](../../docs/core_catalog/bindings/document.lm2#L50105) — Returns the current metadata block size setting
- [`document\hdf5\H5Pget_metadata_read_attempts`](../../docs/core_catalog/bindings/document.lm2#L50528) — H5Pget_metadata_read_attempts() retrieves the number of read attempts that is set in the file access property list plist_id.
- [`document\hdf5\H5Pget_page_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L51797) — H5Pget_page_buffer_size() retrieves buf_size, the maximum size in bytes of the page buffer, min_meta_perc, the minimum metadata percentage, and min_raw_perc, the minimum raw data percentage.
- [`document\hdf5\H5Pget_sieve_buf_size`](../../docs/core_catalog/bindings/document.lm2#L50110) — H5Pget_sieve_buf_size() retrieves, size, the current maximum size of the data sieve buffer.
- [`document\hdf5\H5Pset_alignment`](../../docs/core_catalog/bindings/document.lm2#L54487) — H5Pset_alignment() sets the alignment properties of a file access property list so that any file object greater than or equal in size to threshold bytes will be aligned on an address that is a multiple of alignment.
- [`document\hdf5\H5Pset_all_coll_metadata_ops`](../../docs/core_catalog/bindings/document.lm2#L48608) — H5Pset_all_coll_metadata_ops() sets the metadata I/O mode for read operations in the access property list plist_id.
- [`document\hdf5\H5Pset_buffer`](../../docs/core_catalog/bindings/document.lm2#L54144) — Sets type conversion and background buffers
- [`document\hdf5\H5Pset_cache`](../../docs/core_catalog/bindings/document.lm2#L48827) — H5Pset_cache() sets the number of elements, the total number of bytes, and the preemption policy value for all datasets in a file on the file's file access property list.
- [`document\hdf5\H5Pset_coll_metadata_write`](../../docs/core_catalog/bindings/document.lm2#L48613) — H5Pset_coll_metadata_write() tells the HDF5 library whether to perform metadata writes collectively (1) or independently (0).
- [`document\hdf5\H5Pset_elink_file_cache_size`](../../docs/core_catalog/bindings/document.lm2#L54652) — H5Pset_elink_file_cache_size() specifies the number of files that will be held open in an external link open file cache.
- [`document\hdf5\H5Pset_file_space_page_size`](../../docs/core_catalog/bindings/document.lm2#L54384) — H5Pset_file_space_page_size() sets the file space page size fsp_size used in paged aggregation and paged buffering.
- [`document\hdf5\H5Pset_meta_block_size`](../../docs/core_catalog/bindings/document.lm2#L54324) — H5Pset_meta_block_size() sets the minimum size, in bytes, of metadata block allocations when #H5FD_FEAT_AGGREGATE_METADATA is set by a VFL driver.
- [`document\hdf5\H5Pset_metadata_read_attempts`](../../docs/core_catalog/bindings/document.lm2#L54603) — H5Pset_metadata_read_attempts() sets the number of reads that the library will try when reading checksummed metadata in an HDF5 file opened with SWMR access.
- [`document\hdf5\H5Pset_page_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L54290) — H5Pset_page_buffer_size() sets buf_size, the maximum size in bytes of the page buffer.
- [`document\hdf5\H5Pset_sieve_buf_size`](../../docs/core_catalog/bindings/document.lm2#L53960) — H5Pset_sieve_buf_size() sets size, the maximum size in bytes of the data sieve buffer, which is used by file drivers that are capable of using data sieving.

### Object creation and name resolution

| Arguments | Meaning and use |
| --- | --- |
| `plist_id`, `lapl_id`, `dcpl_id`, `dapl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `func`, `op_data`, `udata` | An iteration/conversion callback and its user state. The callback receives current-object information according to its contract. |
| `crt_order_flags`, `max_compact`, `min_dense`, `prefix`, `encoding`, `copy_options`, `crt_intmd`, `nlinks` | Creation order, compact/dense storage thresholds, name encoding and link-resolution/copying rules. |

- [`document\hdf5\H5Pget_attr_creation_order`](../../docs/core_catalog/bindings/document.lm2#L50598) — H5Pget_attr_creation_order() retrieves the settings for tracking and indexing attribute creation order on an object.
- [`document\hdf5\H5Pget_attr_phase_change`](../../docs/core_catalog/bindings/document.lm2#L52905) — H5Pget_attr_phase_change() retrieves threshold values for attribute storage on an object.
- [`document\hdf5\H5Pget_char_encoding`](../../docs/core_catalog/bindings/document.lm2#L50625) — H5Pget_char_encoding() retrieves the character encoding used to encode link or attribute names that are created with the property list plist_id.
- [`document\hdf5\H5Pget_copy_object`](../../docs/core_catalog/bindings/document.lm2#L50576) — H5Pget_copy_object() retrieves the properties currently specified in the object copy property list plist_id, which will be invoked when a new copy is made of an existing object.
- [`document\hdf5\H5Pget_create_intermediate_group`](../../docs/core_catalog/bindings/document.lm2#L50587) — H5Pget_create_intermediate_group() determines whether the link creation property list plist_id is set to allow functions that create objects in groups different from the current working group to create intermediate groups that may be missing in the path of a new or moved object.
- [`document\hdf5\H5Pget_dset_no_attrs_hint`](../../docs/core_catalog/bindings/document.lm2#L49780) — H5Pget_dset_no_attrs_hint() retrieves the no dataset attributes hint setting for the dataset creation property list dcpl_id.
- [`document\hdf5\H5Pget_efile_prefix`](../../docs/core_catalog/bindings/document.lm2#L53204) — H5Pget_efile_prefix() retrieves the file system path prefix for locating external files associated with a dataset that uses external storage.
- [`document\hdf5\H5Pget_elink_acc_flags`](../../docs/core_catalog/bindings/document.lm2#L50279) — H5Pget_elink_acc_flags() retrieves the file access flag used to open an external link target file from the specified link access property list.
- [`document\hdf5\H5Pget_elink_cb`](../../docs/core_catalog/bindings/document.lm2#L52654) — H5Pget_elink_cb() retrieves the user-defined external link traversal callback function defined in the specified link access property list.
- [`document\hdf5\H5Pget_elink_prefix`](../../docs/core_catalog/bindings/document.lm2#L53334) — H5Pget_elink_prefix() retrieves the prefix applied to the path of any external links traversed.
- [`document\hdf5\H5Pget_est_link_info`](../../docs/core_catalog/bindings/document.lm2#L52833) — H5Pget_est_link_info() retrieves two settings from the group creation property list plist_id: the estimated number of links that are expected to be inserted into a group created with the property list and the estimated average length of those link names.
- [`document\hdf5\H5Pget_link_creation_order`](../../docs/core_catalog/bindings/document.lm2#L50603) — H5Pget_link_creation_order() queries the group or file creation property list, plist_id, and returns a flag indicating whether link creation order is tracked and/or indexed in a group.
- [`document\hdf5\H5Pget_link_phase_change`](../../docs/core_catalog/bindings/document.lm2#L52910) — H5Pget_link_phase_change() queries the maximum number of entries for a compact group and the minimum number of links to require before converting a group to a dense form.
- [`document\hdf5\H5Pget_nlinks`](../../docs/core_catalog/bindings/document.lm2#L50756) — H5Pget_nlinks() retrieves the maximum number of soft or user-defined link traversals allowed, nlinks, before the library assumes it has found a cycle and aborts the traversal.
- [`document\hdf5\H5Pget_object_flush_cb`](../../docs/core_catalog/bindings/document.lm2#L52857) — H5Pget_object_flush_cb() gets the user-defined callback function that is set in the file access property list fapl_id and stored in the parameter func.
- [`document\hdf5\H5Pset_attr_creation_order`](../../docs/core_catalog/bindings/document.lm2#L54636) — H5Pset_attr_creation_order() sets flags for tracking and indexing attribute creation order on an object.
- [`document\hdf5\H5Pset_attr_phase_change`](../../docs/core_catalog/bindings/document.lm2#L54952) — H5Pset_attr_phase_change() sets threshold values for attribute storage on an object.
- [`document\hdf5\H5Pset_char_encoding`](../../docs/core_catalog/bindings/document.lm2#L49173) — H5Pset_char_encoding() sets the character encoding used for the names of links (which provide the names by which objects are referenced) or attributes created with the property list plist_id.
- [`document\hdf5\H5Pset_copy_object`](../../docs/core_catalog/bindings/document.lm2#L54614) — H5Pset_copy_object() sets properties in the object copy property list plist_id.
- [`document\hdf5\H5Pset_create_intermediate_group`](../../docs/core_catalog/bindings/document.lm2#L54625)
- [`document\hdf5\H5Pset_dset_no_attrs_hint`](../../docs/core_catalog/bindings/document.lm2#L48531) — H5Pset_dset_no_attrs_hint() sets the no dataset attributes hint setting for the dataset creation property list dcpl_id.
- [`document\hdf5\H5Pset_efile_prefix`](../../docs/core_catalog/bindings/document.lm2#L49742) — H5Pset_efile_prefix() sets the prefix used to locate raw data files for a dataset that uses external storage.
- [`document\hdf5\H5Pset_elink_acc_flags`](../../docs/core_catalog/bindings/document.lm2#L54581) — H5Pset_elink_acc_flags() specifies the file access flag to use to open the target file of an external link.
- [`document\hdf5\H5Pset_elink_cb`](../../docs/core_catalog/bindings/document.lm2#L48916) — H5Pset_elink_cb() sets a user-defined external link traversal callback function in the link access property list lapl_id.
- [`document\hdf5\H5Pset_elink_prefix`](../../docs/core_catalog/bindings/document.lm2#L50800) — H5Pset_elink_prefix() sets the prefix to be applied to the path of any external links traversed.
- [`document\hdf5\H5Pset_est_link_info`](../../docs/core_catalog/bindings/document.lm2#L54928) — H5Pset_est_link_info() inserts two settings into the group creation property list plist_id: the estimated number of links that are expected to be inserted into a group created with the property list and the estimated average length of those link names.
- [`document\hdf5\H5Pset_link_creation_order`](../../docs/core_catalog/bindings/document.lm2#L54641) — H5Pset_link_creation_order() sets flags for tracking and indexing links on creation order in groups created with the group (or file) creation property list plist_id.
- [`document\hdf5\H5Pset_link_phase_change`](../../docs/core_catalog/bindings/document.lm2#L54957) — H5Pset_link_phase_change() sets the maximum number of entries for a compact group and the minimum number of links to allow before converting a dense group back to the compact format.
- [`document\hdf5\H5Pset_nlinks`](../../docs/core_catalog/bindings/document.lm2#L53971) — H5Pset_nlinks() sets the maximum number of soft or user-defined link traversals allowed, nlinks, before the library assumes it has found a cycle and aborts the traversal.
- [`document\hdf5\H5Pset_object_flush_cb`](../../docs/core_catalog/bindings/document.lm2#L48945) — H5Pset_object_flush_cb() sets the callback function to invoke in the file access property list plist_id whenever an object flush occurs in the file.

### File and metadata-structure settings

| Arguments | Meaning and use |
| --- | --- |
| `plist_id`, `fapl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `strategy`, `threshold`, `page_size`, `persist`, `offset`, `degree`, `low`, `high` | Free-space strategy, page/address sizes and file-format version bounds; file-locking flags control file lock behavior. |

- [`document\hdf5\H5Pget_btree_ratios`](../../docs/core_catalog/bindings/document.lm2#L51810) — H5Pget_btree_ratios() returns the B-tree split ratios for a dataset transfer property list.
- [`document\hdf5\H5Pget_core_write_tracking`](../../docs/core_catalog/bindings/document.lm2#L52570) — H5Pget_core_write_tracking() retrieves information about the write tracking feature used by the core VFD.
- [`document\hdf5\H5Pget_family_offset`](../../docs/core_catalog/bindings/document.lm2#L50089) — H5Pget_family_offset() retrieves the value of offset from the file access property list fapl_id so that the user application can retrieve a file handle for low-level access to a particular member of a family of files.
- [`document\hdf5\H5Pget_fclose_degree`](../../docs/core_catalog/bindings/document.lm2#L49993) — H5Pget_fclose_degree() returns the current setting of the file close degree property degree in the file access property list fapl_id.
- [`document\hdf5\H5Pget_file_image`](../../docs/core_catalog/bindings/document.lm2#L52546) — H5Pget_file_image() allows an application to retrieve a copy of the file image designated for a VFD to use as the initial contents of a file.
- [`document\hdf5\H5Pget_file_image_callbacks`](../../docs/core_catalog/bindings/document.lm2#L49945) — H5Pget_file_image_callbacks() retrieves the callback routines set for working with file images opened with the file access property list fapl_id.
- [`document\hdf5\H5Pget_file_locking`](../../docs/core_catalog/bindings/document.lm2#L52594) — H5Pget_file_locking() retrieves the file locking property values for the file access property list specified by fapl_id.
- [`document\hdf5\H5Pget_file_space`](../../docs/core_catalog/bindings/document.lm2#L52963)
- [`document\hdf5\H5Pget_file_space_strategy`](../../docs/core_catalog/bindings/document.lm2#L51823) — H5Pget_file_space_strategy() retrieves the file space handling strategy, the persisting free-space condition and the threshold value in the parameters strategy, persist and threshold respectively.
- [`document\hdf5\H5Pget_istore_k`](../../docs/core_catalog/bindings/document.lm2#L50680) — H5Pget_istore_k() queries the 1/2 rank of an indexed storage B-tree.
- [`document\hdf5\H5Pget_libver_bounds`](../../docs/core_catalog/bindings/document.lm2#L52893) — H5Pget_libver_bounds() retrieves the lower and upper bounds on the HDF5 library release versions that indirectly determine the object format versions used when creating objects in the file.
- [`document\hdf5\H5Pget_local_heap_size_hint`](../../docs/core_catalog/bindings/document.lm2#L50833) — H5Pget_local_heap_size_hint() queries the group creation property list, plist_id, for the anticipated size of the local heap, size_hint, for original-style groups, i.e., for groups of the style used prior to HDF5 Release 1.8.0.
- [`document\hdf5\H5Pget_multi_type`](../../docs/core_catalog/bindings/document.lm2#L50137) — H5Pget_multi_type() retrieves the type of data setting from the file access or data transfer property list fapl_id.
- [`document\hdf5\H5Pget_relax_file_integrity_checks`](../../docs/core_catalog/bindings/document.lm2#L50658) — H5Pget_relax_file_integrity_checks() retrieves the relaxed file integrity check value into flags for the file access property list specified in plist_id.
- [`document\hdf5\H5Pget_shared_mesg_index`](../../docs/core_catalog/bindings/document.lm2#L54821) — H5Pget_shared_mesg_index() retrieves the message type and minimum message size settings from the file creation property list plist_id for the shared object header message index specified by index_num.
- [`document\hdf5\H5Pget_shared_mesg_nindexes`](../../docs/core_catalog/bindings/document.lm2#L50745) — H5Pget_shared_mesg_nindexes() retrieves the number of shared object header message indexes in the specified file creation property list plist_id.
- [`document\hdf5\H5Pget_shared_mesg_phase_change`](../../docs/core_catalog/bindings/document.lm2#L52922) — H5Pget_shared_mesg_phase_change() retrieves the threshold values for storage of shared object header message indexes in a file.
- [`document\hdf5\H5Pget_sizes`](../../docs/core_catalog/bindings/document.lm2#L52951) — H5Pget_sizes() retrieves the size of the offsets and lengths used in an HDF5 file.
- [`document\hdf5\H5Pget_small_data_block_size`](../../docs/core_catalog/bindings/document.lm2#L50115) — H5Pget_small_data_block_size() retrieves the current setting for the size of the small data block.
- [`document\hdf5\H5Pget_sym_k`](../../docs/core_catalog/bindings/document.lm2#L52869) — H5Pget_sym_k() retrieves the size of the symbol table B-tree 1/2 rank and the symbol table leaf node 1/2 size.
- [`document\hdf5\H5Pget_userblock`](../../docs/core_catalog/bindings/document.lm2#L50822) — H5Pget_userblock() retrieves the size of a user block in a file creation property list.
- [`document\hdf5\H5Pset_btree_ratios`](../../docs/core_catalog/bindings/document.lm2#L48700) — H5Pset_btree_ratios() sets the B-tree split ratios for a dataset transfer property list.
- [`document\hdf5\H5Pset_core_write_tracking`](../../docs/core_catalog/bindings/document.lm2#L48686) — Sets write tracking information for core driver, #H5FD_CORE
- [`document\hdf5\H5Pset_family_offset`](../../docs/core_catalog/bindings/document.lm2#L54313) — H5Pset_family_offset() sets the offset property in the file access property list fapl_id so that the user application can retrieve a file handle for low-level access to a particular member of a family of files.
- [`document\hdf5\H5Pset_fclose_degree`](../../docs/core_catalog/bindings/document.lm2#L49091) — H5Pset_fclose_degree() sets the file close degree property degree in the file access property list fapl_id.
- [`document\hdf5\H5Pset_file_image`](../../docs/core_catalog/bindings/document.lm2#L53233) — H5Pset_file_image() allows an application to provide a file image to be used as the initial contents of a file.
- [`document\hdf5\H5Pset_file_image_callbacks`](../../docs/core_catalog/bindings/document.lm2#L49950)
- [`document\hdf5\H5Pset_file_locking`](../../docs/core_catalog/bindings/document.lm2#L48659) — H5Pset_file_locking() overrides the default file locking flag setting that was set when the library was configured.
- [`document\hdf5\H5Pset_file_space`](../../docs/core_catalog/bindings/document.lm2#L49675)
- [`document\hdf5\H5Pset_file_space_strategy`](../../docs/core_catalog/bindings/document.lm2#L49308) — H5Pset_file_space_strategy() sets the file space handling strategy, specifies persisting free-space or not (persist), and sets the free-space section size threshold in the file creation property list plist_id.
- [`document\hdf5\H5Pset_istore_k`](../../docs/core_catalog/bindings/document.lm2#L54663) — H5Pset_istore_k() sets the size of the parameter used to control the B-trees for indexing chunked datasets.
- [`document\hdf5\H5Pset_libver_bounds`](../../docs/core_catalog/bindings/document.lm2#L49623)
- [`document\hdf5\H5Pset_local_heap_size_hint`](../../docs/core_catalog/bindings/document.lm2#L53993)
- [`document\hdf5\H5Pset_multi_type`](../../docs/core_catalog/bindings/document.lm2#L49102) — H5Pset_multi_type() sets the \Emph{type of data} property in the file access property list fapl_id.
- [`document\hdf5\H5Pset_relax_file_integrity_checks`](../../docs/core_catalog/bindings/document.lm2#L54373) — Relax file integrity checks that may issue errors for some valid files
- [`document\hdf5\H5Pset_shared_mesg_index`](../../docs/core_catalog/bindings/document.lm2#L54995) — H5Pset_shared_mesg_index() is used to configure the specified shared object header message index, setting the types of messages that may be stored in the index and the minimum size of each message.
- [`document\hdf5\H5Pset_shared_mesg_nindexes`](../../docs/core_catalog/bindings/document.lm2#L54685) — H5Pset_shared_mesg_nindexes() sets the number of shared object header message indexes in the specified file creation property list.
- [`document\hdf5\H5Pset_shared_mesg_phase_change`](../../docs/core_catalog/bindings/document.lm2#L54969) — H5Pset_shared_mesg_phase_change() sets threshold values for storage of shared object header message indexes in a file.
- [`document\hdf5\H5Pset_sizes`](../../docs/core_catalog/bindings/document.lm2#L54188) — H5Pset_sizes() sets the byte size of the offsets and lengths used to address objects in an HDF5 file.
- [`document\hdf5\H5Pset_small_data_block_size`](../../docs/core_catalog/bindings/document.lm2#L54329) — H5Pset_small_data_block_size() reserves blocks of size bytes for the contiguous storage of the raw data portion of \Emph{small} datasets.
- [`document\hdf5\H5Pset_sym_k`](../../docs/core_catalog/bindings/document.lm2#L54940) — H5Pset_sym_k() sets the size of parameters used to control the symbol table nodes.
- [`document\hdf5\H5Pset_userblock`](../../docs/core_catalog/bindings/document.lm2#L54395) — H5Pset_userblock() sets the user block size of a file creation property list.

### Data conversion and transfer

| Arguments | Meaning and use |
| --- | --- |
| `dims` | A dataspace/selection: rank/dims describes shape, and start/stride/count/block defines a hyperslab. Mem_space_id and file_space_id map selected memory and file elements. |
| `plist_id`, `dxpl_id`, `dapl_id`, `fapl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `func`, `udata` | An iteration/conversion callback and its user state. The callback receives current-object information according to its contract. |
| `expression`, `boundary`, `alloc_func`, `alloc_info`, `free_func`, `free_info`, `selection_io_mode`, `dims` | A data-transform expression, append-callback boundary and variable-length-data allocators with their state; selection_io_mode selects selection I/O behavior. |

- [`document\hdf5\H5Pget_actual_selection_io_mode`](../../docs/core_catalog/bindings/document.lm2#L50506) — H5Pget_actual_selection_io_mode() allows the user to determine which type(s) of I/O were actually performed on raw data during the last I/O operation which used plist_id.
- [`document\hdf5\H5Pget_append_flush`](../../docs/core_catalog/bindings/document.lm2#L54737) — H5Pget_append_flush() obtains the following information from the dataset access property list, dapl_id.
- [`document\hdf5\H5Pget_data_transform`](../../docs/core_catalog/bindings/document.lm2#L53322) — H5Pget_data_transform() retrieves the data transform expression previously set in the dataset transfer property list plist_id by H5Pset_data_transform().
- [`document\hdf5\H5Pget_edc_check`](../../docs/core_catalog/bindings/document.lm2#L56229) — H5Pget_edc_check() queries the dataset transfer property list plist to determine whether error detection is enabled for data read operations.
- [`document\hdf5\H5Pget_hyper_vector_size`](../../docs/core_catalog/bindings/document.lm2#L50100) — H5Pget_hyper_vector_size() retrieves the number of I/O vectors to be accumulated in memory before being issued to the lower levels of the HDF5 library for reading or writing the actual data.
- [`document\hdf5\H5Pget_io_threads`](../../docs/core_catalog/bindings/document.lm2#L50691) — H5Pget_io_threads() gets the "I/O threads enabled" property from the dataset transfer property list plist_id.
- [`document\hdf5\H5Pget_modify_write_buf`](../../docs/core_catalog/bindings/document.lm2#L50718) — H5Pget_modify_write_buf() gets the "modify write buffer" property from the dataset transfer property list plist_id.
- [`document\hdf5\H5Pget_no_selection_io_cause`](../../docs/core_catalog/bindings/document.lm2#L50767) — H5Pget_no_selection_io_cause() can be used to determine whether selection or vector I/O was applied for the last preceding I/O call.
- [`document\hdf5\H5Pget_preserve`](../../docs/core_catalog/bindings/document.lm2#L56249)
- [`document\hdf5\H5Pget_selection_io`](../../docs/core_catalog/bindings/document.lm2#L50811) — H5Pget_selection_io() queries the selection I/O mode set in in the dataset transfer property list plist_id.
- [`document\hdf5\H5Pget_type_conv_cb`](../../docs/core_catalog/bindings/document.lm2#L52510) — H5Pget_type_conv_cb() gets the user-defined datatype conversion callback function op in the dataset transfer property list dxpl_id.
- [`document\hdf5\H5Pget_vlen_mem_manager`](../../docs/core_catalog/bindings/document.lm2#L52431) — H5Pget_vlen_mem_manager() is the companion function to H5Pset_vlen_mem_manager(), returning the parameters set by that function.
- [`document\hdf5\H5Pset_append_flush`](../../docs/core_catalog/bindings/document.lm2#L54752) — H5Pset_append_flush() sets the following two actions to perform for a dataset associated with the dataset access property list dapl_id:
- [`document\hdf5\H5Pset_data_transform`](../../docs/core_catalog/bindings/document.lm2#L50636) — H5Pset_data_transform() sets the data transform to be used for reading and writing data.
- [`document\hdf5\H5Pset_edc_check`](../../docs/core_catalog/bindings/document.lm2#L49162) — H5Pset_edc_check() sets the dataset transfer property list plist to enable or disable error detection when reading data.
- [`document\hdf5\H5Pset_hyper_vector_size`](../../docs/core_catalog/bindings/document.lm2#L53982) — H5Pset_hyper_vector_size() sets the number of I/O vectors to be accumulated in memory before being issued to the lower levels of the HDF5 library for reading or writing the actual data.
- [`document\hdf5\H5Pset_io_threads`](../../docs/core_catalog/bindings/document.lm2#L48597) — H5Pset_io_threads() sets whether the library is allowed to use internal multithreading to accelerate I/O.
- [`document\hdf5\H5Pset_modify_write_buf`](../../docs/core_catalog/bindings/document.lm2#L48624) — H5Pset_modify_write_buf() sets whether the library is allowed to modify the contents of write buffers passed to HDF5 API routines that are passed the dataset transfer property list plist_id.
- [`document\hdf5\H5Pset_preserve`](../../docs/core_catalog/bindings/document.lm2#L48635)
- [`document\hdf5\H5Pset_selection_io`](../../docs/core_catalog/bindings/document.lm2#L49206) — H5Pset_selection_io() sets the selection I/O mode selection_io_mode in the dataset transfer property list plist_id.
- [`document\hdf5\H5Pset_type_conv_cb`](../../docs/core_catalog/bindings/document.lm2#L48875)
- [`document\hdf5\H5Pset_vlen_mem_manager`](../../docs/core_catalog/bindings/document.lm2#L48862) — H5Pset_vlen_mem_manager() sets the memory manager for variable-length datatype allocation in H5Dread() and free in H5Dvlen_reclaim().

### Connector and type-lookup settings

| Arguments | Meaning and use |
| --- | --- |
| `path` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `plist_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `op_data`, `func` | An iteration/conversion callback and its user state. The callback receives current-object information according to its contract. |
| `vol_id`, `vol_info`, `new_vol_id`, `new_vol_info`, `cap_flags`, `path` | A VOL connector and its settings; path supplies a named-datatype search path, and cap_flags receives available capabilities. |

- [`document\hdf5\H5Padd_merge_committed_dtype_path`](../../docs/core_catalog/bindings/document.lm2#L50789) — H5Padd_merge_committed_dtype_path() adds a path, path, which points to a committed datatype, to the current list of suggested paths stored in the object copy property list plist_id.
- [`document\hdf5\H5Pfree_merge_committed_dtype_paths`](../../docs/core_catalog/bindings/document.lm2#L56209) — H5Pfree_merge_committed_dtype_paths() clears the suggested paths stored in the object copy property list plist_id.
- [`document\hdf5\H5Pget_mcdt_search_cb`](../../docs/core_catalog/bindings/document.lm2#L52845) — H5Pget_mcdt_search_cb() retrieves the user-defined callback function and the user data that are set via H5Pset_mcdt_search_cb() in the object copy property list plist_id.
- [`document\hdf5\H5Pget_vol_cap_flags`](../../docs/core_catalog/bindings/document.lm2#L50539)
- [`document\hdf5\H5Pget_vol_id`](../../docs/core_catalog/bindings/document.lm2#L56286) — H5Pget_vol_id() returns the VOL connector identifier vol_id for the file access property list plist_id.
- [`document\hdf5\H5Pget_vol_info`](../../docs/core_catalog/bindings/document.lm2#L50855) — H5Pget_vol_info() returns a copy of the VOL information vol_info for a connector specified by the file access property list plist_id.
- [`document\hdf5\H5Pset_mcdt_search_cb`](../../docs/core_catalog/bindings/document.lm2#L48933) — H5Pset_mcdt_search_cb() allows an application to set a callback function, func, that will be invoked before searching the destination file for a matching committed datatype.
- [`document\hdf5\H5Pset_vol`](../../docs/core_catalog/bindings/document.lm2#L53799) — H5Pset_vol() sets the VOL connector new_vol_id for a file access property list plist_id using the (optional) VOL information in new_vol_info.

### Classes, lists and other settings

| Arguments | Meaning and use |
| --- | --- |
| `name` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `rank` | A dataspace/selection: rank/dims describes shape, and start/stride/count/block defines a hyperslab. Mem_space_id and file_space_id map selected memory and file elements. |
| `plist_id`, `fapl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `name`, `size`, `pclass_id`, `value`, `cls_id`, `copy`, `close`, `prp_del` | A property-list class, property name/size/value and lifecycle callbacks. The default value is used when creating a property. |

- [`document\hdf5\H5Pclose`](../../docs/core_catalog/bindings/document.lm2#L56194) — H5Pclose() terminates access to a property list.
- [`document\hdf5\H5Pclose_class`](../../docs/core_catalog/bindings/document.lm2#L56199) — H5Pclose_class() removes a property list class from the library.
- [`document\hdf5\H5Pcopy`](../../docs/core_catalog/bindings/document.lm2#L56204) — H5Pcopy() copies an existing property list to create a new property list.
- [`document\hdf5\H5Pcopy_prop`](../../docs/core_catalog/bindings/document.lm2#L53751) — H5Pcopy_prop() copies a property from one property list or class to another.
- [`document\hdf5\H5Pcreate`](../../docs/core_catalog/bindings/document.lm2#L55625) — H5Pcreate() creates a new property list as an instance of some property list class.
- [`document\hdf5\H5Pcreate_class`](../../docs/core_catalog/bindings/document.lm2#L51465) — H5Pcreate_class() registers a new property list class with the library.
- [`document\hdf5\H5Pdecode`](../../docs/core_catalog/bindings/document.lm2#L55232) — Decodes property list received in a binary object buffer and returns a new property list identifier
- [`document\hdf5\H5Pencode1`](../../docs/core_catalog/bindings/document.lm2#L52809)
- [`document\hdf5\H5Pencode2`](../../docs/core_catalog/bindings/document.lm2#L52228) — H5Pencode2() encodes the property list plist_id into the binary buffer buf, according to the file format setting specified by the file access property list fapl_id.
- [`document\hdf5\H5Pequal`](../../docs/core_catalog/bindings/document.lm2#L55990) — H5Pequal() compares two property lists or classes to determine whether they are equal to one another.
- [`document\hdf5\H5Pexist`](../../docs/core_catalog/bindings/document.lm2#L50729) — H5Pexist() determines whether a property exists within a property list or class.
- [`document\hdf5\H5Pget`](../../docs/core_catalog/bindings/document.lm2#L52934) — H5Pget() retrieves a copy of the value for a property in a property list.
- [`document\hdf5\H5Pget_class`](../../docs/core_catalog/bindings/document.lm2#L56214) — H5Pget_class() returns the property list class identifier for the property list identified by the plist_id parameter.
- [`document\hdf5\H5Pget_class_name`](../../docs/core_catalog/bindings/document.lm2#L56174) — H5Pget_class_name() retrieves the name of a generic property list class.
- [`document\hdf5\H5Pget_class_parent`](../../docs/core_catalog/bindings/document.lm2#L56179) — H5Pget_class_parent() retrieves an identifier for the parent class of a property class.
- [`document\hdf5\H5Pget_evict_on_close`](../../docs/core_catalog/bindings/document.lm2#L50015) — Retrieves the file access property list setting that determines whether an HDF5 object will be evicted from the library's metadata cache when it is closed
- [`document\hdf5\H5Pget_gc_references`](../../docs/core_catalog/bindings/document.lm2#L50078) — H5Pget_gc_references() returns the current setting for the garbage collection references property from the specified file access property list.
- [`document\hdf5\H5Pget_map_iterate_hints`](../../docs/core_catalog/bindings/document.lm2#L52780) — Set map iteration hints
- [`document\hdf5\H5Pget_mdc_config`](../../docs/core_catalog/bindings/document.lm2#L50550) — Get the current initial metadata cache configuration from the provided file access property list
- [`document\hdf5\H5Pget_mdc_image_config`](../../docs/core_catalog/bindings/document.lm2#L50555) — H5Pget_mdc_image_config() retrieves the metadata cache image values into config_ptr for the file access property list specified in plist_id.
- [`document\hdf5\H5Pget_mdc_log_options`](../../docs/core_catalog/bindings/document.lm2#L52459) — Gets metadata cache logging options
- [`document\hdf5\H5Pget_mpi_params`](../../docs/core_catalog/bindings/document.lm2#L55839) — H5Pget_mpi_params() gets the MPI communicator and info stored in the file access property list fapl_id.
- [`document\hdf5\H5Pget_nprops`](../../docs/core_catalog/bindings/document.lm2#L50268) — H5Pget_nprops() retrieves the number of properties in a property list or property list class.
- [`document\hdf5\H5Pget_obj_track_times`](../../docs/core_catalog/bindings/document.lm2#L50844) — H5Pget_obj_track_times() queries the object creation property list, plist_id, to determine whether object times are being recorded.
- [`document\hdf5\H5Pget_size`](../../docs/core_catalog/bindings/document.lm2#L52642) — H5Pget_size() retrieves the size of a property's value in bytes.
- [`document\hdf5\H5Pget_version`](../../docs/core_catalog/bindings/document.lm2#L52445)
- [`document\hdf5\H5Pinsert1`](../../docs/core_catalog/bindings/document.lm2#L53353) — H5Pinsert1() creates a new property in a property list.
- [`document\hdf5\H5Pinsert2`](../../docs/core_catalog/bindings/document.lm2#L53428)
- [`document\hdf5\H5Pisa_class`](../../docs/core_catalog/bindings/document.lm2#L56275) — H5Pisa_class() checks to determine whether the property list plist_id is a member of the property list class pclass_id.
- [`document\hdf5\H5Piterate`](../../docs/core_catalog/bindings/document.lm2#L52347) — H5Piterate() iterates over the properties in the property object specified in id, which may be either a property list or a property class, performing a specified operation on each property in turn.
- [`document\hdf5\H5Pregister1`](../../docs/core_catalog/bindings/document.lm2#L53394)
- [`document\hdf5\H5Pregister2`](../../docs/core_catalog/bindings/document.lm2#L53374)
- [`document\hdf5\H5Premove`](../../docs/core_catalog/bindings/document.lm2#L50734) — H5Premove() removes a property from a property list.
- [`document\hdf5\H5Pset`](../../docs/core_catalog/bindings/document.lm2#L52939) — H5Pset() sets a new value for a property in a property list.
- [`document\hdf5\H5Pset_dataset_io_hyperslab_selection`](../../docs/core_catalog/bindings/document.lm2#L54782) — H5Pset_dataset_io_hyperslab_selection() is designed to be used in conjunction with using #H5S_PLIST for the file dataspace ID when making a call to H5Dread() or H5Dwrite().
- [`document\hdf5\H5Pset_evict_on_close`](../../docs/core_catalog/bindings/document.lm2#L48553) — Controls the library's behavior of evicting metadata associated with a closed object
- [`document\hdf5\H5Pset_gc_references`](../../docs/core_catalog/bindings/document.lm2#L54559) — H5Pset_gc_references() sets the flag for garbage collecting references for the file.
- [`document\hdf5\H5Pset_map_iterate_hints`](../../docs/core_catalog/bindings/document.lm2#L54176) — H5Pset_map_iterate_hints() adjusts the behavior of H5Miterate() when prefetching keys for iteration.
- [`document\hdf5\H5Pset_mdc_config`](../../docs/core_catalog/bindings/document.lm2#L50560) — H5Pset_mdc_config() attempts to set the initial metadata cache configuration to the supplied value.
- [`document\hdf5\H5Pset_mdc_image_config`](../../docs/core_catalog/bindings/document.lm2#L50565) — H5Pset_mdc_image_config() sets the metadata cache image option with configuration values specified by config_ptr for the file access property list specified in plist_id.
- [`document\hdf5\H5Pset_mdc_log_options`](../../docs/core_catalog/bindings/document.lm2#L48673) — Sets metadata cache logging options
- [`document\hdf5\H5Pset_mpi_params`](../../docs/core_catalog/bindings/document.lm2#L55849) — H5Pset_mpi_params() sets the MPI communicator and info stored in the file access property list fapl_id.
- [`document\hdf5\H5Pset_nbit`](../../docs/core_catalog/bindings/document.lm2#L56259) — H5Pset_nbit() sets the N-Bit filter, #H5Z_FILTER_NBIT, in the dataset creation property list plist_id.
- [`document\hdf5\H5Pset_obj_track_times`](../../docs/core_catalog/bindings/document.lm2#L48646) — H5Pset_obj_track_times() sets a property in the object creation property list, plist_id, that governs the recording of times associated with an object.
- [`document\hdf5\H5Punregister`](../../docs/core_catalog/bindings/document.lm2#L50462) — H5Punregister() removes a property from a property list class.

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)
