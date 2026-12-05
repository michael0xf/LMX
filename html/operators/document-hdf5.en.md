# Hierarchical scientific data

Hierarchical scientific data — the HDF5 library.

[All operator groups](../operators.en.md)

Group: `document\hdf5`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| HDF5 | [Help](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3) | [Catalog](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx) |

## Operations by purpose

| Section | Operations |
| --- | ---: |
| [Files and drivers](document-hdf5--files.en.md) | 197 |
| [Groups, links and objects](document-hdf5--groups-links.en.md) | 197 |
| [Datatypes](document-hdf5--datatypes.en.md) | 81 |
| [Datasets](document-hdf5--datasets.en.md) | 62 |
| [Access and storage properties](document-hdf5--properties.en.md) | 284 |

## Contents

- [Dataspaces and selections](#purpose-dataspaces)
- [Attributes](#purpose-attributes)
- [Filter and extension loading](#purpose-plugins)
- [Identifiers and resource management](#purpose-identifiers)
- [Diagnostics and asynchronous events](#purpose-errors)

<a id="purpose-dataspaces"></a>
## Dataspaces and selections

Describe data shape and select elements, points or blocks for operations.

- [`document\hdf5\H5Sclose`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1353) — H5Sclose() releases a dataspace.
- [`document\hdf5\H5Scombine_hyperslab`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1354) — H5Scombine_hyperslab() combines a hyperslab selection specified by start, stride, count and block with the current selection for the dataspace space_id, creating a new dataspace to return the generated selection.
- [`document\hdf5\H5Scombine_select`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1355) — H5Scombine_select() combines two hyperslab selections space1_id and space2_id with an operation, returning a new dataspace with the resulting selection.
- [`document\hdf5\H5Scopy`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1356) — H5Scopy() creates a new dataspace which is an exact copy of the dataspace identified by space_id.
- [`document\hdf5\H5Screate`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1357) — H5Screate() creates a new dataspace of a particular type.
- [`document\hdf5\H5Screate_simple`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1358) — H5Screate_simple() creates a new simple dataspace and opens it for access, returning a dataspace identifier.
- [`document\hdf5\H5Sdecode`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1359) — Decodes a binary object description of data space and returns a new object handle
- [`document\hdf5\H5Sencode1`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1361)
- [`document\hdf5\H5Sencode2`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1362) — Encodes a data space object description into a binary buffer
- [`document\hdf5\H5Sextent_copy`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1363) — H5Sextent_copy() copies the extent from src_id to dst_id.
- [`document\hdf5\H5Sextent_equal`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1364) — H5Sextent_equal() determines whether the dataspace extents of two dataspaces, space1_id and space2_id, are equal.
- [`document\hdf5\H5Sget_regular_hyperslab`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1365) — H5Sget_regular_hyperslab() takes the dataspace identifier, spaceid, and retrieves the values of start, stride, count, and block for the regular hyperslab selection.
- [`document\hdf5\H5Sget_select_bounds`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1366) — H5Sget_select_bounds() retrieves the coordinates of the bounding box containing the current selection and places them into user-supplied buffers.
- [`document\hdf5\H5Sget_select_elem_npoints`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1367) — H5Sget_select_elem_npoints() returns the number of element points in the current dataspace selection, so that the element points can be retrieved with H5Sget_select_elem_pointlist(). (This is similar to the way that H5Sget_select_hyper_nblocks() and H5Sget_select_hyper_blocklist() work with hyperslab selections.)
- [`document\hdf5\H5Sget_select_elem_pointlist`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1368) — H5Sget_select_elem_pointlist() returns the list of element points in the current dataspace selection space_id.
- [`document\hdf5\H5Sget_select_hyper_blocklist`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1369) — H5Sget_select_hyper_blocklist() returns a list of the hyperslab blocks currently selected.
- [`document\hdf5\H5Sget_select_hyper_nblocks`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1370) — H5Sget_select_hyper_nblocks() returns the number of hyperslab blocks in the current dataspace selection.
- [`document\hdf5\H5Sget_select_npoints`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1371) — H5Sget_select_npoints() determines the number of elements in the current selection of a dataspace.
- [`document\hdf5\H5Sget_select_type`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1372) — H5Sget_select_type() retrieves the type of dataspace selection currently defined for the dataspace space_id.
- [`document\hdf5\H5Sget_simple_extent_dims`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1373) — H5Sget_simple_extent_dims() returns the size and maximum sizes of each dimension of a dataspace space_id through the dims and maxdims parameters.
- [`document\hdf5\H5Sget_simple_extent_ndims`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1374) — H5Sget_simple_extent_ndims() determines the dimensionality (or rank) of a dataspace.
- [`document\hdf5\H5Sget_simple_extent_npoints`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1375) — H5Sget_simple_extent_npoints() determines the number of elements in a dataspace space_id.
- [`document\hdf5\H5Sget_simple_extent_type`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1376) — H5Sget_simple_extent_type() determines the current class of a dataspace space_id.
- [`document\hdf5\H5Sis_regular_hyperslab`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1377) — H5Sis_regular_hyperslab() takes the dataspace identifier, spaceid, and queries the type of the hyperslab selection.
- [`document\hdf5\H5Sis_simple`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1378) — H5Sis_simple() determines whether or not a dataspace is a simple dataspace.
- [`document\hdf5\H5Smodify_select`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1379) — H5Smodify_select() refines an existing hyperslab selection space1_id with an operation op, using a second hyperslab space2_id.
- [`document\hdf5\H5Soffset_simple`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1380) — H5Soffset_simple() sets the offset of a simple dataspace space_id.
- [`document\hdf5\H5Ssel_iter_close`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1381) — H5Ssel_iter_close() closes a dataspace selection iterator specified by sel_iter_id, releasing its state.
- [`document\hdf5\H5Ssel_iter_create`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1382) — H5Ssel_iter_create() creates a selection iterator and initializes it to start at the first element selected in the dataspace.
- [`document\hdf5\H5Ssel_iter_get_seq_list`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1383) — H5Ssel_iter_get_seq_list() retrieves a list of offset / length pairs (a list of "sequences") matching the selected elements for an iterator sel_iter_id, according to the iteration order for the iterator.
- [`document\hdf5\H5Ssel_iter_reset`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1384) — H5Ssel_iter_reset() resets a dataspace selection iterator back to an initial state so that the iterator may be used for iteration once again.
- [`document\hdf5\H5Sselect_adjust`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1385) — H5Sselect_adjust() shifts a dataspace selection by a specified logical offset within the dataspace extent.
- [`document\hdf5\H5Sselect_all`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1386) — H5Sselect_all() selects the entire extent of the dataspace dspace_id.
- [`document\hdf5\H5Sselect_copy`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1387) — H5Sselect_copy() copies all selection information (including offset) from the source dataspace src_id to the destination dataspace dst_id.
- [`document\hdf5\H5Sselect_elements`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1388) — H5Sselect_elements() selects array elements to be included in the selection for the space_id dataspace.
- [`document\hdf5\H5Sselect_hyperslab`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1389) — H5Sselect_hyperslab() selects a hyperslab region to add to the current selected region for the dataspace specified by space_id.
- [`document\hdf5\H5Sselect_intersect_block`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1390) — H5Sselect_intersect_block() checks to see if the current selection space_id in the dataspace intersects with the block specified by start and end.
- [`document\hdf5\H5Sselect_none`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1391) — H5Sselect_none() resets the selection region for the dataspace space_id to include no elements.
- [`document\hdf5\H5Sselect_project_intersection`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1392) — H5Sselect_project_intersection() computes the intersection between two dataspace selections and projects that intersection into a third selection.This can be useful for VOL developers to implement chunked or virtual datasets.
- [`document\hdf5\H5Sselect_shape_same`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1393) — H5Sselect_shape_same() checks to see if the current selection in the dataspaces are the same dimensionality and shape.
- [`document\hdf5\H5Sselect_valid`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1394) — H5Sselect_valid() verifies that the selection for the dataspace space_id is within the extent of the dataspace if the current offset for the dataspace is used.
- [`document\hdf5\H5Sset_extent_none`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1395) — H5Sset_extent_none() resets the type of a dataspace to #H5S_NULL with no extent information stored for the dataspace.
- [`document\hdf5\H5Sset_extent_simple`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1396) — H5Sset_extent_simple() sets or resets the size of an existing dataspace.
- [`document\hdf5\H5set_free_list_limits`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1656) — H5set_free_list_limits() sets size limits on all types of free lists.

<a id="example-capi_ca1d117fae20616d"></a>
### Example: `document\hdf5\H5Sget_simple_extent_npoints`

Count all points in a simple two-dimensional dataspace with extents 2 by 3.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_scientific_formats_hdf5\capi_ca1d117fae20616d(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_space_id` | A valid hid_t returned by successful H5Screate_simple with rank=2, dims=[2,3], maxdims=NULL. |

Conditions of this example:

- The fixture owns the dataspace ID and closes it with H5Sclose after the query. No HDF5 file is required.

The example check expects: `6`.

[Example and result check](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx)

<a id="purpose-attributes"></a>
## Attributes

- [`document\hdf5\H5Aclose`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L442) — H5Aclose() terminates access to the attribute through attr_id and releases the identifier.
- [`document\hdf5\H5Aclose_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L443)
- [`document\hdf5\H5Acreate1`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L446)
- [`document\hdf5\H5Acreate2`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L447) — H5Acreate2() creates an attribute, attr_name, which is attached to the object specified by the identifier loc_id.
- [`document\hdf5\H5Acreate_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L448)
- [`document\hdf5\H5Acreate_by_name`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L450) — H5Acreate_by_name() creates an attribute, attr_name, which is attached to the object specified by loc_id and obj_name.
- [`document\hdf5\H5Acreate_by_name_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L451)
- [`document\hdf5\H5Adelete`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L453) — H5Adelete() removes the attribute specified by its name, attr_name, from a file, dataset, group, or named datatype.
- [`document\hdf5\H5Adelete_by_idx`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L454) — H5Adelete_by_idx() removes an attribute specified by its location in an index, from an object.
- [`document\hdf5\H5Adelete_by_name`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L455) — H5Adelete_by_name() removes the attribute attr_name from an object specified by location and name, loc_id and obj_name, respectively.
- [`document\hdf5\H5Aexists`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L456) — H5Aexists() determines whether the attribute attr_name exists on the object specified by obj_id.
- [`document\hdf5\H5Aexists_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L457)
- [`document\hdf5\H5Aexists_by_name`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L459) — H5Aexists_by_name() determines whether the attribute attr_name exists on an object.
- [`document\hdf5\H5Aexists_by_name_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L460)
- [`document\hdf5\H5Aget_create_plist`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L462) — H5Aget_create_plist() returns an identifier for the attribute creation property list associated with the attribute specified by attr_id.
- [`document\hdf5\H5Aget_info`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L463) — H5Aget_info() retrieves attribute information, locating the attribute with an attribute identifier, attr_id.
- [`document\hdf5\H5Aget_info_by_idx`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L464) — H5Aget_info_by_idx() retrieves information for an attribute that is attached to an object, which is specified by its location and name, loc_id and obj_name, respectively.
- [`document\hdf5\H5Aget_info_by_name`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L465) — H5Aget_info_by_name() retrieves information for an attribute, attr_name, that is attached to an object specified by its location and name, loc_id and obj_name, respectively.
- [`document\hdf5\H5Aget_name`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L466) — H5Aget_name() retrieves the name of an attribute specified by the identifier, attr_id.
- [`document\hdf5\H5Aget_name_by_idx`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L467) — H5Aget_name_by_idx() retrieves the name of an attribute that is attached to an object, which is specified by its location and name, loc_id and obj_name, respectively.
- [`document\hdf5\H5Aget_num_attrs`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L468) — H5Aget_num_attrs() returns the number of attributes attached to the object specified by its identifier, loc_id.
- [`document\hdf5\H5Aget_space`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L469) — H5Aget_space() retrieves a copy of the dataspace for an attribute.
- [`document\hdf5\H5Aget_storage_size`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L470) — H5Aget_storage_size() returns the amount of storage that is required for the specified attribute, attr_id.
- [`document\hdf5\H5Aget_type`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L471) — H5Aget_type() retrieves a copy of the attribute's datatype.
- [`document\hdf5\H5Aiterate1`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L473)
- [`document\hdf5\H5Aiterate2`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L474)
- [`document\hdf5\H5Aiterate_by_name`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L475)
- [`document\hdf5\H5Aopen`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L476) — H5Aopen() opens an existing attribute, attr_name, that is attached to the object specified by an object identifier, obj_id.
- [`document\hdf5\H5Aopen_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L477)
- [`document\hdf5\H5Aopen_by_idx`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L479) — H5Aopen_by_idx() opens an existing attribute that is attached to an object specified by location and name, loc_id and obj_name, respectively.
- [`document\hdf5\H5Aopen_by_idx_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L480)
- [`document\hdf5\H5Aopen_by_name`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L482) — H5Aopen_by_name() opens an existing attribute, attr_name, that is attached to an object specified by location and name, loc_id and obj_name, respectively.
- [`document\hdf5\H5Aopen_by_name_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L483)
- [`document\hdf5\H5Aopen_idx`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L485) — H5Aopen_idx() opens an attribute that is attached to the object specified with loc_id.
- [`document\hdf5\H5Aopen_name`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L486) — H5Aopen_name() opens an attribute specified by its name, name, which is attached to the object specified with loc_id.
- [`document\hdf5\H5Aread`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L487) — H5Aread() reads an attribute, specified with attr_id.
- [`document\hdf5\H5Aread_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L488)
- [`document\hdf5\H5Arename`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L490) — H5Arename() changes the name of the attribute located at loc_id.
- [`document\hdf5\H5Arename_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L491)
- [`document\hdf5\H5Arename_by_name`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L493) — H5Arename_by_name() changes the name of attribute that is attached to the object specified by loc_id and obj_name.
- [`document\hdf5\H5Arename_by_name_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L494)
- [`document\hdf5\H5Awrite`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L496) — H5Awrite() writes an attribute, specified with attr_id.
- [`document\hdf5\H5Awrite_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L497)
- [`document\hdf5\H5allocate_memory`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1642) — H5allocate_memory() allocates a memory buffer of size bytes that will later be freed internally by the HDF5 library.
- [`document\hdf5\H5atclose`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1643) — H5atclose() registers a callback that the HDF5 library will invoke when closing.

<a id="purpose-plugins"></a>
## Filter and extension loading

- [`document\hdf5\H5PLappend`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1015) — H5PLappend() inserts a plugin path at the end of the plugin search path list.
- [`document\hdf5\H5PLget`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1016) — H5PLget() queries the plugin path at a specified index.
- [`document\hdf5\H5PLget_loading_state`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1017) — H5PLget_loading_state() retrieves the bitmask that controls whether a certain type of plugin (e.g.: filters, VOL drivers) will be loaded by the HDF5 library.
- [`document\hdf5\H5PLget_plugin_info`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1018)
- [`document\hdf5\H5PLget_plugin_type`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1019)
- [`document\hdf5\H5PLinsert`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1020) — H5PLinsert() inserts a plugin path at the specified index in the plugin search path list, moving other paths after index.
- [`document\hdf5\H5PLprepend`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1021) — Insert a plugin search path at the beginning of the search path list.
- [`document\hdf5\H5PLremove`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1022) — H5PLremove() removes a plugin path at the specified index and compacts the plugin search path list.
- [`document\hdf5\H5PLreplace`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1023) — H5PLreplace() replaces a plugin path at the specified index in the plugin search path list.
- [`document\hdf5\H5PLset_loading_state`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1024) — H5PLset_loading_state() uses one argument to enable or disable individual plugin types.
- [`document\hdf5\H5PLsize`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1025) — H5PLsize() retrieves the number of paths stored in the plugin search path list.
- [`document\hdf5\H5Zfilter_avail`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1630) — H5Zfilter_avail() determines whether the filter specified in id is available to the application.
- [`document\hdf5\H5Zget_filter_info`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1631) — H5Zget_filter_info() retrieves information about a filter.
- [`document\hdf5\H5Zregister`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1632)
- [`document\hdf5\H5Zunregister`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1633) — H5Zunregister() unregisters the filter specified in id.

<a id="purpose-identifiers"></a>
## Identifiers and resource management

- [`document\hdf5\H5Iclear_type`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L789) — H5Iclear_type() deletes all identifiers of the type identified by the argument type.
- [`document\hdf5\H5Idec_ref`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L790) — H5Idec_ref() decrements the reference count of the object identified by id.
- [`document\hdf5\H5Idec_type_ref`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L791) — H5Idec_type_ref() decrements the reference count on an identifier type.
- [`document\hdf5\H5Idestroy_type`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L792) — Removes an identifier type and all identifiers within that type
- [`document\hdf5\H5Iget_file_id`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L793) — H5Iget_file_id() returns the identifier of the file associated with the object referenced by id.
- [`document\hdf5\H5Iget_name`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L794) — H5Iget_name() retrieves a name for the object identified by id.
- [`document\hdf5\H5Iget_ref`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L795) — H5Iget_ref() retrieves the reference count of the object identified by id.
- [`document\hdf5\H5Iget_type`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L796) — H5Iget_type() retrieves the type of the object identified by id.
- [`document\hdf5\H5Iget_type_ref`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L797) — H5Iget_type_ref() retrieves the reference count on an ID type.
- [`document\hdf5\H5Iinc_ref`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L798) — H5Iinc_ref() increments the reference count of the object identified by id.
- [`document\hdf5\H5Iinc_type_ref`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L799) — H5Iinc_type_ref() increments the reference count on an ID type.
- [`document\hdf5\H5Iis_valid`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L800) — H5Iis_valid() determines whether the identifier id is valid.
- [`document\hdf5\H5Iiterate`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L801) — H5Iiterate() calls the callback function op for each member of the identifier type type.
- [`document\hdf5\H5Inmembers`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L802) — H5Inmembers() returns the number of identifiers of the identifier type specified in type.
- [`document\hdf5\H5Iobject_verify`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L803) — H5Iobject_verify() returns a pointer to the memory referenced by id after verifying that id is of type type.
- [`document\hdf5\H5Iregister`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L804) — H5Iregister() creates and returns a new ID for an object.
- [`document\hdf5\H5Iregister_future`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L805) — H5Iregister_future() creates and returns a new ID for a "future" object.
- [`document\hdf5\H5Iregister_type1`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L807) — H5Iregister_type1() allocates space for a new ID type and returns an identifier for it.
- [`document\hdf5\H5Iregister_type2`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L808) — H5Iregister_type2() allocates space for a new ID type and returns an identifier for it.
- [`document\hdf5\H5Iremove_verify`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L809) — H5Iremove_verify() first ensures that id belongs to type.
- [`document\hdf5\H5Isearch`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L810) — H5Isearch() searches through a given ID type to find an object that satisfies the criteria defined by func.
- [`document\hdf5\H5Itype_exists`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L811) — H5Itype_exists() determines whether the given identifier type, type, is registered with the library.
- [`document\hdf5\H5Mclose`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L927) — H5Mclose() closes access to a map object specified by map_id and releases resources used by it.
- [`document\hdf5\H5Mclose_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L928)
- [`document\hdf5\H5Mcreate`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L930) — H5Mcreate() creates a new map object for storing key-value pairs.
- [`document\hdf5\H5Mcreate_anon`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L931) — H5Mcreate_anon() creates a new map object for storing key-value pairs.
- [`document\hdf5\H5Mcreate_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L932)
- [`document\hdf5\H5Mdelete`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L934) — H5Mdelete() deletes a key-value pair from the map object specified by map_id. key_mem_type_id specifies the datatype for the provided key buffer key, and if different from that used to create the map object, the key will be internally converted to the datatype for the map object.
- [`document\hdf5\H5Mexists`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L935) — H5Mexists() checks if the provided key is stored in the map object specified by map_id.
- [`document\hdf5\H5Mget`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L936) — H5Mget() retrieves from a map object specified by map_id, the value associated with the provided key key. key_mem_type_id and val_mem_type_id specify the datatypes for the provided key and value buffers.
- [`document\hdf5\H5Mget_access_plist`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L937) — H5Mget_access_plist() returns an identifier for a copy of the access property list for a map object specified by map_id.
- [`document\hdf5\H5Mget_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L938)
- [`document\hdf5\H5Mget_count`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L940) — H5Mget_count() retrieves the number of key-value pairs stored in a map specified by map_id.
- [`document\hdf5\H5Mget_create_plist`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L941) — H5Mget_create_plist() returns an identifier for a copy of the creation property list for a map object specified by map_id.
- [`document\hdf5\H5Mget_key_type`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L942) — H5Mget_key_type() retrieves key datatype as stored in the file for a map object specified by map_id and returns identifier for the datatype.
- [`document\hdf5\H5Mget_val_type`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L943) — H5Mget_val_type() retrieves value datatype as stored in the file for a map object specified by map_id and returns identifier for the datatype .
- [`document\hdf5\H5Miterate`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L944) — H5Miterate() iterates over all key-value pairs stored in the map object specified by map_id, making the callback specified by op for each.
- [`document\hdf5\H5Miterate_by_name`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L945) — H5Miterate_by_name() iterates over all key-value pairs stored in the map object specified by map_id, making the callback specified by op for each.
- [`document\hdf5\H5Mopen`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L946) — H5Mopen() finds a map object specified by name under the location specified by loc_id.
- [`document\hdf5\H5Mopen_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L947)
- [`document\hdf5\H5Mput`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L949) — H5Mput() adds a key-value pair to a map object specified by map_id, or updates the value for the specified key if one was set previously.
- [`document\hdf5\H5Mput_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L950)
- [`document\hdf5\H5check_version`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1645) — H5check_version() verifies that the version of the HDF5 library with which an application was compiled, as indicated by the passed parameters, matches the version of the HDF5 library against which the application is currently linked.
- [`document\hdf5\H5close`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1646) — H5close() flushes all data to disk, closes all open HDF5 objects, and cleans up all memory used by the HDF5 library.
- [`document\hdf5\H5is_library_terminating`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1652) — H5is_library_terminating() queries whether the HDF5 library is in the process of shutting down.
- [`document\hdf5\H5is_library_threadsafe`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1653) — Determines whether the HDF5 library was built with the thread-safety feature enabled

<a id="purpose-errors"></a>
## Diagnostics and asynchronous events

- [`document\hdf5\H5EScancel`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L580) — H5EScancel() attempts to cancel operations in an event set specified by es_id.
- [`document\hdf5\H5ESclose`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L581) — H5ESclose() terminates access to an event set specified by es_id.
- [`document\hdf5\H5EScreate`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L582) — H5EScreate() creates a new event set and returns a corresponding event set identifier.
- [`document\hdf5\H5ESfree_err_info`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L583) — Convenience routine to free an array of H5ES_err_info_t structs
- [`document\hdf5\H5ESget_count`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L584) — H5ESget_count() retrieves number of events in an event set specified by es_id.
- [`document\hdf5\H5ESget_err_count`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L585) — H5ESget_err_count() retrieves the number of failed operations in an event set specified by es_id.
- [`document\hdf5\H5ESget_err_info`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L586) — H5ESget_err_info() retrieves information about failed operations in an event set specified by es_id.
- [`document\hdf5\H5ESget_err_status`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L587) — H5ESget_err_status() checks if event set specified by es_id has failed operations.
- [`document\hdf5\H5ESget_op_counter`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L588) — H5ESget_op_counter() retrieves the current accumulative count of event set operations since the event set creation of es_id.
- [`document\hdf5\H5ESget_requests`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L589)
- [`document\hdf5\H5ESinsert_request`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L590)
- [`document\hdf5\H5ESregister_complete_func`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L591) — Registers a callback to invoke when an operation completes within an event set
- [`document\hdf5\H5ESregister_insert_func`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L592) — Registers a callback to invoke when a new operation is inserted into an event set
- [`document\hdf5\H5ESwait`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L593) — H5ESwait() waits for operations in an event set es_id to wait with timeout.
- [`document\hdf5\H5Eappend_stack`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L598) — H5Eappend_stack() appends the messages from error stack src_stack_id to the error stack dst_stack_id.
- [`document\hdf5\H5Eauto_is_v2`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L599) — H5Eauto_is_v2() determines whether the error auto reporting function for an error stack conforms to the #H5E_auto2_t typedef or the #H5E_auto1_t typedef.
- [`document\hdf5\H5Eclear1`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L601)
- [`document\hdf5\H5Eclear2`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L602) — H5Eclear2() clears the error stack specified by err_stack, or, if err_stack is set to #H5E_DEFAULT, the error stack for the current thread.
- [`document\hdf5\H5Eclose_msg`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L603) — H5Eclose_msg() closes an error message identifier, which can be either a major or minor message.
- [`document\hdf5\H5Eclose_stack`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L604) — H5Eclose_stack() closes the error stack handle stack_id and releases its resources. #H5E_DEFAULT cannot be closed.
- [`document\hdf5\H5Ecreate_msg`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L605) — H5Ecreate_msg() adds an error message to an error class defined by client library or application program.
- [`document\hdf5\H5Ecreate_stack`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L606) — H5Ecreate_stack() creates a new empty error stack and returns the new stack's identifier.
- [`document\hdf5\H5Eget_auto1`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L608)
- [`document\hdf5\H5Eget_auto2`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L609) — H5Eget_auto2() returns the settings for the automatic error stack traversal function, func, and its data, client_data, that are associated with the error stack specified by estack_id.
- [`document\hdf5\H5Eget_class_name`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L610) — H5Eget_class_name() retrieves the name of the error class specified by the class identifier.
- [`document\hdf5\H5Eget_current_stack`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L611) — H5Eget_current_stack() copies the current error stack and returns an error stack identifier for the new copy.
- [`document\hdf5\H5Eget_major`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L612)
- [`document\hdf5\H5Eget_minor`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L613)
- [`document\hdf5\H5Eget_msg`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L614) — H5Eget_msg() retrieves the error message including its length and type.
- [`document\hdf5\H5Eget_num`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L615) — H5Eget_num() retrieves the number of error records in the error stack specified by error_stack_id (including major, minor messages and description).
- [`document\hdf5\H5Eis_paused`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L616) — H5Eis_paused() can be used within HDF5 VOL connectors and other dynamically loaded components to check if the HDF5 library, or other component has paused pushing error on the default error stack or an application stack.
- [`document\hdf5\H5Epause_stack`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L617) — H5Epause_stack() pauses pushing errors on an error stack.
- [`document\hdf5\H5Epop`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L618) — H5Epop() deletes the number of error records specified in count from the top of the error stack specified by err_stack (including major, minor messages and description).
- [`document\hdf5\H5Eprint1`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L620)
- [`document\hdf5\H5Eprint2`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L621) — H5Eprint2() prints the error stack specified by err_stack on the specified stream, stream.
- [`document\hdf5\H5Epush1`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L623)
- [`document\hdf5\H5Epush2`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L624)
- [`document\hdf5\H5Eregister_class`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L628) — H5Eregister_class() registers a client library or application program to the HDF5 error API so that the client library or application program can report errors together with the HDF5 library.
- [`document\hdf5\H5Eresume_stack`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L629) — H5Eresume_stack() resumes pushing errors on an error stack.
- [`document\hdf5\H5Eset_auto1`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L631)
- [`document\hdf5\H5Eset_auto2`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L632) — H5Eset_auto2() turns on or off automatic printing of errors for the error stack specified with estack_id.
- [`document\hdf5\H5Eset_current_stack`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L633) — H5Eset_current_stack() replaces the content of the current error stack with a copy of the content of the error stack specified by err_stack_id, and it closes the error stack specified by err_stack_id.
- [`document\hdf5\H5Eunregister_class`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L634) — H5Eunregister_class() removes the error class specified by class_id.
- [`document\hdf5\H5Ewalk1`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L636)
- [`document\hdf5\H5Ewalk2`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L637) — H5Ewalk2() walks the error stack specified by err_stack for the current thread and calls the function specified in func for each error along the way.

[All operator groups](../operators.en.md)
