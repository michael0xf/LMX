# Groups, links and objects

Groups, links and objects — the HDF5 library.

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)

Group: `document\hdf5`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| HDF5 | [Help](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3) | Reading and writing hierarchical datasets, multidimensional arrays and metadata. |

<a id="purpose-groups-links"></a>
## Groups, links and objects

Groups form a hierarchy of names. A link connects a name to an object or external target; object methods inspect the underlying target independently of its particular path.

### Creating and traversing groups

- `document\hdf5\H5Gclose` — H5Gclose() releases resources used by a group that was opened by H5Gcreate() or H5Gopen().
- `document\hdf5\H5Gclose_async`
- `document\hdf5\H5Gcreate1`
- `document\hdf5\H5Gcreate2` — H5Gcreate2() creates a new group in a file.
- `document\hdf5\H5Gcreate_anon`
- `document\hdf5\H5Gcreate_async`
- `document\hdf5\H5Gflush` — H5Gflush() causes all buffers associated with a group to be immediately flushed to the disk without removing the data from the cache.
- `document\hdf5\H5Gget_comment`
- `document\hdf5\H5Gget_create_plist` — H5Gget_create_plist() returns an identifier for the group creation property list associated with the group specified by group_id.
- `document\hdf5\H5Gget_info` — H5Gget_info() retrieves information about the group at location specified by loc_id.
- `document\hdf5\H5Gget_info_async`
- `document\hdf5\H5Gget_info_by_idx` — H5Gget_info_by_idx() retrieves the same information about a group as retrieved by the function H5Gget_info(), but the means of identifying the group differs; the group is identified by position in an index rather than by name.
- `document\hdf5\H5Gget_info_by_idx_async`
- `document\hdf5\H5Gget_info_by_name` — H5Gget_info_by_name() retrieves information about the group name at location specified by loc_id.
- `document\hdf5\H5Gget_info_by_name_async`
- `document\hdf5\H5Gget_linkval`
- `document\hdf5\H5Gget_num_objs`
- `document\hdf5\H5Gget_objinfo`
- `document\hdf5\H5Gget_objname_by_idx`
- `document\hdf5\H5Gget_objtype_by_idx`
- `document\hdf5\H5Giterate`
- `document\hdf5\H5Glink`
- `document\hdf5\H5Glink2`
- `document\hdf5\H5Gmove`
- `document\hdf5\H5Gmove2`
- `document\hdf5\H5Gopen1`
- `document\hdf5\H5Gopen2` — H5Gopen2() opens an existing group, name, at the location specified by loc_id.
- `document\hdf5\H5Gopen_async`
- `document\hdf5\H5Grefresh` — H5Grefresh() causes all buffers associated with a group to be cleared and immediately re-loaded with updated contents from disk.
- `document\hdf5\H5Gset_comment`
- `document\hdf5\H5Gunlink`
- `document\hdf5\H5garbage_collect` — H5garbage_collect() walks through all garbage collection routines of the library, freeing any unused memory.
- `document\hdf5\H5get_free_list_sizes` — H5get_free_list_sizes() obtains the current size of the different kinds of free lists that the library uses to manage memory.
- `document\hdf5\H5get_libversion` — H5get_libversion() retrieves the major, minor, and release numbers of the version of the HDF5 library which is linked to the application.

### Names and links

- `document\hdf5\H5LDget_dset_dims` — H5LDget_dset_dims() retrieves the current dimension sizes for the dataset did through the parameter cur_dims.
- `document\hdf5\H5LDget_dset_elmts` — Retrieves selected data from the dataset
- `document\hdf5\H5LDget_dset_type_size` — H5LDget_dset_type_size() allows the user to find out the datatype size for the dataset associated with did.
- `document\hdf5\H5Lcopy` — H5Lcopy() copies the link specified by src_name from the location specified by src_loc_id to the location specified by dst_loc_id.
- `document\hdf5\H5Lcreate_external` — H5Lcreate_external() creates a new external link.
- `document\hdf5\H5Lcreate_hard` — H5Lcreate_hard() creates a new hard link to a pre-existing object in an HDF5 file.
- `document\hdf5\H5Lcreate_hard_async`
- `document\hdf5\H5Lcreate_soft` — H5Lcreate_soft() creates a new soft link to an object in an HDF5 file.
- `document\hdf5\H5Lcreate_soft_async`
- `document\hdf5\H5Lcreate_ud` — H5Lcreate_ud() creates a link of user-defined type link_type named link_name at the location specified in link_loc_id with user-specified data udata.
- `document\hdf5\H5Ldelete` — H5Ldelete() removes the link specified by name from the location loc_id.
- `document\hdf5\H5Ldelete_async`
- `document\hdf5\H5Ldelete_by_idx` — H5Ldelete_by_idx() removes the \Emph{n}-th link in a group according to the specified order, order, in the specified index, index.
- `document\hdf5\H5Ldelete_by_idx_async`
- `document\hdf5\H5Lexists` — H5Lexists() allows an application to determine whether the link name exists in the location specified by loc_id.
- `document\hdf5\H5Lexists_async`
- `document\hdf5\H5Lget_info1`
- `document\hdf5\H5Lget_info2` — H5Lget_info2() returns information about the specified link through the linfo argument.
- `document\hdf5\H5Lget_info_by_idx1`
- `document\hdf5\H5Lget_info_by_idx2` — H5Lget_info_by_idx2() returns the metadata for a link in a group according to a specified field or index and a specified order.
- `document\hdf5\H5Lget_name_by_idx` — H5Lget_name_by_idx() retrieves the name of the \Emph{n}-th link in a group, according to the specified order, order, within a specified field or index, idx_type.
- `document\hdf5\H5Lget_val` — H5Lget_val() returns the value of link name.
- `document\hdf5\H5Lget_val_by_idx` — H5Lget_val_by_idx() retrieves the value of the \Emph{n}-th link in a group, according to the specified order, order, within an index, index.
- `document\hdf5\H5Lis_registered` — H5Lis_registered() tests whether a user-defined link class is currently registered, either by the HDF5 library or by the user through the use of H5Lregister().
- `document\hdf5\H5Literate1`
- `document\hdf5\H5Literate2` — H5Literate2() iterates through the links in a file or group, group_id, in the order of the specified index, idx_type, using a user-defined callback routine op.
- `document\hdf5\H5Literate_async`
- `document\hdf5\H5Literate_by_name1`
- `document\hdf5\H5Literate_by_name2` — H5Literate_by_name2() iterates through the links in a group specified by loc_id and group_name, in the order of the specified index, idx_type, using a user-defined callback routine op.
- `document\hdf5\H5Lmove` — H5Lmove() moves a link within an HDF5 file.
- `document\hdf5\H5Lregister`
- `document\hdf5\H5Lunpack_elink_val` — H5Lunpack_elink_val() decodes the external link information returned by H5Lget_val() in the ext_linkval buffer.
- `document\hdf5\H5Lunregister` — H5Lunregister() unregisters a class of user-defined links, preventing them from being traversed, queried, moved, etc.
- `document\hdf5\H5Lvisit1`
- `document\hdf5\H5Lvisit2`
- `document\hdf5\H5Lvisit_by_name1`
- `document\hdf5\H5Lvisit_by_name2`

### Object information and operations

- `document\hdf5\H5Oare_mdc_flushes_disabled` — H5Oare_mdc_flushes_disabled() determines if an HDF5 object (dataset, group, committed datatype) has had flushes of metadata entries disabled.
- `document\hdf5\H5Oclose` — H5Oclose() closes the group, dataset, or named datatype specified by object_id.
- `document\hdf5\H5Oclose_async`
- `document\hdf5\H5Ocopy` — H5Ocopy() copies the group, dataset or committed datatype specified by src_name from the file or group specified by src_loc_id to the destination location dst_loc_id.
- `document\hdf5\H5Ocopy_async`
- `document\hdf5\H5Odecr_refcount` — H5Odecr_refcount() decrements the hard link reference count for an object.
- `document\hdf5\H5Odisable_mdc_flushes` — H5Odisable_mdc_flushes(), H5Oenable_mdc_flushes() and associated flush functions can be used to control the flushing of entries from a file's metadata cache.
- `document\hdf5\H5Oenable_mdc_flushes` — H5Oenable_mdc_flushes(), H5Odisable_mdc_flushes() and associated flush functions can be used to control the flushing of entries from a file's metadata cache.
- `document\hdf5\H5Oexists_by_name` — H5Oexists_by_name() allows an application to determine whether the link name in the group or file specified with loc_id resolves to an HDF5 object to open or if the link dangles.
- `document\hdf5\H5Oflush` — H5Oflush() causes all buffers associated with an object to be immediately flushed to disk without removing the data from the cache.
- `document\hdf5\H5Oflush_async`
- `document\hdf5\H5Oget_comment` — H5Oget_comment() retrieves the comment for the specified object in the buffer comment.
- `document\hdf5\H5Oget_comment_by_name` — H5Oget_comment_by_name() retrieves the comment for an object in the buffer comment.
- `document\hdf5\H5Oget_info1`
- `document\hdf5\H5Oget_info2`
- `document\hdf5\H5Oget_info3` — H5Oget_info3() specifies an object by its identifier, loc_id , and retrieves the metadata describing that object in oinfo.
- `document\hdf5\H5Oget_info_by_idx1`
- `document\hdf5\H5Oget_info_by_idx2`
- `document\hdf5\H5Oget_info_by_idx3` — H5Oget_info_by_idx3() retrieves the metadata describing an object in the struct oinfo, as specified by the location, loc_id, group name, group_name, the index by which objects in that group are tracked, idx_type, the order by which the index is to be traversed, order, and an object's position n within that index.
- `document\hdf5\H5Oget_info_by_name1`
- `document\hdf5\H5Oget_info_by_name2`
- `document\hdf5\H5Oget_info_by_name3` — H5Oget_info_by_name3() specifies an object's location and name, loc_id and name, respectively, and retrieves the metadata describing that object in oinfo, an H5O_info2_t struct.
- `document\hdf5\H5Oget_info_by_name_async`
- `document\hdf5\H5Oget_native_info` — H5Oget_native_info() retrieves the native file format information for an object specified by loc_id.
- `document\hdf5\H5Oget_native_info_by_idx` — H5Oget_native_info_by_idx() retrieves the native file format information for an object specified by loc_id, group name, group_name, the index by which objects in the group are tracked, idx_type, the order by which the index is to be traversed, order , and an object's position n within that index.
- `document\hdf5\H5Oget_native_info_by_name` — H5Oget_native_info_by_name() retrieves the native file format information for an object specified by loc_id and the name name.
- `document\hdf5\H5Oincr_refcount` — H5Oincr_refcount() increments the hard link reference count for an object.
- `document\hdf5\H5Olink` — H5Olink() creates a new hard link to an object in an HDF5 file. new_loc_id and new_link_name specify the location and name of the new link, while object_id identifies the object that the link points to.
- `document\hdf5\H5Oopen` — H5Oopen() opens a group, dataset, or committed (named) datatype specified by a location, loc_id, and a path name, name, in an HDF5 file.
- `document\hdf5\H5Oopen_async`
- `document\hdf5\H5Oopen_by_addr`
- `document\hdf5\H5Oopen_by_idx` — H5Oopen_by_idx() opens the nth object in the group specified by loc_id and group_name.
- `document\hdf5\H5Oopen_by_idx_async`
- `document\hdf5\H5Oopen_by_token` — H5Oopen_by_token() opens an object specified by the object identifier, loc_id and object token, token.
- `document\hdf5\H5Orefresh` — H5Orefresh() causes all buffers associated with an object to be cleared and immediately re-loaded with updated contents from disk.
- `document\hdf5\H5Orefresh_async`
- `document\hdf5\H5Oset_comment` — H5Oset_comment() sets the comment for the specified object to the contents of comment.
- `document\hdf5\H5Oset_comment_by_name` — H5Oset_comment_by_name() sets the comment for the specified object to the contents of comment.
- `document\hdf5\H5Otoken_cmp` — H5Otoken_cmp() compares two VOL connector object tokens, token1 and token2 for the file or group identifier specified by loc_id.
- `document\hdf5\H5Otoken_from_str` — H5Otoken_from_str() deserializes a string, token_str, into a connector object token, token, for the object specified by the location identifier, loc_id.
- `document\hdf5\H5Otoken_to_str` — H5Otoken_to_str() serializes a connector's object token specified by token and the location identifier for the object, loc_id, into a string, token_str.
- `document\hdf5\H5Ovisit1`
- `document\hdf5\H5Ovisit2`
- `document\hdf5\H5Ovisit3`
- `document\hdf5\H5Ovisit_by_name1`
- `document\hdf5\H5Ovisit_by_name2`
- `document\hdf5\H5Ovisit_by_name3`
- `document\hdf5\H5open` — H5open() initializes the HDF5 library.

### Convenience attribute operations

- `document\hdf5\H5LTfind_attribute` — H5LTfind_attribute() determines whether an attribute named name exists attached to the object specified by loc_id.
- `document\hdf5\H5LTget_attribute` — H5LTget_attribute() reads an attribute named attr_name with the memory type mem_type_id.
- `document\hdf5\H5LTget_attribute_char` — H5LTget_attribute_char() reads an attribute named attr_name that is attached to the object specified by the name obj_name.
- `document\hdf5\H5LTget_attribute_double` — H5LTget_attribute_double() reads an attribute named attr_name that is attached to the object specified by the name obj_name.
- `document\hdf5\H5LTget_attribute_float` — H5LTget_attribute_float() reads an attribute named attr_name that is attached to the object specified by the name obj_name.
- `document\hdf5\H5LTget_attribute_info` — H5LTget_attribute_info() gets information about an attribute named attr_name attached to the object specified by the name obj_name.
- `document\hdf5\H5LTget_attribute_int` — H5LTget_attribute_int() reads an attribute named attr_name that is attached to the object specified by the name obj_name.
- `document\hdf5\H5LTget_attribute_long` — H5LTget_attribute_long() reads an attribute named attr_name that is attached to the object specified by the name obj_name.
- `document\hdf5\H5LTget_attribute_long_long` — H5LTget_attribute_long_long() reads the attribute specified by loc_id and obj_name.
- `document\hdf5\H5LTget_attribute_ndims` — H5LTget_attribute_ndims() gets the dimensionality of an attribute named attr_name that is attached to the object specified by the name obj_name.
- `document\hdf5\H5LTget_attribute_short` — H5LTget_attribute_short() reads an attribute named attr_name that is attached to the object specified by the name obj_name.
- `document\hdf5\H5LTget_attribute_string` — H5LTget_attribute_string() reads an attribute named attr_name that is attached to the object specified by the name obj_name.
- `document\hdf5\H5LTget_attribute_uchar` — H5LTget_attribute_uchar() reads an attribute named attr_name that is attached to the object specified by the name obj_name.
- `document\hdf5\H5LTget_attribute_uint` — H5LTget_attribute_uint() reads an attribute named attr_name that is attached to the object specified by the name obj_name.
- `document\hdf5\H5LTget_attribute_ullong` — H5LTget_attribute_ullong() reads an attribute named attr_name that is attached to the object specified by the name obj_name.
- `document\hdf5\H5LTget_attribute_ulong` — H5LTget_attribute_ulong() reads an attribute named attr_name that is attached to the object specified by the name obj_name.
- `document\hdf5\H5LTget_attribute_ushort` — H5LTget_attribute_ushort() reads an attribute named attr_name that is attached to the object specified by the name obj_name.
- `document\hdf5\H5LTset_attribute_char` — H5LTset_attribute_char() creates and writes a numerical attribute named attr_name and attaches it to the object specified by the name obj_name.
- `document\hdf5\H5LTset_attribute_double` — H5LTset_attribute_double() creates and writes a numerical attribute named attr_name and attaches it to the object specified by the name obj_name.
- `document\hdf5\H5LTset_attribute_float` — H5LTset_attribute_float() creates and writes a numerical floating point attribute named attr_name and attaches it to the object specified by the name obj_name.
- `document\hdf5\H5LTset_attribute_int` — H5LTset_attribute_int() creates and writes a numerical integer attribute named attr_name and attaches it to the object specified by the name obj_name.
- `document\hdf5\H5LTset_attribute_long` — H5LTset_attribute_long() creates and writes a numerical attribute named attr_name and attaches it to the object specified by the name obj_name.
- `document\hdf5\H5LTset_attribute_long_long` — H5LTset_attribute_long_long() creates and writes a numerical attribute named attr_name and attaches it to the object specified by the name obj_name.
- `document\hdf5\H5LTset_attribute_short` — H5LTset_attribute_short() creates and writes a numerical attribute named attr_name and attaches it to the object specified by the name obj_name.
- `document\hdf5\H5LTset_attribute_string` — H5LTset_attribute_string() creates and writes a string attribute named attr_name and attaches it to the object specified by the name obj_name.
- `document\hdf5\H5LTset_attribute_uchar` — H5LTset_attribute_uchar() creates and writes a numerical attribute named attr_name and attaches it to the object specified by the name obj_name.
- `document\hdf5\H5LTset_attribute_uint` — H5LTset_attribute_uint() creates and writes a numerical integer attribute named attr_name and attaches it to the object specified by the name obj_name.
- `document\hdf5\H5LTset_attribute_ullong` — H5LTset_attribute_ullong() creates and writes a numerical attribute named attr_name and attaches it to the object specified by the name obj_name.
- `document\hdf5\H5LTset_attribute_ulong` — H5LTset_attribute_ulong() creates and writes a numerical attribute named attr_name and attaches it to the object specified by the name obj_name.
- `document\hdf5\H5LTset_attribute_ushort` — H5LTset_attribute_ushort() creates and writes a numerical attribute named attr_name and attaches it to the object specified by the name obj_name.

### Object and region references

- `document\hdf5\H5Rcopy` — H5Rcopy() creates a copy of an existing reference. src_ref_ptr points to the reference to copy, and dst_ref_ptr is the pointer to the destination reference.
- `document\hdf5\H5Rcreate`
- `document\hdf5\H5Rcreate_attr` — H5Rcreate_attr() creates the reference, ref_ptr, pointing to the attribute named attr_name and attached to the object named name located at loc_id.
- `document\hdf5\H5Rcreate_object` — H5Rcreate_object() creates a reference pointing to the object named name located at loc_id.
- `document\hdf5\H5Rcreate_region` — H5Rcreate_region() creates the reference, ref_ptr, pointing to the region represented by space_id within the object named name located at loc_id.
- `document\hdf5\H5Rdereference1`
- `document\hdf5\H5Rdereference2`
- `document\hdf5\H5Rdestroy`
- `document\hdf5\H5Requal` — H5Requal() determines whether two references point to the same object, region or attribute.
- `document\hdf5\H5Rget_attr_name` — H5Rget_attr_name() retrieves the attribute name for the attribute reference pointed to by ref_ptr.
- `document\hdf5\H5Rget_file_name` — H5Rget_file_name() retrieves the file name for the object, region or attribute reference pointed to by ref_ptr.
- `document\hdf5\H5Rget_name` — H5Rget_name() retrieves a name for the object identified by ref.\n loc_id is used to identify the file containing the reference.
- `document\hdf5\H5Rget_obj_name` — H5Rget_obj_name() retrieves the object name for the object, region or attribute reference pointed to by ref_ptr.
- `document\hdf5\H5Rget_obj_type1`
- `document\hdf5\H5Rget_obj_type2` — Retrieves the type of object that an object reference points to
- `document\hdf5\H5Rget_obj_type3` — Retrieves the type of object that an object reference points to
- `document\hdf5\H5Rget_region` — H5Rget_region() creates a copy of the dataspace of the dataset pointed to by a region reference, ref, and defines a selection matching the selection pointed to by ref within the dataspace copy.
- `document\hdf5\H5Rget_type` — Retrieves the type of a reference
- `document\hdf5\H5Ropen_attr` — Opens the HDF5 attribute referenced
- `document\hdf5\H5Ropen_attr_async`
- `document\hdf5\H5Ropen_object` — Opens the HDF5 object referenced
- `document\hdf5\H5Ropen_object_async`
- `document\hdf5\H5Ropen_region` — H5Ropen_region() creates a copy of the dataspace of the dataset pointed to by a region reference, ref_ptr, and defines a selection matching the selection pointed to by ref_ptr within the dataspace copy.
- `document\hdf5\H5Ropen_region_async`
- `document\hdf5\H5resize_memory` — H5resize_memory() takes a pointer to an existing buffer and resizes the buffer to match the value in size.

### Convenience data and type operations

- `document\hdf5\H5LTdtype_to_text` — Creates a text description of an HDF5 datatype.
- `document\hdf5\H5LTfind_dataset` — H5LTfind_dataset() determines whether a dataset named name exists in the group specified by loc_id.
- `document\hdf5\H5LTget_dataset_info` — H5LTget_dataset_info() retrieves information about a dataset named dset_name attached to the object loc_id.
- `document\hdf5\H5LTget_dataset_ndims` — H5LTget_dataset_ndims() gets the dimensionality of a dataset named dset_name exists attached to the object loc_id.
- `document\hdf5\H5LTmake_dataset` — H5LTmake_dataset() creates and writes a dataset named dset_name attached to the object specified by the identifier loc_id.
- `document\hdf5\H5LTmake_dataset_char` — H5LTmake_dataset_char() creates and writes a dataset named dset_name attached to the object specified by the identifier loc_id.
- `document\hdf5\H5LTmake_dataset_double` — H5LTmake_dataset_double() creates and writes a dataset named dset_name attached to the object specified by the identifier loc_id.
- `document\hdf5\H5LTmake_dataset_float` — H5LTmake_dataset_float() creates and writes a dataset named dset_name attached to the object specified by the identifier loc_id.
- `document\hdf5\H5LTmake_dataset_int` — H5LTmake_dataset_int() creates and writes a dataset named dset_name attached to the object specified by the identifier loc_id.
- `document\hdf5\H5LTmake_dataset_long` — H5LTmake_dataset_long() creates and writes a dataset named dset_name attached to the object specified by the identifier loc_id.
- `document\hdf5\H5LTmake_dataset_short` — H5LTmake_dataset_short() creates and writes a dataset named dset_name attached to the object specified by the identifier loc_id.
- `document\hdf5\H5LTmake_dataset_string` — H5LTmake_dataset_string() creates and writes a dataset named dset_name attached to the object specified by the identifier loc_id.
- `document\hdf5\H5LTopen_file_image` — H5LTopen_file_image() opens the HDF5 file image that is located in system memory at the address indicated by buf_ptr of size buf_size.
- `document\hdf5\H5LTpath_valid` — H5LTpath_valid() checks the validity of path relative to the identifier of an object, loc_id.
- `document\hdf5\H5LTread_dataset` — H5LTread_dataset() reads a dataset named dset_name attached to the object specified by the identifier loc_id.
- `document\hdf5\H5LTread_dataset_char` — H5LTread_dataset_char() reads a dataset named dset_name attached to the object specified by the identifier loc_id.
- `document\hdf5\H5LTread_dataset_double` — H5LTread_dataset_double() reads a dataset named dset_name attached to the object specified by the identifier loc_id.
- `document\hdf5\H5LTread_dataset_float` — H5LTread_dataset_float() reads a dataset named dset_name attached to the object specified by the identifier loc_id.
- `document\hdf5\H5LTread_dataset_int` — H5LTread_dataset_int() reads a dataset named dset_name attached to the object specified by the identifier loc_id.
- `document\hdf5\H5LTread_dataset_long` — H5LTread_dataset_long() reads a dataset named dset_name attached to the object specified by the identifier loc_id.
- `document\hdf5\H5LTread_dataset_short` — H5LTread_dataset_short() reads a dataset named dset_name attached to the object specified by the identifier loc_id.
- `document\hdf5\H5LTread_dataset_string` — H5LTread_dataset_string() reads a dataset named dset_name attached to the object specified by the identifier loc_id.
- `document\hdf5\H5LTtext_to_dtype` — Creates an HDF5 datatype given a text description.

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)
