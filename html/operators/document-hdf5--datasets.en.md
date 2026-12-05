# Datasets

Datasets — the HDF5 library.

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\hdf5`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| HDF5 | [Help](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L50922) | Reading and writing hierarchical datasets, multidimensional arrays and metadata. |

<a id="purpose-datasets"></a>
## Datasets

A dataset associates values with an element type and dataspace. Reads and writes map file selections to memory regions; chunk operations address individual storage blocks.

### Dimension scales

| Arguments | Meaning and use |
| --- | --- |
| `did`, `dsid`, `dset_id`, `obj_id` | An open HDF5 object ID. Loc_id supplies the object relative to which a name is resolved; other IDs directly select a file, dataset, attribute or group. |
| `name` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `type_id` | A datatype ID. Mem_type_id describes the in-memory representation separately from a dataset’s stored datatype. |
| `op_data`, `visitor`, `visitor_data` | An iteration/conversion callback and its user state. The callback receives current-object information according to its contract. |
| `size`, `dst_buf` | Read/write data or a fill value with separate types. Read fills a destination, while write takes a source; buffer capacity and element size are separate. |
| `idx`, `dsid`, `label`, `dim`, `dimname`, `with_new_ref` | Dimension number, label and scale dataset. These arguments associate a dataset dimension with its descriptive scale. |

- [`document\hdf5\H5DSattach_scale`](../../docs/core_catalog/bindings/document.lm2#L72684) — Attach dimension scale dsid to dimension idx of dataset did.
- [`document\hdf5\H5DSdetach_scale`](../../docs/core_catalog/bindings/document.lm2#L72685) — Detach dimension scale dsid from the dimension idx of dataset did.
- [`document\hdf5\H5DSget_label`](../../docs/core_catalog/bindings/document.lm2#L72686) — Read the label for dimension idx of did into buffer label.
- [`document\hdf5\H5DSget_num_scales`](../../docs/core_catalog/bindings/document.lm2#L72687) — H5DSget_num_scales() determines how many Dimension Scales are attached to dimension idx of dataset did.
- [`document\hdf5\H5DSget_scale_name`](../../docs/core_catalog/bindings/document.lm2#L72688) — H5DSget_scale_name() retrieves the name attribute for scale did.
- [`document\hdf5\H5DSis_attached`](../../docs/core_catalog/bindings/document.lm2#L72689) — Report if dimension scale dsid is currently attached to dimension idx of dataset did.
- [`document\hdf5\H5DSis_scale`](../../docs/core_catalog/bindings/document.lm2#L72690) — H5DSis_scale() determines if did is a Dimension Scale, i.e., has class="DIMENSION_SCALE").
- [`document\hdf5\H5DSiterate_scales`](../../docs/core_catalog/bindings/document.lm2#L72691)
- [`document\hdf5\H5DSset_label`](../../docs/core_catalog/bindings/document.lm2#L72692) — Set label for the dimension idx of did to the value label.
- [`document\hdf5\H5DSset_scale`](../../docs/core_catalog/bindings/document.lm2#L72693) — Convert dataset dsid to a dimension scale, with optional name, dimname.
- [`document\hdf5\H5DSwith_new_ref`](../../docs/core_catalog/bindings/document.lm2#L72694) — H5DSwith_new_ref() takes any object identifier and checks if new references are used for dimension scales.
- [`document\hdf5\H5Dscatter`](../../docs/core_catalog/bindings/document.lm2#L72732) — H5Dscatter() retrieves data from the supplied callback op and scatters it to the supplied buffer dst_buf in a manner similar to data being written to a dataset.
- [`document\hdf5\H5Dset_extent`](../../docs/core_catalog/bindings/document.lm2#L72733) — H5Dset_extent() sets the current dimensions of the chunked dataset dset_id to the sizes specified in size.
- [`document\hdf5\H5Dset_extent_async`](../../docs/core_catalog/bindings/document.lm2#L72734)

### Storage-chunk access

| Arguments | Meaning and use |
| --- | --- |
| `dset_id`, `loc_id`, `did` | An open HDF5 object ID. Loc_id supplies the object relative to which a name is resolved; other IDs directly select a file, dataset, attribute or group. |
| `name` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `fspace_id` | A dataspace/selection: rank/dims describes shape, and start/stride/count/block defines a hyperslab. Mem_space_id and file_space_id map selected memory and file elements. |
| `dxpl_id`, `dapl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `op_data` | An iteration/conversion callback and its user state. The callback receives current-object information according to its contract. |
| `buf`, `size`, `data_size`, `buf_size` | Read/write data or a fill value with separate types. Read fills a destination, while write takes a source; buffer capacity and element size are separate. |
| `offset`, `filters`, `filter_mask`, `addr`, `size`, `chk_idx`, `chunk_bytes`, `nchunks` | Chunk coordinates/index, applied-filter mask and byte size. Axis/extension selects the dimension and amount by which to extend the dataset. |

- [`document\hdf5\H5DOappend`](../../docs/core_catalog/bindings/document.lm2#L72681) — Appends data to a dataset along a specified dimension.
- [`document\hdf5\H5DOread_chunk`](../../docs/core_catalog/bindings/document.lm2#L72682)
- [`document\hdf5\H5DOwrite_chunk`](../../docs/core_catalog/bindings/document.lm2#L72683)
- [`document\hdf5\H5Dchunk_iter`](../../docs/core_catalog/bindings/document.lm2#L72695) — Iterate over all chunks of a chunked dataset
- [`document\hdf5\H5Dget_chunk_index_type`](../../docs/core_catalog/bindings/document.lm2#L72709)
- [`document\hdf5\H5Dget_chunk_info`](../../docs/core_catalog/bindings/document.lm2#L72710) — H5Dget_chunk_info() retrieves the offset coordinates, offset, filter mask, filter_mask, size, size, and address addr for the dataset specified by the identifier dset_id and the chunk specified by the index index.
- [`document\hdf5\H5Dget_chunk_info_by_coord`](../../docs/core_catalog/bindings/document.lm2#L72711) — H5Dget_chunk_info_by_coord() retrieves the filter_mask, size, and addr for a chunk in the dataset specified by dset_id, using the coordinates specified by offset.
- [`document\hdf5\H5Dget_chunk_storage_size`](../../docs/core_catalog/bindings/document.lm2#L72712) — H5Dget_chunk_storage_size() returns the size in bytes allocated in the file for a raw data chunk as specified by its logical offset in the dataset dset_id.
- [`document\hdf5\H5Dget_num_chunks`](../../docs/core_catalog/bindings/document.lm2#L72714) — H5Dget_num_chunks() retrieves the number of chunks nchunks in a set of selected elements specified by fspace_id for a dataset specified by the identifier dset_id.
- [`document\hdf5\H5Dopen1`](../../docs/core_catalog/bindings/document.lm2#L72722) — H5Dopen1() opens an existing dataset for access at the location specified by loc_id. loc_id may be a file, group, dataset, named datatype or attribute.
- [`document\hdf5\H5Dopen2`](../../docs/core_catalog/bindings/document.lm2#L72723) — H5Dopen2() opens the existing dataset specified by a location identifier and name, loc_id and name, respectively.
- [`document\hdf5\H5Dopen_async`](../../docs/core_catalog/bindings/document.lm2#L72724)
- [`document\hdf5\H5Dread_chunk1`](../../docs/core_catalog/bindings/document.lm2#L72727) — H5Dread_chunk1() reads a raw data chunk as specified by its logical offset offset in a chunked dataset dset_id from the dataset in the file into the application memory buffer buf.
- [`document\hdf5\H5Dread_chunk2`](../../docs/core_catalog/bindings/document.lm2#L72728) — H5Dread_chunk2() reads a raw data chunk as specified by its logical offset offset in a chunked dataset dset_id from the dataset in the file into the application memory buffer buf.
- [`document\hdf5\H5Dwrite_chunk`](../../docs/core_catalog/bindings/document.lm2#L72739) — H5Dwrite_chunk() writes a raw data chunk as specified by its logical offset offset in a chunked dataset dset_id from the application memory buffer buf to the dataset in the file.
- [`document\hdf5\H5dont_atexit`](../../docs/core_catalog/bindings/document.lm2#L73644) — H5dont_atexit() indicates to the library that an atexit() cleanup routine should not be installed.

### Reading and writing values

| Arguments | Meaning and use |
| --- | --- |
| `dset_id` | An open HDF5 object ID. Loc_id supplies the object relative to which a name is resolved; other IDs directly select a file, dataset, attribute or group. |
| `mem_type_id`, `type_id` | A datatype ID. Mem_type_id describes the in-memory representation separately from a dataset’s stored datatype. |
| `mem_space_id`, `file_space_id`, `space_id` | A dataspace/selection: rank/dims describes shape, and start/stride/count/block defines a hyperslab. Mem_space_id and file_space_id map selected memory and file elements. |
| `dxpl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `operator_data` | An iteration/conversion callback and its user state. The callback receives current-object information according to its contract. |
| `buf`, `fill`, `fill_type_id`, `buf_type_id`, `size` | Read/write data or a fill value with separate types. Read fills a destination, while write takes a source; buffer capacity and element size are separate. |

- [`document\hdf5\H5Dfill`](../../docs/core_catalog/bindings/document.lm2#L72704) — H5Dfill() fills the dataspace selection, space_id, in memory with the fill value specified in fill.
- [`document\hdf5\H5Diterate`](../../docs/core_catalog/bindings/document.lm2#L72721) — H5Diterate() iterates over all the data elements in the memory buffer buf, executing the callback function op once for each such data element.
- [`document\hdf5\H5Dread`](../../docs/core_catalog/bindings/document.lm2#L72725) — H5Dread() reads a dataset, specified by its identifier dset_id, from the file into an application memory buffer buf.
- [`document\hdf5\H5Dread_async`](../../docs/core_catalog/bindings/document.lm2#L72726)
- [`document\hdf5\H5Dread_multi`](../../docs/core_catalog/bindings/document.lm2#L72729) — H5Dread_multi() reads data from count datasets, whose identifiers are listed in the dset_id array, from the file into multiple application memory buffers listed in the buf array.
- [`document\hdf5\H5Dread_multi_async`](../../docs/core_catalog/bindings/document.lm2#L72730)
- [`document\hdf5\H5Dvlen_get_buf_size`](../../docs/core_catalog/bindings/document.lm2#L72735) — H5Dvlen_get_buf_size() determines the number of bytes required to store the VL data from the dataset, using space_id for the selection in the dataset on disk and the type_id for the memory representation of the VL data in memory. size is returned with the number of bytes required to store the VL data in memory.
- [`document\hdf5\H5Dvlen_reclaim`](../../docs/core_catalog/bindings/document.lm2#L72736) — H5Dvlen_reclaim() reclaims memory buffers created to store VL datatypes.
- [`document\hdf5\H5Dwrite`](../../docs/core_catalog/bindings/document.lm2#L72737) — H5Dwrite() writes a (partial) dataset, specified by its identifier dset_id, from the application memory buffer buf into the file.
- [`document\hdf5\H5Dwrite_async`](../../docs/core_catalog/bindings/document.lm2#L72738)
- [`document\hdf5\H5Dwrite_multi`](../../docs/core_catalog/bindings/document.lm2#L72740) — H5Dwrite_multi() writes data to count datasets, whose identifiers are listed in the dset_id array, from multiple application memory buffers listed in the buf array.
- [`document\hdf5\H5Dwrite_multi_async`](../../docs/core_catalog/bindings/document.lm2#L72741)

### Dataset creation, extents and information

| Arguments | Meaning and use |
| --- | --- |
| `dset_id`, `loc_id` | An open HDF5 object ID. Loc_id supplies the object relative to which a name is resolved; other IDs directly select a file, dataset, attribute or group. |
| `name` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `type_id` | A datatype ID. Mem_type_id describes the in-memory representation separately from a dataset’s stored datatype. |
| `space_id` | A dataspace/selection: rank/dims describes shape, and start/stride/count/block defines a hyperslab. Mem_space_id and file_space_id map selected memory and file elements. |
| `dcpl_id`, `dapl_id`, `lcpl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `op_data` | An iteration/conversion callback and its user state. The callback receives current-object information according to its contract. |
| `src_buf`, `dst_buf`, `size`, `dst_buf_size` | Read/write data or a fill value with separate types. Read fills a destination, while write takes a source; buffer capacity and element size are separate. |

- [`document\hdf5\H5Dclose`](../../docs/core_catalog/bindings/document.lm2#L72696) — H5Dclose() terminates access to a dataset via the identifier dset_id and releases the underlying resources.
- [`document\hdf5\H5Dclose_async`](../../docs/core_catalog/bindings/document.lm2#L72697)
- [`document\hdf5\H5Dcreate1`](../../docs/core_catalog/bindings/document.lm2#L72698) — H5Dcreate1() creates a data set with a name, name, in the location specified by the identifier loc_id. loc_id may be a file, group, dataset, named datatype or attribute.
- [`document\hdf5\H5Dcreate2`](../../docs/core_catalog/bindings/document.lm2#L72699) — H5Dcreate2() creates a new dataset named name at the location specified by loc_id, and associates constant and initial persistent properties with that dataset, including the datatype dtype_id, the dataspace space_id, and other properties as specified by the dataset creation property list dcpl_id and the access property list dapl_id, respectively.
- [`document\hdf5\H5Dcreate_anon`](../../docs/core_catalog/bindings/document.lm2#L72700) — H5Dcreate_anon() creates a dataset in the file specified by loc_id.
- [`document\hdf5\H5Dcreate_async`](../../docs/core_catalog/bindings/document.lm2#L72701)
- [`document\hdf5\H5Ddebug`](../../docs/core_catalog/bindings/document.lm2#L72702)
- [`document\hdf5\H5Dextend`](../../docs/core_catalog/bindings/document.lm2#L72703) — H5Dextend() verifies that the dataset is at least of size size, extending it if necessary.
- [`document\hdf5\H5Dflush`](../../docs/core_catalog/bindings/document.lm2#L72705) — H5Dflush() causes all buffers associated with a dataset to be immediately flushed to disk without removing the data from the cache.
- [`document\hdf5\H5Dformat_convert`](../../docs/core_catalog/bindings/document.lm2#L72706)
- [`document\hdf5\H5Dgather`](../../docs/core_catalog/bindings/document.lm2#L72707) — H5Dgather() retrieves data from a selection within the supplied buffer src_buf and passes it to the supplied callback function op in a contiguous form.
- [`document\hdf5\H5Dget_access_plist`](../../docs/core_catalog/bindings/document.lm2#L72708) — H5Dget_access_plist() returns a copy of the dataset access property list used to open the specified dataset, dset_id.
- [`document\hdf5\H5Dget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L72713) — H5Dget_create_plist() returns an identifier for a copy of the dataset creation property list associated with the dataset specified by dset_id.
- [`document\hdf5\H5Dget_offset`](../../docs/core_catalog/bindings/document.lm2#L72715) — H5Dget_offset() returns the address in the file of the dataset, dset_id.
- [`document\hdf5\H5Dget_space`](../../docs/core_catalog/bindings/document.lm2#L72716) — H5Dget_space() makes a copy of the dataspace of the dataset specified by dset_id.
- [`document\hdf5\H5Dget_space_async`](../../docs/core_catalog/bindings/document.lm2#L72717)
- [`document\hdf5\H5Dget_space_status`](../../docs/core_catalog/bindings/document.lm2#L72718) — H5Dget_space_status() determines whether space has been allocated for the dataset dset_id.
- [`document\hdf5\H5Dget_storage_size`](../../docs/core_catalog/bindings/document.lm2#L72719) — H5Dget_storage_size() returns the amount of storage, in bytes, that is allocated in the file for the raw data of the dataset specified by dset_id.
- [`document\hdf5\H5Dget_type`](../../docs/core_catalog/bindings/document.lm2#L72720) — H5Dget_type() returns an identifier of a copy of the datatype for a dataset.
- [`document\hdf5\H5Drefresh`](../../docs/core_catalog/bindings/document.lm2#L72731) — H5Drefresh() causes all buffers associated with a dataset to be cleared and immediately re-loaded with updated contents from disk.

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)
