# Groups, links and objects

Groups, links and objects — the HDF5 library.

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\hdf5`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| HDF5 | [Help](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3) | Reading and writing hierarchical datasets, multidimensional arrays and metadata. |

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

- [`document\hdf5\H5Gclose`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12859) — H5Gclose() releases resources used by a group that was opened by H5Gcreate() or H5Gopen().
- [`document\hdf5\H5Gclose_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12871)
- [`document\hdf5\H5Gcreate1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12887)
- [`document\hdf5\H5Gcreate2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12901) — H5Gcreate2() creates a new group in a file.
- [`document\hdf5\H5Gcreate_anon`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12917)
- [`document\hdf5\H5Gcreate_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12931)
- [`document\hdf5\H5Gflush`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12951) — H5Gflush() causes all buffers associated with a group to be immediately flushed to the disk without removing the data from the cache.
- [`document\hdf5\H5Gget_comment`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12963)
- [`document\hdf5\H5Gget_create_plist`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12978) — H5Gget_create_plist() returns an identifier for the group creation property list associated with the group specified by group_id.
- [`document\hdf5\H5Gget_info`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12990) — H5Gget_info() retrieves information about the group at location specified by loc_id.
- [`document\hdf5\H5Gget_info_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13003)
- [`document\hdf5\H5Gget_info_by_idx`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13020) — H5Gget_info_by_idx() retrieves the same information about a group as retrieved by the function H5Gget_info(), but the means of identifying the group differs; the group is identified by position in an index rather than by name.
- [`document\hdf5\H5Gget_info_by_idx_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13038)
- [`document\hdf5\H5Gget_info_by_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13060) — H5Gget_info_by_name() retrieves information about the group name at location specified by loc_id.
- [`document\hdf5\H5Gget_info_by_name_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13075)
- [`document\hdf5\H5Gget_linkval`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13094)
- [`document\hdf5\H5Gget_num_objs`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13109)
- [`document\hdf5\H5Gget_objinfo`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13122)
- [`document\hdf5\H5Gget_objname_by_idx`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13137)
- [`document\hdf5\H5Gget_objtype_by_idx`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13152)
- [`document\hdf5\H5Giterate`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13165)
- [`document\hdf5\H5Glink`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13181)
- [`document\hdf5\H5Glink2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13196)
- [`document\hdf5\H5Gmove`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13212)
- [`document\hdf5\H5Gmove2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13226)
- [`document\hdf5\H5Gopen1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13241)
- [`document\hdf5\H5Gopen2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13254) — H5Gopen2() opens an existing group, name, at the location specified by loc_id.
- [`document\hdf5\H5Gopen_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13268)
- [`document\hdf5\H5Grefresh`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13286) — H5Grefresh() causes all buffers associated with a group to be cleared and immediately re-loaded with updated contents from disk.
- [`document\hdf5\H5Gset_comment`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13298)
- [`document\hdf5\H5Gunlink`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13312)
- [`document\hdf5\H5garbage_collect`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24477) — H5garbage_collect() walks through all garbage collection routines of the library, freeing any unused memory.
- [`document\hdf5\H5get_free_list_sizes`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24488) — H5get_free_list_sizes() obtains the current size of the different kinds of free lists that the library uses to manage memory.
- [`document\hdf5\H5get_libversion`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24503) — H5get_libversion() retrieves the major, minor, and release numbers of the version of the HDF5 library which is linked to the application.

### Names and links

| Arguments | Meaning and use |
| --- | --- |
| `loc_id`, `did`, `group_id` | An open HDF5 object ID. Loc_id supplies the object relative to which a name is resolved; other IDs directly select a file, dataset, attribute or group. |
| `group_name`, `name`, `dst_name`, `src_name`, `obj_name`, `filename`, `new_name` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `lapl_id`, `lcpl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `op_data`, `udata` | An iteration/conversion callback and its user state. The callback receives current-object information according to its contract. |
| `idx_type`, `order`, `n`, `idx`, `linfo`, `buf`, `size`, `fields` | Index kind, iteration order and position n select an object. An info structure or capacity-bounded buffer receives metadata/name; fields selects requested information. |

- [`document\hdf5\H5LDget_dset_dims`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13784) — H5LDget_dset_dims() retrieves the current dimension sizes for the dataset did through the parameter cur_dims.
- [`document\hdf5\H5LDget_dset_elmts`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13797) — Retrieves selected data from the dataset
- [`document\hdf5\H5LDget_dset_type_size`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13813) — H5LDget_dset_type_size() allows the user to find out the datatype size for the dataset associated with did.
- [`document\hdf5\H5Lcopy`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14628) — H5Lcopy() copies the link specified by src_name from the location specified by src_loc_id to the location specified by dst_loc_id.
- [`document\hdf5\H5Lcreate_external`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14645) — H5Lcreate_external() creates a new external link.
- [`document\hdf5\H5Lcreate_hard`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14662) — H5Lcreate_hard() creates a new hard link to a pre-existing object in an HDF5 file.
- [`document\hdf5\H5Lcreate_hard_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14679)
- [`document\hdf5\H5Lcreate_soft`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14700) — H5Lcreate_soft() creates a new soft link to an object in an HDF5 file.
- [`document\hdf5\H5Lcreate_soft_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14716)
- [`document\hdf5\H5Lcreate_ud`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14736) — H5Lcreate_ud() creates a link of user-defined type link_type named link_name at the location specified in link_loc_id with user-specified data udata.
- [`document\hdf5\H5Ldelete`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14754) — H5Ldelete() removes the link specified by name from the location loc_id.
- [`document\hdf5\H5Ldelete_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14768)
- [`document\hdf5\H5Ldelete_by_idx`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14786) — H5Ldelete_by_idx() removes the \Emph{n}-th link in a group according to the specified order, order, in the specified index, index.
- [`document\hdf5\H5Ldelete_by_idx_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14803)
- [`document\hdf5\H5Lexists`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14824) — H5Lexists() allows an application to determine whether the link name exists in the location specified by loc_id.
- [`document\hdf5\H5Lexists_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14838)
- [`document\hdf5\H5Lget_info1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14857)
- [`document\hdf5\H5Lget_info2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14872) — H5Lget_info2() returns information about the specified link through the linfo argument.
- [`document\hdf5\H5Lget_info_by_idx1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14887)
- [`document\hdf5\H5Lget_info_by_idx2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14905) — H5Lget_info_by_idx2() returns the metadata for a link in a group according to a specified field or index and a specified order.
- [`document\hdf5\H5Lget_name_by_idx`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14923) — H5Lget_name_by_idx() retrieves the name of the \Emph{n}-th link in a group, according to the specified order, order, within a specified field or index, idx_type.
- [`document\hdf5\H5Lget_val`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14942) — H5Lget_val() returns the value of link name.
- [`document\hdf5\H5Lget_val_by_idx`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14958) — H5Lget_val_by_idx() retrieves the value of the \Emph{n}-th link in a group, according to the specified order, order, within an index, index.
- [`document\hdf5\H5Lis_registered`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14977) — H5Lis_registered() tests whether a user-defined link class is currently registered, either by the HDF5 library or by the user through the use of H5Lregister().
- [`document\hdf5\H5Literate1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14989)
- [`document\hdf5\H5Literate2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15006) — H5Literate2() iterates through the links in a file or group, group_id, in the order of the specified index, idx_type, using a user-defined callback routine op.
- [`document\hdf5\H5Literate_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15023)
- [`document\hdf5\H5Literate_by_name1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15044)
- [`document\hdf5\H5Literate_by_name2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15063) — H5Literate_by_name2() iterates through the links in a group specified by loc_id and group_name, in the order of the specified index, idx_type, using a user-defined callback routine op.
- [`document\hdf5\H5Lmove`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15082) — H5Lmove() moves a link within an HDF5 file.
- [`document\hdf5\H5Lregister`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15099)
- [`document\hdf5\H5Lunpack_elink_val`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15111) — H5Lunpack_elink_val() decodes the external link information returned by H5Lget_val() in the ext_linkval buffer.
- [`document\hdf5\H5Lunregister`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15127) — H5Lunregister() unregisters a class of user-defined links, preventing them from being traversed, queried, moved, etc.
- [`document\hdf5\H5Lvisit1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15139)
- [`document\hdf5\H5Lvisit2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15155)
- [`document\hdf5\H5Lvisit_by_name1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15171)
- [`document\hdf5\H5Lvisit_by_name2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15189)

### Object information and operations

| Arguments | Meaning and use |
| --- | --- |
| `loc_id`, `obj_id`, `object_id` | An open HDF5 object ID. Loc_id supplies the object relative to which a name is resolved; other IDs directly select a file, dataset, attribute or group. |
| `name`, `group_name`, `obj_name`, `src_name`, `dst_name`, `new_name` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `lapl_id`, `lcpl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `op_data` | An iteration/conversion callback and its user state. The callback receives current-object information according to its contract. |
| `fields`, `oinfo`, `idx_type`, `order`, `n`, `bufsize` | Index kind, iteration order and position n select an object. An info structure or capacity-bounded buffer receives metadata/name; fields selects requested information. |

- [`document\hdf5\H5Oare_mdc_flushes_disabled`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15528) — H5Oare_mdc_flushes_disabled() determines if an HDF5 object (dataset, group, committed datatype) has had flushes of metadata entries disabled.
- [`document\hdf5\H5Oclose`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15541) — H5Oclose() closes the group, dataset, or named datatype specified by object_id.
- [`document\hdf5\H5Oclose_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15553)
- [`document\hdf5\H5Ocopy`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15569) — H5Ocopy() copies the group, dataset or committed datatype specified by src_name from the file or group specified by src_loc_id to the destination location dst_loc_id.
- [`document\hdf5\H5Ocopy_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15586)
- [`document\hdf5\H5Odecr_refcount`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15607) — H5Odecr_refcount() decrements the hard link reference count for an object.
- [`document\hdf5\H5Odisable_mdc_flushes`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15619) — H5Odisable_mdc_flushes(), H5Oenable_mdc_flushes() and associated flush functions can be used to control the flushing of entries from a file's metadata cache.
- [`document\hdf5\H5Oenable_mdc_flushes`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15631) — H5Oenable_mdc_flushes(), H5Odisable_mdc_flushes() and associated flush functions can be used to control the flushing of entries from a file's metadata cache.
- [`document\hdf5\H5Oexists_by_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15643) — H5Oexists_by_name() allows an application to determine whether the link name in the group or file specified with loc_id resolves to an HDF5 object to open or if the link dangles.
- [`document\hdf5\H5Oflush`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15657) — H5Oflush() causes all buffers associated with an object to be immediately flushed to disk without removing the data from the cache.
- [`document\hdf5\H5Oflush_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15669)
- [`document\hdf5\H5Oget_comment`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15685) — H5Oget_comment() retrieves the comment for the specified object in the buffer comment.
- [`document\hdf5\H5Oget_comment_by_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15699) — H5Oget_comment_by_name() retrieves the comment for an object in the buffer comment.
- [`document\hdf5\H5Oget_info1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15715)
- [`document\hdf5\H5Oget_info2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15728)
- [`document\hdf5\H5Oget_info3`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15742) — H5Oget_info3() specifies an object by its identifier, loc_id , and retrieves the metadata describing that object in oinfo.
- [`document\hdf5\H5Oget_info_by_idx1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15756)
- [`document\hdf5\H5Oget_info_by_idx2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15774)
- [`document\hdf5\H5Oget_info_by_idx3`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15793) — H5Oget_info_by_idx3() retrieves the metadata describing an object in the struct oinfo, as specified by the location, loc_id, group name, group_name, the index by which objects in that group are tracked, idx_type, the order by which the index is to be traversed, order, and an object's position n within that index.
- [`document\hdf5\H5Oget_info_by_name1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15812)
- [`document\hdf5\H5Oget_info_by_name2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15827)
- [`document\hdf5\H5Oget_info_by_name3`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15843) — H5Oget_info_by_name3() specifies an object's location and name, loc_id and name, respectively, and retrieves the metadata describing that object in oinfo, an H5O_info2_t struct.
- [`document\hdf5\H5Oget_info_by_name_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15859)
- [`document\hdf5\H5Oget_native_info`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15879) — H5Oget_native_info() retrieves the native file format information for an object specified by loc_id.
- [`document\hdf5\H5Oget_native_info_by_idx`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15893) — H5Oget_native_info_by_idx() retrieves the native file format information for an object specified by loc_id, group name, group_name, the index by which objects in the group are tracked, idx_type, the order by which the index is to be traversed, order , and an object's position n within that index.
- [`document\hdf5\H5Oget_native_info_by_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15912) — H5Oget_native_info_by_name() retrieves the native file format information for an object specified by loc_id and the name name.
- [`document\hdf5\H5Oincr_refcount`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15928) — H5Oincr_refcount() increments the hard link reference count for an object.
- [`document\hdf5\H5Olink`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15940) — H5Olink() creates a new hard link to an object in an HDF5 file. new_loc_id and new_link_name specify the location and name of the new link, while object_id identifies the object that the link points to.
- [`document\hdf5\H5Oopen`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15956) — H5Oopen() opens a group, dataset, or committed (named) datatype specified by a location, loc_id, and a path name, name, in an HDF5 file.
- [`document\hdf5\H5Oopen_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15970)
- [`document\hdf5\H5Oopen_by_addr`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15988)
- [`document\hdf5\H5Oopen_by_idx`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L16001) — H5Oopen_by_idx() opens the nth object in the group specified by loc_id and group_name.
- [`document\hdf5\H5Oopen_by_idx_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L16018)
- [`document\hdf5\H5Oopen_by_token`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L16039) — H5Oopen_by_token() opens an object specified by the object identifier, loc_id and object token, token.
- [`document\hdf5\H5Orefresh`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L16052) — H5Orefresh() causes all buffers associated with an object to be cleared and immediately re-loaded with updated contents from disk.
- [`document\hdf5\H5Orefresh_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L16064)
- [`document\hdf5\H5Oset_comment`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L16080) — H5Oset_comment() sets the comment for the specified object to the contents of comment.
- [`document\hdf5\H5Oset_comment_by_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L16093) — H5Oset_comment_by_name() sets the comment for the specified object to the contents of comment.
- [`document\hdf5\H5Otoken_cmp`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L16108) — H5Otoken_cmp() compares two VOL connector object tokens, token1 and token2 for the file or group identifier specified by loc_id.
- [`document\hdf5\H5Otoken_from_str`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L16123) — H5Otoken_from_str() deserializes a string, token_str, into a connector object token, token, for the object specified by the location identifier, loc_id.
- [`document\hdf5\H5Otoken_to_str`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L16137) — H5Otoken_to_str() serializes a connector's object token specified by token and the location identifier for the object, loc_id, into a string, token_str.
- [`document\hdf5\H5Ovisit1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L16151)
- [`document\hdf5\H5Ovisit2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L16167)
- [`document\hdf5\H5Ovisit3`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L16184)
- [`document\hdf5\H5Ovisit_by_name1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L16201)
- [`document\hdf5\H5Ovisit_by_name2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L16219)
- [`document\hdf5\H5Ovisit_by_name3`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L16238)
- [`document\hdf5\H5open`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24541) — H5open() initializes the HDF5 library.

### Convenience attribute operations

| Arguments | Meaning and use |
| --- | --- |
| `loc_id` | An open HDF5 object ID. Loc_id supplies the object relative to which a name is resolved; other IDs directly select a file, dataset, attribute or group. |
| `obj_name`, `attr_name`, `name` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `mem_type_id` | A datatype ID. Mem_type_id describes the in-memory representation separately from a dataset’s stored datatype. |
| `dims`, `rank` | A dataspace/selection: rank/dims describes shape, and start/stride/count/block defines a hyperslab. Mem_space_id and file_space_id map selected memory and file elements. |
| `size` | Index kind, iteration order and position n select an object. An info structure or capacity-bounded buffer receives metadata/name; fields selects requested information. |
| `data`, `buffer`, `attr_data`, `type_size`, `type_class` | Attribute/dataset data or a datatype’s textual description. A get/read buffer receives values; set/make takes source values. Type_size/type_class reports element information. |

- [`document\hdf5\H5LTfind_attribute`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13841) — H5LTfind_attribute() determines whether an attribute named name exists attached to the object specified by loc_id.
- [`document\hdf5\H5LTget_attribute`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13867) — H5LTget_attribute() reads an attribute named attr_name with the memory type mem_type_id.
- [`document\hdf5\H5LTget_attribute_char`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13883) — H5LTget_attribute_char() reads an attribute named attr_name that is attached to the object specified by the name obj_name.
- [`document\hdf5\H5LTget_attribute_double`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13898) — H5LTget_attribute_double() reads an attribute named attr_name that is attached to the object specified by the name obj_name.
- [`document\hdf5\H5LTget_attribute_float`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13913) — H5LTget_attribute_float() reads an attribute named attr_name that is attached to the object specified by the name obj_name.
- [`document\hdf5\H5LTget_attribute_info`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13928) — H5LTget_attribute_info() gets information about an attribute named attr_name attached to the object specified by the name obj_name.
- [`document\hdf5\H5LTget_attribute_int`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13945) — H5LTget_attribute_int() reads an attribute named attr_name that is attached to the object specified by the name obj_name.
- [`document\hdf5\H5LTget_attribute_long`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13960) — H5LTget_attribute_long() reads an attribute named attr_name that is attached to the object specified by the name obj_name.
- [`document\hdf5\H5LTget_attribute_long_long`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13975) — H5LTget_attribute_long_long() reads the attribute specified by loc_id and obj_name.
- [`document\hdf5\H5LTget_attribute_ndims`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13990) — H5LTget_attribute_ndims() gets the dimensionality of an attribute named attr_name that is attached to the object specified by the name obj_name.
- [`document\hdf5\H5LTget_attribute_short`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14005) — H5LTget_attribute_short() reads an attribute named attr_name that is attached to the object specified by the name obj_name.
- [`document\hdf5\H5LTget_attribute_string`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14020) — H5LTget_attribute_string() reads an attribute named attr_name that is attached to the object specified by the name obj_name.
- [`document\hdf5\H5LTget_attribute_uchar`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14035) — H5LTget_attribute_uchar() reads an attribute named attr_name that is attached to the object specified by the name obj_name.
- [`document\hdf5\H5LTget_attribute_uint`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14050) — H5LTget_attribute_uint() reads an attribute named attr_name that is attached to the object specified by the name obj_name.
- [`document\hdf5\H5LTget_attribute_ullong`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14065) — H5LTget_attribute_ullong() reads an attribute named attr_name that is attached to the object specified by the name obj_name.
- [`document\hdf5\H5LTget_attribute_ulong`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14080) — H5LTget_attribute_ulong() reads an attribute named attr_name that is attached to the object specified by the name obj_name.
- [`document\hdf5\H5LTget_attribute_ushort`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14095) — H5LTget_attribute_ushort() reads an attribute named attr_name that is attached to the object specified by the name obj_name.
- [`document\hdf5\H5LTset_attribute_char`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14408) — H5LTset_attribute_char() creates and writes a numerical attribute named attr_name and attaches it to the object specified by the name obj_name.
- [`document\hdf5\H5LTset_attribute_double`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14424) — H5LTset_attribute_double() creates and writes a numerical attribute named attr_name and attaches it to the object specified by the name obj_name.
- [`document\hdf5\H5LTset_attribute_float`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14440) — H5LTset_attribute_float() creates and writes a numerical floating point attribute named attr_name and attaches it to the object specified by the name obj_name.
- [`document\hdf5\H5LTset_attribute_int`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14456) — H5LTset_attribute_int() creates and writes a numerical integer attribute named attr_name and attaches it to the object specified by the name obj_name.
- [`document\hdf5\H5LTset_attribute_long`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14472) — H5LTset_attribute_long() creates and writes a numerical attribute named attr_name and attaches it to the object specified by the name obj_name.
- [`document\hdf5\H5LTset_attribute_long_long`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14488) — H5LTset_attribute_long_long() creates and writes a numerical attribute named attr_name and attaches it to the object specified by the name obj_name.
- [`document\hdf5\H5LTset_attribute_short`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14504) — H5LTset_attribute_short() creates and writes a numerical attribute named attr_name and attaches it to the object specified by the name obj_name.
- [`document\hdf5\H5LTset_attribute_string`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14520) — H5LTset_attribute_string() creates and writes a string attribute named attr_name and attaches it to the object specified by the name obj_name.
- [`document\hdf5\H5LTset_attribute_uchar`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14535) — H5LTset_attribute_uchar() creates and writes a numerical attribute named attr_name and attaches it to the object specified by the name obj_name.
- [`document\hdf5\H5LTset_attribute_uint`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14551) — H5LTset_attribute_uint() creates and writes a numerical integer attribute named attr_name and attaches it to the object specified by the name obj_name.
- [`document\hdf5\H5LTset_attribute_ullong`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14567) — H5LTset_attribute_ullong() creates and writes a numerical attribute named attr_name and attaches it to the object specified by the name obj_name.
- [`document\hdf5\H5LTset_attribute_ulong`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14583) — H5LTset_attribute_ulong() creates and writes a numerical attribute named attr_name and attaches it to the object specified by the name obj_name.
- [`document\hdf5\H5LTset_attribute_ushort`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14599) — H5LTset_attribute_ushort() creates and writes a numerical attribute named attr_name and attaches it to the object specified by the name obj_name.

### Object and region references

| Arguments | Meaning and use |
| --- | --- |
| `loc_id`, `obj_id` | An open HDF5 object ID. Loc_id supplies the object relative to which a name is resolved; other IDs directly select a file, dataset, attribute or group. |
| `name`, `attr_name` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `space_id` | A dataspace/selection: rank/dims describes shape, and start/stride/count/block defines a hyperslab. Mem_space_id and file_space_id map selected memory and file elements. |
| `aapl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `size` | Index kind, iteration order and position n select an object. An info structure or capacity-bounded buffer receives metadata/name; fields selects requested information. |
| `ref_ptr`, `oapl_id`, `rapl_id`, `ref`, `ref_type`, `src_ref_ptr`, `dst_ref_ptr`, `ref1_ptr` | An HDF5 reference to an object, attribute or region. Ref_type sets the reference kind; src/dst is used for copying, two refs for comparison, and access lists for opening the target. |

- [`document\hdf5\H5Rcopy`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20288) — H5Rcopy() creates a copy of an existing reference. src_ref_ptr points to the reference to copy, and dst_ref_ptr is the pointer to the destination reference.
- [`document\hdf5\H5Rcreate`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20301)
- [`document\hdf5\H5Rcreate_attr`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20317) — H5Rcreate_attr() creates the reference, ref_ptr, pointing to the attribute named attr_name and attached to the object named name located at loc_id.
- [`document\hdf5\H5Rcreate_object`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20333) — H5Rcreate_object() creates a reference pointing to the object named name located at loc_id.
- [`document\hdf5\H5Rcreate_region`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20348) — H5Rcreate_region() creates the reference, ref_ptr, pointing to the region represented by space_id within the object named name located at loc_id.
- [`document\hdf5\H5Rdereference1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20364)
- [`document\hdf5\H5Rdereference2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20378)
- [`document\hdf5\H5Rdestroy`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20393)
- [`document\hdf5\H5Requal`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20405) — H5Requal() determines whether two references point to the same object, region or attribute.
- [`document\hdf5\H5Rget_attr_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20418) — H5Rget_attr_name() retrieves the attribute name for the attribute reference pointed to by ref_ptr.
- [`document\hdf5\H5Rget_file_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20432) — H5Rget_file_name() retrieves the file name for the object, region or attribute reference pointed to by ref_ptr.
- [`document\hdf5\H5Rget_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20446) — H5Rget_name() retrieves a name for the object identified by ref.\n loc_id is used to identify the file containing the reference.
- [`document\hdf5\H5Rget_obj_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20462) — H5Rget_obj_name() retrieves the object name for the object, region or attribute reference pointed to by ref_ptr.
- [`document\hdf5\H5Rget_obj_type1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20477)
- [`document\hdf5\H5Rget_obj_type2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20491) — Retrieves the type of object that an object reference points to
- [`document\hdf5\H5Rget_obj_type3`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20506) — Retrieves the type of object that an object reference points to
- [`document\hdf5\H5Rget_region`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20520) — H5Rget_region() creates a copy of the dataspace of the dataset pointed to by a region reference, ref, and defines a selection matching the selection pointed to by ref within the dataspace copy.
- [`document\hdf5\H5Rget_type`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20534) — Retrieves the type of a reference
- [`document\hdf5\H5Ropen_attr`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20546) — Opens the HDF5 attribute referenced
- [`document\hdf5\H5Ropen_attr_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20560)
- [`document\hdf5\H5Ropen_object`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20578) — Opens the HDF5 object referenced
- [`document\hdf5\H5Ropen_object_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20592)
- [`document\hdf5\H5Ropen_region`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20610) — H5Ropen_region() creates a copy of the dataspace of the dataset pointed to by a region reference, ref_ptr, and defines a selection matching the selection pointed to by ref_ptr within the dataspace copy.
- [`document\hdf5\H5Ropen_region_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20624)
- [`document\hdf5\H5resize_memory`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24552) — H5resize_memory() takes a pointer to an existing buffer and resizes the buffer to match the value in size.

### Convenience data and type operations

| Arguments | Meaning and use |
| --- | --- |
| `loc_id` | An open HDF5 object ID. Loc_id supplies the object relative to which a name is resolved; other IDs directly select a file, dataset, attribute or group. |
| `dset_name`, `name`, `path` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `type_id` | A datatype ID. Mem_type_id describes the in-memory representation separately from a dataset’s stored datatype. |
| `dims`, `rank` | A dataspace/selection: rank/dims describes shape, and start/stride/count/block defines a hyperslab. Mem_space_id and file_space_id map selected memory and file elements. |
| `buf` | Index kind, iteration order and position n select an object. An info structure or capacity-bounded buffer receives metadata/name; fields selects requested information. |
| `buffer`, `buf`, `lang_type`, `type_size`, `type_class`, `str`, `len`, `text` | Attribute/dataset data or a datatype’s textual description. A get/read buffer receives values; set/make takes source values. Type_size/type_class reports element information. |

- [`document\hdf5\H5LTdtype_to_text`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13826) — Creates a text description of an HDF5 datatype.
- [`document\hdf5\H5LTfind_dataset`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13854) — H5LTfind_dataset() determines whether a dataset named name exists in the group specified by loc_id.
- [`document\hdf5\H5LTget_dataset_info`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14110) — H5LTget_dataset_info() retrieves information about a dataset named dset_name attached to the object loc_id.
- [`document\hdf5\H5LTget_dataset_ndims`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14126) — H5LTget_dataset_ndims() gets the dimensionality of a dataset named dset_name exists attached to the object loc_id.
- [`document\hdf5\H5LTmake_dataset`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14140) — H5LTmake_dataset() creates and writes a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\hdf5\H5LTmake_dataset_char`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14157) — H5LTmake_dataset_char() creates and writes a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\hdf5\H5LTmake_dataset_double`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14173) — H5LTmake_dataset_double() creates and writes a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\hdf5\H5LTmake_dataset_float`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14189) — H5LTmake_dataset_float() creates and writes a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\hdf5\H5LTmake_dataset_int`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14205) — H5LTmake_dataset_int() creates and writes a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\hdf5\H5LTmake_dataset_long`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14221) — H5LTmake_dataset_long() creates and writes a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\hdf5\H5LTmake_dataset_short`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14237) — H5LTmake_dataset_short() creates and writes a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\hdf5\H5LTmake_dataset_string`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14253) — H5LTmake_dataset_string() creates and writes a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\hdf5\H5LTopen_file_image`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14267) — H5LTopen_file_image() opens the HDF5 file image that is located in system memory at the address indicated by buf_ptr of size buf_size.
- [`document\hdf5\H5LTpath_valid`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14281) — H5LTpath_valid() checks the validity of path relative to the identifier of an object, loc_id.
- [`document\hdf5\H5LTread_dataset`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14295) — H5LTread_dataset() reads a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\hdf5\H5LTread_dataset_char`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14310) — H5LTread_dataset_char() reads a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\hdf5\H5LTread_dataset_double`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14324) — H5LTread_dataset_double() reads a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\hdf5\H5LTread_dataset_float`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14338) — H5LTread_dataset_float() reads a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\hdf5\H5LTread_dataset_int`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14352) — H5LTread_dataset_int() reads a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\hdf5\H5LTread_dataset_long`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14366) — H5LTread_dataset_long() reads a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\hdf5\H5LTread_dataset_short`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14380) — H5LTread_dataset_short() reads a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\hdf5\H5LTread_dataset_string`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14394) — H5LTread_dataset_string() reads a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\hdf5\H5LTtext_to_dtype`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14615) — Creates an HDF5 datatype given a text description.

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)
