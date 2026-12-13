# Groups, links and objects

Groups, links and objects — the HDF5 library.

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\hdf5`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| HDF5 | [Help](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L39623) | Reading and writing hierarchical datasets, multidimensional arrays and metadata. |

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

- [`document\hdf5\H5Gclose`](../../docs/core_catalog/bindings/document.lm2#L42122)

  ------------------------------------------------------------------------- group_id cannot be used again until another H5Gcreate() or H5Gopen() is called on it.

  **Result:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Gclose`](../../docs/core_catalog/bindings/document.lm2#L42122):**

  ```lm2
  document\hdf5\hdf5\H5Gclose(input_group_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Failure to release a group with this call will result in
  resource leaks.

  Example
  H5F_examples.c mount

  -------------------------------------------------------------------------
  Function:    H5Gclose

  Purpose:     Closes the specified group. The group ID will no longer be
  valid for accessing the group.

  since: 1.0.0

  </details>

  **C implementation:** [H5G.c:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=en#line-866)

  Source: [H5G.c:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=en#line-855) · [H5Gpublic.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gpublic.h&lang=en#line-453) · [LMX adapter: document.lm2:42114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42114)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d2f9e5524f967dee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gclose_async`](../../docs/core_catalog/bindings/document.lm2#L44923)

  ------------------------------------------------------------------------- Function: H5Gclose_async

  **Result:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Gclose_async`](../../docs/core_catalog/bindings/document.lm2#L44923):**

  ```lm2
  document\hdf5\hdf5\H5Gclose_async(input_app_file input_app_func input_app_line input_group_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Asynchronous version of H5Gclose

  </details>

  **C implementation:** [H5G.c:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=en#line-896)

  Source: [H5G.c:886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=en#line-886) · [H5Gpublic.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gpublic.h&lang=en#line-488) · [LMX adapter: document.lm2:44905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44905)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3b1f9db2faaf8c19).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gcreate1`](../../docs/core_catalog/bindings/document.lm2#L50595)

  ------------------------------------------------------------------------- H5Gcreate1() creates a new group with the specified name at the specified location, `loc_id.` `loc_id` may be a file, group, dataset, named datatype or attribute. If an attribute, dataset, or named datatype is specified for `loc_id` then the group will be created at the location where the attribute, dataset, or named datatype is attached. The name, name, must not already be taken by some other object and all parent groups must already exist.

  **Result:** \hid_t{group}

  Success:	The object ID of a new, empty group open for
  writing.  Call H5Gclose() when finished with
  the group.

  Failure:	H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Gcreate1`](../../docs/core_catalog/bindings/document.lm2#L50595):**

  ```lm2
  document\hdf5\hdf5\H5Gcreate1(input_loc_id input_name input_size_hint)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  name can be a relative path based at `loc_id` or an absolute
  path from the root of the file. Use of this function requires that
  any intermediate groups specified in the path already exist.

  The length of a group name, or of the name of any object within a
  group, is not limited.

  size_hint is a hint for the number of bytes to reserve to store
  the names which will be eventually added to the new group. This
  value must be between 0 and UINT32_MAX (inclusive). If this
  parameter is zero, a default value will be used.

  The return value is a group identifier for the open group. This
  group identifier should be closed by calling H5Gclose() when it is
  no longer needed.

  See H5Gcreate_anon() for a discussion of the differences between
  H5Gcreate1() and H5Gcreate_anon().

  Example
  H5F_examples.c mount

  1.8.0 Function H5Gcreate() renamed to H5Gcreate1() and deprecated
  in this release.

  -------------------------------------------------------------------------
  Function:	H5Gcreate1

  Purpose:	Creates a new group relative to LOC_ID and gives it the
  specified NAME.  The group is opened for write access
  and it's object ID is returned.

  The SIZE_HINT parameter specifies how much file space to reserve
  to store the names that will appear in this group. This number
  must be less than or equal to UINT32_MAX. If zero is supplied
  for the SIZE_HINT then a default size is chosen.

  Note:	Deprecated in favor of H5Gcreate2

  deprecated: This function is deprecated in favor of H5Gcreate2().

  since: 1.0.0

  </details>

  **C implementation:** [H5Gdeprec.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=en#line-153)

  Source: [H5Gdeprec.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=en#line-130) · [H5Gpublic.h:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gpublic.h&lang=en#line-591) · [LMX adapter: document.lm2:50579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50579)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_23ceeab0dbfb0cbe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gcreate2`](../../docs/core_catalog/bindings/document.lm2#L49619)

  ------------------------------------------------------------------------- H5Gcreate2() creates a new group in a file. After a group has been created, links to datasets and to other groups can be added.

  **Result:** \hid_t{group}

  Success:    The object ID of a new, empty group open for
  writing.  Call H5Gclose() when finished with
  the group.

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Gcreate2`](../../docs/core_catalog/bindings/document.lm2#L49619):**

  ```lm2
  document\hdf5\hdf5\H5Gcreate2(input_loc_id input_name input_lcpl_id input_gcpl_id input_gapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The `loc_id` and `name` parameters specify where the group
  is located. `loc_id` may be a file, group, dataset, named
  datatype or attribute in the file. If an attribute, dataset,
  or named datatype is specified for `loc_id` then the group
  will be created at the location where the attribute, dataset,
  or named datatype is attached. `name` is the link to the group;
  name may be either an absolute path in the file (the links
  from the root group to the new group) or a relative path from
  loc_id (the link(s) from the group specified by `loc_id`
  to the new group).

  lcpl_id, `gcpl_id`, and `gapl_id` are property list
  identifiers. These property lists govern how the link to the
  group is created, how the group is created, and how the group
  can be accessed in the future, respectively. #H5P_DEFAULT can
  be passed in if the default properties are appropriate for
  these property lists. Currently, there are no APIs for the
  group access property list; use #H5P_DEFAULT.

  The group identifier should be closed by H5Gclose() when access
  is no longer required to prevent resource leaks.

  -------------------------------------------------------------------------
  Function:    H5Gcreate2

  Purpose:     Creates a new group relative to LOC_ID, giving it the
  specified creation property list GCPL_ID and access
  property list GAPL_ID.  The link to the new group is
  created with the LCPL_ID.

  Usage:       H5Gcreate2(loc_id, char *name, lcpl_id, gcpl_id, gapl_id)
  hid_t loc_id;	  IN: File or group identifier
  const char *name; IN: Absolute or relative name of the new group
  hid_t lcpl_id;	  IN: Property list for link creation
  hid_t gcpl_id;	  IN: Property list for group creation
  hid_t gapl_id;	  IN: Property list for group access

  since: 1.8.0

  see: H5Gopen2()

  </details>

  **C implementation:** [H5G.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=en#line-222)

  Source: [H5G.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=en#line-198) · [H5Gpublic.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gpublic.h&lang=en#line-74) · [LMX adapter: document.lm2:49601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-49601)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a202d5f52b92edb7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gcreate_anon`](../../docs/core_catalog/bindings/document.lm2#L42260)

  ------------------------------------------------------------------------- H5Gcreate1() does not provide for the use of custom property lists; H5Gcreate1() always uses default properties.

  **Result:** Success:    The object ID of a new, empty group open for
  writing. Call H5Gclose() when finished with
  the group.

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Gcreate_anon`](../../docs/core_catalog/bindings/document.lm2#L42260):**

  ```lm2
  document\hdf5\hdf5\H5Gcreate_anon(input_loc_id input_gcpl_id input_gapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ------------------------------------------------------------------------- H5Gcreate1() does not provide for the use of custom property lists; H5Gcreate1() always uses default properties. H5Gcreate_anon() neither provides the new group's name nor links it into the HDF5 file structure; those actions must be performed separately through a call to H5Olink(), which offers greater control over linking. H5Gcreate_anon() does not directly provide a hint mechanism for the group's heap size. Comparable information can be included in the group creation property list `gcpl_id` through a H5Pset_local_heap_size_hint() call.

  A group created with this function should be closed with
  H5Gclose() when the group is no longer needed so that resource
  leaks will not develop.

  -------------------------------------------------------------------------
  Function:    H5Gcreate_anon

  Purpose:     Creates a new group relative to LOC_ID, giving it the
  specified creation property list GCPL_ID and access
  property list GAPL_ID.

  The resulting ID should be linked into the file with
  H5Olink or it will be deleted when closed.

  Given the default setting, H5Gcreate_anon() followed by
  H5Olink() will have the same function as H5Gcreate2().

  Usage:       H5Gcreate_anon(loc_id, char *name, gcpl_id, gapl_id)
  hid_t loc_id;	  IN: File or group identifier
  const char *name; IN: Absolute or relative name of the new group
  hid_t gcpl_id;	  IN: Property list for group creation
  hid_t gapl_id;	  IN: Property list for group access

  Example:     To create missing groups "A" and "B01" along the given path "/A/B01/grp"
  hid_t create_id = H5Pcreate(H5P_GROUP_CREATE);
  int   status = H5Pset_create_intermediate_group(create_id, true);
  hid_t gid = H5Gcreate_anon(file_id, "/A/B01/grp", create_id, H5P_DEFAULT);

  see: H5Olink(), H5Gcreate()

  since: 1.8.0

  </details>

  **C implementation:** [H5G.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=en#line-314)

  Source: [H5G.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=en#line-281) · [H5Gpublic.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gpublic.h&lang=en#line-134) · [LMX adapter: document.lm2:42245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42245)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c8deb8692e0644a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gcreate_async`](../../docs/core_catalog/bindings/document.lm2#L44652)

  ------------------------------------------------------------------------- Function: H5Gcreate_async

  **Result:** Success:    A group ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Gcreate_async`](../../docs/core_catalog/bindings/document.lm2#L44652):**

  ```lm2
  document\hdf5\hdf5\H5Gcreate_async(input_app_file input_app_func input_app_line input_loc_id input_name input_lcpl_id input_gcpl_id input_gapl_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Asynchronous version of H5Gcreate

  </details>

  **C implementation:** [H5G.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=en#line-247)

  Source: [H5G.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=en#line-236) · [H5Gpublic.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gpublic.h&lang=en#line-127) · [LMX adapter: document.lm2:44624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44624)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5522145850a8a69b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gflush`](../../docs/core_catalog/bindings/document.lm2#L42130)

  ------------------------------------------------------------------------- Function: H5Gflush

  **Result:** Non-negative on success, negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Gflush`](../../docs/core_catalog/bindings/document.lm2#L42130):**

  ```lm2
  document\hdf5\hdf5\H5Gflush(input_group_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Flushes all buffers associated with a group to disk.

  </details>

  **C implementation:** [H5G.c:956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=en#line-956)

  Source: [H5G.c:946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=en#line-946) · [H5Gpublic.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gpublic.h&lang=en#line-428) · [LMX adapter: document.lm2:42114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42114)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_338be3e10d833781).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_comment`](../../docs/core_catalog/bindings/document.lm2#L50773)

  ------------------------------------------------------------------------- bufsize. Otherwise returns a negative value.

  **Result:** Returns the number of characters in the comment, counting the `NULL`
  terminator, if successful; the value returned may be larger than

  **Call shape [`H5Gget_comment`](../../docs/core_catalog/bindings/document.lm2#L50773):**

  ```lm2
  document\hdf5\hdf5\H5Gget_comment(input_loc_id input_name input_bufsize input_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Gget_comment() retrieves the comment for the object specified
  by `loc_id` and `name.` The comment is returned in the buffer \p
  buf.

  loc_id can specify any object in the file. name can be one of the
  following:
  The name of the object relative to `loc_id`
  An absolute name of the object, starting from \c /, the file's
  root group
  A dot (`.`), if `loc_id` fully specifies the object

  \details_namelen{comment,H5Gget_comment}

  If an object does not have a comment, the empty string is returned
  in comment.

  1.8.0 Function deprecated in this release.

  deprecated: This function is deprecated in favor of the function
  H5Oget_comment().

  since: 1.0.0

  </details>

  **C implementation:** [H5Gdeprec.c:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=en#line-764)

  Source: [H5Gpublic.h:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gpublic.h&lang=en#line-933) · [LMX adapter: document.lm2:50756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50756) · [H5Gpublic.h:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gpublic.h&lang=en#line-974) · [LMX adapter: document.lm2:50756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50756)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c8dee9ba7f8749c3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L42110)

  ------------------------------------------------------------------------- Function: H5Gget_create_plist

  **Result:** Success:    ID for a copy of the group creation
  property list.  The property list ID should be
  released by calling H5Pclose().

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Gget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L42110):**

  ```lm2
  document\hdf5\hdf5\H5Gget_create_plist(input_group_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Returns a copy of the group creation property list.

  </details>

  **C implementation:** [H5G.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=en#line-502)

  Source: [H5G.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=en#line-488) · [H5Gpublic.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gpublic.h&lang=en#line-247) · [LMX adapter: document.lm2:42101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42101)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4a7a2d0c585b3230).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_info`](../../docs/core_catalog/bindings/document.lm2#L53066)

  ------------------------------------------------------------------------- H5Gget_info() retrieves information about the group at location specified by `loc_id.` The information is returned in the `ginfo.`

  **Result:** \hid_t{group}

  **Call shape [`H5Gget_info`](../../docs/core_catalog/bindings/document.lm2#L53066):**

  ```lm2
  document\hdf5\hdf5\H5Gget_info(input_loc_id input_ginfo)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ginfo is an H5G_info_t struct and is defined (in H5Gpublic.h)
  as follows:

  this H5G_info_t_snip
  Possible values of `storage_type` are:
  \storage_type

  since: 1.8.0

  </details>

  **C implementation:** [H5G.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=en#line-584)

  Source: [H5Gpublic.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gpublic.h&lang=en#line-249) · [LMX adapter: document.lm2:53055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53055) · [H5Gpublic.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gpublic.h&lang=en#line-273) · [LMX adapter: document.lm2:53055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53055)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ea2a01d51de53f05).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_info_async`](../../docs/core_catalog/bindings/document.lm2#L45246)

  **Call shape [`H5Gget_info_async`](../../docs/core_catalog/bindings/document.lm2#L45246):**

  ```lm2
  document\hdf5\hdf5\H5Gget_info_async(input_app_file input_app_func input_app_line input_loc_id input_ginfo input_es_id)
  ```

  **C implementation:** [H5G.c:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=en#line-608)

  Source: [H5Gpublic.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gpublic.h&lang=en#line-284) · [LMX adapter: document.lm2:45227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45227) · [H5Gpublic.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gpublic.h&lang=en#line-501) · [LMX adapter: document.lm2:45227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45227)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_01e6fdfaf42ef8d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_info_by_idx`](../../docs/core_catalog/bindings/document.lm2#L47972)

  ------------------------------------------------------------------------- The size of the object name if successful, or 0 if no name is associated with the group identifier, or negative value, if failure occurred

  **Result:** Returns

  **Call shape [`H5Gget_info_by_idx`](../../docs/core_catalog/bindings/document.lm2#L47972):**

  ```lm2
  document\hdf5\hdf5\H5Gget_info_by_idx(input_loc_id input_group_name input_idx_type input_order input_n input_ginfo input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Gget_info_by_idx() retrieves the same information
  about a group as retrieved by the function H5Gget_info(),
  but the means of identifying the group differs; the group is
  identified by position in an index rather than by name.

  loc_id and `group_name` specify the group containing
  the group for which information is sought. The groups in \p
  group_name are indexed by `idx_type`; the group for which
  information is retrieved is identified in that index by index
  order, `order`, and index position, `n.`

  If `loc_id` specifies the group containing the group for
  which information is queried, `group_name` can be a dot (.).

  Valid values for `index_type` are as follows:

  The order in which the index is to be examined, as specified
  by `order`, can be one of the following:

  since: 1.8.0

  </details>

  **C implementation:** [H5G.c:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=en#line-797)

  Source: [H5Gpublic.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gpublic.h&lang=en#line-339) · [LMX adapter: document.lm2:47951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47951) · [H5Gpublic.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gpublic.h&lang=en#line-382) · [LMX adapter: document.lm2:47951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47951)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8caf8fb6364d513f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_info_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L43977)

  **Call shape [`H5Gget_info_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L43977):**

  ```lm2
  document\hdf5\hdf5\H5Gget_info_by_idx_async(input_app_file input_app_func input_app_line input_loc_id input_group_name input_idx_type input_order input_n input_ginfo input_lapl_id input_es_id)
  ```

  **C implementation:** [H5G.c:823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=en#line-823)

  Source: [H5Gpublic.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gpublic.h&lang=en#line-394) · [LMX adapter: document.lm2:43948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43948) · [H5Gpublic.h:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gpublic.h&lang=en#line-503) · [LMX adapter: document.lm2:43948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43948)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9d0a946e3b76f25e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_info_by_name`](../../docs/core_catalog/bindings/document.lm2#L50136)

  ------------------------------------------------------------------------- H5Gget_info_by_name() retrieves information about the group `name` at location specified by `loc_id.` The information is returned in the `ginfo` struct.

  **Result:** \herr_t

  **Call shape [`H5Gget_info_by_name`](../../docs/core_catalog/bindings/document.lm2#L50136):**

  ```lm2
  document\hdf5\hdf5\H5Gget_info_by_name(input_loc_id input_name input_ginfo input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `loc_id` specifies the group for which information is queried,
  then the group's `name` can be a dot (.).

  ginfo is an H5G_info_t struct and is defined (in H5Gpublic.h)
  as follows:

  this H5G_info_t_snip
  Possible values of `storage_type` are:
  \storage_type

  since: 1.8.0

  </details>

  **C implementation:** [H5G.c:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=en#line-690)

  Source: [H5Gpublic.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gpublic.h&lang=en#line-290) · [LMX adapter: document.lm2:50120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50120) · [H5Gpublic.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gpublic.h&lang=en#line-320) · [LMX adapter: document.lm2:50120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50120)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a6f8ac064e12f01f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_info_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L44680)

  **Call shape [`H5Gget_info_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L44680):**

  ```lm2
  document\hdf5\hdf5\H5Gget_info_by_name_async(input_app_file input_app_func input_app_line input_loc_id input_name input_ginfo input_lapl_id input_es_id)
  ```

  **C implementation:** [H5G.c:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=en#line-714)

  Source: [H5Gpublic.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gpublic.h&lang=en#line-331) · [LMX adapter: document.lm2:44657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44657) · [H5Gpublic.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gpublic.h&lang=en#line-502) · [LMX adapter: document.lm2:44657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44657)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_22a0137a7fe8cf11).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_linkval`](../../docs/core_catalog/bindings/document.lm2#L50791)

  ------------------------------------------------------------------------- H5Gget_linkval() returns up to size characters of the name of the object that the symbolic link name points to.

  **Result:** \herr_t

  **Call shape [`H5Gget_linkval`](../../docs/core_catalog/bindings/document.lm2#L50791):**

  ```lm2
  document\hdf5\hdf5\H5Gget_linkval(input_loc_id input_name input_size input_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The parameter `loc_id` is a file or group identifier.

  The parameter `name` must be a symbolic link pointing to the
  desired object and must be defined relative to `loc_id.`

  If size is smaller than the size of the returned object name, then
  the name stored in the buffer value will not be `NULL` terminated.

  This function fails if `name` is not a symbolic link. The presence
  of a symbolic link can be tested by passing zero for `size` and \p
  NULL for value.

  This function should be used only after H5Lget_info1() (or the
  deprecated function H5Gget_objinfo()) has been called to verify that
  name is a symbolic link.

  1.8.0 Function deprecated in this release.

  deprecated: This function is deprecated in favor of the function H5Lget_val().

  since: 1.0.0

  </details>

  **C implementation:** [H5Gdeprec.c:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=en#line-645)

  Source: [H5Gpublic.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gpublic.h&lang=en#line-851) · [LMX adapter: document.lm2:50777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50777) · [H5Gpublic.h:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gpublic.h&lang=en#line-890) · [LMX adapter: document.lm2:50777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50777)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ba06defebc688141).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_num_objs`](../../docs/core_catalog/bindings/document.lm2#L54024)

  ------------------------------------------------------------------------- H5Gget_num_objs() returns number of objects in a group. Group is specified by its identifier `loc_id.` If a file identifier is passed in, then the number of objects in the root group is returned.

  **Result:** \herr_t

  **Call shape [`H5Gget_num_objs`](../../docs/core_catalog/bindings/document.lm2#L54024):**

  ```lm2
  document\hdf5\hdf5\H5Gget_num_objs(input_loc_id input_num_objs)
  ```

  <a id="worked-capi_f147a8cc077a493b"></a>
  **LMX example · `H5Gget_num_objs`**

  Check the HDF5 status after `H5Gget_num_objs`.

  ```lm2
  document\hdf5\hdf5\herr_t: status := document\hdf5\hdf5\H5Gget_num_objs(loc_id num_objs)
  int: failed := status < 0
  ```

  Negative values indicate an error. Zero and positive values pass this check.

  <details>
  <summary>Details from the library documentation</summary>

  1.8.0 Function deprecated in this release.

  deprecated: This function is deprecated in favor of the function H5Gget_info().

  since: 1.6.0

  </details>

  **C implementation:** [H5Gdeprec.c:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=en#line-901)

  Source: [H5Gpublic.h:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gpublic.h&lang=en#line-1044) · [LMX adapter: document.lm2:54013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54013) · [H5Gpublic.h:1066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gpublic.h&lang=en#line-1066) · [LMX adapter: document.lm2:54013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54013)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f147a8cc077a493b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_objinfo`](../../docs/core_catalog/bindings/document.lm2#L50082)

  ------------------------------------------------------------------------- H5Gget_objinfo() returns information about the specified object through the `statbuf` argument.

  **Result:** \herr_t

  **Upstream example:**

  ```c
           H5Gget_objinfo (loc_id name  ...)
           H5Gget_objinfo (obj_id .     ...)
  ```

  **Call shape [`H5Gget_objinfo`](../../docs/core_catalog/bindings/document.lm2#L50082):**

  ```lm2
  document\hdf5\hdf5\H5Gget_objinfo(input_loc_id input_name input_follow_link input_statbuf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A file or group identifier, `loc_id`, and an object name, `name`,
  relative to `loc_id`, are commonly used to specify the
  object. However, if the object identifier is already known to the
  application, an alternative approach is to use that identifier, \c
  obj_id, in place of `loc_id`, and a dot (`.`) in place of \p
  name. Thus, the alternative versions of the first portion of an
  H5Gget_objinfo() call would be as follows:

  If the object is a symbolic link and follow_link is zero (0), then
  the information returned describes the link itself; otherwise the
  link is followed and the information returned describes the object
  to which the link points. If `follow_link` is non-zero but the
  final symbolic link is dangling (does not point to anything), then
  an error is returned. The `statbuf` fields are undefined for an
  error. The existence of an object can be tested by calling this
  function with a `NULL` `statbuf.`

  H5Gget_objinfo() fills in the following data structure (defined in
  H5Gpublic.h):
  this H5G_stat_t_snip

  where `H5O_stat_t` (defined in H5Opublic.h) is:
  H5Opublic.h H5O_stat_t_snip

  1.8.0 Function deprecated in this release.
  1.6.1 Two new fields were added to the `H5G_stat_t` struct in
  this release.

  deprecated: This function is deprecated in favor of the functions H5Oget_info()
  and H5Lget_info1().

  attention: Some systems will be able to record the time accurately but unable
  to retrieve the correct time; such systems (e.g., Irix64) will
  report an `mtime` value of 0 (zero).

  since: 1.0.0

  </details>

  **C implementation:** [H5Gdeprec.c:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=en#line-951)

  Source: [H5Gpublic.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gpublic.h&lang=en#line-1067) · [LMX adapter: document.lm2:50067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50067) · [H5Gpublic.h:1125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gpublic.h&lang=en#line-1125) · [LMX adapter: document.lm2:50067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50067)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_62d60893cf89d534).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_objname_by_idx`](../../docs/core_catalog/bindings/document.lm2#L52013)

  ------------------------------------------------------------------------- H5Gget_objname_by_idx() returns the name of the object specified by the index `idx` in the group `loc_id.`

  **Result:** Returns the size of the object name if successful, or 0 if no name is
  associated with the group identifier. Otherwise returns a negative
  value.

  **Call shape [`H5Gget_objname_by_idx`](../../docs/core_catalog/bindings/document.lm2#L52013):**

  ```lm2
  document\hdf5\hdf5\H5Gget_objname_by_idx(input_loc_id input_idx input_name input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The group is specified by a group identifier `loc_id.` If
  preferred, a file identifier may be passed in `loc_id`; that file's
  root group will be assumed.

  idx is the transient index used to iterate through the objects in
  the group. The value of `idx` is any nonnegative number less than
  the total number of objects in the group, which is returned by the
  function H5Gget_num_objs(). Note that this is a transient index; an
  object may have a different index each time a group is opened.

  The object name is returned in the user-specified buffer `name.`

  If the size of the provided buffer `name` is less or equal the
  actual object name length, the object name is truncated to
  {max_size - 1} characters.

  Note that if the size of the object's name is unknown, a preliminary
  call to H5Gget_objname_by_idx() with `name` set to `NULL` will
  return the length of the object's name. A second call to
  H5Gget_objname_by_idx() can then be used to retrieve the actual
  name.

  1.8.0 Function deprecated in this release.

  deprecated: This function is deprecated in favor of the function H5Lget_name_by_idx().

  since: 1.6.0

  </details>

  **C implementation:** [H5Gdeprec.c:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=en#line-1189)

  Source: [H5Gpublic.h:1126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gpublic.h&lang=en#line-1126) · [LMX adapter: document.lm2:51998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51998) · [H5Gpublic.h:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gpublic.h&lang=en#line-1172) · [LMX adapter: document.lm2:51998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51998)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_254da4d712dd8857).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_objtype_by_idx`](../../docs/core_catalog/bindings/document.lm2#L51781)

  ------------------------------------------------------------------------- H5Gget_objtype_by_idx() returns the type of the object specified by the index `idx` in the group `loc_id.`

  **Result:** Returns the type of the object if successful. Otherwise returns a
  negative value.

  Success:        H5G_GROUP(1), H5G_DATASET(2), H5G_TYPE(3)
  Failure:	H5G_UNKNOWN

  -------------------------------------------------------------------------

  **Call shape [`H5Gget_objtype_by_idx`](../../docs/core_catalog/bindings/document.lm2#L51781):**

  ```lm2
  document\hdf5\hdf5\H5Gget_objtype_by_idx(input_loc_id input_idx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The group is specified by a group identifier `loc_id.` If
  preferred, a file identifier may be passed in `loc_id`; that file's
  root group will be assumed.

  idx is the transient index used to iterate through the objects in
  the group. This parameter is described in more detail in the
  discussion of H5Gget_objname_by_idx().

  1.8.0 Function deprecated in this release.
  1.6.0 The function return type changed from `int` to the enumerated
  type `H5G_obj_t`.

  -------------------------------------------------------------------------
  Function:	H5Gget_objtype_by_idx

  Purpose:     Returns the type of objects in the group by giving index.

  Note:	Deprecated in favor of H5Lget_info/H5Oget_info

  deprecated: This function is deprecated in favor of the function H5Oget_info().

  note: As of 1.12.0, H5Gget_objtype_by_idx() returns the type of the object
  that the link points to, but it has been deprecated for H5Oget_info().
  Previous behavior for this function returned H5G_LINK for any link type.
  To get the link type, an application may use H5Lget_info_by_idx()
  instead.

  since: 1.6.0

  </details>

  **C implementation:** [H5Gdeprec.c:1251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=en#line-1251)

  Source: [H5Gdeprec.c:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=en#line-1238) · [H5Gpublic.h:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gpublic.h&lang=en#line-1173) · [LMX adapter: document.lm2:51769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51769)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d64dfa0509057260).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Giterate`](../../docs/core_catalog/bindings/document.lm2#L50519)

  ------------------------------------------------------------------------- H5Giterate() iterates over the members of name in the file or group specified with `loc_id.` For each object in the group, the \p op_data and some additional information, specified below, are passed to the operator function.

  **Result:** \herr_t

  Success:    The return value of the first operator that
  returns non-zero, or zero if all members were
  processed with no operator returning non-zero.

  Failure:    Negative if something goes wrong within the
  library, or the negative value returned by one
  of the operators.

  -------------------------------------------------------------------------

  **Call shape [`H5Giterate`](../../docs/core_catalog/bindings/document.lm2#L50519):**

  ```lm2
  document\hdf5\hdf5\H5Giterate(input_loc_id input_name input_idx input_op input_op_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ------------------------------------------------------------------------- H5Giterate() iterates over the members of name in the file or group specified with `loc_id.` For each object in the group, the \p op_data and some additional information, specified below, are passed to the operator function.

  The iteration begins with the `idx` object in the group and the next element to be processed by the operator is returned in `idx.` If `idx` is NULL, then the iterator starts at the first group member; since no stopping point is returned in this case, the iterator cannot be restarted if one of the calls to its operator returns non-zero. H5Giterate() does not recursively follow links into subgroups of the specified group.

  The prototype for `H5G_iterate_t` is:
  this H5G_iterate_t_snip

  The operation receives the group identifier for the group being
  iterated over, `group`, the name of the current object within
  the group, `name`, and the pointer to the operator data
  passed into H5Giterate(), `op_data.`

  The return values from an operator are:
  Zero causes the iterator to continue, returning zero when all
  group members have been processed.
  Positive causes the iterator to immediately return that positive
  value, indicating short-circuit success. The iterator can be
  restarted at the next group member.
  Negative causes the iterator to immediately return that value,
  indicating failure. The iterator can be restarted at the next
  group member.

  H5Giterate() assumes that the membership of the group identified by
  name remains unchanged through the iteration. If the membership
  changes during the iteration, the function's behavior is undefined.

  H5Giterate() is not recursive. In particular, if a member of `name`
  is found to be a group, call it `subgroup_a`, H5Giterate() does not
  examine the members of `subgroup_a.` When recursive iteration is
  required, the application must handle the recursion, explicitly
  calling H5Giterate() on discovered subgroups.

  1.8.0 Function deprecated in this release.

  -------------------------------------------------------------------------
  Function:    H5Giterate

  Purpose:     Iterates over the entries of a group.  The LOC_ID and NAME
  identify the group over which to iterate and IDX indicates
  where to start iterating (zero means at the beginning).	 The
  OPERATOR is called for each member and the iteration
  continues until the operator returns non-zero or all members
  are processed. The operator is passed a group ID for the
  group being iterated, a member name, and OP_DATA for each
  member.

  NOTE:        Deprecated in favor of H5Literate

  deprecated: This function is deprecated in favor of the function
  H5Literate1().

  warning: Adding or removing members to the group during iteration
  will lead to undefined behavior.

  \callback_note

  since: 1.0.0

  </details>

  **C implementation:** [H5Gdeprec.c:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=en#line-839)

  Source: [H5Gdeprec.c:814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=en#line-814) · [H5Gpublic.h:975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gpublic.h&lang=en#line-975) · [LMX adapter: document.lm2:50498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50498)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0666dddd4499cee7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Glink`](../../docs/core_catalog/bindings/document.lm2#L46282)

  ------------------------------------------------------------------------- H5Glink() creates a new name for an object that has some current name, possibly one of many names it currently has.

  **Result:** \herr_t

  **Call shape [`H5Glink`](../../docs/core_catalog/bindings/document.lm2#L46282):**

  ```lm2
  document\hdf5\hdf5\H5Glink(input_cur_loc_id input_type input_cur_name input_new_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `link_type` is #H5G_LINK_HARD, then `cur_name` must specify
  the name of an existing object and both names are interpreted
  relative to `cur_loc_id`, which is either a file identifier or a
  group identifier.

  If `link_type` is #H5G_LINK_SOFT, then `cur_name` can be anything
  and is interpreted at lookup time relative to the group which
  contains the final component of `new_name.` For instance, if \p
  cur_name is \TText{./foo}, `new_name` is \TText{./x/y/bar}, and a
  request is made for \TText{./x/y/bar}, then the actual object looked
  up is \TText{./x/y/./foo}.

  1.8.0 Function deprecated in this release.

  -------------------------------------------------------------------------
  Function:	H5Glink

  Purpose:	Creates a link between two existing objects.  The new
  APIs to do this are H5Lcreate_hard and H5Lcreate_soft.

  -------------------------------------------------------------------------

  deprecated: This function is deprecated.

  since: 1.0.0

  </details>

  **C implementation:** [H5Gdeprec.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=en#line-296)

  Source: [H5Gdeprec.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=en#line-287) · [H5Gpublic.h:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gpublic.h&lang=en#line-669) · [LMX adapter: document.lm2:46268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46268)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d3314fbbfce62dfc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Glink2`](../../docs/core_catalog/bindings/document.lm2#L47613)

  ------------------------------------------------------------------------- H5Glink2() creates a new name for an object that has some current name, possibly one of many names it currently has.

  **Result:** \herr_t

  **Call shape [`H5Glink2`](../../docs/core_catalog/bindings/document.lm2#L47613):**

  ```lm2
  document\hdf5\hdf5\H5Glink2(input_cur_loc_id input_cur_name input_type input_new_loc_id input_new_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `link_type` is #H5G_LINK_HARD, then `cur_name` must specify the
  name of an existing object and both names are interpreted relative
  to `cur_loc_id` and `new_loc_id`, respectively, which are either
  file identifiers or group identifiers.

  If `link_type` is #H5G_LINK_SOFT, then `cur_name` can be anything
  and is interpreted at lookup time relative to the group which
  contains the final component of `new_name.` For instance, if \p
  current_name is \TText{./foo}, `new_name` is \TText{./x/y/bar}, and a
  request is made for \TText{./x/y/bar}, then the actual object looked
  up is \TText{./x/y/./foo}.

  1.8.0 Function deprecated in this release.

  -------------------------------------------------------------------------
  Function:	H5Glink2

  Purpose:	Creates a link between two existing objects.  The new
  APIs to do this are H5Lcreate_hard and H5Lcreate_soft.

  -------------------------------------------------------------------------

  deprecated: This function is deprecated.

  since: 1.6.0

  </details>

  **C implementation:** [H5Gdeprec.c:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=en#line-383)

  Source: [H5Gdeprec.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=en#line-374) · [H5Gpublic.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gpublic.h&lang=en#line-706) · [LMX adapter: document.lm2:47597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47597)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3c58649aa1468300).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gmove`](../../docs/core_catalog/bindings/document.lm2#L48421)

  ------------------------------------------------------------------------- H5Gmove() renames an object within an HDF5 file. The original name, src_name, is unlinked from the group graph and the new name, \p dst_name, is inserted as an atomic operation. Both names are interpreted relative to `loc_id`, which is either a file or a group identifier.

  **Result:** \herr_t

  **Call shape [`H5Gmove`](../../docs/core_catalog/bindings/document.lm2#L48421):**

  ```lm2
  document\hdf5\hdf5\H5Gmove(input_src_loc_id input_src_name input_dst_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  UG.

  1.8.0 Function deprecated in this release.

  -------------------------------------------------------------------------
  Function:	H5Gmove

  Purpose:	Moves and renames a link.  The new API to do this is H5Lmove.

  -------------------------------------------------------------------------

  deprecated: This function is deprecated.

  attention: Exercise care in moving groups as it is possible to render data in
  a file inaccessible with H5Gmove(). See The Group Interface in the
  since: 1.0.0

  </details>

  **C implementation:** [H5Gdeprec.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=en#line-477)

  Source: [H5Gdeprec.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=en#line-469) · [H5Gpublic.h:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gpublic.h&lang=en#line-745) · [LMX adapter: document.lm2:48407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48407)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3ff7677a556ddc9b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gmove2`](../../docs/core_catalog/bindings/document.lm2#L49464)

  ------------------------------------------------------------------------- H5Gmove2() renames an object within an HDF5 file. The original name, src_name, is unlinked from the group graph and the new name, \p dst_name, is inserted as an atomic operation.

  **Result:** \herr_t

  **Call shape [`H5Gmove2`](../../docs/core_catalog/bindings/document.lm2#L49464):**

  ```lm2
  document\hdf5\hdf5\H5Gmove2(input_src_loc_id input_src_name input_dst_loc_id input_dst_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  src_name and `dst_name` are interpreted relative to \p
  src_loc_id and `dst_loc_id`, respectively, which are either file or
  group identifiers.

  UG.

  1.8.0 Function deprecated in this release.

  -------------------------------------------------------------------------
  Function:	H5Gmove2

  Purpose:	Moves and renames a link.  The new API to do this is H5Lmove.

  -------------------------------------------------------------------------

  deprecated: This function is deprecated.

  attention: Exercise care in moving groups as it is possible to render data in
  a file inaccessible with H5Gmove2(). See The Group Interface in the
  since: 1.6.0

  </details>

  **C implementation:** [H5Gdeprec.c:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=en#line-521)

  Source: [H5Gdeprec.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=en#line-513) · [H5Gpublic.h:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gpublic.h&lang=en#line-775) · [LMX adapter: document.lm2:49449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-49449)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f0b156dbfbeba172).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gopen1`](../../docs/core_catalog/bindings/document.lm2#L47384)

  ------------------------------------------------------------------------- H5Gopen1() opens an existing group, `name`, at the location specified by `loc_id.`

  **Result:** \hid_t{group}

  Success:	Object ID of the group.

  Failure:	H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Gopen1`](../../docs/core_catalog/bindings/document.lm2#L47384):**

  ```lm2
  document\hdf5\hdf5\H5Gopen1(input_loc_id input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Gopen1() returns a group identifier for the group that was
  opened. This group identifier should be released by calling
  H5Gclose() when it is no longer needed.

  1.8.0 The function H5Gopen() was renamed to H5Gopen1()
  and deprecated in this release.

  -------------------------------------------------------------------------
  Function:	H5Gopen1

  Purpose:	Opens an existing group for modification.  When finished,
  call H5Gclose() to close it and release resources.

  Note:	Deprecated in favor of H5Gopen2

  deprecated: This function is deprecated in favor of H5Gopen2().

  since: 1.0.0

  </details>

  **C implementation:** [H5Gdeprec.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=en#line-248)

  Source: [H5Gdeprec.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=en#line-233) · [H5Gpublic.h:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gpublic.h&lang=en#line-642) · [LMX adapter: document.lm2:47348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47348)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_12eb516bfe67fca8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gopen2`](../../docs/core_catalog/bindings/document.lm2#L49306)

  ------------------------------------------------------------------------- H5Gopen2() opens an existing group, `name`, at the location specified by `loc_id.`

  **Result:** \hid_t{group}

  Success:    Object ID of the group

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Gopen2`](../../docs/core_catalog/bindings/document.lm2#L49306):**

  ```lm2
  document\hdf5\hdf5\H5Gopen2(input_loc_id input_name input_gapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  With default settings, H5Gopen2() provides similar functionality
  to that provided by H5Gopen(). The only difference is that
  H5Gopen2() can provide a group access property list, `gapl_id.`

  H5Gopen2() returns a group identifier for the group that was
  opened. This group identifier should be released by H5Gclose()
  when it is no longer needed to prevent resource leaks.

  -------------------------------------------------------------------------
  Function:    H5Gopen2

  Purpose:     Opens an existing group for modification.  When finished,
  call H5Gclose() to close it and release resources.

  This function allows the user the pass in a Group Access
  Property List, which H5Gopen1() does not.

  since: 1.8.0

  see: H5Gcreate2()

  </details>

  **C implementation:** [H5G.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=en#line-430)

  Source: [H5G.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=en#line-414) · [H5Gpublic.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gpublic.h&lang=en#line-183) · [LMX adapter: document.lm2:49292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-49292)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_65899c92f536216c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gopen_async`](../../docs/core_catalog/bindings/document.lm2#L44483)

  ------------------------------------------------------------------------- Function: H5Gopen_async

  **Result:** Success:    A group ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Gopen_async`](../../docs/core_catalog/bindings/document.lm2#L44483):**

  ```lm2
  document\hdf5\hdf5\H5Gopen_async(input_app_file input_app_func input_app_line input_loc_id input_name input_gapl_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Asynchronous version of H5Gopen2

  </details>

  **C implementation:** [H5G.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=en#line-455)

  Source: [H5G.c:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=en#line-444) · [H5Gpublic.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gpublic.h&lang=en#line-222) · [LMX adapter: document.lm2:44459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44459)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e5cd1fe9f7a9d38c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Grefresh`](../../docs/core_catalog/bindings/document.lm2#L42138)

  ------------------------------------------------------------------------- Function: H5Grefresh

  **Result:** Non-negative on success, negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Grefresh`](../../docs/core_catalog/bindings/document.lm2#L42138):**

  ```lm2
  document\hdf5\hdf5\H5Grefresh(input_group_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Refreshes all buffers associated with a group.

  </details>

  **C implementation:** [H5G.c:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=en#line-994)

  Source: [H5G.c:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=en#line-984) · [H5Gpublic.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gpublic.h&lang=en#line-451) · [LMX adapter: document.lm2:42114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42114)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fc71a9a6dad0490d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gset_comment`](../../docs/core_catalog/bindings/document.lm2#L48368)

  ------------------------------------------------------------------------- H5Gset_comment() sets the comment for the object specified by \p loc_id and name to comment. Any previously existing comment is overwritten.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Gset_comment`](../../docs/core_catalog/bindings/document.lm2#L48368):**

  ```lm2
  document\hdf5\hdf5\H5Gset_comment(input_loc_id input_name input_comment)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  loc_id can specify any object in the file. name can be one of the
  following:
  The name of the object relative to `loc_id`
  An absolute name of the object, starting from \c /, the file's
  root group
  A dot (`.`), if `loc_id` fully specifies the object

  If `comment` is the empty string or a null pointer, the comment
  message is removed from the object.

  Comments should be relatively short, null-terminated, ASCII strings.

  Comments can be attached to any object that has an object header,
  e.g., datasets, groups, and named datatypes, but not symbolic links.

  1.8.0 Function deprecated in this release.

  -------------------------------------------------------------------------
  Function:	H5Gset_comment

  Purpose:     Gives the specified object a comment.  The COMMENT string
  should be a null terminated string.  An object can have only
  one comment at a time.  Passing NULL for the COMMENT argument
  will remove the comment property from the object.

  Note:	Deprecated in favor of H5Oset_comment/H5Oset_comment_by_name

  deprecated: This function is deprecated in favor of the function
  H5Oset_comment().

  since: 1.0.0

  </details>

  **C implementation:** [H5Gdeprec.c:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=en#line-701)

  Source: [H5Gdeprec.c:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=en#line-686) · [H5Gpublic.h:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gpublic.h&lang=en#line-891) · [LMX adapter: document.lm2:48353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48353)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fcec398c1fe8999e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gunlink`](../../docs/core_catalog/bindings/document.lm2#L47443)

  ------------------------------------------------------------------------- H5Gunlink() removes the object specified by `name` from the group graph and decrements the link count for the object to which `name` points. This action eliminates any association between name and the object to which name pointed.

  **Result:** \herr_t

  **Call shape [`H5Gunlink`](../../docs/core_catalog/bindings/document.lm2#L47443):**

  ```lm2
  document\hdf5\hdf5\H5Gunlink(input_loc_id input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Object headers keep track of how many hard links refer to an object;
  when the link count reaches zero, the object can be removed from the
  file. Objects which are open are not removed until all identifiers
  to the object are closed.

  If the link count reaches zero, all file space associated with the
  object will be released, i.e., identified in memory as freespace. If
  any object identifier is open for the object, the space will not be
  released until after the object identifier is closed.

  Note that space identified as freespace is available for reuse only
  as long as the file remains open; once a file has been closed, the
  HDF5 library loses track of freespace. See “Freespace Management” in
  the `UG` for further details.

  UG.

  1.8.0 Function deprecated in this release.

  -------------------------------------------------------------------------
  Function:	H5Gunlink

  Purpose:	Removes a link.  The new API is H5Ldelete/H5Ldelete_by_idx.

  -------------------------------------------------------------------------

  deprecated: This function is deprecated in favor of the function H5Ldelete().

  attention: Exercise care in moving groups as it is possible to render data in
  a file inaccessible with H5Gunlink(). See `sec_group` in the
  since: 1.0.0

  </details>

  **C implementation:** [H5Gdeprec.c:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=en#line-598)

  Source: [H5Gdeprec.c:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=en#line-590) · [H5Gpublic.h:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gpublic.h&lang=en#line-808) · [LMX adapter: document.lm2:47423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47423)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d4d48a7b6d8d5a70).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5garbage_collect`](../../docs/core_catalog/bindings/document.lm2#L58917)

  ------------------------------------------------------------------------- Function: H5garbage_collect

  **Result:** Success:    non-negative

  Failure:    negative

  -------------------------------------------------------------------------

  **Call shape [`H5garbage_collect`](../../docs/core_catalog/bindings/document.lm2#L58917):**

  ```lm2
  document\hdf5\hdf5\H5garbage_collect()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:    Walks through all the garbage collection routines for the
  library, which are supposed to free any unused memory they have
  allocated.

  These should probably be registered dynamically in a linked list of
  functions to call, but there aren't that many right now, so we
  hard-wire them...

  </details>

  **C implementation:** [H5.c:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=en#line-561)

  Source: [H5.c:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=en#line-543) · [H5public.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5public.h&lang=en#line-604) · [LMX adapter: document.lm2:58885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58885)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8e9b650a1847a6a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5get_free_list_sizes`](../../docs/core_catalog/bindings/document.lm2#L59197)

  H5get_free_list_sizes() obtains the current size of the different kinds of free lists that the library uses to manage memory. The free list sizes can be set with H5set_free_list_limits() and garbage collected with H5garbage_collect(). These lists are global for the entire library.

  **Result:** \herr_t

  **Call shape [`H5get_free_list_sizes`](../../docs/core_catalog/bindings/document.lm2#L59197):**

  ```lm2
  document\hdf5\hdf5\H5get_free_list_sizes(input_reg_size input_arr_size input_blk_size input_fac_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.10.7

  </details>

  **C implementation:** [H5.c:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=en#line-639)

  Source: [H5public.h:681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5public.h&lang=en#line-681) · [LMX adapter: document.lm2:59182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-59182) · [H5public.h:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5public.h&lang=en#line-699) · [LMX adapter: document.lm2:59182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-59182)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_dd07cd05d21507bc).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5get_libversion`](../../docs/core_catalog/bindings/document.lm2#L59238)

  H5get_libversion() retrieves the major, minor, and release numbers of the version of the HDF5 library which is linked to the application.

  **Result:** \herr_t

  **Call shape [`H5get_libversion`](../../docs/core_catalog/bindings/document.lm2#L59238):**

  ```lm2
  document\hdf5\hdf5\H5get_libversion(input_majnum input_minnum input_relnum)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.0.0

  </details>

  **C implementation:** [H5.c:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=en#line-799)

  Source: [H5public.h:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5public.h&lang=en#line-700) · [LMX adapter: document.lm2:59226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-59226) · [H5public.h:716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5public.h&lang=en#line-716) · [LMX adapter: document.lm2:59226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-59226)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_74a0dee6520a9bcf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Names and links

| Arguments | Meaning and use |
| --- | --- |
| `loc_id`, `did`, `group_id` | An open HDF5 object ID. Loc_id supplies the object relative to which a name is resolved; other IDs directly select a file, dataset, attribute or group. |
| `group_name`, `name`, `dst_name`, `src_name`, `obj_name`, `filename`, `new_name` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `lapl_id`, `lcpl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `op_data`, `udata` | An iteration/conversion callback and its user state. The callback receives current-object information according to its contract. |
| `idx_type`, `order`, `n`, `idx`, `linfo`, `buf`, `size`, `fields` | Index kind, iteration order and position n select an object. An info structure or capacity-bounded buffer receives metadata/name; fields selects requested information. |

- [`document\hdf5\H5LDget_dset_dims`](../../docs/core_catalog/bindings/document.lm2#L53959)

  ------------------------------------------------------------------------- H5LDget_dset_dims() retrieves the current dimension sizes for the dataset `did` through the parameter `cur_dims.` It will return failure if `cur_dims` is NULL.

  **Result:** \herr_t

  Success: 0
  Failure: negative value

  -------------------------------------------------------------------------

  **Call shape [`H5LDget_dset_dims`](../../docs/core_catalog/bindings/document.lm2#L53959):**

  ```lm2
  document\hdf5\hdf5\H5LDget_dset_dims(input_did input_cur_dims)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Example:
  See the example code in H5LDget_dset_elmts() for usage of this routine.

  -------------------------------------------------------------------------
  Function: H5LDget_dset_dims

  Purpose: To retrieve the current dimension sizes for a dataset

  note: See Also:
  note: Dataset Watch functions (used with `sec_cltools_h5watch`):
  - H5LDget_dset_dims()
  - H5LDget_dset_elmts()
  - H5LDget_dset_type_size()

  since: 1.10.0

  </details>

  **C implementation:** [H5LD.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LD.c&lang=en#line-572)

  Source: [H5LD.c:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LD.c&lang=en#line-561) · [H5LDpublic.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LDpublic.h&lang=en#line-20) · [LMX adapter: document.lm2:53947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53947)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f1b3455e97ff3e1b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LDget_dset_elmts`](../../docs/core_catalog/bindings/document.lm2#L53777)

  ------------------------------------------------------------------------- H5LDget_dset_dims() retrieves selected data of the dataset did and stores the data in the parameter `buf.` The difference between the parameters `prev_dims` and cur_dims indicates the dimension sizes of the data to be selected from the dataset. Note that `cur_dims` must have at least one dimension whose size is greater than the corresponding dimension in `prev_dims.` Users can determine the size of buf by multiplying the datatype size of the dataset by the number of selected elements.

  **Result:** \herr_t

  Success: 0
  Failure: negative value

  -------------------------------------------------------------------------

  **Call shape [`H5LDget_dset_elmts`](../../docs/core_catalog/bindings/document.lm2#L53777):**

  ```lm2
  document\hdf5\hdf5\H5LDget_dset_elmts(input_did input_prev_dims input_cur_dims input_fields input_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the parameter `fields` is NULL, this routine returns
  data for the selected elements of the dataset. If `fields`
  is not NULL and the dataset has a compound datatype, `fields`
  is a string containing a comma-separated list of fields.
  Each name in `fields` specifies a field in the compound
  datatype, and this routine returns data of the selected fields
  for the dataset's selected elements. Note that ’,’ is the
  separator for the fields of a compound datatype while
  ’.’ is the separator for a nested field. Use backslash to
  escape characters in field names that conflict with these
  two separators.

  Examples:

  For the first example, `DSET1` is a two-dimensional chunked dataset with atomic type defined below:
  H5LDget_dset_elmts.c first_declare

  The following coding sample illustrates the reading of
  data elements appended to the dataset `DSET1`:
  H5LDget_dset_elmts.c first_reading

  The output buffer will contain data elements selected from
  DSET1 as follows:
  H5LDget_dset_elmts.c first_output

  For the second example, DSET2 is a one-dimensional chunked dataset
  with compound type defined below:
  H5LDget_dset_elmts.c second_declare

  The following coding sample illustrates the reading of data elements
  appended to the dataset `DSET2` with compound datatype.
  This example selects only 2 fields: the fourth field `d` and a
  subfield of the sixth field `s2.c`:
  H5LDget_dset_elmts.c second_reading

  The output buffer will contain data for `d` and `s2.c`
  selected from `DSET2` as follows:
  H5LDget_dset_elmts.c second_output

  -------------------------------------------------------------------------
  Function: H5LDget_dset_elmts

  Purpose: To retrieve selected data from the dataset

  note: See Also:
  note: Dataset Watch functions (used with `sec_cltools_h5watch`):
  - H5LDget_dset_dims()
  - H5LDget_dset_elmts()
  - H5LDget_dset_type_size()

  since: 1.10.0

  </details>

  **C implementation:** [H5LD.c:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LD.c&lang=en#line-604)

  Source: [H5LD.c:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LD.c&lang=en#line-593) · [H5LDpublic.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LDpublic.h&lang=en#line-86) · [LMX adapter: document.lm2:53759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53759)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ff10f95b601b2042).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LDget_dset_type_size`](../../docs/core_catalog/bindings/document.lm2#L47265)

  ------------------------------------------------------------------------- H5LDget_dset_type_size() allows the user to find out the datatype size for the dataset associated with `did.` If the parameter `fields` is NULL, this routine just returns the size of the dataset's datatype.

  **Result:** If successful, returns the size in bytes of the
  dataset's datatype. Otherwise, returns 0.

  Success: size in bytes of the dataset's datatype
  Failure: 0 (valid datatypes are never zero size)

  -------------------------------------------------------------------------

  **Call shape [`H5LDget_dset_type_size`](../../docs/core_catalog/bindings/document.lm2#L47265):**

  ```lm2
  document\hdf5\hdf5\H5LDget_dset_type_size(input_did input_fields)
  ```

  <a id="worked-capi_9ba184745102a31f"></a>
  **LMX example · `H5LDget_dset_type_size`**

  Collect the inputs of `H5LDget_dset_type_size` in one method description.

  ```lm2
  ReadH5LDgetDsetTypeSize:
      document\hdf5\hdf5\hid_t: did
      const: @char: fields
      return: document\hdf5\hdf5\H5HL_DLL_size_t
      run:
          return: document\hdf5\hdf5\H5LDget_dset_type_size(did fields)
  ```

  Calling `run` yields a `H5HL_DLL_size_t` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  ------------------------------------------------------------------------- H5LDget_dset_type_size() allows the user to find out the datatype size for the dataset associated with `did.` If the parameter `fields` is NULL, this routine just returns the size of the dataset's datatype. If the dataset has a compound datatype and `fields` is non-NULL, this routine returns the size of the datatype(s) for the selected fields specified in `fields.` Note that ’,’ is the separator for the fields of a compound datatype while ’.’ (dot) is the separator for a nested field. Use a backslash ( \ ) to escape characters in field names that conflict with these two separators.

  Example:
  See the example code in H5LDget_dset_elmts() for usage of this routine.

  -------------------------------------------------------------------------
  Function: H5LDget_dset_type_size

  Purpose:  To return the size in bytes of the datatype for the dataset

  note: See Also:
  note: Dataset Watch functions (used with `sec_cltools_h5watch`):
  - H5LDget_dset_dims()
  - H5LDget_dset_elmts()
  - H5LDget_dset_type_size()

  since: 1.10.0

  </details>

  **C implementation:** [H5LD.c:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LD.c&lang=en#line-588)

  Source: [H5LD.c:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LD.c&lang=en#line-577) · [H5LDpublic.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LDpublic.h&lang=en#line-49) · [LMX adapter: document.lm2:47251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47251)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9ba184745102a31f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lcopy`](../../docs/core_catalog/bindings/document.lm2#L49559)

  H5Lcopy() copies the link specified by `src_name` from the location specified by `src_loc_id` to the location specified by dst_loc_id. The new copy of the link is created with the name dst_name.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Lcopy`](../../docs/core_catalog/bindings/document.lm2#L49559):**

  ```lm2
  document\hdf5\hdf5\H5Lcopy(input_src_loc input_src_name input_dst_loc input_dst_name input_lcpl_id input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `dst_loc_id` is a file identifier, `dst_name` will be
  interpreted relative to that file's root group.

  The new link is created with the creation and access property lists
  specified by `lcpl_id` and `lapl_id.` The interpretation of
  lcpl_id is limited in the manner described in the next paragraph.

  H5Lcopy() retains the creation time and the target of the original
  link. However, since the link may be renamed, the character
  encoding is specified in `lcpl_id` rather than in that of the
  original link. Other link creation properties are ignored.

  If the link is a soft link, also known as a symbolic link, its
  target is interpreted relative to the location of the copy.

  Several properties are available to govern the behavior of
  H5Lcopy(). These properties are set in the link creation and access
  property lists, `lcpl_id` and `lapl_id`, respectively. The
  property controlling creation of missing intermediate groups is set
  in the link creation property list with
  H5Pset_create_intermediate_group(); this function ignores any
  other properties in the link creation property list. Properties
  controlling character encoding, link traversals, and external link
  prefixes are set in the link access property list with
  H5Pset_char_encoding(), H5Pset_nlinks(), and
  H5Pset_elink_prefix().

  -------------------------------------------------------------------------
  Function:    H5Lcopy

  Purpose:     Creates an identical copy of a link with the same creation
  time and target.  The new link can have a different name
  and be in a different location than the original.

  note: H5Lcopy() does not affect the object that the link points to.

  attention: H5Lcopy() cannot copy hard links across files as a hard link is
  not valid without a target object; to copy objects from one file
  to another, see H5Ocopy().

  see: H5Ocopy()

  since: 1.8.0

  </details>

  **C implementation:** [H5L.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-193)

  Source: [H5L.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-181) · [H5Lpublic.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Lpublic.h&lang=en#line-169) · [LMX adapter: document.lm2:49538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-49538)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_05a2c139ab695a5c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lcreate_external`](../../docs/core_catalog/bindings/document.lm2#L43701)

  H5Lcreate_external() creates a new external link. An external link is a soft link to an object in a different HDF5 file from the location of the link, i.e., to an external object.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Lcreate_external`](../../docs/core_catalog/bindings/document.lm2#L43701):**

  ```lm2
  document\hdf5\hdf5\H5Lcreate_external(input_file_name input_obj_name input_link_loc_id input_link_name input_lcpl_id input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  file_name identifies the target file containing the target
  object; `obj_name` specifies the path of the target object within
  that file. `obj_name` must be an absolute pathname in
  file_name, i.e., it must start at the target file's root group,
  but it is not interpreted until an application attempts to traverse
  it.

  link_loc_id and `link_name` specify the location and name,
  respectively, of the new link. `link_name` is interpreted relative
  to `link_loc_id.` If `link_name` begins with \c /, then it is
  interpreted as an absolute path in the file. The name of the created
  link will be the last element of the provided path. Prior elements in
  the path are used to locate the parent group of the new link.

  lcpl_id is the link creation property list used in creating the
  new link.

  lapl_id is the link access property list used in traversing the
  new link. Note that an external file opened by the traversal of an
  external link is always opened with the weak file close degree
  property setting, #H5F_CLOSE_WEAK (see H5Pset_fclose_degree());
  any file close degree property setting in `lapl_id` is ignored.

  An external link behaves similarly to a soft link, and like a soft
  link in an HDF5 file, it may dangle: the target file and object
  need not exist at the time that the external link is created.

  When the external link `link_name` is accessed, the library will
  search for the target file `file_name` as described below:

  - If `file_name` is a relative pathname, the following steps are
  performed:
  - The library will get the prefix(es) set in the environment
  variable `HDF5_EXT_PREFIX` and will try to prepend each prefix
  to `file_name` to form a new `file_name.`
  - If the new `file_name` does not exist or if `HDF5_EXT_PREFIX`
  is not set, the library will get the prefix set via
  H5Pset_elink_prefix() and prepend it to `file_name` to form a
  new `file_name.`
  - If the new `file_name` does not exist or no prefix is being
  set by H5Pset_elink_prefix(), then the path of the file
  associated with `link_loc_id` is obtained. This path can be
  the absolute path or the current working directory plus the
  relative path of that file when it is created/opened. The
  library will prepend this path to `file_name` to form a new
  file_name.
  - If the new `file_name` does not exist, then the library will
  look for `file_name` and will return failure/success
  accordingly.
  - If `file_name` is an absolute pathname, the library will first
  try to find `file_name.` If `file_name` does not exist,
  file_name is stripped of directory paths to form a new
  file_name. The search for the new `file_name` then follows
  the same steps as described above for a relative pathname. See
  examples below illustrating how target_file_name is stripped to
  form a new `file_name.`

  Note that `file_name` is considered to be an absolute pathname
  when the following condition is true:

  - For Unix, the first character of `file_name` is a slash (\c /).
  For example, consider a `file_name` of \c /tmp/A.h5.
  If that target file does not exist, the new `file_name` after
  stripping will be `A.h5.`
  - For Windows, there are 6 cases:
  -# `file_name` is an absolute drive with an absolute pathname.
  For example, consider a `file_name` of \c /tmp/A.h5. If that
  target file does not exist, the new `file_name` after
  stripping will be `A.h5.`
  -# `file_name` is an absolute pathname without specifying drive
  name. For example, consider a `file_name` of \c /tmp/A.h5.
  If that target file does not exist, the new `file_name` after
  stripping will be `A.h5.`
  -# `file_name` is an absolute drive with a relative pathname.
  For example, consider a `file_name` of \c /tmp/A.h5. If that
  target file does not exist, the new `file_name` after
  stripping will be `tmp`\A.h5.
  -# `file_name` is in UNC (Uniform Naming Convention) format with
  a server name, share name, and pathname. For example, consider
  a `file_name` of \c /tmp/A.h5. If that target file does not
  exist, the new `file_name` after stripping will be `A.h5.`
  -# `file_name` is in Long UNC (Uniform Naming Convention) format
  with a server name, share name, and pathname. For example,
  consider a `file_name` of \c /tmp/A.h5. If that target file
  does not exist, the new `file_name` after stripping will be
  A.h5.
  -# `file_name` is in Long UNC (Uniform Naming Convention) format
  with an absolute drive and an absolute pathname. For example,
  consider a `file_name` of \c /tmp/A.h5. If that target file
  does not exist, the new `file_name` after stripping will be
  A.h5.

  The library opens the target file `file_name` with the file access
  property list that is set via H5Pset_elink_fapl() when the external
  link link_name is accessed. If no such property list is set, the
  library uses the file access property list associated with the file
  of `link_loc_id` to open the target file.

  If an application requires additional control over file access
  flags or the file access property list, see H5Pset_elink_cb(); this
  function enables the use of an external link callback function as
  described in H5L_elink_traverse_t().

  -------------------------------------------------------------------------
  Function:    H5Lcreate_external

  Purpose:     Creates an external link from LINK_NAME to OBJ_NAME.

  External links are links to objects in other HDF5 files.  They
  are allowed to "dangle" like soft links internal to a file.
  FILE_NAME is the name of the file that OBJ_NAME is contained
  within.  If OBJ_NAME is given as a relative path name, the
  path will be relative to the root group of FILE_NAME.
  LINK_NAME is interpreted relative to LINK_LOC_ID, which is
  either a file ID or a group ID.

  attention: A file close degree property setting (H5Pset_fclose_degree()) in
  the external link file access property list or in the external
  link callback function will be ignored. A file opened by means of
  traversing an external link is always opened with the weak file
  close degree property setting, #H5F_CLOSE_WEAK .

  see: H5Lcreate_hard(), H5Lcreate_soft(), H5Lcreate_ud()

  since: 1.8.0

  </details>

  **C implementation:** [H5L.c:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-609)

  Source: [H5L.c:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-591) · [H5Lpublic.h:1287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Lpublic.h&lang=en#line-1287) · [LMX adapter: document.lm2:43681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43681)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ac6afb9bbdba60c8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lcreate_hard`](../../docs/core_catalog/bindings/document.lm2#L49511)

  H5Lcreate_hard() creates a new hard link to a pre-existing object in an HDF5 file.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Lcreate_hard`](../../docs/core_catalog/bindings/document.lm2#L49511):**

  ```lm2
  document\hdf5\hdf5\H5Lcreate_hard(input_cur_loc input_cur_name input_dst_loc input_dst_name input_lcpl_id input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  cur_loc and `cur_name` specify the location
  and name, respectively, of the target object, i.e., the object that
  the new hard link points to. `dst_loc` and `dst_name` specify the
  location and name, respectively, of the new hard link.

  cur_name and `dst_name` are interpreted relative to `cur_loc`
  and `dst_loc`, respectively. If a given name begins with \c /,
  then it will be interpreted as absolute path in the file.
  The names of the created links will be the last element of
  each provided path. Prior elements in each path are used to
  locate the parent groups of each new link. If `cur_loc` and
  dst_loc are the same location, the HDF5 macro
  #H5L_SAME_LOC can be used for either parameter (but not both).

  lcpl_id and `lapl_id` are the link creation and access property
  lists associated with the new link.

  -------------------------------------------------------------------------
  Function:    H5Lcreate_hard

  Purpose:     Creates a hard link from NEW_NAME to CUR_NAME.

  CUR_NAME must name an existing object.  CUR_NAME and
  NEW_NAME are interpreted relative to CUR_LOC_ID and
  NEW_LOC_ID, which are either file IDs or group IDs.

  note: Hard and soft links are for use only if the target object is in the
  current file. If the desired target object is in a different file from
  the new link, an external link may be created with
  H5Lcreate_external().

  note: The HDF5 library keeps a count of all hard links pointing to an
  object; if the hard link count reaches zero (0), the object will be
  deleted from the file. Creating new hard links to an object will
  prevent it from being deleted if other links are removed. The
  library maintains no similar count for soft links and they can dangle.

  note: The new link may be one of many that point to that object.

  since: 1.8.0

  </details>

  **C implementation:** [H5L.c:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-527)

  Source: [H5L.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-513) · [H5Lpublic.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Lpublic.h&lang=en#line-229) · [LMX adapter: document.lm2:49491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-49491)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c20cd0e80899eac0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lcreate_hard_async`](../../docs/core_catalog/bindings/document.lm2#L44394)

  ------------------------------------------------------------------------- Function: H5Lcreate_hard_async

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Lcreate_hard_async`](../../docs/core_catalog/bindings/document.lm2#L44394):**

  ```lm2
  document\hdf5\hdf5\H5Lcreate_hard_async(input_app_file input_app_func input_app_line input_cur_loc_id input_cur_name input_new_loc_id input_new_name input_lcpl_id input_lapl_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Asynchronous version of H5Lcreate_hard

  Note:        The implementation for this routine is different from other
  _async operations, as the 'api_common' routine needs a "real"
  H5VL_object_t to point at, which is usually provided by the
  loc_id, but isn't here.

  </details>

  **C implementation:** [H5L.c:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-558)

  Source: [H5L.c:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-543) · [H5Lpublic.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Lpublic.h&lang=en#line-287) · [LMX adapter: document.lm2:44368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44368)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b9922a81279980a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lcreate_soft`](../../docs/core_catalog/bindings/document.lm2#L45602)

  H5Lcreate_soft() creates a new soft link to an object in an HDF5 file.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Lcreate_soft`](../../docs/core_catalog/bindings/document.lm2#L45602):**

  ```lm2
  document\hdf5\hdf5\H5Lcreate_soft(input_link_target input_link_loc_id input_link_name input_lcpl_id input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  link_target specifies the HDF5 path name the soft link contains.
  link_target can be an arbitrary HDF5 path name and is
  interpreted only at lookup time. This path may be absolute in the
  file or relative to `link_loc_id.`

  link_loc_id and `link_name` specify the location and name,
  respectively, of the new soft link. `link_name` is interpreted
  as a path relative to `link_loc_id`, or an absolute path if it
  begins with \c /. The name of the created link will be the last
  element of the provided path. Prior elements in the path are
  used to locate the parent group of the new link.

  If `link_loc_id` is a group identifier, the object pointed to by
  link_name will be accessed as a member of that group. If
  link_loc_id is a file identifier, the object will be accessed as a
  member of the file's root group.

  lcpl_id and `lapl_id` are the link creation and access property
  lists associated with the new link.

  For instance, if target_path is `.`/foo, `link_loc_id` specifies
  ./x/y/bar, and the name of the new link is `new_link`, then a
  subsequent request for `.`/x/y/bar/new_link will return the same
  object as would be found at `.`/foo.

  -------------------------------------------------------------------------
  Function:    H5Lcreate_soft

  Purpose:     Creates a soft link from LINK_NAME to LINK_TARGET.

  LINK_TARGET can be anything and is interpreted at lookup
  time relative to the group which contains the final component
  of LINK_NAME.  For instance, if LINK_TARGET is `./foo' and
  LINK_NAME is `./x/y/bar' and a request is made for `./x/y/bar'
  then the actual object looked up is `./x/y/./foo'.

  note: H5Lcreate_soft() is for use only if the target object is in the
  current file. If the desired target object is in a different file from
  the new link, use H5Lcreate_external() to create an external link.

  note: Soft links and external links are also known as symbolic links as they
  use a name to point to an object; hard links employ an object's
  address in the file.

  note: Unlike hard links, a soft link in an HDF5 file is allowed to dangle,
  meaning that the target object need not exist at the time that the
  link is created.

  note: The HDF5 library does not keep a count of soft links as it does of
  hard links.

  note: The new link may be one of many that point to that object.

  see: H5Lcreate_hard(), H5Lcreate_external()

  since: 1.8.0

  </details>

  **C implementation:** [H5L.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-361)

  Source: [H5L.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-345) · [H5Lpublic.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Lpublic.h&lang=en#line-294) · [LMX adapter: document.lm2:45585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45585)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_88011dab14873498).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lcreate_soft_async`](../../docs/core_catalog/bindings/document.lm2#L43760)

  ------------------------------------------------------------------------- Function: H5Lcreate_soft_async

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Lcreate_soft_async`](../../docs/core_catalog/bindings/document.lm2#L43760):**

  ```lm2
  document\hdf5\hdf5\H5Lcreate_soft_async(input_app_file input_app_func input_app_line input_link_target input_link_loc_id input_link_name input_lcpl_id input_lapl_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Asynchronous version of H5Lcreate_soft

  </details>

  **C implementation:** [H5L.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-386)

  Source: [H5L.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-376) · [H5Lpublic.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Lpublic.h&lang=en#line-366) · [LMX adapter: document.lm2:43732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43732)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_07306dd8e533ae74).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lcreate_ud`](../../docs/core_catalog/bindings/document.lm2#L47639)

  H5Lcreate_ud() creates a link of user-defined type `link_type` named `link_name` at the location specified in `link_loc_id` with user-specified data `udata.`

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Lcreate_ud`](../../docs/core_catalog/bindings/document.lm2#L47639):**

  ```lm2
  document\hdf5\hdf5\H5Lcreate_ud(input_link_loc_id input_link_name input_link_type input_udata input_udata_size input_lcpl_id input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  link_name is interpreted relative to `link_loc_id.` If
  link_name begins with \c /, then it will be interpreted as
  an absolute path in the file. The name of the created link
  will be the last element of the provided path. Prior elements
  in the path are used to locate the parent group of the new link.

  Valid values for the link class of the new link, `link_type`,
  include #H5L_TYPE_EXTERNAL and any user-defined link classes that
  have been registered with the library. See H5Lregister() for
  further information.

  The format of the information pointed to by `udata` is defined by
  the user. `udata_size` specifies the size of the `udata` buffer.
  udata may be NULL if `udata_size` is zero (0).

  The property lists specified by `lcpl_id` and `lapl_id` specify
  properties used to create and access the link.

  -------------------------------------------------------------------------
  Function:    H5Lcreate_ud

  Purpose:     Creates a user-defined link of type LINK_TYPE named LINK_NAME
  with user-specified data UDATA.

  The format of the information pointed to by UDATA is
  defined by the user. UDATA_SIZE holds the size of this buffer.

  LINK_NAME is interpreted relative to LINK_LOC_ID.

  The property list specified by LCPL_ID holds properties used
  to create the link.

  The link class of the new link must already be registered
  with the library.

  note: The external link type, #H5L_TYPE_EXTERNAL, included in the HDF5
  library distribution, is implemented as a user-defined link type. This
  was done, in part, to provide a model for the implementation of other
  user-defined links.

  since: 1.8.0

  </details>

  **C implementation:** [H5L.c:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-712)

  Source: [H5L.c:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-690) · [H5Lpublic.h:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Lpublic.h&lang=en#line-1173) · [LMX adapter: document.lm2:47618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47618)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9a0885579b89c095).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ldelete`](../../docs/core_catalog/bindings/document.lm2#L49341)

  H5Ldelete() removes the link specified by `name` from the location loc_id.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Ldelete`](../../docs/core_catalog/bindings/document.lm2#L49341):**

  ```lm2
  document\hdf5\hdf5\H5Ldelete(input_loc_id input_name input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the link being removed is a hard link, H5Ldelete() also
  decrements the link count for the object to which name points.
  Unless there is a duplicate hard link in that group, this action
  removes the object to which name points from the group that
  previously contained it.

  Object headers keep track of how many hard links refer to an
  object; when the hard link count, also referred to as the reference
  count, reaches zero, the object can be removed from the file. The
  file space associated will then be released, i.e., identified in
  memory as freespace. Objects which are open are not removed until
  all identifiers to the object are closed.

  -------------------------------------------------------------------------
  Function:    H5Ldelete

  Purpose:     Removes the specified NAME from the group graph and
  decrements the link count for the object to which NAME
  points. If the link count reaches zero then all file-space
  associated with the object will be reclaimed (but if the
  object is open, then the reclamation of the file space is
  delayed until all handles to the object are closed).

  attention: Exercise caution in the use of H5Ldelete(); if the link being
  removed is on the only path leading to an HDF5 object, that
  object may become permanently inaccessible in the file.

  see: H5Lcreate_hard(), H5Lcreate_soft(), H5Lcreate_external()

  since: 1.8.0

  </details>

  **C implementation:** [H5L.c:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-821)

  Source: [H5L.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-806) · [H5Lpublic.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Lpublic.h&lang=en#line-373) · [LMX adapter: document.lm2:49328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-49328)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_69ae61df8f3941d4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ldelete_async`](../../docs/core_catalog/bindings/document.lm2#L44511)

  ------------------------------------------------------------------------- Function: H5Ldelete_async

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Ldelete_async`](../../docs/core_catalog/bindings/document.lm2#L44511):**

  ```lm2
  document\hdf5\hdf5\H5Ldelete_async(input_app_file input_app_func input_app_line input_loc_id input_name input_lapl_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Asynchronous version of H5Ldelete

  </details>

  **C implementation:** [H5L.c:845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-845)

  Source: [H5L.c:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-835) · [H5Lpublic.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Lpublic.h&lang=en#line-416) · [LMX adapter: document.lm2:44487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44487)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_99a79fc249956b7f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ldelete_by_idx`](../../docs/core_catalog/bindings/document.lm2#L47873)

  H5Ldelete_by_idx() removes the \Emph{n}-th link in a group according to the specified order, `order`, in the specified index, index.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Ldelete_by_idx`](../../docs/core_catalog/bindings/document.lm2#L47873):**

  ```lm2
  document\hdf5\hdf5\H5Ldelete_by_idx(input_loc_id input_group_name input_idx_type input_order input_n input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `loc_id` specifies the group in which the link resides,
  group_name can be a dot (`.`).

  -------------------------------------------------------------------------
  Function:	H5Ldelete_by_idx

  Purpose:	Removes the specified link from the group graph and
  decrements the link count for the object to which it
  points, according to the order within an index.

  If the link count reaches zero then all file-space
  associated with the object will be reclaimed (but if the
  object is open, then the reclamation of the file space is
  delayed until all handles to the object are closed).

  see: H5Ldelete()

  since: 1.8.0

  </details>

  **C implementation:** [H5L.c:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-940)

  Source: [H5L.c:923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-923) · [H5Lpublic.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Lpublic.h&lang=en#line-421) · [LMX adapter: document.lm2:47853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47853)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_253bec5f064a7e8a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ldelete_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L43909)

  ------------------------------------------------------------------------- Function: H5Ldelete_by_idx_async

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Ldelete_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L43909):**

  ```lm2
  document\hdf5\hdf5\H5Ldelete_by_idx_async(input_app_file input_app_func input_app_line input_loc_id input_group_name input_idx_type input_order input_n input_lapl_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Asynchronous version of H5Ldelete_by_idx

  </details>

  **C implementation:** [H5L.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-965)

  Source: [H5L.c:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-955) · [H5Lpublic.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Lpublic.h&lang=en#line-455) · [LMX adapter: document.lm2:43879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43879)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7e1bcd82fcdcad57).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lexists`](../../docs/core_catalog/bindings/document.lm2#L49359)

  H5Lexists() allows an application to determine whether the link \p name exists in the location specified by `loc_id.` The link may be of any type; only the presence of a link with that name is checked.

  **Result:** \herr_t

  Success:    true/false/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Lexists`](../../docs/core_catalog/bindings/document.lm2#L49359):**

  ```lm2
  document\hdf5\hdf5\H5Lexists(input_loc_id input_name input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that H5Lexists() verifies only that the target link exists. If
  name includes either a relative path or an absolute path to the
  target link, intermediate steps along the path must be verified
  before the existence of the target link can be safely checked. If
  the path is not verified, and an intermediate element of the path
  does not exist, H5Lexists() will fail. The example in the next
  paragraph illustrates one step-by-step method for verifying the
  existence of a link with a relative or absolute path.

  {Example:} Use the following steps to verify the existence of
  the link `datasetD` in the `group` group1/group2/softlink_to_group3/,
  where `group1` is a member of the group specified by `loc_id`:

  1. First, use H5Lexists() to verify that the `group1` exists.
  2. If `group1` exists, use H5Lexists() again, this time with name
  set to `group1`/group2, to verify that `group2` exists.
  3. If `group2` exists, use H5Lexists() with name set to
  group1/group2/softlink_to_group3 to verify that
  softlink_to_group3 exists.
  4. If `softlink_to_group3` exists, you can now safely use
  H5Lexists() with `name` set to
  group1/group2/softlink_to_group3/datasetD to verify that the
  target link, `datasetD`, exists.

  If the link to be verified is specified with an absolute path, the
  same approach should be used, but starting with the first link in
  the file's root group. For instance, if `datasetD` were in
  /group1/group2/softlink_to_group3, the first call to H5Lexists()
  would have name set to \c /group1.

  Note that this is an outline and does not include all the necessary
  details. Depending on circumstances, for example, you may need to
  verify that an intermediate link points to a group and that a soft
  link points to an existing target.

  {H5Lexists(file, "/", lapl)} returns a positive value.
  In the HDF5 1.8 release, this function returns 0.</li>
  <li>Let `root` denote a valid HDF5 group identifier that refers to the
  root group of an HDF5 file, and let `lapl` denote a valid link
  access property list identifier. A call to H5Lexists() with
  arguments c root, \c "/", and `lapl` returns a positive value;
  in other words, \TText{H5Lexists(root, "/", lapl)} returns a positive
  value. In the HDF5 1.8 release, this function returns 0.</li>
  </ol>
  Note that the function accepts link names and path names. This is
  potentially misleading to callers, and we plan to separate the
  functionality for link names and path names in a future release.

  1.10.0 Function behavior changed in this release. (See the note.)

  -------------------------------------------------------------------------
  Function:    H5Lexists

  Purpose:     Checks if a link of a given name exists in a group

  note: The behavior of H5Lexists() was changed in the 1.10 release in the
  case where the root group, \c "/", is the name of the link. This
  change is described below:
  <ol>
  <li>Let `file` denote a valid HDF5 file identifier, and let `lapl`
  denote a valid link access property list identifier. A call to
  H5Lexists() with arguments `file`, \c "/", and `lapl`
  returns a positive value; in other words,
  attention: H5Lexists() checks the existence of only the final element in a
  relative or absolute path; it does not check any other path
  elements. The function will therefore fail when both of the
  following conditions exist:
  - `name` is not local to the group specified by `loc_id` or,
  if `loc_id` is something other than a group identifier, `name`
  is not local to the root group.
  - Any element of the relative path or absolute path in name,
  except the target link, does not exist.

  since: 1.8.0

  </details>

  **C implementation:** [H5L.c:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-1173)

  Source: [H5L.c:1163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-1163) · [H5Lpublic.h:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Lpublic.h&lang=en#line-574) · [LMX adapter: document.lm2:49345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-49345)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1c2b9b326d383d50).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lexists_async`](../../docs/core_catalog/bindings/document.lm2#L44736)

  -------------------------------------------------------------------------- Function: H5Lexists_async

  **Result:** Success:    true/false/FAIL

  --------------------------------------------------------------------------

  **Call shape [`H5Lexists_async`](../../docs/core_catalog/bindings/document.lm2#L44736):**

  ```lm2
  document\hdf5\hdf5\H5Lexists_async(input_app_file input_app_func input_app_line input_loc_id input_name input_exists input_lapl_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Asynchronous version of H5Lexists

  </details>

  **C implementation:** [H5L.c:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-1201)

  Source: [H5L.c:1192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-1192) · [H5Lpublic.h:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Lpublic.h&lang=en#line-666) · [LMX adapter: document.lm2:44715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44715)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ce345af8508bb865).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lget_info1`](../../docs/core_catalog/bindings/document.lm2#L50155)

  H5Lget_info1() returns information about the specified link through the `linfo` argument.

  **Result:** \herr_t

  **Call shape [`H5Lget_info1`](../../docs/core_catalog/bindings/document.lm2#L50155):**

  ```lm2
  document\hdf5\hdf5\H5Lget_info1(input_loc_id input_name input_linfo input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The location identifier, `loc_id`, specifies the location of the
  link. A link name, `name`, interpreted relative to `loc_id`,
  specifies the link being queried.

  lapl_id is the link access property list associated with the
  link `name.` In the general case, when default link access
  properties are acceptable, this can be passed in as #H5P_DEFAULT.
  An example of a situation that requires a non-default link access
  property list is when the link is an external link; an external
  link may require that a link prefix be set in a link access
  property list (see H5Pset_elink_prefix()).

  H5Lget_info1() returns information about name in the data structure
  H5L_info1_t, which is described below and defined in
  H5Lpublic.h. This structure is returned in the buffer `linfo.`
  this H5L_info1_t_snip
  In the above struct, type specifies the link class. Valid values
  include the following:
  \link_types
  There will be additional valid values if user-defined links have
  been registered.

  corder specifies the link's creation order position while
  corder_valid indicates whether the value in `corder` is valid.

  If `corder_valid` is `true`, the value in `corder` is known to
  be valid; if `corder_valid` is `false`, the value in `corder` is
  presumed to be invalid;

  corder starts at zero (0) and is incremented by one (1) as new
  links are created. But higher-numbered entries are not adjusted
  when a lower-numbered link is deleted; the deleted link's creation
  order position is simply left vacant. In such situations, the value
  of `corder` for the last link created will be larger than the
  number of links remaining in the group.

  cset specifies the character set in which the link name is
  encoded. Valid values include the following:

  This value is set with #H5Pset_char_encoding.

  address and `val_size` are returned for hard and symbolic
  links, respectively. Symbolic links include soft and external links
  and some user-defined links.

  If the link is a hard link, `address` specifies the file address
  that the link points to.

  If the link is a symbolic link, `val_size` will be the length of
  the link value, e.g., the length of the HDF5 path name with a null
  terminator.

  1.12.0 Function was deprecated.
  1.8.2 Fortran subroutine added in this release.
  1.8.4 Fortran subroutine syntax changed in this release.

  deprecated: As of HDF5-1.12 this function has been deprecated in favor of
  the function H5Lget_info2() or the macro H5Lget_info().

  since: 1.8.0

  </details>

  **C implementation:** [H5Ldeprec.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ldeprec.c&lang=en#line-304)

  Source: [H5Lpublic.h:1476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Lpublic.h&lang=en#line-1476) · [LMX adapter: document.lm2:50141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50141) · [H5Lpublic.h:1553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Lpublic.h&lang=en#line-1553) · [LMX adapter: document.lm2:50141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50141)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_64fc051e3205664f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lget_info2`](../../docs/core_catalog/bindings/document.lm2#L50174)

  H5Lget_info2() returns information about the specified link through the `linfo` argument.

  **Result:** \herr_t

  **Call shape [`H5Lget_info2`](../../docs/core_catalog/bindings/document.lm2#L50174):**

  ```lm2
  document\hdf5\hdf5\H5Lget_info2(input_loc_id input_name input_linfo input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The location identifier, `loc_id`, specifies the location of the
  link. A link name, `name`, interpreted relative to `loc_id`,
  specifies the link being queried.

  lapl_id is the link access property list associated with the
  link name. In the general case, when default link access properties
  are acceptable, this can be passed in as #H5P_DEFAULT. An example
  of a situation that requires a non-default link access property
  list is when the link is an external link; an external link may
  require that a link prefix be set in a link access property list
  (see H5Pset_elink_prefix()).

  H5Lget_info2() returns information about name in the data structure
  H5L_info2_t, which is described below and defined in H5Lpublic.h.
  This structure is returned in the buffer `linfo.`
  this H5L_info2_t_snip
  In the above struct, `type` specifies the link class. Valid values
  include the following:
  \link_types
  There will be additional valid values if user-defined links have
  been registered.

  corder specifies the link's creation order position, while
  corder_valid indicates whether the value in corder is valid.

  If `corder_valid` is `true`, the value in `corder` is known to
  be valid; if `corder_valid` is `false`, the value in `corder` is
  presumed to be invalid; `corder` starts at zero (0) and is
  incremented by one (1) as new links are created. But
  higher-numbered entries are not adjusted when a lower-numbered link
  is deleted; the deleted link's creation order position is simply
  left vacant. In such situations, the value of `corder` for the
  last link created will be larger than the number of links remaining
  in the group.

  cset specifies the character set in which the link name is
  encoded. Valid values include the following:

  This value is set with #H5Pset_char_encoding.

  token is the location that a hard link points to, and
  val_size is the size of a soft link or user-defined link value.
  H5O_token_t is used in the VOL layer. It is defined in H5public.h
  as:
  H5public.h H5O_token_t_snip

  If the link is a symbolic link, `val_size` will be the length of
  the link value, e.g., the length of the HDF5 path name with a null
  terminator.

  since: 1.12.0

  </details>

  **C implementation:** [H5L.c:1242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-1242)

  Source: [H5Lpublic.h:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Lpublic.h&lang=en#line-671) · [LMX adapter: document.lm2:50160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50160) · [H5Lpublic.h:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Lpublic.h&lang=en#line-739) · [LMX adapter: document.lm2:50160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50160)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d3e2bb04fe89a573).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lget_info_by_idx1`](../../docs/core_catalog/bindings/document.lm2#L47997)

  H5Lget_info_by_idx1() returns the metadata for a link in a group according to a specified field or index and a specified order.

  **Result:** \herr_t

  **Call shape [`H5Lget_info_by_idx1`](../../docs/core_catalog/bindings/document.lm2#L47997):**

  ```lm2
  document\hdf5\hdf5\H5Lget_info_by_idx1(input_loc_id input_group_name input_idx_type input_order input_n input_linfo input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The link for which information is to be returned is specified by \p
  idx_type, `order`, and `n` as follows:

  - `idx_type` specifies the field by which the links in \p
  group_name are ordered. The links may be indexed on this field,
  in which case operations seeking specific links are likely to
  complete more quickly.
  - `order` specifies the order in which
  the links are to be referenced for the purposes of this function.
  - `n` specifies the position of the subject link. Note that this
  count is zero-based; 0 (zero) indicates that the function will
  return the value of the first link; if `n` is 5, the function
  will return the value of the sixth link; etc.

  For example, assume that `idx_type`, `order`, and `n` are
  #H5_INDEX_NAME, #H5_ITER_DEC, and 5, respectively. #H5_INDEX_NAME
  indicates that the links are accessed in lexicographic order by
  their names. #H5_ITER_DEC specifies that the list be traversed in
  reverse order, or in decremented order. And 5 specifies that this
  call to the function will return the metadata for the 6th link
  (`n` + 1) from the end.

  See H5Literate1() for a list of valid values and further discussion
  regarding `idx_type` and `order.`

  If `loc_id` specifies the group in which the link resides,
  group_name can be a dot (`.`).

  1.12.0 Function was renamed to H5Lget_index_by_idx1() and deprecated.
  1.8.4 Fortran subroutine syntax changed in this release.
  1.8.2 Fortran subroutine added in this release.

  deprecated: As of HDF5-1.12 this function has been deprecated in favor of
  the function H5Lget_info_by_idx2() and the macro
  H5Lget_info_by_idx().

  since: 1.8.0

  </details>

  **C implementation:** [H5Ldeprec.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ldeprec.c&lang=en#line-388)

  Source: [H5Lpublic.h:1554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Lpublic.h&lang=en#line-1554) · [LMX adapter: document.lm2:47977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47977) · [H5Lpublic.h:1612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Lpublic.h&lang=en#line-1612) · [LMX adapter: document.lm2:47977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47977)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2e123d6e081e81cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lget_info_by_idx2`](../../docs/core_catalog/bindings/document.lm2#L48023)

  H5Lget_info_by_idx2() returns the metadata for a link in a group according to a specified field or index and a specified order. The link for which information is to be returned is specified by \p idx_type, `order`, and `n` as follows:

  **Result:** \herr_t

  **Call shape [`H5Lget_info_by_idx2`](../../docs/core_catalog/bindings/document.lm2#L48023):**

  ```lm2
  document\hdf5\hdf5\H5Lget_info_by_idx2(input_loc_id input_group_name input_idx_type input_order input_n input_linfo input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  - `idx_type` specifies the field by which the links in \p
  group_name are ordered. The links may be indexed on this field,
  in which case operations seeking specific links are likely to
  complete more quickly.
  - `order` specifies the order in which
  the links are to be referenced for the purposes of this function.
  - `n` specifies the position of the subject link. Note that this
  count is zero-based; 0 (zero) indicates that the function will
  return the value of the first link; if `n` is 5, the function
  will return the value of the sixth link; etc.

  For example, assume that `idx_type`, `order`, and `n` are
  #H5_INDEX_NAME, #H5_ITER_DEC, and 5, respectively. #H5_INDEX_NAME
  indicates that the links are accessed in lexicographic order by
  their names. #H5_ITER_DEC specifies that the list be traversed in
  reverse order, or in decremented order. And 5 specifies that this
  call to the function will return the metadata for the 6th link
  (`n` + 1) from the end.

  See H5Literate2() for a list of valid values and further discussion
  regarding `idx_type` and `order.`

  If `loc_id` specifies the group in which the link resides,
  group_name can be a dot (`.`).

  since: 1.12.0

  see: H5Lget_info2()

  </details>

  **C implementation:** [H5L.c:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-1294)

  Source: [H5Lpublic.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Lpublic.h&lang=en#line-740) · [LMX adapter: document.lm2:48002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48002) · [H5Lpublic.h:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Lpublic.h&lang=en#line-791) · [LMX adapter: document.lm2:48002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48002)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8c748d0faaa290de).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lget_name_by_idx`](../../docs/core_catalog/bindings/document.lm2#L48184)

  H5Lget_name_by_idx() retrieves the name of the \Emph{n}-th link in a group, according to the specified order, `order`, within a specified field or index, `idx_type.`

  **Result:** Returns the size of the link name if successful; otherwise returns a
  negative value.

  **Call shape [`H5Lget_name_by_idx`](../../docs/core_catalog/bindings/document.lm2#L48184):**

  ```lm2
  document\hdf5\hdf5\H5Lget_name_by_idx(input_loc_id input_group_name input_idx_type input_order input_n input_name input_size input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  idx_type specifies the index that is used. Valid values include
  the following:

  order specifies the order in which objects are inspected along
  the index specified in `idx_type.` Valid values include the
  following:

  If `loc_id` specifies the group in which the link resides,
  group_name can be a dot (`.`).

  \details_namelen{link,H5Lget_name_by_idx}

  note: Please note that in order for the specified index to correspond to the
  creation order index, `order` must be set to #H5_ITER_INC or
  #H5_ITER_DEC when calling H5Lget_name_by_idx(). \note The index `n`
  passed to H5Lget_name_by_idx() is the index of the link within the
  link table, sorted according to `order` and `idx_type.` If order is
  #H5_ITER_NATIVE, then the link table is not sorted, and it does not
  matter what `idx_type` is. Specifying #H5_ITER_NATIVE does not
  guarantee any particular order, only that it remains consistent.

  since: 1.8.0

  </details>

  **C implementation:** [H5L.c:1480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-1480)

  Source: [H5Lpublic.h:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Lpublic.h&lang=en#line-793) · [LMX adapter: document.lm2:48162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48162) · [H5Lpublic.h:841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Lpublic.h&lang=en#line-841) · [LMX adapter: document.lm2:48162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48162)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9ce6a36ad0305f85).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lget_val`](../../docs/core_catalog/bindings/document.lm2#L50305)

  H5Lget_val() returns the value of link `name.` For symbolic links, this is the path to which the link points, including the null terminator. For external and user-defined links, it is the link buffer.

  **Result:** \herr_t

  **Call shape [`H5Lget_val`](../../docs/core_catalog/bindings/document.lm2#L50305):**

  ```lm2
  document\hdf5\hdf5\H5Lget_val(input_loc_id input_name input_buf input_size input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  size is the size of `buf` and should be the size of the link
  value being returned. This size value can be determined through a
  call to H5Lget_info(); it is returned in the `val_size` field of
  the `H5L_info_t` `struct.`

  If `size` is smaller than the size of the returned value, then the
  string stored in `buf` will be truncated to `size` bytes. For
  soft links, this means that the value will not be null terminated.

  In the case of external links, the target file and object names are
  extracted from `buf` by calling H5Lunpack_elink_val().

  The link class of link `name` can be determined with a call to
  H5Lget_info().

  lapl_id specifies the link access property list associated with
  the link `name.` In the general case, when default link access
  properties are acceptable, this can be passed in as #H5P_DEFAULT. An
  example of a situation that requires a non-default link access
  property list is when the link is an external link; an external
  link may require that a link prefix be set in a link access
  property list (see H5Pset_elink_prefix()).

  This function should be used only after H5Lget_info() has been
  called to verify that `name` is a symbolic link. This can be
  determined from the `link_type` field of the `H5L_info_t`
  struct.

  note: This function will fail if called on a hard link.

  see: H5Lget_val_by_idx()

  since: 1.8.0

  </details>

  **C implementation:** [H5L.c:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-1014)

  Source: [H5Lpublic.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Lpublic.h&lang=en#line-462) · [LMX adapter: document.lm2:50288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50288) · [H5Lpublic.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Lpublic.h&lang=en#line-515) · [LMX adapter: document.lm2:50288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50288)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_10a142a85c9fcb6b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lget_val_by_idx`](../../docs/core_catalog/bindings/document.lm2#L48157)

  H5Lget_val_by_idx() retrieves the value of the \Emph{n}-th link in a group, according to the specified order, `order`, within an index, `index.`

  **Result:** \herr_t

  **Call shape [`H5Lget_val_by_idx`](../../docs/core_catalog/bindings/document.lm2#L48157):**

  ```lm2
  document\hdf5\hdf5\H5Lget_val_by_idx(input_loc_id input_group_name input_idx_type input_order input_n input_buf input_size input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  For soft links, the value is an HDF5 path name.

  For external links, this is a compound value containing file and
  path name information; to use this external link information, it
  must first be decoded with H5Lunpack_elink_val()

  For user-defined links, this value will be described in the
  definition of the user-defined link type.

  loc_id specifies the location identifier of the group specified
  by `group_name.`

  group_name specifies the group in which the link exists. If
  loc_id already specifies the group in which the link exists,
  group_name must be a dot (`.`).

  The size in bytes of link_val is specified in `size.` The size
  value can be determined through a call to H5Lget_info_by_idx(); it
  is returned in the `val_size` field of the `H5L_info_t`
  struct. If
  size is smaller than the size of the returned value, then the
  string stored in link_val will be truncated to size bytes. For soft
  links, this means that the value will not be null terminated.

  If the type of the link is unknown or uncertain, H5Lget_val_by_idx()
  should be called only after the type has been determined via a call
  to H5Lget_info_by_idx().

  note: This function will fail if called on a hard link.

  see: H5Lget_val()

  since: 1.8.0

  </details>

  **C implementation:** [H5L.c:1071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-1071)

  Source: [H5Lpublic.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Lpublic.h&lang=en#line-516) · [LMX adapter: document.lm2:48134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48134) · [H5Lpublic.h:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Lpublic.h&lang=en#line-571) · [LMX adapter: document.lm2:48134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48134)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9bf18b32bad06ab3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lis_registered`](../../docs/core_catalog/bindings/document.lm2#L40576)

  H5Lis_registered() tests whether a user-defined link class is currently registered, either by the HDF5 library or by the user through the use of H5Lregister().

  **Result:** \htri_t

  true if the link class has been registered
  false if it is unregistered
  FAIL on error (if the class is not a valid UD class ID)

  -------------------------------------------------------------------------

  **Call shape [`H5Lis_registered`](../../docs/core_catalog/bindings/document.lm2#L40576):**

  ```lm2
  document\hdf5\hdf5\H5Lis_registered(input_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Lis_registered

  Purpose:     Tests whether a user-defined link class has been registered
  or not.

  note: A link class must be registered to create new links of that type or to
  traverse existing links of that type.

  since: 1.8.0

  </details>

  **C implementation:** [H5L.c:1443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-1443)

  Source: [H5L.c:1430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-1430) · [H5Lpublic.h:1220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Lpublic.h&lang=en#line-1220) · [LMX adapter: document.lm2:40567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-40567)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_db7806935c35e4b2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Literate1`](../../docs/core_catalog/bindings/document.lm2#L47142)

  \op_data H5Literate1() iterates through the links in a file or group, `group_id`, in the order of the specified index, `idx_type`, using a user-defined callback routine op. H5Literate1() does not recursively follow links into subgroups of the specified group.

  **Result:** \success{The return value of the first operator that returns
  non-zero, or zero if all members were processed with no
  operator returning non-zero.}
  \failure{Negative if an error occurs in the library, or the negative
  value returned by one of the operators.}

  Success:    The return value of the first operator that
  returns non-zero, or zero if all members were
  processed with no operator returning non-zero.

  Failure:    Negative if something goes wrong within the
  library, or the negative value returned by one
  of the operators.

  -------------------------------------------------------------------------

  **Call shape [`H5Literate1`](../../docs/core_catalog/bindings/document.lm2#L47142):**

  ```lm2
  document\hdf5\hdf5\H5Literate1(input_grp_id input_idx_type input_order input_idx input_op input_op_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Three parameters are used to manage progress of the iteration:
  idx_type, `order`, and `idx_p.`

  idx_type specifies the index to be used. If the links have
  not been indexed by the index type, they will first be sorted by
  that index then the iteration will begin; if the links have been
  so indexed, the sorting step will be unnecessary, so the iteration
  may begin more quickly. Valid values include the following:

  order specifies the order in which objects are to be inspected
  along the index `idx_type.` Valid values include the following:

  idx_p tracks the iteration and allows an iteration to be
  resumed if it was stopped before all members were processed. It is
  passed in by the application with a starting point and returned by
  the library with the point at which the iteration stopped.

  op_data is a user-defined pointer to the data required to
  process links in the course of the iteration. This pointer is
  passed back to each step of the iteration in the `op` callback
  function's `op_data` parameter. `op` is invoked for each link
  encounter.

  op_data is passed to and from each iteration and can be used to
  supply or aggregate information across iterations.

  Same pattern of behavior as H5Giterate().

  1.12.0 Function was deprecated in this release.

  -------------------------------------------------------------------------
  Function:    H5Literate1

  Purpose:     Iterates over links in a group, with user callback routine,
  according to the order within an index.

  Same pattern of behavior as H5Giterate.

  Note:        Deprecated in favor of H5Literate2

  deprecated: Deprecated in favor of H5Literate2().

  note: This function is also available through the H5Literate() macro.

  warning: The behavior of H5Literate1() is undefined if the link
  membership of `group_id` changes during the iteration.
  This does not limit the ability to change link destinations
  while iterating, but caution is advised.

  \callback_note

  since: 1.8.0

  see: H5Literate_by_name2(), H5Lvisit2(), H5Lvisit_by_name2()

  </details>

  **C implementation:** [H5Ldeprec.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ldeprec.c&lang=en#line-140)

  Source: [H5Ldeprec.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ldeprec.c&lang=en#line-119) · [H5Lpublic.h:1615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Lpublic.h&lang=en#line-1615) · [LMX adapter: document.lm2:47118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47118)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5399d02eef560e70).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Literate2`](../../docs/core_catalog/bindings/document.lm2#L47171)

  \op_data H5Literate2() iterates through the links in a file or group, `group_id`, in the order of the specified index, `idx_type`, using a user-defined callback routine op. H5Literate2() does not recursively follow links into subgroups of the specified group.

  **Result:** \success{The return value of the first operator that returns
  non-zero, or zero if all members were processed with no
  operator returning non-zero.}
  \failure{Negative if an error occurs in the library, or the negative
  value returned by one of the operators.}

  Success:    The return value of the first operator that
  returns non-zero, or zero if all members were
  processed with no operator returning non-zero.

  Failure:    Negative if something goes wrong within the
  library, or the negative value returned by one
  of the operators.

  -------------------------------------------------------------------------

  **Call shape [`H5Literate2`](../../docs/core_catalog/bindings/document.lm2#L47171):**

  ```lm2
  document\hdf5\hdf5\H5Literate2(input_grp_id input_idx_type input_order input_idx input_op input_op_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Three parameters are used to manage progress of the iteration:
  idx_type, `order`, and `idx_p.`

  idx_type specifies the index to be used. If the links have
  not been indexed by the index type, they will first be sorted by
  that index then the iteration will begin; if the links have been
  so indexed, the sorting step will be unnecessary, so the iteration
  may begin more quickly. Valid values include the following:

  order specifies the order in which objects are to be inspected
  along the index `idx_type.` Valid values include the following:

  idx_p tracks the iteration and allows an iteration to be
  resumed if it was stopped before all members were processed. It is
  passed in by the application with a starting point and returned by
  the library with the point at which the iteration stopped.

  op_data is a user-defined pointer to the data required to
  process links in the course of the iteration. This pointer is
  passed back to each step of the iteration in the `op` callback
  function's `op_data` parameter. `op` is invoked for each link
  encounter.

  op_data is passed to and from each iteration and can be used to
  supply or aggregate information across iterations.

  Same pattern of behavior as H5Giterate().

  -------------------------------------------------------------------------
  Function:    H5Literate2

  Purpose:     Iterates over links in a group, with user callback routine,
  according to the order within an index.

  Same pattern of behavior as H5Giterate.

  note: This function is also available through the H5Literate() macro.

  warning: The behavior of H5Literate2() is undefined if the link
  membership of `group_id` changes during the iteration.
  This does not limit the ability to change link destinations
  while iterating, but caution is advised.

  \callback_note

  since: 1.12.0

  see: H5Literate_by_name2(), H5Lvisit2(), H5Lvisit_by_name2()

  </details>

  **C implementation:** [H5L.c:1614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-1614)

  Source: [H5L.c:1595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-1595) · [H5Lpublic.h:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Lpublic.h&lang=en#line-844) · [LMX adapter: document.lm2:47147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47147)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b01970fa83e27a47).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Literate_async`](../../docs/core_catalog/bindings/document.lm2#L43874)

  ------------------------------------------------------------------------- Function: H5Literate_async

  **Result:** Success:    The return value of the first operator that
  returns non-zero, or zero if all members were
  processed with no operator returning non-zero.

  Failure:    Negative if something goes wrong within the
  library, or the negative value returned by one
  of the operators.

  -------------------------------------------------------------------------

  **Call shape [`H5Literate_async`](../../docs/core_catalog/bindings/document.lm2#L43874):**

  ```lm2
  document\hdf5\hdf5\H5Literate_async(input_app_file input_app_func input_app_line input_group_id input_idx_type input_order input_idx_p input_op input_op_data input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Asynchronous version of H5Literate2

  </details>

  **C implementation:** [H5L.c:1646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-1646)

  Source: [H5L.c:1629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-1629) · [H5Lpublic.h:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Lpublic.h&lang=en#line-926) · [LMX adapter: document.lm2:43846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43846)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_511a62db952c38f4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Literate_by_name1`](../../docs/core_catalog/bindings/document.lm2#L48308)

  \op_data \lapl_id

  **Result:** \success{The return value of the first operator that returns
  non-zero, or zero if all members were processed with no
  operator returning non-zero.}
  \failure{Negative if an error occurs in the library, or the negative
  value returned by one of the operators.}

  Success:    The return value of the first operator that
  returns non-zero, or zero if all members were
  processed with no operator returning non-zero.

  Failure:    Negative if something goes wrong within the
  library, or the negative value returned by one
  of the operators.

  -------------------------------------------------------------------------

  **Call shape [`H5Literate_by_name1`](../../docs/core_catalog/bindings/document.lm2#L48308):**

  ```lm2
  document\hdf5\hdf5\H5Literate_by_name1(input_loc_id input_group_name input_idx_type input_order input_idx input_op input_op_data input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Literate_by_name1() iterates through the links in a group
  specified by `loc_id` and `group_name`, in the order of the
  specified index, `idx_type`, using a user-defined callback routine
  op. H5Literate_by_name1() does not recursively follow links into
  subgroups of the specified group.

  idx_type specifies the index to be used. If the links have not
  been indexed by the index type, they will first be sorted by that
  index then the iteration will begin; if the links have been so
  indexed, the sorting step will be unnecessary, so the iteration may
  begin more quickly. Valid values include the following:

  order specifies the order in which objects are to be inspected
  along the index specified in `idx_type.` Valid values include the
  following:

  idx allows an interrupted iteration to be resumed; it is
  passed in by the application with a starting point and returned by
  the library with the point at which the iteration stopped.

  group_name is found to be a group, call it `subgroup_a`,
  H5Literate_by_name1() does not examine the members of `subgroup_a.`
  When recursive iteration is required, the application must handle the
  recursion, explicitly calling H5Literate_by_name1() on discovered
  subgroups.

  \callback_note

  1.12.0 Function H5Literate_by_name() was renamed to
  H5Literate_by_name1() and deprecated.
  1.8.8 Fortran subroutine added.

  -------------------------------------------------------------------------
  Function:    H5Literate_by_name1

  Purpose:     Iterates over links in a group, with user callback routine,
  according to the order within an index.

  Same pattern of behavior as H5Giterate.

  Note:        Deprecated in favor of H5Literate_by_name2

  deprecated: As of HDF5-1.12 this function has been deprecated in favor of
  the function H5Literate_by_name2() or the macro
  H5Literate_by_name().

  warning: H5Literate_by_name1() assumes that the membership of the group being
  iterated over remains unchanged through the iteration; if any of the
  links in the group change during the iteration, the function's
  behavior is undefined. Note, however, that objects pointed to by the
  links can be modified.

  note: H5Literate_by_name1() is not recursive. In particular, if a member of
  note: H5Literate_by_name1() is the same as H5Giterate(), except that
  H5Giterate() always proceeds in lexicographic order.

  since: 1.8.0

  </details>

  **C implementation:** [H5Ldeprec.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ldeprec.c&lang=en#line-223)

  Source: [H5Ldeprec.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ldeprec.c&lang=en#line-202) · [H5Lpublic.h:1689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Lpublic.h&lang=en#line-1689) · [LMX adapter: document.lm2:48281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48281)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_24e159476e92df86).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Literate_by_name2`](../../docs/core_catalog/bindings/document.lm2#L48245)

  \op_data \lapl_id H5Literate_by_name2() iterates through the links in a group specified by `loc_id` and `group_name`, in the order of the specified index, `idx_type`, using a user-defined callback routine op. H5Literate_by_name2() does not recursively follow links into subgroups of the specified group.

  **Result:** \success{The return value of the first operator that returns
  non-zero, or zero if all members were processed with no
  operator returning non-zero.}
  \failure{Negative if an error occurs in the library, or the negative
  value returned by one of the operators.}

  Success:    The return value of the first operator that
  returns non-zero, or zero if all members were
  processed with no operator returning non-zero.

  Failure:    Negative if something goes wrong within the
  library, or the negative value returned by one
  of the operators.

  -------------------------------------------------------------------------

  **Call shape [`H5Literate_by_name2`](../../docs/core_catalog/bindings/document.lm2#L48245):**

  ```lm2
  document\hdf5\hdf5\H5Literate_by_name2(input_loc_id input_group_name input_idx_type input_order input_idx input_op input_op_data input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  idx_type specifies the index to be used. If the links have not
  been indexed by the index type, they will first be sorted by that
  index then the iteration will begin; if the links have been so
  indexed, the sorting step will be unnecessary, so the iteration may
  begin more quickly. Valid values include the following:

  order specifies the order in which objects are to be inspected
  along the index specified in `idx_type.` Valid values include the
  following:

  idx_p allows an interrupted iteration to be resumed; it is
  passed in by the application with a starting point and returned by
  the library with the point at which the iteration stopped.

  group_name is found to be a group, call it `subgroup_a`,
  H5Literate_by_name2() does not examine the members of `subgroup_a.`
  When recursive iteration is required, the application must handle the
  recursion, explicitly calling H5Literate_by_name2() on discovered
  subgroups.

  -------------------------------------------------------------------------
  Function:    H5Literate_by_name2

  Purpose:     Iterates over links in a group, with user callback routine,
  according to the order within an index.

  Same pattern of behavior as H5Giterate.

  warning: H5Literate_by_name2() assumes that the membership of the group being
  iterated over remains unchanged through the iteration; if any of the
  links in the group change during the iteration, the function's
  behavior is undefined. Note, however, that objects pointed to by the
  links can be modified.

  note: H5Literate_by_name2() is not recursive. In particular, if a member of
  note: H5Literate_by_name2() is the same as H5Literate2(), except that
  H5Literate2() always proceeds in alphanumeric order.

  \callback_note

  since: 1.12.0

  see: H5Literate(), H5Lvisit()

  </details>

  **C implementation:** [H5L.c:1698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-1698)

  Source: [H5L.c:1678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-1678) · [H5Lpublic.h:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Lpublic.h&lang=en#line-933) · [LMX adapter: document.lm2:48216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48216)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_68877df5c3ebe8aa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lmove`](../../docs/core_catalog/bindings/document.lm2#L49575)

  H5Lmove() moves a link within an HDF5 file. The original link, src_name, is removed from `src_loc` and the new link, dst_name, is inserted at dst_loc. This change is accomplished as an atomic operation.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Lmove`](../../docs/core_catalog/bindings/document.lm2#L49575):**

  ```lm2
  document\hdf5\hdf5\H5Lmove(input_src_loc input_src_name input_dst_loc input_dst_name input_lcpl_id input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  src_loc and `src_name` identify the original link.
  src_loc is the original location identifier; `src_name` is
  the path to the link and is interpreted relative to `src_loc.`

  dst_loc and `dst_name` identify the new link. `dst_loc` is
  either a file or group identifier; `dst_name` is the path to
  the link and is interpreted relative to `dst_loc.`

  lcpl_id and `lapl_id` are the link creation and link access
  property lists, respectively, associated with the new link,
  dst_name.

  Through these property lists, several properties are available to
  govern the behavior of H5Lmove(). The property controlling creation
  of missing intermediate groups is set in the link creation property
  list with H5Pset_create_intermediate_group(); H5Lmove() ignores any
  other properties in the link creation property list. Properties
  controlling character encoding, link traversals, and external link
  prefixes are set in the link access property list with
  H5Pset_char_encoding(), H5Pset_nlinks(), and H5Pset_elink_prefix(),
  respectively.

  -------------------------------------------------------------------------
  Function:    H5Lmove

  Purpose:     Renames an object within an HDF5 file and moves it to a new
  group.  The original name SRC is unlinked from the group graph
  and then inserted with the new name DST (which can specify a
  new path for the object) as an atomic operation. The names
  are interpreted relative to SRC_LOC_ID and DST_LOC_ID,
  which are either file IDs or group ID.

  note: Note that H5Lmove() does not modify the value of the link; the new
  link points to the same object as the original link pointed to.
  Furthermore, if the object pointed to by the original link was already
  open with a valid object identifier, that identifier will remain valid
  after the call to H5Lmove().

  attention: Exercise care in moving links as it is possible to render data in
  a file inaccessible with H5Lmove(). If the link being moved is on
  the only path leading to an HDF5 object, that object may become
  permanently inaccessible in the file.

  since: 1.8.0

  -------------------------------------------------------------------------

  </details>

  **C implementation:** [H5L.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-90)

  Source: [H5L.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-75) · [H5Lpublic.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Lpublic.h&lang=en#line-111) · [LMX adapter: document.lm2:49538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-49538)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_623d52c2e35f12c8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lregister`](../../docs/core_catalog/bindings/document.lm2#L59095)

  H5Lregister() registers a class of user-defined links, or changes the behavior of an existing class.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Upstream example:**

  ```c
           H5L_TYPE_COMPLEX_A = 73
  ```

  **Call shape [`H5Lregister`](../../docs/core_catalog/bindings/document.lm2#L59095):**

  ```lm2
  document\hdf5\hdf5\H5Lregister(input_cls)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  cls is a pointer to a buffer containing a copy of the
  H5L_class_t struct. This struct is defined in H5Lpublic.h as
  follows:
  this H5L_class_t_snip

  The class definition passed with `cls` must include at least the
  following:
  An H5L_class_t version (which should be #H5L_LINK_CLASS_T_VERS)
  A link class identifier, `class_id`
  A traversal function, `trav_func`

  Remaining `struct` members are optional and may be passed as NULL.

  The link class passed in `class_id` must be in the user-definable
  range between #H5L_TYPE_UD_MIN and #H5L_TYPE_UD_MAX
  (see the table below) and will override
  any existing link class with that identifier.

  As distributed, valid values of `class_id` used in HDF5 include
  the following (defined in H5Lpublic.h):
  \link_types

  The hard and soft link class identifiers cannot be modified or
  reassigned, but the external link class is implemented as an
  example in the user-definable link class identifier range.
  H5Lregister() is used to register additional link classes. It could
  also be used to modify the behavior of the external link class,
  though that is not recommended.

  The following table summarizes existing link types and values and
  the reserved and user-definable link class identifier value ranges.
  <table>
  <tr>
  <th>Link class identifier or Value range</th>
  <th>Description</th>
  <th>Link class or label</th>
  </tr>
  <tr>
  <td>0 to 63</td>
  <td>Reserved range</td>
  <td></td>
  </tr>
  <tr>
  <td>64 to 255</td>
  <td>User-definable range</td>
  <td></td>
  </tr>
  <tr>
  <td>64</td>
  <td>Minimum user-defined value</td>
  <td>#H5L_TYPE_UD_MIN</td>
  </tr>
  <tr>
  <td>64</td>
  <td>External link</td>
  <td>#H5L_TYPE_EXTERNAL</td>
  </tr>
  <tr>
  <td>255</td>
  <td>Maximum user-defined value</td>
  <td>#H5L_TYPE_UD_MAX</td>
  </tr>
  <tr>
  <td>255</td>
  <td>Maximum value</td>
  <td>#H5L_TYPE_MAX</td>
  </tr>
  <tr>
  <td>-1</td>
  <td>Error</td>
  <td>#H5L_TYPE_ERROR</td>
  </tr>
  </table>

  Note that HDF5 internally registers user-defined link classes only
  by the numeric value of the link class identifier. An application,
  on the other hand, will generally use a name for a user-defined
  class, if for no other purpose than as a variable name. Assume,
  for example, that a complex link type is registered with the link
  class identifier 73 and that the code includes the following
  assignment:
  The application can refer to the link class with a term,
  H5L_TYPE_COMPLEX_A, that conveys meaning to a human reviewing
  the code, while HDF5 recognizes it by the more cryptic numeric
  identifier, 73.

  If you plan to distribute files or software with a
  user-defined link class, please contact the Help Desk at
  The HDF Group to help prevent collisions between `class_id`
  values. See below.
  As distributed with HDF5, the external link class is
  implemented as an example of a user-defined link class with
  #H5L_TYPE_EXTERNAL equal to #H5L_TYPE_UD_MIN. `class_id` in
  the H5L_class_t `struct` must not equal #H5L_TYPE_UD_MIN
  unless you intend to overwrite or modify the behavior of
  external links.
  H5Lregister() can be used only with link class identifiers
  in the user-definable range (see table above).
  The hard and soft links defined by the HDF5 library,
  #H5L_TYPE_HARD and #H5L_TYPE_SOFT, reside in the reserved
  range below #H5L_TYPE_UD_MIN and cannot be redefined or
  modified.
  H5Lis_registered() can be used to determine whether a desired
  link class identifier is available. \Emph{Note that this
  function will tell you only whether the link class identifier
  has been registered with the installed copy of HDF5; it
  cannot tell you whether the link class has been registered
  with The HDF Group.}
  #H5L_TYPE_MAX is the maximum allowed value for a link type
  identifier.
  #H5L_TYPE_UD_MIN equals #H5L_TYPE_EXTERNAL.
  #H5L_TYPE_UD_MAX equals #H5L_TYPE_MAX.
  #H5L_TYPE_ERROR indicates that an error has occurred.

  A user-defined link class is intended for use across an
  organization, among collaborators, or across a community of users.
  An application or library overlying HDF5 invokes a user-defined
  link class that must be shipped with the software.
  Files are distributed that make use of a user-defined link class.
  Or simply, a specific user-defined link class is thought to be
  widely useful.

  In such cases, you are encouraged to register that link class with
  The HDF Group's Helpdesk. The HDF Group maintains a registry of known
  user-defined link classes and tracks the selected link class
  identifiers. This registry is intended to reduce the risk of
  collisions between `class_id` values and to help coordinate the use
  of specialized link classes.

  -------------------------------------------------------------------------
  Function:	H5Lregister

  Purpose:	Registers a class of user-defined links, or changes the
  behavior of an existing class.

  The link class passed in will override any existing link
  class for the specified link class ID. It must at least
  include a H5L_class_t version (which should be
  H5L_LINK_CLASS_T_VERS), a link class ID, and a traversal
  function.

  attention: Important details and considerations include the following:
  note: \Bold{Registration with The HDF Group:}\n
  There are sometimes reasons to take a broader approach to registering
  a user-defined link class than just invoking H5Lregister(). For
  example:
  since: 1.8.0

  </details>

  **C implementation:** [H5L.c:1359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-1359)

  Source: [H5L.c:1342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-1342) · [H5Ldevelop.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ldevelop.h&lang=en#line-118) · [LMX adapter: document.lm2:59086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-59086)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_84071a3991ca5ddb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lunpack_elink_val`](../../docs/core_catalog/bindings/document.lm2#L45857)

  H5Lunpack_elink_val() decodes the external link information returned by H5Lget_val() in the `ext_linkval` buffer.

  **Result:** \herr_t

  Non-negative on success/ Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Lunpack_elink_val`](../../docs/core_catalog/bindings/document.lm2#L45857):**

  ```lm2
  document\hdf5\hdf5\H5Lunpack_elink_val(input_ext_linkval input_link_size input_flags input_filename input_obj_path)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ext_linkval should be the buffer set by H5Lget_val() and will
  consist of two NULL-terminated strings, the filename and object
  path, one after the other.

  Given this buffer, H5Lunpack_elink_val() creates pointers to the
  filename and object path within the buffer and returns them in
  filename and `obj_path`, unless they are passed in as NULL.

  H5Lunpack_elink_val() requires that `ext_linkval` contain a
  concatenated pair of null-terminated strings, so use of this
  function on a string that is not an external link `udata` buffer
  may result in a segmentation fault. This failure can be avoided by
  adhering to the following procedure:
  <ol>
  <li>Call H5Lget_info() to get the link type and the size of the
  link value.<li>
  <li>Verify that the link is an external link, i.e., that its link
  type is #H5L_TYPE_EXTERNAL.</li>
  <li>Call H5Lget_val() to get the link value.</li>
  <li>Call H5Lunpack_elink_val() to unpack that value.</li>
  </ol>

  -------------------------------------------------------------------------
  Function: H5Lunpack_elink_val

  Purpose: Given a buffer holding the "link value" from an external link,
  gets pointers to the information within the link value buffer.

  External link link values contain some flags and
  two NULL-terminated strings, one after the other.

  The FLAGS value will be filled in and FILENAME and
  OBJ_PATH will be set to pointers within ext_linkval (unless
  any of these values is NULL).

  Using this function on strings that aren't external link
  udata buffers can result in segmentation faults.

  since: 1.8.0

  </details>

  **C implementation:** [H5L.c:1930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-1930)

  Source: [H5L.c:1909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-1909) · [H5Lpublic.h:1242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Lpublic.h&lang=en#line-1242) · [LMX adapter: document.lm2:45838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45838)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_944358771bd84cf9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lunregister`](../../docs/core_catalog/bindings/document.lm2#L40563)

  H5Lunregister() unregisters a class of user-defined links, preventing them from being traversed, queried, moved, etc.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Lunregister`](../../docs/core_catalog/bindings/document.lm2#L40563):**

  ```lm2
  document\hdf5\hdf5\H5Lunregister(input_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:	H5Lunregister

  Purpose:	Unregisters a class of user-defined links, preventing them
  from being traversed, queried, moved, etc.

  A link class can be re-registered using H5Lregister().

  note: A link class can be re-registered using H5Lregister().

  since: 1.8.0

  </details>

  **C implementation:** [H5L.c:1412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-1412)

  Source: [H5L.c:1399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-1399) · [H5Ldevelop.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ldevelop.h&lang=en#line-273) · [LMX adapter: document.lm2:40554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-40554)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ca89e88663c4c2fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lvisit1`](../../docs/core_catalog/bindings/document.lm2#L46975)

  \op_data

  **Result:** \success{The return value of the first operator that returns
  non-zero, or zero if all members were processed with no
  operator returning non-zero.}
  \failure{Negative if an error occurs in the library, or the negative
  value returned by one of the operators.}

  Success:    The return value of the first operator that
  returns non-zero, or zero if all members were
  processed with no operator returning non-zero.

  Failure:    Negative if something goes wrong within the
  library, or the negative value returned by one
  of the operators.

  -------------------------------------------------------------------------

  **Call shape [`H5Lvisit1`](../../docs/core_catalog/bindings/document.lm2#L46975):**

  ```lm2
  document\hdf5\hdf5\H5Lvisit1(input_grp_id input_idx_type input_order input_op input_op_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Lvisit1() is a recursive iteration function to visit all links in
  and below a group in an HDF5 file, thus providing a mechanism for
  an application to perform a common set of operations across all of
  those links or a dynamically selected subset. For non-recursive
  iteration across the members of a group, see H5Literate1().

  The group serving as the root of the iteration is specified by its
  group or file identifier, `group_id.`

  Two parameters are used to establish the iteration: `idx_type` and
  order.

  idx_type specifies the index to be used. If the links have not
  been indexed by the index type, they will first be sorted by that
  index then the iteration will begin; if the links have been so
  indexed, the sorting step will be unnecessary, so the iteration may
  begin more quickly. Valid values include the following:

  Note that the index type passed in `idx_type` is a best effort
  setting. If the application passes in a value indicating iteration
  in creation order and a group is encountered that was not tracked
  in creation order, that group will be iterated over in
  lexicographic order by name, or name order. (Name order is the
  native order used by the HDF5 library and is always available.)

  order specifies the order in which objects are to be inspected
  along the index specified in `idx_type.` Valid values include the
  following:

  op is a callback function of type `H5L_iterate1_t` that is invoked
  for each link encountered.
  this H5L_iterate1_t_snip

  The `H5L_info1_t` struct is defined (in H5Lpublic.h) as follows:
  this H5L_info1_t_snip

  The possible return values from the callback function, and the
  effect of each, are as follows:
  Zero causes the visit iterator to continue, returning zero when
  all group members have been processed.
  A positive value causes the visit iterator to immediately
  return that positive value, indicating short-circuit success.
  A negative value causes the visit iterator to immediately
  return that value, indicating failure.

  The H5Lvisit1() `op_data` parameter is a user-defined pointer to
  the data required to process links in the course of the iteration.
  This pointer is passed back to each step of the iteration in the
  op callback function's `op_data` parameter.

  H5Lvisit1() and H5Ovisit1() are companion functions: one for
  examining and operating on links; the other for examining and
  operating on the objects that those links point to. Both functions
  ensure that by the time the function completes successfully, every
  link or object below the specified point in the file has been
  presented to the application for whatever processing the
  application requires.

  \callback_note

  1.12.0 Function was renamed from H5Lvisit() to H5Lvisit1() and
  deprecated.

  -------------------------------------------------------------------------
  Function:    H5Lvisit1

  Purpose:     Recursively visit all the links in a group and all
  the groups that are linked to from that group.  Links within
  each group are visited according to the order within the
  specified index (unless the specified index does not exist for
  a particular group, then the "name" index is used).

  NOTE: Each _link_ reachable from the initial group will only be
  visited once.  However, because an object may be reached from
  more than one link, the visitation may call the application's
  callback with more than one link that points to a particular
  _object_.

  Note:        Deprecated in favor of H5Lvisit2

  deprecated: As of HDF5-1.12 this function has been deprecated in favor of
  the function H5Lvisit2() or the macro H5Lvisit().

  since: 1.8.0

  </details>

  **C implementation:** [H5Ldeprec.c:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ldeprec.c&lang=en#line-494)

  Source: [H5Ldeprec.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ldeprec.c&lang=en#line-466) · [H5Lpublic.h:1765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Lpublic.h&lang=en#line-1765) · [LMX adapter: document.lm2:46955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46955)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_be13dfbe4d30ffb4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lvisit2`](../../docs/core_catalog/bindings/document.lm2#L47002)

  \op_data H5Lvisit2() is a recursive iteration function to visit all links in and below a group in an HDF5 file, thus providing a mechanism for an application to perform a common set of operations across all of those links or a dynamically selected subset. For non-recursive iteration across the members of a group, see H5Literate2().

  **Result:** \success{The return value of the first operator that returns
  non-zero, or zero if all members were processed with no
  operator returning non-zero.}
  \failure{Negative if an error occurs in the library, or the negative
  value returned by one of the operators.}

  Success:    The return value of the first operator that
  returns non-zero, or zero if all members were
  processed with no operator returning non-zero.

  Failure:    Negative if something goes wrong within the
  library, or the negative value returned by one
  of the operators.

  -------------------------------------------------------------------------

  **Call shape [`H5Lvisit2`](../../docs/core_catalog/bindings/document.lm2#L47002):**

  ```lm2
  document\hdf5\hdf5\H5Lvisit2(input_grp_id input_idx_type input_order input_op input_op_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The group serving as the root of the iteration is specified by its
  group or file identifier, `group_id.`

  Two parameters are used to establish the iteration: `idx_type` and
  order.

  idx_type specifies the index to be used. If the links have not
  been indexed by the index type, they will first be sorted by that
  index then the iteration will begin; if the links have been so
  indexed, the sorting step will be unnecessary, so the iteration may
  begin more quickly. Valid values include the following:

  Note that the index type passed in `idx_type` is a best effort
  setting. If the application passes in a value indicating iteration
  in creation order and a group is encountered that was not tracked
  in creation order, that group will be iterated over in
  lexicographic order by name, or name order. (Name order is the
  native order used by the HDF5 library and is always available.)

  order specifies the order in which objects are to be inspected
  along the index specified in `idx_type.` Valid values include the
  following:

  op is a callback function of type `H5L_iterate2_t` that is invoked
  for each link encountered.
  this H5L_iterate2_t_snip

  The `H5L_info2_t` struct is defined (in H5Lpublic.h) as follows:
  this H5L_info2_t_snip

  The possible return values from the callback function, and the
  effect of each, are as follows:
  Zero causes the visit iterator to continue, returning zero when
  all group members have been processed.
  A positive value causes the visit iterator to immediately
  return that positive value, indicating short-circuit success.
  A negative value causes the visit iterator to immediately
  return that value, indicating failure.

  The H5Lvisit2() `op_data` parameter is a user-defined pointer to
  the data required to process links in the course of the iteration.
  This pointer is passed back to each step of the iteration in the
  op callback function's `op_data` parameter.

  H5Lvisit2() and H5Ovisit2() are companion functions: one for
  examining and operating on links; the other for examining and
  operating on the objects that those links point to. Both functions
  ensure that by the time the function completes successfully, every
  link or object below the specified point in the file has been
  presented to the application for whatever processing the
  application requires.

  \callback_note

  -------------------------------------------------------------------------
  Function:    H5Lvisit2

  Purpose:     Recursively visit all the links in a group and all
  the groups that are linked to from that group.  Links within
  each group are visited according to the order within the
  specified index (unless the specified index does not exist for
  a particular group, then the "name" index is used).

  NOTE: Each _link_ reachable from the initial group will only be
  visited once.  However, because an object may be reached from
  more than one link, the visitation may call the application's
  callback with more than one link that points to a particular
  _object_.

  since: 1.12.0

  see: H5Literate()

  </details>

  **C implementation:** [H5L.c:1779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-1779)

  Source: [H5L.c:1753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-1753) · [H5Lpublic.h:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Lpublic.h&lang=en#line-1002) · [LMX adapter: document.lm2:46980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46980)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7cefee2c8796f81e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lvisit_by_name1`](../../docs/core_catalog/bindings/document.lm2#L47698)

  \op_data \lapl_id

  **Result:** \success{The return value of the first operator that returns
  non-zero, or zero if all members were processed with no
  operator returning non-zero.}
  \failure{Negative if an error occurs in the library, or the negative
  value returned by one of the operators.}

  Success:    The return value of the first operator that
  returns non-zero, or zero if all members were
  processed with no operator returning non-zero.

  Failure:    Negative if something goes wrong within the
  library, or the negative value returned by one
  of the operators.

  -------------------------------------------------------------------------

  **Call shape [`H5Lvisit_by_name1`](../../docs/core_catalog/bindings/document.lm2#L47698):**

  ```lm2
  document\hdf5\hdf5\H5Lvisit_by_name1(input_loc_id input_group_name input_idx_type input_order input_op input_op_data input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Lvisit_by_name1() is a recursive iteration function to visit all
  links in and below a group in an HDF5 file, thus providing a
  mechanism for an application to perform a common set of operations
  across all of those links or a dynamically selected subset. For
  non-recursive iteration across the members of a group, see
  H5Literate1().

  The group serving as the root of the iteration is specified by the
  loc_id / `group_name` parameter pair. `loc_id` specifies a
  file or group; group_name specifies either a group in the file
  (with an absolute name based in the file's root group) or a group
  relative to `loc_id.` If `loc_id` fully specifies the group that
  is to serve as the root of the iteration, group_name should be '.'
  (a dot). (Note that when `loc_id` fully specifies the group
  that is to serve as the root of the iteration, the user may wish to
  consider using H5Lvisit1() instead of H5Lvisit_by_name1().)

  Two parameters are used to establish the iteration: `idx_type` and
  order.

  idx_type specifies the index to be used. If the links have not
  been indexed by the index type, they will first be sorted by that
  index then the iteration will begin; if the links have been so
  indexed, the sorting step will be unnecessary, so the iteration may
  begin more quickly. Valid values include the following:

  Note that the index type passed in `idx_type` is a best effort
  setting. If the application passes in a value indicating iteration
  in creation order and a group is encountered that was not tracked
  in creation order, that group will be iterated over in
  lexicographic order by name, or name order. (Name order is the
  native order used by the HDF5 library and is always available.)

  order specifies the order in which objects are to be inspected
  along the index specified in `idx_type.` Valid values include the
  following:

  The `op` callback function, the related `H5L_info1_t`
  struct, and the effect that the callback function's return value
  has on the application are described in H5Lvisit1().

  The H5Lvisit_by_name1() `op_data` parameter is a user-defined
  pointer to the data required to process links in the course of the
  iteration. This pointer is passed back to each step of the
  iteration in the callback function's `op_data` parameter.

  lapl_id is a link access property list. In the general case,
  when default link access properties are acceptable, this can be
  passed in as #H5P_DEFAULT. An example of a situation that requires
  a non-default link access property list is when the link is an
  external link; an external link may require that a link prefix be
  set in a link access property list (see H5Pset_elink_prefix()).

  H5Lvisit_by_name1() and H5Ovisit_by_name1() are companion
  functions: one for examining and operating on links; the other for
  examining and operating on the objects that those links point to.
  Both functions ensure that by the time the function completes
  successfully, every link or object below the specified point in the
  file has been presented to the application for whatever processing
  the application requires.

  \callback_note

  1.12.0 Function renamed from H5Lvisit_by_name() to
  H5Lvisit_by_name1() and deprecated.

  -------------------------------------------------------------------------
  Function:    H5Lvisit_by_name1

  Purpose:     Recursively visit all the links in a group and all
  the groups that are linked to from that group.  Links within
  each group are visited according to the order within the
  specified index (unless the specified index does not exist for
  a particular group, then the "name" index is used).

  NOTE: Each _link_ reachable from the initial group will only be
  visited once.  However, because an object may be reached from
  more than one link, the visitation may call the application's
  callback with more than one link that points to a particular
  _object_.

  Note:        Deprecated in favor of H5Lvisit_by_name2

  deprecated: As of HDF5-1.12 this function has been deprecated in favor of
  the function H5Lvisit_by_name2() or the macro H5Lvisit_by_name().

  since: 1.8.0

  </details>

  **C implementation:** [H5Ldeprec.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ldeprec.c&lang=en#line-583)

  Source: [H5Ldeprec.c:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ldeprec.c&lang=en#line-555) · [H5Lpublic.h:1855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Lpublic.h&lang=en#line-1855) · [LMX adapter: document.lm2:47674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47674)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5126d8ade20a5436).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lvisit_by_name2`](../../docs/core_catalog/bindings/document.lm2#L47725)

  \op_data \lapl_id

  **Result:** \herr_t

  Success:    The return value of the first operator that
  returns non-zero, or zero if all members were
  processed with no operator returning non-zero.

  Failure:    Negative if something goes wrong within the
  library, or the negative value returned by one
  of the operators.

  -------------------------------------------------------------------------

  **Call shape [`H5Lvisit_by_name2`](../../docs/core_catalog/bindings/document.lm2#L47725):**

  ```lm2
  document\hdf5\hdf5\H5Lvisit_by_name2(input_loc_id input_group_name input_idx_type input_order input_op input_op_data input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Lvisit_by_name2() is a recursive iteration function to visit all
  links in and below a group in an HDF5 file, thus providing a
  mechanism for an application to perform a common set of operations
  across all of those links or a dynamically selected subset. For
  non-recursive iteration across the members of a group, see
  H5Literate2().

  The group serving as the root of the iteration is specified by the
  loc_id / `group_name` parameter pair. `loc_id` specifies a
  file or group; group_name specifies either a group in the file
  (with an absolute name based in the file's root group) or a group
  relative to `loc_id.` If `loc_id` fully specifies the group that
  is to serve as the root of the iteration, group_name should be '.'
  (a dot). (Note that when `loc_id` fully specifies the group
  that is to serve as the root of the iteration, the user may wish to
  consider using H5Lvisit2() instead of H5Lvisit_by_name2().)

  Two parameters are used to establish the iteration: `idx_type` and
  order.

  idx_type specifies the index to be used. If the links have not
  been indexed by the index type, they will first be sorted by that
  index then the iteration will begin; if the links have been so
  indexed, the sorting step will be unnecessary, so the iteration may
  begin more quickly. Valid values include the following:

  Note that the index type passed in `idx_type` is a best effort
  setting. If the application passes in a value indicating iteration
  in creation order and a group is encountered that was not tracked
  in creation order, that group will be iterated over in
  lexicographic order by name, or name order. (Name order is the
  native order used by the HDF5 library and is always available.)

  order specifies the order in which objects are to be inspected
  along the index specified in `idx_type.` Valid values include the
  following:

  The `op` callback function, the related `H5L_info2_t`
  struct, and the effect that the callback function's return value
  has on the application are described in H5Lvisit2().

  The H5Lvisit_by_name2() `op_data` parameter is a user-defined
  pointer to the data required to process links in the course of the
  iteration. This pointer is passed back to each step of the
  iteration in the callback function's `op_data` parameter.

  lapl_id is a link access property list. In the general case,
  when default link access properties are acceptable, this can be
  passed in as #H5P_DEFAULT. An example of a situation that requires
  a non-default link access property list is when the link is an
  external link; an external link may require that a link prefix be
  set in a link access property list (see H5Pset_elink_prefix()).

  H5Lvisit_by_name2() and H5Ovisit_by_name2() are companion
  functions: one for examining and operating on links; the other for
  examining and operating on the objects that those links point to.
  Both functions ensure that by the time the function completes
  successfully, every link or object below the specified point in the
  file has been presented to the application for whatever processing
  the application requires.

  \callback_note

  -------------------------------------------------------------------------
  Function:    H5Lvisit_by_name2

  Purpose:     Recursively visit all the links in a group and all
  the groups that are linked to from that group.  Links within
  each group are visited according to the order within the
  specified index (unless the specified index does not exist for
  a particular group, then the "name" index is used).

  NOTE: Each _link_ reachable from the initial group will only be
  visited once.  However, because an object may be reached from
  more than one link, the visitation may call the application's
  callback with more than one link that points to a particular
  _object_.

  since: 1.12.0

  </details>

  **C implementation:** [H5L.c:1853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-1853)

  Source: [H5L.c:1827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-1827) · [H5Lpublic.h:1087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Lpublic.h&lang=en#line-1087) · [LMX adapter: document.lm2:47703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47703)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_18ef63573bac9a4a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Object information and operations

| Arguments | Meaning and use |
| --- | --- |
| `loc_id`, `obj_id`, `object_id` | An open HDF5 object ID. Loc_id supplies the object relative to which a name is resolved; other IDs directly select a file, dataset, attribute or group. |
| `name`, `group_name`, `obj_name`, `src_name`, `dst_name`, `new_name` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `lapl_id`, `lcpl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `op_data` | An iteration/conversion callback and its user state. The callback receives current-object information according to its contract. |
| `fields`, `oinfo`, `idx_type`, `order`, `n`, `bufsize` | Index kind, iteration order and position n select an object. An info structure or capacity-bounded buffer receives metadata/name; fields selects requested information. |

- [`document\hdf5\H5Oare_mdc_flushes_disabled`](../../docs/core_catalog/bindings/document.lm2#L54337)

  ------------------------------------------------------------------------- H5Oare_mdc_flushes_disabled() determines if an HDF5 object (dataset, group, committed datatype) has had flushes of metadata entries disabled.

  **Result:** `are_disabled` will be set to `1` if an object has had flushes disabled
  and `0` if it has not had flushes disabled.
  \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Oare_mdc_flushes_disabled`](../../docs/core_catalog/bindings/document.lm2#L54337):**

  ```lm2
  document\hdf5\hdf5\H5Oare_mdc_flushes_disabled(input_object_id input_are_disabled)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The H5Oenable_mdc_flushes(), H5Odisable_mdc_flushes() and
  associated flush functions can be used to control the flushing of
  entries from a file's metadata cache. Metadata cache entries can be controlled
  at both the individual HDF5 object level (datasets, groups,
  committed datatypes) and the entire metadata cache level.

  -------------------------------------------------------------------------
  Function:    H5Oare_mdc_flushes_disabled

  Purpose:     Retrieve the object's "cork" status in the parameter "are_disabled":
  true if mdc flushes for the object is disabled
  false if mdc flushes for the object is not disabled

  Return error if the parameter "are_disabled" is not supplied

  note: HDF5 objects include datasets, groups, and committed datatypes.
  Only #hid_t identifiers that represent these objects can be passed to the function.
  note: Passing in a #hid_t identifier that represents any other HDF5 entity is
  considered an error.
  note: It is an error to pass an HDF5 file identifier
  (obtained from H5Fopen() or H5Fcreate()) to this function.

  since: 1.10.0

  </details>

  **C implementation:** [H5O.c:2167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-2167)

  Source: [H5O.c:2152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-2152) · [H5Opublic.h:1540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-1540) · [LMX adapter: document.lm2:54324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54324)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_08462fdad1a7b0ec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oclose`](../../docs/core_catalog/bindings/document.lm2#L42437)

  ------------------------------------------------------------------------- Function: H5Oclose

  **Result:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Oclose`](../../docs/core_catalog/bindings/document.lm2#L42437):**

  ```lm2
  document\hdf5\hdf5\H5Oclose(input_object_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Close an open file object.

  This is the companion to H5Oopen. It is used to close any
  open object in an HDF5 file (but not IDs are that not file
  objects, such as property lists and dataspaces). It has
  the same effect as calling H5Gclose, H5Dclose, or H5Tclose.

  </details>

  **C implementation:** [H5O.c:1910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-1910)

  Source: [H5O.c:1895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-1895) · [H5Opublic.h:1360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-1360) · [LMX adapter: document.lm2:42430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42430)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fbfd165df4c4c5b8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oclose_async`](../../docs/core_catalog/bindings/document.lm2#L44990)

  ------------------------------------------------------------------------- Function: H5Oclose_async

  **Result:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Oclose_async`](../../docs/core_catalog/bindings/document.lm2#L44990):**

  ```lm2
  document\hdf5\hdf5\H5Oclose_async(input_app_file input_app_func input_app_line input_object_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Asynchronous version of H5Oclose

  </details>

  **C implementation:** [H5O.c:1937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-1937)

  Source: [H5O.c:1927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-1927) · [H5Opublic.h:1367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-1367) · [LMX adapter: document.lm2:44972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44972)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8fd2614a95850358).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ocopy`](../../docs/core_catalog/bindings/document.lm2#L49534)

  ------------------------------------------------------------------------- H5Ocopy() copies the group, dataset or committed datatype specified by `src_name` from the file or group specified by src_loc_id to the destination location `dst_loc_id.`

  **Result:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Ocopy`](../../docs/core_catalog/bindings/document.lm2#L49534):**

  ```lm2
  document\hdf5\hdf5\H5Ocopy(input_src_loc_id input_src_name input_dst_loc_id input_dst_name input_ocpypl_id input_lcpl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The destination location, as specified in dst_loc_id, may
  be a group in the current file or a location in a different
  file. If dst_loc_id is a file identifier, the copy will be
  placed in that file's root group.

  The copy will be created with the path specified in `dst_name`,
  which must not pre-exist in the destination location. If
  dst_name already exists at the location `dst_loc_id`,
  H5Ocopy() will fail. If `dst_name` is an absolute path,
  the copy will be created relative to the file's root group.

  The copy of the object is created with the property lists
  specified by `ocpypl_id` and `lcpl_id.` #H5P_DEFAULT can be passed
  in for these property lists. The default behavior:

  - of the link creation property list is to NOT create
  intermediate groups.
  - of the flags specified by the object creation property list
  is described in H5Pset_copy_object().

  These property lists or flags can be modified to govern the
  behavior of H5Ocopy() as follows:

  - A flag controlling the creation of intermediate groups that
  may not yet exist is set in the link creation property list
  lcpl_id with H5Pset_create_intermediate_group().

  - Copying of committed datatypes can be tuned through the use
  of H5Pset_copy_object(), H5Padd_merge_committed_dtype_path(),
  H5Pset_mcdt_search_cb(), and related functions.

  - Flags controlling other aspects of object copying are set in the
  object copy property list `ocpypl_id` with H5Pset_copy_object().

  H5Ocopy() will always try to make a copy of the object specified
  in `src_name.`

  - If the object specified by `src_name` is a group containing a
  soft or external link, the default is that the new copy will
  contain a soft or external link with the same value as the
  original. See H5Pset_copy_object() for optional settings.

  - If the path specified in `src_name` is or contains a soft link
  or an external link, H5Ocopy() will copy the target object.
  Use H5Lcopy() if the intent is to create a new soft or external
  link with the same value as the original link.

  H5Ocopy() can be used to copy an object in an HDF5 file. If
  an object has been changed since it was opened, it should be
  written back to the file before using H5Ocopy(). The object
  can be written back either by closing the object (H5Gclose(),
  H5Oclose(), H5Dclose(), or H5Tclose()) or by flushing
  the HDF5 file (H5Fflush()).

  See Also:
  - Functions to modify the behavior of H5Ocopy():
  - H5Padd_merge_committed_dtype_path()
  - H5Pset_copy_object()
  - H5Pset_create_intermediate_group()
  - H5Pset_mcdt_search_cb()
  - `copying_committed` - A comprehensive
  discussion of copying committed datatypes (PDF) in
  Advanced Topics in HDF5

  1.8.9 Fortran subroutine introduced in this release.

  -------------------------------------------------------------------------
  Function:    H5Ocopy

  Purpose:     Copy an object (group or dataset) to destination location
  within a file or cross files. PLIST_ID is a property list
  which is used to pass user options and properties to the
  copy. The name, dst_name, must not already be taken by some
  other object in the destination group.

  H5Ocopy() will fail if the name of the destination object
  exists in the destination group.  For example,
  H5Ocopy(fid_src, "/dset", fid_dst, "/dset", ...)
  will fail if "/dset" exists in the destination file

  OPTIONS THAT HAVE BEEN IMPLEMENTED. H5O_COPY_SHALLOW_HIERARCHY_FLAG
  If this flag is specified, only immediate members of
  the group are copied. Otherwise (default), it will
  recursively copy all objects below the group
  H5O_COPY_EXPAND_SOFT_LINK_FLAG
  If this flag is specified, it will copy the objects
  pointed by the soft links.

  Otherwise (default), it
  will copy the soft link as they are
  H5O_COPY_WITHOUT_ATTR_FLAG
  If this flag is specified, it will copy object without
  copying attributes. Otherwise (default), it will
  copy object along with all its attributes
  H5O_COPY_EXPAND_REFERENCE_FLAG
  1) Copy object between two different files:
  When this flag is specified, it will copy objects that
  are pointed by the references and update the values of
  references in the destination file.

  Otherwise (default)
  the values of references in the destination will set to
  zero
  The current implementation does not handle references
  inside of other datatype structure. For example, if
  a member of compound datatype is reference, H5Ocopy()
  will copy that field as it is. It will not set the
  value to zero as default is used nor copy the object
  pointed by that field the flag is set
  2) Copy object within the same file:
  This flag does not have any effect to the H5Ocopy().

  Datasets or attributes of references are copied as they
  are, i.e. values of references of the destination object
  are the same as the values of the source object

  OPTIONS THAT MAY APPLY TO COPY IN THE FUTURE.
  H5O_COPY_EXPAND_EXT_LINK_FLAG
  If this flag is specified, it will expand the external links
  into new objects, Otherwise (default), it will keep external
  links as they are (default)

  PROPERTIES THAT MAY APPLY TO COPY IN FUTURE
  Change data layout such as chunk size
  Add filter such as data compression.
  Add an attribute to the copied object(s) that say the  date/time
  for the copy or other information about the source file.

  The intermediate group creation property should be passed in
  using the lcpl instead of the ocpypl.

  Usage:      H5Ocopy(src_loc_id, src_name, dst_loc_id, dst_name, ocpypl_id, lcpl_id)
  hid_t src_loc_id         IN: Source file or group identifier.
  const char *src_name     IN: Name of the source object to be copied
  hid_t dst_loc_id         IN: Destination file or group identifier
  const char *dst_name     IN: Name of the destination object
  hid_t ocpypl_id          IN: Properties which apply to the copy
  hid_t lcpl_id            IN: Properties which apply to the new hard link

  since: 1.8.0

  </details>

  **C implementation:** [H5O.c:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-527)

  Source: [H5O.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-452) · [H5Opublic.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-853) · [LMX adapter: document.lm2:49515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-49515)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ef43d33d729d0710).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ocopy_async`](../../docs/core_catalog/bindings/document.lm2#L44426)

  ------------------------------------------------------------------------- Function: H5Ocopy_async

  **Result:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Ocopy_async`](../../docs/core_catalog/bindings/document.lm2#L44426):**

  ```lm2
  document\hdf5\hdf5\H5Ocopy_async(input_app_file input_app_func input_app_line input_src_loc_id input_src_name input_dst_loc_id input_dst_name input_ocpypl_id input_lcpl_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Asynchronous version of H5Ocopy

  </details>

  **C implementation:** [H5O.c:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-552)

  Source: [H5O.c:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-542) · [H5Opublic.h:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-950) · [LMX adapter: document.lm2:44398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44398)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1232e2e5aeb30201).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Odecr_refcount`](../../docs/core_catalog/bindings/document.lm2#L42446)

  ------------------------------------------------------------------------- Function: H5Odecr_refcount

  **Result:** Success:	Non-negative
  Failure:	Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Odecr_refcount`](../../docs/core_catalog/bindings/document.lm2#L42446):**

  ```lm2
  document\hdf5\hdf5\H5Odecr_refcount(input_object_id)
  ```

  <a id="worked-capi_cac2dd5d7b073388"></a>
  **LMX example · `H5Odecr_refcount`**

  Check the HDF5 status after `H5Odecr_refcount`.

  ```lm2
  document\hdf5\hdf5\herr_t: status := document\hdf5\hdf5\H5Odecr_refcount(object_id)
  int: failed := status < 0
  ```

  Negative values indicate an error. Zero and positive values pass this check.

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:	Warning! This function is EXTREMELY DANGEROUS!
  Improper use can lead to FILE CORRUPTION, INACCESSIBLE DATA,
  and other VERY BAD THINGS!

  This function decrements the "hard link" reference count
  for an object. It should be used when user-defined links
  that reference an object by address are deleted, and only
  after H5Oincr_refcount has already been used.

  </details>

  **C implementation:** [H5O.c:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-954)

  Source: [H5O.c:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-936) · [H5Opublic.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-851) · [LMX adapter: document.lm2:42430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42430)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_cac2dd5d7b073388).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Odisable_mdc_flushes`](../../docs/core_catalog/bindings/document.lm2#L42457)

  ------------------------------------------------------------------------- H5Odisable_mdc_flushes(), H5Oenable_mdc_flushes() and associated flush functions can be used to control the flushing of entries from a file's metadata cache.

  **Result:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Odisable_mdc_flushes`](../../docs/core_catalog/bindings/document.lm2#L42457):**

  ```lm2
  document\hdf5\hdf5\H5Odisable_mdc_flushes(input_object_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function prevents an object's or cache's dirty metadata
  entries from being flushed from the cache by the usual cache
  eviction/flush policy. Instead, users must manually flush the
  cache or entries for individual objects via the appropriate
  H5Fflush(), H5Dflush(), H5Gflush(), H5Tflush(), and H5Oflush() calls.

  Metadata cache entries can be controlled at both the individual
  HDF5 object level (datasets, groups, committed datatypes)
  and the entire metadata cache level.

  -------------------------------------------------------------------------
  Function:    H5Odisable_mdc_flushes

  Purpose:     "Cork" an object, keeping dirty entries associated with the
  object in the metadata cache.

  note: HDF5 objects include datasets, groups, and committed datatypes.  Only
  #hid_t identifiers that represent these objects can be passed to the
  function.  Passing in a #hid_t identifier that represents any other
  HDF5 entity is considered an error.  It is an error to pass an HDF5
  file identifier (obtained from H5Fopen() or H5Fcreate()) to this
  function.  Misuse of this function can cause the cache to exhaust
  available memory.  Objects can be returned to the default automatic
  flush behavior with H5Oenable_mdc_flushes().  Flush prevention only
  pertains to new or dirty metadata entries.  Clean entries can be
  evicted from the cache.  Calling this function on an object that has
  already had flushes disabled will return an error.

  since: 1.10.0

  </details>

  **C implementation:** [H5O.c:2022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-2022)

  Source: [H5O.c:2010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-2010) · [H5Opublic.h:1456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-1456) · [LMX adapter: document.lm2:42430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42430)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7c3bfe7818211158).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oenable_mdc_flushes`](../../docs/core_catalog/bindings/document.lm2#L42468)

  ------------------------------------------------------------------------- H5Oenable_mdc_flushes(), H5Odisable_mdc_flushes() and associated flush functions can be used to control the flushing of entries from a file's metadata cache.

  **Result:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Oenable_mdc_flushes`](../../docs/core_catalog/bindings/document.lm2#L42468):**

  ```lm2
  document\hdf5\hdf5\H5Oenable_mdc_flushes(input_object_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function allows an object or cache's dirty metadata entries to be
  flushed from the cache by the usual cache eviction/flush policy.

  Metadata cache entries can be controlled at both the individual HDF5
  object level (datasets, groups, committed datatypes) and the entire
  metadata cache level.

  -------------------------------------------------------------------------
  Function:    H5Oenable_mdc_flushes

  Purpose:     "Uncork" an object, allowing dirty entries associated with
  the object to be flushed.

  note: HDF5 objects include datasets, groups, and committed datatypes.  Only
  #hid_t identifiers that represent these objects can be passed to the
  function.  Passing in a #hid_t identifier that represents any other
  HDF5 entity is considered an error.  It is an error to pass an HDF5
  file identifier (obtained from H5Fopen() or H5Fcreate()) to this
  function.  Using this function on an object that has not had flushes
  disabled is considered an error. The state of an object can be
  determined with H5Oare_mdc_flushes_disabled().  An object will be
  returned to the default flush algorithm when it is closed.  All objects
  will be returned to the default flush algorithm when the file is
  closed.  An object's entries will not necessarily be flushed as a
  result of calling this function.

  since: 1.10.0

  </details>

  **C implementation:** [H5O.c:2092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-2092)

  Source: [H5O.c:2080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-2080) · [H5Opublic.h:1499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-1499) · [LMX adapter: document.lm2:42430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42430)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_edc88602ee9883b8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oexists_by_name`](../../docs/core_catalog/bindings/document.lm2#L49375)

  ------------------------------------------------------------------------- H5Oexists_by_name() allows an application to determine whether the link `name` in the group or file specified with `loc_id` resolves to an HDF5 object to open or if the link dangles. The link may be of any type, but hard links will always resolve to objects and do not need to be verified.

  **Result:** Returns a positive value if the object pointed to by
  the `loc_id` and `name` combination exists.
  Returns 0 if the object pointed to by
  the `loc_id` and `name` combination does not exist.
  Returns a negative value when the function fails.

  Success:    true/false
  Failure:    FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Oexists_by_name`](../../docs/core_catalog/bindings/document.lm2#L49375):**

  ```lm2
  document\hdf5\hdf5\H5Oexists_by_name(input_loc_id input_name input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that H5Oexists_by_name() verifies only that the target
  object exists. If `name` includes either a relative path or
  an absolute path to the target link, intermediate steps
  along the path must be verified before the existence of
  the target link can be safely checked. If the path is not
  verified and an intermediate element of the path does not
  exist, H5Oexists_by_name() will fail. The example in the next
  paragraph illustrates one step-by-step method for verifying
  the existence of a link with a relative or absolute path.

  Example
  Use the following steps to verify the existence of
  the link `datasetD` in the `group` group1/group2/softlink_to_group3/,
  where `group1` is a member of the group specified by `loc_id`:

  - First, use H5Lexists() to verify that a link named `group1` exists.
  - If `group1` exists, use H5Oexists_by_name() to verify that the
  link `group1` resolves to an object.
  - If `group1` exists, use H5Lexists() again, this time with the name
  set to `group1`/group2, to verify that the link `group2` exists
  in `group1.`
  - If the `group2` link exists, use H5Oexists_by_name() to verify
  that `group1`/group2 resolves to an object.
  - If `group2` exists, use  H5Lexists() again, this time with the name
  set to `group1`/group2/softlink_to_group3, to verify that the
  link `softlink_to_group3` exists in `group2.`
  - If the `softlink_to_group3` link exists, use H5Oexists_by_name()
  to verify that `group1`/group2/softlink_to_group3 resolves to
  an object.
  - If `softlink_to_group3` exists, you can now safely use H5Lexists
  with the name set to `group1`/group2/softlink_to_group3/datasetD to
  verify that the target link, `datasetD`, exists.
  - And finally, if the link `datasetD` exists, use H5Oexists_by_name
  to verify that `group1`/group2/softlink_to_group3/datasetD
  resolves to an object.

  If the link to be verified is specified with an absolute path,
  the same approach should be used, but starting with the first
  link in the file's root group. For instance, if `datasetD`
  were in \c /group1/group2/softlink_to_group3, the first call to
  H5Lexists() would have name set to \c /group1.

  Note that this is an outline and does not include all the necessary
  details. Depending on circumstances, for example, an application
  may need to verify the type of an object also.

  1.8.11 Fortran subroutine introduced in this release.

  -------------------------------------------------------------------------
  Function:    H5Oexists_by_name

  Purpose:     Determine if a linked-to object exists

  warning: \Bold{Failure Modes:}
  warning: If `loc_id` and `name` both exist, but the combination does not
  resolve to an object, the function will return 0 (zero);
  the function does not fail in this case.
  warning: If either the location or the link specified by the `loc_id`
  and `name` combination does not exist, the function will fail,
  returning a negative value.
  warning: Note that verifying the existence of an object within an HDF5
  file is a multistep process.

  An application can be certain the
  object does not exist only if H5Lexists()  and H5Oexists_by_name()
  have been used to verify the existence of the links and groups
  in the hierarchy above that object. The example above, in the
  function description, provides a step-by-step description of
  that verification process.

  since: 1.8.5

  </details>

  **C implementation:** [H5O.c:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-999)

  Source: [H5O.c:988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-988) · [H5Opublic.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-379) · [LMX adapter: document.lm2:49345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-49345)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a3b340ab16c5b472).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oflush`](../../docs/core_catalog/bindings/document.lm2#L42414)

  ------------------------------------------------------------------------- Function: H5Oflush

  **Result:** Non-negative on success, negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Oflush`](../../docs/core_catalog/bindings/document.lm2#L42414):**

  ```lm2
  document\hdf5\hdf5\H5Oflush(input_obj_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Flushes all buffers associated with an object to disk.

  </details>

  **C implementation:** [H5O.c:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-632)

  Source: [H5O.c:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-622) · [H5Opublic.h:1407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-1407) · [LMX adapter: document.lm2:42405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42405)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_83f00433a10bca4a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oflush_async`](../../docs/core_catalog/bindings/document.lm2#L44968)

  ------------------------------------------------------------------------- Function: H5Oflush_async

  **Result:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Oflush_async`](../../docs/core_catalog/bindings/document.lm2#L44968):**

  ```lm2
  document\hdf5\hdf5\H5Oflush_async(input_app_file input_app_func input_app_line input_obj_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Asynchronous version of H5Oflush

  </details>

  **C implementation:** [H5O.c:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-656)

  Source: [H5O.c:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-646) · [H5Opublic.h:1414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-1414) · [LMX adapter: document.lm2:44949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44949)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9a9d2d789b418c14).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_comment`](../../docs/core_catalog/bindings/document.lm2#L53559)

  ------------------------------------------------------------------------- H5Oget_comment() retrieves the comment for the specified object in the buffer `comment.`

  **Result:** Upon success, returns the number of characters in the
  comment, not including the `NULL` terminator, or zero (`0`) if
  the object has no comment. The value returned may be larger
  than `bufsize.` Otherwise returns a negative value.

  **Call shape [`H5Oget_comment`](../../docs/core_catalog/bindings/document.lm2#L53559):**

  ```lm2
  document\hdf5\hdf5\H5Oget_comment(input_obj_id input_comment input_bufsize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The target object is specified by an identifier, `object_id.`

  The size in bytes of the buffer `comment`, including the `NULL`
  terminator, is specified in `bufsize.` If `bufsize` is unknown,
  a preliminary H5Oget_comment() call with the pointer `comment`
  set to `NULL` will return the size of the comment  without
  the `NULL` terminator.

  If `bufsize` is set to a smaller value than described above,
  only `bufsize` bytes of the comment, without a `NULL` terminator,
  are returned in `comment.`

  If an object does not have a comment, an empty string is
  returned in `comment.`

  1.8.11 Fortran subroutine introduced in this release.

  since: 1.8.0

  </details>

  **C implementation:** [H5O.c:1574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-1574)

  Source: [H5Opublic.h:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-1043) · [LMX adapter: document.lm2:53544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53544) · [H5Opublic.h:1081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-1081) · [LMX adapter: document.lm2:53544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53544)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0815762e743e7333).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_comment_by_name`](../../docs/core_catalog/bindings/document.lm2#L50366)

  ------------------------------------------------------------------------- H5Oget_comment_by_name() retrieves the comment for an object in the buffer `comment.`

  **Result:** Upon success, returns the number of characters in the comment,
  not including the `NULL` terminator, or zero (`0`) if the object
  has no comment. The value returned may be larger than `bufsize.`
  Otherwise returns a negative value.

  **Call shape [`H5Oget_comment_by_name`](../../docs/core_catalog/bindings/document.lm2#L50366):**

  ```lm2
  document\hdf5\hdf5\H5Oget_comment_by_name(input_loc_id input_name input_comment input_bufsize input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The target object is specified by `loc_id` and `name.`
  loc_id can specify any object in the file.
  name can be one of the following:

  - The name of the object relative to `loc_id`
  - An absolute name of the object, starting from \c /, the file's root group
  - A dot (`.`), if `loc_id` fully specifies the object

  The size in bytes of the comment, including the `NULL` terminator,
  is specified in `bufsize.` If `bufsize` is unknown, a preliminary
  H5Oget_comment_by_name() call with the pointer `comment` set
  to `NULL` will return the size of the comment  without
  the `NULL` terminator.

  If `bufsize` is set to a smaller value than described above,
  only `bufsize` bytes of the comment, without a `NULL` terminator,
  are returned in `comment.`

  If an object does not have a comment, an empty string is
  returned in `comment.`

  lapl_id contains a link access property list identifier. A
  link access property list can come into play when traversing
  links to access an object.

  1.8.11 Fortran subroutine introduced in this release.

  since: 1.8.0

  </details>

  **C implementation:** [H5O.c:1627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-1627)

  Source: [H5Opublic.h:1083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-1083) · [LMX adapter: document.lm2:50347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50347) · [H5Opublic.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-1133) · [LMX adapter: document.lm2:50347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50347)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_12861e848a603282).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_info1`](../../docs/core_catalog/bindings/document.lm2#L53122)

  ------------------------------------------------------------------------- H5Oget_info1() specifies an object by its identifier, `loc_id` , and retrieves the metadata describing that object in `oinfo.`

  **Result:** \herr_t

  **Call shape [`H5Oget_info1`](../../docs/core_catalog/bindings/document.lm2#L53122):**

  ```lm2
  document\hdf5\hdf5\H5Oget_info1(input_loc_id input_oinfo)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  1.10.5 The macro #H5Oget_info was removed and the function
  H5Oget_info1() was copied to H5Oget_info().
  1.10.3 Function H5Oget_info() was copied to H5Oget_info1(),
  and the macro #H5Oget_info was created.
  1.8.15 Added a note about the valid values for the `version`
  field in the H5O_hdr_info_t structure.
  1.8.11 Fortran subroutine introduced in this release.
  1.8.10 Added #H5O_type_t structure to the Description section. \n
  Separated H5O_hdr_info_t structure from #H5O_info_t in the
  Description section. \n
  Clarified the definition and implementation of the time fields.

  deprecated: As of HDF5-1.12 this function has been deprecated in favor of
  the function H5Oget_info3() or the macro #H5Oget_info.

  note: If you are iterating through a lot of different objects to
  retrieve information via the H5Oget_info() family of routines,
  you may see memory building up. This can be due to memory
  allocation for metadata, such as object headers and messages,
  when the iterated objects are put into the metadata cache.
  note:
  If the memory buildup is not desirable, you can configure a
  smaller cache via H5Fset_mdc_config() or set the file access
  property list via H5Pset_mdc_config(). A smaller sized cache
  will force metadata entries to be evicted from the cache,
  thus freeing the memory associated with the entries.

  since: 1.8.0

  </details>

  **C implementation:** [H5Odeprec.c:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=en#line-418)

  Source: [H5Opublic.h:1825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-1825) · [LMX adapter: document.lm2:53111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53111) · [H5Opublic.h:1869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-1869) · [LMX adapter: document.lm2:53111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53111)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c9a13f51b0d192b4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_info2`](../../docs/core_catalog/bindings/document.lm2#L53141)

  ------------------------------------------------------------------------- H5Oget_info2() specifies an object by its identifier, `loc_id` , and retrieves the metadata describing that object in `oinfo` , an H5O_info1_t `struct.` This `struct` type is described in H5Oget_info1().

  **Result:** \herr_t

  **Call shape [`H5Oget_info2`](../../docs/core_catalog/bindings/document.lm2#L53141):**

  ```lm2
  document\hdf5\hdf5\H5Oget_info2(input_loc_id input_oinfo input_fields)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The `fields` parameter contains flags to determine which fields will be filled in
  the H5O_info1_t `struct` returned in `oinfo.`
  These flags are defined in the H5Opublic.h file:

  \obj_info_fields

  deprecated: As of HDF5-1.12 this function has been deprecated in favor of
  the function H5Oget_info3() or the macro H5Oget_info().

  note: If you are iterating through a lot of different objects to
  retrieve information via the H5Oget_info() family of routines,
  you may see memory building up. This can be due to memory
  allocation for metadata, such as object headers and messages,
  when the iterated objects are put into the metadata cache.
  note:
  If the memory buildup is not desirable, you can configure a
  smaller cache via H5Fset_mdc_config() or set the file access
  property list via H5Pset_mdc_config(). A smaller sized cache
  will force metadata entries to be evicted from the cache,
  thus freeing the memory associated with the entries.

  since: 1.10.3

  </details>

  **C implementation:** [H5Odeprec.c:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=en#line-595)

  Source: [H5Opublic.h:1955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-1955) · [LMX adapter: document.lm2:53127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53127) · [H5Opublic.h:1995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-1995) · [LMX adapter: document.lm2:53127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53127)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b5988cd436d6e301).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_info3`](../../docs/core_catalog/bindings/document.lm2#L53159)

  ------------------------------------------------------------------------- H5Oget_info3() specifies an object by its identifier, `loc_id` , and retrieves the metadata describing that object in `oinfo.`

  **Result:** \herr_t

  **Call shape [`H5Oget_info3`](../../docs/core_catalog/bindings/document.lm2#L53159):**

  ```lm2
  document\hdf5\hdf5\H5Oget_info3(input_loc_id input_oinfo input_fields)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The `fields` parameter contains flags to determine which fields will be filled in
  the H5O_info2_t `struct` returned in `oinfo.`
  These flags are defined in the H5Opublic.h file:

  \obj_info_fields

  Example
  An example snippet from examples/h5_attribute.c:

  h5_attribute.c H5Oget_info3_snip

  note: If you are iterating through a lot of different objects to
  retrieve information via the H5Oget_info() family of routines,
  you may see memory building up. This can be due to memory
  allocation for metadata, such as object headers and messages,
  when the iterated objects are put into the metadata cache.
  note:
  If the memory buildup is not desirable, you can configure a
  smaller cache via H5Fset_mdc_config() or set the file access
  property list via H5Pset_mdc_config(). A smaller sized cache
  will force metadata entries to be evicted from the cache,
  thus freeing the memory associated with the entries.

  since: 1.12.0

  </details>

  **C implementation:** [H5O.c:1056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-1056)

  Source: [H5Opublic.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-472) · [LMX adapter: document.lm2:53146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53146) · [H5Opublic.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-513) · [LMX adapter: document.lm2:53146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53146)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3d94c463d9bbb77c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_info_by_idx1`](../../docs/core_catalog/bindings/document.lm2#L48048)

  -------------------------------------------------------------------------

  **Result:** \herr_t

  **Call shape [`H5Oget_info_by_idx1`](../../docs/core_catalog/bindings/document.lm2#L48048):**

  ```lm2
  document\hdf5\hdf5\H5Oget_info_by_idx1(input_loc_id input_group_name input_idx_type input_order input_n input_oinfo input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Oget_info_by_idx1() retrieves the metadata describing an
  object in the `struct` `oinfo`, as specified by the location,
  loc_id, group name, `group_name`, the index by which objects
  in that group are tracked, `idx_type`, the order by which the
  index is to be traversed, `order`, and an object's position
  n within that index.

  If `loc_id` fully specifies the group in which the object resides,
  group_name can be a dot (`.`).

  The link access property list, `lapl_id`, is not currently used;
  it should be passed in as #H5P_DEFAULT.

  1.10.5 The macro #H5Oget_info_by_idx was removed and the function
  H5Oget_info_by_idx() was copied to H5Oget_info_by_idx1().
  1.10.3 Function H5Oget_info_by_idx() was copied to H5Oget_info_by_idx1()
  and the macro #H5Oget_info_by_idx was created.
  1.8.11 Fortran subroutine introduced in this release.

  deprecated: As of HDF5-1.12 this function has been deprecated in favor of
  the function H5Oget_info_by_idx3() or the macro H5Oget_info_by_idx().

  since: 1.8.0

  </details>

  **C implementation:** [H5Odeprec.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=en#line-529)

  Source: [H5Opublic.h:1910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-1910) · [LMX adapter: document.lm2:48028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48028) · [H5Opublic.h:1952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-1952) · [LMX adapter: document.lm2:48028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48028)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9b6e86efbae1a570).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_info_by_idx2`](../../docs/core_catalog/bindings/document.lm2#L48075)

  -------------------------------------------------------------------------

  **Result:** \herr_t

  **Call shape [`H5Oget_info_by_idx2`](../../docs/core_catalog/bindings/document.lm2#L48075):**

  ```lm2
  document\hdf5\hdf5\H5Oget_info_by_idx2(input_loc_id input_group_name input_idx_type input_order input_n input_oinfo input_fields input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Oget_info_by_idx2() retrieves the metadata describing an
  object in the `struct` `oinfo`, as specified by the location,
  loc_id, group name, `group_name`, the index by which objects
  in that group are tracked, `idx_type`, the order by which the
  index is to be traversed, `order`, and an object's position
  n within that index.

  oinfo, in which the object information is returned, is a `struct` of
  type H5O_info1_t.  This and other `struct` types used
  by H5Oget_info_by_idx2() are described in H5Oget_info_by_idx1().

  If `loc_id` fully specifies the group in which the object resides,
  i`group_name` can be a dot (`.`).

  The `fields` parameter contains flags to determine which fields will be
  filled in the H5O_info1_t `struct` returned in `oinfo.`
  These flags are defined in the H5Opublic.h file:
  \obj_info_fields

  The link access property list, `lapl_id`, is not currently used;
  it should be passed in as #H5P_DEFAULT.

  deprecated: As of HDF5-1.12 this function is deprecated in favor of
  the function H5Oget_info_by_idx3() or the macro #H5Oget_info_by_idx.

  since: 1.10.3

  </details>

  **C implementation:** [H5Odeprec.c:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=en#line-710)

  Source: [H5Opublic.h:2037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-2037) · [LMX adapter: document.lm2:48053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48053) · [H5Opublic.h:2083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-2083) · [LMX adapter: document.lm2:48053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48053)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_125c821ecda578eb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_info_by_idx3`](../../docs/core_catalog/bindings/document.lm2#L48102)

  -------------------------------------------------------------------------

  **Result:** \herr_t

  **Call shape [`H5Oget_info_by_idx3`](../../docs/core_catalog/bindings/document.lm2#L48102):**

  ```lm2
  document\hdf5\hdf5\H5Oget_info_by_idx3(input_loc_id input_group_name input_idx_type input_order input_n input_oinfo input_fields input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Oget_info_by_idx3() retrieves the metadata describing an
  object in the `struct` `oinfo`, as specified by the location,
  loc_id, group name, `group_name`, the index by which objects
  in that group are tracked, `idx_type`, the order by which the
  index is to be traversed, `order`, and an object's position
  n within that index.

  If `loc_id` fully specifies the group in which the object resides,
  group_name can be a dot (`.`).

  The `fields` parameter contains flags to determine which fields will be filled in
  the H5O_info2_t `struct` returned in `oinfo.`
  These flags are defined in the H5Opublic.h file:
  \obj_info_fields

  The link access property list, `lapl_id`, is not currently used;
  it should be passed in as #H5P_DEFAULT.

  Example
  An example snippet from test/titerate.c:
  titerate.c H5Oget_info_by_idx3_snip

  since: 1.12.0

  </details>

  **C implementation:** [H5O.c:1218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-1218)

  Source: [H5Opublic.h:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-566) · [LMX adapter: document.lm2:48080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48080) · [H5Opublic.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-609) · [LMX adapter: document.lm2:48080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48080)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_cf8a053a0b36357c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_info_by_name1`](../../docs/core_catalog/bindings/document.lm2#L50195)

  ------------------------------------------------------------------------- H5Oget_info_by_name1() specifies an object's location and name, `loc_id` and `name`, respectively, and retrieves the metadata describing that object in `oinfo`, an H5O_info1_t `struct.`

  **Result:** \herr_t

  **Call shape [`H5Oget_info_by_name1`](../../docs/core_catalog/bindings/document.lm2#L50195):**

  ```lm2
  document\hdf5\hdf5\H5Oget_info_by_name1(input_loc_id input_name input_oinfo input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The `struct` H5O_info1_t is defined in H5Opublic.h and described
  in the H5Oget_info1() function entry.

  The link access property list, `lapl_id`, is not currently used;
  it should be passed in as #H5P_DEFAULT.

  1.10.5 The macro #H5Oget_info_by_name was removed and the function
  H5Oget_info_by_name1() was copied to H5Oget_info_by_name().
  1.10.3 Function H5Oget_info_by_name() was copied to H5Oget_info_by_name1()
  and the macro #H5Oget_info_by_name was created.
  1.8.8 Fortran 2003 subroutine and `h5o_info_t` derived type introduced
  in this release.

  deprecated: As of HDF5-1.12 this function has been deprecated in favor of
  the function H5Oget_info_by_name2() or the macro #H5Oget_info_by_name.

  since: 1.8.0

  </details>

  **C implementation:** [H5Odeprec.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=en#line-468)

  Source: [H5Opublic.h:1871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-1871) · [LMX adapter: document.lm2:50179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50179) · [H5Opublic.h:1908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-1908) · [LMX adapter: document.lm2:50179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50179)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1847d993ceb21a99).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_info_by_name2`](../../docs/core_catalog/bindings/document.lm2#L50218)

  ------------------------------------------------------------------------- H5Oget_info_by_name2() specifies an object's location and name, `loc_id` and name, respectively, and retrieves the metadata describing that object in `oinfo`, an H5O_info1_t `struct.`

  **Result:** \herr_t

  **Call shape [`H5Oget_info_by_name2`](../../docs/core_catalog/bindings/document.lm2#L50218):**

  ```lm2
  document\hdf5\hdf5\H5Oget_info_by_name2(input_loc_id input_name input_oinfo input_fields input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The `struct` H5O_info1_t is defined in H5Opublic.h and described
  in the H5Oget_info1() function entry.

  The `fields` parameter contains flags to determine which fields
  will be filled in the H5O_info1_t `struct` returned in
  oinfo. These flags are defined in the H5Opublic.h file:

  \obj_info_fields

  The link access property list, `lapl_id`, is not currently used;
  it should be passed in as #H5P_DEFAULT.

  deprecated: As of HDF5-1.12 this function has been deprecated in favor of
  the function H5Oget_info_by_name3() or the macro H5Oget_info_by_name().

  since: 1.10.3

  </details>

  **C implementation:** [H5Odeprec.c:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=en#line-646)

  Source: [H5Opublic.h:1997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-1997) · [LMX adapter: document.lm2:50200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50200) · [H5Opublic.h:2034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-2034) · [LMX adapter: document.lm2:50200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50200)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fe8e5af23855db88).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_info_by_name3`](../../docs/core_catalog/bindings/document.lm2#L50241)

  ------------------------------------------------------------------------- H5Oget_info_by_name3() specifies an object's location and name, loc_id and `name`, respectively, and retrieves the metadata describing that object in `oinfo`, an H5O_info2_t struct.

  **Result:** \herr_t

  **Call shape [`H5Oget_info_by_name3`](../../docs/core_catalog/bindings/document.lm2#L50241):**

  ```lm2
  document\hdf5\hdf5\H5Oget_info_by_name3(input_loc_id input_name input_oinfo input_fields input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The `fields` parameter contains flags to determine which fields will be filled in
  the H5O_info2_t `struct` returned in `oinfo.`
  These flags are defined in the H5Opublic.h file:

  \obj_info_fields

  The link access property list, `lapl_id`, is not currently used;
  it should be passed in as #H5P_DEFAULT.

  Example
  An example snippet from test/vol.c:
  vol.c H5Oget_info_by_name3_snip

  since: 1.12.0

  </details>

  **C implementation:** [H5O.c:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-1150)

  Source: [H5Opublic.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-515) · [LMX adapter: document.lm2:50223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50223) · [H5Opublic.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-550) · [LMX adapter: document.lm2:50223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50223)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f52c6e782c20e662).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_info_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L44710)

  **Call shape [`H5Oget_info_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L44710):**

  ```lm2
  document\hdf5\hdf5\H5Oget_info_by_name_async(input_app_file input_app_func input_app_line input_loc_id input_name input_oinfo input_fields input_lapl_id input_es_id)
  ```

  **C implementation:** [H5O.c:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-1175)

  Source: [H5Opublic.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-558) · [LMX adapter: document.lm2:44685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44685) · [H5Opublic.h:1676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-1676) · [LMX adapter: document.lm2:44685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44685)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bacc3378e0e24800).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_native_info`](../../docs/core_catalog/bindings/document.lm2#L53194)

  ------------------------------------------------------------------------- H5Oget_native_info() retrieves the native file format information for an object specified by `loc_id.`

  **Result:** \herr_t

  **Call shape [`H5Oget_native_info`](../../docs/core_catalog/bindings/document.lm2#L53194):**

  ```lm2
  document\hdf5\hdf5\H5Oget_native_info(input_loc_id input_oinfo input_fields)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The `fields` parameter indicates which fields to fill in
  H5O_native_info_t. Possible values defined in H5Opublic.h are:

  this H5O_native_info_fields_snip

  Example
  An example snippet from test/tfile.c:

  tfile.c H5Oget_native_info_snip

  since: 1.12.0

  </details>

  **C implementation:** [H5O.c:1281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-1281)

  Source: [H5Opublic.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-613) · [LMX adapter: document.lm2:53181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53181) · [H5Opublic.h:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-641) · [LMX adapter: document.lm2:53181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53181)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_457fc4ac49df69fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_native_info_by_idx`](../../docs/core_catalog/bindings/document.lm2#L48129)

  -------------------------------------------------------------------------

  **Result:** \herr_t

  **Call shape [`H5Oget_native_info_by_idx`](../../docs/core_catalog/bindings/document.lm2#L48129):**

  ```lm2
  document\hdf5\hdf5\H5Oget_native_info_by_idx(input_loc_id input_group_name input_idx_type input_order input_n input_oinfo input_fields input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Oget_native_info_by_idx() retrieves the native file format information for an object
  specified by `loc_id`, group name, `group_name`, the index by which
  objects in the group are tracked, `idx_type`, the order by which
  the index is to be traversed, `order` , and an object's position
  n within that index.

  The `fields` parameter indicates which fields to fill in H5O_native_info_t.
  Possible values defined in H5Opublic.h are:
  this H5O_native_info_fields_snip

  The link access property list, `lapl_id`, is not currently used;
  it should be passed in as #H5P_DEFAULT.

  since: 1.12.0

  </details>

  **C implementation:** [H5O.c:1394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-1394)

  Source: [H5Opublic.h:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-676) · [LMX adapter: document.lm2:48107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48107) · [H5Opublic.h:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-710) · [LMX adapter: document.lm2:48107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48107)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a52864e69c845ef2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_native_info_by_name`](../../docs/core_catalog/bindings/document.lm2#L50263)

  ------------------------------------------------------------------------- H5Oget_native_info_by_name() retrieves the native file format information for an object specified by `loc_id` and the name \p name.

  **Result:** \herr_t

  **Call shape [`H5Oget_native_info_by_name`](../../docs/core_catalog/bindings/document.lm2#L50263):**

  ```lm2
  document\hdf5\hdf5\H5Oget_native_info_by_name(input_loc_id input_name input_oinfo input_fields input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The `fields` parameter which fields to fill in H5O_native_info_t.
  Possible values defined in H5Opublic.h are:

  this H5O_native_info_fields_snip

  Example
  An example snippet from test/tfile.c:
  tfile.c H5Oget_native_info_by_name_snip

  since: 1.12.0

  </details>

  **C implementation:** [H5O.c:1331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-1331)

  Source: [H5Opublic.h:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-643) · [LMX adapter: document.lm2:50246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50246) · [H5Opublic.h:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-673) · [LMX adapter: document.lm2:50246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50246)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e25029acc1a6d278).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oincr_refcount`](../../docs/core_catalog/bindings/document.lm2#L42477)

  ------------------------------------------------------------------------- Function: H5Oincr_refcount

  **Result:** Success:	Non-negative
  Failure:	Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Oincr_refcount`](../../docs/core_catalog/bindings/document.lm2#L42477):**

  ```lm2
  document\hdf5\hdf5\H5Oincr_refcount(input_object_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:	Warning! This function is EXTREMELY DANGEROUS!
  Improper use can lead to FILE CORRUPTION, INACCESSIBLE DATA,
  and other VERY BAD THINGS!

  This function increments the "hard link" reference count
  for an object. It should be used when a user-defined link
  that references an object by address is created. When the
  link is deleted, H5Odecr_refcount should be used.

  </details>

  **C implementation:** [H5O.c:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-902)

  Source: [H5O.c:884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-884) · [H5Opublic.h:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-816) · [LMX adapter: document.lm2:42430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42430)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5b1ce120d7ea4f8e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Olink`](../../docs/core_catalog/bindings/document.lm2#L51048)

  ------------------------------------------------------------------------- H5Olink() creates a new hard link to an object in an HDF5 file. new_loc_id and \p `new_link_name` specify the location and name of the new link, while `object_id` identifies the object that the link points to.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Upstream example:**

  ```c

       // Creates a link creation property list (LCPL).
       hid_t lcpl_id = H5Pcreate(H5P_LINK_CREATE);

       // Sets "create missing intermediate groups" property in that LCPL.
       int status = H5Pset_create_intermediate_group(lcpl_id, true);

       // Creates a group without linking it into the file structure.
       hid_t gid  = H5Gcreate_anon(file_id, H5P_DEFAULT, H5P_DEFAULT);

       // Links group into file structure.
       status = H5Olink(gid, file_id, "/A/B01/C", lcpl_id, H5P_DEFAULT);

  ```

  **Call shape [`H5Olink`](../../docs/core_catalog/bindings/document.lm2#L51048):**

  ```lm2
  document\hdf5\hdf5\H5Olink(input_obj_id input_new_loc_id input_new_name input_lcpl_id input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Olink() is designed for two purposes:
  - To create the first hard link to an object that has just
  been created with H5Dcreate_anon(), H5Gcreate_anon(), or
  H5Tcommit_anon().
  - To add additional structure to an existing
  file so that, for example, an object can be shared among
  multiple groups.

  lcpl and `lapl` are the link creation and access property lists
  associated with the new link.

  Example:
  To create a new link to an object while simultaneously creating
  missing intermediate groups: Suppose that an application must
  create the group C with the path /A/B01/C but may not know
  at run time whether the groups A and B01 exist. The following
  code ensures that those groups are created if they are missing:

  Note that unless the object is intended to be temporary,
  the H5O_LINK call is mandatory if an object created with one
  of the H5*_CREATE_ANON functions (or with H5T_COMMIT_ANON)
  is to be retained in the file; without an H5O_LINK call,
  the object will not be linked into the HDF5 file structure
  and will be deleted when the file is closed.

  1.8.1 Fortran subroutine introduced in this release.

  -------------------------------------------------------------------------
  Function:	H5Olink

  Purpose:	Creates a hard link from NEW_NAME to the object specified
  by OBJ_ID using properties defined in the Link Creation
  Property List LCPL.

  This function should be used to link objects that have just
  been created.

  NEW_NAME is interpreted relative to
  NEW_LOC_ID, which is either a file ID or a
  group ID.

  since: 1.8.0

  </details>

  **C implementation:** [H5O.c:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-805)

  Source: [H5O.c:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-786) · [H5Opublic.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-714) · [LMX adapter: document.lm2:51029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51029)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_89b3bdb19e326fab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oopen`](../../docs/core_catalog/bindings/document.lm2#L49324)

  ------------------------------------------------------------------------- H5Oopen() opens a group, dataset, or committed (named) datatype specified by a location, `loc_id`, and a path name, `name`, in an HDF5 file.

  **Result:** \hid_ti{object}

  Success:    An open object identifier

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Oopen`](../../docs/core_catalog/bindings/document.lm2#L49324):**

  ```lm2
  document\hdf5\hdf5\H5Oopen(input_loc_id input_name input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function opens the object in the same manner as H5Gopen(), H5Topen(), and H5Dopen().
  However, H5Oopen() does not require the type of object to be known beforehand.
  This can be useful with user-defined links, for instance, when only a path may be known.

  H5Oopen() cannot be used to open a dataspace, attribute, property list, or file.

  Once an object of an unknown type has been opened with H5Oopen(),
  the type of that object can be determined by means of an H5Iget_type() call.

  loc_id may be a file, group, dataset, named datatype, or attribute.
  If an attribute is specified for `loc_id` then the object where the
  attribute is attached will be accessed.

  name must be the path to that object relative to `loc_id.`

  lapl_id is the link access property list associated with the link pointing to
  the object.  If default link access properties are appropriate, this can be
  passed in as #H5P_DEFAULT.

  When it is no longer needed, the opened object should be closed with
  H5Oclose(), H5Gclose(), H5Tclose(), or H5Dclose().

  1.8.1 Fortran subroutine introduced in this release.

  -------------------------------------------------------------------------
  Function:    H5Oopen

  Purpose:     Opens an object within an HDF5 file.

  This function opens an object in the same way that H5Gopen2,
  H5Topen2, and H5Dopen2 do. However, H5Oopen doesn't require
  the type of object to be known beforehand. This can be
  useful in user-defined links, for instance, when only a
  path is known.

  The opened object should be closed again with H5Oclose
  or H5Gclose, H5Tclose, or H5Dclose.

  since: 1.8.0

  </details>

  **C implementation:** [H5O.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-150)

  Source: [H5O.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-129) · [H5Opublic.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-234) · [LMX adapter: document.lm2:49310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-49310)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b49676ff35e602c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oopen_async`](../../docs/core_catalog/bindings/document.lm2#L44539)

  ------------------------------------------------------------------------- Function: H5Oopen_async

  **Result:** Success:    An open object identifier
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Oopen_async`](../../docs/core_catalog/bindings/document.lm2#L44539):**

  ```lm2
  document\hdf5\hdf5\H5Oopen_async(input_app_file input_app_func input_app_line input_loc_id input_name input_lapl_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Asynchronous version of H5Oopen

  </details>

  **C implementation:** [H5O.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-175)

  Source: [H5O.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-164) · [H5Opublic.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-283) · [LMX adapter: document.lm2:44515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44515)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4476a9829db0f5c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oopen_by_addr`](../../docs/core_catalog/bindings/document.lm2#L50922)

  ------------------------------------------------------------------------- H5Oopen_by_addr() opens a group, dataset, or committed (named) datatype using its address within an HDF5 file, `addr.` The resulting opened object is identical to an object opened with H5Oopen() and should be closed with H5Oclose() or an object-type-specific closing function (such as H5Gclose()) when no longer needed.

  **Result:** \hid_ti{object}

  Success:	An open object identifier
  Failure:	H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Oopen_by_addr`](../../docs/core_catalog/bindings/document.lm2#L50922):**

  ```lm2
  document\hdf5\hdf5\H5Oopen_by_addr(input_loc_id input_addr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  loc_id is a location identifier in the file.

  The object's address within the file, `addr`, is the byte offset of the first byte
  of the object header from the beginning of the HDF5 file space, i.e., from the
  beginning of the superblock (see the “HDF5 Storage Model” section of the The
  HDF5 Data Model and File Structure chapter of the  HDF5 User's Guide .)

  addr can be obtained via either of two function calls. H5Gget_objinfo() returns
  the object's address in the `objno` field of the H5G_stat_t `struct`;
  H5Lget_info() returns the address in the `address` field of the #H5L_info_t `struct.`

  The address of the HDF5 file on a physical device has no effect on H5Oopen_by_addr(),
  nor does the use of any file driver. As stated above, the object address is its
  offset within the HDF5 file; HDF5's file drivers will transparently map this to an
  address on a storage device.

  1.8.4 Fortran subroutine added in this release.

  -------------------------------------------------------------------------
  Function:	H5Oopen_by_addr

  Purpose:	Warning! This function is EXTREMELY DANGEROUS!
  Improper use can lead to FILE CORRUPTION, INACCESSIBLE DATA,
  and other VERY BAD THINGS!

  This function opens an object using its address within the
  HDF5 file, similar to an HDF5 hard link. The open object
  is identical to an object opened with H5Oopen() and should
  be closed with H5Oclose() or a type-specific closing
  function (such as H5Gclose() ).

  This function is very dangerous if called on an invalid
  address. For this reason, H5Oincr_refcount() should be
  used to prevent HDF5 from deleting any object that is
  referenced by address (e.g. by a user-defined link).
  H5Odecr_refcount() should be used when the object is
  no longer being referenced by address (e.g. when the UD link
  is deleted).

  The address of the HDF5 file on disk has no effect on
  H5Oopen_by_addr(), nor does the use of any unusual file
  drivers. The "address" is really the offset within the
  HDF5 file, and HDF5's file drivers will transparently
  map this to an address on disk for the filesystem.

  deprecated: As of HDF5-1.12 this function has been deprecated in favor of
  the function H5Oopen_by_token().

  warning: This function must be used with care!
  warning: Improper use can lead to inaccessible data, wasted space in the file,
  or   file corruption  .
  warning: This function is dangerous if called on an invalid address. The risk can be safely
  overcome by retrieving the object address with H5Gget_objinfo() or H5Lget_info()
  immediately before calling H5Oopen_by_addr(). The immediacy of the operation can be
  important; if time has elapsed and the object has been deleted from the file,
  the address will be invalid, and file corruption can result.

  since: 1.8.0

  </details>

  **C implementation:** [H5Odeprec.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=en#line-349)

  Source: [H5Odeprec.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=en#line-316) · [H5Opublic.h:1774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-1774) · [LMX adapter: document.lm2:50908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50908)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3b1bf348a5dee933).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oopen_by_idx`](../../docs/core_catalog/bindings/document.lm2#L47849)

  -------------------------------------------------------------------------

  **Result:** \hid_ti{object}

  Success:	An open object identifier
  Failure:	H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Oopen_by_idx`](../../docs/core_catalog/bindings/document.lm2#L47849):**

  ```lm2
  document\hdf5\hdf5\H5Oopen_by_idx(input_loc_id input_group_name input_idx_type input_order input_n input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Oopen_by_idx() opens the nth object in the group specified by `loc_id`
  and `group_name.`

  loc_id specifies a location identifier.
  group_name specifies the group relative to `loc_id` in which the object can be found.
  If `loc_id` fully specifies the group in which the object resides,
  group_name can be a dot (.).

  The specific object to be opened within the group is specified by the three parameters:
  idx_type, `order` and `n.`

  idx_type specifies the type of index by which objects are ordered.
  Valid index types include the following:

  order specifies the order in which the objects are to be referenced for the purposes
  of this function.  Valid orders include the following:

  Note that for #H5_ITER_NATIVE, rather than implying a particular order,
  it instructs the HDF5 library to iterate through the objects in the fastest
  available order, i.e., in a natural order.

  n specifies the position of the object within the index.  Note that this count is
  zero-based; 0 (zero) indicates that the function will return the value of the first object;
  if `n` is 5, the function will return the value of the sixth object; etc.

  lapl_id specifies the link access property list to be used in accessing the object.

  An object opened with this function should be closed when it is no longer needed so that
  resource leaks will not develop.  H5Oclose() can be used to close groups, datasets,
  or committed datatypes.

  1.8.1 Fortran subroutine introduced in this release.

  -------------------------------------------------------------------------
  Function:	H5Oopen_by_idx

  Purpose:	Opens an object within an HDF5 file, according to the offset
  within an index.

  This function opens an object in the same way that H5Gopen,
  H5Topen, and H5Dopen do. However, H5Oopen doesn't require
  the type of object to be known beforehand. This can be
  useful in user-defined links, for instance, when only a
  path is known.

  The opened object should be closed again with H5Oclose
  or H5Gclose, H5Tclose, or H5Dclose.

  since: 1.8.0

  </details>

  **C implementation:** [H5O.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-273)

  Source: [H5O.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-252) · [H5Opublic.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-308) · [LMX adapter: document.lm2:47830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47830)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_af2b16373e91b905).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oopen_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L43943)

  ------------------------------------------------------------------------- Function: H5Oopen_by_idx_async

  **Result:** Success:    An open object identifier
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Oopen_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L43943):**

  ```lm2
  document\hdf5\hdf5\H5Oopen_by_idx_async(input_app_file input_app_func input_app_line input_loc_id input_group_name input_idx_type input_order input_n input_lapl_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Asynchronous version of H5Oopen_by_idx

  </details>

  **C implementation:** [H5O.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-300)

  Source: [H5O.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-289) · [H5Opublic.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-371) · [LMX adapter: document.lm2:43913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43913)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_91617250828870a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oopen_by_token`](../../docs/core_catalog/bindings/document.lm2#L46389)

  ------------------------------------------------------------------------- H5Oopen_by_token() opens an object specified by the object identifier, `loc_id` and object token, `token.`

  **Result:** \hid_ti{object}

  Success:    An open object identifier
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Oopen_by_token`](../../docs/core_catalog/bindings/document.lm2#L46389):**

  ```lm2
  document\hdf5\hdf5\H5Oopen_by_token(input_loc_id input_token)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Oopen_by_token

  Purpose:     Same as H5Oopen_by_addr, but uses VOL-independent tokens.

  since: 1.12.0

  </details>

  **C implementation:** [H5O.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-346)

  Source: [H5O.c:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-335) · [H5Opublic.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-289) · [LMX adapter: document.lm2:46377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46377)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_88d47aa921d34aee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Orefresh`](../../docs/core_catalog/bindings/document.lm2#L42490)

  ------------------------------------------------------------------------- Function: H5Orefresh

  **Result:** Non-negative on success, negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Orefresh`](../../docs/core_catalog/bindings/document.lm2#L42490):**

  ```lm2
  document\hdf5\hdf5\H5Orefresh(input_oid)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Refreshes all buffers associated with an object.

  </details>

  **C implementation:** [H5O.c:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-733)

  Source: [H5O.c:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-723) · [H5Opublic.h:1443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-1443) · [LMX adapter: document.lm2:42481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42481)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8c7dfc68ec594289).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Orefresh_async`](../../docs/core_catalog/bindings/document.lm2#L45013)

  ------------------------------------------------------------------------- Function: H5Orefresh_async

  **Result:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Orefresh_async`](../../docs/core_catalog/bindings/document.lm2#L45013):**

  ```lm2
  document\hdf5\hdf5\H5Orefresh_async(input_app_file input_app_func input_app_line input_oid input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Asynchronous version of H5Orefresh

  </details>

  **C implementation:** [H5O.c:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-757)

  Source: [H5O.c:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-747) · [H5Opublic.h:1450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-1450) · [LMX adapter: document.lm2:44994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44994)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_801f3410be3e948d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oset_comment`](../../docs/core_catalog/bindings/document.lm2#L47473)

  ------------------------------------------------------------------------- H5Oset_comment() sets the comment for the specified object to the contents of `comment.` Any previously existing comment is overwritten.

  **Result:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Oset_comment`](../../docs/core_catalog/bindings/document.lm2#L47473):**

  ```lm2
  document\hdf5\hdf5\H5Oset_comment(input_obj_id input_comment)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The target object is specified by an identifier, `obj_id.`
  If `comment` is an empty string or a null pointer, any existing
  comment message is removed from the object.

  Comments should be relatively short, null-terminated, ASCII strings.

  Comments can be attached to any object that has an object
  header. Datasets, groups, and committed (named) datatypes have
  object headers. Symbolic links do not have object headers.

  If a comment is being added to an object attribute, this comment
  will be attached to the object to which the attribute belongs
  and not to the attribute itself.

  1.8.11 Fortran subroutine introduced in this release.

  -------------------------------------------------------------------------
  Function:    H5Oset_comment

  Purpose:     Gives the specified object a comment.  The COMMENT string
  should be a null terminated string.  An object can have only
  one comment at a time.  Passing NULL for the COMMENT argument
  will remove the comment property from the object.

  Note:        Deprecated in favor of using attributes on objects

  since: 1.8.0

  </details>

  **C implementation:** [H5O.c:1465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-1465)

  Source: [H5O.c:1450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-1450) · [H5Opublic.h:958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-958) · [LMX adapter: document.lm2:47462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47462)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1aa524728fdec25b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oset_comment_by_name`](../../docs/core_catalog/bindings/document.lm2#L48771)

  ------------------------------------------------------------------------- H5Oset_comment_by_name() sets the comment for the specified object to the contents of `comment.` Any previously existing comment is overwritten.

  **Result:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Oset_comment_by_name`](../../docs/core_catalog/bindings/document.lm2#L48771):**

  ```lm2
  document\hdf5\hdf5\H5Oset_comment_by_name(input_loc_id input_name input_comment input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The target object is specified by `loc_id` and `name.`
  loc_id can specify any object in the file.
  name can be one of the following:

  - The name of the object specified as a path relative to `loc_id`
  - An absolute name of the object, starting from \c /, the file's root group
  - A dot (`.`), if `loc_id` fully specifies the object

  If `comment` is an empty string or a null pointer, any existing
  comment message is removed from the object.

  Comments should be relatively short, null-terminated, ASCII strings.

  Comments can be attached to any object that has an object
  header. Datasets, groups, and committed (named) datatypes have
  object headers. Symbolic links do not have object headers.

  If a comment is being added to an object attribute, this comment
  will be attached to the object to which the attribute belongs
  and not to the attribute itself.

  lapl_id contains a link access property list identifier. A
  link access property list can come into play when traversing
  links to access an object.

  1.8.11 Fortran subroutine introduced in this release.

  -------------------------------------------------------------------------
  Function:    H5Oset_comment_by_name

  Purpose:     Gives the specified object a comment.  The COMMENT string
  should be a null terminated string.  An object can have only
  one comment at a time.  Passing NULL for the COMMENT argument
  will remove the comment property from the object.

  Note:        Deprecated in favor of using attributes on objects

  since: 1.8.0

  </details>

  **C implementation:** [H5O.c:1517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-1517)

  Source: [H5O.c:1502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-1502) · [H5Opublic.h:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-994) · [LMX adapter: document.lm2:48756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48756)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b9c318b6b1739e58).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Otoken_cmp`](../../docs/core_catalog/bindings/document.lm2#L53717)

  ------------------------------------------------------------------------- H5Otoken_cmp() compares two VOL connector object tokens, `token1` and `token2` for the file or group identifier specified by `loc_id.` Both object tokens must be from the same VOL connector class.

  **Result:** \herr_t

  Success:    Non-negative, with *cmp_value set to positive if
  token1 is greater than token2, negative if token2
  is greater than token1 and zero if token1 and
  token2 are equal.
  Failure:    Negative

  ---------------------------------------------------------------------------

  **Call shape [`H5Otoken_cmp`](../../docs/core_catalog/bindings/document.lm2#L53717):**

  ```lm2
  document\hdf5\hdf5\H5Otoken_cmp(input_loc_id input_token1 input_token2 input_cmp_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5O_token_t is defined in H5public.h as follows:
  H5public.h H5O_token_t_snip

  A comparison value, `cmp_value`, is returned, which indicates the
  result of the comparison:

  <table>
  <tr>
  <th>cmp_value</th>
  <th>Result</th>
  </tr>
  <tr>
  <td> > 0</td>
  <td> `token1` > `token2`</td>
  </tr>
  <tr>
  <td> < 0</td>
  <td>`token1` < `token2`</td>
  </tr>
  <tr>
  <td>0</td>
  <td>`token1` = `token2`</td>
  </tr>
  </table>

  Example
  An example snippet from test/links.c:
  links.c H5Otoken_cmp_snip

  ---------------------------------------------------------------------------
  Function:    H5Otoken_cmp

  Purpose:     Compares two VOL connector object tokens

  Note:        Both object tokens must be from the same VOL connector class

  since: 1.12.0

  </details>

  **C implementation:** [H5O.c:2224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-2224)

  Source: [H5O.c:2208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-2208) · [H5Opublic.h:1575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-1575) · [LMX adapter: document.lm2:53699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53699)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_aafac30717fbe8f2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Otoken_from_str`](../../docs/core_catalog/bindings/document.lm2#L50283)

  ------------------------------------------------------------------------- H5Otoken_from_str() deserializes a string, `token_str`, into a connector object token, `token`, for the object specified by the location identifier, `loc_id.`

  **Result:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  ---------------------------------------------------------------------------

  **Call shape [`H5Otoken_from_str`](../../docs/core_catalog/bindings/document.lm2#L50283):**

  ```lm2
  document\hdf5\hdf5\H5Otoken_from_str(input_loc_id input_token_str input_token)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ---------------------------------------------------------------------------
  Function:    H5Otoken_from_str

  Purpose:     Deserialize a string into a connector object token

  since: 1.12.0

  </details>

  **C implementation:** [H5O.c:2295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-2295)

  Source: [H5O.c:2284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-2284) · [H5Opublic.h:1648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-1648) · [LMX adapter: document.lm2:50268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50268)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_84f0eb3c5c55c54d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Otoken_to_str`](../../docs/core_catalog/bindings/document.lm2#L53737)

  ------------------------------------------------------------------------- H5Otoken_to_str() serializes a connector's object token specified by token and the location identifier for the object, `loc_id`, into a string, `token_str.`

  **Result:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  ---------------------------------------------------------------------------

  **Call shape [`H5Otoken_to_str`](../../docs/core_catalog/bindings/document.lm2#L53737):**

  ```lm2
  document\hdf5\hdf5\H5Otoken_to_str(input_loc_id input_token input_token_str)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ---------------------------------------------------------------------------
  Function:    H5Otoken_to_str

  Purpose:     Serialize a connector's object token into a string

  since: 1.12.0

  </details>

  **C implementation:** [H5O.c:2256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-2256)

  Source: [H5O.c:2245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-2245) · [H5Opublic.h:1627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-1627) · [LMX adapter: document.lm2:53722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53722)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d988d4ee553955de).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ovisit1`](../../docs/core_catalog/bindings/document.lm2#L47029)

  -------------------------------------------------------------------------

  **Result:** On success, returns the return value of the first operator
  that returns a positive value, or zero if all members were
  processed with no operator returning non-zero.

  On failure, returns a negative value if something goes wrong
  within the library, or the first negative value returned by
  an operator.

  Success:    The return value of the first operator that
  returns non-zero, or zero if all members were
  processed with no operator returning non-zero.

  Failure:    Negative if something goes wrong within the
  library, or the negative value returned by one
  of the operators.

  -------------------------------------------------------------------------

  **Call shape [`H5Ovisit1`](../../docs/core_catalog/bindings/document.lm2#L47029):**

  ```lm2
  document\hdf5\hdf5\H5Ovisit1(input_obj_id input_idx_type input_order input_op input_op_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Ovisit1() is a recursive iteration function to visit the
  object `obj_id` and, if `obj_id` is a group, all objects in
  and below it in an HDF5 file, thus providing a mechanism for
  an application to perform a common set of operations across all
  of those objects or a dynamically selected subset. For
  non-recursive iteration across the members of a group,
  see  H5Literate1().

  If `obj_id` is a group identifier, that group serves as the
  root of a recursive iteration. If `obj_id` is a file identifier,
  that file's root group serves as the root of the recursive
  iteration.  If `obj_id` is an attribute identifier,
  then the object where the attribute is attached will be iterated.
  If `obj_id` is any other type of object, such as a dataset or
  named datatype, there is no iteration.

  Two parameters are used to establish the iteration: `idx_type`
  and `order.`

  idx_type specifies the index to be used. If the links in
  a group have not been indexed by the index type, they will
  first be sorted by that index then the iteration will begin;
  if the links have been so indexed, the sorting step will be
  unnecessary, so the iteration may begin more quickly.

  Note that the index type passed in `idx_type` is a
  best effort  setting. If the application passes in
  a value indicating iteration in creation order and a group is
  encountered that was not tracked in creation order, that group
  will be iterated over in alphanumeric order by name, or
  name order .  ( Name order  is the native order
  used by the HDF5 library and is always available.)

  order specifies the order in which objects are to be inspected
  along the index specified in `idx_type.`

  H5Lvisit1() and H5Ovisit1() are companion functions: one for
  examining and operating on links; the other for examining
  and operating on the objects that those links point to. Both
  functions ensure that by the time the function completes
  successfully, every link or object below the specified point
  in the file has been presented to the application for whatever
  processing the application requires. These functions assume
  that the membership of the group being iterated over remains
  unchanged through the iteration; if any of the links in the
  group change during the iteration, the resulting behavior
  is undefined.

  1.10.5 The macro #H5Ovisit was removed and the function
  H5Ovisit1() was copied to H5Ovisit().
  1.10.3 Function H5Ovisit() was copied to H5Ovisit1(),
  and the macro #H5Ovisit was created.
  1.8.8 Fortran subroutine introduced in this release.

  -------------------------------------------------------------------------
  Function:	H5Ovisit1

  Purpose:     Recursively visit an object and all the objects reachable
  from it.  If the starting object is a group, all the objects
  linked to from that group will be visited.  Links within
  each group are visited according to the order within the
  specified index (unless the specified index does not exist for
  a particular group, then the "name" index is used).

  NOTE: Soft links and user-defined links are ignored during
  this operation.

  NOTE: Each _object_ reachable from the initial group will only
  be visited once.  If multiple hard links point to the same
  object, the first link to the object's path (according to the
  iteration index and iteration order given) will be used to in
  the callback about the object.

  deprecated: As of HDF5-1.12 this function has been deprecated in favor of
  the function H5Ovisit3() or the macro #H5Ovisit.

  since: 1.8.0

  </details>

  **C implementation:** [H5Odeprec.c:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=en#line-794)

  Source: [H5Odeprec.c:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=en#line-764) · [H5Opublic.h:2087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-2087) · [LMX adapter: document.lm2:47007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47007)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_22f8ea0d7cf02773).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ovisit2`](../../docs/core_catalog/bindings/document.lm2#L47058)

  -------------------------------------------------------------------------

  **Result:** On success, returns the return value of the first operator
  that returns a positive value, or zero if all members were
  processed with no operator returning non-zero.

  On failure, returns a negative value if something goes wrong
  within the library, or the first negative value returned by
  an operator.

  Success:    The return value of the first operator that
  returns non-zero, or zero if all members were
  processed with no operator returning non-zero.

  Failure:    Negative if something goes wrong within the
  library, or the negative value returned by one
  of the operators.

  -------------------------------------------------------------------------

  **Call shape [`H5Ovisit2`](../../docs/core_catalog/bindings/document.lm2#L47058):**

  ```lm2
  document\hdf5\hdf5\H5Ovisit2(input_obj_id input_idx_type input_order input_op input_op_data input_fields)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Ovisit2() is a recursive iteration function to visit the
  object `obj_id` and, if `obj_id` is a group, all objects in
  and below it in an HDF5 file, thus providing a mechanism for
  an application to perform a common set of operations across all
  of those objects or a dynamically selected subset. For
  non-recursive iteration across the members of a group,
  see H5Literate1().

  If `obj_id` is a group identifier, that group serves as the
  root of a recursive iteration. If `obj_id` is a file identifier,
  that file's root group serves as the root of the recursive
  iteration.  If `obj_id` is an attribute identifier,
  then the object where the attribute is attached will be iterated.
  If `obj_id` is any other type of object, such as a dataset or
  named datatype, there is no iteration.

  Two parameters are used to establish the iteration: `idx_type`
  and `order.`

  idx_type specifies the index to be used. If the links in
  a group have not been indexed by the index type, they will
  first be sorted by that index then the iteration will begin;
  if the links have been so indexed, the sorting step will be
  unnecessary, so the iteration may begin more quickly.

  Note that the index type passed in `idx_type` is a
  best effort  setting. If the application passes in
  a value indicating iteration in creation order and a group is
  encountered that was not tracked in creation order, that group
  will be iterated over in alphanumeric order by name, or
  name order .  ( Name order  is the native order
  used by the HDF5 library and is always available.)

  order specifies the order in which objects are to be inspected
  along the index specified in `idx_type.`

  The `fields` parameter contains flags to determine which fields will
  be retrieved by the `op` callback function. These flags are defined
  in the H5Opublic.h file:
  \obj_info_fields

  H5Lvisit() and H5Ovisit() are companion functions: one for
  examining and operating on links; the other for examining
  and operating on the objects that those links point to. Both
  functions ensure that by the time the function completes
  successfully, every link or object below the specified point
  in the file has been presented to the application for whatever
  processing the application requires. These functions assume
  that the membership of the group being iterated over remains
  unchanged through the iteration; if any of the links in the
  group change during the iteration, the resulting behavior
  is undefined.

  \callback_note

  -------------------------------------------------------------------------
  Function:    H5Ovisit2

  Purpose:     Recursively visit an object and all the objects reachable
  from it.  If the starting object is a group, all the objects
  linked to from that group will be visited.  Links within
  each group are visited according to the order within the
  specified index (unless the specified index does not exist for
  a particular group, then the "name" index is used).

  NOTE: Soft links and user-defined links are ignored during
  this operation.

  NOTE: Each _object_ reachable from the initial group will only
  be visited once.  If multiple hard links point to the same
  object, the first link to the object's path (according to the
  iteration index and iteration order given) will be used to in
  the callback about the object.

  NOTE: Add a parameter "fields" to indicate selection of
  object info to be retrieved to the callback "op".

  deprecated: As of HDF5-1.12 this function has been deprecated in favor of
  the function H5Ovisit3() or the macro #H5Ovisit.

  since: 1.10.3

  </details>

  **C implementation:** [H5Odeprec.c:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=en#line-986)

  Source: [H5Odeprec.c:953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=en#line-953) · [H5Opublic.h:2282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-2282) · [LMX adapter: document.lm2:47034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47034)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_43aa59222ebe92b2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ovisit3`](../../docs/core_catalog/bindings/document.lm2#L47087)

  -------------------------------------------------------------------------

  **Result:** On success, returns the return value of the first operator
  that returns a positive value, or zero if all members were
  processed with no operator returning non-zero.

  On failure, returns a negative value if something goes wrong
  within the library, or the first negative value returned by
  an operator.

  Success:    The return value of the first operator that
  returns non-zero, or zero if all members were
  processed with no operator returning non-zero.

  Failure:    Negative if something goes wrong within the
  library, or the negative value returned by one
  of the operators.

  -------------------------------------------------------------------------

  **Call shape [`H5Ovisit3`](../../docs/core_catalog/bindings/document.lm2#L47087):**

  ```lm2
  document\hdf5\hdf5\H5Ovisit3(input_obj_id input_idx_type input_order input_op input_op_data input_fields)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Ovisit3() is a recursive iteration function to visit the
  object `obj_id` and, if `obj_id` is a group, all objects in
  and below it in an HDF5 file, thus providing a mechanism for
  an application to perform a common set of operations across
  all of those objects or a dynamically selected subset.
  For non-recursive iteration across the members of a group,
  see H5Literate2().

  If `obj_id` is a group identifier, that group serves as the
  root of a recursive iteration. If `obj_id` is a file identifier,
  that file's root group serves as the root of the recursive
  iteration.  If `obj_id` is an attribute identifier,
  then the object where the attribute is attached will be iterated.
  If `obj_id` is any other type of object, such as a dataset or
  named datatype, there is no iteration.

  Two parameters are used to establish the iteration: `idx_type`
  and `order.`

  idx_type specifies the index to be used. If the links in
  a group have not been indexed by the index type, they will
  first be sorted by that index then the iteration will begin;
  if the links have been so indexed, the sorting step will be
  unnecessary, so the iteration may begin more quickly.

  Note that the index type passed in `idx_type` is a
  best effort  setting. If the application passes in
  a value indicating iteration in creation order and a group is
  encountered that was not tracked in creation order, that group
  will be iterated over in alphanumeric order by name, or
  name order .  ( Name order  is the native order
  used by the HDF5 library and is always available.)

  order specifies the order in which objects are to be inspected
  along the index specified in `idx_type.`

  The H5Ovisit3() `op_data` parameter is a user-defined pointer to the data
  required to process objects in the course of the iteration. This pointer
  is passed back to each step of the iteration in the callback
  function's `op_data` parameter.

  The `fields` parameter contains flags to determine which fields will
  be retrieved by the `op` callback function. These flags are defined
  in the H5Opublic.h file:
  \obj_info_fields

  H5Lvisit2() and H5Ovisit3() are companion functions: one for
  examining and operating on links; the other for examining
  and operating on the objects that those links point to. Both
  functions ensure that by the time the function completes
  successfully, every link or object below the specified point
  in the file has been presented to the application for whatever
  processing the application requires. These functions assume
  that the membership of the group being iterated over remains
  unchanged through the iteration; if any of the links in the
  group change during the iteration, the resulting behavior
  is undefined.

  \callback_note

  Example
  An example snippet from test/links.c:
  links.c H5Ovisit3_snip

  -------------------------------------------------------------------------
  Function:    H5Ovisit3

  Purpose:     Recursively visit an object and all the objects reachable
  from it.  If the starting object is a group, all the objects
  linked to from that group will be visited.  Links within
  each group are visited according to the order within the
  specified index (unless the specified index does not exist for
  a particular group, then the "name" index is used).

  NOTE: Soft links and user-defined links are ignored during
  this operation.

  NOTE: Each _object_ reachable from the initial group will only
  be visited once.  If multiple hard links point to the same
  object, the first link to the object's path (according to the
  iteration index and iteration order given) will be used to in
  the callback about the object.

  NOTE: Add a parameter "fields" to indicate selection of
  object info to be retrieved to the callback "op".

  since: 1.12.0

  </details>

  **C implementation:** [H5O.c:1709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-1709)

  Source: [H5O.c:1676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-1676) · [H5Opublic.h:1136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-1136) · [LMX adapter: document.lm2:47063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47063)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_655d5d3ed8e9ee48).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ovisit_by_name1`](../../docs/core_catalog/bindings/document.lm2#L47757)

  ------------------------------------------------------------------------- loc_id, that will serve as root of the iteration \idx_type

  **Result:** On success, returns the return value of the first operator
  that returns a positive value, or zero if all members were
  processed with no operator returning non-zero.

  On failure, returns a negative value if something goes wrong
  within the library, or the first negative value returned by
  an operator.

  Success:    The return value of the first operator that
  returns non-zero, or zero if all members were
  processed with no operator returning non-zero.

  Failure:    Negative if something goes wrong within the
  library, or the negative value returned by one
  of the operators.

  -------------------------------------------------------------------------

  **Call shape [`H5Ovisit_by_name1`](../../docs/core_catalog/bindings/document.lm2#L47757):**

  ```lm2
  document\hdf5\hdf5\H5Ovisit_by_name1(input_loc_id input_obj_name input_idx_type input_order input_op input_op_data input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Ovisit_by_name1() is a recursive iteration function to visit
  the object specified by the `loc_id` / `obj_name` parameter
  pair and, if that object is a group, all objects in and below it
  in an HDF5 file, thus providing a mechanism for an application to
  perform a common set of operations across all of those objects or
  a dynamically selected subset. For non-recursive iteration across
  the members of a group, see H5Literate1().

  The object serving as the root of the iteration is specified
  by the `loc_id` / `obj_name` parameter pair. `loc_id` specifies
  a file or an object in a file;  if `loc_id` is an attribute identifier,
  the object where the attribute is attached will be used.
  obj_name specifies either an object in the file (with an absolute
  name based on the file's root group) or an object name relative
  to `loc_id.` If `loc_id` fully specifies the object that is to serve
  as the root of the iteration, `obj_name` should be '`.`' (a dot).
  (Note that when `loc_id` fully specifies the object that is to serve
  as the root of the iteration, the user may wish to consider
  using H5Ovisit1() instead of H5Ovisit_by_name1().)

  Two parameters are used to establish the iteration: `idx_type`
  and `order.`

  idx_type specifies the index to be used. If the links in
  a group have not been indexed by the index type, they will
  first be sorted by that index then the iteration will begin;
  if the links have been so indexed, the sorting step will be
  unnecessary, so the iteration may begin more quickly.

  Note that the index type passed in `idx_type` is a
  best effort  setting. If the application passes in a
  value indicating iteration in creation order and a group is
  encountered that was not tracked in creation order, that group
  will be iterated over in alphanumeric order by name, or
  name order .  ( Name order  is the native order
  used by the HDF5 library and is always available.)

  order specifies the order in which objects are to be inspected
  along the index specified in `idx_type.`

  The `op` callback function and the effect of the callback
  function's return value on the application are described
  in H5Ovisit1().

  The H5O_info1_t `struct` is defined in H5Opublic.h
  and described in the H5Oget_info1() function entry.

  The H5Ovisit_by_name1() `op_data` parameter is a user-defined
  pointer to the data required to process objects in the course
  of the iteration. This pointer is passed back to each step of
  the iteration in the callback function's `op_data` parameter.

  lapl_id is a link access property list. In the general case,
  when default link access properties are acceptable, this can
  be passed in as #H5P_DEFAULT. An example of a situation that
  requires a non-default link access property list is when
  the link is an external link; an external link may require
  that a link prefix be set in a link access property list
  (see H5Pset_elink_prefix()).

  H5Lvisit_by_name1() and H5Ovisit_by_name1() are companion
  functions: one for examining and operating on links; the other
  for examining and operating on the objects that those links point to.
  Both functions ensure that by the time the function completes
  successfully, every link or object below the specified point
  in the file has been presented to the application for whatever
  processing the application requires.

  \callback_note

  1.10.5 The macro #H5Ovisit_by_name was removed and the function
  H5Ovisit_by_name1() was copied to #H5Ovisit_by_name.
  1.10.3 The H5Ovisit_by_name() function was renamed to H5Ovisit_by_name1(),
  and the macro #H5Ovisit_by_name was created.
  1.8.11 Fortran subroutine introduced in this release.

  -------------------------------------------------------------------------
  Function:    H5Ovisit_by_name1

  Purpose:     Recursively visit an object and all the objects reachable
  from it.  If the starting object is a group, all the objects
  linked to from that group will be visited.  Links within
  each group are visited according to the order within the
  specified index (unless the specified index does not exist for
  a particular group, then the "name" index is used).

  NOTE: Soft links and user-defined links are ignored during
  this operation.

  NOTE: Each _object_ reachable from the initial group will only
  be visited once.  If multiple hard links point to the same
  object, the first link to the object's path (according to the
  iteration index and iteration order given) will be used to in
  the callback about the object.

  deprecated: As of HDF5-1.12 this function has been deprecated in favor of
  the function H5Ovisit_by_name3() or the macro #H5Ovisit_by_name.

  since: 1.8.0

  </details>

  **C implementation:** [H5Odeprec.c:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=en#line-883)

  Source: [H5Odeprec.c:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=en#line-853) · [H5Opublic.h:2172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-2172) · [LMX adapter: document.lm2:47730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47730)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1913ce2a42f0d512).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ovisit_by_name2`](../../docs/core_catalog/bindings/document.lm2#L47791)

  ------------------------------------------------------------------------- loc_id, that will serve as root of the iteration \idx_type

  **Result:** On success, returns the return value of the first operator
  that returns a positive value, or zero if all members were
  processed with no operator returning non-zero.

  On failure, returns a negative value if something goes wrong
  within the library, or the first negative value returned by
  an operator.

  Success:    The return value of the first operator that
  returns non-zero, or zero if all members were
  processed with no operator returning non-zero.

  Failure:    Negative if something goes wrong within the
  library, or the negative value returned by one
  of the operators.

  -------------------------------------------------------------------------

  **Call shape [`H5Ovisit_by_name2`](../../docs/core_catalog/bindings/document.lm2#L47791):**

  ```lm2
  document\hdf5\hdf5\H5Ovisit_by_name2(input_loc_id input_obj_name input_idx_type input_order input_op input_op_data input_fields input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Ovisit_by_name2() is a recursive iteration function to visit
  the object specified by the `loc_id` / `obj_name` parameter
  pair and, if that object is a group, all objects in and below it
  in an HDF5 file, thus providing a mechanism for an application to
  perform a common set of operations across all of those objects or
  a dynamically selected subset. For non-recursive iteration across
  the members of a group, see #H5Literate.

  The object serving as the root of the iteration is specified
  by the `loc_id` / `obj_name` parameter pair. `loc_id` specifies
  a file or an object in a file;  if `loc_id` is an attribute identifier,
  the object where the attribute is attached will be used.
  obj_name specifies either an object in the file (with an absolute
  name based in the file's root group) or an object name relative
  to `loc_id.` If `loc_id` fully specifies the object that is to serve
  as the root of the iteration, `obj_name` should be '`.`' (a dot).
  (Note that when `loc_id` fully specifies the object that is to serve
  as the root of the iteration, the user may wish to consider
  using H5Ovisit2() instead of #H5Ovisit_by_name.)

  Two parameters are used to establish the iteration: `idx_type`
  and `order.`

  idx_type specifies the index to be used. If the links in
  a group have not been indexed by the index type, they will
  first be sorted by that index then the iteration will begin;
  if the links have been so indexed, the sorting step will be
  unnecessary, so the iteration may begin more quickly.

  Note that the index type passed in `idx_type` is a
  best effort  setting. If the application passes in a
  value indicating iteration in creation order and a group is
  encountered that was not tracked in creation order, that group
  will be iterated over in alphanumeric order by name, or
  name order .  ( Name order  is the native order
  used by the HDF5 library and is always available.)

  order specifies the order in which objects are to be inspected
  along the index specified in `idx_type.`

  The `op` callback function and the effect of the callback
  function's return value on the application are described
  in H5Ovisit2().

  The H5O_info1_t `struct` is defined in H5Opublic.h
  and described in the H5Oget_info1() function entry.

  The H5Ovisit_by_name2() `op_data` parameter is a user-defined
  pointer to the data required to process objects in the course
  of the iteration. This pointer is passed back to each step of
  the iteration in the callback function's `op_data` parameter.

  lapl_id is a link access property list. In the general case,
  when default link access properties are acceptable, this can
  be passed in as #H5P_DEFAULT. An example of a situation that
  requires a non-default link access property list is when
  the link is an external link; an external link may require
  that a link prefix be set in a link access property list
  (see H5Pset_elink_prefix()).

  The `fields` parameter contains flags to determine which fields will
  be retrieved by the `op` callback function. These flags are defined
  in the H5Opublic.h file:
  \obj_info_fields

  #H5Lvisit_by_name and #H5Ovisit_by_name are companion
  functions: one for examining and operating on links; the other
  for examining and operating on the objects that those links point to.
  Both functions ensure that by the time the function completes
  successfully, every link or object below the specified point
  in the file has been presented to the application for whatever
  processing the application requires.

  \callback_note

  -------------------------------------------------------------------------
  Function:    H5Ovisit_by_name2

  Purpose:     Recursively visit an object and all the objects reachable
  from it.  If the starting object is a group, all the objects
  linked to from that group will be visited.  Links within
  each group are visited according to the order within the
  specified index (unless the specified index does not exist for
  a particular group, then the "name" index is used).

  NOTE: Soft links and user-defined links are ignored during
  this operation.

  NOTE: Each _object_ reachable from the initial group will only
  be visited once.  If multiple hard links point to the same
  object, the first link to the object's path (according to the
  iteration index and iteration order given) will be used to in
  the callback about the object.

  NOTE: Add a parameter "fields" to indicate selection of
  object info to be retrieved to the callback "op".

  deprecated: As of HDF5-1.12 this function has been deprecated in favor of
  the function H5Ovisit_by_name3() or the macro #H5Ovisit_by_name.

  since: 1.10.3

  </details>

  **C implementation:** [H5Odeprec.c:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=en#line-1080)

  Source: [H5Odeprec.c:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=en#line-1047) · [H5Opublic.h:2370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-2370) · [LMX adapter: document.lm2:47762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47762)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7506c65d8b7907f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ovisit_by_name3`](../../docs/core_catalog/bindings/document.lm2#L47825)

  ------------------------------------------------------------------------- loc_id, that will serve as root of the iteration \idx_type

  **Result:** On success, returns the return value of the first operator
  that returns a positive value, or zero if all members were
  processed with no operator returning non-zero.

  On failure, returns a negative value if something goes wrong
  within the library, or the first negative value returned by
  an operator.

  Success:    The return value of the first operator that
  returns non-zero, or zero if all members were
  processed with no operator returning non-zero.

  Failure:    Negative if something goes wrong within the
  library, or the negative value returned by one
  of the operators.

  -------------------------------------------------------------------------

  **Call shape [`H5Ovisit_by_name3`](../../docs/core_catalog/bindings/document.lm2#L47825):**

  ```lm2
  document\hdf5\hdf5\H5Ovisit_by_name3(input_loc_id input_obj_name input_idx_type input_order input_op input_op_data input_fields input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Ovisit_by_name3() is a recursive iteration function to visit
  the object specified by the `loc_id` / `obj_name` parameter
  pair and, if that object is a group, all objects in and below it
  in an HDF5 file, thus providing a mechanism for an application to
  perform a common set of operations across all of those objects or
  a dynamically selected subset. For non-recursive iteration across
  the members of a group, see H5Literate2().

  The object serving as the root of the iteration is specified
  by the `loc_id` / `obj_name` parameter pair. `loc_id` specifies
  a file or an object in a file;  if `loc_id` is an attribute identifier,
  the object where the attribute is attached will be used.
  obj_name specifies either an object in the file (with an absolute
  name based on the file's root group) or an object name relative
  to `loc_id.` If `loc_id` fully specifies the object that is to serve
  as the root of the iteration, `obj_name` should be '`.`' (a dot).
  (Note that when `loc_id` fully specifies the object that is to serve
  as the root of the iteration, the user may wish to consider
  using H5Ovisit3() instead of H5Ovisit_by_name3().)

  Two parameters are used to establish the iteration: `idx_type`
  and `order.`

  idx_type specifies the index to be used. If the links in
  a group have not been indexed by the index type, they will
  first be sorted by that index then the iteration will begin;
  if the links have been so indexed, the sorting step will be
  unnecessary, so the iteration may begin more quickly.

  Note that the index type passed in `idx_type` is a
  best effort  setting. If the application passes in a
  value indicating iteration in creation order and a group is
  encountered that was not tracked in creation order, that group
  will be iterated over in alphanumeric order by name, or
  name order .  ( Name order  is the native order
  used by the HDF5 library and is always available.)

  order specifies the order in which objects are to be inspected
  along the index specified in `idx_type.`

  The H5Ovisit_by_name3() `op_data` parameter is a user-defined
  pointer to the data required to process objects in the course
  of the iteration. This pointer is passed back to each step of
  the iteration in the callback function's `op_data` parameter.

  lapl_id is a link access property list. In the general case,
  when default link access properties are acceptable, this can
  be passed in as #H5P_DEFAULT. An example of a situation that
  requires a non-default link access property list is when
  the link is an external link; an external link may require
  that a link prefix be set in a link access property list
  (see H5Pset_elink_prefix()).

  The `fields` parameter contains flags to determine which fields will
  be retrieved by the `op` callback function. These flags are defined
  in the H5Opublic.h file:
  \obj_info_fields

  H5Lvisit_by_name2() and H5Ovisit_by_name3() are companion
  functions: one for examining and operating on links; the other
  for examining and operating on the objects that those links point to.
  Both functions ensure that by the time the function completes
  successfully, every link or object below the specified point
  in the file has been presented to the application for whatever
  processing the application requires.

  \callback_note

  Example
  An example snippet from test/links.c:
  links.c H5Ovisit_by_name3_snip

  -------------------------------------------------------------------------
  Function:    H5Ovisit_by_name3

  Purpose:     Recursively visit an object and all the objects reachable
  from it.  If the starting object is a group, all the objects
  linked to from that group will be visited.  Links within
  each group are visited according to the order within the
  specified index (unless the specified index does not exist for
  a particular group, then the "name" index is used).

  NOTE: Soft links and user-defined links are ignored during
  this operation.

  NOTE: Each _object_ reachable from the initial group will only
  be visited once.  If multiple hard links point to the same
  object, the first link to the object's path (according to the
  iteration index and iteration order given) will be used to in
  the callback about the object.

  NOTE: Add a parameter "fields" to indicate selection of
  object info to be retrieved to the callback "op".

  since: 1.12.0

  </details>

  **C implementation:** [H5O.c:1788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-1788)

  Source: [H5O.c:1755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-1755) · [H5Opublic.h:1230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Opublic.h&lang=en#line-1230) · [LMX adapter: document.lm2:47796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47796)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b9a9549fa5cba494).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5open`](../../docs/core_catalog/bindings/document.lm2#L58925)

  ------------------------------------------------------------------------- Function: H5open

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5open`](../../docs/core_catalog/bindings/document.lm2#L58925):**

  ```lm2
  document\hdf5\hdf5\H5open()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Initialize the library.  This is normally called
  automatically, but if you find that an HDF5 library function
  is failing inexplicably, then try calling this function
  first.

  </details>

  **C implementation:** [H5.c:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=en#line-1060)

  Source: [H5.c:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=en#line-1047) · [H5public.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5public.h&lang=en#line-521) · [LMX adapter: document.lm2:58885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58885)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0cf92d0ab7df8823).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Convenience attribute operations

| Arguments | Meaning and use |
| --- | --- |
| `loc_id` | An open HDF5 object ID. Loc_id supplies the object relative to which a name is resolved; other IDs directly select a file, dataset, attribute or group. |
| `obj_name`, `attr_name`, `name` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `mem_type_id` | A datatype ID. Mem_type_id describes the in-memory representation separately from a dataset’s stored datatype. |
| `dims`, `rank` | A dataspace/selection: rank/dims describes shape, and start/stride/count/block defines a hyperslab. Mem_space_id and file_space_id map selected memory and file elements. |
| `size` | Index kind, iteration order and position n select an object. An info structure or capacity-bounded buffer receives metadata/name; fields selects requested information. |
| `data`, `buffer`, `attr_data`, `type_size`, `type_class` | Attribute/dataset data or a datatype’s textual description. A get/read buffer receives values; set/make takes source values. Type_size/type_class reports element information. |

- [`document\hdf5\H5LTfind_attribute`](../../docs/core_catalog/bindings/document.lm2#L47410)

  ------------------------------------------------------------------------- H5LTfind_attribute() determines whether an attribute named name exists attached to the object specified by `loc_id.`

  **Result:** \htri_t

  An htri_t value cast to herr_t
  Exists:         Positive
  Does not exist: 0
  Error:          Negative
  -------------------------------------------------------------------------

  **Call shape [`H5LTfind_attribute`](../../docs/core_catalog/bindings/document.lm2#L47410):**

  ```lm2
  document\hdf5\hdf5\H5LTfind_attribute(input_loc_id input_name)
  ```

  <a id="worked-capi_49844accc28ae356"></a>
  **LMX example · `H5LTfind_attribute`**

  Check the HDF5 status after `H5LTfind_attribute`.

  ```lm2
  document\hdf5\hdf5\H5HL_DLL_herr_t: status := document\hdf5\hdf5\H5LTfind_attribute(loc_id name)
  int: failed := status < 0
  ```

  Negative values indicate an error. Zero and positive values pass this check.

  <details>
  <summary>Details from the library documentation</summary>

  loc_id must be an object identifier and `name`
  must specify an attribute that is expected to be attached
  to that object.

  -------------------------------------------------------------------------
  Function: H5LTfind_attribute

  Purpose:  Checks if an attribute named attr_name exists attached to
  the object loc_id

  TODO:     Overloading herr_t is not a great idea. This function either
  needs to be rewritten to take a Boolean out parameter in
  HDF5 2.0 or possibly even eliminated entirely as it simply
  wraps H5Aexists.

  </details>

  **C implementation:** [H5LT.c:1719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1719)

  Source: [H5LT.c:1701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1701) · [H5LTpublic.h:1477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-1477) · [LMX adapter: document.lm2:47399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47399)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_49844accc28ae356).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute`](../../docs/core_catalog/bindings/document.lm2#L48879)

  ------------------------------------------------------------------------- H5LTget_attribute() reads an attribute named attr_name with the memory type `mem_type_id.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments: Private function

  -------------------------------------------------------------------------

  **Call shape [`H5LTget_attribute`](../../docs/core_catalog/bindings/document.lm2#L48879):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute(input_loc_id input_obj_name input_attr_name input_mem_type_id input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5LTget_attribute

  Purpose: Reads an attribute named attr_name with the memory type mem_type_id

  </details>

  **C implementation:** [H5LT.c:3213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-3213)

  Source: [H5LT.c:3200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-3200) · [H5LTpublic.h:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-1002) · [LMX adapter: document.lm2:48862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48862)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a9db66a5540eb44b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_char`](../../docs/core_catalog/bindings/document.lm2#L48947)

  ------------------------------------------------------------------------- H5LTget_attribute_char() reads an attribute named attr_name that is attached to the object specified by the name `obj_name.` The datatype of the attribute is #H5T_NATIVE_CHAR.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTget_attribute_char`](../../docs/core_catalog/bindings/document.lm2#L48947):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_char(input_loc_id input_obj_name input_attr_name input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5LTget_attribute_char

  Purpose: Reads an attribute named attr_name

  </details>

  **C implementation:** [H5LT.c:2958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-2958)

  Source: [H5LT.c:2946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-2946) · [H5LTpublic.h:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-1054) · [LMX adapter: document.lm2:48931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48931)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2d301b7ee27059bd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_double`](../../docs/core_catalog/bindings/document.lm2#L48981)

  ------------------------------------------------------------------------- H5LTget_attribute_double() reads an attribute named attr_name that is attached to the object specified by the name `obj_name.` The HDF5 datatype of the attribute is #H5T_NATIVE_DOUBLE.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTget_attribute_double`](../../docs/core_catalog/bindings/document.lm2#L48981):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_double(input_loc_id input_obj_name input_attr_name input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5LTget_attribute_double

  Purpose: Reads an attribute named attr_name

  </details>

  **C implementation:** [H5LT.c:3191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-3191)

  Source: [H5LT.c:3178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-3178) · [H5LTpublic.h:1312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-1312) · [LMX adapter: document.lm2:48965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48965)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_00c8ba705d509402).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_float`](../../docs/core_catalog/bindings/document.lm2#L49002)

  ------------------------------------------------------------------------- H5LTget_attribute_float() reads an attribute named attr_name that is attached to the object specified by the name `obj_name.` The HDF5 datatype of the attribute is #H5T_NATIVE_FLOAT.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTget_attribute_float`](../../docs/core_catalog/bindings/document.lm2#L49002):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_float(input_loc_id input_obj_name input_attr_name input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5LTget_attribute_float

  Purpose: Reads an attribute named attr_name

  </details>

  **C implementation:** [H5LT.c:3169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-3169)

  Source: [H5LT.c:3156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-3156) · [H5LTpublic.h:1288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-1288) · [LMX adapter: document.lm2:48986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48986)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d3e86e52d91d5025).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_info`](../../docs/core_catalog/bindings/document.lm2#L49027)

  ------------------------------------------------------------------------- H5LTget_attribute_info() gets information about an attribute named `attr_name` attached to the object specified by the name `obj_name.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  -------------------------------------------------------------------------

  **Call shape [`H5LTget_attribute_info`](../../docs/core_catalog/bindings/document.lm2#L49027):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_info(input_loc_id input_obj_name input_attr_name input_dims input_type_class input_type_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Example
  H5LT_examples.c get_attribute_info

  -------------------------------------------------------------------------
  Function: H5LTget_attribute_info

  Purpose: Gets information about an attribute.

  </details>

  **C implementation:** [H5LT.c:1796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1796)

  Source: [H5LT.c:1785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1785) · [H5LTpublic.h:1365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-1365) · [LMX adapter: document.lm2:49007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-49007)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_30c19df4bb348ee7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_int`](../../docs/core_catalog/bindings/document.lm2#L49048)

  ------------------------------------------------------------------------- H5LTget_attribute_int() reads an attribute named attr_name that is attached to the object specified by the name `obj_name.` The HDF5 datatype of the attribute is #H5T_NATIVE_INT.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTget_attribute_int`](../../docs/core_catalog/bindings/document.lm2#L49048):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_int(input_loc_id input_obj_name input_attr_name input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5LTget_attribute_int

  Purpose: Reads an attribute named attr_name

  </details>

  **C implementation:** [H5LT.c:3042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-3042)

  Source: [H5LT.c:3030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-3030) · [H5LTpublic.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-1149) · [LMX adapter: document.lm2:49032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-49032)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0e12a23197838e81).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_long`](../../docs/core_catalog/bindings/document.lm2#L49089)

  ------------------------------------------------------------------------- H5LTget_attribute_long() reads an attribute named attr_name that is attached to the object specified by the name `obj_name.` The HDF5 datatype of the attribute is #H5T_NATIVE_LONG.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTget_attribute_long`](../../docs/core_catalog/bindings/document.lm2#L49089):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_long(input_loc_id input_obj_name input_attr_name input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5LTget_attribute_long

  Purpose: Reads an attribute named attr_name

  </details>

  **C implementation:** [H5LT.c:3084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-3084)

  Source: [H5LT.c:3072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-3072) · [H5LTpublic.h:1196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-1196) · [LMX adapter: document.lm2:49073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-49073)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c8652be12e5178c6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_long_long`](../../docs/core_catalog/bindings/document.lm2#L49109)

  ------------------------------------------------------------------------- H5LTget_attribute_long_long() reads the attribute specified by `loc_id` and `obj_name.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments: This function was added to support INTEGER*8 Fortran types

  -------------------------------------------------------------------------

  **Call shape [`H5LTget_attribute_long_long`](../../docs/core_catalog/bindings/document.lm2#L49109):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_long_long(input_loc_id input_obj_name input_attr_name input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5LTget_attribute_long_long

  Purpose: Reads an attribute named attr_name

  </details>

  **C implementation:** [H5LT.c:3105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-3105)

  Source: [H5LT.c:3093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-3093) · [H5LTpublic.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-1219) · [LMX adapter: document.lm2:49094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-49094)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2eb4769470dac858).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_ndims`](../../docs/core_catalog/bindings/document.lm2#L49068)

  ------------------------------------------------------------------------- H5LTget_attribute_ndims() gets the dimensionality of an attribute named `attr_name` that is attached to the object specified by the name `obj_name.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  -------------------------------------------------------------------------

  **Call shape [`H5LTget_attribute_ndims`](../../docs/core_catalog/bindings/document.lm2#L49068):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_ndims(input_loc_id input_obj_name input_attr_name input_rank)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5LTget_attribute_ndims

  Purpose: Gets the dimensionality of an attribute.

  </details>

  **C implementation:** [H5LT.c:1735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1735)

  Source: [H5LT.c:1724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1724) · [H5LTpublic.h:1343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-1343) · [LMX adapter: document.lm2:49052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-49052)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f80d89350f3ba01b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_short`](../../docs/core_catalog/bindings/document.lm2#L49130)

  ------------------------------------------------------------------------- H5LTget_attribute_short() reads an attribute named attr_name that is attached to the object specified by the name `obj_name.` The HDF5 datatype of the attribute is #H5T_NATIVE_SHORT

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTget_attribute_short`](../../docs/core_catalog/bindings/document.lm2#L49130):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_short(input_loc_id input_obj_name input_attr_name input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5LTget_attribute_short

  Purpose: Reads an attribute named attr_name

  </details>

  **C implementation:** [H5LT.c:3000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-3000)

  Source: [H5LT.c:2988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-2988) · [H5LTpublic.h:1101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-1101) · [LMX adapter: document.lm2:49114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-49114)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d5692f652873efb0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_string`](../../docs/core_catalog/bindings/document.lm2#L48960)

  ------------------------------------------------------------------------- H5LTget_attribute_string() reads an attribute named attr_name that is attached to the object specified by the name `obj_name.` The datatype is a string.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTget_attribute_string`](../../docs/core_catalog/bindings/document.lm2#L48960):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_string(input_loc_id input_obj_name input_attr_name input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  1.8.9 The content of the buffer returned by the Fortran
  subroutine has changed in this release:\n
  If the returned buffer requires padding,
  h5ltget_attribute_string_f() now employs space
  padding; this buffer was previously returned with a C NULL terminator.

  -------------------------------------------------------------------------
  Function: H5LTget_attribute_string

  Purpose: Reads an attribute named attr_name

  </details>

  **C implementation:** [H5LT.c:2918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-2918)

  Source: [H5LT.c:2905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-2905) · [H5LTpublic.h:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-1025) · [LMX adapter: document.lm2:48931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48931)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_358af2c73d634372).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_uchar`](../../docs/core_catalog/bindings/document.lm2#L49151)

  ------------------------------------------------------------------------- H5LTget_attribute_uchar() reads an attribute named attr_name that is attached to the object specified by the name `obj_name.` The HDF5 datatype of the attribute is #H5T_NATIVE_UCHAR

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTget_attribute_uchar`](../../docs/core_catalog/bindings/document.lm2#L49151):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_uchar(input_loc_id input_obj_name input_attr_name input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5LTget_attribute_uchar

  Purpose: Reads an attribute named attr_name

  </details>

  **C implementation:** [H5LT.c:2979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-2979)

  Source: [H5LT.c:2967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-2967) · [H5LTpublic.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-1077) · [LMX adapter: document.lm2:49135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-49135)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_78d863ae25dcc299).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_uint`](../../docs/core_catalog/bindings/document.lm2#L49172)

  ------------------------------------------------------------------------- H5LTget_attribute_uint() reads an attribute named attr_name that is attached to the object specified by the name `obj_name.` The HDF5 datatype of the attribute is #H5T_NATIVE_INT.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTget_attribute_uint`](../../docs/core_catalog/bindings/document.lm2#L49172):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_uint(input_loc_id input_obj_name input_attr_name input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5LTget_attribute_uint

  Purpose: Reads an attribute named attr_name

  </details>

  **C implementation:** [H5LT.c:3063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-3063)

  Source: [H5LT.c:3051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-3051) · [H5LTpublic.h:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-1172) · [LMX adapter: document.lm2:49156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-49156)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_17fef9c184677078).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_ullong`](../../docs/core_catalog/bindings/document.lm2#L49214)

  ------------------------------------------------------------------------- H5LTget_attribute_ullong() reads an attribute named attr_name that is attached to the object specified by the name `obj_name.` The HDF5 datatype of the attribute is #H5T_NATIVE_ULLONG.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTget_attribute_ullong`](../../docs/core_catalog/bindings/document.lm2#L49214):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_ullong(input_loc_id input_obj_name input_attr_name input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5LTget_attribute_ullong

  Purpose: Reads an attribute named attr_name

  </details>

  **C implementation:** [H5LT.c:3147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-3147)

  Source: [H5LT.c:3135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-3135) · [H5LTpublic.h:1264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-1264) · [LMX adapter: document.lm2:49198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-49198)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_25607b0246e7b4a0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_ulong`](../../docs/core_catalog/bindings/document.lm2#L49193)

  ------------------------------------------------------------------------- H5LTget_attribute_ulong() reads an attribute named attr_name that is attached to the object specified by the name `obj_name.` The HDF5 datatype of the attribute is #H5T_NATIVE_ULONG.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTget_attribute_ulong`](../../docs/core_catalog/bindings/document.lm2#L49193):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_ulong(input_loc_id input_obj_name input_attr_name input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5LTget_attribute_ulong

  Purpose: Reads an attribute named attr_name

  </details>

  **C implementation:** [H5LT.c:3126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-3126)

  Source: [H5LT.c:3114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-3114) · [H5LTpublic.h:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-1240) · [LMX adapter: document.lm2:49177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-49177)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ffd77b2375352322).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_ushort`](../../docs/core_catalog/bindings/document.lm2#L49235)

  ------------------------------------------------------------------------- H5LTget_attribute_ushort() reads an attribute named attr_name that is attached to the object specified by the name `obj_name.` The HDF5 datatype of the attribute is #H5T_NATIVE_USHORT.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTget_attribute_ushort`](../../docs/core_catalog/bindings/document.lm2#L49235):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_ushort(input_loc_id input_obj_name input_attr_name input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5LTget_attribute_ushort

  Purpose: Reads an attribute named attr_name

  </details>

  **C implementation:** [H5LT.c:3021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-3021)

  Source: [H5LT.c:3009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-3009) · [H5LTpublic.h:1125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-1125) · [LMX adapter: document.lm2:49219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-49219)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fad2765401dc32bb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_char`](../../docs/core_catalog/bindings/document.lm2#L48489)

  ------------------------------------------------------------------------- H5LTset_attribute_char() creates and writes a numerical attribute named `attr_name` and attaches it to the object specified by the name `obj_name.` The attribute has a dimensionality of 1. The HDF5 datatype of the attribute is #H5T_NATIVE_CHAR.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTset_attribute_char`](../../docs/core_catalog/bindings/document.lm2#L48489):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_char(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5LTset_attribute_char

  Purpose: Create and write an attribute.

  </details>

  **C implementation:** [H5LT.c:1441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1441)

  Source: [H5LT.c:1428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1428) · [H5LTpublic.h:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-678) · [LMX adapter: document.lm2:48470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48470)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8a4553cc69046b51).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_double`](../../docs/core_catalog/bindings/document.lm2#L48513)

  ------------------------------------------------------------------------- H5LTset_attribute_double() creates and writes a numerical attribute named `attr_name` and attaches it to the object specified by the name `obj_name.` The attribute has a dimensionality of 1. The HDF5 datatype of the attribute is #H5T_NATIVE_DOUBLE.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTset_attribute_double`](../../docs/core_catalog/bindings/document.lm2#L48513):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_double(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5LTset_attribute_double

  Purpose: Create and write an attribute.

  </details>

  **C implementation:** [H5LT.c:1691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1691)

  Source: [H5LT.c:1678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1678) · [H5LTpublic.h:968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-968) · [LMX adapter: document.lm2:48494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48494)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_43b17b62d58dec84).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_float`](../../docs/core_catalog/bindings/document.lm2#L48538)

  ------------------------------------------------------------------------- H5LTset_attribute_float() creates and writes a numerical floating point attribute named `attr_name` and attaches it to the object specified by the name `obj_name.` The attribute has a dimensionality of 1. The HDF5 datatype of the attribute is #H5T_NATIVE_FLOAT.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTset_attribute_float`](../../docs/core_catalog/bindings/document.lm2#L48538):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_float(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5LTset_attribute_float

  Purpose: Create and write an attribute.

  </details>

  **C implementation:** [H5LT.c:1668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1668)

  Source: [H5LT.c:1655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1655) · [H5LTpublic.h:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-941) · [LMX adapter: document.lm2:48518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48518)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c31cfcb19c140482).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_int`](../../docs/core_catalog/bindings/document.lm2#L48562)

  ------------------------------------------------------------------------- H5LTset_attribute_int() creates and writes a numerical integer attribute named `attr_name` and attaches it to the object specified by the name `obj_name.` The attribute has a dimensionality of 1. The HDF5 datatype of the attribute is #H5T_NATIVE_INT.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTset_attribute_int`](../../docs/core_catalog/bindings/document.lm2#L48562):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_int(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5LTset_attribute_int

  Purpose: Create and write an attribute.

  </details>

  **C implementation:** [H5LT.c:1533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1533)

  Source: [H5LT.c:1520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1520) · [H5LTpublic.h:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-782) · [LMX adapter: document.lm2:48543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48543)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_04d0369a77f20e2d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_long`](../../docs/core_catalog/bindings/document.lm2#L48586)

  ------------------------------------------------------------------------- H5LTset_attribute_long() creates and writes a numerical attribute named `attr_name` and attaches it to the object specified by the name `obj_name.` The attribute has a dimensionality of 1. The HDF5 datatype of the attribute is #H5T_NATIVE_LONG.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTset_attribute_long`](../../docs/core_catalog/bindings/document.lm2#L48586):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_long(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5LTset_attribute_long

  Purpose: Create and write an attribute.

  </details>

  **C implementation:** [H5LT.c:1578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1578)

  Source: [H5LT.c:1565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1565) · [H5LTpublic.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-835) · [LMX adapter: document.lm2:48567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48567)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_385d4bc0f13193ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_long_long`](../../docs/core_catalog/bindings/document.lm2#L48609)

  ------------------------------------------------------------------------- H5LTset_attribute_long_long() creates and writes a numerical attribute named `attr_name` and attaches it to the object specified by the name `obj_name.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments: This function was added to support attributes of type long long

  -------------------------------------------------------------------------

  **Call shape [`H5LTset_attribute_long_long`](../../docs/core_catalog/bindings/document.lm2#L48609):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_long_long(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The attribute has a dimensionality of 1 and its HDF5 datatype
  is #H5T_NATIVE_LLONG.

  -------------------------------------------------------------------------
  Function: H5LTset_attribute_long_long

  Purpose: Create and write an attribute.

  </details>

  **C implementation:** [H5LT.c:1600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1600)

  Source: [H5LT.c:1587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1587) · [H5LTpublic.h:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-862) · [LMX adapter: document.lm2:48591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48591)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5f21180f7bdc0339).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_short`](../../docs/core_catalog/bindings/document.lm2#L48633)

  ------------------------------------------------------------------------- H5LTset_attribute_short() creates and writes a numerical attribute named `attr_name` and attaches it to the object specified by the name `obj_name.` The attribute has a dimensionality of 1. The HDF5 datatype of the attribute is #H5T_NATIVE_SHORT.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTset_attribute_short`](../../docs/core_catalog/bindings/document.lm2#L48633):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_short(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5LTset_attribute_short

  Purpose: Create and write an attribute.

  </details>

  **C implementation:** [H5LT.c:1487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1487)

  Source: [H5LT.c:1474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1474) · [H5LTpublic.h:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-730) · [LMX adapter: document.lm2:48614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2e6e8f2ed5f6dd0d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_string`](../../docs/core_catalog/bindings/document.lm2#L48442)

  ------------------------------------------------------------------------- H5LTset_attribute_string() creates and writes a string attribute named `attr_name` and attaches it to the object specified by the name `obj_name.` If the attribute already exists, it is overwritten.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments: If the attribute already exists, it is overwritten

  -------------------------------------------------------------------------

  **Call shape [`H5LTset_attribute_string`](../../docs/core_catalog/bindings/document.lm2#L48442):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_string(input_loc_id input_obj_name input_attr_name input_attr_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5LTset_attribute_string

  Purpose: Creates and writes a string attribute named attr_name and attaches
  it to the object specified by the name obj_name.

  </details>

  **C implementation:** [H5LT.c:1287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1287)

  Source: [H5LT.c:1274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1274) · [H5LTpublic.h:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-655) · [LMX adapter: document.lm2:48426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48426)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d0855886ff5c1c42).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_uchar`](../../docs/core_catalog/bindings/document.lm2#L48657)

  ------------------------------------------------------------------------- H5LTset_attribute_uchar() creates and writes a numerical attribute named `attr_name` and attaches it to the object specified by the name `obj_name.` The attribute has a dimensionality of 1. The HDF5 datatype of the attribute is #H5T_NATIVE_UCHAR.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTset_attribute_uchar`](../../docs/core_catalog/bindings/document.lm2#L48657):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_uchar(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5LTset_attribute_uchar

  Purpose: Create and write an attribute.

  </details>

  **C implementation:** [H5LT.c:1464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1464)

  Source: [H5LT.c:1451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1451) · [H5LTpublic.h:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-704) · [LMX adapter: document.lm2:48638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48638)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1ec740e4a4a024f4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_uint`](../../docs/core_catalog/bindings/document.lm2#L48681)

  ------------------------------------------------------------------------- H5LTset_attribute_uint() creates and writes a numerical integer attribute named `attr_name` and attaches it to the object specified by the name `obj_name.` The attribute has a dimensionality of 1. The HDF5 datatype of the attribute is #H5T_NATIVE_UINT.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTset_attribute_uint`](../../docs/core_catalog/bindings/document.lm2#L48681):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_uint(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5LTset_attribute_uint

  Purpose: Create and write an attribute.

  </details>

  **C implementation:** [H5LT.c:1555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1555)

  Source: [H5LT.c:1542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1542) · [H5LTpublic.h:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-809) · [LMX adapter: document.lm2:48662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48662)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_08440ccf5aea15ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_ullong`](../../docs/core_catalog/bindings/document.lm2#L48727)

  ------------------------------------------------------------------------- H5LTset_attribute_ullong() creates and writes a numerical attribute named `attr_name` and attaches it to the object specified by the name `obj_name.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTset_attribute_ullong`](../../docs/core_catalog/bindings/document.lm2#L48727):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_ullong(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The attribute has a dimensionality of 1 and its HDF5 datatype
  is #H5T_NATIVE_ULLONG.

  -------------------------------------------------------------------------
  Function: H5LTset_attribute_ullong

  Purpose: Create and write an attribute.

  </details>

  **C implementation:** [H5LT.c:1645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1645)

  Source: [H5LT.c:1633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1633) · [H5LTpublic.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-915) · [LMX adapter: document.lm2:48710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48710)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8e26f285dddd21ee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_ulong`](../../docs/core_catalog/bindings/document.lm2#L48705)

  ------------------------------------------------------------------------- H5LTset_attribute_ulong() creates and writes a numerical attribute named `attr_name` and attaches it to the object specified by the name `obj_name.` The attribute has a dimensionality of 1. The HDF5 datatype of the attribute is #H5T_NATIVE_ULONG.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTset_attribute_ulong`](../../docs/core_catalog/bindings/document.lm2#L48705):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_ulong(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5LTset_attribute_ulong

  Purpose: Create and write an attribute.

  </details>

  **C implementation:** [H5LT.c:1623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1623)

  Source: [H5LT.c:1610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1610) · [H5LTpublic.h:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-888) · [LMX adapter: document.lm2:48686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48686)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5c873a38ad47bf80).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_ushort`](../../docs/core_catalog/bindings/document.lm2#L48751)

  ------------------------------------------------------------------------- H5LTset_attribute_ushort() creates and writes a numerical attribute named `attr_name` and attaches it to the object specified by the name `obj_name.` The attribute has a dimensionality of 1. The HDF5 datatype of the attribute is #H5T_NATIVE_USHORT.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTset_attribute_ushort`](../../docs/core_catalog/bindings/document.lm2#L48751):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_ushort(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5LTset_attribute_ushort

  Purpose: Create and write an attribute.

  </details>

  **C implementation:** [H5LT.c:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1510)

  Source: [H5LT.c:1497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1497) · [H5LTpublic.h:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-756) · [LMX adapter: document.lm2:48732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48732)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e7710ac339adc921).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Object and region references

| Arguments | Meaning and use |
| --- | --- |
| `loc_id`, `obj_id` | An open HDF5 object ID. Loc_id supplies the object relative to which a name is resolved; other IDs directly select a file, dataset, attribute or group. |
| `name`, `attr_name` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `space_id` | A dataspace/selection: rank/dims describes shape, and start/stride/count/block defines a hyperslab. Mem_space_id and file_space_id map selected memory and file elements. |
| `aapl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `size` | Index kind, iteration order and position n select an object. An info structure or capacity-bounded buffer receives metadata/name; fields selects requested information. |
| `ref_ptr`, `oapl_id`, `rapl_id`, `ref`, `ref_type`, `src_ref_ptr`, `dst_ref_ptr`, `ref1_ptr` | An HDF5 reference to an object, attribute or region. Ref_type sets the reference kind; src/dst is used for copying, two refs for comparison, and access lists for opening the target. |

- [`document\hdf5\H5Rcopy`](../../docs/core_catalog/bindings/document.lm2#L58580)

  -------------------------------------------------------------------------- H5Rcopy() creates a copy of an existing reference. src_ref_ptr points to the reference to copy, and `dst_ref_ptr` is the pointer to the destination reference.

  **Result:** \herr_t

  Non-negative on success / Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Rcopy`](../../docs/core_catalog/bindings/document.lm2#L58580):**

  ```lm2
  document\hdf5\hdf5\H5Rcopy(input_src_ref_ptr input_dst_ref_ptr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The function returns a `dst_ref_ptr` pointer, which must be released
  using H5Rdestroy() to avoid resource leaks and possible HDF5
  library shutdown issues.

  -------------------------------------------------------------------------
  Function:    H5Rcopy

  Purpose:     Copy a reference

  since: 1.12.0

  </details>

  **C implementation:** [H5R.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-459)

  Source: [H5R.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-449) · [H5Rpublic.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rpublic.h&lang=en#line-308) · [LMX adapter: document.lm2:58568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58568)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6412a7822293f74f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rcreate`](../../docs/core_catalog/bindings/document.lm2#L57506)

  -------------------------------------------------------------------------- H5Rcreate() creates the reference, `ref`, of the type specified in ref_type, pointing to the object `name` located at `loc_id.`

  **Result:** \herr_t

  Non-negative on success / negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Rcreate`](../../docs/core_catalog/bindings/document.lm2#L57506):**

  ```lm2
  document\hdf5\hdf5\H5Rcreate(input_ref input_loc_id input_name input_ref_type input_space_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The HDF5 library maps the void type specified above for `ref` to
  the type specified in `ref_type`, which will be one of the following:
  this H5R_type_t_snip

  The parameters `loc_id` and `name` are used to locate the object.

  The parameter `space_id` identifies the dataset region that a
  dataset region reference points to. This parameter is used only with
  dataset region references and should be set to -1 if the reference
  is an object reference, #H5R_OBJECT.

  -------------------------------------------------------------------------
  Function:    H5Rcreate

  Purpose:     Creates a particular type of reference specified with REF_TYPE,
  in the space pointed to by REF. The LOC_ID and NAME are used to
  locate the object pointed to and the SPACE_ID is used to choose
  the region pointed to (for Dataset Region references).

  deprecated: As of HDF5-1.12, this function has been deprecated in favor of
  H5Rcreate_object(), H5Rcreate_region() and H5Rcreate_attr().

  since: 1.0.0

  </details>

  **C implementation:** [H5Rdeprec.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rdeprec.c&lang=en#line-393)

  Source: [H5Rdeprec.c:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rdeprec.c&lang=en#line-380) · [H5Rpublic.h:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rpublic.h&lang=en#line-738) · [LMX adapter: document.lm2:57488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57488)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bc854e55f93d7a87).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rcreate_attr`](../../docs/core_catalog/bindings/document.lm2#L48903)

  -------------------------------------------------------------------------- H5Rcreate_attr() creates the reference, `ref_ptr`, pointing to the attribute named `attr_name` and attached to the object named `name` located at `loc_id.`

  **Result:** \herr_t

  Non-negative on success / Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Rcreate_attr`](../../docs/core_catalog/bindings/document.lm2#L48903):**

  ```lm2
  document\hdf5\hdf5\H5Rcreate_attr(input_loc_id input_name input_attr_name input_oapl_id input_ref_ptr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The parameters `loc_id` and `name` locate the object. The
  parameter `attr_name` specifies the attribute within the object.

  The parameter `oapl_id` is an object access property list
  identifier for the object that the referenced attribute is
  attached to. The access property list must be of the same type
  as that object, that is a group, dataset or committed datatype
  property list.

  H5R_ref_t is defined in H5Rpublic.h as:
  this H5R_ref_t_snip

  The function returns a `ref_ptr` pointer, which must be released
  using H5Rdestroy() to avoid resource leaks and possible HDF5
  library shutdown issues.

  -------------------------------------------------------------------------
  Function:    H5Rcreate_attr

  Purpose:     Creates an attribute reference. The LOC_ID, NAME and
  ATTR_NAME are used to locate the attribute pointed to.

  since: 1.12.0

  </details>

  **C implementation:** [H5R.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-273)

  Source: [H5R.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-262) · [H5Rpublic.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rpublic.h&lang=en#line-192) · [LMX adapter: document.lm2:48884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48884)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4bfd163260c03c5a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rcreate_object`](../../docs/core_catalog/bindings/document.lm2#L49884)

  -------------------------------------------------------------------------- H5Rcreate_object() creates a reference pointing to the object named `name` located at `loc_id.` The parameters \p loc_id and `name` are used to locate the object.

  **Result:** \herr_t

  Non-negative on success / Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Rcreate_object`](../../docs/core_catalog/bindings/document.lm2#L49884):**

  ```lm2
  document\hdf5\hdf5\H5Rcreate_object(input_loc_id input_name input_oapl_id input_ref_ptr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The parameter `oapl_id` is an object access property list
  identifier for the referenced object. The access property list
  must be of the same type as the object being referenced, that is
  a group, dataset or committed datatype property list.

  H5R_ref_t is defined in H5Rpublic.h as:
  this H5R_ref_t_snip

  The function returns a `ref_ptr` pointer, which must be released
  using H5Rdestroy() to avoid resource leaks and possible HDF5
  library shutdown issues.

  -------------------------------------------------------------------------
  Function:    H5Rcreate_object

  Purpose:     Creates an object reference. The LOC_ID and NAME are used
  to locate the object pointed to.

  since: 1.12.0

  </details>

  **C implementation:** [H5R.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-78)

  Source: [H5R.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-67) · [H5Rpublic.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rpublic.h&lang=en#line-118) · [LMX adapter: document.lm2:49867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-49867)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a7566a7d5c6d5edb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rcreate_region`](../../docs/core_catalog/bindings/document.lm2#L49797)

  -------------------------------------------------------------------------- H5Rcreate_region() creates the reference, `ref_ptr`, pointing to the region represented by `space_id` within the object named name located at `loc_id.`

  **Result:** \herr_t

  Non-negative on success / Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Rcreate_region`](../../docs/core_catalog/bindings/document.lm2#L49797):**

  ```lm2
  document\hdf5\hdf5\H5Rcreate_region(input_loc_id input_name input_space_id input_oapl_id input_ref_ptr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The parameters `loc_id` and `name` are used to locate the
  object. The parameter `space_id` identifies the dataset region
  that a dataset region reference points to.

  The parameter `oapl_id` is an object access property list
  identifier for the referenced object. The access property list
  must be of the same type as the object being referenced, that is
  a dataset property list in this case.

  H5R_ref_t is defined in H5Rpublic.h as:
  this H5R_ref_t_snip

  The function returns a `ref_ptr` pointer, which must be released
  using H5Rdestroy() to avoid resource leaks and possible HDF5
  library shutdown issues.

  -------------------------------------------------------------------------
  Function:    H5Rcreate_region

  Purpose:     Creates a region reference. The LOC_ID and NAME are used to
  locate the object pointed to and the SPACE_ID is used to
  choose the region pointed to.

  since: 1.12.0

  </details>

  **C implementation:** [H5R.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-173)

  Source: [H5R.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-161) · [H5Rpublic.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rpublic.h&lang=en#line-152) · [LMX adapter: document.lm2:49778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-49778)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8291f651bb445c63).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rdereference1`](../../docs/core_catalog/bindings/document.lm2#L46460)

  -------------------------------------------------------------------------- Given a reference, `ref`, to an object or a region in an object, H5Rdereference1() opens that object and returns an identifier.

  **Result:** Returns identifier of referenced object if successful; otherwise
  returns a negative value.

  Success:    Valid ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Rdereference1`](../../docs/core_catalog/bindings/document.lm2#L46460):**

  ```lm2
  document\hdf5\hdf5\H5Rdereference1(input_obj_id input_ref_type input_ref)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The parameter `obj_id` must be a valid identifier for an object in
  the HDF5 file containing the referenced object, including the file
  identifier.

  The parameter `ref_type` specifies the reference type of the
  reference `ref.` `ref_type` may contain either of the following
  values:
  - #H5R_OBJECT
  - #H5R_DATASET_REGION

  The object opened with this function should be closed when it is no
  longer needed so that resource leaks will not develop. Use the
  appropriate close function, such as H5Oclose() or H5Dclose() for
  datasets.

  1.10.0 Function H5Rdereference() renamed to H5Rdereference1() and
  deprecated in this release.

  -------------------------------------------------------------------------
  Function:    H5Rdereference1

  Purpose:     Given a reference to some object, open that object and return
  an ID for that object.

  deprecated: This function has been renamed from H5Rdereference() and is
  deprecated in favor of the macro H5Rdereference() or the function
  H5Rdereference2().

  since: 1.0.0

  </details>

  **C implementation:** [H5Rdeprec.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rdeprec.c&lang=en#line-318)

  Source: [H5Rdeprec.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rdeprec.c&lang=en#line-306) · [H5Rpublic.h:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rpublic.h&lang=en#line-694) · [LMX adapter: document.lm2:46447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46447)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bfcb930f0f3a3811).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rdereference2`](../../docs/core_catalog/bindings/document.lm2#L50980)

  -------------------------------------------------------------------------- Given a reference, `ref`, to an object or a region in an object, H5Rdereference2() opens that object and returns an identifier.

  **Result:** Returns identifier of referenced object if successful; otherwise
  returns a negative value.

  Success:    Valid ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Rdereference2`](../../docs/core_catalog/bindings/document.lm2#L50980):**

  ```lm2
  document\hdf5\hdf5\H5Rdereference2(input_obj_id input_oapl_id input_ref_type input_ref)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The parameter `obj_id` must be a valid identifier for the HDF5 file
  containing the referenced object or for any object in that HDF5
  file.

  The parameter `oapl_id` is an object access property list
  identifier for the referenced object. The access property list must
  be of the same type as the object being referenced, that is a group,
  dataset, or datatype property list.

  The parameter `ref_type` specifies the reference type of the
  reference `ref.` `ref_type` may contain either of the following
  values:
  - #H5R_OBJECT
  - #H5R_DATASET_REGION

  The object opened with this function should be closed when it is no
  longer needed so that resource leaks will not develop. Use the
  appropriate close function, such as H5Oclose() or H5Dclose() for
  datasets.

  -------------------------------------------------------------------------
  Function:    H5Rdereference2

  Purpose:     Given a reference to some object, open that object and return
  an ID for that object.

  deprecated: As of HDF5-1.12, this function and H5Rdereference1() have been
  deprecated in favor of H5Ropen_attr(), H5Ropen_object()
  and H5Ropen_region().

  since: 1.10.0

  </details>

  **C implementation:** [H5Rdeprec.c:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rdeprec.c&lang=en#line-585)

  Source: [H5Rdeprec.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rdeprec.c&lang=en#line-573) · [H5Rpublic.h:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rpublic.h&lang=en#line-832) · [LMX adapter: document.lm2:50965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50965)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b081152554744744).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rdestroy`](../../docs/core_catalog/bindings/document.lm2#L59050)

  -------------------------------------------------------------------------- Given a reference, `ref_ptr`, to an object, region or attribute attached to an object, H5Rdestroy() releases allocated resources from a previous create call.

  **Result:** \herr_t

  Non-negative on success / Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Rdestroy`](../../docs/core_catalog/bindings/document.lm2#L59050):**

  ```lm2
  document\hdf5\hdf5\H5Rdestroy(input_ref_ptr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5R_ref_t is defined in H5Rpublic.h as:
  this H5R_ref_t_snip

  -------------------------------------------------------------------------
  Function:    H5Rdestroy

  Purpose:     Destroy reference and free resources allocated during
  H5Rcreate.

  since: 1.12.0

  </details>

  **C implementation:** [H5R.c:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-370)

  Source: [H5R.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-359) · [H5Rpublic.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rpublic.h&lang=en#line-232) · [LMX adapter: document.lm2:59040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-59040)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0fd38889d2bf4573).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Requal`](../../docs/core_catalog/bindings/document.lm2#L59112)

  -------------------------------------------------------------------------- H5Requal() determines whether two references point to the same object, region or attribute.

  **Result:** Returns a positive value if the references are equal. Returns
  0 if the references are not equal. Returns a negative value when the
  function fails.

  true if equal, false if unequal, FAIL if error

  -------------------------------------------------------------------------

  **Call shape [`H5Requal`](../../docs/core_catalog/bindings/document.lm2#L59112):**

  ```lm2
  document\hdf5\hdf5\H5Requal(input_ref1_ptr input_ref2_ptr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5R_ref_t is defined in H5Rpublic.h as:
  this H5R_ref_t_snip

  -------------------------------------------------------------------------
  Function:    H5Requal

  Purpose:     Compare two references

  since: 1.12.0

  </details>

  **C implementation:** [H5R.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-431)

  Source: [H5R.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-421) · [H5Rpublic.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rpublic.h&lang=en#line-284) · [LMX adapter: document.lm2:59100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-59100)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1d20f3ce33258087).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rget_attr_name`](../../docs/core_catalog/bindings/document.lm2#L58597)

  -------------------------------------------------------------------------- H5Rget_attr_name() retrieves the attribute name for the attribute reference pointed to by `ref_ptr.`

  **Result:** Returns the length of the name if successful, otherwise, a negative value.

  **Call shape [`H5Rget_attr_name`](../../docs/core_catalog/bindings/document.lm2#L58597):**

  ```lm2
  document\hdf5\hdf5\H5Rget_attr_name(input_ref_ptr input_name input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  \details_namelen{attribute,H5Rget_attr_name}

  since: 1.12.0

  </details>

  **C implementation:** [H5R.c:1204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-1204)

  Source: [H5Rpublic.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rpublic.h&lang=en#line-577) · [LMX adapter: document.lm2:58585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58585) · [H5Rpublic.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rpublic.h&lang=en#line-597) · [LMX adapter: document.lm2:58585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58585)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1ae3cd88f7b0bf04).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rget_file_name`](../../docs/core_catalog/bindings/document.lm2#L58608)

  -------------------------------------------------------------------------- H5Rget_file_name() retrieves the file name for the object, region or attribute reference pointed to by `ref_ptr.`

  **Result:** Returns the length of the name if successful, otherwise, a negative value.

  **Call shape [`H5Rget_file_name`](../../docs/core_catalog/bindings/document.lm2#L58608):**

  ```lm2
  document\hdf5\hdf5\H5Rget_file_name(input_ref_ptr input_name input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  \details_namelen{file,H5Rget_file_name}

  since: 1.12.0

  </details>

  **C implementation:** [H5R.c:1038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-1038)

  Source: [H5Rpublic.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rpublic.h&lang=en#line-514) · [LMX adapter: document.lm2:58585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58585) · [H5Rpublic.h:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rpublic.h&lang=en#line-535) · [LMX adapter: document.lm2:58585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58585)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bdb2731ef5017844).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rget_name`](../../docs/core_catalog/bindings/document.lm2#L46504)

  -------------------------------------------------------------------------- H5Rget_name() retrieves a name for the object identified by `ref.`\n loc_id is used to identify the file containing the reference. It can be the file identifier for the file containing the reference or an identifier for any object in that file.

  **Result:** Returns the length of the name if successful, returning 0 (zero) if
  no name is associated with the identifier. Otherwise returns a
  negative value.

  **Call shape [`H5Rget_name`](../../docs/core_catalog/bindings/document.lm2#L46504):**

  ```lm2
  document\hdf5\hdf5\H5Rget_name(input_loc_id input_ref_type input_ref input_name input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5R_type_t is the reference type of `ref.` Valid values
  include the following:
  this H5R_type_t_snip

  ref is the reference for which the target object's name is
  sought.

  If `ref` is an object reference, `name` will be returned with a
  name for the referenced object. If `ref` is a dataset region
  reference, `name` will contain a name for the object containing the
  referenced region.

  \details_namelen{,H5Rget_name}

  deprecated: As of HDF5-1.12, this function has been deprecated in favor of
  H5Rget_file_name(), H5Rget_obj_name() and H5Rget_attr_name().

  note: An object in an HDF5 file may have multiple paths if multiple
  links point to it. This function may return any one of these paths.

  since: 1.8.0

  </details>

  **C implementation:** [H5Rdeprec.c:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rdeprec.c&lang=en#line-764)

  Source: [H5Rpublic.h:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rpublic.h&lang=en#line-911) · [LMX adapter: document.lm2:46484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46484) · [H5Rpublic.h:958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rpublic.h&lang=en#line-958) · [LMX adapter: document.lm2:46484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46484)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_dc5f83ecef2bd77b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rget_obj_name`](../../docs/core_catalog/bindings/document.lm2#L57274)

  -------------------------------------------------------------------------- H5Rget_obj_name() retrieves the object name for the object, region or attribute reference pointed to by `ref_ptr.`

  **Result:** Returns the length of the name if successful, returning
  0 (zero) if no name is associated with the identifier. Otherwise
  returns a negative value.

  **Call shape [`H5Rget_obj_name`](../../docs/core_catalog/bindings/document.lm2#L57274):**

  ```lm2
  document\hdf5\hdf5\H5Rget_obj_name(input_ref_ptr input_rapl_id input_name input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The parameter `rapl_id` is a reference access property list
  identifier for the reference. The access property list can
  be used to access external files that the reference points to
  (through a file access property list).

  \details_namelen{object,H5Rget_obj_name}

  If `ref_ptr` is an object reference, `name` will be returned with
  a name for the referenced object. If `ref_ptr` is a dataset region
  reference, `name` will contain a name for the object containing
  the referenced region. If `ref_ptr` is an attribute reference, \p
  name will contain a name for the object the attribute is attached
  to. Note that an object in an HDF5 file may have multiple paths
  if there are multiple links pointing to it. This function may
  return any one of these paths.

  since: 1.12.0

  </details>

  **C implementation:** [H5R.c:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-1117)

  Source: [H5Rpublic.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rpublic.h&lang=en#line-537) · [LMX adapter: document.lm2:57258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57258) · [H5Rpublic.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rpublic.h&lang=en#line-575) · [LMX adapter: document.lm2:57258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57258)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5294e94946740633).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rget_obj_type1`](../../docs/core_catalog/bindings/document.lm2#L46443)

  -------------------------------------------------------------------------- Given an object reference, `ref`, H5Rget_obj_type1() returns the type of the referenced object.

  **Result:** Returns a valid object type if successful; otherwise returns a
  negative value (`H5G_UNKNOWN`).

  Success:    Object type (as defined in H5Gpublic.h)
  Failure:    H5G_UNKNOWN

  -------------------------------------------------------------------------

  **Call shape [`H5Rget_obj_type1`](../../docs/core_catalog/bindings/document.lm2#L46443):**

  ```lm2
  document\hdf5\hdf5\H5Rget_obj_type1(input_id input_ref_type input_ref)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A \Emph{reference type} is the type of reference, either an object
  reference or a dataset region reference. An \Emph{object reference}
  points to an HDF5 object, while a \Emph{dataset region reference}
  points to a defined region within a dataset.

  The \Emph{referenced object} is the object the reference points
  to. The \Emph{referenced object type}, or the type of the referenced
  object, is the type of the object that the reference points to.

  The location identifier, `id`, is the identifier for either the
  dataset containing the object reference or the group containing that
  dataset.

  Valid reference types, to pass in as `ref_type`, include the
  following:
  this H5R_type_t_snip

  If the application does not already know the object reference type,
  that can be determined with three preliminary calls:

  Call H5Dget_type() on the dataset containing the reference to
  get a datatype identifier for the dataset's datatype.
  Using that datatype identifier, H5Tget_class() returns a datatype
  class.\n If the datatype class is #H5T_REFERENCE, H5Tequal() can
  then be used to determine whether the reference's datatype is
  #H5T_STD_REF_OBJ or #H5T_STD_REF_DSETREG:
  - If the datatype is #H5T_STD_REF_OBJ, the reference object type
  is #H5R_OBJECT.
  - If the datatype is #H5T_STD_REF_DSETREG, the reference object
  type is #H5R_DATASET_REGION.

  When the function completes successfully, it returns one of the
  following valid object type values (defined in H5Gpublic.h):
  H5Gpublic.h H5G_obj_t_snip

  1.8.0 Function H5Rget_obj_type() renamed to H5Rget_obj_type1() and
  deprecated in this release.

  -------------------------------------------------------------------------
  Function:    H5Rget_obj_type1

  Purpose:     Retrieves the type of the object that a reference points to.

  deprecated: This function has been renamed from H5Rget_obj_type() and is
  deprecated in favor of the macro H5Rget_obj_type() or the
  function H5Rget_obj_type2().

  since: 1.2.0

  </details>

  **C implementation:** [H5Rdeprec.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rdeprec.c&lang=en#line-244)

  Source: [H5Rdeprec.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rdeprec.c&lang=en#line-233) · [H5Rpublic.h:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rpublic.h&lang=en#line-630) · [LMX adapter: document.lm2:46429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46429)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f839787971986d15).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rget_obj_type2`](../../docs/core_catalog/bindings/document.lm2#L46479)

  -------------------------------------------------------------------------- Given an object reference, `ref`, H5Rget_obj_type2() returns the type of the referenced object in `obj_type.`

  **Result:** \herr_t

  **Call shape [`H5Rget_obj_type2`](../../docs/core_catalog/bindings/document.lm2#L46479):**

  ```lm2
  document\hdf5\hdf5\H5Rget_obj_type2(input_id input_ref_type input_ref input_obj_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A \Emph{reference type} is the type of reference, either an object
  reference or a dataset region reference. An \Emph{object reference}
  points to an HDF5 object while a \Emph{dataset region reference}
  points to a defined region within a dataset.

  The \Emph{referenced object} is the object the reference points
  to. The \Emph{referenced object type}, or the type of the referenced
  object, is the type of the object that the reference points to.

  The location identifier, `id`, is the identifier for either the
  dataset containing the object reference or the group containing that
  dataset.

  Valid reference types, to pass in as `ref_type`, include the
  following:
  this H5R_type_t_snip

  If the application does not already know the object reference type,
  that can be determined with three preliminary calls:

  Call H5Dget_type() on the dataset containing the reference to
  get a datatype identifier for the dataset's datatype.
  Using that datatype identifier, H5Tget_class() returns a datatype
  class.\n If the datatype class is #H5T_REFERENCE, H5Tequal() can
  then be used to determine whether the reference's datatype is
  #H5T_STD_REF_OBJ or #H5T_STD_REF_DSETREG:
  - If the datatype is #H5T_STD_REF_OBJ, the reference object type
  is #H5R_OBJECT.
  - If the datatype is #H5T_STD_REF_DSETREG, the reference object
  type is #H5R_DATASET_REGION.

  When the function completes successfully, it returns one of the
  following valid object type values (defined in H5Opublic.h):
  H5Opublic.h H5O_type_t_snip

  since: 1.8.0

  </details>

  **C implementation:** [H5Rdeprec.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rdeprec.c&lang=en#line-515)

  Source: [H5Rpublic.h:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rpublic.h&lang=en#line-775) · [LMX adapter: document.lm2:46465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46465) · [H5Rpublic.h:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rpublic.h&lang=en#line-830) · [LMX adapter: document.lm2:46465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46465)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_201a048f199d1443).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rget_obj_type3`](../../docs/core_catalog/bindings/document.lm2#L57253)

  -------------------------------------------------------------------------- Given a reference, `ref_ptr`, H5Rget_obj_type3() retrieves the type of the referenced object in `obj_type.`

  **Result:** \herr_t

  **Call shape [`H5Rget_obj_type3`](../../docs/core_catalog/bindings/document.lm2#L57253):**

  ```lm2
  document\hdf5\hdf5\H5Rget_obj_type3(input_ref_ptr input_rapl_id input_obj_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The parameter `rapl` id is a reference access property list
  identifier for the reference. The access property list can
  be used to access external files that the reference points to
  (through a file access property list).

  Upon success, the function returns in `obj_type` the type of
  the object that the reference points to.  Valid values for this
  referenced object type are as followed (defined in H5Opublic.h):
  H5Opublic.h H5O_type_t_snip

  since: 1.12.0

  </details>

  **C implementation:** [H5R.c:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-960)

  Source: [H5Rpublic.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rpublic.h&lang=en#line-482) · [LMX adapter: document.lm2:57241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57241) · [H5Rpublic.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rpublic.h&lang=en#line-510) · [LMX adapter: document.lm2:57241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57241)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2b3c2f66cc3db421).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rget_region`](../../docs/core_catalog/bindings/document.lm2#L46425)

  -------------------------------------------------------------------------- H5Rget_region() creates a copy of the dataspace of the dataset pointed to by a region reference, `ref`, and defines a selection matching the selection pointed to by ref within the dataspace copy.

  **Result:** Returns a valid dataspace identifier if successful; otherwise returns
  a negative value.

  Success:    Valid ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Rget_region`](../../docs/core_catalog/bindings/document.lm2#L46425):**

  ```lm2
  document\hdf5\hdf5\H5Rget_region(input_dataset input_ref_type input_ref)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  dataset is used to identify the file containing the referenced
  region; it can be a file identifier or an identifier for any object
  in the file.

  The parameter `ref_type` specifies the reference type of `ref` and
  must contain the value #H5R_DATASET_REGION.

  Use H5Sclose() to release the dataspace identifier returned by this
  function when the identifier is no longer needed.

  -------------------------------------------------------------------------
  Function:    H5Rget_region

  Purpose:     Given a reference to some object, creates a copy of the dataset
  pointed to's dataspace and defines a selection in the copy
  which is the region pointed to.

  since: 1.0.0

  </details>

  **C implementation:** [H5Rdeprec.c:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rdeprec.c&lang=en#line-664)

  Source: [H5Rdeprec.c:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rdeprec.c&lang=en#line-651) · [H5Rpublic.h:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rpublic.h&lang=en#line-878) · [LMX adapter: document.lm2:46410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46410)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8137866d34dcd668).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rget_type`](../../docs/core_catalog/bindings/document.lm2#L59125)

  -------------------------------------------------------------------------- Given a reference, `ref_ptr`, H5Rget_type() returns the type of the reference.

  **Result:** Returns a valid reference type if successful; otherwise returns #H5R_BADTYPE .

  Reference type / H5R_BADTYPE on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Rget_type`](../../docs/core_catalog/bindings/document.lm2#L59125):**

  ```lm2
  document\hdf5\hdf5\H5Rget_type(input_ref_ptr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Valid returned reference types are:
  this H5R_type_t_snip

  Note that #H5R_OBJECT1 and #H5R_DATASET_REGION1 can never be
  associated with an `H5R_ref_t` reference and can, therefore, never be
  returned through that function.

  H5R_ref_t is defined in H5Rpublic.h as:
  this H5R_ref_t_snip

  -------------------------------------------------------------------------
  Function:    H5Rget_type

  Purpose:     Given a reference to some object, return the type of that
  reference.

  since: 1.12.0

  </details>

  **C implementation:** [H5R.c:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-402)

  Source: [H5R.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-391) · [H5Rpublic.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rpublic.h&lang=en#line-256) · [LMX adapter: document.lm2:59116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-59116)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_65f24dde11a8fc54).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ropen_attr`](../../docs/core_catalog/bindings/document.lm2#L57206)

  -------------------------------------------------------------------------- Given a reference, `ref_ptr`, to an attribute attached to an object, H5Ropen_attr() opens the attribute attached to that object and returns an identifier.

  **Result:** \hid_t{attribute}

  Valid ID on success / H5I_INVALID_HID on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Ropen_attr`](../../docs/core_catalog/bindings/document.lm2#L57206):**

  ```lm2
  document\hdf5\hdf5\H5Ropen_attr(input_ref_ptr input_rapl_id input_aapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The parameter `rapl` id is a reference access property list
  identifier for the reference. The access property list can
  be used to access external files that the reference points to
  (through a file access property list).

  The parameter `aapl_id` is an attribute access property list
  identifier for the referenced attribute.

  The attribute opened with this function should be closed with
  H5Aclose() when it is no longer needed.

  -------------------------------------------------------------------------
  Function:    H5Ropen_attr

  Purpose:     Given a reference to some attribute, open that attribute and
  return an ID for that attribute.

  since: 1.12.0

  </details>

  **C implementation:** [H5R.c:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-891)

  Source: [H5R.c:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-880) · [H5Rpublic.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rpublic.h&lang=en#line-434) · [LMX adapter: document.lm2:57192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57192)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_39f9bce49d23b9ea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ropen_attr_async`](../../docs/core_catalog/bindings/document.lm2#L45400)

  -------------------------------------------------------------------------- Function: H5Ropen_attr_async

  **Result:** An attribute ID on success / H5I_INVALID_HID on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Ropen_attr_async`](../../docs/core_catalog/bindings/document.lm2#L45400):**

  ```lm2
  document\hdf5\hdf5\H5Ropen_attr_async(input_app_file input_app_func input_app_line input_ref_ptr input_rapl_id input_aapl_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Asynchronous version of H5Ropen_attr

  </details>

  **C implementation:** [H5R.c:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-915)

  Source: [H5R.c:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-905) · [H5Rpublic.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rpublic.h&lang=en#line-474) · [LMX adapter: document.lm2:45377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45377)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d4cf496cbe6a4e76).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ropen_object`](../../docs/core_catalog/bindings/document.lm2#L57224)

  -------------------------------------------------------------------------- Given a reference, `ref_ptr`, to an object, a region in an object, or an attribute attached to an object, H5Ropen_object() opens that object and returns an identifier.

  **Result:** \hid_t{object}

  Valid ID on success / H5I_INVALID_HID on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Ropen_object`](../../docs/core_catalog/bindings/document.lm2#L57224):**

  ```lm2
  document\hdf5\hdf5\H5Ropen_object(input_ref_ptr input_rapl_id input_oapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The parameter `oapl_id` is an object access property list
  identifier for the referenced object. The access property list
  must be of the same type as the object being referenced, that is
  a group or dataset property list.

  H5R_ref_t is defined in H5Rpublic.h as:
  this H5R_ref_t_snip

  The object opened with this function should be closed when it
  is no longer needed so that resource leaks will not develop. Use
  the appropriate close function, such as H5Oclose() or H5Dclose()
  for datasets.

  -------------------------------------------------------------------------
  Function:    H5Ropen_object

  Purpose:     Given a reference to some object, open that object and
  return an ID for that object.

  since: 1.12.0

  </details>

  **C implementation:** [H5R.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-556)

  Source: [H5R.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-545) · [H5Rpublic.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rpublic.h&lang=en#line-334) · [LMX adapter: document.lm2:57210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57210)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_47749eeedef0073e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ropen_object_async`](../../docs/core_catalog/bindings/document.lm2#L45427)

  ------------------------------------------------------------------------- Function: H5Ropen_object_async

  **Result:** Valid ID on success / H5I_INVALID_HID on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Ropen_object_async`](../../docs/core_catalog/bindings/document.lm2#L45427):**

  ```lm2
  document\hdf5\hdf5\H5Ropen_object_async(input_app_file input_app_func input_app_line input_ref_ptr input_rapl_id input_oapl_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Asynchronous version of H5Ropen_object

  </details>

  **C implementation:** [H5R.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-580)

  Source: [H5R.c:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-570) · [H5Rpublic.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rpublic.h&lang=en#line-377) · [LMX adapter: document.lm2:45404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45404)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_070c439cde390186).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ropen_region`](../../docs/core_catalog/bindings/document.lm2#L57236)

  -------------------------------------------------------------------------- H5Ropen_region() creates a copy of the dataspace of the dataset pointed to by a region reference, `ref_ptr`, and defines a selection matching the selection pointed to by `ref_ptr` within the dataspace copy.

  **Result:** \hid_t{dataspace}

  Valid ID on success / H5I_INVALID_HID on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Ropen_region`](../../docs/core_catalog/bindings/document.lm2#L57236):**

  ```lm2
  document\hdf5\hdf5\H5Ropen_region(input_ref_ptr input_rapl_id input_oapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The parameter `rapl` id is a reference access property list
  identifier for the reference. The access property list can
  be used to access external files that the reference points to
  (through a file access property list).

  The parameter `oapl` id is an object access property list
  identifier for the referenced object. The access property list
  must be of the same type as the object being referenced, that is
  a dataset property list in that case.

  Use H5Sclose() to release the dataspace identifier returned by
  this function when the identifier is no longer needed.

  -------------------------------------------------------------------------
  Function:    H5Ropen_region

  Purpose:     Given a reference to some object, creates a copy of the dataset
  pointed to's dataspace and defines a selection in the copy
  which is the region pointed to.

  since: 1.12.0

  </details>

  **C implementation:** [H5R.c:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-722)

  Source: [H5R.c:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-710) · [H5Rpublic.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rpublic.h&lang=en#line-384) · [LMX adapter: document.lm2:57210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57210)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8bcb422f308af5f1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ropen_region_async`](../../docs/core_catalog/bindings/document.lm2#L45444)

  ------------------------------------------------------------------------- Function: H5Ropen_region_async

  **Result:** Valid ID on success / H5I_INVALID_HID on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Ropen_region_async`](../../docs/core_catalog/bindings/document.lm2#L45444):**

  ```lm2
  document\hdf5\hdf5\H5Ropen_region_async(input_app_file input_app_func input_app_line input_ref_ptr input_rapl_id input_oapl_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Asynchronous version of H5Ropen_region

  </details>

  **C implementation:** [H5R.c:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-746)

  Source: [H5R.c:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-736) · [H5Rpublic.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rpublic.h&lang=en#line-428) · [LMX adapter: document.lm2:45404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45404)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_60c00ea7607d48b2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5resize_memory`](../../docs/core_catalog/bindings/document.lm2#L58531)

  H5resize_memory() takes a pointer to an existing buffer and resizes the buffer to match the value in `size.` If necessary, the buffer is reallocated. If `size` is 0, the buffer is released.

  **Result:** On success, returns pointer to resized or reallocated buffer
  or returns NULL if size is 0 (zero).\n
  Returns NULL on failure.

  Success:    A pointer to the resized buffer.

  Failure:    NULL (the input buffer will be unchanged)

  -------------------------------------------------------------------------

  **Call shape [`H5resize_memory`](../../docs/core_catalog/bindings/document.lm2#L58531):**

  ```lm2
  document\hdf5\hdf5\H5resize_memory(input_mem input_size)
  ```

  <a id="worked-capi_c6bb82898f4ec092"></a>
  **LMX example · `H5resize_memory`**

  Save the address returned by `H5resize_memory` and check it before accessing the data.

  ```lm2
  @: address := document\hdf5\hdf5\H5resize_memory(mem size)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  The input buffer must either be NULL or have been allocated by
  H5allocate_memory() since the input buffer may be freed by the
  library.

  For certain behaviors, the pointer `mem` may be passed in as NULL.

  This function is intended to have the semantics of realloc():

  <table>
  <tr><td>\TText{H5resize_memory(buffer, size)}</td>
  <td>Resizes buffer. Returns pointer to resized buffer.</td></tr>
  <tr><td>\TText{H5resize_memory(NULL, size)}</td>
  <td>Allocates memory using HDF5 Library allocator.
  Returns pointer to new buffer</td></tr>
  <tr><td>\TText{H5resize_memory(buffer, 0)}</td>
  <td>Frees memory using HDF5 Library allocator.
  Returns NULL.</td></tr>
  <tr><td>\TText{H5resize_memory(NULL, 0)}</td>
  <td>Returns NULL (undefined in C standard).</td></tr>
  </table>

  Unlike realloc(), which allows for a "special pointer to be
  returned instead of NULL, this function always returns NULL on
  failure or when size is 0 (zero).

  -------------------------------------------------------------------------
  Function:    H5resize_memory

  Purpose:        Resize a memory buffer with the semantics of realloc().

  NOTE: This function is intended for use with filter
  plugins so that all allocation and free operations
  use the same memory allocator. It is not intended for
  use as a general memory allocator in applications.

  This function is thread-safe and does not take the API
  lock.

  Parameters:

  note: At this time, the only intended use for this function is to resize or
  reallocate memory that will be returned to the library (and eventually
  to the user) as a data buffer from a third-party HDF5 filter.

  note: This function does not take the global thread lock and may be executed
  concurrently.

  attention: To avoid heap corruption, allocated memory should be freed using
  the same library that initially allocated it. In most cases, the
  HDF5 API uses resources that are allocated and freed either
  entirely by the user or entirely by the library, so this is not a
  problem. In rare cases, however, HDF5 API calls will free memory
  that the user allocated.

  This function allows the user to safely
  allocate this memory.\n
  It is particularly important to use this function to resize
  memory on Microsoft Windows systems. In Windows, the C standard
  library is implemented in dynamic link libraries (DLLs) known as
  the C run-time (CRT).

  Each version of Visual Studio comes with
  multiple versions of the CRT DLLs (debug, release, et cetera) and
  allocating and freeing memory across DLL boundaries can cause
  resource leaks and subtle bugs due to heap corruption.\n
  Even when using this function, it is still best to ensure that
  all components of a C application are built with the same version
  of Visual Studio and the same configuration (Debug or Release),
  and thus linked against the same CRT.\n
  Only use this function to resize memory inside third-party HDF5
  filters.

  It will generally not be safe to use this function to
  resize memory for any other purpose.

  see: H5allocate_memory(), H5free_memory()

  since: 1.8.15

  </details>

  **C implementation:** [H5.c:1209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=en#line-1209)

  Source: [H5.c:1181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=en#line-1181) · [H5public.h:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5public.h&lang=en#line-901) · [LMX adapter: document.lm2:58519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58519)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c6bb82898f4ec092).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Convenience data and type operations

| Arguments | Meaning and use |
| --- | --- |
| `loc_id` | An open HDF5 object ID. Loc_id supplies the object relative to which a name is resolved; other IDs directly select a file, dataset, attribute or group. |
| `dset_name`, `name`, `path` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `type_id` | A datatype ID. Mem_type_id describes the in-memory representation separately from a dataset’s stored datatype. |
| `dims`, `rank` | A dataspace/selection: rank/dims describes shape, and start/stride/count/block defines a hyperslab. Mem_space_id and file_space_id map selected memory and file elements. |
| `buf` | Index kind, iteration order and position n select an object. An info structure or capacity-bounded buffer receives metadata/name; fields selects requested information. |
| `buffer`, `buf`, `lang_type`, `type_size`, `type_class`, `str`, `len`, `text` | Attribute/dataset data or a datatype’s textual description. A get/read buffer receives values; set/make takes source values. Type_size/type_class reports element information. |

- [`document\hdf5\H5LTdtype_to_text`](../../docs/core_catalog/bindings/document.lm2#L53429)

  ------------------------------------------------------------------------- Given an HDF5 datatype identifier, this function creates a description of this datatype in `lang_type` language format. A preliminary H5LTdtype_to_text() call can be made to determine the size of the buffer needed with a NULL passed in for `str.` This value is returned as `len.` That value can then be assigned to len for a second H5Ttype_to_text() call, which will retrieve the actual text description for the datatype.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTdtype_to_text`](../../docs/core_catalog/bindings/document.lm2#L53429):**

  ```lm2
  document\hdf5\hdf5\H5LTdtype_to_text(input_dtype input_str input_lang_type input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `len` is not big enough for the description, the text
  description will be truncated to fit in the buffer.

  Currently only DDL (#H5LT_DDL) is supported for `lang_type.`
  The complete DDL definition of HDF5 data types can be found in
  the `SPEC` chapter of the
  HDF5 User's Guide</a>.

  Example
  An example of DDL definition of `enum` type is shown as follows.
  H5LT_examples.c enum

  -------------------------------------------------------------------------
  Function:    H5LTdtype_to_text

  Purpose:     Convert HDF5 data type to DDL description.

  </details>

  **C implementation:** [H5LT.c:2170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-2170)

  Source: [H5LT.c:2158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-2158) · [H5LTpublic.h:1433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-1433) · [LMX adapter: document.lm2:53411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53411)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_76e76a58f8573b0f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTfind_dataset`](../../docs/core_catalog/bindings/document.lm2#L47419)

  ------------------------------------------------------------------------- H5LTfind_dataset() determines whether a dataset named name exists in the group specified by `loc_id.`

  **Result:** \htri_t

  **Call shape [`H5LTfind_dataset`](../../docs/core_catalog/bindings/document.lm2#L47419):**

  ```lm2
  document\hdf5\hdf5\H5LTfind_dataset(input_loc_id input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  loc_id must be a group identifier and `name` must
  specify a dataset that is a member of that group.

  H5Literate wants a non-const pointer but we have a const pointer in the API
  call. It's safe to ignore this because we control the callback, don't
  modify the op_data buffer (i.e.: dset_name) during the traversal, and the
  library never modifies that buffer.

  </details>

  **C implementation:** [H5LT.c:1261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1261)

  Source: [H5LT.c:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1254) · [H5LTpublic.h:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-628) · [LMX adapter: document.lm2:47399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47399)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ced92ca3a309c0dc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_dataset_info`](../../docs/core_catalog/bindings/document.lm2#L50457)

  ------------------------------------------------------------------------- H5LTget_dataset_info() retrieves information about a dataset named `dset_name` attached to the object `loc_id.`

  **Result:** \herr_t

  Success: 0, Failure: -1
  -------------------------------------------------------------------------

  **Call shape [`H5LTget_dataset_info`](../../docs/core_catalog/bindings/document.lm2#L50457):**

  ```lm2
  document\hdf5\hdf5\H5LTget_dataset_info(input_loc_id input_dset_name input_dims input_type_class input_type_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5LTget_dataset_info

  Purpose:     Gets information about a dataset.

  </details>

  **C implementation:** [H5LT.c:1139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1139)

  Source: [H5LT.c:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1129) · [H5LTpublic.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-604) · [LMX adapter: document.lm2:50439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50439)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_05ab50527db9faa1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_dataset_ndims`](../../docs/core_catalog/bindings/document.lm2#L50493)

  ------------------------------------------------------------------------- H5LTget_dataset_ndims() gets the dimensionality of a dataset named `dset_name` exists attached to the object `loc_id.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  -------------------------------------------------------------------------

  **Call shape [`H5LTget_dataset_ndims`](../../docs/core_catalog/bindings/document.lm2#L50493):**

  ```lm2
  document\hdf5\hdf5\H5LTget_dataset_ndims(input_loc_id input_dset_name input_rank)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5LTget_dataset_ndims

  Purpose: Gets the dimensionality of a dataset.

  </details>

  **C implementation:** [H5LT.c:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1088)

  Source: [H5LT.c:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1077) · [H5LTpublic.h:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-585) · [LMX adapter: document.lm2:50480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50480)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_80dc1dcb031e24da).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTmake_dataset`](../../docs/core_catalog/bindings/document.lm2#L50040)

  ------------------------------------------------------------------------- H5LTmake_dataset() creates and writes a dataset named dset_name attached to the object specified by the identifier `loc_id.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTmake_dataset`](../../docs/core_catalog/bindings/document.lm2#L50040):**

  ```lm2
  document\hdf5\hdf5\H5LTmake_dataset(input_loc_id input_dset_name input_rank input_dims input_type_id input_buffer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The parameter `type_id` can be any valid HDF5 Prdefined `PDTNAT`;
  For example, setting `type_id` to #H5T_NATIVE_INT will result in a dataset
  of  signed `integer` datatype .

  1.10.0 Fortran 2003 subroutine added to accept a C address of the data buffer.
  1.8.7 Fortran subroutine modified in this release to accommodate arrays
  with more than three dimensions.

  -------------------------------------------------------------------------
  Function: H5LTmake_dataset

  Purpose: Creates and writes a dataset of a type tid

  </details>

  **C implementation:** [H5LT.c:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-568)

  Source: [H5LT.c:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-555) · [H5LTpublic.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-196) · [LMX adapter: document.lm2:50021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50021)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6eda2c5be4da28c2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTmake_dataset_char`](../../docs/core_catalog/bindings/document.lm2#L49906)

  ------------------------------------------------------------------------- H5LTmake_dataset_char() creates and writes a dataset named `dset_name` attached to the object specified by the identifier `loc_id.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTmake_dataset_char`](../../docs/core_catalog/bindings/document.lm2#L49906):**

  ```lm2
  document\hdf5\hdf5\H5LTmake_dataset_char(input_loc_id input_dset_name input_rank input_dims input_buffer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The dataset's datatype will be `character`, #H5T_NATIVE_CHAR.

  -------------------------------------------------------------------------
  Function: H5LTmake_dataset_char

  Purpose: Creates and writes a dataset of H5T_NATIVE_CHAR type

  </details>

  **C implementation:** [H5LT.c:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-587)

  Source: [H5LT.c:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-574) · [H5LTpublic.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-227) · [LMX adapter: document.lm2:49889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-49889)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fa8d161b7159f7fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTmake_dataset_double`](../../docs/core_catalog/bindings/document.lm2#L49928)

  ------------------------------------------------------------------------- H5LTmake_dataset_double() creates and writes a dataset named `dset_name` attached to the object specified by the identifier `loc_id.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTmake_dataset_double`](../../docs/core_catalog/bindings/document.lm2#L49928):**

  ```lm2
  document\hdf5\hdf5\H5LTmake_dataset_double(input_loc_id input_dset_name input_rank input_dims input_buffer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The dataset's datatype will be
  native floating-point double , #H5T_NATIVE_DOUBLE.

  1.8.7 Fortran subroutine modified in this release to accommodate
  arrays with more than three dimensions.

  -------------------------------------------------------------------------
  Function: H5LTmake_dataset_double

  Purpose: Creates and writes a dataset of H5T_NATIVE_DOUBLE type

  </details>

  **C implementation:** [H5LT.c:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-677)

  Source: [H5LT.c:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-664) · [H5LTpublic.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-357) · [LMX adapter: document.lm2:49911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-49911)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_848dfc13a3d020fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTmake_dataset_float`](../../docs/core_catalog/bindings/document.lm2#L49950)

  ------------------------------------------------------------------------- H5LTmake_dataset_float() creates and writes a dataset named `dset_name` attached to the object specified by the identifier `loc_id.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTmake_dataset_float`](../../docs/core_catalog/bindings/document.lm2#L49950):**

  ```lm2
  document\hdf5\hdf5\H5LTmake_dataset_float(input_loc_id input_dset_name input_rank input_dims input_buffer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The dataset's datatype will be  native floating point ,
  #H5T_NATIVE_FLOAT.

  1.8.7 Fortran subroutine modified in this release to accommodate
  arrays with more than three dimensions.

  -------------------------------------------------------------------------
  Function: H5LTmake_dataset_float

  Purpose: Creates and writes a dataset of H5T_NATIVE_FLOAT type

  </details>

  **C implementation:** [H5LT.c:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-659)

  Source: [H5LT.c:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-646) · [H5LTpublic.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-329) · [LMX adapter: document.lm2:49933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-49933)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5fa14e7bd95198f3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTmake_dataset_int`](../../docs/core_catalog/bindings/document.lm2#L49972)

  ------------------------------------------------------------------------- H5LTmake_dataset_int() creates and writes a dataset named `dset_name` attached to the object specified by the identifier `loc_id.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTmake_dataset_int`](../../docs/core_catalog/bindings/document.lm2#L49972):**

  ```lm2
  document\hdf5\hdf5\H5LTmake_dataset_int(input_loc_id input_dset_name input_rank input_dims input_buffer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The dataset's datatype will be  native signed integer ,
  #H5T_NATIVE_INT.

  Fortran subroutine modified in this release to accommodate
  arrays with more than three dimensions.

  -------------------------------------------------------------------------
  Function: H5LTmake_dataset_int

  Purpose: Creates and writes a dataset of H5T_NATIVE_INT type

  </details>

  **C implementation:** [H5LT.c:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-623)

  Source: [H5LT.c:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-610) · [H5LTpublic.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-276) · [LMX adapter: document.lm2:49955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-49955)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f1527de2a930f5f4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTmake_dataset_long`](../../docs/core_catalog/bindings/document.lm2#L49994)

  ------------------------------------------------------------------------- H5LTmake_dataset_long() creates and writes a dataset named `dset_name` attached to the object specified by the identifier `loc_id.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTmake_dataset_long`](../../docs/core_catalog/bindings/document.lm2#L49994):**

  ```lm2
  document\hdf5\hdf5\H5LTmake_dataset_long(input_loc_id input_dset_name input_rank input_dims input_buffer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The dataset's datatype will be  long signed integer ,
  #H5T_NATIVE_LONG.

  -------------------------------------------------------------------------
  Function: H5LTmake_dataset_long

  Purpose: Creates and writes a dataset of H5T_NATIVE_LONG type

  </details>

  **C implementation:** [H5LT.c:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-641)

  Source: [H5LT.c:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-628) · [H5LTpublic.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-304) · [LMX adapter: document.lm2:49977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-49977)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_68943f2e03b7ca89).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTmake_dataset_short`](../../docs/core_catalog/bindings/document.lm2#L50016)

  ------------------------------------------------------------------------- H5LTmake_dataset_short() creates and writes a dataset named `dset_name` attached to the object specified by the identifier `loc_id.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTmake_dataset_short`](../../docs/core_catalog/bindings/document.lm2#L50016):**

  ```lm2
  document\hdf5\hdf5\H5LTmake_dataset_short(input_loc_id input_dset_name input_rank input_dims input_buffer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The dataset's datatype will be  short signed integer ,
  #H5T_NATIVE_SHORT.

  -------------------------------------------------------------------------
  Function: H5LTmake_dataset_short

  Purpose: Creates and writes a dataset of H5T_NATIVE_SHORT type

  </details>

  **C implementation:** [H5LT.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-605)

  Source: [H5LT.c:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-592) · [H5LTpublic.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-251) · [LMX adapter: document.lm2:49999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-49999)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1b49e2cd8bef478f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTmake_dataset_string`](../../docs/core_catalog/bindings/document.lm2#L48349)

  ------------------------------------------------------------------------- H5LTmake_dataset_string() creates and writes a dataset named `dset_name` attached to the object specified by the identifier `loc_id.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTmake_dataset_string`](../../docs/core_catalog/bindings/document.lm2#L48349):**

  ```lm2
  document\hdf5\hdf5\H5LTmake_dataset_string(input_loc_id input_dset_name input_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The dataset's datatype will be  C string , #H5T_C_S1.

  -------------------------------------------------------------------------
  Function: H5LTmake_dataset_string

  Purpose: Creates and writes a dataset of H5T_C_S1 type

  </details>

  **C implementation:** [H5LT.c:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-696)

  Source: [H5LT.c:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-683) · [H5LTpublic.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-385) · [LMX adapter: document.lm2:48336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48336)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d3c935d2809ba84e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTopen_file_image`](../../docs/core_catalog/bindings/document.lm2#L58551)

  ------------------------------------------------------------------------- H5LTopen_file_image() opens the HDF5 file image that is located in system memory at the address indicated by buf_ptr of size `buf_size.` H5LTopen_file_image() opens a file image with the Core driver, #H5FD_CORE.

  **Result:** Returns a file identifier if successful;
  otherwise returns a negative value.

  File identifier, Failure: -1

  -------------------------------------------------------------------------

  **Call shape [`H5LTopen_file_image`](../../docs/core_catalog/bindings/document.lm2#L58551):**

  ```lm2
  document\hdf5\hdf5\H5LTopen_file_image(input_buf_ptr input_buf_size input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A value of NULL for `buf_ptr` is invalid and will
  cause the function to fail.

  A value of 0 for `buf_size` is invalid and will cause
  the function to fail.

  The flags passed in `flags` specify whether to open the image
  read-only or read/write, whether HDF5 is to take control of the
  buffer, and instruction regarding releasing the buffer.
  Valid values are:
  - #H5LT_FILE_IMAGE_OPEN_RW
  - Specifies opening the file image in read/write mode.
  - Default without this flag: File image will be opened read-only.

  - #H5LT_FILE_IMAGE_DONT_COPY
  - Specifies to not copy the provided file image buffer;
  the buffer will be used directly. HDF5 will release the
  file image when finished.
  - Default without this flag: Copy the file image buffer and
  open the copied file image.

  - #H5LT_FILE_IMAGE_DONT_RELEASE
  - Specifies that HDF5 is not to release the buffer when
  the file opened with H5LTopen_file_image() is closed;
  releasing the buffer will be left to the application.
  - Default without this flag: HDF5 will automatically
  release the file image buffer after the file image is
  closed.  This flag is valid only when used with
  #H5LT_FILE_IMAGE_DONT_COPY.

  H5FIM_UG before using this feature set.\n
  See the “See Also” section below for links to other elements of
  HDF5 file image operations.

  There is no "See Also" section???

  -------------------------------------------------------------------------
  Function: H5LTopen_file_image

  Purpose: Open a user supplied file image using the core file driver.

  warning: \Bold{Failure Modes:}
  warning: H5LTopen_file_image() will fail if either `buf_ptr` is NULL
  or `buf_size` equals 0 (zero).

  note: **Motivation:**
  note: H5LTopen_file_image() and other elements of HDF5
  are used to load an image of an HDF5 file into system memory
  and open that image as a regular HDF5 file. An application can
  then use the file without the overhead of disk I/O.

  note: **Recommended Reading:**
  note: This function is part of the file image operations feature set.
  It is highly recommended to study the guide
  since: 1.8.9

  </details>

  **C implementation:** [H5LT.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-763)

  Source: [H5LT.c:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-753) · [H5LTpublic.h:1595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-1595) · [LMX adapter: document.lm2:58536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58536)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a5cef3082d4434b9).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTpath_valid`](../../docs/core_catalog/bindings/document.lm2#L50062)

  ------------------------------------------------------------------------- H5LTpath_valid() checks the validity of `path` relative to the identifier of an object, `loc_id.` Optionally, check_object_valid can be set to determine whether the final component of `path` resolves to an HDF5 object; if not, the final component is a dangling link.

  **Result:** Upon success:
  If `check_object_valid` is set to `FALSE`:
  Returns `TRUE` if the path is valid;
  otherwise returns `FALSE.`
  If `check_object_valid` is set to `TRUE`:
  Returns `TRUE` if the path is valid and
  resolves to an HDF5 object;
  otherwise returns `FALSE.`

  Upon error, returns a negative value.

  **Call shape [`H5LTpath_valid`](../../docs/core_catalog/bindings/document.lm2#L50062):**

  ```lm2
  document\hdf5\hdf5\H5LTpath_valid(input_loc_id input_path input_check_object_valid)
  ```

  <a id="worked-capi_bc10a94b9eb508c7"></a>
  **LMX example · `H5LTpath_valid`**

  Collect the inputs of `H5LTpath_valid` in one method description.

  ```lm2
  ReadH5LTpathValid:
      document\hdf5\hdf5\hid_t: loc_id
      const: @char: path
      native_bool: check_object_valid
      return: document\hdf5\hdf5\H5HL_DLL_htri_t
      run:
          return: document\hdf5\hdf5\H5LTpath_valid(loc_id path check_object_valid)
  ```

  Calling `run` yields a `H5HL_DLL_htri_t` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  The meaning of the function's return value depends on the
  value of `check_object_valid`:

  If `check_object_valid` is set to `FALSE`, H5LTpath_valid()
  will check all links in `path` to verify that they exist.
  If all the links in `path` exist, the function will
  return `TRUE`; otherwise the function will return `FALSE.`

  If `check_object_valid` is set to `TRUE`,
  H5LTpath_valid() will first check the links in `path`,
  as described above. If all the links exist,
  check_object_valid will then determine whether the final
  component of `path` resolves to an actual HDF5 object.
  H5LTpath_valid() will return `TRUE` if all the links in
  path exist and the final component resolves to an
  actual object; otherwise, it will return `FALSE.`

  path can be any one of the following:

  - An absolute path, which starts with a slash (\c /)
  indicating the file's root group, followed by the members
  - A relative path with respect to `loc_id`
  - A dot (`.`), if `loc_id` is the object identifier for
  the object itself.

  If `path` is an absolute path, then `loc_id` can be an
  identifier for any object in the file as it is used only to
  identify the file. If `path` is a relative path, then
  loc_id must be a file or a group identifier.

  check_object_valid be set to true or false.
  A call to  H5LTpath_valid() with arguments `loc_id`, “/”,
  and `check_object_valid` returns a positive value;
  in other words, H5LTpath_valid(loc_id, "/", check_object_valid)
  returns a positive value.
  In HDF5 version 1.8.16, this function returns 0.
  - Let ‘root’ denote a valid HDF5 group identifier that refers
  to the root group of an HDF5 file, and let `check_object_valid`
  be set to true or false.
  A call to H5LTpath_valid() with arguments ‘root’, “/”, and
  check_object_valid returns a positive value;
  in other words, H5LTpath_valid(root, "/", check_object_valid)
  returns a positive value.
  In HDF5 version 1.8.16, this function returns 0.

  1.10.0 Function behavior changed in this release.
  See the “Note on Behavior Change” section above.

  note:
  Note on Behavior Change:
  The behavior of  H5LTpath_valid() was changed in the 1.10.0 release
  in the case where the root group, “/”, is the value of path.
  This change is described below:
  - Let `loc_id` denote a valid HDF5 file identifier, and let

  </details>

  **C implementation:** [H5LT.c:3403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-3403)

  Source: [H5LTpublic.h:1500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-1500) · [LMX adapter: document.lm2:50045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50045) · [H5LTpublic.h:1586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-1586) · [LMX adapter: document.lm2:50045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50045)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bc10a94b9eb508c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTread_dataset`](../../docs/core_catalog/bindings/document.lm2#L49862)

  ------------------------------------------------------------------------- H5LTread_dataset() reads a dataset named `dset_name` attached to the object specified by the identifier `loc_id.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  -------------------------------------------------------------------------

  **Call shape [`H5LTread_dataset`](../../docs/core_catalog/bindings/document.lm2#L49862):**

  ```lm2
  document\hdf5\hdf5\H5LTread_dataset(input_loc_id input_dset_name input_type_id input_buffer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  1.10.0  Fortran 2003 subroutine added to accept a C
  address of the data buffer.
  1.8.7   Fortran subroutine modified in this release to
  accommodate arrays with more than three dimensions.

  -------------------------------------------------------------------------
  Function: H5LTread_dataset

  Purpose: Reads a dataset from disk.

  </details>

  **C implementation:** [H5LT.c:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-927)

  Source: [H5LT.c:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-916) · [H5LTpublic.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-413) · [LMX adapter: document.lm2:49847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-49847)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d57659bc48ceda35).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTread_dataset_char`](../../docs/core_catalog/bindings/document.lm2#L50342)

  ------------------------------------------------------------------------- H5LTread_dataset_char() reads a dataset named `dset_name` attached to the object specified by the identifier `loc_id.` The HDF5 datatype is #H5T_NATIVE_CHAR.

  **Result:** \herr_t

  Success: 0, Failure: -1

  -------------------------------------------------------------------------

  **Call shape [`H5LTread_dataset_char`](../../docs/core_catalog/bindings/document.lm2#L50342):**

  ```lm2
  document\hdf5\hdf5\H5LTread_dataset_char(input_loc_id input_dset_name input_buffer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5LTread_dataset_char

  Purpose: Reads a dataset from disk.

  </details>

  **C implementation:** [H5LT.c:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-943)

  Source: [H5LT.c:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-932) · [H5LTpublic.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-438) · [LMX adapter: document.lm2:50328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50328)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bba673e5a4e2b9ad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTread_dataset_double`](../../docs/core_catalog/bindings/document.lm2#L50385)

  ------------------------------------------------------------------------- H5LTread_dataset_double() reads a dataset named `dset_name` attached to the object specified by the identifier `loc_id.` The HDF5 datatype is #H5T_NATIVE_DOUBLE.

  **Result:** \herr_t

  Success: 0, Failure: -1

  -------------------------------------------------------------------------

  **Call shape [`H5LTread_dataset_double`](../../docs/core_catalog/bindings/document.lm2#L50385):**

  ```lm2
  document\hdf5\hdf5\H5LTread_dataset_double(input_loc_id input_dset_name input_buffer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  1.8.7 Fortran subroutine modified in this release to
  accommodate arrays with more than three dimensions.

  -------------------------------------------------------------------------
  Function: H5LTread_dataset_double

  Purpose: Reads a dataset from disk.

  </details>

  **C implementation:** [H5LT.c:1023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1023)

  Source: [H5LT.c:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1012) · [H5LTpublic.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-538) · [LMX adapter: document.lm2:50371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50371)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_abff021d2f55fd41).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTread_dataset_float`](../../docs/core_catalog/bindings/document.lm2#L50404)

  ------------------------------------------------------------------------- H5LTread_dataset_float() reads a dataset named `dset_name` attached to the object specified by the identifier `loc_id.` The HDF5 datatype is #H5T_NATIVE_FLOAT.

  **Result:** \herr_t

  Success: 0, Failure: -1

  -------------------------------------------------------------------------

  **Call shape [`H5LTread_dataset_float`](../../docs/core_catalog/bindings/document.lm2#L50404):**

  ```lm2
  document\hdf5\hdf5\H5LTread_dataset_float(input_loc_id input_dset_name input_buffer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  1.8.7 Fortran subroutine modified in this release to
  accommodate arrays with more than three dimensions.

  -------------------------------------------------------------------------
  Function: H5LTread_dataset_float

  Purpose: Reads a dataset from disk.

  </details>

  **C implementation:** [H5LT.c:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1007)

  Source: [H5LT.c:996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-996) · [H5LTpublic.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-517) · [LMX adapter: document.lm2:50390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50390)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_592ac9f53696884a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTread_dataset_int`](../../docs/core_catalog/bindings/document.lm2#L50476)

  ------------------------------------------------------------------------- H5LTread_dataset_int() reads a dataset named `dset_name` attached to the object specified by the identifier `loc_id.` The HDF5 datatype is #H5T_NATIVE_INT.

  **Result:** \herr_t

  Success: 0, Failure: -1

  -------------------------------------------------------------------------

  **Call shape [`H5LTread_dataset_int`](../../docs/core_catalog/bindings/document.lm2#L50476):**

  ```lm2
  document\hdf5\hdf5\H5LTread_dataset_int(input_loc_id input_dset_name input_buffer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  1.8.7 Fortran subroutine modified in this release to
  accommodate arrays with more than three dimensions.

  -------------------------------------------------------------------------
  Function: H5LTread_dataset_int

  Purpose: Reads a dataset from disk.

  </details>

  **C implementation:** [H5LT.c:975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-975)

  Source: [H5LT.c:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-964) · [H5LTpublic.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-476) · [LMX adapter: document.lm2:50462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50462)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3b9981bbd1536d56).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTread_dataset_long`](../../docs/core_catalog/bindings/document.lm2#L50538)

  ------------------------------------------------------------------------- H5LTread_dataset_long() reads a dataset named `dset_name` attached to the object specified by the identifier `loc_id.` The HDF5 datatype is #H5T_NATIVE_LONG.

  **Result:** \herr_t

  Success: 0, Failure: -1

  -------------------------------------------------------------------------

  **Call shape [`H5LTread_dataset_long`](../../docs/core_catalog/bindings/document.lm2#L50538):**

  ```lm2
  document\hdf5\hdf5\H5LTread_dataset_long(input_loc_id input_dset_name input_buffer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5LTread_dataset_long

  Purpose: Reads a dataset from disk.

  </details>

  **C implementation:** [H5LT.c:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-991)

  Source: [H5LT.c:980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-980) · [H5LTpublic.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-498) · [LMX adapter: document.lm2:50524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50524)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ee4c7fd88887449e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTread_dataset_short`](../../docs/core_catalog/bindings/document.lm2#L50557)

  ------------------------------------------------------------------------- H5LTread_dataset_short() reads a dataset named `dset_name` attached to the object specified by the identifier `loc_id.` The HDF5 datatype is #H5T_NATIVE_SHORT.

  **Result:** \herr_t

  Success: 0, Failure: -1

  -------------------------------------------------------------------------

  **Call shape [`H5LTread_dataset_short`](../../docs/core_catalog/bindings/document.lm2#L50557):**

  ```lm2
  document\hdf5\hdf5\H5LTread_dataset_short(input_loc_id input_dset_name input_buffer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5LTread_dataset_short

  Purpose: Reads a dataset from disk.

  </details>

  **C implementation:** [H5LT.c:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-959)

  Source: [H5LT.c:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-948) · [H5LTpublic.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-457) · [LMX adapter: document.lm2:50543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50543)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f3d16f9eb41757bd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTread_dataset_string`](../../docs/core_catalog/bindings/document.lm2#L50324)

  ------------------------------------------------------------------------- H5LTread_dataset_string() reads a dataset named `dset_name` attached to the object specified by the identifier `loc_id.` The HDF5 datatype is #H5T_C_S1.

  **Result:** \herr_t

  Success: 0, Failure: -1

  -------------------------------------------------------------------------

  **Call shape [`H5LTread_dataset_string`](../../docs/core_catalog/bindings/document.lm2#L50324):**

  ```lm2
  document\hdf5\hdf5\H5LTread_dataset_string(input_loc_id input_dset_name input_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5LTread_dataset_string

  Purpose: Reads a dataset

  </details>

  **C implementation:** [H5LT.c:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1039)

  Source: [H5LT.c:1028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1028) · [H5LTpublic.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-559) · [LMX adapter: document.lm2:50310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50310)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4c45d6cd9120afc6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTtext_to_dtype`](../../docs/core_catalog/bindings/document.lm2#L43676)

  ------------------------------------------------------------------------- Given a text description of a datatype, this function creates an HDF5 datatype and returns the datatype identifier. The text description of the datatype has to comply with the lang_type definition of HDF5 datatypes. Currently, only the DDL(#H5LT_DDL) is supported. The complete DDL definition of HDF5 datatypes can be found in the `SPEC` chapter of the HDF5 User's Guide</a>.

  **Result:** Returns the datatype identifier(non-negative) if successful;
  otherwise returns a negative value.

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTtext_to_dtype`](../../docs/core_catalog/bindings/document.lm2#L43676):**

  ```lm2
  document\hdf5\hdf5\H5LTtext_to_dtype(input_text input_lang_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Example
  An example of DDL definition of `enum` type is shown as follows.
  H5LT_examples.c enum

  -------------------------------------------------------------------------
  Function: H5LTtext_to_dtype

  Purpose:  Convert DDL description to HDF5 data type.

  </details>

  **C implementation:** [H5LT.c:1874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1874)

  Source: [H5LT.c:1862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1862) · [H5LTpublic.h:1402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LTpublic.h&lang=en#line-1402) · [LMX adapter: document.lm2:43662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43662)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8ef6f99b43fffd97).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)
