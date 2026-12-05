# HDF5 — hdf5/src/H5FDdevelop.h … hdf5/src/H5Mpublic.h

[Все группы операторов](../operators.ru.md) · [HDF5](document-hdf5.ru.md)

Группа: `document\hdf5`.

<a id="library-scientific-formats-hdf5"></a>
## HDF5

Иерархические научные наборы данных используют отдельное описание размерностей — dataspace.

[Справка библиотеки](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3) · [Каталог операций](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `hdf5/src/H5FDdevelop.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\hdf5\H5FDalloc`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L378) | `H5_DLL haddr_t H5FDalloc ( H5FD_t * file , H5FD_mem_t type , hid_t dxpl_id , hsize_t size )` |
| [`document\hdf5\H5FDclose`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L375) | `H5_DLL herr_t H5FDclose ( H5FD_t * file )` |
| [`document\hdf5\H5FDcmp`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L376) | `H5_DLL int H5FDcmp ( const H5FD_t * f1 , const H5FD_t * f2 )` |
| [`document\hdf5\H5FDctl`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L415) | `H5_DLL herr_t H5FDctl ( H5FD_t * file , uint64_t op_code , uint64_t flags , const void * input , void * * output )` |
| [`document\hdf5\H5FDdelete`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L414) | `H5_DLL herr_t H5FDdelete ( const char * name , hid_t fapl_id )` |
| [`document\hdf5\H5FDflush`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L410) | `H5_DLL herr_t H5FDflush ( H5FD_t * file , hid_t dxpl_id , bool closing )` |
| [`document\hdf5\H5FDfree`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L379) | `H5_DLL herr_t H5FDfree ( H5FD_t * file , H5FD_mem_t type , hid_t dxpl_id , haddr_t addr , hsize_t size )` |
| [`document\hdf5\H5FDget_eoa`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L380) | `H5_DLL haddr_t H5FDget_eoa ( H5FD_t * file , H5FD_mem_t type )` |
| [`document\hdf5\H5FDget_eof`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L382) | `H5_DLL haddr_t H5FDget_eof ( H5FD_t * file , H5FD_mem_t type )` |
| [`document\hdf5\H5FDget_vfd_handle`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L383) | `H5_DLL herr_t H5FDget_vfd_handle ( H5FD_t * file , hid_t fapl , void * * file_handle )` |
| [`document\hdf5\H5FDis_driver_registered_by_name`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L371) | `H5_DLL htri_t H5FDis_driver_registered_by_name ( const char * driver_name )` |
| [`document\hdf5\H5FDis_driver_registered_by_value`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L372) | `H5_DLL htri_t H5FDis_driver_registered_by_value ( H5FD_class_value_t driver_value )` |
| [`document\hdf5\H5FDlock`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L412) | `H5_DLL herr_t H5FDlock ( H5FD_t * file , bool rw )` |
| [`document\hdf5\H5FDopen`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L374) | `H5_DLL H5FD_t * H5FDopen ( const char * name , unsigned flags , hid_t fapl_id , haddr_t maxaddr )` |
| [`document\hdf5\H5FDquery`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L377) | `H5_DLL herr_t H5FDquery ( const H5FD_t * f , unsigned long * flags )` |
| [`document\hdf5\H5FDread`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L384) | `H5_DLL herr_t H5FDread ( H5FD_t * file , H5FD_mem_t type , hid_t dxpl_id , haddr_t addr , size_t size , void * buf )` |
| [`document\hdf5\H5FDread_from_selection`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L404) | `H5_DLL herr_t H5FDread_from_selection ( H5FD_t * file , H5FD_mem_t type , hid_t dxpl_id , uint32_t count , hid_t mem_space_ids [ ] , hid_t file_space_ids [ ] , haddr_t offsets [ ] , size_t element_sizes [ ] , void * bufs [ ] )` |
| [`document\hdf5\H5FDread_selection`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L392) | `H5_DLL herr_t H5FDread_selection ( H5FD_t * file , H5FD_mem_t type , hid_t dxpl_id , uint32_t count , hid_t mem_spaces [ ] , hid_t file_spaces [ ] , haddr_t offsets [ ] , size_t element_sizes [ ] , void * bufs [ ] )` |
| [`document\hdf5\H5FDread_vector`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L388) | `H5_DLL herr_t H5FDread_vector ( H5FD_t * file , hid_t dxpl_id , uint32_t count , H5FD_mem_t types [ ] , haddr_t addrs [ ] , size_t sizes [ ] , void * bufs [ ] )` |
| [`document\hdf5\H5FDread_vector_from_selection`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L398) | `H5_DLL herr_t H5FDread_vector_from_selection ( H5FD_t * file , H5FD_mem_t type , hid_t dxpl_id , uint32_t count , hid_t mem_spaces [ ] , hid_t file_spaces [ ] , haddr_t offsets [ ] , size_t element_sizes [ ] , void * bufs [ ] )` |
| [`document\hdf5\H5FDregister`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L370) | `H5_DLL hid_t H5FDregister ( const H5FD_class_t * cls )` |
| [`document\hdf5\H5FDset_eoa`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L381) | `H5_DLL herr_t H5FDset_eoa ( H5FD_t * file , H5FD_mem_t type , haddr_t eoa )` |
| [`document\hdf5\H5FDtruncate`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L411) | `H5_DLL herr_t H5FDtruncate ( H5FD_t * file , hid_t dxpl_id , bool closing )` |
| [`document\hdf5\H5FDunlock`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L413) | `H5_DLL herr_t H5FDunlock ( H5FD_t * file )` |
| [`document\hdf5\H5FDunregister`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L373) | `H5_DLL herr_t H5FDunregister ( hid_t driver_id )` |
| [`document\hdf5\H5FDwrite`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L386) | `H5_DLL herr_t H5FDwrite ( H5FD_t * file , H5FD_mem_t type , hid_t dxpl_id , haddr_t addr , size_t size , const void * buf )` |
| [`document\hdf5\H5FDwrite_from_selection`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L407) | `H5_DLL herr_t H5FDwrite_from_selection ( H5FD_t * file , H5FD_mem_t type , hid_t dxpl_id , uint32_t count , hid_t mem_space_ids [ ] , hid_t file_space_ids [ ] , haddr_t offsets [ ] , size_t element_sizes [ ] , const void * bufs [ ] )` |
| [`document\hdf5\H5FDwrite_selection`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L395) | `H5_DLL herr_t H5FDwrite_selection ( H5FD_t * file , H5FD_mem_t type , hid_t dxpl_id , uint32_t count , hid_t mem_spaces [ ] , hid_t file_spaces [ ] , haddr_t offsets [ ] , size_t element_sizes [ ] , const void * bufs [ ] )` |
| [`document\hdf5\H5FDwrite_vector`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L390) | `H5_DLL herr_t H5FDwrite_vector ( H5FD_t * file , hid_t dxpl_id , uint32_t count , H5FD_mem_t types [ ] , haddr_t addrs [ ] , size_t sizes [ ] , const void * bufs [ ] )` |
| [`document\hdf5\H5FDwrite_vector_from_selection`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L401) | `H5_DLL herr_t H5FDwrite_vector_from_selection ( H5FD_t * file , H5FD_mem_t type , hid_t dxpl_id , uint32_t count , hid_t mem_spaces [ ] , hid_t file_spaces [ ] , haddr_t offsets [ ] , size_t element_sizes [ ] , const void * bufs [ ] )` |

#### `hdf5/src/H5FDdirect.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\hdf5\H5Pget_fapl_direct`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdirect.h#L121) | H5Pget\_fapl\_direct() retrieves the required memory alignment (alignment), file system block size (block\_size), and copy buffer size (cbuf\_size) settings for the direct I/O driver, #H5FD\_DIRECT, from the file access property list fapl\_id. `H5_DLL herr_t H5Pget_fapl_direct ( hid_t fapl_id , size_t * boundary , size_t * block_size , size_t * cbuf_size )` |
| [`document\hdf5\H5Pset_fapl_direct`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdirect.h#L97) | H5Pset\_fapl\_direct() sets the file access property list, fapl\_id, to use the direct I/O driver, #H5FD\_DIRECT. `H5_DLL herr_t H5Pset_fapl_direct ( hid_t fapl_id , size_t alignment , size_t block_size , size_t cbuf_size )` |

#### `hdf5/src/H5FDfamily.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\hdf5\H5Pget_fapl_family`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDfamily.h#L107) | H5Pget\_fapl\_family() returns file access property list for use with the family driver. `H5_DLL herr_t H5Pget_fapl_family ( hid_t fapl_id , hsize_t * memb_size , hid_t * memb_fapl_id )` |
| [`document\hdf5\H5Pset_fapl_family`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDfamily.h#L87) | H5Pset\_fapl\_family() sets the file access property list identifier, fapl\_id, to use the family driver. `H5_DLL herr_t H5Pset_fapl_family ( hid_t fapl_id , hsize_t memb_size , hid_t memb_fapl_id )` |

#### `hdf5/src/H5FDhdfs.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\hdf5\H5Pget_fapl_hdfs`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDhdfs.h#L137) | H5Pget\_fapl\_hdfs() queries the #H5FD\_HDFS driver properties as set by H5Pset\_fapl\_hdfs(). `H5_DLL herr_t H5Pget_fapl_hdfs ( hid_t fapl_id , H5FD_hdfs_fapl_t * fa_out )` |
| [`document\hdf5\H5Pset_fapl_hdfs`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDhdfs.h#L121) | H5Pset\_fapl\_hdfs() modifies the file access property list to use the #H5FD\_HDFS driver. `H5_DLL herr_t H5Pset_fapl_hdfs ( hid_t fapl_id , H5FD_hdfs_fapl_t * fa )` |

#### `hdf5/src/H5FDlog.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\hdf5\H5Pset_fapl_log`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDlog.h#L497) | `H5_DLL herr_t H5Pset_fapl_log ( hid_t fapl_id , const char * logfile , unsigned long long flags , size_t buf_size )` |

#### `hdf5/src/H5FDmirror.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\hdf5\H5Pget_fapl_mirror`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmirror.h#L99) | H5Pget\_fapl\_mirror() queries the #H5FD\_MIRROR driver properties as set by H5Pset\_fapl\_mirror(). `H5_DLL herr_t H5Pget_fapl_mirror ( hid_t fapl_id , H5FD_mirror_fapl_t * fa_out )` |
| [`document\hdf5\H5Pset_fapl_mirror`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmirror.h#L116) | H5Pset\_fapl\_mirror() modifies the file access property list to use the #H5FD\_MIRROR driver. `H5_DLL herr_t H5Pset_fapl_mirror ( hid_t fapl_id , H5FD_mirror_fapl_t * fa )` |

#### `hdf5/src/H5FDmpio.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\hdf5\H5Pget_dxpl_mpio`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmpio.h#L172) | H5Pget\_dxpl\_mpio() queries the data transfer mode currently set in the data transfer property list dxpl\_id. `H5_DLL herr_t H5Pget_dxpl_mpio ( hid_t dxpl_id , H5FD_mpio_xfer_t * xfer_mode )` |
| [`document\hdf5\H5Pget_fapl_mpio`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmpio.h#L129) | Returns MPI IO communicator information `H5_DLL herr_t H5Pget_fapl_mpio ( hid_t fapl_id , MPI_Comm * comm , MPI_Info * info )` |
| [`document\hdf5\H5Pset_dxpl_mpio`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmpio.h#L150) | H5Pset\_dxpl\_mpio() sets the data transfer property list dxpl\_id to use transfer mode xfer\_mode. `H5_DLL herr_t H5Pset_dxpl_mpio ( hid_t dxpl_id , H5FD_mpio_xfer_t xfer_mode )` |
| [`document\hdf5\H5Pset_dxpl_mpio_chunk_opt`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmpio.h#L241) | H5Pset\_dxpl\_mpio\_chunk\_opt() specifies whether I/O is to be performed as linked-chunk I/O or as multi-chunk I/O. `H5_DLL herr_t H5Pset_dxpl_mpio_chunk_opt ( hid_t dxpl_id , H5FD_mpio_chunk_opt_t opt_mode )` |
| [`document\hdf5\H5Pset_dxpl_mpio_chunk_opt_num`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmpio.h#L265) | H5Pset\_dxpl\_mpio\_chunk\_opt\_num() sets a numeric threshold for the use of linked-chunk I/O. `H5_DLL herr_t H5Pset_dxpl_mpio_chunk_opt_num ( hid_t dxpl_id , unsigned num_chunk_per_proc )` |
| [`document\hdf5\H5Pset_dxpl_mpio_chunk_opt_ratio`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmpio.h#L290) | H5Pset\_dxpl\_mpio\_chunk\_opt\_ratio() sets a threshold for the use of collective I/O based on the ratio of processes with collective access to a dataset with chunked storage. `H5_DLL herr_t H5Pset_dxpl_mpio_chunk_opt_ratio ( hid_t dxpl_id , unsigned percent_num_proc_per_chunk )` |
| [`document\hdf5\H5Pset_dxpl_mpio_collective_opt`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmpio.h#L199) | H5Pset\_dxpl\_mpio\_collective\_opt() sets the data transfer property list dxpl\_id to use transfer mode opt\_mode when performing I/O. `H5_DLL herr_t H5Pset_dxpl_mpio_collective_opt ( hid_t dxpl_id , H5FD_mpio_collective_opt_t opt_mode )` |
| [`document\hdf5\H5Pset_fapl_mpio`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmpio.h#L101) | H5Pset\_fapl\_mpio() stores the user-supplied MPI IO parameters comm, for communicator, and info, for information, in the file access property list fapl\_id. `H5_DLL herr_t H5Pset_fapl_mpio ( hid_t fapl_id , MPI_Comm comm , MPI_Info info )` |

#### `hdf5/src/H5FDmulti.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\hdf5\H5Pget_fapl_multi`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmulti.h#L186) | H5Pget\_fapl\_multi() returns information about the multi-file access property list. `H5_DLL herr_t H5Pget_fapl_multi ( hid_t fapl_id , H5FD_mem_t * memb_map , hid_t * memb_fapl , char * * memb_name , haddr_t * memb_addr , bool * relax )` |
| [`document\hdf5\H5Pset_fapl_multi`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmulti.h#L163) | H5Pset\_fapl\_multi() sets the file access property list fapl\_id to use the multi-file driver. `H5_DLL herr_t H5Pset_fapl_multi ( hid_t fapl_id , const H5FD_mem_t * memb_map , const hid_t * memb_fapl , const char * const * memb_name , const haddr_t * memb_addr , bool relax )` |
| [`document\hdf5\H5Pset_fapl_split`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmulti.h#L256) | H5Pset\_fapl\_split() is a compatibility function that enables the multi-file driver to emulate the split driver from HDF5 Releases 1.0 and 1.2. `H5_DLL herr_t H5Pset_fapl_split ( hid_t fapl , const char * meta_ext , hid_t meta_plist_id , const char * raw_ext , hid_t raw_plist_id )` |

#### `hdf5/src/H5FDonion.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\hdf5\H5FDonion_get_revision_count`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDonion.h#L182) | H5FDonion\_get\_revision\_count() returns the number of revisions for an onion file. `H5_DLL herr_t H5FDonion_get_revision_count ( const char * filename , hid_t fapl_id , uint64_t * revision_count )` |
| [`document\hdf5\H5Pget_fapl_onion`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDonion.h#L142) | H5Pget\_fapl\_onion() retrieves the structure H5FD\_onion\_fapl\_info\_t from the file access property list that is set for the onion VFD driver. `H5_DLL herr_t H5Pget_fapl_onion ( hid_t fapl_id , H5FD_onion_fapl_info_t * fa_out )` |
| [`document\hdf5\H5Pset_fapl_onion`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDonion.h#L161) | H5Pset\_fapl\_onion() sets the structure H5FD\_onion\_fapl\_info\_t for the file access property list that is set for the onion VFD driver. `H5_DLL herr_t H5Pset_fapl_onion ( hid_t fapl_id , const H5FD_onion_fapl_info_t * fa )` |

#### `hdf5/src/H5FDpublic.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\hdf5\H5FDdriver_query`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDpublic.h#L444) | Allows querying a VFD ID for features before the file is opened `H5_DLL herr_t H5FDdriver_query ( hid_t driver_id , unsigned long * flags )` |

#### `hdf5/src/H5FDros3.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\hdf5\H5Pget_fapl_ros3`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDros3.h#L292) | Queries a File Access Property List for #H5FD\_ROS3 file driver properties. `H5_DLL herr_t H5Pget_fapl_ros3 ( hid_t fapl_id , H5FD_ros3_fapl_t * fa_out )` |
| [`document\hdf5\H5Pget_fapl_ros3_block_caching`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDros3.h#L421) | Queries a File Access Property List for #H5FD\_ROS3 I/O block caching parameters. `H5_DLL herr_t H5Pget_fapl_ros3_block_caching ( hid_t fapl_id , size_t * block_size , size_t * block_cache_size , bool * lock_superblock )` |
| [`document\hdf5\H5Pget_fapl_ros3_endpoint`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDros3.h#L363) | Queries a File Access Property List for #H5FD\_ROS3 file driver endpoint url. `H5_DLL herr_t H5Pget_fapl_ros3_endpoint ( hid_t fapl_id , size_t size , char * endpoint )` |
| [`document\hdf5\H5Pget_fapl_ros3_token`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDros3.h#L326) | Queries a File Access Property List for #H5FD\_ROS3 file driver session/security token. `H5_DLL herr_t H5Pget_fapl_ros3_token ( hid_t fapl_id , size_t size , char * token )` |
| [`document\hdf5\H5Pset_fapl_ros3`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDros3.h#L311) | Modifies the specified File Access Property List to use the #H5FD\_ROS3 driver. `H5_DLL herr_t H5Pset_fapl_ros3 ( hid_t fapl_id , const H5FD_ros3_fapl_t * fa )` |
| [`document\hdf5\H5Pset_fapl_ros3_block_caching`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDros3.h#L502) | H5Pset\_fapl\_ros3\_block\_caching() sets parameters that control how the #H5FD\_ROS3 driver caches I/O to reduce requests to S3. `H5_DLL herr_t H5Pset_fapl_ros3_block_caching ( hid_t fapl_id , size_t block_size , size_t block_cache_size , bool lock_superblock )` |
| [`document\hdf5\H5Pset_fapl_ros3_endpoint`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDros3.h#L395) | H5Pset\_fapl\_ros3\_endpoint() modifies an existing File Access Property List which is used by #H5FD\_ROS3 driver by adding or updating the endpoint URL of the property list. `H5_DLL herr_t H5Pset_fapl_ros3_endpoint ( hid_t fapl_id , const char * endpoint )` |
| [`document\hdf5\H5Pset_fapl_ros3_token`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDros3.h#L349) | H5Pset\_fapl\_ros3\_token() modifies an existing File Access Property List which is used by #H5FD\_ROS3 driver by adding or updating the session/security token of the property list. `H5_DLL herr_t H5Pset_fapl_ros3_token ( hid_t fapl_id , const char * token )` |

#### `hdf5/src/H5FDsec2.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\hdf5\H5Pset_fapl_sec2`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDsec2.h#L53) | H5Pset\_fapl\_sec2() modifies the file access property list to use the #H5FD\_SEC2 driver. `H5_DLL herr_t H5Pset_fapl_sec2 ( hid_t fapl_id )` |

#### `hdf5/src/H5FDsplitter.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\hdf5\H5Pget_fapl_splitter`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDsplitter.h#L116) | Gets splitter driver properties from the the file access property list `H5_DLL herr_t H5Pget_fapl_splitter ( hid_t fapl_id , H5FD_splitter_vfd_config_t * config_ptr )` |
| [`document\hdf5\H5Pset_fapl_splitter`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDsplitter.h#L93) | H5Pset\_fapl\_splitter() sets the file access property list identifier, fapl\_id, to use the splitter driver. `H5_DLL herr_t H5Pset_fapl_splitter ( hid_t fapl_id , H5FD_splitter_vfd_config_t * config_ptr )` |

#### `hdf5/src/H5FDstdio.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\hdf5\H5Pset_fapl_stdio`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDstdio.h#L53) | H5Pset\_fapl\_stdio() modifies the file access property list to use the stdio VFD, which uses I/O calls from stdio.h. `H5_DLL herr_t H5Pset_fapl_stdio ( hid_t fapl_id )` |

#### `hdf5/src/H5FDsubfiling/H5FDioc.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\hdf5\H5Pget_fapl_ioc`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDsubfiling/H5FDioc.h#L183) | H5Pget\_fapl\_ioc() queries the specified File Access Property List for #H5FD\_IOC driver properties as set by H5Pset\_fapl\_ioc(). `H5_DLL herr_t H5Pget_fapl_ioc ( hid_t fapl_id , H5FD_ioc_config_t * config_out )` |
| [`document\hdf5\H5Pset_fapl_ioc`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDsubfiling/H5FDioc.h#L159) | H5Pset\_fapl\_ioc() modifies the File Access Property List to use the #H5FD\_IOC driver. `H5_DLL herr_t H5Pset_fapl_ioc ( hid_t fapl_id , H5FD_ioc_config_t * vfd_config )` |

#### `hdf5/src/H5FDsubfiling/H5FDsubfiling.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\hdf5\H5FDsubfiling_get_file_mapping`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDsubfiling/H5FDsubfiling.h#L515) | H5FDsubfiling\_get\_file\_mapping() retrieves the names of all physical subfiles that collectively make up a logical HDF5 file using the subfiling Virtual File Driver (VFD). `H5_DLL herr_t H5FDsubfiling_get_file_mapping ( hid_t file_id , char * * * filenames , size_t * len )` |
| [`document\hdf5\H5Pget_fapl_subfiling`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDsubfiling/H5FDsubfiling.h#L418) | H5Pget\_fapl\_subfiling() queries the specified File Access Property List for #H5FD\_SUBFILING driver properties as set by H5Pset\_fapl\_subfiling(). `H5_DLL herr_t H5Pget_fapl_subfiling ( hid_t fapl_id , H5FD_subfiling_config_t * config_out )` |
| [`document\hdf5\H5Pset_fapl_subfiling`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDsubfiling/H5FDsubfiling.h#L378) | H5Pset\_fapl\_subfiling() modifies the File Access Property List to use the #H5FD\_SUBFILING driver. `H5_DLL herr_t H5Pset_fapl_subfiling ( hid_t fapl_id , const H5FD_subfiling_config_t * vfd_config )` |

#### `hdf5/src/H5FDwindows.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\hdf5\H5Pset_fapl_windows`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5FDwindows.h#L64) | H5Pset\_fapl\_windows() sets the default HDF5 Windows I/O driver on Windows systems. `H5_DLL herr_t H5Pset_fapl_windows ( hid_t fapl_id )` |

#### `hdf5/src/H5Fpublic.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\hdf5\H5Fclear_elink_file_cache`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1487) | H5Fclear\_elink\_file\_cache() evicts all the cached child files in the specified file's external file cache, causing them to be closed if there is nothing else holding them open. `H5_DLL herr_t H5Fclear_elink_file_cache ( hid_t file_id )` |
| [`document\hdf5\H5Fclose`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L648) | H5Fclose() terminates access to an HDF5 file (specified by file\_id) by flushing all data to storage. `H5_DLL herr_t H5Fclose ( hid_t file_id )` |
| [`document\hdf5\H5Fclose_async`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L658) | `H5_DLL herr_t H5Fclose_async ( const char * app_file , const char * app_func , unsigned app_line , hid_t file_id , hid_t es_id )` |
| [`document\hdf5\H5Fcreate`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L381) | H5Fcreate() is the primary function for creating HDF5 files; it creates a new HDF5 file with the specified name and property lists. `H5_DLL hid_t H5Fcreate ( const char * filename , unsigned flags , hid_t fcpl_id , hid_t fapl_id )` |
| [`document\hdf5\H5Fcreate_async`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L391) | `H5_DLL hid_t H5Fcreate_async ( const char * app_file , const char * app_func , unsigned app_line , const char * filename , unsigned flags , hid_t fcpl_id , hid_t fapl_id , hid_t es_id )` |
| [`document\hdf5\H5Fdelete`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L705) | H5Fdelete() deletes an HDF5 file filename with a file access property list fapl\_id. `H5_DLL herr_t H5Fdelete ( const char * filename , hid_t fapl_id )` |
| [`document\hdf5\H5Fflush`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L588) | H5Fflush() causes all buffers associated with a file to be immediately flushed to storage without removing the data from the cache. `H5_DLL herr_t H5Fflush ( hid_t object_id , H5F_scope_t scope )` |
| [`document\hdf5\H5Fflush_async`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L598) | `H5_DLL herr_t H5Fflush_async ( const char * app_file , const char * app_func , unsigned app_line , hid_t object_id , H5F_scope_t scope , hid_t es_id )` |
| [`document\hdf5\H5Fformat_convert`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1876) | `H5_DLL herr_t H5Fformat_convert ( hid_t fid )` |
| [`document\hdf5\H5Fget_access_plist`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L743) | H5Fget\_access\_plist() returns the file access property list identifier of the specified file. `H5_DLL hid_t H5Fget_access_plist ( hid_t file_id )` |
| [`document\hdf5\H5Fget_create_plist`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L725) | `H5_DLL hid_t H5Fget_create_plist ( hid_t file_id )` |
| [`document\hdf5\H5Fget_dset_no_attrs_hint`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1750) | H5Fget\_dset\_no\_attrs\_hint() retrieves the no dataset attributes hint setting for the file specified by the file identifier file\_id. `H5_DLL herr_t H5Fget_dset_no_attrs_hint ( hid_t file_id , bool * minimize )` |
| [`document\hdf5\H5Fget_eoa`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1015) | H5Fget\_eoa() retrieves the file's EOA and returns it in the parameter eoa. `H5_DLL herr_t H5Fget_eoa ( hid_t file_id , haddr_t * eoa )` |
| [`document\hdf5\H5Fget_file_image`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1084) | H5Fget\_file\_image() retrieves a copy of the image of an existing, open file. `H5_DLL ssize_t H5Fget_file_image ( hid_t file_id , void * buf_ptr , size_t buf_len )` |
| [`document\hdf5\H5Fget_fileno`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L795) | `H5_DLL herr_t H5Fget_fileno ( hid_t file_id , unsigned long * fileno )` |
| [`document\hdf5\H5Fget_filesize`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L998) | H5Fget\_filesize() returns the size of the HDF5 file specified by file\_id. `H5_DLL herr_t H5Fget_filesize ( hid_t file_id , hsize_t * size )` |
| [`document\hdf5\H5Fget_free_sections`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1463) | H5Fget\_free\_sections() retrieves free-space section information for the free-space manager with type that is associated with file file\_id. `H5_DLL ssize_t H5Fget_free_sections ( hid_t file_id , H5F_mem_t type , size_t nsects , H5F_sect_info_t * sect_info )` |
| [`document\hdf5\H5Fget_freespace`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L976) | Returns the amount of free space in a file (in bytes) `H5_DLL hssize_t H5Fget_freespace ( hid_t file_id )` |
| [`document\hdf5\H5Fget_info1`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1967) | `H5_DLL herr_t H5Fget_info1 ( hid_t obj_id , H5F_info1_t * file_info )` |
| [`document\hdf5\H5Fget_info2`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1297) | H5Fget\_info2() returns global information for the file associated with the object identifier obj\_id in the H5F\_info2\_t struct named file\_info. `H5_DLL herr_t H5Fget_info2 ( hid_t obj_id , H5F_info2_t * file_info )` |
| [`document\hdf5\H5Fget_intent`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L770) | Determines the read/write or read-only status of a file `H5_DLL herr_t H5Fget_intent ( hid_t file_id , unsigned * intent )` |
| [`document\hdf5\H5Fget_mdc_config`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1110) | `H5_DLL herr_t H5Fget_mdc_config ( hid_t file_id , H5AC_cache_config_t * config_ptr )` |
| [`document\hdf5\H5Fget_mdc_hit_rate`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1157) | H5Fget\_mdc\_hit\_rate() queries the metadata cache of the target file to obtain its hit rate \\TText{(cache hits / (cache hits + cache misses))} since the last time hit rate statistics were reset. `H5_DLL herr_t H5Fget_mdc_hit_rate ( hid_t file_id , double * hit_rate_ptr )` |
| [`document\hdf5\H5Fget_mdc_image_info`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1727) | Obtains information about a cache image if it exists `H5_DLL herr_t H5Fget_mdc_image_info ( hid_t file_id , haddr_t * image_addr , hsize_t * image_size )` |
| [`document\hdf5\H5Fget_mdc_logging_status`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1651) | Gets the current metadata cache logging status `H5_DLL herr_t H5Fget_mdc_logging_status ( hid_t file_id , bool * is_enabled , bool * is_currently_logging )` |
| [`document\hdf5\H5Fget_mdc_size`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1190) | H5Fget\_mdc\_size() queries the metadata cache of the target file for the desired size information, and returns this information in the locations indicated by the pointer parameters. `H5_DLL herr_t H5Fget_mdc_size ( hid_t file_id , size_t * max_size_ptr , size_t * min_clean_size_ptr , size_t * cur_size_ptr , int * cur_num_entries_ptr )` |
| [`document\hdf5\H5Fget_metadata_read_retry_info`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1382) | H5Fget\_metadata\_read\_retry\_info() retrieves information regarding the number of read retries for metadata entries with checksum for the file file\_id. `H5_DLL herr_t H5Fget_metadata_read_retry_info ( hid_t file_id , H5F_retry_info_t * info )` |
| [`document\hdf5\H5Fget_mpi_atomicity`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1871) | H5Fget\_mpi\_atomicity() retrieves the current consistency semantics mode for data access for the file file\_id. `H5_DLL herr_t H5Fget_mpi_atomicity ( hid_t file_id , bool * flag )` |
| [`document\hdf5\H5Fget_name`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1252) | H5Fget\_name() retrieves the name of the file to which the object obj\_id belongs. `H5_DLL ssize_t H5Fget_name ( hid_t obj_id , char * name , size_t size )` |
| [`document\hdf5\H5Fget_obj_count`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L833) | Returns the number of open object identifiers for an open file `H5_DLL ssize_t H5Fget_obj_count ( hid_t file_id , unsigned types )` |
| [`document\hdf5\H5Fget_obj_ids`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L872) | Returns a list of open object identifiers `H5_DLL ssize_t H5Fget_obj_ids ( hid_t file_id , unsigned types , size_t max_objs , hid_t * obj_id_list )` |
| [`document\hdf5\H5Fget_page_buffering_stats`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1695) | H5Fget\_page\_buffering\_stats() retrieves page buffering statistics such as the number of metadata and raw data accesses (accesses), hits (hits), misses (misses), evictions (evictions), and accesses that bypass the page buffer (bypasses). `H5_DLL herr_t H5Fget_page_buffering_stats ( hid_t file_id , unsigned accesses [ 2 ] , unsigned hits [ 2 ] , unsigned misses [ 2 ] , unsigned evictions [ 2 ] , unsigned bypasses [ 2 ] )` |
| [`document\hdf5\H5Fget_vfd_handle`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L898) | Returns pointer to the file handle from the virtual file driver `H5_DLL herr_t H5Fget_vfd_handle ( hid_t file_id , hid_t fapl , void * * file_handle )` |
| [`document\hdf5\H5Fincrement_filesize`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1034) | H5Fincrement\_filesize() sets the file's EOA to the maximum of (EOA, EOF) + increment. `H5_DLL herr_t H5Fincrement_filesize ( hid_t file_id , hsize_t increment )` |
| [`document\hdf5\H5Fis_accessible`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L294) | H5Fis\_accessible() checks if the file specified by container\_name can be opened with the file access property list fapl\_id. `H5_DLL htri_t H5Fis_accessible ( const char * container_name , hid_t fapl_id )` |
| [`document\hdf5\H5Fis_hdf5`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L2002) | `H5_DLL htri_t H5Fis_hdf5 ( const char * file_name )` |
| [`document\hdf5\H5Fmount`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L928) | H5Fmount() mounts the file specified by child onto the object specified by loc and name using the mount properties plist If the object specified by loc is a dataset, named datatype or attribute, then the file will be mounted at the location where the attribute, dataset, or named datatype is attached. `H5_DLL herr_t H5Fmount ( hid_t loc_id , const char * name , hid_t child , hid_t plist )` |
| [`document\hdf5\H5Fopen`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L497) | H5Fopen() is the primary function for accessing existing HDF5 files. `H5_DLL hid_t H5Fopen ( const char * filename , unsigned flags , hid_t fapl_id )` |
| [`document\hdf5\H5Fopen_async`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L507) | `H5_DLL hid_t H5Fopen_async ( const char * app_file , const char * app_func , unsigned app_line , const char * filename , unsigned flags , hid_t access_plist , hid_t es_id )` |
| [`document\hdf5\H5Freopen`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L539) | H5Freopen() returns a new file identifier for an already-open HDF5 file, as specified by file\_id. `H5_DLL hid_t H5Freopen ( hid_t file_id )` |
| [`document\hdf5\H5Freopen_async`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L549) | `H5_DLL hid_t H5Freopen_async ( const char * app_file , const char * app_func , unsigned app_line , hid_t file_id , hid_t es_id )` |
| [`document\hdf5\H5Freset_mdc_hit_rate_stats`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1221) | Resets hit rate statistics counters for the target file `H5_DLL herr_t H5Freset_mdc_hit_rate_stats ( hid_t file_id )` |
| [`document\hdf5\H5Freset_page_buffering_stats`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1667) | H5Freset\_page\_buffering\_stats() resets the page buffer statistics for a specified file identifier file\_id. `H5_DLL herr_t H5Freset_page_buffering_stats ( hid_t file_id )` |
| [`document\hdf5\H5Fset_dset_no_attrs_hint`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1781) | H5Fset\_dset\_no\_attrs\_hint() sets the no dataset attributes hint setting for the file specified by the file identifier file\_id. `H5_DLL herr_t H5Fset_dset_no_attrs_hint ( hid_t file_id , bool minimize )` |
| [`document\hdf5\H5Fset_latest_format`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1982) | `H5_DLL herr_t H5Fset_latest_format ( hid_t file_id , bool latest_format )` |
| [`document\hdf5\H5Fset_libver_bounds`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1513) | H5Fset\_libver\_bounds() enables the switch of version bounds setting for an open file associated with file\_id. `H5_DLL herr_t H5Fset_libver_bounds ( hid_t file_id , H5F_libver_t low , H5F_libver_t high )` |
| [`document\hdf5\H5Fset_mdc_config`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1131) | H5Fset\_mdc\_config() attempts to configure the file's metadata cache according configuration supplied in config\_ptr. `H5_DLL herr_t H5Fset_mdc_config ( hid_t file_id , const H5AC_cache_config_t * config_ptr )` |
| [`document\hdf5\H5Fset_mpi_atomicity`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1848) | Sets the MPI atomicity mode `H5_DLL herr_t H5Fset_mpi_atomicity ( hid_t file_id , bool flag )` |
| [`document\hdf5\H5Fstart_mdc_logging`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1563) | Starts logging metadata cache events if logging was previously enabled `H5_DLL herr_t H5Fstart_mdc_logging ( hid_t file_id )` |
| [`document\hdf5\H5Fstart_swmr_write`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1415) | H5Fstart\_swmr\_write() will activate SWMR writing mode for a file associated with file\_id. `H5_DLL herr_t H5Fstart_swmr_write ( hid_t file_id )` |
| [`document\hdf5\H5Fstop_mdc_logging`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1608) | Stops logging metadata cache events if logging was previously enabled and is currently ongoing `H5_DLL herr_t H5Fstop_mdc_logging ( hid_t file_id )` |
| [`document\hdf5\H5Funmount`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L952) | Un-mounts an HDF5 file `H5_DLL herr_t H5Funmount ( hid_t loc_id , const char * name )` |

#### `hdf5/src/H5Gpublic.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\hdf5\H5Gclose`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L477) | H5Gclose() releases resources used by a group that was opened by H5Gcreate() or H5Gopen(). `H5_DLL herr_t H5Gclose ( hid_t group_id )` |
| [`document\hdf5\H5Gclose_async`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L488) | `H5_DLL herr_t H5Gclose_async ( const char * app_file , const char * app_func , unsigned app_line , hid_t group_id , hid_t es_id )` |
| [`document\hdf5\H5Gcreate1`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L641) | `H5_DLL hid_t H5Gcreate1 ( hid_t loc_id , const char * name , size_t size_hint )` |
| [`document\hdf5\H5Gcreate2`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L119) | H5Gcreate2() creates a new group in a file. `H5_DLL hid_t H5Gcreate2 ( hid_t loc_id , const char * name , hid_t lcpl_id , hid_t gcpl_id , hid_t gapl_id )` |
| [`document\hdf5\H5Gcreate_anon`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L181) | `H5_DLL hid_t H5Gcreate_anon ( hid_t loc_id , hid_t gcpl_id , hid_t gapl_id )` |
| [`document\hdf5\H5Gcreate_async`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L127) | `H5_DLL hid_t H5Gcreate_async ( const char * app_file , const char * app_func , unsigned app_line , hid_t loc_id , const char * name , hid_t lcpl_id , hid_t gcpl_id , hid_t gapl_id , hid_t es_id )` |
| [`document\hdf5\H5Gflush`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L428) | H5Gflush() causes all buffers associated with a group to be immediately flushed to the disk without removing the data from the cache. `H5_DLL herr_t H5Gflush ( hid_t group_id )` |
| [`document\hdf5\H5Gget_comment`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L974) | `H5_DLL int H5Gget_comment ( hid_t loc_id , const char * name , size_t bufsize , char * buf )` |
| [`document\hdf5\H5Gget_create_plist`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L247) | H5Gget\_create\_plist() returns an identifier for the group creation property list associated with the group specified by group\_id. `H5_DLL hid_t H5Gget_create_plist ( hid_t group_id )` |
| [`document\hdf5\H5Gget_info`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L273) | H5Gget\_info() retrieves information about the group at location specified by loc\_id. `H5_DLL herr_t H5Gget_info ( hid_t loc_id , H5G_info_t * ginfo )` |
| [`document\hdf5\H5Gget_info_async`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L284) | `H5_DLL herr_t H5Gget_info_async ( const char * app_file , const char * app_func , unsigned app_line , hid_t loc_id , H5G_info_t * ginfo , hid_t es_id )` |
| [`document\hdf5\H5Gget_info_by_idx`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L382) | H5Gget\_info\_by\_idx() retrieves the same information about a group as retrieved by the function H5Gget\_info(), but the means of identifying the group differs; the group is identified by position in an index rather than by name. `H5_DLL herr_t H5Gget_info_by_idx ( hid_t loc_id , const char * group_name , H5_index_t idx_type , H5_iter_order_t order , hsize_t n , H5G_info_t * ginfo , hid_t lapl_id )` |
| [`document\hdf5\H5Gget_info_by_idx_async`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L394) | `H5_DLL herr_t H5Gget_info_by_idx_async ( const char * app_file , const char * app_func , unsigned app_line , hid_t loc_id , const char * group_name , H5_index_t idx_type , H5_iter_order_t order , hsize_t n , H5G_info_t * ginfo , hid_t lapl_id , hid_t es_id )` |
| [`document\hdf5\H5Gget_info_by_name`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L320) | H5Gget\_info\_by\_name() retrieves information about the group name at location specified by loc\_id. `H5_DLL herr_t H5Gget_info_by_name ( hid_t loc_id , const char * name , H5G_info_t * ginfo , hid_t lapl_id )` |
| [`document\hdf5\H5Gget_info_by_name_async`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L331) | `H5_DLL herr_t H5Gget_info_by_name_async ( const char * app_file , const char * app_func , unsigned app_line , hid_t loc_id , const char * name , H5G_info_t * ginfo , hid_t lapl_id , hid_t es_id )` |
| [`document\hdf5\H5Gget_linkval`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L890) | `H5_DLL herr_t H5Gget_linkval ( hid_t loc_id , const char * name , size_t size , char * buf )` |
| [`document\hdf5\H5Gget_num_objs`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L1066) | `H5_DLL herr_t H5Gget_num_objs ( hid_t loc_id , hsize_t * num_objs )` |
| [`document\hdf5\H5Gget_objinfo`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L1125) | `H5_DLL herr_t H5Gget_objinfo ( hid_t loc_id , const char * name , bool follow_link , H5G_stat_t * statbuf )` |
| [`document\hdf5\H5Gget_objname_by_idx`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L1172) | `H5_DLL ssize_t H5Gget_objname_by_idx ( hid_t loc_id , hsize_t idx , char * name , size_t size )` |
| [`document\hdf5\H5Gget_objtype_by_idx`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L1210) | `H5_DLL H5G_obj_t H5Gget_objtype_by_idx ( hid_t loc_id , hsize_t idx )` |
| [`document\hdf5\H5Giterate`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L1043) | `H5_DLL herr_t H5Giterate ( hid_t loc_id , const char * name , int * idx , H5G_iterate_t op , void * op_data )` |
| [`document\hdf5\H5Glink`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L705) | `H5_DLL herr_t H5Glink ( hid_t cur_loc_id , H5G_link_t type , const char * cur_name , const char * new_name )` |
| [`document\hdf5\H5Glink2`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L743) | `H5_DLL herr_t H5Glink2 ( hid_t cur_loc_id , const char * cur_name , H5G_link_t type , hid_t new_loc_id , const char * new_name )` |
| [`document\hdf5\H5Gmove`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L774) | `H5_DLL herr_t H5Gmove ( hid_t src_loc_id , const char * src_name , const char * dst_name )` |
| [`document\hdf5\H5Gmove2`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L807) | `H5_DLL herr_t H5Gmove2 ( hid_t src_loc_id , const char * src_name , hid_t dst_loc_id , const char * dst_name )` |
| [`document\hdf5\H5Gopen1`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L668) | `H5_DLL hid_t H5Gopen1 ( hid_t loc_id , const char * name )` |
| [`document\hdf5\H5Gopen2`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L211) | H5Gopen2() opens an existing group, name, at the location specified by loc\_id. `H5_DLL hid_t H5Gopen2 ( hid_t loc_id , const char * name , hid_t gapl_id )` |
| [`document\hdf5\H5Gopen_async`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L222) | `H5_DLL hid_t H5Gopen_async ( const char * app_file , const char * app_func , unsigned app_line , hid_t loc_id , const char * name , hid_t gapl_id , hid_t es_id )` |
| [`document\hdf5\H5Grefresh`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L451) | H5Grefresh() causes all buffers associated with a group to be cleared and immediately re-loaded with updated contents from disk. `H5_DLL herr_t H5Grefresh ( hid_t group_id )` |
| [`document\hdf5\H5Gset_comment`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L932) | `H5_DLL herr_t H5Gset_comment ( hid_t loc_id , const char * name , const char * comment )` |
| [`document\hdf5\H5Gunlink`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L850) | `H5_DLL herr_t H5Gunlink ( hid_t loc_id , const char * name )` |

#### `hdf5/src/H5Idevelop.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\hdf5\H5Iregister_future`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Idevelop.h#L134) | H5Iregister\_future() creates and returns a new ID for a "future" object. `H5_DLL hid_t H5Iregister_future ( H5I_type_t type , const void * object , H5I_future_realize_func_t realize_cb , H5I_future_discard_func_t discard_cb )` |

#### `hdf5/src/H5Ipublic.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\hdf5\H5Iclear_type`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L442) | H5Iclear\_type() deletes all identifiers of the type identified by the argument type. `H5_DLL herr_t H5Iclear_type ( H5I_type_t type , bool force )` |
| [`document\hdf5\H5Idec_ref`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L363) | H5Idec\_ref() decrements the reference count of the object identified by id. `H5_DLL int H5Idec_ref ( hid_t id )` |
| [`document\hdf5\H5Idec_type_ref`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L510) | H5Idec\_type\_ref() decrements the reference count on an identifier type. `H5_DLL int H5Idec_type_ref ( H5I_type_t type )` |
| [`document\hdf5\H5Idestroy_type`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L467) | Removes an identifier type and all identifiers within that type `H5_DLL herr_t H5Idestroy_type ( H5I_type_t type )` |
| [`document\hdf5\H5Iget_file_id`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L234) | H5Iget\_file\_id() returns the identifier of the file associated with the object referenced by id. `H5_DLL hid_t H5Iget_file_id ( hid_t id )` |
| [`document\hdf5\H5Iget_name`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L272) | H5Iget\_name() retrieves a name for the object identified by id. `H5_DLL ssize_t H5Iget_name ( hid_t id , char * name , size_t size )` |
| [`document\hdf5\H5Iget_ref`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L387) | H5Iget\_ref() retrieves the reference count of the object identified by id. `H5_DLL int H5Iget_ref ( hid_t id )` |
| [`document\hdf5\H5Iget_type`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L210) | H5Iget\_type() retrieves the type of the object identified by id. `H5_DLL H5I_type_t H5Iget_type ( hid_t id )` |
| [`document\hdf5\H5Iget_type_ref`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L531) | H5Iget\_type\_ref() retrieves the reference count on an ID type. `H5_DLL int H5Iget_type_ref ( H5I_type_t type )` |
| [`document\hdf5\H5Iinc_ref`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L317) | H5Iinc\_ref() increments the reference count of the object identified by id. `H5_DLL int H5Iinc_ref ( hid_t id )` |
| [`document\hdf5\H5Iinc_type_ref`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L488) | H5Iinc\_type\_ref() increments the reference count on an ID type. `H5_DLL int H5Iinc_type_ref ( H5I_type_t type )` |
| [`document\hdf5\H5Iis_valid`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L674) | H5Iis\_valid() determines whether the identifier id is valid. `H5_DLL htri_t H5Iis_valid ( hid_t id )` |
| [`document\hdf5\H5Iiterate`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L608) | H5Iiterate() calls the callback function op for each member of the identifier type type. `H5_DLL herr_t H5Iiterate ( H5I_type_t type , H5I_iterate_func_t op , void * op_data )` |
| [`document\hdf5\H5Inmembers`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L630) | H5Inmembers() returns the number of identifiers of the identifier type specified in type. `H5_DLL herr_t H5Inmembers ( H5I_type_t type , hsize_t * num_members )` |
| [`document\hdf5\H5Iobject_verify`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L152) | H5Iobject\_verify() returns a pointer to the memory referenced by id after verifying that id is of type type. `H5_DLL void * H5Iobject_verify ( hid_t id , H5I_type_t type )` |
| [`document\hdf5\H5Iregister`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L127) | H5Iregister() creates and returns a new ID for an object. `H5_DLL hid_t H5Iregister ( H5I_type_t type , const void * object )` |
| [`document\hdf5\H5Iregister_type1`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L717) | H5Iregister\_type1() allocates space for a new ID type and returns an identifier for it. `H5_DLL H5I_type_t H5Iregister_type1 ( size_t hash_size , unsigned reserved , H5I_free_t free_func )` |
| [`document\hdf5\H5Iregister_type2`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L416) | H5Iregister\_type2() allocates space for a new ID type and returns an identifier for it. `H5_DLL H5I_type_t H5Iregister_type2 ( unsigned reserved , H5I_free_t free_func )` |
| [`document\hdf5\H5Iremove_verify`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L184) | H5Iremove\_verify() first ensures that id belongs to type. `H5_DLL void * H5Iremove_verify ( hid_t id , H5I_type_t type )` |
| [`document\hdf5\H5Isearch`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L574) | H5Isearch() searches through a given ID type to find an object that satisfies the criteria defined by func. `H5_DLL void * H5Isearch ( H5I_type_t type , H5I_search_func_t func , void * key )` |
| [`document\hdf5\H5Itype_exists`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L646) | H5Itype\_exists() determines whether the given identifier type, type, is registered with the library. `H5_DLL htri_t H5Itype_exists ( H5I_type_t type )` |

#### `hdf5/src/H5Ldevelop.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\hdf5\H5Lregister`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Ldevelop.h#L272) | `H5_DLL herr_t H5Lregister ( const H5L_class_t * cls )` |
| [`document\hdf5\H5Lunregister`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Ldevelop.h#L290) | H5Lunregister() unregisters a class of user-defined links, preventing them from being traversed, queried, moved, etc. `H5_DLL herr_t H5Lunregister ( H5L_type_t id )` |

#### `hdf5/src/H5Lpublic.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\hdf5\H5Lcopy`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L227) | H5Lcopy() copies the link specified by src\_name from the location specified by src\_loc\_id to the location specified by dst\_loc\_id. `H5_DLL herr_t H5Lcopy ( hid_t src_loc , const char * src_name , hid_t dst_loc , const char * dst_name , hid_t lcpl_id , hid_t lapl_id )` |
| [`document\hdf5\H5Lcreate_external`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1417) | H5Lcreate\_external() creates a new external link. `H5_DLL herr_t H5Lcreate_external ( const char * file_name , const char * obj_name , hid_t link_loc_id , const char * link_name , hid_t lcpl_id , hid_t lapl_id )` |
| [`document\hdf5\H5Lcreate_hard`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L279) | H5Lcreate\_hard() creates a new hard link to a pre-existing object in an HDF5 file. `H5_DLL herr_t H5Lcreate_hard ( hid_t cur_loc , const char * cur_name , hid_t dst_loc , const char * dst_name , hid_t lcpl_id , hid_t lapl_id )` |
| [`document\hdf5\H5Lcreate_hard_async`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L287) | `H5_DLL herr_t H5Lcreate_hard_async ( const char * app_file , const char * app_func , unsigned app_line , hid_t cur_loc_id , const char * cur_name , hid_t new_loc_id , const char * new_name , hid_t lcpl_id , hid_t lapl_id , hid_t es_id )` |
| [`document\hdf5\H5Lcreate_soft`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L358) | H5Lcreate\_soft() creates a new soft link to an object in an HDF5 file. `H5_DLL herr_t H5Lcreate_soft ( const char * link_target , hid_t link_loc_id , const char * link_name , hid_t lcpl_id , hid_t lapl_id )` |
| [`document\hdf5\H5Lcreate_soft_async`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L366) | `H5_DLL herr_t H5Lcreate_soft_async ( const char * app_file , const char * app_func , unsigned app_line , const char * link_target , hid_t link_loc_id , const char * link_name , hid_t lcpl_id , hid_t lapl_id , hid_t es_id )` |
| [`document\hdf5\H5Lcreate_ud`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1218) | H5Lcreate\_ud() creates a link of user-defined type link\_type named link\_name at the location specified in link\_loc\_id with user-specified data udata. `H5_DLL herr_t H5Lcreate_ud ( hid_t link_loc_id , const char * link_name , H5L_type_t link_type , const void * udata , size_t udata_size , hid_t lcpl_id , hid_t lapl_id )` |
| [`document\hdf5\H5Ldelete`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L409) | H5Ldelete() removes the link specified by name from the location loc\_id. `H5_DLL herr_t H5Ldelete ( hid_t loc_id , const char * name , hid_t lapl_id )` |
| [`document\hdf5\H5Ldelete_async`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L416) | `H5_DLL herr_t H5Ldelete_async ( const char * app_file , const char * app_func , unsigned app_line , hid_t loc_id , const char * name , hid_t lapl_id , hid_t es_id )` |
| [`document\hdf5\H5Ldelete_by_idx`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L447) | H5Ldelete\_by\_idx() removes the \\Emph{n}-th link in a group according to the specified order, order, in the specified index, index. `H5_DLL herr_t H5Ldelete_by_idx ( hid_t loc_id , const char * group_name , H5_index_t idx_type , H5_iter_order_t order , hsize_t n , hid_t lapl_id )` |
| [`document\hdf5\H5Ldelete_by_idx_async`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L455) | `H5_DLL herr_t H5Ldelete_by_idx_async ( const char * app_file , const char * app_func , unsigned app_line , hid_t loc_id , const char * group_name , H5_index_t idx_type , H5_iter_order_t order , hsize_t n , hid_t lapl_id , hid_t es_id )` |
| [`document\hdf5\H5Lexists`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L659) | H5Lexists() allows an application to determine whether the link name exists in the location specified by loc\_id. `H5_DLL htri_t H5Lexists ( hid_t loc_id , const char * name , hid_t lapl_id )` |
| [`document\hdf5\H5Lexists_async`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L666) | `H5_DLL herr_t H5Lexists_async ( const char * app_file , const char * app_func , unsigned app_line , hid_t loc_id , const char * name , bool * exists , hid_t lapl_id , hid_t es_id )` |
| [`document\hdf5\H5Lget_info1`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1553) | `H5_DLL herr_t H5Lget_info1 ( hid_t loc_id , const char * name , H5L_info1_t * linfo , hid_t lapl_id )` |
| [`document\hdf5\H5Lget_info2`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L739) | H5Lget\_info2() returns information about the specified link through the linfo argument. `H5_DLL herr_t H5Lget_info2 ( hid_t loc_id , const char * name , H5L_info2_t * linfo , hid_t lapl_id )` |
| [`document\hdf5\H5Lget_info_by_idx1`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1612) | `H5_DLL herr_t H5Lget_info_by_idx1 ( hid_t loc_id , const char * group_name , H5_index_t idx_type , H5_iter_order_t order , hsize_t n , H5L_info1_t * linfo , hid_t lapl_id )` |
| [`document\hdf5\H5Lget_info_by_idx2`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L791) | H5Lget\_info\_by\_idx2() returns the metadata for a link in a group according to a specified field or index and a specified order. `H5_DLL herr_t H5Lget_info_by_idx2 ( hid_t loc_id , const char * group_name , H5_index_t idx_type , H5_iter_order_t order , hsize_t n , H5L_info2_t * linfo , hid_t lapl_id )` |
| [`document\hdf5\H5Lget_name_by_idx`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L841) | H5Lget\_name\_by\_idx() retrieves the name of the \\Emph{n}-th link in a group, according to the specified order, order, within a specified field or index, idx\_type. `H5_DLL ssize_t H5Lget_name_by_idx ( hid_t loc_id , const char * group_name , H5_index_t idx_type , H5_iter_order_t order , hsize_t n , char * name , size_t size , hid_t lapl_id )` |
| [`document\hdf5\H5Lget_val`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L515) | H5Lget\_val() returns the value of link name. `H5_DLL herr_t H5Lget_val ( hid_t loc_id , const char * name , void * buf , size_t size , hid_t lapl_id )` |
| [`document\hdf5\H5Lget_val_by_idx`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L571) | H5Lget\_val\_by\_idx() retrieves the value of the \\Emph{n}-th link in a group, according to the specified order, order, within an index, index. `H5_DLL herr_t H5Lget_val_by_idx ( hid_t loc_id , const char * group_name , H5_index_t idx_type , H5_iter_order_t order , hsize_t n , void * buf , size_t size , hid_t lapl_id )` |
| [`document\hdf5\H5Lis_registered`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1239) | H5Lis\_registered() tests whether a user-defined link class is currently registered, either by the HDF5 library or by the user through the use of H5Lregister(). `H5_DLL htri_t H5Lis_registered ( H5L_type_t id )` |
| [`document\hdf5\H5Literate1`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1687) | `H5_DLL herr_t H5Literate1 ( hid_t grp_id , H5_index_t idx_type , H5_iter_order_t order , hsize_t * idx , H5L_iterate1_t op , void * op_data )` |
| [`document\hdf5\H5Literate2`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L913) | H5Literate2() iterates through the links in a file or group, group\_id, in the order of the specified index, idx\_type, using a user-defined callback routine op. `H5_DLL herr_t H5Literate2 ( hid_t grp_id , H5_index_t idx_type , H5_iter_order_t order , hsize_t * idx , H5L_iterate2_t op , void * op_data )` |
| [`document\hdf5\H5Literate_async`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L926) | `H5_DLL herr_t H5Literate_async ( const char * app_file , const char * app_func , unsigned app_line , hid_t group_id , H5_index_t idx_type , H5_iter_order_t order , hsize_t * idx_p , H5L_iterate2_t op , void * op_data , hid_t es_id )` |
| [`document\hdf5\H5Literate_by_name1`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1762) | `H5_DLL herr_t H5Literate_by_name1 ( hid_t loc_id , const char * group_name , H5_index_t idx_type , H5_iter_order_t order , hsize_t * idx , H5L_iterate1_t op , void * op_data , hid_t lapl_id )` |
| [`document\hdf5\H5Literate_by_name2`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L999) | H5Literate\_by\_name2() iterates through the links in a group specified by loc\_id and group\_name, in the order of the specified index, idx\_type, using a user-defined callback routine op. `H5_DLL herr_t H5Literate_by_name2 ( hid_t loc_id , const char * group_name , H5_index_t idx_type , H5_iter_order_t order , hsize_t * idx , H5L_iterate2_t op , void * op_data , hid_t lapl_id )` |
| [`document\hdf5\H5Lmove`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L167) | H5Lmove() moves a link within an HDF5 file. `H5_DLL herr_t H5Lmove ( hid_t src_loc , const char * src_name , hid_t dst_loc , const char * dst_name , hid_t lcpl_id , hid_t lapl_id )` |
| [`document\hdf5\H5Lunpack_elink_val`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1285) | H5Lunpack\_elink\_val() decodes the external link information returned by H5Lget\_val() in the ext\_linkval buffer. `H5_DLL herr_t H5Lunpack_elink_val ( const void * ext_linkval , size_t link_size , unsigned * flags , const char * * filename , const char * * obj_path )` |
| [`document\hdf5\H5Lvisit1`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1853) | `H5_DLL herr_t H5Lvisit1 ( hid_t grp_id , H5_index_t idx_type , H5_iter_order_t order , H5L_iterate1_t op , void * op_data )` |
| [`document\hdf5\H5Lvisit2`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1085) | `H5_DLL herr_t H5Lvisit2 ( hid_t grp_id , H5_index_t idx_type , H5_iter_order_t order , H5L_iterate2_t op , void * op_data )` |
| [`document\hdf5\H5Lvisit_by_name1`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1948) | `H5_DLL herr_t H5Lvisit_by_name1 ( hid_t loc_id , const char * group_name , H5_index_t idx_type , H5_iter_order_t order , H5L_iterate1_t op , void * op_data , hid_t lapl_id )` |
| [`document\hdf5\H5Lvisit_by_name2`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1170) | `H5_DLL herr_t H5Lvisit_by_name2 ( hid_t loc_id , const char * group_name , H5_index_t idx_type , H5_iter_order_t order , H5L_iterate2_t op , void * op_data , hid_t lapl_id )` |

#### `hdf5/src/H5Mpublic.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\hdf5\H5Mclose`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L337) | H5Mclose() closes access to a map object specified by map\_id and releases resources used by it. `H5_DLL herr_t H5Mclose ( hid_t map_id )` |
| [`document\hdf5\H5Mclose_async`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L344) | `H5_DLL herr_t H5Mclose_async ( const char * app_file , const char * app_func , unsigned app_line , hid_t map_id , hid_t es_id )` |
| [`document\hdf5\H5Mcreate`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L243) | H5Mcreate() creates a new map object for storing key-value pairs. `H5_DLL hid_t H5Mcreate ( hid_t loc_id , const char * name , hid_t key_type_id , hid_t val_type_id , hid_t lcpl_id , hid_t mcpl_id , hid_t mapl_id )` |
| [`document\hdf5\H5Mcreate_anon`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L287) | H5Mcreate\_anon() creates a new map object for storing key-value pairs. `H5_DLL hid_t H5Mcreate_anon ( hid_t loc_id , hid_t key_type_id , hid_t val_type_id , hid_t mcpl_id , hid_t mapl_id )` |
| [`document\hdf5\H5Mcreate_async`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L251) | `H5_DLL hid_t H5Mcreate_async ( const char * app_file , const char * app_func , unsigned app_line , hid_t loc_id , const char * name , hid_t key_type_id , hid_t val_type_id , hid_t lcpl_id , hid_t mcpl_id , hid_t mapl_id , hid_t es_id )` |
| [`document\hdf5\H5Mdelete`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L664) | H5Mdelete() deletes a key-value pair from the map object specified by map\_id. key\_mem\_type\_id specifies the datatype for the provided key buffer key, and if different from that used to create the map object, the key will be internally converted to the datatype for the map object. `H5_DLL herr_t H5Mdelete ( hid_t map_id , hid_t key_mem_type_id , const void * key , hid_t dxpl_id )` |
| [`document\hdf5\H5Mexists`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L550) | H5Mexists() checks if the provided key is stored in the map object specified by map\_id. `H5_DLL herr_t H5Mexists ( hid_t map_id , hid_t key_mem_type_id , const void * key , bool * exists , hid_t dxpl_id )` |
| [`document\hdf5\H5Mget`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L511) | H5Mget() retrieves from a map object specified by map\_id, the value associated with the provided key key. key\_mem\_type\_id and val\_mem\_type\_id specify the datatypes for the provided key and value buffers. `H5_DLL herr_t H5Mget ( hid_t map_id , hid_t key_mem_type_id , const void * key , hid_t val_mem_type_id , void * value , hid_t dxpl_id )` |
| [`document\hdf5\H5Mget_access_plist`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L417) | H5Mget\_access\_plist() returns an identifier for a copy of the access property list for a map object specified by map\_id. `H5_DLL hid_t H5Mget_access_plist ( hid_t map_id )` |
| [`document\hdf5\H5Mget_async`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L519) | `H5_DLL herr_t H5Mget_async ( const char * app_file , const char * app_func , unsigned app_line , hid_t map_id , hid_t key_mem_type_id , const void * key , hid_t val_mem_type_id , void * value , hid_t dxpl_id , hid_t es_id )` |
| [`document\hdf5\H5Mget_count`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L435) | H5Mget\_count() retrieves the number of key-value pairs stored in a map specified by map\_id. `H5_DLL herr_t H5Mget_count ( hid_t map_id , hsize_t * count , hid_t dxpl_id )` |
| [`document\hdf5\H5Mget_create_plist`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L401) | H5Mget\_create\_plist() returns an identifier for a copy of the creation property list for a map object specified by map\_id. `H5_DLL hid_t H5Mget_create_plist ( hid_t map_id )` |
| [`document\hdf5\H5Mget_key_type`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L365) | H5Mget\_key\_type() retrieves key datatype as stored in the file for a map object specified by map\_id and returns identifier for the datatype. `H5_DLL hid_t H5Mget_key_type ( hid_t map_id )` |
| [`document\hdf5\H5Mget_val_type`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L382) | H5Mget\_val\_type() retrieves value datatype as stored in the file for a map object specified by map\_id and returns identifier for the datatype . `H5_DLL hid_t H5Mget_val_type ( hid_t map_id )` |
| [`document\hdf5\H5Miterate`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L593) | H5Miterate() iterates over all key-value pairs stored in the map object specified by map\_id, making the callback specified by op for each. `H5_DLL herr_t H5Miterate ( hid_t map_id , hsize_t * idx , hid_t key_mem_type_id , H5M_iterate_t op , void * op_data , hid_t dxpl_id )` |
| [`document\hdf5\H5Miterate_by_name`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L639) | H5Miterate\_by\_name() iterates over all key-value pairs stored in the map object specified by map\_id, making the callback specified by op for each. `H5_DLL herr_t H5Miterate_by_name ( hid_t loc_id , const char * map_name , hsize_t * idx , hid_t key_mem_type_id , H5M_iterate_t op , void * op_data , hid_t dxpl_id , hid_t lapl_id )` |
| [`document\hdf5\H5Mopen`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L307) | H5Mopen() finds a map object specified by name under the location specified by loc\_id. `H5_DLL hid_t H5Mopen ( hid_t loc_id , const char * name , hid_t mapl_id )` |
| [`document\hdf5\H5Mopen_async`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L314) | `H5_DLL hid_t H5Mopen_async ( const char * app_file , const char * app_func , unsigned app_line , hid_t loc_id , const char * name , hid_t mapl_id , hid_t es_id )` |
| [`document\hdf5\H5Mput`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L465) | H5Mput() adds a key-value pair to a map object specified by map\_id, or updates the value for the specified key if one was set previously. `H5_DLL herr_t H5Mput ( hid_t map_id , hid_t key_mem_type_id , const void * key , hid_t val_mem_type_id , const void * value , hid_t dxpl_id )` |
| [`document\hdf5\H5Mput_async`](../../third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L473) | `H5_DLL herr_t H5Mput_async ( const char * app_file , const char * app_func , unsigned app_line , hid_t map_id , hid_t key_mem_type_id , const void * key , hid_t val_mem_type_id , const void * value , hid_t dxpl_id , hid_t es_id )` |

[Все группы операторов](../operators.ru.md) · [HDF5](document-hdf5.ru.md)
