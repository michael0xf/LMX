# Groups, links and objects

Groups, links and objects — the HDF5 library.

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\hdf5`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| HDF5 | [Help](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L50922) | Reading and writing hierarchical datasets, multidimensional arrays and metadata. |

<a id="purpose-groups-links"></a>
## Groups, links and objects

Groups form a hierarchy of names. A link connects a name to an object or external target; object methods inspect the underlying target independently of its particular path.

### Creating and traversing groups

| Arguments | Meaning and use |
| --- | --- |
| `loc_id`, `group_id` | An open HDF5 object ID. Loc_id supplies the object relative to which a name is resolved; other IDs directly select a file, dataset, attribute or group. |
| `name`, `group_name`, `src_name`, `dst_name`, `new_name` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `gapl_id`, `lapl_id`, `lcpl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `op_data` | An iteration/conversion callback and its user state. The callback receives current-object information according to its contract. |
| `ginfo`, `idx`, `idx_type`, `order`, `n`, `buf`, `size`, `bufsize` | Index kind, iteration order and position n select an object. An info structure or capacity-bounded buffer receives metadata/name; fields selects requested information. |

- [`document\hdf5\H5Gclose`](../../docs/core_catalog/bindings/document.lm2#L72872) — H5Gclose() releases resources used by a group that was opened by H5Gcreate() or H5Gopen().
- [`document\hdf5\H5Gclose_async`](../../docs/core_catalog/bindings/document.lm2#L72873)
- [`document\hdf5\H5Gcreate1`](../../docs/core_catalog/bindings/document.lm2#L72874)
- [`document\hdf5\H5Gcreate2`](../../docs/core_catalog/bindings/document.lm2#L72875) — H5Gcreate2() creates a new group in a file.
- [`document\hdf5\H5Gcreate_anon`](../../docs/core_catalog/bindings/document.lm2#L72876)
- [`document\hdf5\H5Gcreate_async`](../../docs/core_catalog/bindings/document.lm2#L72877)
- [`document\hdf5\H5Gflush`](../../docs/core_catalog/bindings/document.lm2#L72878) — H5Gflush() causes all buffers associated with a group to be immediately flushed to the disk without removing the data from the cache.
- [`document\hdf5\H5Gget_comment`](../../docs/core_catalog/bindings/document.lm2#L72879)
- [`document\hdf5\H5Gget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L72880) — H5Gget_create_plist() returns an identifier for the group creation property list associated with the group specified by group_id.
- [`document\hdf5\H5Gget_info`](../../docs/core_catalog/bindings/document.lm2#L72881) — H5Gget_info() retrieves information about the group at location specified by loc_id.
- [`document\hdf5\H5Gget_info_async`](../../docs/core_catalog/bindings/document.lm2#L72882)
- [`document\hdf5\H5Gget_info_by_idx`](../../docs/core_catalog/bindings/document.lm2#L72883) — H5Gget_info_by_idx() retrieves the same information about a group as retrieved by the function H5Gget_info(), but the means of identifying the group differs; the group is identified by position in an index rather than by name.
- [`document\hdf5\H5Gget_info_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L72884)
- [`document\hdf5\H5Gget_info_by_name`](../../docs/core_catalog/bindings/document.lm2#L72885) — H5Gget_info_by_name() retrieves information about the group name at location specified by loc_id.
- [`document\hdf5\H5Gget_info_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L72886)
- [`document\hdf5\H5Gget_linkval`](../../docs/core_catalog/bindings/document.lm2#L72887)
- [`document\hdf5\H5Gget_num_objs`](../../docs/core_catalog/bindings/document.lm2#L72888)
- [`document\hdf5\H5Gget_objinfo`](../../docs/core_catalog/bindings/document.lm2#L72889)
- [`document\hdf5\H5Gget_objname_by_idx`](../../docs/core_catalog/bindings/document.lm2#L72890)
- [`document\hdf5\H5Gget_objtype_by_idx`](../../docs/core_catalog/bindings/document.lm2#L72891)
- [`document\hdf5\H5Giterate`](../../docs/core_catalog/bindings/document.lm2#L72892)
- [`document\hdf5\H5Glink`](../../docs/core_catalog/bindings/document.lm2#L72893)
- [`document\hdf5\H5Glink2`](../../docs/core_catalog/bindings/document.lm2#L72894)
- [`document\hdf5\H5Gmove`](../../docs/core_catalog/bindings/document.lm2#L72895)
- [`document\hdf5\H5Gmove2`](../../docs/core_catalog/bindings/document.lm2#L72896)
- [`document\hdf5\H5Gopen1`](../../docs/core_catalog/bindings/document.lm2#L72897)
- [`document\hdf5\H5Gopen2`](../../docs/core_catalog/bindings/document.lm2#L72898) — H5Gopen2() opens an existing group, name, at the location specified by loc_id.
- [`document\hdf5\H5Gopen_async`](../../docs/core_catalog/bindings/document.lm2#L72899)
- [`document\hdf5\H5Grefresh`](../../docs/core_catalog/bindings/document.lm2#L72900) — H5Grefresh() causes all buffers associated with a group to be cleared and immediately re-loaded with updated contents from disk.
- [`document\hdf5\H5Gset_comment`](../../docs/core_catalog/bindings/document.lm2#L72901)
- [`document\hdf5\H5Gunlink`](../../docs/core_catalog/bindings/document.lm2#L72902)
- [`document\hdf5\H5garbage_collect`](../../docs/core_catalog/bindings/document.lm2#L73646) — H5garbage_collect() walks through all garbage collection routines of the library, freeing any unused memory.
- [`document\hdf5\H5get_free_list_sizes`](../../docs/core_catalog/bindings/document.lm2#L73647) — H5get_free_list_sizes() obtains the current size of the different kinds of free lists that the library uses to manage memory.
- [`document\hdf5\H5get_libversion`](../../docs/core_catalog/bindings/document.lm2#L73648) — H5get_libversion() retrieves the major, minor, and release numbers of the version of the HDF5 library which is linked to the application.

### Names and links

| Arguments | Meaning and use |
| --- | --- |
| `loc_id`, `did`, `group_id` | An open HDF5 object ID. Loc_id supplies the object relative to which a name is resolved; other IDs directly select a file, dataset, attribute or group. |
| `group_name`, `name`, `dst_name`, `src_name`, `obj_name`, `filename`, `new_name` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `lapl_id`, `lcpl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `op_data`, `udata` | An iteration/conversion callback and its user state. The callback receives current-object information according to its contract. |
| `idx_type`, `order`, `n`, `idx`, `linfo`, `buf`, `size`, `fields` | Index kind, iteration order and position n select an object. An info structure or capacity-bounded buffer receives metadata/name; fields selects requested information. |

- [`document\hdf5\H5LDget_dset_dims`](../../docs/core_catalog/bindings/document.lm2#L72925) — H5LDget_dset_dims() retrieves the current dimension sizes for the dataset did through the parameter cur_dims.
- [`document\hdf5\H5LDget_dset_elmts`](../../docs/core_catalog/bindings/document.lm2#L72926) — Retrieves selected data from the dataset
- [`document\hdf5\H5LDget_dset_type_size`](../../docs/core_catalog/bindings/document.lm2#L72927) — H5LDget_dset_type_size() allows the user to find out the datatype size for the dataset associated with did.
- [`document\hdf5\H5Lcopy`](../../docs/core_catalog/bindings/document.lm2#L72981) — H5Lcopy() copies the link specified by src_name from the location specified by src_loc_id to the location specified by dst_loc_id.
- [`document\hdf5\H5Lcreate_external`](../../docs/core_catalog/bindings/document.lm2#L72982) — H5Lcreate_external() creates a new external link.
- [`document\hdf5\H5Lcreate_hard`](../../docs/core_catalog/bindings/document.lm2#L72983) — H5Lcreate_hard() creates a new hard link to a pre-existing object in an HDF5 file.
- [`document\hdf5\H5Lcreate_hard_async`](../../docs/core_catalog/bindings/document.lm2#L72984)
- [`document\hdf5\H5Lcreate_soft`](../../docs/core_catalog/bindings/document.lm2#L72985) — H5Lcreate_soft() creates a new soft link to an object in an HDF5 file.
- [`document\hdf5\H5Lcreate_soft_async`](../../docs/core_catalog/bindings/document.lm2#L72986)
- [`document\hdf5\H5Lcreate_ud`](../../docs/core_catalog/bindings/document.lm2#L72987) — H5Lcreate_ud() creates a link of user-defined type link_type named link_name at the location specified in link_loc_id with user-specified data udata.
- [`document\hdf5\H5Ldelete`](../../docs/core_catalog/bindings/document.lm2#L72988) — H5Ldelete() removes the link specified by name from the location loc_id.
- [`document\hdf5\H5Ldelete_async`](../../docs/core_catalog/bindings/document.lm2#L72989)
- [`document\hdf5\H5Ldelete_by_idx`](../../docs/core_catalog/bindings/document.lm2#L72990) — H5Ldelete_by_idx() removes the \Emph{n}-th link in a group according to the specified order, order, in the specified index, index.
- [`document\hdf5\H5Ldelete_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L72991)
- [`document\hdf5\H5Lexists`](../../docs/core_catalog/bindings/document.lm2#L72992) — H5Lexists() allows an application to determine whether the link name exists in the location specified by loc_id.
- [`document\hdf5\H5Lexists_async`](../../docs/core_catalog/bindings/document.lm2#L72993)
- [`document\hdf5\H5Lget_info1`](../../docs/core_catalog/bindings/document.lm2#L72994)
- [`document\hdf5\H5Lget_info2`](../../docs/core_catalog/bindings/document.lm2#L72995) — H5Lget_info2() returns information about the specified link through the linfo argument.
- [`document\hdf5\H5Lget_info_by_idx1`](../../docs/core_catalog/bindings/document.lm2#L72996)
- [`document\hdf5\H5Lget_info_by_idx2`](../../docs/core_catalog/bindings/document.lm2#L72997) — H5Lget_info_by_idx2() returns the metadata for a link in a group according to a specified field or index and a specified order.
- [`document\hdf5\H5Lget_name_by_idx`](../../docs/core_catalog/bindings/document.lm2#L72998) — H5Lget_name_by_idx() retrieves the name of the \Emph{n}-th link in a group, according to the specified order, order, within a specified field or index, idx_type.
- [`document\hdf5\H5Lget_val`](../../docs/core_catalog/bindings/document.lm2#L72999) — H5Lget_val() returns the value of link name.
- [`document\hdf5\H5Lget_val_by_idx`](../../docs/core_catalog/bindings/document.lm2#L73000) — H5Lget_val_by_idx() retrieves the value of the \Emph{n}-th link in a group, according to the specified order, order, within an index, index.
- [`document\hdf5\H5Lis_registered`](../../docs/core_catalog/bindings/document.lm2#L73001) — H5Lis_registered() tests whether a user-defined link class is currently registered, either by the HDF5 library or by the user through the use of H5Lregister().
- [`document\hdf5\H5Literate1`](../../docs/core_catalog/bindings/document.lm2#L73002)
- [`document\hdf5\H5Literate2`](../../docs/core_catalog/bindings/document.lm2#L73003) — H5Literate2() iterates through the links in a file or group, group_id, in the order of the specified index, idx_type, using a user-defined callback routine op.
- [`document\hdf5\H5Literate_async`](../../docs/core_catalog/bindings/document.lm2#L73004)
- [`document\hdf5\H5Literate_by_name1`](../../docs/core_catalog/bindings/document.lm2#L73005)
- [`document\hdf5\H5Literate_by_name2`](../../docs/core_catalog/bindings/document.lm2#L73006) — H5Literate_by_name2() iterates through the links in a group specified by loc_id and group_name, in the order of the specified index, idx_type, using a user-defined callback routine op.
- [`document\hdf5\H5Lmove`](../../docs/core_catalog/bindings/document.lm2#L73007) — H5Lmove() moves a link within an HDF5 file.
- [`document\hdf5\H5Lregister`](../../docs/core_catalog/bindings/document.lm2#L73008)
- [`document\hdf5\H5Lunpack_elink_val`](../../docs/core_catalog/bindings/document.lm2#L73009) — H5Lunpack_elink_val() decodes the external link information returned by H5Lget_val() in the ext_linkval buffer.
- [`document\hdf5\H5Lunregister`](../../docs/core_catalog/bindings/document.lm2#L73010) — H5Lunregister() unregisters a class of user-defined links, preventing them from being traversed, queried, moved, etc.
- [`document\hdf5\H5Lvisit1`](../../docs/core_catalog/bindings/document.lm2#L73011)
- [`document\hdf5\H5Lvisit2`](../../docs/core_catalog/bindings/document.lm2#L73012)
- [`document\hdf5\H5Lvisit_by_name1`](../../docs/core_catalog/bindings/document.lm2#L73013)
- [`document\hdf5\H5Lvisit_by_name2`](../../docs/core_catalog/bindings/document.lm2#L73014)

### Object information and operations

| Arguments | Meaning and use |
| --- | --- |
| `loc_id`, `obj_id`, `object_id` | An open HDF5 object ID. Loc_id supplies the object relative to which a name is resolved; other IDs directly select a file, dataset, attribute or group. |
| `name`, `group_name`, `obj_name`, `src_name`, `dst_name`, `new_name` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `lapl_id`, `lcpl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `op_data` | An iteration/conversion callback and its user state. The callback receives current-object information according to its contract. |
| `fields`, `oinfo`, `idx_type`, `order`, `n`, `bufsize` | Index kind, iteration order and position n select an object. An info structure or capacity-bounded buffer receives metadata/name; fields selects requested information. |

- [`document\hdf5\H5Oare_mdc_flushes_disabled`](../../docs/core_catalog/bindings/document.lm2#L73035) — H5Oare_mdc_flushes_disabled() determines if an HDF5 object (dataset, group, committed datatype) has had flushes of metadata entries disabled.
- [`document\hdf5\H5Oclose`](../../docs/core_catalog/bindings/document.lm2#L73036) — H5Oclose() closes the group, dataset, or named datatype specified by object_id.
- [`document\hdf5\H5Oclose_async`](../../docs/core_catalog/bindings/document.lm2#L73037)
- [`document\hdf5\H5Ocopy`](../../docs/core_catalog/bindings/document.lm2#L73038) — H5Ocopy() copies the group, dataset or committed datatype specified by src_name from the file or group specified by src_loc_id to the destination location dst_loc_id.
- [`document\hdf5\H5Ocopy_async`](../../docs/core_catalog/bindings/document.lm2#L73039)
- [`document\hdf5\H5Odecr_refcount`](../../docs/core_catalog/bindings/document.lm2#L73040) — H5Odecr_refcount() decrements the hard link reference count for an object.
- [`document\hdf5\H5Odisable_mdc_flushes`](../../docs/core_catalog/bindings/document.lm2#L73041) — H5Odisable_mdc_flushes(), H5Oenable_mdc_flushes() and associated flush functions can be used to control the flushing of entries from a file's metadata cache.
- [`document\hdf5\H5Oenable_mdc_flushes`](../../docs/core_catalog/bindings/document.lm2#L73042) — H5Oenable_mdc_flushes(), H5Odisable_mdc_flushes() and associated flush functions can be used to control the flushing of entries from a file's metadata cache.
- [`document\hdf5\H5Oexists_by_name`](../../docs/core_catalog/bindings/document.lm2#L73043) — H5Oexists_by_name() allows an application to determine whether the link name in the group or file specified with loc_id resolves to an HDF5 object to open or if the link dangles.
- [`document\hdf5\H5Oflush`](../../docs/core_catalog/bindings/document.lm2#L73044) — H5Oflush() causes all buffers associated with an object to be immediately flushed to disk without removing the data from the cache.
- [`document\hdf5\H5Oflush_async`](../../docs/core_catalog/bindings/document.lm2#L73045)
- [`document\hdf5\H5Oget_comment`](../../docs/core_catalog/bindings/document.lm2#L73046) — H5Oget_comment() retrieves the comment for the specified object in the buffer comment.
- [`document\hdf5\H5Oget_comment_by_name`](../../docs/core_catalog/bindings/document.lm2#L73047) — H5Oget_comment_by_name() retrieves the comment for an object in the buffer comment.
- [`document\hdf5\H5Oget_info1`](../../docs/core_catalog/bindings/document.lm2#L73048)
- [`document\hdf5\H5Oget_info2`](../../docs/core_catalog/bindings/document.lm2#L73049)
- [`document\hdf5\H5Oget_info3`](../../docs/core_catalog/bindings/document.lm2#L73050) — H5Oget_info3() specifies an object by its identifier, loc_id , and retrieves the metadata describing that object in oinfo.
- [`document\hdf5\H5Oget_info_by_idx1`](../../docs/core_catalog/bindings/document.lm2#L73051)
- [`document\hdf5\H5Oget_info_by_idx2`](../../docs/core_catalog/bindings/document.lm2#L73052)
- [`document\hdf5\H5Oget_info_by_idx3`](../../docs/core_catalog/bindings/document.lm2#L73053) — H5Oget_info_by_idx3() retrieves the metadata describing an object in the struct oinfo, as specified by the location, loc_id, group name, group_name, the index by which objects in that group are tracked, idx_type, the order by which the index is to be traversed, order, and an object's position n within that index.
- [`document\hdf5\H5Oget_info_by_name1`](../../docs/core_catalog/bindings/document.lm2#L73054)
- [`document\hdf5\H5Oget_info_by_name2`](../../docs/core_catalog/bindings/document.lm2#L73055)
- [`document\hdf5\H5Oget_info_by_name3`](../../docs/core_catalog/bindings/document.lm2#L73056) — H5Oget_info_by_name3() specifies an object's location and name, loc_id and name, respectively, and retrieves the metadata describing that object in oinfo, an H5O_info2_t struct.
- [`document\hdf5\H5Oget_info_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L73057)
- [`document\hdf5\H5Oget_native_info`](../../docs/core_catalog/bindings/document.lm2#L73058) — H5Oget_native_info() retrieves the native file format information for an object specified by loc_id.
- [`document\hdf5\H5Oget_native_info_by_idx`](../../docs/core_catalog/bindings/document.lm2#L73059) — H5Oget_native_info_by_idx() retrieves the native file format information for an object specified by loc_id, group name, group_name, the index by which objects in the group are tracked, idx_type, the order by which the index is to be traversed, order , and an object's position n within that index.
- [`document\hdf5\H5Oget_native_info_by_name`](../../docs/core_catalog/bindings/document.lm2#L73060) — H5Oget_native_info_by_name() retrieves the native file format information for an object specified by loc_id and the name name.
- [`document\hdf5\H5Oincr_refcount`](../../docs/core_catalog/bindings/document.lm2#L73061) — H5Oincr_refcount() increments the hard link reference count for an object.
- [`document\hdf5\H5Olink`](../../docs/core_catalog/bindings/document.lm2#L73062) — H5Olink() creates a new hard link to an object in an HDF5 file. new_loc_id and new_link_name specify the location and name of the new link, while object_id identifies the object that the link points to.
- [`document\hdf5\H5Oopen`](../../docs/core_catalog/bindings/document.lm2#L73063) — H5Oopen() opens a group, dataset, or committed (named) datatype specified by a location, loc_id, and a path name, name, in an HDF5 file.
- [`document\hdf5\H5Oopen_async`](../../docs/core_catalog/bindings/document.lm2#L73064)
- [`document\hdf5\H5Oopen_by_addr`](../../docs/core_catalog/bindings/document.lm2#L73065)
- [`document\hdf5\H5Oopen_by_idx`](../../docs/core_catalog/bindings/document.lm2#L73066) — H5Oopen_by_idx() opens the nth object in the group specified by loc_id and group_name.
- [`document\hdf5\H5Oopen_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L73067)
- [`document\hdf5\H5Oopen_by_token`](../../docs/core_catalog/bindings/document.lm2#L73068) — H5Oopen_by_token() opens an object specified by the object identifier, loc_id and object token, token.
- [`document\hdf5\H5Orefresh`](../../docs/core_catalog/bindings/document.lm2#L73069) — H5Orefresh() causes all buffers associated with an object to be cleared and immediately re-loaded with updated contents from disk.
- [`document\hdf5\H5Orefresh_async`](../../docs/core_catalog/bindings/document.lm2#L73070)
- [`document\hdf5\H5Oset_comment`](../../docs/core_catalog/bindings/document.lm2#L73071) — H5Oset_comment() sets the comment for the specified object to the contents of comment.
- [`document\hdf5\H5Oset_comment_by_name`](../../docs/core_catalog/bindings/document.lm2#L73072) — H5Oset_comment_by_name() sets the comment for the specified object to the contents of comment.
- [`document\hdf5\H5Otoken_cmp`](../../docs/core_catalog/bindings/document.lm2#L73073) — H5Otoken_cmp() compares two VOL connector object tokens, token1 and token2 for the file or group identifier specified by loc_id.
- [`document\hdf5\H5Otoken_from_str`](../../docs/core_catalog/bindings/document.lm2#L73074) — H5Otoken_from_str() deserializes a string, token_str, into a connector object token, token, for the object specified by the location identifier, loc_id.
- [`document\hdf5\H5Otoken_to_str`](../../docs/core_catalog/bindings/document.lm2#L73075) — H5Otoken_to_str() serializes a connector's object token specified by token and the location identifier for the object, loc_id, into a string, token_str.
- [`document\hdf5\H5Ovisit1`](../../docs/core_catalog/bindings/document.lm2#L73076)
- [`document\hdf5\H5Ovisit2`](../../docs/core_catalog/bindings/document.lm2#L73077)
- [`document\hdf5\H5Ovisit3`](../../docs/core_catalog/bindings/document.lm2#L73078)
- [`document\hdf5\H5Ovisit_by_name1`](../../docs/core_catalog/bindings/document.lm2#L73079)
- [`document\hdf5\H5Ovisit_by_name2`](../../docs/core_catalog/bindings/document.lm2#L73080)
- [`document\hdf5\H5Ovisit_by_name3`](../../docs/core_catalog/bindings/document.lm2#L73081)
- [`document\hdf5\H5open`](../../docs/core_catalog/bindings/document.lm2#L73651) — H5open() initializes the HDF5 library.

### Convenience attribute operations

| Arguments | Meaning and use |
| --- | --- |
| `loc_id` | An open HDF5 object ID. Loc_id supplies the object relative to which a name is resolved; other IDs directly select a file, dataset, attribute or group. |
| `obj_name`, `attr_name`, `name` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `mem_type_id` | A datatype ID. Mem_type_id describes the in-memory representation separately from a dataset’s stored datatype. |
| `dims`, `rank` | A dataspace/selection: rank/dims describes shape, and start/stride/count/block defines a hyperslab. Mem_space_id and file_space_id map selected memory and file elements. |
| `size` | Index kind, iteration order and position n select an object. An info structure or capacity-bounded buffer receives metadata/name; fields selects requested information. |
| `data`, `buffer`, `attr_data`, `type_size`, `type_class` | Attribute/dataset data or a datatype’s textual description. A get/read buffer receives values; set/make takes source values. Type_size/type_class reports element information. |

- [`document\hdf5\H5LTfind_attribute`](../../docs/core_catalog/bindings/document.lm2#L72929) — H5LTfind_attribute() determines whether an attribute named name exists attached to the object specified by loc_id.
- [`document\hdf5\H5LTget_attribute`](../../docs/core_catalog/bindings/document.lm2#L72931) — H5LTget_attribute() reads an attribute named attr_name with the memory type mem_type_id.
- [`document\hdf5\H5LTget_attribute_char`](../../docs/core_catalog/bindings/document.lm2#L72932) — H5LTget_attribute_char() reads an attribute named attr_name that is attached to the object specified by the name obj_name.
- [`document\hdf5\H5LTget_attribute_double`](../../docs/core_catalog/bindings/document.lm2#L72933) — H5LTget_attribute_double() reads an attribute named attr_name that is attached to the object specified by the name obj_name.
- [`document\hdf5\H5LTget_attribute_float`](../../docs/core_catalog/bindings/document.lm2#L72934) — H5LTget_attribute_float() reads an attribute named attr_name that is attached to the object specified by the name obj_name.
- [`document\hdf5\H5LTget_attribute_info`](../../docs/core_catalog/bindings/document.lm2#L72935) — H5LTget_attribute_info() gets information about an attribute named attr_name attached to the object specified by the name obj_name.
- [`document\hdf5\H5LTget_attribute_int`](../../docs/core_catalog/bindings/document.lm2#L72936) — H5LTget_attribute_int() reads an attribute named attr_name that is attached to the object specified by the name obj_name.
- [`document\hdf5\H5LTget_attribute_long`](../../docs/core_catalog/bindings/document.lm2#L72937) — H5LTget_attribute_long() reads an attribute named attr_name that is attached to the object specified by the name obj_name.
- [`document\hdf5\H5LTget_attribute_long_long`](../../docs/core_catalog/bindings/document.lm2#L72938) — H5LTget_attribute_long_long() reads the attribute specified by loc_id and obj_name.
- [`document\hdf5\H5LTget_attribute_ndims`](../../docs/core_catalog/bindings/document.lm2#L72939) — H5LTget_attribute_ndims() gets the dimensionality of an attribute named attr_name that is attached to the object specified by the name obj_name.
- [`document\hdf5\H5LTget_attribute_short`](../../docs/core_catalog/bindings/document.lm2#L72940) — H5LTget_attribute_short() reads an attribute named attr_name that is attached to the object specified by the name obj_name.
- [`document\hdf5\H5LTget_attribute_string`](../../docs/core_catalog/bindings/document.lm2#L72941) — H5LTget_attribute_string() reads an attribute named attr_name that is attached to the object specified by the name obj_name.
- [`document\hdf5\H5LTget_attribute_uchar`](../../docs/core_catalog/bindings/document.lm2#L72942) — H5LTget_attribute_uchar() reads an attribute named attr_name that is attached to the object specified by the name obj_name.
- [`document\hdf5\H5LTget_attribute_uint`](../../docs/core_catalog/bindings/document.lm2#L72943) — H5LTget_attribute_uint() reads an attribute named attr_name that is attached to the object specified by the name obj_name.
- [`document\hdf5\H5LTget_attribute_ullong`](../../docs/core_catalog/bindings/document.lm2#L72944) — H5LTget_attribute_ullong() reads an attribute named attr_name that is attached to the object specified by the name obj_name.
- [`document\hdf5\H5LTget_attribute_ulong`](../../docs/core_catalog/bindings/document.lm2#L72945) — H5LTget_attribute_ulong() reads an attribute named attr_name that is attached to the object specified by the name obj_name.
- [`document\hdf5\H5LTget_attribute_ushort`](../../docs/core_catalog/bindings/document.lm2#L72946) — H5LTget_attribute_ushort() reads an attribute named attr_name that is attached to the object specified by the name obj_name.
- [`document\hdf5\H5LTset_attribute_char`](../../docs/core_catalog/bindings/document.lm2#L72967) — H5LTset_attribute_char() creates and writes a numerical attribute named attr_name and attaches it to the object specified by the name obj_name.
- [`document\hdf5\H5LTset_attribute_double`](../../docs/core_catalog/bindings/document.lm2#L72968) — H5LTset_attribute_double() creates and writes a numerical attribute named attr_name and attaches it to the object specified by the name obj_name.
- [`document\hdf5\H5LTset_attribute_float`](../../docs/core_catalog/bindings/document.lm2#L72969) — H5LTset_attribute_float() creates and writes a numerical floating point attribute named attr_name and attaches it to the object specified by the name obj_name.
- [`document\hdf5\H5LTset_attribute_int`](../../docs/core_catalog/bindings/document.lm2#L72970) — H5LTset_attribute_int() creates and writes a numerical integer attribute named attr_name and attaches it to the object specified by the name obj_name.
- [`document\hdf5\H5LTset_attribute_long`](../../docs/core_catalog/bindings/document.lm2#L72971) — H5LTset_attribute_long() creates and writes a numerical attribute named attr_name and attaches it to the object specified by the name obj_name.
- [`document\hdf5\H5LTset_attribute_long_long`](../../docs/core_catalog/bindings/document.lm2#L72972) — H5LTset_attribute_long_long() creates and writes a numerical attribute named attr_name and attaches it to the object specified by the name obj_name.
- [`document\hdf5\H5LTset_attribute_short`](../../docs/core_catalog/bindings/document.lm2#L72973) — H5LTset_attribute_short() creates and writes a numerical attribute named attr_name and attaches it to the object specified by the name obj_name.
- [`document\hdf5\H5LTset_attribute_string`](../../docs/core_catalog/bindings/document.lm2#L72974) — H5LTset_attribute_string() creates and writes a string attribute named attr_name and attaches it to the object specified by the name obj_name.
- [`document\hdf5\H5LTset_attribute_uchar`](../../docs/core_catalog/bindings/document.lm2#L72975) — H5LTset_attribute_uchar() creates and writes a numerical attribute named attr_name and attaches it to the object specified by the name obj_name.
- [`document\hdf5\H5LTset_attribute_uint`](../../docs/core_catalog/bindings/document.lm2#L72976) — H5LTset_attribute_uint() creates and writes a numerical integer attribute named attr_name and attaches it to the object specified by the name obj_name.
- [`document\hdf5\H5LTset_attribute_ullong`](../../docs/core_catalog/bindings/document.lm2#L72977) — H5LTset_attribute_ullong() creates and writes a numerical attribute named attr_name and attaches it to the object specified by the name obj_name.
- [`document\hdf5\H5LTset_attribute_ulong`](../../docs/core_catalog/bindings/document.lm2#L72978) — H5LTset_attribute_ulong() creates and writes a numerical attribute named attr_name and attaches it to the object specified by the name obj_name.
- [`document\hdf5\H5LTset_attribute_ushort`](../../docs/core_catalog/bindings/document.lm2#L72979) — H5LTset_attribute_ushort() creates and writes a numerical attribute named attr_name and attaches it to the object specified by the name obj_name.

### Object and region references

| Arguments | Meaning and use |
| --- | --- |
| `loc_id`, `obj_id` | An open HDF5 object ID. Loc_id supplies the object relative to which a name is resolved; other IDs directly select a file, dataset, attribute or group. |
| `name`, `attr_name` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `space_id` | A dataspace/selection: rank/dims describes shape, and start/stride/count/block defines a hyperslab. Mem_space_id and file_space_id map selected memory and file elements. |
| `aapl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `size` | Index kind, iteration order and position n select an object. An info structure or capacity-bounded buffer receives metadata/name; fields selects requested information. |
| `ref_ptr`, `oapl_id`, `rapl_id`, `ref`, `ref_type`, `src_ref_ptr`, `dst_ref_ptr`, `ref1_ptr` | An HDF5 reference to an object, attribute or region. Ref_type sets the reference kind; src/dst is used for copying, two refs for comparison, and access lists for opening the target. |

- [`document\hdf5\H5Rcopy`](../../docs/core_catalog/bindings/document.lm2#L73377) — H5Rcopy() creates a copy of an existing reference. src_ref_ptr points to the reference to copy, and dst_ref_ptr is the pointer to the destination reference.
- [`document\hdf5\H5Rcreate`](../../docs/core_catalog/bindings/document.lm2#L73378)
- [`document\hdf5\H5Rcreate_attr`](../../docs/core_catalog/bindings/document.lm2#L73379) — H5Rcreate_attr() creates the reference, ref_ptr, pointing to the attribute named attr_name and attached to the object named name located at loc_id.
- [`document\hdf5\H5Rcreate_object`](../../docs/core_catalog/bindings/document.lm2#L73380) — H5Rcreate_object() creates a reference pointing to the object named name located at loc_id.
- [`document\hdf5\H5Rcreate_region`](../../docs/core_catalog/bindings/document.lm2#L73381) — H5Rcreate_region() creates the reference, ref_ptr, pointing to the region represented by space_id within the object named name located at loc_id.
- [`document\hdf5\H5Rdereference1`](../../docs/core_catalog/bindings/document.lm2#L73382)
- [`document\hdf5\H5Rdereference2`](../../docs/core_catalog/bindings/document.lm2#L73383)
- [`document\hdf5\H5Rdestroy`](../../docs/core_catalog/bindings/document.lm2#L73384)
- [`document\hdf5\H5Requal`](../../docs/core_catalog/bindings/document.lm2#L73385) — H5Requal() determines whether two references point to the same object, region or attribute.
- [`document\hdf5\H5Rget_attr_name`](../../docs/core_catalog/bindings/document.lm2#L73386) — H5Rget_attr_name() retrieves the attribute name for the attribute reference pointed to by ref_ptr.
- [`document\hdf5\H5Rget_file_name`](../../docs/core_catalog/bindings/document.lm2#L73387) — H5Rget_file_name() retrieves the file name for the object, region or attribute reference pointed to by ref_ptr.
- [`document\hdf5\H5Rget_name`](../../docs/core_catalog/bindings/document.lm2#L73388) — H5Rget_name() retrieves a name for the object identified by ref.\n loc_id is used to identify the file containing the reference.
- [`document\hdf5\H5Rget_obj_name`](../../docs/core_catalog/bindings/document.lm2#L73389) — H5Rget_obj_name() retrieves the object name for the object, region or attribute reference pointed to by ref_ptr.
- [`document\hdf5\H5Rget_obj_type1`](../../docs/core_catalog/bindings/document.lm2#L73390)
- [`document\hdf5\H5Rget_obj_type2`](../../docs/core_catalog/bindings/document.lm2#L73391) — Retrieves the type of object that an object reference points to
- [`document\hdf5\H5Rget_obj_type3`](../../docs/core_catalog/bindings/document.lm2#L73392) — Retrieves the type of object that an object reference points to
- [`document\hdf5\H5Rget_region`](../../docs/core_catalog/bindings/document.lm2#L73393) — H5Rget_region() creates a copy of the dataspace of the dataset pointed to by a region reference, ref, and defines a selection matching the selection pointed to by ref within the dataspace copy.
- [`document\hdf5\H5Rget_type`](../../docs/core_catalog/bindings/document.lm2#L73394) — Retrieves the type of a reference
- [`document\hdf5\H5Ropen_attr`](../../docs/core_catalog/bindings/document.lm2#L73395) — Opens the HDF5 attribute referenced
- [`document\hdf5\H5Ropen_attr_async`](../../docs/core_catalog/bindings/document.lm2#L73396)
- [`document\hdf5\H5Ropen_object`](../../docs/core_catalog/bindings/document.lm2#L73397) — Opens the HDF5 object referenced
- [`document\hdf5\H5Ropen_object_async`](../../docs/core_catalog/bindings/document.lm2#L73398)
- [`document\hdf5\H5Ropen_region`](../../docs/core_catalog/bindings/document.lm2#L73399) — H5Ropen_region() creates a copy of the dataspace of the dataset pointed to by a region reference, ref_ptr, and defines a selection matching the selection pointed to by ref_ptr within the dataspace copy.
- [`document\hdf5\H5Ropen_region_async`](../../docs/core_catalog/bindings/document.lm2#L73400)
- [`document\hdf5\H5resize_memory`](../../docs/core_catalog/bindings/document.lm2#L73652) — H5resize_memory() takes a pointer to an existing buffer and resizes the buffer to match the value in size.

### Convenience data and type operations

| Arguments | Meaning and use |
| --- | --- |
| `loc_id` | An open HDF5 object ID. Loc_id supplies the object relative to which a name is resolved; other IDs directly select a file, dataset, attribute or group. |
| `dset_name`, `name`, `path` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `type_id` | A datatype ID. Mem_type_id describes the in-memory representation separately from a dataset’s stored datatype. |
| `dims`, `rank` | A dataspace/selection: rank/dims describes shape, and start/stride/count/block defines a hyperslab. Mem_space_id and file_space_id map selected memory and file elements. |
| `buf` | Index kind, iteration order and position n select an object. An info structure or capacity-bounded buffer receives metadata/name; fields selects requested information. |
| `buffer`, `buf`, `lang_type`, `type_size`, `type_class`, `str`, `len`, `text` | Attribute/dataset data or a datatype’s textual description. A get/read buffer receives values; set/make takes source values. Type_size/type_class reports element information. |

- [`document\hdf5\H5LTdtype_to_text`](../../docs/core_catalog/bindings/document.lm2#L72928) — Creates a text description of an HDF5 datatype.
- [`document\hdf5\H5LTfind_dataset`](../../docs/core_catalog/bindings/document.lm2#L72930) — H5LTfind_dataset() determines whether a dataset named name exists in the group specified by loc_id.
- [`document\hdf5\H5LTget_dataset_info`](../../docs/core_catalog/bindings/document.lm2#L72947) — H5LTget_dataset_info() retrieves information about a dataset named dset_name attached to the object loc_id.
- [`document\hdf5\H5LTget_dataset_ndims`](../../docs/core_catalog/bindings/document.lm2#L72948) — H5LTget_dataset_ndims() gets the dimensionality of a dataset named dset_name exists attached to the object loc_id.
- [`document\hdf5\H5LTmake_dataset`](../../docs/core_catalog/bindings/document.lm2#L72949) — H5LTmake_dataset() creates and writes a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\hdf5\H5LTmake_dataset_char`](../../docs/core_catalog/bindings/document.lm2#L72950) — H5LTmake_dataset_char() creates and writes a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\hdf5\H5LTmake_dataset_double`](../../docs/core_catalog/bindings/document.lm2#L72951) — H5LTmake_dataset_double() creates and writes a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\hdf5\H5LTmake_dataset_float`](../../docs/core_catalog/bindings/document.lm2#L72952) — H5LTmake_dataset_float() creates and writes a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\hdf5\H5LTmake_dataset_int`](../../docs/core_catalog/bindings/document.lm2#L72953) — H5LTmake_dataset_int() creates and writes a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\hdf5\H5LTmake_dataset_long`](../../docs/core_catalog/bindings/document.lm2#L72954) — H5LTmake_dataset_long() creates and writes a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\hdf5\H5LTmake_dataset_short`](../../docs/core_catalog/bindings/document.lm2#L72955) — H5LTmake_dataset_short() creates and writes a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\hdf5\H5LTmake_dataset_string`](../../docs/core_catalog/bindings/document.lm2#L72956) — H5LTmake_dataset_string() creates and writes a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\hdf5\H5LTopen_file_image`](../../docs/core_catalog/bindings/document.lm2#L72957) — H5LTopen_file_image() opens the HDF5 file image that is located in system memory at the address indicated by buf_ptr of size buf_size.
- [`document\hdf5\H5LTpath_valid`](../../docs/core_catalog/bindings/document.lm2#L72958) — H5LTpath_valid() checks the validity of path relative to the identifier of an object, loc_id.
- [`document\hdf5\H5LTread_dataset`](../../docs/core_catalog/bindings/document.lm2#L72959) — H5LTread_dataset() reads a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\hdf5\H5LTread_dataset_char`](../../docs/core_catalog/bindings/document.lm2#L72960) — H5LTread_dataset_char() reads a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\hdf5\H5LTread_dataset_double`](../../docs/core_catalog/bindings/document.lm2#L72961) — H5LTread_dataset_double() reads a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\hdf5\H5LTread_dataset_float`](../../docs/core_catalog/bindings/document.lm2#L72962) — H5LTread_dataset_float() reads a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\hdf5\H5LTread_dataset_int`](../../docs/core_catalog/bindings/document.lm2#L72963) — H5LTread_dataset_int() reads a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\hdf5\H5LTread_dataset_long`](../../docs/core_catalog/bindings/document.lm2#L72964) — H5LTread_dataset_long() reads a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\hdf5\H5LTread_dataset_short`](../../docs/core_catalog/bindings/document.lm2#L72965) — H5LTread_dataset_short() reads a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\hdf5\H5LTread_dataset_string`](../../docs/core_catalog/bindings/document.lm2#L72966) — H5LTread_dataset_string() reads a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\hdf5\H5LTtext_to_dtype`](../../docs/core_catalog/bindings/document.lm2#L72980) — Creates an HDF5 datatype given a text description.

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)
