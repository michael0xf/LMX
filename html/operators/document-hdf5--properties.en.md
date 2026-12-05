# Access and storage properties

Access and storage properties — the HDF5 library.

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)

Group: `document\hdf5`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| HDF5 | [Help](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3) | Reading and writing hierarchical datasets, multidimensional arrays and metadata. |

<a id="purpose-properties"></a>
## Access and storage properties

A property list configures creation, access or data transfer. Choose its class, set options and pass it to the matching operation; chunks, filters and caches control different aspects of storage.

### Sequential packet tables

- `document\hdf5\H5PTappend` — Appends packets to the end of a packet table.
- `document\hdf5\H5PTclose` — Closes an open packet table.
- `document\hdf5\H5PTcreate` — Creates a packet table to store fixed-length or variable-length packets.
- `document\hdf5\H5PTcreate_fl`
- `document\hdf5\H5PTcreate_index` — Resets a packet table's index to the first packet.
- `document\hdf5\H5PTfree_vlen_buff` — Releases memory allocated in the process of reading variable-length packets.
- `document\hdf5\H5PTget_dataset` — Returns the backend dataset of this packet table.
- `document\hdf5\H5PTget_index` — Gets the current record index for a packet table.
- `document\hdf5\H5PTget_next` — Reads packets from a packet table starting at the current index.
- `document\hdf5\H5PTget_num_packets` — Returns the number of packets in a packet table.
- `document\hdf5\H5PTget_type` — Returns the backend datatype of this packet table.
- `document\hdf5\H5PTis_valid` — Determines whether an identifier points to a packet table.
- `document\hdf5\H5PTis_varlen` — Determines whether a packet table contains variable-length or fixed-length packets.
- `document\hdf5\H5PTopen` — H5PTopen() opens an existing packet table in the file or group specified by loc_id. dset_name is the name of the packet table and is used to identify it in the file.
- `document\hdf5\H5PTread_packets` — Reads a number of packets from a packet table.
- `document\hdf5\H5PTset_index` — Sets a packet table's index.

### Driver selection and parallel access

- `document\hdf5\H5Pget_driver` — H5Pget_driver() returns the identifier of the low-level file driver associated with the file access property list or data transfer property list plist_id.
- `document\hdf5\H5Pget_driver_config_str` — H5Pget_driver_config_str() retrieves a string representation of the configuration for the driver set on the given FAPL.
- `document\hdf5\H5Pget_driver_info` — H5Pget_driver_info() returns a pointer to file driver-specific information for the low-level driver associated with the file access or data transfer property list plist_id.
- `document\hdf5\H5Pget_dxpl_mpio` — H5Pget_dxpl_mpio() queries the data transfer mode currently set in the data transfer property list dxpl_id.
- `document\hdf5\H5Pget_elink_fapl`
- `document\hdf5\H5Pget_fapl_core` — H5Pget_fapl_core() queries the #H5FD_CORE driver properties as set by H5Pset_fapl_core().
- `document\hdf5\H5Pget_fapl_direct` — H5Pget_fapl_direct() retrieves the required memory alignment (alignment), file system block size (block_size), and copy buffer size (cbuf_size) settings for the direct I/O driver, #H5FD_DIRECT, from the file access property list fapl_id.
- `document\hdf5\H5Pget_fapl_family` — H5Pget_fapl_family() returns file access property list for use with the family driver.
- `document\hdf5\H5Pget_fapl_hdfs` — H5Pget_fapl_hdfs() queries the #H5FD_HDFS driver properties as set by H5Pset_fapl_hdfs().
- `document\hdf5\H5Pget_fapl_ioc` — H5Pget_fapl_ioc() queries the specified File Access Property List for #H5FD_IOC driver properties as set by H5Pset_fapl_ioc().
- `document\hdf5\H5Pget_fapl_mirror` — H5Pget_fapl_mirror() queries the #H5FD_MIRROR driver properties as set by H5Pset_fapl_mirror().
- `document\hdf5\H5Pget_fapl_mpio` — Returns MPI IO communicator information
- `document\hdf5\H5Pget_fapl_multi` — H5Pget_fapl_multi() returns information about the multi-file access property list.
- `document\hdf5\H5Pget_fapl_onion` — H5Pget_fapl_onion() retrieves the structure H5FD_onion_fapl_info_t from the file access property list that is set for the onion VFD driver.
- `document\hdf5\H5Pget_fapl_ros3` — Queries a File Access Property List for #H5FD_ROS3 file driver properties.
- `document\hdf5\H5Pget_fapl_ros3_block_caching` — Queries a File Access Property List for #H5FD_ROS3 I/O block caching parameters.
- `document\hdf5\H5Pget_fapl_ros3_endpoint` — Queries a File Access Property List for #H5FD_ROS3 file driver endpoint url.
- `document\hdf5\H5Pget_fapl_ros3_token` — Queries a File Access Property List for #H5FD_ROS3 file driver session/security token.
- `document\hdf5\H5Pget_fapl_splitter` — Gets splitter driver properties from the the file access property list
- `document\hdf5\H5Pget_fapl_subfiling` — H5Pget_fapl_subfiling() queries the specified File Access Property List for #H5FD_SUBFILING driver properties as set by H5Pset_fapl_subfiling().
- `document\hdf5\H5Pget_mpio_actual_chunk_opt_mode` — H5Pget_mpio_actual_chunk_opt_mode() retrieves the type of chunk optimization performed when collective I/O was requested.
- `document\hdf5\H5Pget_mpio_actual_io_mode` — H5Pget_mpio_actual_io_mode() retrieves the type of I/O performed on the selection of the current process.
- `document\hdf5\H5Pget_mpio_no_collective_cause` — H5Pget_mpio_no_collective_cause() serves two purposes.
- `document\hdf5\H5Pset_driver` — H5Pset_driver() sets the file driver, driver_id, for a file access or data transfer property list, plist_id, and supplies an optional struct containing the driver-specific properties, driver_info.
- `document\hdf5\H5Pset_driver_by_name` — H5Pset_driver_by_name() sets the file driver, by the name driver_name, for a file access or data transfer property list, plist_id, and supplies an optional string containing the driver-specific properties, driver_config.
- `document\hdf5\H5Pset_driver_by_value` — H5Pset_driver_by_value() sets the file driver, by the value driver_value, for a file access or data transfer property list, plist_id, and supplies an optional string containing the driver-specific properties, driver_config.
- `document\hdf5\H5Pset_dxpl_mpio` — H5Pset_dxpl_mpio() sets the data transfer property list dxpl_id to use transfer mode xfer_mode.
- `document\hdf5\H5Pset_dxpl_mpio_chunk_opt` — H5Pset_dxpl_mpio_chunk_opt() specifies whether I/O is to be performed as linked-chunk I/O or as multi-chunk I/O.
- `document\hdf5\H5Pset_dxpl_mpio_chunk_opt_num` — H5Pset_dxpl_mpio_chunk_opt_num() sets a numeric threshold for the use of linked-chunk I/O.
- `document\hdf5\H5Pset_dxpl_mpio_chunk_opt_ratio` — H5Pset_dxpl_mpio_chunk_opt_ratio() sets a threshold for the use of collective I/O based on the ratio of processes with collective access to a dataset with chunked storage.
- `document\hdf5\H5Pset_dxpl_mpio_collective_opt` — H5Pset_dxpl_mpio_collective_opt() sets the data transfer property list dxpl_id to use transfer mode opt_mode when performing I/O.
- `document\hdf5\H5Pset_elink_fapl` — H5Pset_elink_fapl() sets the file access property list, fapl_id, to be used when accessing the target file of an external link associated with lapl_id.
- `document\hdf5\H5Pset_fapl_core` — H5Pset_fapl_core() modifies the file access property list to use the #H5FD_CORE driver.
- `document\hdf5\H5Pset_fapl_direct` — H5Pset_fapl_direct() sets the file access property list, fapl_id, to use the direct I/O driver, #H5FD_DIRECT.
- `document\hdf5\H5Pset_fapl_family` — H5Pset_fapl_family() sets the file access property list identifier, fapl_id, to use the family driver.
- `document\hdf5\H5Pset_fapl_hdfs` — H5Pset_fapl_hdfs() modifies the file access property list to use the #H5FD_HDFS driver.
- `document\hdf5\H5Pset_fapl_ioc` — H5Pset_fapl_ioc() modifies the File Access Property List to use the #H5FD_IOC driver.
- `document\hdf5\H5Pset_fapl_log`
- `document\hdf5\H5Pset_fapl_mirror` — H5Pset_fapl_mirror() modifies the file access property list to use the #H5FD_MIRROR driver.
- `document\hdf5\H5Pset_fapl_mpio` — H5Pset_fapl_mpio() stores the user-supplied MPI IO parameters comm, for communicator, and info, for information, in the file access property list fapl_id.
- `document\hdf5\H5Pset_fapl_multi` — H5Pset_fapl_multi() sets the file access property list fapl_id to use the multi-file driver.
- `document\hdf5\H5Pset_fapl_onion` — H5Pset_fapl_onion() sets the structure H5FD_onion_fapl_info_t for the file access property list that is set for the onion VFD driver.
- `document\hdf5\H5Pset_fapl_ros3` — Modifies the specified File Access Property List to use the #H5FD_ROS3 driver.
- `document\hdf5\H5Pset_fapl_ros3_block_caching` — H5Pset_fapl_ros3_block_caching() sets parameters that control how the #H5FD_ROS3 driver caches I/O to reduce requests to S3.
- `document\hdf5\H5Pset_fapl_ros3_endpoint` — H5Pset_fapl_ros3_endpoint() modifies an existing File Access Property List which is used by #H5FD_ROS3 driver by adding or updating the endpoint URL of the property list.
- `document\hdf5\H5Pset_fapl_ros3_token` — H5Pset_fapl_ros3_token() modifies an existing File Access Property List which is used by #H5FD_ROS3 driver by adding or updating the session/security token of the property list.
- `document\hdf5\H5Pset_fapl_sec2` — H5Pset_fapl_sec2() modifies the file access property list to use the #H5FD_SEC2 driver.
- `document\hdf5\H5Pset_fapl_split` — H5Pset_fapl_split() is a compatibility function that enables the multi-file driver to emulate the split driver from HDF5 Releases 1.0 and 1.2.
- `document\hdf5\H5Pset_fapl_splitter` — H5Pset_fapl_splitter() sets the file access property list identifier, fapl_id, to use the splitter driver.
- `document\hdf5\H5Pset_fapl_stdio` — H5Pset_fapl_stdio() modifies the file access property list to use the stdio VFD, which uses I/O calls from stdio.h.
- `document\hdf5\H5Pset_fapl_subfiling` — H5Pset_fapl_subfiling() modifies the File Access Property List to use the #H5FD_SUBFILING driver.
- `document\hdf5\H5Pset_fapl_windows` — H5Pset_fapl_windows() sets the default HDF5 Windows I/O driver on Windows systems.

### Layout, chunks and filters

- `document\hdf5\H5Pall_filters_avail` — H5Pall_filters_avail() verifies that all of the filters set in the dataset or group creation property list plist_id are currently available.
- `document\hdf5\H5Pfill_value_defined` — H5Pfill_value_defined() determines whether a fill value is defined in the dataset creation property list plist.
- `document\hdf5\H5Pget_alloc_time` — H5Pget_alloc_time() retrieves the timing for allocating storage space for a dataset's raw data.
- `document\hdf5\H5Pget_chunk` — H5Pget_chunk() retrieves the size of chunks for the raw data of a chunked layout dataset.
- `document\hdf5\H5Pget_chunk_cache` — H5Pget_chunk_cache() retrieves the number of chunk slots in the raw data chunk cache hash table, the maximum possible number of bytes in the raw data chunk cache, and the preemption policy value.
- `document\hdf5\H5Pget_chunk_opts` — H5Pget_chunk_opts() retrieves the edge chunk option setting stored in the dataset creation property list plist_id.
- `document\hdf5\H5Pget_external` — H5Pget_external() returns information about an external file.
- `document\hdf5\H5Pget_external_count` — H5Pget_external_count() returns the number of external files for the specified dataset.
- `document\hdf5\H5Pget_fill_time` — H5Pget_fill_time() examines the dataset creation property list plist_id to determine when fill values are to be written to a dataset.
- `document\hdf5\H5Pget_fill_value` — H5Pget_fill_value() returns the dataset fill value defined in the dataset creation property list plist_id.
- `document\hdf5\H5Pget_filter1`
- `document\hdf5\H5Pget_filter2` — H5Pget_filter2() returns information about a filter specified by its filter number, in a filter pipeline specified by the property list with which it is associated.
- `document\hdf5\H5Pget_filter_by_id1`
- `document\hdf5\H5Pget_filter_by_id2` — H5Pget_filter_by_id2() returns information about the filter specified in filter_id, a filter identifier.
- `document\hdf5\H5Pget_layout` — H5Pget_layout() returns the layout of the raw data for a dataset.
- `document\hdf5\H5Pget_nfilters` — H5Pget_nfilters() returns the number of filters defined in the filter pipeline associated with the property list plist_id.
- `document\hdf5\H5Pget_virtual_count` — H5Pget_virtual_count() gets the number of mappings for a virtual dataset that has the creation property list specified by dcpl_id.
- `document\hdf5\H5Pget_virtual_dsetname` — H5Pget_virtual_dsetname() takes the dataset creation property list for the virtual dataset, dcpl_id, the mapping index, index, the size of the dataset name for a source dataset, size, and retrieves the name of the source dataset used in the mapping.
- `document\hdf5\H5Pget_virtual_filename` — H5Pget_virtual_filename() takes the dataset creation property list for the virtual dataset, dcpl_id, the mapping index, index, the size of the filename for a source dataset, size, and retrieves the name of the file for a source dataset used in the mapping.
- `document\hdf5\H5Pget_virtual_prefix` — H5Pget_virtual_prefix() retrieves the prefix applied to the path of any VDS source files traversed.
- `document\hdf5\H5Pget_virtual_printf_gap` — H5Pget_virtual_printf_gap() returns the maximum number of missing printf-style files and/or datasets for determining the extent of an unlimited virtual dataaset, gap_size, using the access property list for the virtual dataset, dapl_id.
- `document\hdf5\H5Pget_virtual_spatial_tree` — H5Pget_virtual_spatial_tree() retrieves the use spatial tree flag setting for the dataset creation property list dcpl_id.
- `document\hdf5\H5Pget_virtual_srcspace` — H5Pget_virtual_srcspace() takes the dataset creation property list for the virtual dataset, dcpl_id, and the mapping index, index, and returns a dataspace identifier for the selection within the source dataset used in the mapping.
- `document\hdf5\H5Pget_virtual_view` — H5Pget_virtual_view() takes the virtual dataset access property list, dapl_id, and retrieves the flag, view, set by the H5Pset_virtual_view() call.
- `document\hdf5\H5Pget_virtual_vspace` — H5Pget_virtual_vspace() takes the dataset creation property list for the virtual dataset, dcpl_id, and the mapping index, index, and returns a dataspace identifier for the selection within the virtual dataset used in the mapping.
- `document\hdf5\H5Pmodify_filter` — H5Pmodify_filter() modifies the specified filter in the filter pipeline. plist_id must be a dataset or group creation property list.
- `document\hdf5\H5Premove_filter` — H5Premove_filter() removes the specified filter from the filter pipeline in the dataset or group creation property list plist_id.
- `document\hdf5\H5Pset_alloc_time` — H5Pset_alloc_time() sets up the timing for the allocation of storage space for a dataset's raw data.
- `document\hdf5\H5Pset_chunk` — H5Pset_chunk() sets the size of the chunks used to store a chunked layout dataset.
- `document\hdf5\H5Pset_chunk_cache` — H5Pset_chunk_cache() sets the number of elements, the total number of bytes, and the preemption policy value in the raw data chunk cache on a dataset access property list.
- `document\hdf5\H5Pset_chunk_opts` — H5Pset_chunk_opts() sets the edge chunk option in the dataset creation property list dcpl_id.
- `document\hdf5\H5Pset_deflate` — H5Pset_deflate() sets the deflate compression method and the compression level, level, for a dataset or group creation property list, plist_id.
- `document\hdf5\H5Pset_external` — Adds an external file to the list of external files
- `document\hdf5\H5Pset_fill_time` — H5Pset_fill_time() sets up the timing for writing fill values to a dataset.
- `document\hdf5\H5Pset_fill_value` — H5Pset_fill_value() sets the fill value for a dataset in the dataset creation property list. value is interpreted as being of datatype type_id.
- `document\hdf5\H5Pset_filter`
- `document\hdf5\H5Pset_filter_callback`
- `document\hdf5\H5Pset_fletcher32` — H5Pset_fletcher32() sets the Fletcher32 checksum filter in the dataset or group creation property list plist_id.
- `document\hdf5\H5Pset_layout` — H5Pset_layout() sets the type of storage used to store the raw data for a dataset.
- `document\hdf5\H5Pset_scaleoffset` — H5Pset_scaleoffset() sets the scale-offset filter, #H5Z_FILTER_SCALEOFFSET, for a dataset.
- `document\hdf5\H5Pset_shuffle` — H5Pset_shuffle() sets the shuffle filter, #H5Z_FILTER_SHUFFLE, in the dataset creation property list plist_id.
- `document\hdf5\H5Pset_szip`
- `document\hdf5\H5Pset_virtual` — H5Pset_virtual() maps elements of the virtual dataset (VDS) described by the virtual dataspace identifier vspace_id to the elements of the source dataset described by the source dataset dataspace identifier src_space_id.
- `document\hdf5\H5Pset_virtual_prefix` — H5Pset_virtual_prefix() sets the prefix to be applied to the path of any VDS source files traversed.
- `document\hdf5\H5Pset_virtual_printf_gap` — H5Pset_virtual_printf_gap() sets the access property list for the virtual dataset, dapl_id, to instruct the library to stop looking for the mapped data stored in the files and/or datasets with the printf-style names after not finding gap_size files and/or datasets.
- `document\hdf5\H5Pset_virtual_spatial_tree` — H5Pset_virtual_spatial_tree() sets the use-tree flag for the dataset creation property list dcpl_id.
- `document\hdf5\H5Pset_virtual_view` — H5Pset_virtual_view() takes the access property list for the virtual dataset, dapl_id, and the flag, view, and sets the VDS view according to the flag value.

### Caches and buffering

- `document\hdf5\H5Pget_alignment` — H5Pget_alignment() retrieves the current settings for alignment properties from a file access property list.
- `document\hdf5\H5Pget_all_coll_metadata_ops` — H5Pget_all_coll_metadata_ops() retrieves the collective metadata read setting from the access property list plist_id into is_collective.
- `document\hdf5\H5Pget_buffer` — H5Pget_buffer() reads values previously set with H5Pset_buffer().
- `document\hdf5\H5Pget_cache` — H5Pget_cache() retrieves the maximum possible number of elements in the raw data chunk cache, the maximum possible number of bytes in the raw data chunk cache, and the preemption policy value.
- `document\hdf5\H5Pget_coll_metadata_write` — H5Pget_coll_metadata_write() retrieves the collective metadata write setting from the file access property into is_collective.
- `document\hdf5\H5Pget_elink_file_cache_size` — H5Pget_elink_file_cache_size() retrieves the number of files that can be held open in an external link open file cache.
- `document\hdf5\H5Pget_file_space_page_size` — H5Pget_file_space_page_size() retrieves the file space page size for paged aggregation in the parameter fsp_size.
- `document\hdf5\H5Pget_meta_block_size` — Returns the current metadata block size setting
- `document\hdf5\H5Pget_metadata_read_attempts` — H5Pget_metadata_read_attempts() retrieves the number of read attempts that is set in the file access property list plist_id.
- `document\hdf5\H5Pget_page_buffer_size` — H5Pget_page_buffer_size() retrieves buf_size, the maximum size in bytes of the page buffer, min_meta_perc, the minimum metadata percentage, and min_raw_perc, the minimum raw data percentage.
- `document\hdf5\H5Pget_sieve_buf_size` — H5Pget_sieve_buf_size() retrieves, size, the current maximum size of the data sieve buffer.
- `document\hdf5\H5Pset_alignment` — H5Pset_alignment() sets the alignment properties of a file access property list so that any file object greater than or equal in size to threshold bytes will be aligned on an address that is a multiple of alignment.
- `document\hdf5\H5Pset_all_coll_metadata_ops` — H5Pset_all_coll_metadata_ops() sets the metadata I/O mode for read operations in the access property list plist_id.
- `document\hdf5\H5Pset_buffer` — Sets type conversion and background buffers
- `document\hdf5\H5Pset_cache` — H5Pset_cache() sets the number of elements, the total number of bytes, and the preemption policy value for all datasets in a file on the file's file access property list.
- `document\hdf5\H5Pset_coll_metadata_write` — H5Pset_coll_metadata_write() tells the HDF5 library whether to perform metadata writes collectively (1) or independently (0).
- `document\hdf5\H5Pset_elink_file_cache_size` — H5Pset_elink_file_cache_size() specifies the number of files that will be held open in an external link open file cache.
- `document\hdf5\H5Pset_file_space_page_size` — H5Pset_file_space_page_size() sets the file space page size fsp_size used in paged aggregation and paged buffering.
- `document\hdf5\H5Pset_meta_block_size` — H5Pset_meta_block_size() sets the minimum size, in bytes, of metadata block allocations when #H5FD_FEAT_AGGREGATE_METADATA is set by a VFL driver.
- `document\hdf5\H5Pset_metadata_read_attempts` — H5Pset_metadata_read_attempts() sets the number of reads that the library will try when reading checksummed metadata in an HDF5 file opened with SWMR access.
- `document\hdf5\H5Pset_page_buffer_size` — H5Pset_page_buffer_size() sets buf_size, the maximum size in bytes of the page buffer.
- `document\hdf5\H5Pset_sieve_buf_size` — H5Pset_sieve_buf_size() sets size, the maximum size in bytes of the data sieve buffer, which is used by file drivers that are capable of using data sieving.

### Object creation and name resolution

- `document\hdf5\H5Pget_attr_creation_order` — H5Pget_attr_creation_order() retrieves the settings for tracking and indexing attribute creation order on an object.
- `document\hdf5\H5Pget_attr_phase_change` — H5Pget_attr_phase_change() retrieves threshold values for attribute storage on an object.
- `document\hdf5\H5Pget_char_encoding` — H5Pget_char_encoding() retrieves the character encoding used to encode link or attribute names that are created with the property list plist_id.
- `document\hdf5\H5Pget_copy_object` — H5Pget_copy_object() retrieves the properties currently specified in the object copy property list plist_id, which will be invoked when a new copy is made of an existing object.
- `document\hdf5\H5Pget_create_intermediate_group` — H5Pget_create_intermediate_group() determines whether the link creation property list plist_id is set to allow functions that create objects in groups different from the current working group to create intermediate groups that may be missing in the path of a new or moved object.
- `document\hdf5\H5Pget_dset_no_attrs_hint` — H5Pget_dset_no_attrs_hint() retrieves the no dataset attributes hint setting for the dataset creation property list dcpl_id.
- `document\hdf5\H5Pget_efile_prefix` — H5Pget_efile_prefix() retrieves the file system path prefix for locating external files associated with a dataset that uses external storage.
- `document\hdf5\H5Pget_elink_acc_flags` — H5Pget_elink_acc_flags() retrieves the file access flag used to open an external link target file from the specified link access property list.
- `document\hdf5\H5Pget_elink_cb` — H5Pget_elink_cb() retrieves the user-defined external link traversal callback function defined in the specified link access property list.
- `document\hdf5\H5Pget_elink_prefix` — H5Pget_elink_prefix() retrieves the prefix applied to the path of any external links traversed.
- `document\hdf5\H5Pget_est_link_info` — H5Pget_est_link_info() retrieves two settings from the group creation property list plist_id: the estimated number of links that are expected to be inserted into a group created with the property list and the estimated average length of those link names.
- `document\hdf5\H5Pget_link_creation_order` — H5Pget_link_creation_order() queries the group or file creation property list, plist_id, and returns a flag indicating whether link creation order is tracked and/or indexed in a group.
- `document\hdf5\H5Pget_link_phase_change` — H5Pget_link_phase_change() queries the maximum number of entries for a compact group and the minimum number of links to require before converting a group to a dense form.
- `document\hdf5\H5Pget_nlinks` — H5Pget_nlinks() retrieves the maximum number of soft or user-defined link traversals allowed, nlinks, before the library assumes it has found a cycle and aborts the traversal.
- `document\hdf5\H5Pget_object_flush_cb` — H5Pget_object_flush_cb() gets the user-defined callback function that is set in the file access property list fapl_id and stored in the parameter func.
- `document\hdf5\H5Pset_attr_creation_order` — H5Pset_attr_creation_order() sets flags for tracking and indexing attribute creation order on an object.
- `document\hdf5\H5Pset_attr_phase_change` — H5Pset_attr_phase_change() sets threshold values for attribute storage on an object.
- `document\hdf5\H5Pset_char_encoding` — H5Pset_char_encoding() sets the character encoding used for the names of links (which provide the names by which objects are referenced) or attributes created with the property list plist_id.
- `document\hdf5\H5Pset_copy_object` — H5Pset_copy_object() sets properties in the object copy property list plist_id.
- `document\hdf5\H5Pset_create_intermediate_group`
- `document\hdf5\H5Pset_dset_no_attrs_hint` — H5Pset_dset_no_attrs_hint() sets the no dataset attributes hint setting for the dataset creation property list dcpl_id.
- `document\hdf5\H5Pset_efile_prefix` — H5Pset_efile_prefix() sets the prefix used to locate raw data files for a dataset that uses external storage.
- `document\hdf5\H5Pset_elink_acc_flags` — H5Pset_elink_acc_flags() specifies the file access flag to use to open the target file of an external link.
- `document\hdf5\H5Pset_elink_cb` — H5Pset_elink_cb() sets a user-defined external link traversal callback function in the link access property list lapl_id.
- `document\hdf5\H5Pset_elink_prefix` — H5Pset_elink_prefix() sets the prefix to be applied to the path of any external links traversed.
- `document\hdf5\H5Pset_est_link_info` — H5Pset_est_link_info() inserts two settings into the group creation property list plist_id: the estimated number of links that are expected to be inserted into a group created with the property list and the estimated average length of those link names.
- `document\hdf5\H5Pset_link_creation_order` — H5Pset_link_creation_order() sets flags for tracking and indexing links on creation order in groups created with the group (or file) creation property list plist_id.
- `document\hdf5\H5Pset_link_phase_change` — H5Pset_link_phase_change() sets the maximum number of entries for a compact group and the minimum number of links to allow before converting a dense group back to the compact format.
- `document\hdf5\H5Pset_nlinks` — H5Pset_nlinks() sets the maximum number of soft or user-defined link traversals allowed, nlinks, before the library assumes it has found a cycle and aborts the traversal.
- `document\hdf5\H5Pset_object_flush_cb` — H5Pset_object_flush_cb() sets the callback function to invoke in the file access property list plist_id whenever an object flush occurs in the file.

### File and metadata-structure settings

- `document\hdf5\H5Pget_btree_ratios` — H5Pget_btree_ratios() returns the B-tree split ratios for a dataset transfer property list.
- `document\hdf5\H5Pget_core_write_tracking` — H5Pget_core_write_tracking() retrieves information about the write tracking feature used by the core VFD.
- `document\hdf5\H5Pget_family_offset` — H5Pget_family_offset() retrieves the value of offset from the file access property list fapl_id so that the user application can retrieve a file handle for low-level access to a particular member of a family of files.
- `document\hdf5\H5Pget_fclose_degree` — H5Pget_fclose_degree() returns the current setting of the file close degree property degree in the file access property list fapl_id.
- `document\hdf5\H5Pget_file_image` — H5Pget_file_image() allows an application to retrieve a copy of the file image designated for a VFD to use as the initial contents of a file.
- `document\hdf5\H5Pget_file_image_callbacks` — H5Pget_file_image_callbacks() retrieves the callback routines set for working with file images opened with the file access property list fapl_id.
- `document\hdf5\H5Pget_file_locking` — H5Pget_file_locking() retrieves the file locking property values for the file access property list specified by fapl_id.
- `document\hdf5\H5Pget_file_space`
- `document\hdf5\H5Pget_file_space_strategy` — H5Pget_file_space_strategy() retrieves the file space handling strategy, the persisting free-space condition and the threshold value in the parameters strategy, persist and threshold respectively.
- `document\hdf5\H5Pget_istore_k` — H5Pget_istore_k() queries the 1/2 rank of an indexed storage B-tree.
- `document\hdf5\H5Pget_libver_bounds` — H5Pget_libver_bounds() retrieves the lower and upper bounds on the HDF5 library release versions that indirectly determine the object format versions used when creating objects in the file.
- `document\hdf5\H5Pget_local_heap_size_hint` — H5Pget_local_heap_size_hint() queries the group creation property list, plist_id, for the anticipated size of the local heap, size_hint, for original-style groups, i.e., for groups of the style used prior to HDF5 Release 1.8.0.
- `document\hdf5\H5Pget_multi_type` — H5Pget_multi_type() retrieves the type of data setting from the file access or data transfer property list fapl_id.
- `document\hdf5\H5Pget_relax_file_integrity_checks` — H5Pget_relax_file_integrity_checks() retrieves the relaxed file integrity check value into flags for the file access property list specified in plist_id.
- `document\hdf5\H5Pget_shared_mesg_index` — H5Pget_shared_mesg_index() retrieves the message type and minimum message size settings from the file creation property list plist_id for the shared object header message index specified by index_num.
- `document\hdf5\H5Pget_shared_mesg_nindexes` — H5Pget_shared_mesg_nindexes() retrieves the number of shared object header message indexes in the specified file creation property list plist_id.
- `document\hdf5\H5Pget_shared_mesg_phase_change` — H5Pget_shared_mesg_phase_change() retrieves the threshold values for storage of shared object header message indexes in a file.
- `document\hdf5\H5Pget_sizes` — H5Pget_sizes() retrieves the size of the offsets and lengths used in an HDF5 file.
- `document\hdf5\H5Pget_small_data_block_size` — H5Pget_small_data_block_size() retrieves the current setting for the size of the small data block.
- `document\hdf5\H5Pget_sym_k` — H5Pget_sym_k() retrieves the size of the symbol table B-tree 1/2 rank and the symbol table leaf node 1/2 size.
- `document\hdf5\H5Pget_userblock` — H5Pget_userblock() retrieves the size of a user block in a file creation property list.
- `document\hdf5\H5Pset_btree_ratios` — H5Pset_btree_ratios() sets the B-tree split ratios for a dataset transfer property list.
- `document\hdf5\H5Pset_core_write_tracking` — Sets write tracking information for core driver, #H5FD_CORE
- `document\hdf5\H5Pset_family_offset` — H5Pset_family_offset() sets the offset property in the file access property list fapl_id so that the user application can retrieve a file handle for low-level access to a particular member of a family of files.
- `document\hdf5\H5Pset_fclose_degree` — H5Pset_fclose_degree() sets the file close degree property degree in the file access property list fapl_id.
- `document\hdf5\H5Pset_file_image` — H5Pset_file_image() allows an application to provide a file image to be used as the initial contents of a file.
- `document\hdf5\H5Pset_file_image_callbacks`
- `document\hdf5\H5Pset_file_locking` — H5Pset_file_locking() overrides the default file locking flag setting that was set when the library was configured.
- `document\hdf5\H5Pset_file_space`
- `document\hdf5\H5Pset_file_space_strategy` — H5Pset_file_space_strategy() sets the file space handling strategy, specifies persisting free-space or not (persist), and sets the free-space section size threshold in the file creation property list plist_id.
- `document\hdf5\H5Pset_istore_k` — H5Pset_istore_k() sets the size of the parameter used to control the B-trees for indexing chunked datasets.
- `document\hdf5\H5Pset_libver_bounds`
- `document\hdf5\H5Pset_local_heap_size_hint`
- `document\hdf5\H5Pset_multi_type` — H5Pset_multi_type() sets the \Emph{type of data} property in the file access property list fapl_id.
- `document\hdf5\H5Pset_relax_file_integrity_checks` — Relax file integrity checks that may issue errors for some valid files
- `document\hdf5\H5Pset_shared_mesg_index` — H5Pset_shared_mesg_index() is used to configure the specified shared object header message index, setting the types of messages that may be stored in the index and the minimum size of each message.
- `document\hdf5\H5Pset_shared_mesg_nindexes` — H5Pset_shared_mesg_nindexes() sets the number of shared object header message indexes in the specified file creation property list.
- `document\hdf5\H5Pset_shared_mesg_phase_change` — H5Pset_shared_mesg_phase_change() sets threshold values for storage of shared object header message indexes in a file.
- `document\hdf5\H5Pset_sizes` — H5Pset_sizes() sets the byte size of the offsets and lengths used to address objects in an HDF5 file.
- `document\hdf5\H5Pset_small_data_block_size` — H5Pset_small_data_block_size() reserves blocks of size bytes for the contiguous storage of the raw data portion of \Emph{small} datasets.
- `document\hdf5\H5Pset_sym_k` — H5Pset_sym_k() sets the size of parameters used to control the symbol table nodes.
- `document\hdf5\H5Pset_userblock` — H5Pset_userblock() sets the user block size of a file creation property list.

### Data conversion and transfer

- `document\hdf5\H5Pget_actual_selection_io_mode` — H5Pget_actual_selection_io_mode() allows the user to determine which type(s) of I/O were actually performed on raw data during the last I/O operation which used plist_id.
- `document\hdf5\H5Pget_append_flush` — H5Pget_append_flush() obtains the following information from the dataset access property list, dapl_id.
- `document\hdf5\H5Pget_data_transform` — H5Pget_data_transform() retrieves the data transform expression previously set in the dataset transfer property list plist_id by H5Pset_data_transform().
- `document\hdf5\H5Pget_edc_check` — H5Pget_edc_check() queries the dataset transfer property list plist to determine whether error detection is enabled for data read operations.
- `document\hdf5\H5Pget_hyper_vector_size` — H5Pget_hyper_vector_size() retrieves the number of I/O vectors to be accumulated in memory before being issued to the lower levels of the HDF5 library for reading or writing the actual data.
- `document\hdf5\H5Pget_io_threads` — H5Pget_io_threads() gets the "I/O threads enabled" property from the dataset transfer property list plist_id.
- `document\hdf5\H5Pget_modify_write_buf` — H5Pget_modify_write_buf() gets the "modify write buffer" property from the dataset transfer property list plist_id.
- `document\hdf5\H5Pget_no_selection_io_cause` — H5Pget_no_selection_io_cause() can be used to determine whether selection or vector I/O was applied for the last preceding I/O call.
- `document\hdf5\H5Pget_preserve`
- `document\hdf5\H5Pget_selection_io` — H5Pget_selection_io() queries the selection I/O mode set in in the dataset transfer property list plist_id.
- `document\hdf5\H5Pget_type_conv_cb` — H5Pget_type_conv_cb() gets the user-defined datatype conversion callback function op in the dataset transfer property list dxpl_id.
- `document\hdf5\H5Pget_vlen_mem_manager` — H5Pget_vlen_mem_manager() is the companion function to H5Pset_vlen_mem_manager(), returning the parameters set by that function.
- `document\hdf5\H5Pset_append_flush` — H5Pset_append_flush() sets the following two actions to perform for a dataset associated with the dataset access property list dapl_id:
- `document\hdf5\H5Pset_data_transform` — H5Pset_data_transform() sets the data transform to be used for reading and writing data.
- `document\hdf5\H5Pset_edc_check` — H5Pset_edc_check() sets the dataset transfer property list plist to enable or disable error detection when reading data.
- `document\hdf5\H5Pset_hyper_vector_size` — H5Pset_hyper_vector_size() sets the number of I/O vectors to be accumulated in memory before being issued to the lower levels of the HDF5 library for reading or writing the actual data.
- `document\hdf5\H5Pset_io_threads` — H5Pset_io_threads() sets whether the library is allowed to use internal multithreading to accelerate I/O.
- `document\hdf5\H5Pset_modify_write_buf` — H5Pset_modify_write_buf() sets whether the library is allowed to modify the contents of write buffers passed to HDF5 API routines that are passed the dataset transfer property list plist_id.
- `document\hdf5\H5Pset_preserve`
- `document\hdf5\H5Pset_selection_io` — H5Pset_selection_io() sets the selection I/O mode selection_io_mode in the dataset transfer property list plist_id.
- `document\hdf5\H5Pset_type_conv_cb`
- `document\hdf5\H5Pset_vlen_mem_manager` — H5Pset_vlen_mem_manager() sets the memory manager for variable-length datatype allocation in H5Dread() and free in H5Dvlen_reclaim().

### Connector and type-lookup settings

- `document\hdf5\H5Padd_merge_committed_dtype_path` — H5Padd_merge_committed_dtype_path() adds a path, path, which points to a committed datatype, to the current list of suggested paths stored in the object copy property list plist_id.
- `document\hdf5\H5Pfree_merge_committed_dtype_paths` — H5Pfree_merge_committed_dtype_paths() clears the suggested paths stored in the object copy property list plist_id.
- `document\hdf5\H5Pget_mcdt_search_cb` — H5Pget_mcdt_search_cb() retrieves the user-defined callback function and the user data that are set via H5Pset_mcdt_search_cb() in the object copy property list plist_id.
- `document\hdf5\H5Pget_vol_cap_flags`
- `document\hdf5\H5Pget_vol_id` — H5Pget_vol_id() returns the VOL connector identifier vol_id for the file access property list plist_id.
- `document\hdf5\H5Pget_vol_info` — H5Pget_vol_info() returns a copy of the VOL information vol_info for a connector specified by the file access property list plist_id.
- `document\hdf5\H5Pset_mcdt_search_cb` — H5Pset_mcdt_search_cb() allows an application to set a callback function, func, that will be invoked before searching the destination file for a matching committed datatype.
- `document\hdf5\H5Pset_vol` — H5Pset_vol() sets the VOL connector new_vol_id for a file access property list plist_id using the (optional) VOL information in new_vol_info.

### Classes, lists and other settings

- `document\hdf5\H5Pclose` — H5Pclose() terminates access to a property list.
- `document\hdf5\H5Pclose_class` — H5Pclose_class() removes a property list class from the library.
- `document\hdf5\H5Pcopy` — H5Pcopy() copies an existing property list to create a new property list.
- `document\hdf5\H5Pcopy_prop` — H5Pcopy_prop() copies a property from one property list or class to another.
- `document\hdf5\H5Pcreate` — H5Pcreate() creates a new property list as an instance of some property list class.
- `document\hdf5\H5Pcreate_class` — H5Pcreate_class() registers a new property list class with the library.
- `document\hdf5\H5Pdecode` — Decodes property list received in a binary object buffer and returns a new property list identifier
- `document\hdf5\H5Pencode1`
- `document\hdf5\H5Pencode2` — H5Pencode2() encodes the property list plist_id into the binary buffer buf, according to the file format setting specified by the file access property list fapl_id.
- `document\hdf5\H5Pequal` — H5Pequal() compares two property lists or classes to determine whether they are equal to one another.
- `document\hdf5\H5Pexist` — H5Pexist() determines whether a property exists within a property list or class.
- `document\hdf5\H5Pget` — H5Pget() retrieves a copy of the value for a property in a property list.
- `document\hdf5\H5Pget_class` — H5Pget_class() returns the property list class identifier for the property list identified by the plist_id parameter.
- `document\hdf5\H5Pget_class_name` — H5Pget_class_name() retrieves the name of a generic property list class.
- `document\hdf5\H5Pget_class_parent` — H5Pget_class_parent() retrieves an identifier for the parent class of a property class.
- `document\hdf5\H5Pget_evict_on_close` — Retrieves the file access property list setting that determines whether an HDF5 object will be evicted from the library's metadata cache when it is closed
- `document\hdf5\H5Pget_gc_references` — H5Pget_gc_references() returns the current setting for the garbage collection references property from the specified file access property list.
- `document\hdf5\H5Pget_map_iterate_hints` — Set map iteration hints
- `document\hdf5\H5Pget_mdc_config` — Get the current initial metadata cache configuration from the provided file access property list
- `document\hdf5\H5Pget_mdc_image_config` — H5Pget_mdc_image_config() retrieves the metadata cache image values into config_ptr for the file access property list specified in plist_id.
- `document\hdf5\H5Pget_mdc_log_options` — Gets metadata cache logging options
- `document\hdf5\H5Pget_mpi_params` — H5Pget_mpi_params() gets the MPI communicator and info stored in the file access property list fapl_id.
- `document\hdf5\H5Pget_nprops` — H5Pget_nprops() retrieves the number of properties in a property list or property list class.
- `document\hdf5\H5Pget_obj_track_times` — H5Pget_obj_track_times() queries the object creation property list, plist_id, to determine whether object times are being recorded.
- `document\hdf5\H5Pget_size` — H5Pget_size() retrieves the size of a property's value in bytes.
- `document\hdf5\H5Pget_version`
- `document\hdf5\H5Pinsert1` — H5Pinsert1() creates a new property in a property list.
- `document\hdf5\H5Pinsert2`
- `document\hdf5\H5Pisa_class` — H5Pisa_class() checks to determine whether the property list plist_id is a member of the property list class pclass_id.
- `document\hdf5\H5Piterate` — H5Piterate() iterates over the properties in the property object specified in id, which may be either a property list or a property class, performing a specified operation on each property in turn.
- `document\hdf5\H5Pregister1`
- `document\hdf5\H5Pregister2`
- `document\hdf5\H5Premove` — H5Premove() removes a property from a property list.
- `document\hdf5\H5Pset` — H5Pset() sets a new value for a property in a property list.
- `document\hdf5\H5Pset_dataset_io_hyperslab_selection` — H5Pset_dataset_io_hyperslab_selection() is designed to be used in conjunction with using #H5S_PLIST for the file dataspace ID when making a call to H5Dread() or H5Dwrite().
- `document\hdf5\H5Pset_evict_on_close` — Controls the library's behavior of evicting metadata associated with a closed object
- `document\hdf5\H5Pset_gc_references` — H5Pset_gc_references() sets the flag for garbage collecting references for the file.
- `document\hdf5\H5Pset_map_iterate_hints` — H5Pset_map_iterate_hints() adjusts the behavior of H5Miterate() when prefetching keys for iteration.
- `document\hdf5\H5Pset_mdc_config` — H5Pset_mdc_config() attempts to set the initial metadata cache configuration to the supplied value.
- `document\hdf5\H5Pset_mdc_image_config` — H5Pset_mdc_image_config() sets the metadata cache image option with configuration values specified by config_ptr for the file access property list specified in plist_id.
- `document\hdf5\H5Pset_mdc_log_options` — Sets metadata cache logging options
- `document\hdf5\H5Pset_mpi_params` — H5Pset_mpi_params() sets the MPI communicator and info stored in the file access property list fapl_id.
- `document\hdf5\H5Pset_nbit` — H5Pset_nbit() sets the N-Bit filter, #H5Z_FILTER_NBIT, in the dataset creation property list plist_id.
- `document\hdf5\H5Pset_obj_track_times` — H5Pset_obj_track_times() sets a property in the object creation property list, plist_id, that governs the recording of times associated with an object.
- `document\hdf5\H5Punregister` — H5Punregister() removes a property from a property list class.

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)
