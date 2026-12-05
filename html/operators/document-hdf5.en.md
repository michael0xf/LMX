# Hierarchical scientific data

Hierarchical scientific data — the HDF5 library.

[All operator groups](../operators.en.md)

Group: `document\hdf5`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| HDF5 | [Help](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3) | Reading and writing hierarchical datasets, multidimensional arrays and metadata. |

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

A dataspace describes dimensions and selected elements separately from values. Set its extent, then optionally select points or a hyperslab; total element count differs from selection size.

- `document\hdf5\H5Sclose` — H5Sclose() releases a dataspace.
- `document\hdf5\H5Scombine_hyperslab` — H5Scombine_hyperslab() combines a hyperslab selection specified by start, stride, count and block with the current selection for the dataspace space_id, creating a new dataspace to return the generated selection.
- `document\hdf5\H5Scombine_select` — H5Scombine_select() combines two hyperslab selections space1_id and space2_id with an operation, returning a new dataspace with the resulting selection.
- `document\hdf5\H5Scopy` — H5Scopy() creates a new dataspace which is an exact copy of the dataspace identified by space_id.
- `document\hdf5\H5Screate` — H5Screate() creates a new dataspace of a particular type.
- `document\hdf5\H5Screate_simple` — H5Screate_simple() creates a new simple dataspace and opens it for access, returning a dataspace identifier.
- `document\hdf5\H5Sdecode` — Decodes a binary object description of data space and returns a new object handle
- `document\hdf5\H5Sencode1`
- `document\hdf5\H5Sencode2` — Encodes a data space object description into a binary buffer
- `document\hdf5\H5Sextent_copy` — H5Sextent_copy() copies the extent from src_id to dst_id.
- `document\hdf5\H5Sextent_equal` — H5Sextent_equal() determines whether the dataspace extents of two dataspaces, space1_id and space2_id, are equal.
- `document\hdf5\H5Sget_regular_hyperslab` — H5Sget_regular_hyperslab() takes the dataspace identifier, spaceid, and retrieves the values of start, stride, count, and block for the regular hyperslab selection.
- `document\hdf5\H5Sget_select_bounds` — H5Sget_select_bounds() retrieves the coordinates of the bounding box containing the current selection and places them into user-supplied buffers.
- `document\hdf5\H5Sget_select_elem_npoints` — H5Sget_select_elem_npoints() returns the number of element points in the current dataspace selection, so that the element points can be retrieved with H5Sget_select_elem_pointlist(). (This is similar to the way that H5Sget_select_hyper_nblocks() and H5Sget_select_hyper_blocklist() work with hyperslab selections.)
- `document\hdf5\H5Sget_select_elem_pointlist` — H5Sget_select_elem_pointlist() returns the list of element points in the current dataspace selection space_id.
- `document\hdf5\H5Sget_select_hyper_blocklist` — H5Sget_select_hyper_blocklist() returns a list of the hyperslab blocks currently selected.
- `document\hdf5\H5Sget_select_hyper_nblocks` — H5Sget_select_hyper_nblocks() returns the number of hyperslab blocks in the current dataspace selection.
- `document\hdf5\H5Sget_select_npoints` — H5Sget_select_npoints() determines the number of elements in the current selection of a dataspace.
- `document\hdf5\H5Sget_select_type` — H5Sget_select_type() retrieves the type of dataspace selection currently defined for the dataspace space_id.
- `document\hdf5\H5Sget_simple_extent_dims` — H5Sget_simple_extent_dims() returns the size and maximum sizes of each dimension of a dataspace space_id through the dims and maxdims parameters.
- `document\hdf5\H5Sget_simple_extent_ndims` — H5Sget_simple_extent_ndims() determines the dimensionality (or rank) of a dataspace.
- `document\hdf5\H5Sget_simple_extent_npoints` — H5Sget_simple_extent_npoints() determines the number of elements in a dataspace space_id.
- `document\hdf5\H5Sget_simple_extent_type` — H5Sget_simple_extent_type() determines the current class of a dataspace space_id.
- `document\hdf5\H5Sis_regular_hyperslab` — H5Sis_regular_hyperslab() takes the dataspace identifier, spaceid, and queries the type of the hyperslab selection.
- `document\hdf5\H5Sis_simple` — H5Sis_simple() determines whether or not a dataspace is a simple dataspace.
- `document\hdf5\H5Smodify_select` — H5Smodify_select() refines an existing hyperslab selection space1_id with an operation op, using a second hyperslab space2_id.
- `document\hdf5\H5Soffset_simple` — H5Soffset_simple() sets the offset of a simple dataspace space_id.
- `document\hdf5\H5Ssel_iter_close` — H5Ssel_iter_close() closes a dataspace selection iterator specified by sel_iter_id, releasing its state.
- `document\hdf5\H5Ssel_iter_create` — H5Ssel_iter_create() creates a selection iterator and initializes it to start at the first element selected in the dataspace.
- `document\hdf5\H5Ssel_iter_get_seq_list` — H5Ssel_iter_get_seq_list() retrieves a list of offset / length pairs (a list of "sequences") matching the selected elements for an iterator sel_iter_id, according to the iteration order for the iterator.
- `document\hdf5\H5Ssel_iter_reset` — H5Ssel_iter_reset() resets a dataspace selection iterator back to an initial state so that the iterator may be used for iteration once again.
- `document\hdf5\H5Sselect_adjust` — H5Sselect_adjust() shifts a dataspace selection by a specified logical offset within the dataspace extent.
- `document\hdf5\H5Sselect_all` — H5Sselect_all() selects the entire extent of the dataspace dspace_id.
- `document\hdf5\H5Sselect_copy` — H5Sselect_copy() copies all selection information (including offset) from the source dataspace src_id to the destination dataspace dst_id.
- `document\hdf5\H5Sselect_elements` — H5Sselect_elements() selects array elements to be included in the selection for the space_id dataspace.
- `document\hdf5\H5Sselect_hyperslab` — H5Sselect_hyperslab() selects a hyperslab region to add to the current selected region for the dataspace specified by space_id.
- `document\hdf5\H5Sselect_intersect_block` — H5Sselect_intersect_block() checks to see if the current selection space_id in the dataspace intersects with the block specified by start and end.
- `document\hdf5\H5Sselect_none` — H5Sselect_none() resets the selection region for the dataspace space_id to include no elements.
- `document\hdf5\H5Sselect_project_intersection` — H5Sselect_project_intersection() computes the intersection between two dataspace selections and projects that intersection into a third selection.This can be useful for VOL developers to implement chunked or virtual datasets.
- `document\hdf5\H5Sselect_shape_same` — H5Sselect_shape_same() checks to see if the current selection in the dataspaces are the same dimensionality and shape.
- `document\hdf5\H5Sselect_valid` — H5Sselect_valid() verifies that the selection for the dataspace space_id is within the extent of the dataspace if the current offset for the dataspace is used.
- `document\hdf5\H5Sset_extent_none` — H5Sset_extent_none() resets the type of a dataspace to #H5S_NULL with no extent information stored for the dataspace.
- `document\hdf5\H5Sset_extent_simple` — H5Sset_extent_simple() sets or resets the size of an existing dataspace.
- `document\hdf5\H5set_free_list_limits` — H5set_free_list_limits() sets size limits on all types of free lists.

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

[LMX example](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx#L44) · [LMX test](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx#L61)

<a id="purpose-attributes"></a>
## Attributes

An attribute attaches a small typed value to an HDF5 object. Open it by name or index for reading or writing, then close the returned identifier.

- `document\hdf5\H5Aclose` — H5Aclose() terminates access to the attribute through attr_id and releases the identifier.
- `document\hdf5\H5Aclose_async`
- `document\hdf5\H5Acreate1`
- `document\hdf5\H5Acreate2` — H5Acreate2() creates an attribute, attr_name, which is attached to the object specified by the identifier loc_id.
- `document\hdf5\H5Acreate_async`
- `document\hdf5\H5Acreate_by_name` — H5Acreate_by_name() creates an attribute, attr_name, which is attached to the object specified by loc_id and obj_name.
- `document\hdf5\H5Acreate_by_name_async`
- `document\hdf5\H5Adelete` — H5Adelete() removes the attribute specified by its name, attr_name, from a file, dataset, group, or named datatype.
- `document\hdf5\H5Adelete_by_idx` — H5Adelete_by_idx() removes an attribute specified by its location in an index, from an object.
- `document\hdf5\H5Adelete_by_name` — H5Adelete_by_name() removes the attribute attr_name from an object specified by location and name, loc_id and obj_name, respectively.
- `document\hdf5\H5Aexists` — H5Aexists() determines whether the attribute attr_name exists on the object specified by obj_id.
- `document\hdf5\H5Aexists_async`
- `document\hdf5\H5Aexists_by_name` — H5Aexists_by_name() determines whether the attribute attr_name exists on an object.
- `document\hdf5\H5Aexists_by_name_async`
- `document\hdf5\H5Aget_create_plist` — H5Aget_create_plist() returns an identifier for the attribute creation property list associated with the attribute specified by attr_id.
- `document\hdf5\H5Aget_info` — H5Aget_info() retrieves attribute information, locating the attribute with an attribute identifier, attr_id.
- `document\hdf5\H5Aget_info_by_idx` — H5Aget_info_by_idx() retrieves information for an attribute that is attached to an object, which is specified by its location and name, loc_id and obj_name, respectively.
- `document\hdf5\H5Aget_info_by_name` — H5Aget_info_by_name() retrieves information for an attribute, attr_name, that is attached to an object specified by its location and name, loc_id and obj_name, respectively.
- `document\hdf5\H5Aget_name` — H5Aget_name() retrieves the name of an attribute specified by the identifier, attr_id.
- `document\hdf5\H5Aget_name_by_idx` — H5Aget_name_by_idx() retrieves the name of an attribute that is attached to an object, which is specified by its location and name, loc_id and obj_name, respectively.
- `document\hdf5\H5Aget_num_attrs` — H5Aget_num_attrs() returns the number of attributes attached to the object specified by its identifier, loc_id.
- `document\hdf5\H5Aget_space` — H5Aget_space() retrieves a copy of the dataspace for an attribute.
- `document\hdf5\H5Aget_storage_size` — H5Aget_storage_size() returns the amount of storage that is required for the specified attribute, attr_id.
- `document\hdf5\H5Aget_type` — H5Aget_type() retrieves a copy of the attribute's datatype.
- `document\hdf5\H5Aiterate1`
- `document\hdf5\H5Aiterate2`
- `document\hdf5\H5Aiterate_by_name`
- `document\hdf5\H5Aopen` — H5Aopen() opens an existing attribute, attr_name, that is attached to the object specified by an object identifier, obj_id.
- `document\hdf5\H5Aopen_async`
- `document\hdf5\H5Aopen_by_idx` — H5Aopen_by_idx() opens an existing attribute that is attached to an object specified by location and name, loc_id and obj_name, respectively.
- `document\hdf5\H5Aopen_by_idx_async`
- `document\hdf5\H5Aopen_by_name` — H5Aopen_by_name() opens an existing attribute, attr_name, that is attached to an object specified by location and name, loc_id and obj_name, respectively.
- `document\hdf5\H5Aopen_by_name_async`
- `document\hdf5\H5Aopen_idx` — H5Aopen_idx() opens an attribute that is attached to the object specified with loc_id.
- `document\hdf5\H5Aopen_name` — H5Aopen_name() opens an attribute specified by its name, name, which is attached to the object specified with loc_id.
- `document\hdf5\H5Aread` — H5Aread() reads an attribute, specified with attr_id.
- `document\hdf5\H5Aread_async`
- `document\hdf5\H5Arename` — H5Arename() changes the name of the attribute located at loc_id.
- `document\hdf5\H5Arename_async`
- `document\hdf5\H5Arename_by_name` — H5Arename_by_name() changes the name of attribute that is attached to the object specified by loc_id and obj_name.
- `document\hdf5\H5Arename_by_name_async`
- `document\hdf5\H5Awrite` — H5Awrite() writes an attribute, specified with attr_id.
- `document\hdf5\H5Awrite_async`
- `document\hdf5\H5allocate_memory` — H5allocate_memory() allocates a memory buffer of size bytes that will later be freed internally by the HDF5 library.
- `document\hdf5\H5atclose` — H5atclose() registers a callback that the HDF5 library will invoke when closing.

<a id="purpose-plugins"></a>
## Filter and extension loading

Plugins extend HDF5 filters and other facilities. The path list controls search order, while loading flags select allowed plugin categories.

- `document\hdf5\H5PLappend` — H5PLappend() inserts a plugin path at the end of the plugin search path list.
- `document\hdf5\H5PLget` — H5PLget() queries the plugin path at a specified index.
- `document\hdf5\H5PLget_loading_state` — H5PLget_loading_state() retrieves the bitmask that controls whether a certain type of plugin (e.g.: filters, VOL drivers) will be loaded by the HDF5 library.
- `document\hdf5\H5PLget_plugin_info`
- `document\hdf5\H5PLget_plugin_type`
- `document\hdf5\H5PLinsert` — H5PLinsert() inserts a plugin path at the specified index in the plugin search path list, moving other paths after index.
- `document\hdf5\H5PLprepend` — Insert a plugin search path at the beginning of the search path list.
- `document\hdf5\H5PLremove` — H5PLremove() removes a plugin path at the specified index and compacts the plugin search path list.
- `document\hdf5\H5PLreplace` — H5PLreplace() replaces a plugin path at the specified index in the plugin search path list.
- `document\hdf5\H5PLset_loading_state` — H5PLset_loading_state() uses one argument to enable or disable individual plugin types.
- `document\hdf5\H5PLsize` — H5PLsize() retrieves the number of paths stored in the plugin search path list.
- `document\hdf5\H5Zfilter_avail` — H5Zfilter_avail() determines whether the filter specified in id is available to the application.
- `document\hdf5\H5Zget_filter_info` — H5Zget_filter_info() retrieves information about a filter.
- `document\hdf5\H5Zregister`
- `document\hdf5\H5Zunregister` — H5Zunregister() unregisters the filter specified in id.

<a id="purpose-identifiers"></a>
## Identifiers and resource management

An identifier denotes an open object and its category. Reference counts control lifetime; general library helpers also configure memory and inspect build information.

- `document\hdf5\H5Iclear_type` — H5Iclear_type() deletes all identifiers of the type identified by the argument type.
- `document\hdf5\H5Idec_ref` — H5Idec_ref() decrements the reference count of the object identified by id.
- `document\hdf5\H5Idec_type_ref` — H5Idec_type_ref() decrements the reference count on an identifier type.
- `document\hdf5\H5Idestroy_type` — Removes an identifier type and all identifiers within that type
- `document\hdf5\H5Iget_file_id` — H5Iget_file_id() returns the identifier of the file associated with the object referenced by id.
- `document\hdf5\H5Iget_name` — H5Iget_name() retrieves a name for the object identified by id.
- `document\hdf5\H5Iget_ref` — H5Iget_ref() retrieves the reference count of the object identified by id.
- `document\hdf5\H5Iget_type` — H5Iget_type() retrieves the type of the object identified by id.
- `document\hdf5\H5Iget_type_ref` — H5Iget_type_ref() retrieves the reference count on an ID type.
- `document\hdf5\H5Iinc_ref` — H5Iinc_ref() increments the reference count of the object identified by id.
- `document\hdf5\H5Iinc_type_ref` — H5Iinc_type_ref() increments the reference count on an ID type.
- `document\hdf5\H5Iis_valid` — H5Iis_valid() determines whether the identifier id is valid.
- `document\hdf5\H5Iiterate` — H5Iiterate() calls the callback function op for each member of the identifier type type.
- `document\hdf5\H5Inmembers` — H5Inmembers() returns the number of identifiers of the identifier type specified in type.
- `document\hdf5\H5Iobject_verify` — H5Iobject_verify() returns a pointer to the memory referenced by id after verifying that id is of type type.
- `document\hdf5\H5Iregister` — H5Iregister() creates and returns a new ID for an object.
- `document\hdf5\H5Iregister_future` — H5Iregister_future() creates and returns a new ID for a "future" object.
- `document\hdf5\H5Iregister_type1` — H5Iregister_type1() allocates space for a new ID type and returns an identifier for it.
- `document\hdf5\H5Iregister_type2` — H5Iregister_type2() allocates space for a new ID type and returns an identifier for it.
- `document\hdf5\H5Iremove_verify` — H5Iremove_verify() first ensures that id belongs to type.
- `document\hdf5\H5Isearch` — H5Isearch() searches through a given ID type to find an object that satisfies the criteria defined by func.
- `document\hdf5\H5Itype_exists` — H5Itype_exists() determines whether the given identifier type, type, is registered with the library.
- `document\hdf5\H5Mclose` — H5Mclose() closes access to a map object specified by map_id and releases resources used by it.
- `document\hdf5\H5Mclose_async`
- `document\hdf5\H5Mcreate` — H5Mcreate() creates a new map object for storing key-value pairs.
- `document\hdf5\H5Mcreate_anon` — H5Mcreate_anon() creates a new map object for storing key-value pairs.
- `document\hdf5\H5Mcreate_async`
- `document\hdf5\H5Mdelete` — H5Mdelete() deletes a key-value pair from the map object specified by map_id. key_mem_type_id specifies the datatype for the provided key buffer key, and if different from that used to create the map object, the key will be internally converted to the datatype for the map object.
- `document\hdf5\H5Mexists` — H5Mexists() checks if the provided key is stored in the map object specified by map_id.
- `document\hdf5\H5Mget` — H5Mget() retrieves from a map object specified by map_id, the value associated with the provided key key. key_mem_type_id and val_mem_type_id specify the datatypes for the provided key and value buffers.
- `document\hdf5\H5Mget_access_plist` — H5Mget_access_plist() returns an identifier for a copy of the access property list for a map object specified by map_id.
- `document\hdf5\H5Mget_async`
- `document\hdf5\H5Mget_count` — H5Mget_count() retrieves the number of key-value pairs stored in a map specified by map_id.
- `document\hdf5\H5Mget_create_plist` — H5Mget_create_plist() returns an identifier for a copy of the creation property list for a map object specified by map_id.
- `document\hdf5\H5Mget_key_type` — H5Mget_key_type() retrieves key datatype as stored in the file for a map object specified by map_id and returns identifier for the datatype.
- `document\hdf5\H5Mget_val_type` — H5Mget_val_type() retrieves value datatype as stored in the file for a map object specified by map_id and returns identifier for the datatype .
- `document\hdf5\H5Miterate` — H5Miterate() iterates over all key-value pairs stored in the map object specified by map_id, making the callback specified by op for each.
- `document\hdf5\H5Miterate_by_name` — H5Miterate_by_name() iterates over all key-value pairs stored in the map object specified by map_id, making the callback specified by op for each.
- `document\hdf5\H5Mopen` — H5Mopen() finds a map object specified by name under the location specified by loc_id.
- `document\hdf5\H5Mopen_async`
- `document\hdf5\H5Mput` — H5Mput() adds a key-value pair to a map object specified by map_id, or updates the value for the specified key if one was set previously.
- `document\hdf5\H5Mput_async`
- `document\hdf5\H5check_version` — H5check_version() verifies that the version of the HDF5 library with which an application was compiled, as indicated by the passed parameters, matches the version of the HDF5 library against which the application is currently linked.
- `document\hdf5\H5close` — H5close() flushes all data to disk, closes all open HDF5 objects, and cleans up all memory used by the HDF5 library.
- `document\hdf5\H5is_library_terminating` — H5is_library_terminating() queries whether the HDF5 library is in the process of shutting down.
- `document\hdf5\H5is_library_threadsafe` — Determines whether the HDF5 library was built with the thread-safety feature enabled

<a id="purpose-errors"></a>
## Diagnostics and asynchronous events

An error stack retains details of failed operations. An event set collects asynchronous actions and supports waiting, cancellation and error inspection.

- `document\hdf5\H5EScancel` — H5EScancel() attempts to cancel operations in an event set specified by es_id.
- `document\hdf5\H5ESclose` — H5ESclose() terminates access to an event set specified by es_id.
- `document\hdf5\H5EScreate` — H5EScreate() creates a new event set and returns a corresponding event set identifier.
- `document\hdf5\H5ESfree_err_info` — Convenience routine to free an array of H5ES_err_info_t structs
- `document\hdf5\H5ESget_count` — H5ESget_count() retrieves number of events in an event set specified by es_id.
- `document\hdf5\H5ESget_err_count` — H5ESget_err_count() retrieves the number of failed operations in an event set specified by es_id.
- `document\hdf5\H5ESget_err_info` — H5ESget_err_info() retrieves information about failed operations in an event set specified by es_id.
- `document\hdf5\H5ESget_err_status` — H5ESget_err_status() checks if event set specified by es_id has failed operations.
- `document\hdf5\H5ESget_op_counter` — H5ESget_op_counter() retrieves the current accumulative count of event set operations since the event set creation of es_id.
- `document\hdf5\H5ESget_requests`
- `document\hdf5\H5ESinsert_request`
- `document\hdf5\H5ESregister_complete_func` — Registers a callback to invoke when an operation completes within an event set
- `document\hdf5\H5ESregister_insert_func` — Registers a callback to invoke when a new operation is inserted into an event set
- `document\hdf5\H5ESwait` — H5ESwait() waits for operations in an event set es_id to wait with timeout.
- `document\hdf5\H5Eappend_stack` — H5Eappend_stack() appends the messages from error stack src_stack_id to the error stack dst_stack_id.
- `document\hdf5\H5Eauto_is_v2` — H5Eauto_is_v2() determines whether the error auto reporting function for an error stack conforms to the #H5E_auto2_t typedef or the #H5E_auto1_t typedef.
- `document\hdf5\H5Eclear1`
- `document\hdf5\H5Eclear2` — H5Eclear2() clears the error stack specified by err_stack, or, if err_stack is set to #H5E_DEFAULT, the error stack for the current thread.
- `document\hdf5\H5Eclose_msg` — H5Eclose_msg() closes an error message identifier, which can be either a major or minor message.
- `document\hdf5\H5Eclose_stack` — H5Eclose_stack() closes the error stack handle stack_id and releases its resources. #H5E_DEFAULT cannot be closed.
- `document\hdf5\H5Ecreate_msg` — H5Ecreate_msg() adds an error message to an error class defined by client library or application program.
- `document\hdf5\H5Ecreate_stack` — H5Ecreate_stack() creates a new empty error stack and returns the new stack's identifier.
- `document\hdf5\H5Eget_auto1`
- `document\hdf5\H5Eget_auto2` — H5Eget_auto2() returns the settings for the automatic error stack traversal function, func, and its data, client_data, that are associated with the error stack specified by estack_id.
- `document\hdf5\H5Eget_class_name` — H5Eget_class_name() retrieves the name of the error class specified by the class identifier.
- `document\hdf5\H5Eget_current_stack` — H5Eget_current_stack() copies the current error stack and returns an error stack identifier for the new copy.
- `document\hdf5\H5Eget_major`
- `document\hdf5\H5Eget_minor`
- `document\hdf5\H5Eget_msg` — H5Eget_msg() retrieves the error message including its length and type.
- `document\hdf5\H5Eget_num` — H5Eget_num() retrieves the number of error records in the error stack specified by error_stack_id (including major, minor messages and description).
- `document\hdf5\H5Eis_paused` — H5Eis_paused() can be used within HDF5 VOL connectors and other dynamically loaded components to check if the HDF5 library, or other component has paused pushing error on the default error stack or an application stack.
- `document\hdf5\H5Epause_stack` — H5Epause_stack() pauses pushing errors on an error stack.
- `document\hdf5\H5Epop` — H5Epop() deletes the number of error records specified in count from the top of the error stack specified by err_stack (including major, minor messages and description).
- `document\hdf5\H5Eprint1`
- `document\hdf5\H5Eprint2` — H5Eprint2() prints the error stack specified by err_stack on the specified stream, stream.
- `document\hdf5\H5Epush1`
- `document\hdf5\H5Epush2`
- `document\hdf5\H5Eregister_class` — H5Eregister_class() registers a client library or application program to the HDF5 error API so that the client library or application program can report errors together with the HDF5 library.
- `document\hdf5\H5Eresume_stack` — H5Eresume_stack() resumes pushing errors on an error stack.
- `document\hdf5\H5Eset_auto1`
- `document\hdf5\H5Eset_auto2` — H5Eset_auto2() turns on or off automatic printing of errors for the error stack specified with estack_id.
- `document\hdf5\H5Eset_current_stack` — H5Eset_current_stack() replaces the content of the current error stack with a copy of the content of the error stack specified by err_stack_id, and it closes the error stack specified by err_stack_id.
- `document\hdf5\H5Eunregister_class` — H5Eunregister_class() removes the error class specified by class_id.
- `document\hdf5\H5Ewalk1`
- `document\hdf5\H5Ewalk2` — H5Ewalk2() walks the error stack specified by err_stack for the current thread and calls the function specified in func for each error along the way.

[All operator groups](../operators.en.md)
