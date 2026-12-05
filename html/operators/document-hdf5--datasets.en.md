# Datasets

Datasets — the HDF5 library.

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)

Group: `document\hdf5`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| HDF5 | [Help](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3) | [Catalog](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx) |

<a id="purpose-datasets"></a>
## Datasets

Create datasets, read and write their elements and manage their storage.

- [`document\hdf5\H5DOappend`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L499) — Appends data to a dataset along a specified dimension.
- [`document\hdf5\H5DOread_chunk`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L500)
- [`document\hdf5\H5DOwrite_chunk`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L501)
- [`document\hdf5\H5DSattach_scale`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L503) — Attach dimension scale dsid to dimension idx of dataset did.
- [`document\hdf5\H5DSdetach_scale`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L504) — Detach dimension scale dsid from the dimension idx of dataset did.
- [`document\hdf5\H5DSget_label`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L505) — Read the label for dimension idx of did into buffer label.
- [`document\hdf5\H5DSget_num_scales`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L506) — H5DSget_num_scales() determines how many Dimension Scales are attached to dimension idx of dataset did.
- [`document\hdf5\H5DSget_scale_name`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L507) — H5DSget_scale_name() retrieves the name attribute for scale did.
- [`document\hdf5\H5DSis_attached`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L508) — Report if dimension scale dsid is currently attached to dimension idx of dataset did.
- [`document\hdf5\H5DSis_scale`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L509) — H5DSis_scale() determines if did is a Dimension Scale, i.e., has class="DIMENSION_SCALE").
- [`document\hdf5\H5DSiterate_scales`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L510)
- [`document\hdf5\H5DSset_label`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L511) — Set label for the dimension idx of did to the value label.
- [`document\hdf5\H5DSset_scale`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L512) — Convert dataset dsid to a dimension scale, with optional name, dimname.
- [`document\hdf5\H5DSwith_new_ref`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L513) — H5DSwith_new_ref() takes any object identifier and checks if new references are used for dimension scales.
- [`document\hdf5\H5Dchunk_iter`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L519) — Iterate over all chunks of a chunked dataset
- [`document\hdf5\H5Dclose`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L520) — H5Dclose() terminates access to a dataset via the identifier dset_id and releases the underlying resources.
- [`document\hdf5\H5Dclose_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L521)
- [`document\hdf5\H5Dcreate1`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L524) — H5Dcreate1() creates a data set with a name, name, in the location specified by the identifier loc_id. loc_id may be a file, group, dataset, named datatype or attribute.
- [`document\hdf5\H5Dcreate2`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L525) — H5Dcreate2() creates a new dataset named name at the location specified by loc_id, and associates constant and initial persistent properties with that dataset, including the datatype dtype_id, the dataspace space_id, and other properties as specified by the dataset creation property list dcpl_id and the access property list dapl_id, respectively.
- [`document\hdf5\H5Dcreate_anon`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L526) — H5Dcreate_anon() creates a dataset in the file specified by loc_id.
- [`document\hdf5\H5Dcreate_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L527)
- [`document\hdf5\H5Ddebug`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L529)
- [`document\hdf5\H5Dextend`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L530) — H5Dextend() verifies that the dataset is at least of size size, extending it if necessary.
- [`document\hdf5\H5Dfill`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L531) — H5Dfill() fills the dataspace selection, space_id, in memory with the fill value specified in fill.
- [`document\hdf5\H5Dflush`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L532) — H5Dflush() causes all buffers associated with a dataset to be immediately flushed to disk without removing the data from the cache.
- [`document\hdf5\H5Dformat_convert`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L533)
- [`document\hdf5\H5Dgather`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L534) — H5Dgather() retrieves data from a selection within the supplied buffer src_buf and passes it to the supplied callback function op in a contiguous form.
- [`document\hdf5\H5Dget_access_plist`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L535) — H5Dget_access_plist() returns a copy of the dataset access property list used to open the specified dataset, dset_id.
- [`document\hdf5\H5Dget_chunk_index_type`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L536)
- [`document\hdf5\H5Dget_chunk_info`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L537) — H5Dget_chunk_info() retrieves the offset coordinates, offset, filter mask, filter_mask, size, size, and address addr for the dataset specified by the identifier dset_id and the chunk specified by the index index.
- [`document\hdf5\H5Dget_chunk_info_by_coord`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L538) — H5Dget_chunk_info_by_coord() retrieves the filter_mask, size, and addr for a chunk in the dataset specified by dset_id, using the coordinates specified by offset.
- [`document\hdf5\H5Dget_chunk_storage_size`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L539) — H5Dget_chunk_storage_size() returns the size in bytes allocated in the file for a raw data chunk as specified by its logical offset in the dataset dset_id.
- [`document\hdf5\H5Dget_create_plist`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L540) — H5Dget_create_plist() returns an identifier for a copy of the dataset creation property list associated with the dataset specified by dset_id.
- [`document\hdf5\H5Dget_num_chunks`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L541) — H5Dget_num_chunks() retrieves the number of chunks nchunks in a set of selected elements specified by fspace_id for a dataset specified by the identifier dset_id.
- [`document\hdf5\H5Dget_offset`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L542) — H5Dget_offset() returns the address in the file of the dataset, dset_id.
- [`document\hdf5\H5Dget_space`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L543) — H5Dget_space() makes a copy of the dataspace of the dataset specified by dset_id.
- [`document\hdf5\H5Dget_space_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L544)
- [`document\hdf5\H5Dget_space_status`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L546) — H5Dget_space_status() determines whether space has been allocated for the dataset dset_id.
- [`document\hdf5\H5Dget_storage_size`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L547) — H5Dget_storage_size() returns the amount of storage, in bytes, that is allocated in the file for the raw data of the dataset specified by dset_id.
- [`document\hdf5\H5Dget_type`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L548) — H5Dget_type() returns an identifier of a copy of the datatype for a dataset.
- [`document\hdf5\H5Diterate`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L549) — H5Diterate() iterates over all the data elements in the memory buffer buf, executing the callback function op once for each such data element.
- [`document\hdf5\H5Dopen1`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L551) — H5Dopen1() opens an existing dataset for access at the location specified by loc_id. loc_id may be a file, group, dataset, named datatype or attribute.
- [`document\hdf5\H5Dopen2`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L552) — H5Dopen2() opens the existing dataset specified by a location identifier and name, loc_id and name, respectively.
- [`document\hdf5\H5Dopen_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L553)
- [`document\hdf5\H5Dread`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L555) — H5Dread() reads a dataset, specified by its identifier dset_id, from the file into an application memory buffer buf.
- [`document\hdf5\H5Dread_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L556)
- [`document\hdf5\H5Dread_chunk1`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L559) — H5Dread_chunk1() reads a raw data chunk as specified by its logical offset offset in a chunked dataset dset_id from the dataset in the file into the application memory buffer buf.
- [`document\hdf5\H5Dread_chunk2`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L560) — H5Dread_chunk2() reads a raw data chunk as specified by its logical offset offset in a chunked dataset dset_id from the dataset in the file into the application memory buffer buf.
- [`document\hdf5\H5Dread_multi`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L561) — H5Dread_multi() reads data from count datasets, whose identifiers are listed in the dset_id array, from the file into multiple application memory buffers listed in the buf array.
- [`document\hdf5\H5Dread_multi_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L562)
- [`document\hdf5\H5Drefresh`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L564) — H5Drefresh() causes all buffers associated with a dataset to be cleared and immediately re-loaded with updated contents from disk.
- [`document\hdf5\H5Dscatter`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L565) — H5Dscatter() retrieves data from the supplied callback op and scatters it to the supplied buffer dst_buf in a manner similar to data being written to a dataset.
- [`document\hdf5\H5Dset_extent`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L566) — H5Dset_extent() sets the current dimensions of the chunked dataset dset_id to the sizes specified in size.
- [`document\hdf5\H5Dset_extent_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L567)
- [`document\hdf5\H5Dvlen_get_buf_size`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L569) — H5Dvlen_get_buf_size() determines the number of bytes required to store the VL data from the dataset, using space_id for the selection in the dataset on disk and the type_id for the memory representation of the VL data in memory. size is returned with the number of bytes required to store the VL data in memory.
- [`document\hdf5\H5Dvlen_reclaim`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L570) — H5Dvlen_reclaim() reclaims memory buffers created to store VL datatypes.
- [`document\hdf5\H5Dwrite`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L571) — H5Dwrite() writes a (partial) dataset, specified by its identifier dset_id, from the application memory buffer buf into the file.
- [`document\hdf5\H5Dwrite_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L572)
- [`document\hdf5\H5Dwrite_chunk`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L574) — H5Dwrite_chunk() writes a raw data chunk as specified by its logical offset offset in a chunked dataset dset_id from the application memory buffer buf to the dataset in the file.
- [`document\hdf5\H5Dwrite_multi`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L575) — H5Dwrite_multi() writes data to count datasets, whose identifiers are listed in the dset_id array, from multiple application memory buffers listed in the buf array.
- [`document\hdf5\H5Dwrite_multi_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L576)
- [`document\hdf5\H5dont_atexit`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1647) — H5dont_atexit() indicates to the library that an atexit() cleanup routine should not be installed.

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)
