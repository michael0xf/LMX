# Datasets

Datasets — the HDF5 library.

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)

Group: `document\hdf5`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| HDF5 | [Help](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3) | Reading and writing hierarchical datasets, multidimensional arrays and metadata. |

<a id="purpose-datasets"></a>
## Datasets

A dataset associates values with an element type and dataspace. Reads and writes map file selections to memory regions; chunk operations address individual storage blocks.

### Dimension scales

- `document\hdf5\H5DSattach_scale` — Attach dimension scale dsid to dimension idx of dataset did.
- `document\hdf5\H5DSdetach_scale` — Detach dimension scale dsid from the dimension idx of dataset did.
- `document\hdf5\H5DSget_label` — Read the label for dimension idx of did into buffer label.
- `document\hdf5\H5DSget_num_scales` — H5DSget_num_scales() determines how many Dimension Scales are attached to dimension idx of dataset did.
- `document\hdf5\H5DSget_scale_name` — H5DSget_scale_name() retrieves the name attribute for scale did.
- `document\hdf5\H5DSis_attached` — Report if dimension scale dsid is currently attached to dimension idx of dataset did.
- `document\hdf5\H5DSis_scale` — H5DSis_scale() determines if did is a Dimension Scale, i.e., has class="DIMENSION_SCALE").
- `document\hdf5\H5DSiterate_scales`
- `document\hdf5\H5DSset_label` — Set label for the dimension idx of did to the value label.
- `document\hdf5\H5DSset_scale` — Convert dataset dsid to a dimension scale, with optional name, dimname.
- `document\hdf5\H5DSwith_new_ref` — H5DSwith_new_ref() takes any object identifier and checks if new references are used for dimension scales.
- `document\hdf5\H5Dscatter` — H5Dscatter() retrieves data from the supplied callback op and scatters it to the supplied buffer dst_buf in a manner similar to data being written to a dataset.
- `document\hdf5\H5Dset_extent` — H5Dset_extent() sets the current dimensions of the chunked dataset dset_id to the sizes specified in size.
- `document\hdf5\H5Dset_extent_async`

### Storage-chunk access

- `document\hdf5\H5DOappend` — Appends data to a dataset along a specified dimension.
- `document\hdf5\H5DOread_chunk`
- `document\hdf5\H5DOwrite_chunk`
- `document\hdf5\H5Dchunk_iter` — Iterate over all chunks of a chunked dataset
- `document\hdf5\H5Dget_chunk_index_type`
- `document\hdf5\H5Dget_chunk_info` — H5Dget_chunk_info() retrieves the offset coordinates, offset, filter mask, filter_mask, size, size, and address addr for the dataset specified by the identifier dset_id and the chunk specified by the index index.
- `document\hdf5\H5Dget_chunk_info_by_coord` — H5Dget_chunk_info_by_coord() retrieves the filter_mask, size, and addr for a chunk in the dataset specified by dset_id, using the coordinates specified by offset.
- `document\hdf5\H5Dget_chunk_storage_size` — H5Dget_chunk_storage_size() returns the size in bytes allocated in the file for a raw data chunk as specified by its logical offset in the dataset dset_id.
- `document\hdf5\H5Dget_num_chunks` — H5Dget_num_chunks() retrieves the number of chunks nchunks in a set of selected elements specified by fspace_id for a dataset specified by the identifier dset_id.
- `document\hdf5\H5Dopen1` — H5Dopen1() opens an existing dataset for access at the location specified by loc_id. loc_id may be a file, group, dataset, named datatype or attribute.
- `document\hdf5\H5Dopen2` — H5Dopen2() opens the existing dataset specified by a location identifier and name, loc_id and name, respectively.
- `document\hdf5\H5Dopen_async`
- `document\hdf5\H5Dread_chunk1` — H5Dread_chunk1() reads a raw data chunk as specified by its logical offset offset in a chunked dataset dset_id from the dataset in the file into the application memory buffer buf.
- `document\hdf5\H5Dread_chunk2` — H5Dread_chunk2() reads a raw data chunk as specified by its logical offset offset in a chunked dataset dset_id from the dataset in the file into the application memory buffer buf.
- `document\hdf5\H5Dwrite_chunk` — H5Dwrite_chunk() writes a raw data chunk as specified by its logical offset offset in a chunked dataset dset_id from the application memory buffer buf to the dataset in the file.
- `document\hdf5\H5dont_atexit` — H5dont_atexit() indicates to the library that an atexit() cleanup routine should not be installed.

### Reading and writing values

- `document\hdf5\H5Dfill` — H5Dfill() fills the dataspace selection, space_id, in memory with the fill value specified in fill.
- `document\hdf5\H5Diterate` — H5Diterate() iterates over all the data elements in the memory buffer buf, executing the callback function op once for each such data element.
- `document\hdf5\H5Dread` — H5Dread() reads a dataset, specified by its identifier dset_id, from the file into an application memory buffer buf.
- `document\hdf5\H5Dread_async`
- `document\hdf5\H5Dread_multi` — H5Dread_multi() reads data from count datasets, whose identifiers are listed in the dset_id array, from the file into multiple application memory buffers listed in the buf array.
- `document\hdf5\H5Dread_multi_async`
- `document\hdf5\H5Dvlen_get_buf_size` — H5Dvlen_get_buf_size() determines the number of bytes required to store the VL data from the dataset, using space_id for the selection in the dataset on disk and the type_id for the memory representation of the VL data in memory. size is returned with the number of bytes required to store the VL data in memory.
- `document\hdf5\H5Dvlen_reclaim` — H5Dvlen_reclaim() reclaims memory buffers created to store VL datatypes.
- `document\hdf5\H5Dwrite` — H5Dwrite() writes a (partial) dataset, specified by its identifier dset_id, from the application memory buffer buf into the file.
- `document\hdf5\H5Dwrite_async`
- `document\hdf5\H5Dwrite_multi` — H5Dwrite_multi() writes data to count datasets, whose identifiers are listed in the dset_id array, from multiple application memory buffers listed in the buf array.
- `document\hdf5\H5Dwrite_multi_async`

### Dataset creation, extents and information

- `document\hdf5\H5Dclose` — H5Dclose() terminates access to a dataset via the identifier dset_id and releases the underlying resources.
- `document\hdf5\H5Dclose_async`
- `document\hdf5\H5Dcreate1` — H5Dcreate1() creates a data set with a name, name, in the location specified by the identifier loc_id. loc_id may be a file, group, dataset, named datatype or attribute.
- `document\hdf5\H5Dcreate2` — H5Dcreate2() creates a new dataset named name at the location specified by loc_id, and associates constant and initial persistent properties with that dataset, including the datatype dtype_id, the dataspace space_id, and other properties as specified by the dataset creation property list dcpl_id and the access property list dapl_id, respectively.
- `document\hdf5\H5Dcreate_anon` — H5Dcreate_anon() creates a dataset in the file specified by loc_id.
- `document\hdf5\H5Dcreate_async`
- `document\hdf5\H5Ddebug`
- `document\hdf5\H5Dextend` — H5Dextend() verifies that the dataset is at least of size size, extending it if necessary.
- `document\hdf5\H5Dflush` — H5Dflush() causes all buffers associated with a dataset to be immediately flushed to disk without removing the data from the cache.
- `document\hdf5\H5Dformat_convert`
- `document\hdf5\H5Dgather` — H5Dgather() retrieves data from a selection within the supplied buffer src_buf and passes it to the supplied callback function op in a contiguous form.
- `document\hdf5\H5Dget_access_plist` — H5Dget_access_plist() returns a copy of the dataset access property list used to open the specified dataset, dset_id.
- `document\hdf5\H5Dget_create_plist` — H5Dget_create_plist() returns an identifier for a copy of the dataset creation property list associated with the dataset specified by dset_id.
- `document\hdf5\H5Dget_offset` — H5Dget_offset() returns the address in the file of the dataset, dset_id.
- `document\hdf5\H5Dget_space` — H5Dget_space() makes a copy of the dataspace of the dataset specified by dset_id.
- `document\hdf5\H5Dget_space_async`
- `document\hdf5\H5Dget_space_status` — H5Dget_space_status() determines whether space has been allocated for the dataset dset_id.
- `document\hdf5\H5Dget_storage_size` — H5Dget_storage_size() returns the amount of storage, in bytes, that is allocated in the file for the raw data of the dataset specified by dset_id.
- `document\hdf5\H5Dget_type` — H5Dget_type() returns an identifier of a copy of the datatype for a dataset.
- `document\hdf5\H5Drefresh` — H5Drefresh() causes all buffers associated with a dataset to be cleared and immediately re-loaded with updated contents from disk.

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)
