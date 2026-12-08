# Groups, links and objects

Groups, links and objects — the HDF5 library.

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\hdf5`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| HDF5 | [Help](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L39436) | Reading and writing hierarchical datasets, multidimensional arrays and metadata. |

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

- [`document\hdf5\H5Gclose`](../../docs/core_catalog/bindings/document.lm2#L42085)

  ------------------------------------------------------------------------- group_id cannot be used again until another H5Gcreate() or H5Gopen() is called on it.

  **Result:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Gclose`](../../docs/core_catalog/bindings/document.lm2#L42085):**

  ```lm2
  document\hdf5\hdf5\H5Gclose(input_group_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5G.c:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=en#line-866)

  Source: [H5G.c:855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5G.c#L855) · [H5Gpublic.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L453)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d2f9e5524f967dee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gclose_async`](../../docs/core_catalog/bindings/document.lm2#L44904)

  ------------------------------------------------------------------------- Function: H5Gclose_async

  **Result:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Gclose_async`](../../docs/core_catalog/bindings/document.lm2#L44904):**

  ```lm2
  document\hdf5\hdf5\H5Gclose_async(input_app_file input_app_func input_app_line input_group_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5G.c:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=en#line-896)

  Source: [H5G.c:886](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5G.c#L886) · [H5Gpublic.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L488)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3b1f9db2faaf8c19).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gcreate1`](../../docs/core_catalog/bindings/document.lm2#L50557)

  ------------------------------------------------------------------------- H5Gcreate1() creates a new group with the specified name at the specified location, `loc_id.` `loc_id` may be a file, group, dataset, named datatype or attribute. If an attribute, dataset, or named datatype is specified for `loc_id` then the group will be created at the location where the attribute, dataset, or named datatype is attached. The name, name, must not already be taken by some other object and all parent groups must already exist.

  **Result:** \hid_t{group}

  Success:	The object ID of a new, empty group open for
  writing.  Call H5Gclose() when finished with
  the group.

  Failure:	H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Gcreate1`](../../docs/core_catalog/bindings/document.lm2#L50557):**

  ```lm2
  document\hdf5\hdf5\H5Gcreate1(input_loc_id input_name input_size_hint)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Gdeprec.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=en#line-153)

  Source: [H5Gdeprec.c:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gdeprec.c#L130) · [H5Gpublic.h:591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L591)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_23ceeab0dbfb0cbe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gcreate2`](../../docs/core_catalog/bindings/document.lm2#L49581)

  ------------------------------------------------------------------------- H5Gcreate2() creates a new group in a file. After a group has been created, links to datasets and to other groups can be added.

  **Result:** \hid_t{group}

  Success:    The object ID of a new, empty group open for
  writing.  Call H5Gclose() when finished with
  the group.

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Gcreate2`](../../docs/core_catalog/bindings/document.lm2#L49581):**

  ```lm2
  document\hdf5\hdf5\H5Gcreate2(input_loc_id input_name input_lcpl_id input_gcpl_id input_gapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5G.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=en#line-222)

  Source: [H5G.c:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5G.c#L198) · [H5Gpublic.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a202d5f52b92edb7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gcreate_anon`](../../docs/core_catalog/bindings/document.lm2#L42223)

  ------------------------------------------------------------------------- H5Gcreate1() does not provide for the use of custom property lists; H5Gcreate1() always uses default properties. H5Gcreate_anon() neither provides the new group's name nor links it into the HDF5 file structure; those actions must be performed separately through a call to H5Olink(), which offers greater control over linking. H5Gcreate_anon() does not directly provide a hint mechanism for the group's heap size. Comparable information can be included in the group creation property list `gcpl_id` through a H5Pset_local_heap_size_hint() call.

  **Result:** Success:    The object ID of a new, empty group open for
  writing. Call H5Gclose() when finished with
  the group.

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Gcreate_anon`](../../docs/core_catalog/bindings/document.lm2#L42223):**

  ```lm2
  document\hdf5\hdf5\H5Gcreate_anon(input_loc_id input_gcpl_id input_gapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5G.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=en#line-314)

  Source: [H5G.c:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5G.c#L281) · [H5Gpublic.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c8deb8692e0644a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gcreate_async`](../../docs/core_catalog/bindings/document.lm2#L44633)

  ------------------------------------------------------------------------- Function: H5Gcreate_async

  **Result:** Success:    A group ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Gcreate_async`](../../docs/core_catalog/bindings/document.lm2#L44633):**

  ```lm2
  document\hdf5\hdf5\H5Gcreate_async(input_app_file input_app_func input_app_line input_loc_id input_name input_lcpl_id input_gcpl_id input_gapl_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5G.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=en#line-247)

  Source: [H5G.c:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5G.c#L236) · [H5Gpublic.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5522145850a8a69b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gflush`](../../docs/core_catalog/bindings/document.lm2#L42093)

  ------------------------------------------------------------------------- Function: H5Gflush

  **Result:** Non-negative on success, negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Gflush`](../../docs/core_catalog/bindings/document.lm2#L42093):**

  ```lm2
  document\hdf5\hdf5\H5Gflush(input_group_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5G.c:956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=en#line-956)

  Source: [H5G.c:946](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5G.c#L946) · [H5Gpublic.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L428)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_338be3e10d833781).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_comment`](../../docs/core_catalog/bindings/document.lm2#L50735)

  ------------------------------------------------------------------------- bufsize. Otherwise returns a negative value.

  **Result:** Returns the number of characters in the comment, counting the `NULL`
  terminator, if successful; the value returned may be larger than

  **Call shape [`H5Gget_comment`](../../docs/core_catalog/bindings/document.lm2#L50735):**

  ```lm2
  document\hdf5\hdf5\H5Gget_comment(input_loc_id input_name input_bufsize input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Gdeprec.c:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=en#line-764)

  Source: [H5Gpublic.h:933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L933) · [H5Gpublic.h:974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L974)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c8dee9ba7f8749c3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L42073)

  ------------------------------------------------------------------------- Function: H5Gget_create_plist

  **Result:** Success:    ID for a copy of the group creation
  property list.  The property list ID should be
  released by calling H5Pclose().

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Gget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L42073):**

  ```lm2
  document\hdf5\hdf5\H5Gget_create_plist(input_group_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5G.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=en#line-502)

  Source: [H5G.c:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5G.c#L488) · [H5Gpublic.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L247)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4a7a2d0c585b3230).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_info`](../../docs/core_catalog/bindings/document.lm2#L53028)

  ------------------------------------------------------------------------- H5Gget_info() retrieves information about the group at location specified by `loc_id.` The information is returned in the `ginfo.`

  **Result:** \hid_t{group}

  **Call shape [`H5Gget_info`](../../docs/core_catalog/bindings/document.lm2#L53028):**

  ```lm2
  document\hdf5\hdf5\H5Gget_info(input_loc_id input_ginfo)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5G.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=en#line-584)

  Source: [H5Gpublic.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L249) · [H5Gpublic.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L273)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ea2a01d51de53f05).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_info_async`](../../docs/core_catalog/bindings/document.lm2#L45219)

  **Call shape [`H5Gget_info_async`](../../docs/core_catalog/bindings/document.lm2#L45219):**

  ```lm2
  document\hdf5\hdf5\H5Gget_info_async(input_app_file input_app_func input_app_line input_loc_id input_ginfo input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5G.c:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=en#line-608)

  Source: [H5Gpublic.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L284) · [H5Gpublic.h:501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L501)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_01e6fdfaf42ef8d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_info_by_idx`](../../docs/core_catalog/bindings/document.lm2#L47934)

  ------------------------------------------------------------------------- The size of the object name if successful, or 0 if no name is associated with the group identifier, or negative value, if failure occurred

  **Result:** Returns

  **Call shape [`H5Gget_info_by_idx`](../../docs/core_catalog/bindings/document.lm2#L47934):**

  ```lm2
  document\hdf5\hdf5\H5Gget_info_by_idx(input_loc_id input_group_name input_idx_type input_order input_n input_ginfo input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5G.c:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=en#line-797)

  Source: [H5Gpublic.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L339) · [H5Gpublic.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L382)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8caf8fb6364d513f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_info_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L43960)

  **Call shape [`H5Gget_info_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L43960):**

  ```lm2
  document\hdf5\hdf5\H5Gget_info_by_idx_async(input_app_file input_app_func input_app_line input_loc_id input_group_name input_idx_type input_order input_n input_ginfo input_lapl_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5G.c:823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=en#line-823)

  Source: [H5Gpublic.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L394) · [H5Gpublic.h:503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L503)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9d0a946e3b76f25e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_info_by_name`](../../docs/core_catalog/bindings/document.lm2#L50098)

  ------------------------------------------------------------------------- H5Gget_info_by_name() retrieves information about the group `name` at location specified by `loc_id.` The information is returned in the `ginfo` struct.

  **Result:** \herr_t

  **Call shape [`H5Gget_info_by_name`](../../docs/core_catalog/bindings/document.lm2#L50098):**

  ```lm2
  document\hdf5\hdf5\H5Gget_info_by_name(input_loc_id input_name input_ginfo input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5G.c:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=en#line-690)

  Source: [H5Gpublic.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L290) · [H5Gpublic.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L320)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a6f8ac064e12f01f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_info_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L44661)

  **Call shape [`H5Gget_info_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L44661):**

  ```lm2
  document\hdf5\hdf5\H5Gget_info_by_name_async(input_app_file input_app_func input_app_line input_loc_id input_name input_ginfo input_lapl_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5G.c:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=en#line-714)

  Source: [H5Gpublic.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L331) · [H5Gpublic.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L502)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_22a0137a7fe8cf11).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_linkval`](../../docs/core_catalog/bindings/document.lm2#L50753)

  ------------------------------------------------------------------------- H5Gget_linkval() returns up to size characters of the name of the object that the symbolic link name points to.

  **Result:** \herr_t

  **Call shape [`H5Gget_linkval`](../../docs/core_catalog/bindings/document.lm2#L50753):**

  ```lm2
  document\hdf5\hdf5\H5Gget_linkval(input_loc_id input_name input_size input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Gdeprec.c:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=en#line-645)

  Source: [H5Gpublic.h:851](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L851) · [H5Gpublic.h:890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L890)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ba06defebc688141).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_num_objs`](../../docs/core_catalog/bindings/document.lm2#L53986)

  ------------------------------------------------------------------------- H5Gget_num_objs() returns number of objects in a group. Group is specified by its identifier `loc_id.` If a file identifier is passed in, then the number of objects in the root group is returned.

  **Result:** \herr_t

  **Call shape [`H5Gget_num_objs`](../../docs/core_catalog/bindings/document.lm2#L53986):**

  ```lm2
  document\hdf5\hdf5\H5Gget_num_objs(input_loc_id input_num_objs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Gdeprec.c:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=en#line-901)

  Source: [H5Gpublic.h:1044](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L1044) · [H5Gpublic.h:1066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L1066)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f147a8cc077a493b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_objinfo`](../../docs/core_catalog/bindings/document.lm2#L50044)

  ------------------------------------------------------------------------- H5Gget_objinfo() returns information about the specified object through the `statbuf` argument.

  **Result:** \herr_t

  **Upstream example:**

  ```c
           H5Gget_objinfo (loc_id name  ...)
           H5Gget_objinfo (obj_id .     ...)
  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`H5Gget_objinfo`](../../docs/core_catalog/bindings/document.lm2#L50044):**

  ```lm2
  document\hdf5\hdf5\H5Gget_objinfo(input_loc_id input_name input_follow_link input_statbuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Gdeprec.c:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=en#line-951)

  Source: [H5Gpublic.h:1067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L1067) · [H5Gpublic.h:1125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L1125)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_62d60893cf89d534).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_objname_by_idx`](../../docs/core_catalog/bindings/document.lm2#L51975)

  ------------------------------------------------------------------------- H5Gget_objname_by_idx() returns the name of the object specified by the index `idx` in the group `loc_id.`

  **Result:** Returns the size of the object name if successful, or 0 if no name is
  associated with the group identifier. Otherwise returns a negative
  value.

  **Call shape [`H5Gget_objname_by_idx`](../../docs/core_catalog/bindings/document.lm2#L51975):**

  ```lm2
  document\hdf5\hdf5\H5Gget_objname_by_idx(input_loc_id input_idx input_name input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Gdeprec.c:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=en#line-1189)

  Source: [H5Gpublic.h:1126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L1126) · [H5Gpublic.h:1172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L1172)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_254da4d712dd8857).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_objtype_by_idx`](../../docs/core_catalog/bindings/document.lm2#L51743)

  ------------------------------------------------------------------------- H5Gget_objtype_by_idx() returns the type of the object specified by the index `idx` in the group `loc_id.`

  **Result:** Returns the type of the object if successful. Otherwise returns a
  negative value.

  Success:        H5G_GROUP(1), H5G_DATASET(2), H5G_TYPE(3)
  Failure:	H5G_UNKNOWN

  -------------------------------------------------------------------------

  **Call shape [`H5Gget_objtype_by_idx`](../../docs/core_catalog/bindings/document.lm2#L51743):**

  ```lm2
  document\hdf5\hdf5\H5Gget_objtype_by_idx(input_loc_id input_idx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Gdeprec.c:1251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=en#line-1251)

  Source: [H5Gdeprec.c:1238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gdeprec.c#L1238) · [H5Gpublic.h:1173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L1173)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d64dfa0509057260).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Giterate`](../../docs/core_catalog/bindings/document.lm2#L50481)

  ------------------------------------------------------------------------- H5Giterate() iterates over the members of name in the file or group specified with `loc_id.` For each object in the group, the \p op_data and some additional information, specified below, are passed to the operator function. The iteration begins with the `idx` object in the group and the next element to be processed by the operator is returned in `idx.` If `idx` is NULL, then the iterator starts at the first group member; since no stopping point is returned in this case, the iterator cannot be restarted if one of the calls to its operator returns non-zero. H5Giterate() does not recursively follow links into subgroups of the specified group.

  **Result:** \herr_t

  Success:    The return value of the first operator that
  returns non-zero, or zero if all members were
  processed with no operator returning non-zero.

  Failure:    Negative if something goes wrong within the
  library, or the negative value returned by one
  of the operators.

  -------------------------------------------------------------------------

  **Call shape [`H5Giterate`](../../docs/core_catalog/bindings/document.lm2#L50481):**

  ```lm2
  document\hdf5\hdf5\H5Giterate(input_loc_id input_name input_idx input_op input_op_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Gdeprec.c:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=en#line-839)

  Source: [H5Gdeprec.c:814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gdeprec.c#L814) · [H5Gpublic.h:975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L975)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0666dddd4499cee7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Glink`](../../docs/core_catalog/bindings/document.lm2#L46244)

  ------------------------------------------------------------------------- H5Glink() creates a new name for an object that has some current name, possibly one of many names it currently has.

  **Result:** \herr_t

  **Call shape [`H5Glink`](../../docs/core_catalog/bindings/document.lm2#L46244):**

  ```lm2
  document\hdf5\hdf5\H5Glink(input_cur_loc_id input_type input_cur_name input_new_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Gdeprec.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=en#line-296)

  Source: [H5Gdeprec.c:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gdeprec.c#L287) · [H5Gpublic.h:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L669)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d3314fbbfce62dfc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Glink2`](../../docs/core_catalog/bindings/document.lm2#L47575)

  ------------------------------------------------------------------------- H5Glink2() creates a new name for an object that has some current name, possibly one of many names it currently has.

  **Result:** \herr_t

  **Call shape [`H5Glink2`](../../docs/core_catalog/bindings/document.lm2#L47575):**

  ```lm2
  document\hdf5\hdf5\H5Glink2(input_cur_loc_id input_cur_name input_type input_new_loc_id input_new_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Gdeprec.c:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=en#line-383)

  Source: [H5Gdeprec.c:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gdeprec.c#L374) · [H5Gpublic.h:706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L706)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3c58649aa1468300).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gmove`](../../docs/core_catalog/bindings/document.lm2#L48383)

  ------------------------------------------------------------------------- H5Gmove() renames an object within an HDF5 file. The original name, src_name, is unlinked from the group graph and the new name, \p dst_name, is inserted as an atomic operation. Both names are interpreted relative to `loc_id`, which is either a file or a group identifier.

  **Result:** \herr_t

  **Call shape [`H5Gmove`](../../docs/core_catalog/bindings/document.lm2#L48383):**

  ```lm2
  document\hdf5\hdf5\H5Gmove(input_src_loc_id input_src_name input_dst_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Gdeprec.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=en#line-477)

  Source: [H5Gdeprec.c:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gdeprec.c#L469) · [H5Gpublic.h:745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L745)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3ff7677a556ddc9b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gmove2`](../../docs/core_catalog/bindings/document.lm2#L49426)

  ------------------------------------------------------------------------- H5Gmove2() renames an object within an HDF5 file. The original name, src_name, is unlinked from the group graph and the new name, \p dst_name, is inserted as an atomic operation.

  **Result:** \herr_t

  **Call shape [`H5Gmove2`](../../docs/core_catalog/bindings/document.lm2#L49426):**

  ```lm2
  document\hdf5\hdf5\H5Gmove2(input_src_loc_id input_src_name input_dst_loc_id input_dst_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Gdeprec.c:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=en#line-521)

  Source: [H5Gdeprec.c:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gdeprec.c#L513) · [H5Gpublic.h:775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L775)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f0b156dbfbeba172).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gopen1`](../../docs/core_catalog/bindings/document.lm2#L47346)

  ------------------------------------------------------------------------- H5Gopen1() opens an existing group, `name`, at the location specified by `loc_id.`

  **Result:** \hid_t{group}

  Success:	Object ID of the group.

  Failure:	H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Gopen1`](../../docs/core_catalog/bindings/document.lm2#L47346):**

  ```lm2
  document\hdf5\hdf5\H5Gopen1(input_loc_id input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Gdeprec.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=en#line-248)

  Source: [H5Gdeprec.c:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gdeprec.c#L233) · [H5Gpublic.h:642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L642)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_12eb516bfe67fca8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gopen2`](../../docs/core_catalog/bindings/document.lm2#L49268)

  ------------------------------------------------------------------------- H5Gopen2() opens an existing group, `name`, at the location specified by `loc_id.`

  **Result:** \hid_t{group}

  Success:    Object ID of the group

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Gopen2`](../../docs/core_catalog/bindings/document.lm2#L49268):**

  ```lm2
  document\hdf5\hdf5\H5Gopen2(input_loc_id input_name input_gapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5G.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=en#line-430)

  Source: [H5G.c:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5G.c#L414) · [H5Gpublic.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L183)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_65899c92f536216c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gopen_async`](../../docs/core_catalog/bindings/document.lm2#L44464)

  ------------------------------------------------------------------------- Function: H5Gopen_async

  **Result:** Success:    A group ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Gopen_async`](../../docs/core_catalog/bindings/document.lm2#L44464):**

  ```lm2
  document\hdf5\hdf5\H5Gopen_async(input_app_file input_app_func input_app_line input_loc_id input_name input_gapl_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5G.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=en#line-455)

  Source: [H5G.c:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5G.c#L444) · [H5Gpublic.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L222)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e5cd1fe9f7a9d38c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Grefresh`](../../docs/core_catalog/bindings/document.lm2#L42101)

  ------------------------------------------------------------------------- Function: H5Grefresh

  **Result:** Non-negative on success, negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Grefresh`](../../docs/core_catalog/bindings/document.lm2#L42101):**

  ```lm2
  document\hdf5\hdf5\H5Grefresh(input_group_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5G.c:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=en#line-994)

  Source: [H5G.c:984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5G.c#L984) · [H5Gpublic.h:451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L451)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fc71a9a6dad0490d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gset_comment`](../../docs/core_catalog/bindings/document.lm2#L48330)

  ------------------------------------------------------------------------- H5Gset_comment() sets the comment for the object specified by \p loc_id and name to comment. Any previously existing comment is overwritten.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Gset_comment`](../../docs/core_catalog/bindings/document.lm2#L48330):**

  ```lm2
  document\hdf5\hdf5\H5Gset_comment(input_loc_id input_name input_comment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Gdeprec.c:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=en#line-701)

  Source: [H5Gdeprec.c:686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gdeprec.c#L686) · [H5Gpublic.h:891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L891)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fcec398c1fe8999e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gunlink`](../../docs/core_catalog/bindings/document.lm2#L47405)

  ------------------------------------------------------------------------- H5Gunlink() removes the object specified by `name` from the group graph and decrements the link count for the object to which `name` points. This action eliminates any association between name and the object to which name pointed.

  **Result:** \herr_t

  **Call shape [`H5Gunlink`](../../docs/core_catalog/bindings/document.lm2#L47405):**

  ```lm2
  document\hdf5\hdf5\H5Gunlink(input_loc_id input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Gdeprec.c:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=en#line-598)

  Source: [H5Gdeprec.c:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gdeprec.c#L590) · [H5Gpublic.h:808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L808)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d4d48a7b6d8d5a70).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5garbage_collect`](../../docs/core_catalog/bindings/document.lm2#L58814)

  ------------------------------------------------------------------------- Function: H5garbage_collect

  **Result:** Success:    non-negative

  Failure:    negative

  -------------------------------------------------------------------------

  **Call shape [`H5garbage_collect`](../../docs/core_catalog/bindings/document.lm2#L58814):**

  ```lm2
  document\hdf5\hdf5\H5garbage_collect()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [H5.c:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=en#line-561)

  Source: [H5.c:543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5.c#L543) · [H5public.h:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L604)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8e9b650a1847a6a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5get_free_list_sizes`](../../docs/core_catalog/bindings/document.lm2#L59093)

  H5get_free_list_sizes() obtains the current size of the different kinds of free lists that the library uses to manage memory. The free list sizes can be set with H5set_free_list_limits() and garbage collected with H5garbage_collect(). These lists are global for the entire library.

  **Result:** \herr_t

  **Call shape [`H5get_free_list_sizes`](../../docs/core_catalog/bindings/document.lm2#L59093):**

  ```lm2
  document\hdf5\hdf5\H5get_free_list_sizes(input_reg_size input_arr_size input_blk_size input_fac_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5.c:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=en#line-639)

  Source: [H5public.h:681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L681) · [H5public.h:699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L699)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_dd07cd05d21507bc).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5get_libversion`](../../docs/core_catalog/bindings/document.lm2#L59134)

  H5get_libversion() retrieves the major, minor, and release numbers of the version of the HDF5 library which is linked to the application.

  **Result:** \herr_t

  **Call shape [`H5get_libversion`](../../docs/core_catalog/bindings/document.lm2#L59134):**

  ```lm2
  document\hdf5\hdf5\H5get_libversion(input_majnum input_minnum input_relnum)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5.c:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=en#line-799)

  Source: [H5public.h:700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L700) · [H5public.h:716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L716)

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

- [`document\hdf5\H5LDget_dset_dims`](../../docs/core_catalog/bindings/document.lm2#L53921)

  ------------------------------------------------------------------------- H5LDget_dset_dims() retrieves the current dimension sizes for the dataset `did` through the parameter `cur_dims.` It will return failure if `cur_dims` is NULL.

  **Result:** \herr_t

  Success: 0
  Failure: negative value

  -------------------------------------------------------------------------

  **Call shape [`H5LDget_dset_dims`](../../docs/core_catalog/bindings/document.lm2#L53921):**

  ```lm2
  document\hdf5\hdf5\H5LDget_dset_dims(input_did input_cur_dims)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LD.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LD.c&lang=en#line-572)

  Source: [H5LD.c:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LD.c#L561) · [H5LDpublic.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LDpublic.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f1b3455e97ff3e1b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LDget_dset_elmts`](../../docs/core_catalog/bindings/document.lm2#L53739)

  ------------------------------------------------------------------------- H5LDget_dset_dims() retrieves selected data of the dataset did and stores the data in the parameter `buf.` The difference between the parameters `prev_dims` and cur_dims indicates the dimension sizes of the data to be selected from the dataset. Note that `cur_dims` must have at least one dimension whose size is greater than the corresponding dimension in `prev_dims.` Users can determine the size of buf by multiplying the datatype size of the dataset by the number of selected elements.

  **Result:** \herr_t

  Success: 0
  Failure: negative value

  -------------------------------------------------------------------------

  **Call shape [`H5LDget_dset_elmts`](../../docs/core_catalog/bindings/document.lm2#L53739):**

  ```lm2
  document\hdf5\hdf5\H5LDget_dset_elmts(input_did input_prev_dims input_cur_dims input_fields input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LD.c:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LD.c&lang=en#line-604)

  Source: [H5LD.c:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LD.c#L593) · [H5LDpublic.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LDpublic.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ff10f95b601b2042).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LDget_dset_type_size`](../../docs/core_catalog/bindings/document.lm2#L47227)

  ------------------------------------------------------------------------- H5LDget_dset_type_size() allows the user to find out the datatype size for the dataset associated with `did.` If the parameter `fields` is NULL, this routine just returns the size of the dataset's datatype. If the dataset has a compound datatype and `fields` is non-NULL, this routine returns the size of the datatype(s) for the selected fields specified in `fields.` Note that ’,’ is the separator for the fields of a compound datatype while ’.’ (dot) is the separator for a nested field. Use a backslash ( \ ) to escape characters in field names that conflict with these two separators.

  **Result:** If successful, returns the size in bytes of the
  dataset's datatype. Otherwise, returns 0.

  Success: size in bytes of the dataset's datatype
  Failure: 0 (valid datatypes are never zero size)

  -------------------------------------------------------------------------

  **Call shape [`H5LDget_dset_type_size`](../../docs/core_catalog/bindings/document.lm2#L47227):**

  ```lm2
  document\hdf5\hdf5\H5LDget_dset_type_size(input_did input_fields)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LD.c:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LD.c&lang=en#line-588)

  Source: [H5LD.c:577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LD.c#L577) · [H5LDpublic.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LDpublic.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9ba184745102a31f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lcopy`](../../docs/core_catalog/bindings/document.lm2#L49521)

  H5Lcopy() copies the link specified by `src_name` from the location specified by `src_loc_id` to the location specified by dst_loc_id. The new copy of the link is created with the name dst_name.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Lcopy`](../../docs/core_catalog/bindings/document.lm2#L49521):**

  ```lm2
  document\hdf5\hdf5\H5Lcopy(input_src_loc input_src_name input_dst_loc input_dst_name input_lcpl_id input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5L.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-193)

  Source: [H5L.c:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L181) · [H5Lpublic.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L169)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_05a2c139ab695a5c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lcreate_external`](../../docs/core_catalog/bindings/document.lm2#L43684)

  H5Lcreate_external() creates a new external link. An external link is a soft link to an object in a different HDF5 file from the location of the link, i.e., to an external object.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Lcreate_external`](../../docs/core_catalog/bindings/document.lm2#L43684):**

  ```lm2
  document\hdf5\hdf5\H5Lcreate_external(input_file_name input_obj_name input_link_loc_id input_link_name input_lcpl_id input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5L.c:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-609)

  Source: [H5L.c:591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L591) · [H5Lpublic.h:1287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1287)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ac6afb9bbdba60c8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lcreate_hard`](../../docs/core_catalog/bindings/document.lm2#L49473)

  H5Lcreate_hard() creates a new hard link to a pre-existing object in an HDF5 file.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Lcreate_hard`](../../docs/core_catalog/bindings/document.lm2#L49473):**

  ```lm2
  document\hdf5\hdf5\H5Lcreate_hard(input_cur_loc input_cur_name input_dst_loc input_dst_name input_lcpl_id input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5L.c:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-527)

  Source: [H5L.c:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L513) · [H5Lpublic.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L229)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c20cd0e80899eac0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lcreate_hard_async`](../../docs/core_catalog/bindings/document.lm2#L44375)

  ------------------------------------------------------------------------- Function: H5Lcreate_hard_async

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Lcreate_hard_async`](../../docs/core_catalog/bindings/document.lm2#L44375):**

  ```lm2
  document\hdf5\hdf5\H5Lcreate_hard_async(input_app_file input_app_func input_app_line input_cur_loc_id input_cur_name input_new_loc_id input_new_name input_lcpl_id input_lapl_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5L.c:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-558)

  Source: [H5L.c:543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L543) · [H5Lpublic.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L287)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b9922a81279980a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lcreate_soft`](../../docs/core_catalog/bindings/document.lm2#L45564)

  H5Lcreate_soft() creates a new soft link to an object in an HDF5 file.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Lcreate_soft`](../../docs/core_catalog/bindings/document.lm2#L45564):**

  ```lm2
  document\hdf5\hdf5\H5Lcreate_soft(input_link_target input_link_loc_id input_link_name input_lcpl_id input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5L.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-361)

  Source: [H5L.c:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L345) · [H5Lpublic.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L294)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_88011dab14873498).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lcreate_soft_async`](../../docs/core_catalog/bindings/document.lm2#L43743)

  ------------------------------------------------------------------------- Function: H5Lcreate_soft_async

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Lcreate_soft_async`](../../docs/core_catalog/bindings/document.lm2#L43743):**

  ```lm2
  document\hdf5\hdf5\H5Lcreate_soft_async(input_app_file input_app_func input_app_line input_link_target input_link_loc_id input_link_name input_lcpl_id input_lapl_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5L.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-386)

  Source: [H5L.c:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L376) · [H5Lpublic.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L366)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_07306dd8e533ae74).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lcreate_ud`](../../docs/core_catalog/bindings/document.lm2#L47601)

  H5Lcreate_ud() creates a link of user-defined type `link_type` named `link_name` at the location specified in `link_loc_id` with user-specified data `udata.`

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Lcreate_ud`](../../docs/core_catalog/bindings/document.lm2#L47601):**

  ```lm2
  document\hdf5\hdf5\H5Lcreate_ud(input_link_loc_id input_link_name input_link_type input_udata input_udata_size input_lcpl_id input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5L.c:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-712)

  Source: [H5L.c:690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L690) · [H5Lpublic.h:1173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1173)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9a0885579b89c095).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ldelete`](../../docs/core_catalog/bindings/document.lm2#L49303)

  H5Ldelete() removes the link specified by `name` from the location loc_id.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Ldelete`](../../docs/core_catalog/bindings/document.lm2#L49303):**

  ```lm2
  document\hdf5\hdf5\H5Ldelete(input_loc_id input_name input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5L.c:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-821)

  Source: [H5L.c:806](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L806) · [H5Lpublic.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L373)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_69ae61df8f3941d4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ldelete_async`](../../docs/core_catalog/bindings/document.lm2#L44492)

  ------------------------------------------------------------------------- Function: H5Ldelete_async

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Ldelete_async`](../../docs/core_catalog/bindings/document.lm2#L44492):**

  ```lm2
  document\hdf5\hdf5\H5Ldelete_async(input_app_file input_app_func input_app_line input_loc_id input_name input_lapl_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5L.c:845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-845)

  Source: [H5L.c:835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L835) · [H5Lpublic.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L416)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_99a79fc249956b7f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ldelete_by_idx`](../../docs/core_catalog/bindings/document.lm2#L47835)

  H5Ldelete_by_idx() removes the \Emph{n}-th link in a group according to the specified order, `order`, in the specified index, index.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Ldelete_by_idx`](../../docs/core_catalog/bindings/document.lm2#L47835):**

  ```lm2
  document\hdf5\hdf5\H5Ldelete_by_idx(input_loc_id input_group_name input_idx_type input_order input_n input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5L.c:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-940)

  Source: [H5L.c:923](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L923) · [H5Lpublic.h:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L421)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_253bec5f064a7e8a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ldelete_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L43892)

  ------------------------------------------------------------------------- Function: H5Ldelete_by_idx_async

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Ldelete_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L43892):**

  ```lm2
  document\hdf5\hdf5\H5Ldelete_by_idx_async(input_app_file input_app_func input_app_line input_loc_id input_group_name input_idx_type input_order input_n input_lapl_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5L.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-965)

  Source: [H5L.c:955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L955) · [H5Lpublic.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L455)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7e1bcd82fcdcad57).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lexists`](../../docs/core_catalog/bindings/document.lm2#L49321)

  H5Lexists() allows an application to determine whether the link \p name exists in the location specified by `loc_id.` The link may be of any type; only the presence of a link with that name is checked.

  **Result:** \herr_t

  Success:    true/false/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Lexists`](../../docs/core_catalog/bindings/document.lm2#L49321):**

  ```lm2
  document\hdf5\hdf5\H5Lexists(input_loc_id input_name input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5L.c:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-1173)

  Source: [H5L.c:1163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1163) · [H5Lpublic.h:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L574)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1c2b9b326d383d50).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lexists_async`](../../docs/core_catalog/bindings/document.lm2#L44717)

  -------------------------------------------------------------------------- Function: H5Lexists_async

  **Result:** Success:    true/false/FAIL

  --------------------------------------------------------------------------

  **Call shape [`H5Lexists_async`](../../docs/core_catalog/bindings/document.lm2#L44717):**

  ```lm2
  document\hdf5\hdf5\H5Lexists_async(input_app_file input_app_func input_app_line input_loc_id input_name input_exists input_lapl_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5L.c:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-1201)

  Source: [H5L.c:1192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1192) · [H5Lpublic.h:666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L666)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ce345af8508bb865).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lget_info1`](../../docs/core_catalog/bindings/document.lm2#L50117)

  H5Lget_info1() returns information about the specified link through the `linfo` argument.

  **Result:** \herr_t

  **Call shape [`H5Lget_info1`](../../docs/core_catalog/bindings/document.lm2#L50117):**

  ```lm2
  document\hdf5\hdf5\H5Lget_info1(input_loc_id input_name input_linfo input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Ldeprec.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ldeprec.c&lang=en#line-304)

  Source: [H5Lpublic.h:1476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1476) · [H5Lpublic.h:1553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1553)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_64fc051e3205664f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lget_info2`](../../docs/core_catalog/bindings/document.lm2#L50136)

  H5Lget_info2() returns information about the specified link through the `linfo` argument.

  **Result:** \herr_t

  **Call shape [`H5Lget_info2`](../../docs/core_catalog/bindings/document.lm2#L50136):**

  ```lm2
  document\hdf5\hdf5\H5Lget_info2(input_loc_id input_name input_linfo input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5L.c:1242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-1242)

  Source: [H5Lpublic.h:671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L671) · [H5Lpublic.h:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L739)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d3e2bb04fe89a573).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lget_info_by_idx1`](../../docs/core_catalog/bindings/document.lm2#L47959)

  H5Lget_info_by_idx1() returns the metadata for a link in a group according to a specified field or index and a specified order.

  **Result:** \herr_t

  **Call shape [`H5Lget_info_by_idx1`](../../docs/core_catalog/bindings/document.lm2#L47959):**

  ```lm2
  document\hdf5\hdf5\H5Lget_info_by_idx1(input_loc_id input_group_name input_idx_type input_order input_n input_linfo input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Ldeprec.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ldeprec.c&lang=en#line-388)

  Source: [H5Lpublic.h:1554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1554) · [H5Lpublic.h:1612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1612)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2e123d6e081e81cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lget_info_by_idx2`](../../docs/core_catalog/bindings/document.lm2#L47985)

  H5Lget_info_by_idx2() returns the metadata for a link in a group according to a specified field or index and a specified order. The link for which information is to be returned is specified by \p idx_type, `order`, and `n` as follows:

  **Result:** \herr_t

  **Call shape [`H5Lget_info_by_idx2`](../../docs/core_catalog/bindings/document.lm2#L47985):**

  ```lm2
  document\hdf5\hdf5\H5Lget_info_by_idx2(input_loc_id input_group_name input_idx_type input_order input_n input_linfo input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5L.c:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-1294)

  Source: [H5Lpublic.h:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L740) · [H5Lpublic.h:791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L791)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8c748d0faaa290de).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lget_name_by_idx`](../../docs/core_catalog/bindings/document.lm2#L48146)

  H5Lget_name_by_idx() retrieves the name of the \Emph{n}-th link in a group, according to the specified order, `order`, within a specified field or index, `idx_type.`

  **Result:** Returns the size of the link name if successful; otherwise returns a
  negative value.

  **Call shape [`H5Lget_name_by_idx`](../../docs/core_catalog/bindings/document.lm2#L48146):**

  ```lm2
  document\hdf5\hdf5\H5Lget_name_by_idx(input_loc_id input_group_name input_idx_type input_order input_n input_name input_size input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5L.c:1480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-1480)

  Source: [H5Lpublic.h:793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L793) · [H5Lpublic.h:841](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L841)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9ce6a36ad0305f85).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lget_val`](../../docs/core_catalog/bindings/document.lm2#L50267)

  H5Lget_val() returns the value of link `name.` For symbolic links, this is the path to which the link points, including the null terminator. For external and user-defined links, it is the link buffer.

  **Result:** \herr_t

  **Call shape [`H5Lget_val`](../../docs/core_catalog/bindings/document.lm2#L50267):**

  ```lm2
  document\hdf5\hdf5\H5Lget_val(input_loc_id input_name input_buf input_size input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5L.c:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-1014)

  Source: [H5Lpublic.h:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L462) · [H5Lpublic.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L515)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_10a142a85c9fcb6b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lget_val_by_idx`](../../docs/core_catalog/bindings/document.lm2#L48119)

  H5Lget_val_by_idx() retrieves the value of the \Emph{n}-th link in a group, according to the specified order, `order`, within an index, `index.`

  **Result:** \herr_t

  **Call shape [`H5Lget_val_by_idx`](../../docs/core_catalog/bindings/document.lm2#L48119):**

  ```lm2
  document\hdf5\hdf5\H5Lget_val_by_idx(input_loc_id input_group_name input_idx_type input_order input_n input_buf input_size input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5L.c:1071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-1071)

  Source: [H5Lpublic.h:516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L516) · [H5Lpublic.h:571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L571)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9bf18b32bad06ab3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lis_registered`](../../docs/core_catalog/bindings/document.lm2#L40379)

  H5Lis_registered() tests whether a user-defined link class is currently registered, either by the HDF5 library or by the user through the use of H5Lregister().

  **Result:** \htri_t

  true if the link class has been registered
  false if it is unregistered
  FAIL on error (if the class is not a valid UD class ID)

  -------------------------------------------------------------------------

  **Call shape [`H5Lis_registered`](../../docs/core_catalog/bindings/document.lm2#L40379):**

  ```lm2
  document\hdf5\hdf5\H5Lis_registered(input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5L.c:1443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-1443)

  Source: [H5L.c:1430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1430) · [H5Lpublic.h:1220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1220)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_db7806935c35e4b2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Literate1`](../../docs/core_catalog/bindings/document.lm2#L47104)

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

  **Call shape [`H5Literate1`](../../docs/core_catalog/bindings/document.lm2#L47104):**

  ```lm2
  document\hdf5\hdf5\H5Literate1(input_grp_id input_idx_type input_order input_idx input_op input_op_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Ldeprec.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ldeprec.c&lang=en#line-140)

  Source: [H5Ldeprec.c:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ldeprec.c#L119) · [H5Lpublic.h:1615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1615)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5399d02eef560e70).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Literate2`](../../docs/core_catalog/bindings/document.lm2#L47133)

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

  **Call shape [`H5Literate2`](../../docs/core_catalog/bindings/document.lm2#L47133):**

  ```lm2
  document\hdf5\hdf5\H5Literate2(input_grp_id input_idx_type input_order input_idx input_op input_op_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5L.c:1614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-1614)

  Source: [H5L.c:1595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1595) · [H5Lpublic.h:844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L844)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b01970fa83e27a47).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Literate_async`](../../docs/core_catalog/bindings/document.lm2#L43857)

  ------------------------------------------------------------------------- Function: H5Literate_async

  **Result:** Success:    The return value of the first operator that
  returns non-zero, or zero if all members were
  processed with no operator returning non-zero.

  Failure:    Negative if something goes wrong within the
  library, or the negative value returned by one
  of the operators.

  -------------------------------------------------------------------------

  **Call shape [`H5Literate_async`](../../docs/core_catalog/bindings/document.lm2#L43857):**

  ```lm2
  document\hdf5\hdf5\H5Literate_async(input_app_file input_app_func input_app_line input_group_id input_idx_type input_order input_idx_p input_op input_op_data input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5L.c:1646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-1646)

  Source: [H5L.c:1629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1629) · [H5Lpublic.h:926](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L926)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_511a62db952c38f4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Literate_by_name1`](../../docs/core_catalog/bindings/document.lm2#L48270)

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

  **Call shape [`H5Literate_by_name1`](../../docs/core_catalog/bindings/document.lm2#L48270):**

  ```lm2
  document\hdf5\hdf5\H5Literate_by_name1(input_loc_id input_group_name input_idx_type input_order input_idx input_op input_op_data input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Ldeprec.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ldeprec.c&lang=en#line-223)

  Source: [H5Ldeprec.c:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ldeprec.c#L202) · [H5Lpublic.h:1689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1689)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_24e159476e92df86).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Literate_by_name2`](../../docs/core_catalog/bindings/document.lm2#L48207)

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

  **Call shape [`H5Literate_by_name2`](../../docs/core_catalog/bindings/document.lm2#L48207):**

  ```lm2
  document\hdf5\hdf5\H5Literate_by_name2(input_loc_id input_group_name input_idx_type input_order input_idx input_op input_op_data input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5L.c:1698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-1698)

  Source: [H5L.c:1678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1678) · [H5Lpublic.h:933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L933)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_68877df5c3ebe8aa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lmove`](../../docs/core_catalog/bindings/document.lm2#L49537)

  H5Lmove() moves a link within an HDF5 file. The original link, src_name, is removed from `src_loc` and the new link, dst_name, is inserted at dst_loc. This change is accomplished as an atomic operation.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Lmove`](../../docs/core_catalog/bindings/document.lm2#L49537):**

  ```lm2
  document\hdf5\hdf5\H5Lmove(input_src_loc input_src_name input_dst_loc input_dst_name input_lcpl_id input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5L.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-90)

  Source: [H5L.c:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L75) · [H5Lpublic.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L111)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_623d52c2e35f12c8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lregister`](../../docs/core_catalog/bindings/document.lm2#L58991)

  H5Lregister() registers a class of user-defined links, or changes the behavior of an existing class.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Upstream example:**

  ```c
           H5L_TYPE_COMPLEX_A = 73
  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`H5Lregister`](../../docs/core_catalog/bindings/document.lm2#L58991):**

  ```lm2
  document\hdf5\hdf5\H5Lregister(input_cls)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5L.c:1359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-1359)

  Source: [H5L.c:1342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1342) · [H5Ldevelop.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ldevelop.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_84071a3991ca5ddb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lunpack_elink_val`](../../docs/core_catalog/bindings/document.lm2#L45819)

  H5Lunpack_elink_val() decodes the external link information returned by H5Lget_val() in the `ext_linkval` buffer.

  **Result:** \herr_t

  Non-negative on success/ Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Lunpack_elink_val`](../../docs/core_catalog/bindings/document.lm2#L45819):**

  ```lm2
  document\hdf5\hdf5\H5Lunpack_elink_val(input_ext_linkval input_link_size input_flags input_filename input_obj_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5L.c:1930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-1930)

  Source: [H5L.c:1909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1909) · [H5Lpublic.h:1242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1242)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_944358771bd84cf9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lunregister`](../../docs/core_catalog/bindings/document.lm2#L40366)

  H5Lunregister() unregisters a class of user-defined links, preventing them from being traversed, queried, moved, etc.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Lunregister`](../../docs/core_catalog/bindings/document.lm2#L40366):**

  ```lm2
  document\hdf5\hdf5\H5Lunregister(input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5L.c:1412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-1412)

  Source: [H5L.c:1399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1399) · [H5Ldevelop.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ldevelop.h#L273)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ca89e88663c4c2fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lvisit1`](../../docs/core_catalog/bindings/document.lm2#L46937)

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

  **Call shape [`H5Lvisit1`](../../docs/core_catalog/bindings/document.lm2#L46937):**

  ```lm2
  document\hdf5\hdf5\H5Lvisit1(input_grp_id input_idx_type input_order input_op input_op_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Ldeprec.c:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ldeprec.c&lang=en#line-494)

  Source: [H5Ldeprec.c:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ldeprec.c#L466) · [H5Lpublic.h:1765](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1765)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_be13dfbe4d30ffb4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lvisit2`](../../docs/core_catalog/bindings/document.lm2#L46964)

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

  **Call shape [`H5Lvisit2`](../../docs/core_catalog/bindings/document.lm2#L46964):**

  ```lm2
  document\hdf5\hdf5\H5Lvisit2(input_grp_id input_idx_type input_order input_op input_op_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5L.c:1779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-1779)

  Source: [H5L.c:1753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1753) · [H5Lpublic.h:1002](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1002)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7cefee2c8796f81e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lvisit_by_name1`](../../docs/core_catalog/bindings/document.lm2#L47660)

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

  **Call shape [`H5Lvisit_by_name1`](../../docs/core_catalog/bindings/document.lm2#L47660):**

  ```lm2
  document\hdf5\hdf5\H5Lvisit_by_name1(input_loc_id input_group_name input_idx_type input_order input_op input_op_data input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Ldeprec.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ldeprec.c&lang=en#line-583)

  Source: [H5Ldeprec.c:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ldeprec.c#L555) · [H5Lpublic.h:1855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1855)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5126d8ade20a5436).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lvisit_by_name2`](../../docs/core_catalog/bindings/document.lm2#L47687)

  \op_data \lapl_id

  **Result:** \herr_t

  Success:    The return value of the first operator that
  returns non-zero, or zero if all members were
  processed with no operator returning non-zero.

  Failure:    Negative if something goes wrong within the
  library, or the negative value returned by one
  of the operators.

  -------------------------------------------------------------------------

  **Call shape [`H5Lvisit_by_name2`](../../docs/core_catalog/bindings/document.lm2#L47687):**

  ```lm2
  document\hdf5\hdf5\H5Lvisit_by_name2(input_loc_id input_group_name input_idx_type input_order input_op input_op_data input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5L.c:1853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=en#line-1853)

  Source: [H5L.c:1827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1827) · [H5Lpublic.h:1087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1087)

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

- [`document\hdf5\H5Oare_mdc_flushes_disabled`](../../docs/core_catalog/bindings/document.lm2#L54299)

  ------------------------------------------------------------------------- H5Oare_mdc_flushes_disabled() determines if an HDF5 object (dataset, group, committed datatype) has had flushes of metadata entries disabled.

  **Result:** `are_disabled` will be set to `1` if an object has had flushes disabled
  and `0` if it has not had flushes disabled.
  \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Oare_mdc_flushes_disabled`](../../docs/core_catalog/bindings/document.lm2#L54299):**

  ```lm2
  document\hdf5\hdf5\H5Oare_mdc_flushes_disabled(input_object_id input_are_disabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5O.c:2167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-2167)

  Source: [H5O.c:2152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L2152) · [H5Opublic.h:1540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1540)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_08462fdad1a7b0ec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oclose`](../../docs/core_catalog/bindings/document.lm2#L42400)

  ------------------------------------------------------------------------- Function: H5Oclose

  **Result:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Oclose`](../../docs/core_catalog/bindings/document.lm2#L42400):**

  ```lm2
  document\hdf5\hdf5\H5Oclose(input_object_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5O.c:1910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-1910)

  Source: [H5O.c:1895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L1895) · [H5Opublic.h:1360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1360)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fbfd165df4c4c5b8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oclose_async`](../../docs/core_catalog/bindings/document.lm2#L44971)

  ------------------------------------------------------------------------- Function: H5Oclose_async

  **Result:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Oclose_async`](../../docs/core_catalog/bindings/document.lm2#L44971):**

  ```lm2
  document\hdf5\hdf5\H5Oclose_async(input_app_file input_app_func input_app_line input_object_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5O.c:1937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-1937)

  Source: [H5O.c:1927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L1927) · [H5Opublic.h:1367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1367)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8fd2614a95850358).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ocopy`](../../docs/core_catalog/bindings/document.lm2#L49496)

  ------------------------------------------------------------------------- H5Ocopy() copies the group, dataset or committed datatype specified by `src_name` from the file or group specified by src_loc_id to the destination location `dst_loc_id.`

  **Result:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Ocopy`](../../docs/core_catalog/bindings/document.lm2#L49496):**

  ```lm2
  document\hdf5\hdf5\H5Ocopy(input_src_loc_id input_src_name input_dst_loc_id input_dst_name input_ocpypl_id input_lcpl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5O.c:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-527)

  Source: [H5O.c:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L452) · [H5Opublic.h:853](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L853)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ef43d33d729d0710).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ocopy_async`](../../docs/core_catalog/bindings/document.lm2#L44407)

  ------------------------------------------------------------------------- Function: H5Ocopy_async

  **Result:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Ocopy_async`](../../docs/core_catalog/bindings/document.lm2#L44407):**

  ```lm2
  document\hdf5\hdf5\H5Ocopy_async(input_app_file input_app_func input_app_line input_src_loc_id input_src_name input_dst_loc_id input_dst_name input_ocpypl_id input_lcpl_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5O.c:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-552)

  Source: [H5O.c:542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L542) · [H5Opublic.h:950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L950)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1232e2e5aeb30201).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Odecr_refcount`](../../docs/core_catalog/bindings/document.lm2#L42409)

  ------------------------------------------------------------------------- Function: H5Odecr_refcount

  **Result:** Success:	Non-negative
  Failure:	Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Odecr_refcount`](../../docs/core_catalog/bindings/document.lm2#L42409):**

  ```lm2
  document\hdf5\hdf5\H5Odecr_refcount(input_object_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5O.c:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-954)

  Source: [H5O.c:936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L936) · [H5Opublic.h:851](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L851)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_cac2dd5d7b073388).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Odisable_mdc_flushes`](../../docs/core_catalog/bindings/document.lm2#L42420)

  ------------------------------------------------------------------------- H5Odisable_mdc_flushes(), H5Oenable_mdc_flushes() and associated flush functions can be used to control the flushing of entries from a file's metadata cache.

  **Result:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Odisable_mdc_flushes`](../../docs/core_catalog/bindings/document.lm2#L42420):**

  ```lm2
  document\hdf5\hdf5\H5Odisable_mdc_flushes(input_object_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5O.c:2022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-2022)

  Source: [H5O.c:2010](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L2010) · [H5Opublic.h:1456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1456)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7c3bfe7818211158).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oenable_mdc_flushes`](../../docs/core_catalog/bindings/document.lm2#L42431)

  ------------------------------------------------------------------------- H5Oenable_mdc_flushes(), H5Odisable_mdc_flushes() and associated flush functions can be used to control the flushing of entries from a file's metadata cache.

  **Result:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Oenable_mdc_flushes`](../../docs/core_catalog/bindings/document.lm2#L42431):**

  ```lm2
  document\hdf5\hdf5\H5Oenable_mdc_flushes(input_object_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5O.c:2092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-2092)

  Source: [H5O.c:2080](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L2080) · [H5Opublic.h:1499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1499)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_edc88602ee9883b8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oexists_by_name`](../../docs/core_catalog/bindings/document.lm2#L49337)

  ------------------------------------------------------------------------- H5Oexists_by_name() allows an application to determine whether the link `name` in the group or file specified with `loc_id` resolves to an HDF5 object to open or if the link dangles. The link may be of any type, but hard links will always resolve to objects and do not need to be verified.

  **Result:** Returns a positive value if the object pointed to by
  the `loc_id` and `name` combination exists.
  Returns 0 if the object pointed to by
  the `loc_id` and `name` combination does not exist.
  Returns a negative value when the function fails.

  Success:    true/false
  Failure:    FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Oexists_by_name`](../../docs/core_catalog/bindings/document.lm2#L49337):**

  ```lm2
  document\hdf5\hdf5\H5Oexists_by_name(input_loc_id input_name input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5O.c:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-999)

  Source: [H5O.c:988](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L988) · [H5Opublic.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L379)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a3b340ab16c5b472).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oflush`](../../docs/core_catalog/bindings/document.lm2#L42377)

  ------------------------------------------------------------------------- Function: H5Oflush

  **Result:** Non-negative on success, negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Oflush`](../../docs/core_catalog/bindings/document.lm2#L42377):**

  ```lm2
  document\hdf5\hdf5\H5Oflush(input_obj_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5O.c:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-632)

  Source: [H5O.c:622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L622) · [H5Opublic.h:1407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1407)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_83f00433a10bca4a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oflush_async`](../../docs/core_catalog/bindings/document.lm2#L44949)

  ------------------------------------------------------------------------- Function: H5Oflush_async

  **Result:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Oflush_async`](../../docs/core_catalog/bindings/document.lm2#L44949):**

  ```lm2
  document\hdf5\hdf5\H5Oflush_async(input_app_file input_app_func input_app_line input_obj_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5O.c:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-656)

  Source: [H5O.c:646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L646) · [H5Opublic.h:1414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1414)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9a9d2d789b418c14).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_comment`](../../docs/core_catalog/bindings/document.lm2#L53521)

  ------------------------------------------------------------------------- H5Oget_comment() retrieves the comment for the specified object in the buffer `comment.`

  **Result:** Upon success, returns the number of characters in the
  comment, not including the `NULL` terminator, or zero (`0`) if
  the object has no comment. The value returned may be larger
  than `bufsize.` Otherwise returns a negative value.

  **Call shape [`H5Oget_comment`](../../docs/core_catalog/bindings/document.lm2#L53521):**

  ```lm2
  document\hdf5\hdf5\H5Oget_comment(input_obj_id input_comment input_bufsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5O.c:1574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-1574)

  Source: [H5Opublic.h:1043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1043) · [H5Opublic.h:1081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1081)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0815762e743e7333).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_comment_by_name`](../../docs/core_catalog/bindings/document.lm2#L50328)

  ------------------------------------------------------------------------- H5Oget_comment_by_name() retrieves the comment for an object in the buffer `comment.`

  **Result:** Upon success, returns the number of characters in the comment,
  not including the `NULL` terminator, or zero (`0`) if the object
  has no comment. The value returned may be larger than `bufsize.`
  Otherwise returns a negative value.

  **Call shape [`H5Oget_comment_by_name`](../../docs/core_catalog/bindings/document.lm2#L50328):**

  ```lm2
  document\hdf5\hdf5\H5Oget_comment_by_name(input_loc_id input_name input_comment input_bufsize input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5O.c:1627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-1627)

  Source: [H5Opublic.h:1083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1083) · [H5Opublic.h:1133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1133)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_12861e848a603282).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_info1`](../../docs/core_catalog/bindings/document.lm2#L53084)

  ------------------------------------------------------------------------- H5Oget_info1() specifies an object by its identifier, `loc_id` , and retrieves the metadata describing that object in `oinfo.`

  **Result:** \herr_t

  **Call shape [`H5Oget_info1`](../../docs/core_catalog/bindings/document.lm2#L53084):**

  ```lm2
  document\hdf5\hdf5\H5Oget_info1(input_loc_id input_oinfo)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Odeprec.c:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=en#line-418)

  Source: [H5Opublic.h:1825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1825) · [H5Opublic.h:1869](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1869)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c9a13f51b0d192b4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_info2`](../../docs/core_catalog/bindings/document.lm2#L53103)

  ------------------------------------------------------------------------- H5Oget_info2() specifies an object by its identifier, `loc_id` , and retrieves the metadata describing that object in `oinfo` , an H5O_info1_t `struct.` This `struct` type is described in H5Oget_info1().

  **Result:** \herr_t

  **Call shape [`H5Oget_info2`](../../docs/core_catalog/bindings/document.lm2#L53103):**

  ```lm2
  document\hdf5\hdf5\H5Oget_info2(input_loc_id input_oinfo input_fields)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Odeprec.c:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=en#line-595)

  Source: [H5Opublic.h:1955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1955) · [H5Opublic.h:1995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1995)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b5988cd436d6e301).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_info3`](../../docs/core_catalog/bindings/document.lm2#L53121)

  ------------------------------------------------------------------------- H5Oget_info3() specifies an object by its identifier, `loc_id` , and retrieves the metadata describing that object in `oinfo.`

  **Result:** \herr_t

  **Call shape [`H5Oget_info3`](../../docs/core_catalog/bindings/document.lm2#L53121):**

  ```lm2
  document\hdf5\hdf5\H5Oget_info3(input_loc_id input_oinfo input_fields)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5O.c:1056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-1056)

  Source: [H5Opublic.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L472) · [H5Opublic.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L513)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3d94c463d9bbb77c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_info_by_idx1`](../../docs/core_catalog/bindings/document.lm2#L48010)

  -------------------------------------------------------------------------

  **Result:** \herr_t

  **Call shape [`H5Oget_info_by_idx1`](../../docs/core_catalog/bindings/document.lm2#L48010):**

  ```lm2
  document\hdf5\hdf5\H5Oget_info_by_idx1(input_loc_id input_group_name input_idx_type input_order input_n input_oinfo input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Odeprec.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=en#line-529)

  Source: [H5Opublic.h:1910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1910) · [H5Opublic.h:1952](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1952)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9b6e86efbae1a570).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_info_by_idx2`](../../docs/core_catalog/bindings/document.lm2#L48037)

  -------------------------------------------------------------------------

  **Result:** \herr_t

  **Call shape [`H5Oget_info_by_idx2`](../../docs/core_catalog/bindings/document.lm2#L48037):**

  ```lm2
  document\hdf5\hdf5\H5Oget_info_by_idx2(input_loc_id input_group_name input_idx_type input_order input_n input_oinfo input_fields input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Odeprec.c:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=en#line-710)

  Source: [H5Opublic.h:2037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L2037) · [H5Opublic.h:2083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L2083)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_125c821ecda578eb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_info_by_idx3`](../../docs/core_catalog/bindings/document.lm2#L48064)

  -------------------------------------------------------------------------

  **Result:** \herr_t

  **Call shape [`H5Oget_info_by_idx3`](../../docs/core_catalog/bindings/document.lm2#L48064):**

  ```lm2
  document\hdf5\hdf5\H5Oget_info_by_idx3(input_loc_id input_group_name input_idx_type input_order input_n input_oinfo input_fields input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5O.c:1218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-1218)

  Source: [H5Opublic.h:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L566) · [H5Opublic.h:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L609)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_cf8a053a0b36357c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_info_by_name1`](../../docs/core_catalog/bindings/document.lm2#L50157)

  ------------------------------------------------------------------------- H5Oget_info_by_name1() specifies an object's location and name, `loc_id` and `name`, respectively, and retrieves the metadata describing that object in `oinfo`, an H5O_info1_t `struct.`

  **Result:** \herr_t

  **Call shape [`H5Oget_info_by_name1`](../../docs/core_catalog/bindings/document.lm2#L50157):**

  ```lm2
  document\hdf5\hdf5\H5Oget_info_by_name1(input_loc_id input_name input_oinfo input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Odeprec.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=en#line-468)

  Source: [H5Opublic.h:1871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1871) · [H5Opublic.h:1908](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1908)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1847d993ceb21a99).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_info_by_name2`](../../docs/core_catalog/bindings/document.lm2#L50180)

  ------------------------------------------------------------------------- H5Oget_info_by_name2() specifies an object's location and name, `loc_id` and name, respectively, and retrieves the metadata describing that object in `oinfo`, an H5O_info1_t `struct.`

  **Result:** \herr_t

  **Call shape [`H5Oget_info_by_name2`](../../docs/core_catalog/bindings/document.lm2#L50180):**

  ```lm2
  document\hdf5\hdf5\H5Oget_info_by_name2(input_loc_id input_name input_oinfo input_fields input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Odeprec.c:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=en#line-646)

  Source: [H5Opublic.h:1997](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1997) · [H5Opublic.h:2034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L2034)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fe8e5af23855db88).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_info_by_name3`](../../docs/core_catalog/bindings/document.lm2#L50203)

  ------------------------------------------------------------------------- H5Oget_info_by_name3() specifies an object's location and name, loc_id and `name`, respectively, and retrieves the metadata describing that object in `oinfo`, an H5O_info2_t struct.

  **Result:** \herr_t

  **Call shape [`H5Oget_info_by_name3`](../../docs/core_catalog/bindings/document.lm2#L50203):**

  ```lm2
  document\hdf5\hdf5\H5Oget_info_by_name3(input_loc_id input_name input_oinfo input_fields input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5O.c:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-1150)

  Source: [H5Opublic.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L515) · [H5Opublic.h:550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L550)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f52c6e782c20e662).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_info_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L44691)

  **Call shape [`H5Oget_info_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L44691):**

  ```lm2
  document\hdf5\hdf5\H5Oget_info_by_name_async(input_app_file input_app_func input_app_line input_loc_id input_name input_oinfo input_fields input_lapl_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5O.c:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-1175)

  Source: [H5Opublic.h:558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L558) · [H5Opublic.h:1676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1676)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bacc3378e0e24800).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_native_info`](../../docs/core_catalog/bindings/document.lm2#L53156)

  ------------------------------------------------------------------------- H5Oget_native_info() retrieves the native file format information for an object specified by `loc_id.`

  **Result:** \herr_t

  **Call shape [`H5Oget_native_info`](../../docs/core_catalog/bindings/document.lm2#L53156):**

  ```lm2
  document\hdf5\hdf5\H5Oget_native_info(input_loc_id input_oinfo input_fields)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5O.c:1281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-1281)

  Source: [H5Opublic.h:613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L613) · [H5Opublic.h:641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L641)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_457fc4ac49df69fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_native_info_by_idx`](../../docs/core_catalog/bindings/document.lm2#L48091)

  -------------------------------------------------------------------------

  **Result:** \herr_t

  **Call shape [`H5Oget_native_info_by_idx`](../../docs/core_catalog/bindings/document.lm2#L48091):**

  ```lm2
  document\hdf5\hdf5\H5Oget_native_info_by_idx(input_loc_id input_group_name input_idx_type input_order input_n input_oinfo input_fields input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5O.c:1394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-1394)

  Source: [H5Opublic.h:676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L676) · [H5Opublic.h:710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L710)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a52864e69c845ef2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_native_info_by_name`](../../docs/core_catalog/bindings/document.lm2#L50225)

  ------------------------------------------------------------------------- H5Oget_native_info_by_name() retrieves the native file format information for an object specified by `loc_id` and the name \p name.

  **Result:** \herr_t

  **Call shape [`H5Oget_native_info_by_name`](../../docs/core_catalog/bindings/document.lm2#L50225):**

  ```lm2
  document\hdf5\hdf5\H5Oget_native_info_by_name(input_loc_id input_name input_oinfo input_fields input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5O.c:1331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-1331)

  Source: [H5Opublic.h:643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L643) · [H5Opublic.h:673](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L673)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e25029acc1a6d278).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oincr_refcount`](../../docs/core_catalog/bindings/document.lm2#L42440)

  ------------------------------------------------------------------------- Function: H5Oincr_refcount

  **Result:** Success:	Non-negative
  Failure:	Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Oincr_refcount`](../../docs/core_catalog/bindings/document.lm2#L42440):**

  ```lm2
  document\hdf5\hdf5\H5Oincr_refcount(input_object_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5O.c:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-902)

  Source: [H5O.c:884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L884) · [H5Opublic.h:816](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L816)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5b1ce120d7ea4f8e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Olink`](../../docs/core_catalog/bindings/document.lm2#L51010)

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

  Example included in the pinned source documentation; not executed here.

  **Call shape [`H5Olink`](../../docs/core_catalog/bindings/document.lm2#L51010):**

  ```lm2
  document\hdf5\hdf5\H5Olink(input_obj_id input_new_loc_id input_new_name input_lcpl_id input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5O.c:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-805)

  Source: [H5O.c:786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L786) · [H5Opublic.h:714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L714)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_89b3bdb19e326fab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oopen`](../../docs/core_catalog/bindings/document.lm2#L49286)

  ------------------------------------------------------------------------- H5Oopen() opens a group, dataset, or committed (named) datatype specified by a location, `loc_id`, and a path name, `name`, in an HDF5 file.

  **Result:** \hid_ti{object}

  Success:    An open object identifier

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Oopen`](../../docs/core_catalog/bindings/document.lm2#L49286):**

  ```lm2
  document\hdf5\hdf5\H5Oopen(input_loc_id input_name input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5O.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-150)

  Source: [H5O.c:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L129) · [H5Opublic.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L234)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b49676ff35e602c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oopen_async`](../../docs/core_catalog/bindings/document.lm2#L44520)

  ------------------------------------------------------------------------- Function: H5Oopen_async

  **Result:** Success:    An open object identifier
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Oopen_async`](../../docs/core_catalog/bindings/document.lm2#L44520):**

  ```lm2
  document\hdf5\hdf5\H5Oopen_async(input_app_file input_app_func input_app_line input_loc_id input_name input_lapl_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5O.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-175)

  Source: [H5O.c:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L164) · [H5Opublic.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L283)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4476a9829db0f5c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oopen_by_addr`](../../docs/core_catalog/bindings/document.lm2#L50884)

  ------------------------------------------------------------------------- H5Oopen_by_addr() opens a group, dataset, or committed (named) datatype using its address within an HDF5 file, `addr.` The resulting opened object is identical to an object opened with H5Oopen() and should be closed with H5Oclose() or an object-type-specific closing function (such as H5Gclose()) when no longer needed.

  **Result:** \hid_ti{object}

  Success:	An open object identifier
  Failure:	H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Oopen_by_addr`](../../docs/core_catalog/bindings/document.lm2#L50884):**

  ```lm2
  document\hdf5\hdf5\H5Oopen_by_addr(input_loc_id input_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Odeprec.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=en#line-349)

  Source: [H5Odeprec.c:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Odeprec.c#L316) · [H5Opublic.h:1774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1774)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3b1bf348a5dee933).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oopen_by_idx`](../../docs/core_catalog/bindings/document.lm2#L47811)

  -------------------------------------------------------------------------

  **Result:** \hid_ti{object}

  Success:	An open object identifier
  Failure:	H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Oopen_by_idx`](../../docs/core_catalog/bindings/document.lm2#L47811):**

  ```lm2
  document\hdf5\hdf5\H5Oopen_by_idx(input_loc_id input_group_name input_idx_type input_order input_n input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5O.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-273)

  Source: [H5O.c:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L252) · [H5Opublic.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L308)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_af2b16373e91b905).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oopen_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L43926)

  ------------------------------------------------------------------------- Function: H5Oopen_by_idx_async

  **Result:** Success:    An open object identifier
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Oopen_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L43926):**

  ```lm2
  document\hdf5\hdf5\H5Oopen_by_idx_async(input_app_file input_app_func input_app_line input_loc_id input_group_name input_idx_type input_order input_n input_lapl_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5O.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-300)

  Source: [H5O.c:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L289) · [H5Opublic.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L371)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_91617250828870a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oopen_by_token`](../../docs/core_catalog/bindings/document.lm2#L46351)

  ------------------------------------------------------------------------- H5Oopen_by_token() opens an object specified by the object identifier, `loc_id` and object token, `token.`

  **Result:** \hid_ti{object}

  Success:    An open object identifier
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Oopen_by_token`](../../docs/core_catalog/bindings/document.lm2#L46351):**

  ```lm2
  document\hdf5\hdf5\H5Oopen_by_token(input_loc_id input_token)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5O.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-346)

  Source: [H5O.c:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L335) · [H5Opublic.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L289)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_88d47aa921d34aee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Orefresh`](../../docs/core_catalog/bindings/document.lm2#L42453)

  ------------------------------------------------------------------------- Function: H5Orefresh

  **Result:** Non-negative on success, negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Orefresh`](../../docs/core_catalog/bindings/document.lm2#L42453):**

  ```lm2
  document\hdf5\hdf5\H5Orefresh(input_oid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5O.c:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-733)

  Source: [H5O.c:723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L723) · [H5Opublic.h:1443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1443)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8c7dfc68ec594289).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Orefresh_async`](../../docs/core_catalog/bindings/document.lm2#L44994)

  ------------------------------------------------------------------------- Function: H5Orefresh_async

  **Result:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Orefresh_async`](../../docs/core_catalog/bindings/document.lm2#L44994):**

  ```lm2
  document\hdf5\hdf5\H5Orefresh_async(input_app_file input_app_func input_app_line input_oid input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5O.c:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-757)

  Source: [H5O.c:747](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L747) · [H5Opublic.h:1450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1450)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_801f3410be3e948d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oset_comment`](../../docs/core_catalog/bindings/document.lm2#L47435)

  ------------------------------------------------------------------------- H5Oset_comment() sets the comment for the specified object to the contents of `comment.` Any previously existing comment is overwritten.

  **Result:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Oset_comment`](../../docs/core_catalog/bindings/document.lm2#L47435):**

  ```lm2
  document\hdf5\hdf5\H5Oset_comment(input_obj_id input_comment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5O.c:1465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-1465)

  Source: [H5O.c:1450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L1450) · [H5Opublic.h:958](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L958)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1aa524728fdec25b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oset_comment_by_name`](../../docs/core_catalog/bindings/document.lm2#L48733)

  ------------------------------------------------------------------------- H5Oset_comment_by_name() sets the comment for the specified object to the contents of `comment.` Any previously existing comment is overwritten.

  **Result:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Oset_comment_by_name`](../../docs/core_catalog/bindings/document.lm2#L48733):**

  ```lm2
  document\hdf5\hdf5\H5Oset_comment_by_name(input_loc_id input_name input_comment input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5O.c:1517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-1517)

  Source: [H5O.c:1502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L1502) · [H5Opublic.h:994](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L994)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b9c318b6b1739e58).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Otoken_cmp`](../../docs/core_catalog/bindings/document.lm2#L53679)

  ------------------------------------------------------------------------- H5Otoken_cmp() compares two VOL connector object tokens, `token1` and `token2` for the file or group identifier specified by `loc_id.` Both object tokens must be from the same VOL connector class.

  **Result:** \herr_t

  Success:    Non-negative, with *cmp_value set to positive if
  token1 is greater than token2, negative if token2
  is greater than token1 and zero if token1 and
  token2 are equal.
  Failure:    Negative

  ---------------------------------------------------------------------------

  **Call shape [`H5Otoken_cmp`](../../docs/core_catalog/bindings/document.lm2#L53679):**

  ```lm2
  document\hdf5\hdf5\H5Otoken_cmp(input_loc_id input_token1 input_token2 input_cmp_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5O.c:2224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-2224)

  Source: [H5O.c:2208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L2208) · [H5Opublic.h:1575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1575)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_aafac30717fbe8f2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Otoken_from_str`](../../docs/core_catalog/bindings/document.lm2#L50245)

  ------------------------------------------------------------------------- H5Otoken_from_str() deserializes a string, `token_str`, into a connector object token, `token`, for the object specified by the location identifier, `loc_id.`

  **Result:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  ---------------------------------------------------------------------------

  **Call shape [`H5Otoken_from_str`](../../docs/core_catalog/bindings/document.lm2#L50245):**

  ```lm2
  document\hdf5\hdf5\H5Otoken_from_str(input_loc_id input_token_str input_token)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5O.c:2295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-2295)

  Source: [H5O.c:2284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L2284) · [H5Opublic.h:1648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1648)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_84f0eb3c5c55c54d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Otoken_to_str`](../../docs/core_catalog/bindings/document.lm2#L53699)

  ------------------------------------------------------------------------- H5Otoken_to_str() serializes a connector's object token specified by token and the location identifier for the object, `loc_id`, into a string, `token_str.`

  **Result:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  ---------------------------------------------------------------------------

  **Call shape [`H5Otoken_to_str`](../../docs/core_catalog/bindings/document.lm2#L53699):**

  ```lm2
  document\hdf5\hdf5\H5Otoken_to_str(input_loc_id input_token input_token_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5O.c:2256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-2256)

  Source: [H5O.c:2245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L2245) · [H5Opublic.h:1627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1627)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d988d4ee553955de).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ovisit1`](../../docs/core_catalog/bindings/document.lm2#L46991)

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

  **Call shape [`H5Ovisit1`](../../docs/core_catalog/bindings/document.lm2#L46991):**

  ```lm2
  document\hdf5\hdf5\H5Ovisit1(input_obj_id input_idx_type input_order input_op input_op_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Odeprec.c:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=en#line-794)

  Source: [H5Odeprec.c:764](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Odeprec.c#L764) · [H5Opublic.h:2087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L2087)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_22f8ea0d7cf02773).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ovisit2`](../../docs/core_catalog/bindings/document.lm2#L47020)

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

  **Call shape [`H5Ovisit2`](../../docs/core_catalog/bindings/document.lm2#L47020):**

  ```lm2
  document\hdf5\hdf5\H5Ovisit2(input_obj_id input_idx_type input_order input_op input_op_data input_fields)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Odeprec.c:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=en#line-986)

  Source: [H5Odeprec.c:953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Odeprec.c#L953) · [H5Opublic.h:2282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L2282)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_43aa59222ebe92b2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ovisit3`](../../docs/core_catalog/bindings/document.lm2#L47049)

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

  **Call shape [`H5Ovisit3`](../../docs/core_catalog/bindings/document.lm2#L47049):**

  ```lm2
  document\hdf5\hdf5\H5Ovisit3(input_obj_id input_idx_type input_order input_op input_op_data input_fields)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5O.c:1709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-1709)

  Source: [H5O.c:1676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L1676) · [H5Opublic.h:1136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1136)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_655d5d3ed8e9ee48).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ovisit_by_name1`](../../docs/core_catalog/bindings/document.lm2#L47719)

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

  **Call shape [`H5Ovisit_by_name1`](../../docs/core_catalog/bindings/document.lm2#L47719):**

  ```lm2
  document\hdf5\hdf5\H5Ovisit_by_name1(input_loc_id input_obj_name input_idx_type input_order input_op input_op_data input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Odeprec.c:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=en#line-883)

  Source: [H5Odeprec.c:853](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Odeprec.c#L853) · [H5Opublic.h:2172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L2172)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1913ce2a42f0d512).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ovisit_by_name2`](../../docs/core_catalog/bindings/document.lm2#L47753)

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

  **Call shape [`H5Ovisit_by_name2`](../../docs/core_catalog/bindings/document.lm2#L47753):**

  ```lm2
  document\hdf5\hdf5\H5Ovisit_by_name2(input_loc_id input_obj_name input_idx_type input_order input_op input_op_data input_fields input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Odeprec.c:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=en#line-1080)

  Source: [H5Odeprec.c:1047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Odeprec.c#L1047) · [H5Opublic.h:2370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L2370)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7506c65d8b7907f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ovisit_by_name3`](../../docs/core_catalog/bindings/document.lm2#L47787)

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

  **Call shape [`H5Ovisit_by_name3`](../../docs/core_catalog/bindings/document.lm2#L47787):**

  ```lm2
  document\hdf5\hdf5\H5Ovisit_by_name3(input_loc_id input_obj_name input_idx_type input_order input_op input_op_data input_fields input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5O.c:1788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=en#line-1788)

  Source: [H5O.c:1755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L1755) · [H5Opublic.h:1230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1230)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b9a9549fa5cba494).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5open`](../../docs/core_catalog/bindings/document.lm2#L58822)

  ------------------------------------------------------------------------- Function: H5open

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5open`](../../docs/core_catalog/bindings/document.lm2#L58822):**

  ```lm2
  document\hdf5\hdf5\H5open()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [H5.c:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=en#line-1060)

  Source: [H5.c:1047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5.c#L1047) · [H5public.h:521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L521)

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

- [`document\hdf5\H5LTfind_attribute`](../../docs/core_catalog/bindings/document.lm2#L47372)

  ------------------------------------------------------------------------- H5LTfind_attribute() determines whether an attribute named name exists attached to the object specified by `loc_id.`

  **Result:** \htri_t

  An htri_t value cast to herr_t
  Exists:         Positive
  Does not exist: 0
  Error:          Negative
  -------------------------------------------------------------------------

  **Call shape [`H5LTfind_attribute`](../../docs/core_catalog/bindings/document.lm2#L47372):**

  ```lm2
  document\hdf5\hdf5\H5LTfind_attribute(input_loc_id input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:1719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1719)

  Source: [H5LT.c:1701](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1701) · [H5LTpublic.h:1477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1477)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_49844accc28ae356).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute`](../../docs/core_catalog/bindings/document.lm2#L48841)

  ------------------------------------------------------------------------- H5LTget_attribute() reads an attribute named attr_name with the memory type `mem_type_id.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments: Private function

  -------------------------------------------------------------------------

  **Call shape [`H5LTget_attribute`](../../docs/core_catalog/bindings/document.lm2#L48841):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute(input_loc_id input_obj_name input_attr_name input_mem_type_id input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:3213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-3213)

  Source: [H5LT.c:3200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L3200) · [H5LTpublic.h:1002](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1002)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a9db66a5540eb44b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_char`](../../docs/core_catalog/bindings/document.lm2#L48909)

  ------------------------------------------------------------------------- H5LTget_attribute_char() reads an attribute named attr_name that is attached to the object specified by the name `obj_name.` The datatype of the attribute is #H5T_NATIVE_CHAR.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTget_attribute_char`](../../docs/core_catalog/bindings/document.lm2#L48909):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_char(input_loc_id input_obj_name input_attr_name input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:2958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-2958)

  Source: [H5LT.c:2946](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L2946) · [H5LTpublic.h:1054](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1054)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2d301b7ee27059bd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_double`](../../docs/core_catalog/bindings/document.lm2#L48943)

  ------------------------------------------------------------------------- H5LTget_attribute_double() reads an attribute named attr_name that is attached to the object specified by the name `obj_name.` The HDF5 datatype of the attribute is #H5T_NATIVE_DOUBLE.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTget_attribute_double`](../../docs/core_catalog/bindings/document.lm2#L48943):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_double(input_loc_id input_obj_name input_attr_name input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:3191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-3191)

  Source: [H5LT.c:3178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L3178) · [H5LTpublic.h:1312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1312)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_00c8ba705d509402).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_float`](../../docs/core_catalog/bindings/document.lm2#L48964)

  ------------------------------------------------------------------------- H5LTget_attribute_float() reads an attribute named attr_name that is attached to the object specified by the name `obj_name.` The HDF5 datatype of the attribute is #H5T_NATIVE_FLOAT.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTget_attribute_float`](../../docs/core_catalog/bindings/document.lm2#L48964):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_float(input_loc_id input_obj_name input_attr_name input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:3169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-3169)

  Source: [H5LT.c:3156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L3156) · [H5LTpublic.h:1288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1288)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d3e86e52d91d5025).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_info`](../../docs/core_catalog/bindings/document.lm2#L48989)

  ------------------------------------------------------------------------- H5LTget_attribute_info() gets information about an attribute named `attr_name` attached to the object specified by the name `obj_name.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  -------------------------------------------------------------------------

  **Call shape [`H5LTget_attribute_info`](../../docs/core_catalog/bindings/document.lm2#L48989):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_info(input_loc_id input_obj_name input_attr_name input_dims input_type_class input_type_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:1796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1796)

  Source: [H5LT.c:1785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1785) · [H5LTpublic.h:1365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1365)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_30c19df4bb348ee7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_int`](../../docs/core_catalog/bindings/document.lm2#L49010)

  ------------------------------------------------------------------------- H5LTget_attribute_int() reads an attribute named attr_name that is attached to the object specified by the name `obj_name.` The HDF5 datatype of the attribute is #H5T_NATIVE_INT.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTget_attribute_int`](../../docs/core_catalog/bindings/document.lm2#L49010):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_int(input_loc_id input_obj_name input_attr_name input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:3042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-3042)

  Source: [H5LT.c:3030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L3030) · [H5LTpublic.h:1149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1149)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0e12a23197838e81).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_long`](../../docs/core_catalog/bindings/document.lm2#L49051)

  ------------------------------------------------------------------------- H5LTget_attribute_long() reads an attribute named attr_name that is attached to the object specified by the name `obj_name.` The HDF5 datatype of the attribute is #H5T_NATIVE_LONG.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTget_attribute_long`](../../docs/core_catalog/bindings/document.lm2#L49051):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_long(input_loc_id input_obj_name input_attr_name input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:3084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-3084)

  Source: [H5LT.c:3072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L3072) · [H5LTpublic.h:1196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1196)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c8652be12e5178c6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_long_long`](../../docs/core_catalog/bindings/document.lm2#L49071)

  ------------------------------------------------------------------------- H5LTget_attribute_long_long() reads the attribute specified by `loc_id` and `obj_name.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments: This function was added to support INTEGER*8 Fortran types

  -------------------------------------------------------------------------

  **Call shape [`H5LTget_attribute_long_long`](../../docs/core_catalog/bindings/document.lm2#L49071):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_long_long(input_loc_id input_obj_name input_attr_name input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:3105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-3105)

  Source: [H5LT.c:3093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L3093) · [H5LTpublic.h:1219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1219)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2eb4769470dac858).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_ndims`](../../docs/core_catalog/bindings/document.lm2#L49030)

  ------------------------------------------------------------------------- H5LTget_attribute_ndims() gets the dimensionality of an attribute named `attr_name` that is attached to the object specified by the name `obj_name.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  -------------------------------------------------------------------------

  **Call shape [`H5LTget_attribute_ndims`](../../docs/core_catalog/bindings/document.lm2#L49030):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_ndims(input_loc_id input_obj_name input_attr_name input_rank)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:1735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1735)

  Source: [H5LT.c:1724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1724) · [H5LTpublic.h:1343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1343)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f80d89350f3ba01b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_short`](../../docs/core_catalog/bindings/document.lm2#L49092)

  ------------------------------------------------------------------------- H5LTget_attribute_short() reads an attribute named attr_name that is attached to the object specified by the name `obj_name.` The HDF5 datatype of the attribute is #H5T_NATIVE_SHORT

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTget_attribute_short`](../../docs/core_catalog/bindings/document.lm2#L49092):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_short(input_loc_id input_obj_name input_attr_name input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:3000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-3000)

  Source: [H5LT.c:2988](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L2988) · [H5LTpublic.h:1101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1101)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d5692f652873efb0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_string`](../../docs/core_catalog/bindings/document.lm2#L48922)

  ------------------------------------------------------------------------- H5LTget_attribute_string() reads an attribute named attr_name that is attached to the object specified by the name `obj_name.` The datatype is a string.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTget_attribute_string`](../../docs/core_catalog/bindings/document.lm2#L48922):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_string(input_loc_id input_obj_name input_attr_name input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:2918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-2918)

  Source: [H5LT.c:2905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L2905) · [H5LTpublic.h:1025](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1025)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_358af2c73d634372).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_uchar`](../../docs/core_catalog/bindings/document.lm2#L49113)

  ------------------------------------------------------------------------- H5LTget_attribute_uchar() reads an attribute named attr_name that is attached to the object specified by the name `obj_name.` The HDF5 datatype of the attribute is #H5T_NATIVE_UCHAR

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTget_attribute_uchar`](../../docs/core_catalog/bindings/document.lm2#L49113):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_uchar(input_loc_id input_obj_name input_attr_name input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:2979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-2979)

  Source: [H5LT.c:2967](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L2967) · [H5LTpublic.h:1077](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1077)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_78d863ae25dcc299).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_uint`](../../docs/core_catalog/bindings/document.lm2#L49134)

  ------------------------------------------------------------------------- H5LTget_attribute_uint() reads an attribute named attr_name that is attached to the object specified by the name `obj_name.` The HDF5 datatype of the attribute is #H5T_NATIVE_INT.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTget_attribute_uint`](../../docs/core_catalog/bindings/document.lm2#L49134):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_uint(input_loc_id input_obj_name input_attr_name input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:3063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-3063)

  Source: [H5LT.c:3051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L3051) · [H5LTpublic.h:1172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1172)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_17fef9c184677078).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_ullong`](../../docs/core_catalog/bindings/document.lm2#L49176)

  ------------------------------------------------------------------------- H5LTget_attribute_ullong() reads an attribute named attr_name that is attached to the object specified by the name `obj_name.` The HDF5 datatype of the attribute is #H5T_NATIVE_ULLONG.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTget_attribute_ullong`](../../docs/core_catalog/bindings/document.lm2#L49176):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_ullong(input_loc_id input_obj_name input_attr_name input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:3147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-3147)

  Source: [H5LT.c:3135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L3135) · [H5LTpublic.h:1264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1264)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_25607b0246e7b4a0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_ulong`](../../docs/core_catalog/bindings/document.lm2#L49155)

  ------------------------------------------------------------------------- H5LTget_attribute_ulong() reads an attribute named attr_name that is attached to the object specified by the name `obj_name.` The HDF5 datatype of the attribute is #H5T_NATIVE_ULONG.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTget_attribute_ulong`](../../docs/core_catalog/bindings/document.lm2#L49155):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_ulong(input_loc_id input_obj_name input_attr_name input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:3126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-3126)

  Source: [H5LT.c:3114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L3114) · [H5LTpublic.h:1240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1240)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ffd77b2375352322).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_ushort`](../../docs/core_catalog/bindings/document.lm2#L49197)

  ------------------------------------------------------------------------- H5LTget_attribute_ushort() reads an attribute named attr_name that is attached to the object specified by the name `obj_name.` The HDF5 datatype of the attribute is #H5T_NATIVE_USHORT.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTget_attribute_ushort`](../../docs/core_catalog/bindings/document.lm2#L49197):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_ushort(input_loc_id input_obj_name input_attr_name input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:3021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-3021)

  Source: [H5LT.c:3009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L3009) · [H5LTpublic.h:1125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1125)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fad2765401dc32bb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_char`](../../docs/core_catalog/bindings/document.lm2#L48451)

  ------------------------------------------------------------------------- H5LTset_attribute_char() creates and writes a numerical attribute named `attr_name` and attaches it to the object specified by the name `obj_name.` The attribute has a dimensionality of 1. The HDF5 datatype of the attribute is #H5T_NATIVE_CHAR.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTset_attribute_char`](../../docs/core_catalog/bindings/document.lm2#L48451):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_char(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:1441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1441)

  Source: [H5LT.c:1428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1428) · [H5LTpublic.h:678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L678)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8a4553cc69046b51).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_double`](../../docs/core_catalog/bindings/document.lm2#L48475)

  ------------------------------------------------------------------------- H5LTset_attribute_double() creates and writes a numerical attribute named `attr_name` and attaches it to the object specified by the name `obj_name.` The attribute has a dimensionality of 1. The HDF5 datatype of the attribute is #H5T_NATIVE_DOUBLE.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTset_attribute_double`](../../docs/core_catalog/bindings/document.lm2#L48475):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_double(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:1691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1691)

  Source: [H5LT.c:1678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1678) · [H5LTpublic.h:968](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L968)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_43b17b62d58dec84).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_float`](../../docs/core_catalog/bindings/document.lm2#L48500)

  ------------------------------------------------------------------------- H5LTset_attribute_float() creates and writes a numerical floating point attribute named `attr_name` and attaches it to the object specified by the name `obj_name.` The attribute has a dimensionality of 1. The HDF5 datatype of the attribute is #H5T_NATIVE_FLOAT.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTset_attribute_float`](../../docs/core_catalog/bindings/document.lm2#L48500):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_float(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:1668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1668)

  Source: [H5LT.c:1655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1655) · [H5LTpublic.h:941](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L941)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c31cfcb19c140482).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_int`](../../docs/core_catalog/bindings/document.lm2#L48524)

  ------------------------------------------------------------------------- H5LTset_attribute_int() creates and writes a numerical integer attribute named `attr_name` and attaches it to the object specified by the name `obj_name.` The attribute has a dimensionality of 1. The HDF5 datatype of the attribute is #H5T_NATIVE_INT.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTset_attribute_int`](../../docs/core_catalog/bindings/document.lm2#L48524):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_int(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:1533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1533)

  Source: [H5LT.c:1520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1520) · [H5LTpublic.h:782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L782)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_04d0369a77f20e2d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_long`](../../docs/core_catalog/bindings/document.lm2#L48548)

  ------------------------------------------------------------------------- H5LTset_attribute_long() creates and writes a numerical attribute named `attr_name` and attaches it to the object specified by the name `obj_name.` The attribute has a dimensionality of 1. The HDF5 datatype of the attribute is #H5T_NATIVE_LONG.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTset_attribute_long`](../../docs/core_catalog/bindings/document.lm2#L48548):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_long(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:1578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1578)

  Source: [H5LT.c:1565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1565) · [H5LTpublic.h:835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L835)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_385d4bc0f13193ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_long_long`](../../docs/core_catalog/bindings/document.lm2#L48571)

  ------------------------------------------------------------------------- H5LTset_attribute_long_long() creates and writes a numerical attribute named `attr_name` and attaches it to the object specified by the name `obj_name.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments: This function was added to support attributes of type long long

  -------------------------------------------------------------------------

  **Call shape [`H5LTset_attribute_long_long`](../../docs/core_catalog/bindings/document.lm2#L48571):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_long_long(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:1600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1600)

  Source: [H5LT.c:1587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1587) · [H5LTpublic.h:862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L862)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5f21180f7bdc0339).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_short`](../../docs/core_catalog/bindings/document.lm2#L48595)

  ------------------------------------------------------------------------- H5LTset_attribute_short() creates and writes a numerical attribute named `attr_name` and attaches it to the object specified by the name `obj_name.` The attribute has a dimensionality of 1. The HDF5 datatype of the attribute is #H5T_NATIVE_SHORT.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTset_attribute_short`](../../docs/core_catalog/bindings/document.lm2#L48595):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_short(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:1487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1487)

  Source: [H5LT.c:1474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1474) · [H5LTpublic.h:730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L730)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2e6e8f2ed5f6dd0d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_string`](../../docs/core_catalog/bindings/document.lm2#L48404)

  ------------------------------------------------------------------------- H5LTset_attribute_string() creates and writes a string attribute named `attr_name` and attaches it to the object specified by the name `obj_name.` If the attribute already exists, it is overwritten.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments: If the attribute already exists, it is overwritten

  -------------------------------------------------------------------------

  **Call shape [`H5LTset_attribute_string`](../../docs/core_catalog/bindings/document.lm2#L48404):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_string(input_loc_id input_obj_name input_attr_name input_attr_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:1287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1287)

  Source: [H5LT.c:1274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1274) · [H5LTpublic.h:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L655)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d0855886ff5c1c42).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_uchar`](../../docs/core_catalog/bindings/document.lm2#L48619)

  ------------------------------------------------------------------------- H5LTset_attribute_uchar() creates and writes a numerical attribute named `attr_name` and attaches it to the object specified by the name `obj_name.` The attribute has a dimensionality of 1. The HDF5 datatype of the attribute is #H5T_NATIVE_UCHAR.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTset_attribute_uchar`](../../docs/core_catalog/bindings/document.lm2#L48619):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_uchar(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:1464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1464)

  Source: [H5LT.c:1451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1451) · [H5LTpublic.h:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L704)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1ec740e4a4a024f4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_uint`](../../docs/core_catalog/bindings/document.lm2#L48643)

  ------------------------------------------------------------------------- H5LTset_attribute_uint() creates and writes a numerical integer attribute named `attr_name` and attaches it to the object specified by the name `obj_name.` The attribute has a dimensionality of 1. The HDF5 datatype of the attribute is #H5T_NATIVE_UINT.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTset_attribute_uint`](../../docs/core_catalog/bindings/document.lm2#L48643):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_uint(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:1555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1555)

  Source: [H5LT.c:1542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1542) · [H5LTpublic.h:809](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L809)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_08440ccf5aea15ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_ullong`](../../docs/core_catalog/bindings/document.lm2#L48689)

  ------------------------------------------------------------------------- H5LTset_attribute_ullong() creates and writes a numerical attribute named `attr_name` and attaches it to the object specified by the name `obj_name.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTset_attribute_ullong`](../../docs/core_catalog/bindings/document.lm2#L48689):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_ullong(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:1645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1645)

  Source: [H5LT.c:1633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1633) · [H5LTpublic.h:915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L915)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8e26f285dddd21ee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_ulong`](../../docs/core_catalog/bindings/document.lm2#L48667)

  ------------------------------------------------------------------------- H5LTset_attribute_ulong() creates and writes a numerical attribute named `attr_name` and attaches it to the object specified by the name `obj_name.` The attribute has a dimensionality of 1. The HDF5 datatype of the attribute is #H5T_NATIVE_ULONG.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTset_attribute_ulong`](../../docs/core_catalog/bindings/document.lm2#L48667):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_ulong(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:1623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1623)

  Source: [H5LT.c:1610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1610) · [H5LTpublic.h:888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L888)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5c873a38ad47bf80).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_ushort`](../../docs/core_catalog/bindings/document.lm2#L48713)

  ------------------------------------------------------------------------- H5LTset_attribute_ushort() creates and writes a numerical attribute named `attr_name` and attaches it to the object specified by the name `obj_name.` The attribute has a dimensionality of 1. The HDF5 datatype of the attribute is #H5T_NATIVE_USHORT.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTset_attribute_ushort`](../../docs/core_catalog/bindings/document.lm2#L48713):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_ushort(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1510)

  Source: [H5LT.c:1497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1497) · [H5LTpublic.h:756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L756)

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

- [`document\hdf5\H5Rcopy`](../../docs/core_catalog/bindings/document.lm2#L58483)

  -------------------------------------------------------------------------- H5Rcopy() creates a copy of an existing reference. src_ref_ptr points to the reference to copy, and `dst_ref_ptr` is the pointer to the destination reference.

  **Result:** \herr_t

  Non-negative on success / Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Rcopy`](../../docs/core_catalog/bindings/document.lm2#L58483):**

  ```lm2
  document\hdf5\hdf5\H5Rcopy(input_src_ref_ptr input_dst_ref_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5R.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-459)

  Source: [H5R.c:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L449) · [H5Rpublic.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L308)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6412a7822293f74f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rcreate`](../../docs/core_catalog/bindings/document.lm2#L57424)

  -------------------------------------------------------------------------- H5Rcreate() creates the reference, `ref`, of the type specified in ref_type, pointing to the object `name` located at `loc_id.`

  **Result:** \herr_t

  Non-negative on success / negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Rcreate`](../../docs/core_catalog/bindings/document.lm2#L57424):**

  ```lm2
  document\hdf5\hdf5\H5Rcreate(input_ref input_loc_id input_name input_ref_type input_space_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Rdeprec.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rdeprec.c&lang=en#line-393)

  Source: [H5Rdeprec.c:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rdeprec.c#L380) · [H5Rpublic.h:738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L738)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bc854e55f93d7a87).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rcreate_attr`](../../docs/core_catalog/bindings/document.lm2#L48865)

  -------------------------------------------------------------------------- H5Rcreate_attr() creates the reference, `ref_ptr`, pointing to the attribute named `attr_name` and attached to the object named `name` located at `loc_id.`

  **Result:** \herr_t

  Non-negative on success / Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Rcreate_attr`](../../docs/core_catalog/bindings/document.lm2#L48865):**

  ```lm2
  document\hdf5\hdf5\H5Rcreate_attr(input_loc_id input_name input_attr_name input_oapl_id input_ref_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5R.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-273)

  Source: [H5R.c:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L262) · [H5Rpublic.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L192)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4bfd163260c03c5a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rcreate_object`](../../docs/core_catalog/bindings/document.lm2#L49846)

  -------------------------------------------------------------------------- H5Rcreate_object() creates a reference pointing to the object named `name` located at `loc_id.` The parameters \p loc_id and `name` are used to locate the object.

  **Result:** \herr_t

  Non-negative on success / Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Rcreate_object`](../../docs/core_catalog/bindings/document.lm2#L49846):**

  ```lm2
  document\hdf5\hdf5\H5Rcreate_object(input_loc_id input_name input_oapl_id input_ref_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5R.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-78)

  Source: [H5R.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L67) · [H5Rpublic.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a7566a7d5c6d5edb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rcreate_region`](../../docs/core_catalog/bindings/document.lm2#L49759)

  -------------------------------------------------------------------------- H5Rcreate_region() creates the reference, `ref_ptr`, pointing to the region represented by `space_id` within the object named name located at `loc_id.`

  **Result:** \herr_t

  Non-negative on success / Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Rcreate_region`](../../docs/core_catalog/bindings/document.lm2#L49759):**

  ```lm2
  document\hdf5\hdf5\H5Rcreate_region(input_loc_id input_name input_space_id input_oapl_id input_ref_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5R.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-173)

  Source: [H5R.c:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L161) · [H5Rpublic.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L152)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8291f651bb445c63).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rdereference1`](../../docs/core_catalog/bindings/document.lm2#L46422)

  -------------------------------------------------------------------------- Given a reference, `ref`, to an object or a region in an object, H5Rdereference1() opens that object and returns an identifier.

  **Result:** Returns identifier of referenced object if successful; otherwise
  returns a negative value.

  Success:    Valid ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Rdereference1`](../../docs/core_catalog/bindings/document.lm2#L46422):**

  ```lm2
  document\hdf5\hdf5\H5Rdereference1(input_obj_id input_ref_type input_ref)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Rdeprec.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rdeprec.c&lang=en#line-318)

  Source: [H5Rdeprec.c:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rdeprec.c#L306) · [H5Rpublic.h:694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L694)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bfcb930f0f3a3811).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rdereference2`](../../docs/core_catalog/bindings/document.lm2#L50942)

  -------------------------------------------------------------------------- Given a reference, `ref`, to an object or a region in an object, H5Rdereference2() opens that object and returns an identifier.

  **Result:** Returns identifier of referenced object if successful; otherwise
  returns a negative value.

  Success:    Valid ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Rdereference2`](../../docs/core_catalog/bindings/document.lm2#L50942):**

  ```lm2
  document\hdf5\hdf5\H5Rdereference2(input_obj_id input_oapl_id input_ref_type input_ref)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Rdeprec.c:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rdeprec.c&lang=en#line-585)

  Source: [H5Rdeprec.c:573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rdeprec.c#L573) · [H5Rpublic.h:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L832)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b081152554744744).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rdestroy`](../../docs/core_catalog/bindings/document.lm2#L58947)

  -------------------------------------------------------------------------- Given a reference, `ref_ptr`, to an object, region or attribute attached to an object, H5Rdestroy() releases allocated resources from a previous create call.

  **Result:** \herr_t

  Non-negative on success / Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Rdestroy`](../../docs/core_catalog/bindings/document.lm2#L58947):**

  ```lm2
  document\hdf5\hdf5\H5Rdestroy(input_ref_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5R.c:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-370)

  Source: [H5R.c:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L359) · [H5Rpublic.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L232)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0fd38889d2bf4573).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Requal`](../../docs/core_catalog/bindings/document.lm2#L59008)

  -------------------------------------------------------------------------- H5Requal() determines whether two references point to the same object, region or attribute.

  **Result:** Returns a positive value if the references are equal. Returns
  0 if the references are not equal. Returns a negative value when the
  function fails.

  true if equal, false if unequal, FAIL if error

  -------------------------------------------------------------------------

  **Call shape [`H5Requal`](../../docs/core_catalog/bindings/document.lm2#L59008):**

  ```lm2
  document\hdf5\hdf5\H5Requal(input_ref1_ptr input_ref2_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5R.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-431)

  Source: [H5R.c:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L421) · [H5Rpublic.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L284)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1d20f3ce33258087).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rget_attr_name`](../../docs/core_catalog/bindings/document.lm2#L58500)

  -------------------------------------------------------------------------- H5Rget_attr_name() retrieves the attribute name for the attribute reference pointed to by `ref_ptr.`

  **Result:** Returns the length of the name if successful, otherwise, a negative value.

  **Call shape [`H5Rget_attr_name`](../../docs/core_catalog/bindings/document.lm2#L58500):**

  ```lm2
  document\hdf5\hdf5\H5Rget_attr_name(input_ref_ptr input_name input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5R.c:1204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-1204)

  Source: [H5Rpublic.h:577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L577) · [H5Rpublic.h:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L597)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1ae3cd88f7b0bf04).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rget_file_name`](../../docs/core_catalog/bindings/document.lm2#L58511)

  -------------------------------------------------------------------------- H5Rget_file_name() retrieves the file name for the object, region or attribute reference pointed to by `ref_ptr.`

  **Result:** Returns the length of the name if successful, otherwise, a negative value.

  **Call shape [`H5Rget_file_name`](../../docs/core_catalog/bindings/document.lm2#L58511):**

  ```lm2
  document\hdf5\hdf5\H5Rget_file_name(input_ref_ptr input_name input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5R.c:1038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-1038)

  Source: [H5Rpublic.h:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L514) · [H5Rpublic.h:535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L535)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bdb2731ef5017844).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rget_name`](../../docs/core_catalog/bindings/document.lm2#L46466)

  -------------------------------------------------------------------------- H5Rget_name() retrieves a name for the object identified by `ref.`\n loc_id is used to identify the file containing the reference. It can be the file identifier for the file containing the reference or an identifier for any object in that file.

  **Result:** Returns the length of the name if successful, returning 0 (zero) if
  no name is associated with the identifier. Otherwise returns a
  negative value.

  **Call shape [`H5Rget_name`](../../docs/core_catalog/bindings/document.lm2#L46466):**

  ```lm2
  document\hdf5\hdf5\H5Rget_name(input_loc_id input_ref_type input_ref input_name input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Rdeprec.c:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rdeprec.c&lang=en#line-764)

  Source: [H5Rpublic.h:911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L911) · [H5Rpublic.h:958](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L958)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_dc5f83ecef2bd77b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rget_obj_name`](../../docs/core_catalog/bindings/document.lm2#L57193)

  -------------------------------------------------------------------------- H5Rget_obj_name() retrieves the object name for the object, region or attribute reference pointed to by `ref_ptr.`

  **Result:** Returns the length of the name if successful, returning
  0 (zero) if no name is associated with the identifier. Otherwise
  returns a negative value.

  **Call shape [`H5Rget_obj_name`](../../docs/core_catalog/bindings/document.lm2#L57193):**

  ```lm2
  document\hdf5\hdf5\H5Rget_obj_name(input_ref_ptr input_rapl_id input_name input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5R.c:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-1117)

  Source: [H5Rpublic.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L537) · [H5Rpublic.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L575)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5294e94946740633).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rget_obj_type1`](../../docs/core_catalog/bindings/document.lm2#L46405)

  -------------------------------------------------------------------------- Given an object reference, `ref`, H5Rget_obj_type1() returns the type of the referenced object.

  **Result:** Returns a valid object type if successful; otherwise returns a
  negative value (`H5G_UNKNOWN`).

  Success:    Object type (as defined in H5Gpublic.h)
  Failure:    H5G_UNKNOWN

  -------------------------------------------------------------------------

  **Call shape [`H5Rget_obj_type1`](../../docs/core_catalog/bindings/document.lm2#L46405):**

  ```lm2
  document\hdf5\hdf5\H5Rget_obj_type1(input_id input_ref_type input_ref)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Rdeprec.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rdeprec.c&lang=en#line-244)

  Source: [H5Rdeprec.c:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rdeprec.c#L233) · [H5Rpublic.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L630)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f839787971986d15).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rget_obj_type2`](../../docs/core_catalog/bindings/document.lm2#L46441)

  -------------------------------------------------------------------------- Given an object reference, `ref`, H5Rget_obj_type2() returns the type of the referenced object in `obj_type.`

  **Result:** \herr_t

  **Call shape [`H5Rget_obj_type2`](../../docs/core_catalog/bindings/document.lm2#L46441):**

  ```lm2
  document\hdf5\hdf5\H5Rget_obj_type2(input_id input_ref_type input_ref input_obj_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Rdeprec.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rdeprec.c&lang=en#line-515)

  Source: [H5Rpublic.h:775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L775) · [H5Rpublic.h:830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L830)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_201a048f199d1443).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rget_obj_type3`](../../docs/core_catalog/bindings/document.lm2#L57172)

  -------------------------------------------------------------------------- Given a reference, `ref_ptr`, H5Rget_obj_type3() retrieves the type of the referenced object in `obj_type.`

  **Result:** \herr_t

  **Call shape [`H5Rget_obj_type3`](../../docs/core_catalog/bindings/document.lm2#L57172):**

  ```lm2
  document\hdf5\hdf5\H5Rget_obj_type3(input_ref_ptr input_rapl_id input_obj_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5R.c:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-960)

  Source: [H5Rpublic.h:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L482) · [H5Rpublic.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L510)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2b3c2f66cc3db421).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rget_region`](../../docs/core_catalog/bindings/document.lm2#L46387)

  -------------------------------------------------------------------------- H5Rget_region() creates a copy of the dataspace of the dataset pointed to by a region reference, `ref`, and defines a selection matching the selection pointed to by ref within the dataspace copy.

  **Result:** Returns a valid dataspace identifier if successful; otherwise returns
  a negative value.

  Success:    Valid ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Rget_region`](../../docs/core_catalog/bindings/document.lm2#L46387):**

  ```lm2
  document\hdf5\hdf5\H5Rget_region(input_dataset input_ref_type input_ref)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Rdeprec.c:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rdeprec.c&lang=en#line-664)

  Source: [H5Rdeprec.c:651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rdeprec.c#L651) · [H5Rpublic.h:878](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L878)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8137866d34dcd668).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rget_type`](../../docs/core_catalog/bindings/document.lm2#L59021)

  -------------------------------------------------------------------------- Given a reference, `ref_ptr`, H5Rget_type() returns the type of the reference.

  **Result:** Returns a valid reference type if successful; otherwise returns #H5R_BADTYPE .

  Reference type / H5R_BADTYPE on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Rget_type`](../../docs/core_catalog/bindings/document.lm2#L59021):**

  ```lm2
  document\hdf5\hdf5\H5Rget_type(input_ref_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5R.c:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-402)

  Source: [H5R.c:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L391) · [H5Rpublic.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L256)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_65f24dde11a8fc54).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ropen_attr`](../../docs/core_catalog/bindings/document.lm2#L57125)

  -------------------------------------------------------------------------- Given a reference, `ref_ptr`, to an attribute attached to an object, H5Ropen_attr() opens the attribute attached to that object and returns an identifier.

  **Result:** \hid_t{attribute}

  Valid ID on success / H5I_INVALID_HID on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Ropen_attr`](../../docs/core_catalog/bindings/document.lm2#L57125):**

  ```lm2
  document\hdf5\hdf5\H5Ropen_attr(input_ref_ptr input_rapl_id input_aapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5R.c:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-891)

  Source: [H5R.c:880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L880) · [H5Rpublic.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L434)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_39f9bce49d23b9ea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ropen_attr_async`](../../docs/core_catalog/bindings/document.lm2#L45368)

  -------------------------------------------------------------------------- Function: H5Ropen_attr_async

  **Result:** An attribute ID on success / H5I_INVALID_HID on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Ropen_attr_async`](../../docs/core_catalog/bindings/document.lm2#L45368):**

  ```lm2
  document\hdf5\hdf5\H5Ropen_attr_async(input_app_file input_app_func input_app_line input_ref_ptr input_rapl_id input_aapl_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5R.c:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-915)

  Source: [H5R.c:905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L905) · [H5Rpublic.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L474)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d4cf496cbe6a4e76).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ropen_object`](../../docs/core_catalog/bindings/document.lm2#L57143)

  -------------------------------------------------------------------------- Given a reference, `ref_ptr`, to an object, a region in an object, or an attribute attached to an object, H5Ropen_object() opens that object and returns an identifier.

  **Result:** \hid_t{object}

  Valid ID on success / H5I_INVALID_HID on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Ropen_object`](../../docs/core_catalog/bindings/document.lm2#L57143):**

  ```lm2
  document\hdf5\hdf5\H5Ropen_object(input_ref_ptr input_rapl_id input_oapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5R.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-556)

  Source: [H5R.c:545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L545) · [H5Rpublic.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L334)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_47749eeedef0073e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ropen_object_async`](../../docs/core_catalog/bindings/document.lm2#L45395)

  ------------------------------------------------------------------------- Function: H5Ropen_object_async

  **Result:** Valid ID on success / H5I_INVALID_HID on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Ropen_object_async`](../../docs/core_catalog/bindings/document.lm2#L45395):**

  ```lm2
  document\hdf5\hdf5\H5Ropen_object_async(input_app_file input_app_func input_app_line input_ref_ptr input_rapl_id input_oapl_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5R.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-580)

  Source: [H5R.c:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L570) · [H5Rpublic.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L377)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_070c439cde390186).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ropen_region`](../../docs/core_catalog/bindings/document.lm2#L57155)

  -------------------------------------------------------------------------- H5Ropen_region() creates a copy of the dataspace of the dataset pointed to by a region reference, `ref_ptr`, and defines a selection matching the selection pointed to by `ref_ptr` within the dataspace copy.

  **Result:** \hid_t{dataspace}

  Valid ID on success / H5I_INVALID_HID on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Ropen_region`](../../docs/core_catalog/bindings/document.lm2#L57155):**

  ```lm2
  document\hdf5\hdf5\H5Ropen_region(input_ref_ptr input_rapl_id input_oapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5R.c:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-722)

  Source: [H5R.c:710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L710) · [H5Rpublic.h:384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L384)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8bcb422f308af5f1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ropen_region_async`](../../docs/core_catalog/bindings/document.lm2#L45412)

  ------------------------------------------------------------------------- Function: H5Ropen_region_async

  **Result:** Valid ID on success / H5I_INVALID_HID on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Ropen_region_async`](../../docs/core_catalog/bindings/document.lm2#L45412):**

  ```lm2
  document\hdf5\hdf5\H5Ropen_region_async(input_app_file input_app_func input_app_line input_ref_ptr input_rapl_id input_oapl_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5R.c:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=en#line-746)

  Source: [H5R.c:736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L736) · [H5Rpublic.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L428)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_60c00ea7607d48b2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5resize_memory`](../../docs/core_catalog/bindings/document.lm2#L58434)

  H5resize_memory() takes a pointer to an existing buffer and resizes the buffer to match the value in `size.` If necessary, the buffer is reallocated. If `size` is 0, the buffer is released.

  **Result:** On success, returns pointer to resized or reallocated buffer
  or returns NULL if size is 0 (zero).\n
  Returns NULL on failure.

  Success:    A pointer to the resized buffer.

  Failure:    NULL (the input buffer will be unchanged)

  -------------------------------------------------------------------------

  **Call shape [`H5resize_memory`](../../docs/core_catalog/bindings/document.lm2#L58434):**

  ```lm2
  document\hdf5\hdf5\H5resize_memory(input_mem input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5.c:1209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=en#line-1209)

  Source: [H5.c:1181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5.c#L1181) · [H5public.h:901](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L901)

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

- [`document\hdf5\H5LTdtype_to_text`](../../docs/core_catalog/bindings/document.lm2#L53391)

  ------------------------------------------------------------------------- Given an HDF5 datatype identifier, this function creates a description of this datatype in `lang_type` language format. A preliminary H5LTdtype_to_text() call can be made to determine the size of the buffer needed with a NULL passed in for `str.` This value is returned as `len.` That value can then be assigned to len for a second H5Ttype_to_text() call, which will retrieve the actual text description for the datatype.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTdtype_to_text`](../../docs/core_catalog/bindings/document.lm2#L53391):**

  ```lm2
  document\hdf5\hdf5\H5LTdtype_to_text(input_dtype input_str input_lang_type input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:2170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-2170)

  Source: [H5LT.c:2158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L2158) · [H5LTpublic.h:1433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1433)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_76e76a58f8573b0f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTfind_dataset`](../../docs/core_catalog/bindings/document.lm2#L47381)

  ------------------------------------------------------------------------- H5LTfind_dataset() determines whether a dataset named name exists in the group specified by `loc_id.`

  **Result:** \htri_t

  **Call shape [`H5LTfind_dataset`](../../docs/core_catalog/bindings/document.lm2#L47381):**

  ```lm2
  document\hdf5\hdf5\H5LTfind_dataset(input_loc_id input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:1261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1261)

  Source: [H5LT.c:1254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1254) · [H5LTpublic.h:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L628)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ced92ca3a309c0dc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_dataset_info`](../../docs/core_catalog/bindings/document.lm2#L50419)

  ------------------------------------------------------------------------- H5LTget_dataset_info() retrieves information about a dataset named `dset_name` attached to the object `loc_id.`

  **Result:** \herr_t

  Success: 0, Failure: -1
  -------------------------------------------------------------------------

  **Call shape [`H5LTget_dataset_info`](../../docs/core_catalog/bindings/document.lm2#L50419):**

  ```lm2
  document\hdf5\hdf5\H5LTget_dataset_info(input_loc_id input_dset_name input_dims input_type_class input_type_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:1139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1139)

  Source: [H5LT.c:1129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1129) · [H5LTpublic.h:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L604)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_05ab50527db9faa1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_dataset_ndims`](../../docs/core_catalog/bindings/document.lm2#L50455)

  ------------------------------------------------------------------------- H5LTget_dataset_ndims() gets the dimensionality of a dataset named `dset_name` exists attached to the object `loc_id.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  -------------------------------------------------------------------------

  **Call shape [`H5LTget_dataset_ndims`](../../docs/core_catalog/bindings/document.lm2#L50455):**

  ```lm2
  document\hdf5\hdf5\H5LTget_dataset_ndims(input_loc_id input_dset_name input_rank)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1088)

  Source: [H5LT.c:1077](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1077) · [H5LTpublic.h:585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L585)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_80dc1dcb031e24da).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTmake_dataset`](../../docs/core_catalog/bindings/document.lm2#L50002)

  ------------------------------------------------------------------------- H5LTmake_dataset() creates and writes a dataset named dset_name attached to the object specified by the identifier `loc_id.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTmake_dataset`](../../docs/core_catalog/bindings/document.lm2#L50002):**

  ```lm2
  document\hdf5\hdf5\H5LTmake_dataset(input_loc_id input_dset_name input_rank input_dims input_type_id input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-568)

  Source: [H5LT.c:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L555) · [H5LTpublic.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L196)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6eda2c5be4da28c2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTmake_dataset_char`](../../docs/core_catalog/bindings/document.lm2#L49868)

  ------------------------------------------------------------------------- H5LTmake_dataset_char() creates and writes a dataset named `dset_name` attached to the object specified by the identifier `loc_id.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTmake_dataset_char`](../../docs/core_catalog/bindings/document.lm2#L49868):**

  ```lm2
  document\hdf5\hdf5\H5LTmake_dataset_char(input_loc_id input_dset_name input_rank input_dims input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-587)

  Source: [H5LT.c:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L574) · [H5LTpublic.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L227)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fa8d161b7159f7fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTmake_dataset_double`](../../docs/core_catalog/bindings/document.lm2#L49890)

  ------------------------------------------------------------------------- H5LTmake_dataset_double() creates and writes a dataset named `dset_name` attached to the object specified by the identifier `loc_id.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTmake_dataset_double`](../../docs/core_catalog/bindings/document.lm2#L49890):**

  ```lm2
  document\hdf5\hdf5\H5LTmake_dataset_double(input_loc_id input_dset_name input_rank input_dims input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-677)

  Source: [H5LT.c:664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L664) · [H5LTpublic.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L357)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_848dfc13a3d020fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTmake_dataset_float`](../../docs/core_catalog/bindings/document.lm2#L49912)

  ------------------------------------------------------------------------- H5LTmake_dataset_float() creates and writes a dataset named `dset_name` attached to the object specified by the identifier `loc_id.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTmake_dataset_float`](../../docs/core_catalog/bindings/document.lm2#L49912):**

  ```lm2
  document\hdf5\hdf5\H5LTmake_dataset_float(input_loc_id input_dset_name input_rank input_dims input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-659)

  Source: [H5LT.c:646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L646) · [H5LTpublic.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L329)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5fa14e7bd95198f3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTmake_dataset_int`](../../docs/core_catalog/bindings/document.lm2#L49934)

  ------------------------------------------------------------------------- H5LTmake_dataset_int() creates and writes a dataset named `dset_name` attached to the object specified by the identifier `loc_id.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTmake_dataset_int`](../../docs/core_catalog/bindings/document.lm2#L49934):**

  ```lm2
  document\hdf5\hdf5\H5LTmake_dataset_int(input_loc_id input_dset_name input_rank input_dims input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-623)

  Source: [H5LT.c:610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L610) · [H5LTpublic.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L276)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f1527de2a930f5f4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTmake_dataset_long`](../../docs/core_catalog/bindings/document.lm2#L49956)

  ------------------------------------------------------------------------- H5LTmake_dataset_long() creates and writes a dataset named `dset_name` attached to the object specified by the identifier `loc_id.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTmake_dataset_long`](../../docs/core_catalog/bindings/document.lm2#L49956):**

  ```lm2
  document\hdf5\hdf5\H5LTmake_dataset_long(input_loc_id input_dset_name input_rank input_dims input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-641)

  Source: [H5LT.c:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L628) · [H5LTpublic.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L304)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_68943f2e03b7ca89).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTmake_dataset_short`](../../docs/core_catalog/bindings/document.lm2#L49978)

  ------------------------------------------------------------------------- H5LTmake_dataset_short() creates and writes a dataset named `dset_name` attached to the object specified by the identifier `loc_id.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTmake_dataset_short`](../../docs/core_catalog/bindings/document.lm2#L49978):**

  ```lm2
  document\hdf5\hdf5\H5LTmake_dataset_short(input_loc_id input_dset_name input_rank input_dims input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-605)

  Source: [H5LT.c:592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L592) · [H5LTpublic.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L251)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1b49e2cd8bef478f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTmake_dataset_string`](../../docs/core_catalog/bindings/document.lm2#L48311)

  ------------------------------------------------------------------------- H5LTmake_dataset_string() creates and writes a dataset named `dset_name` attached to the object specified by the identifier `loc_id.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTmake_dataset_string`](../../docs/core_catalog/bindings/document.lm2#L48311):**

  ```lm2
  document\hdf5\hdf5\H5LTmake_dataset_string(input_loc_id input_dset_name input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-696)

  Source: [H5LT.c:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L683) · [H5LTpublic.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L385)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d3c935d2809ba84e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTopen_file_image`](../../docs/core_catalog/bindings/document.lm2#L58454)

  ------------------------------------------------------------------------- H5LTopen_file_image() opens the HDF5 file image that is located in system memory at the address indicated by buf_ptr of size `buf_size.` H5LTopen_file_image() opens a file image with the Core driver, #H5FD_CORE.

  **Result:** Returns a file identifier if successful;
  otherwise returns a negative value.

  File identifier, Failure: -1

  -------------------------------------------------------------------------

  **Call shape [`H5LTopen_file_image`](../../docs/core_catalog/bindings/document.lm2#L58454):**

  ```lm2
  document\hdf5\hdf5\H5LTopen_file_image(input_buf_ptr input_buf_size input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-763)

  Source: [H5LT.c:753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L753) · [H5LTpublic.h:1595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1595)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a5cef3082d4434b9).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTpath_valid`](../../docs/core_catalog/bindings/document.lm2#L50024)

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

  **Call shape [`H5LTpath_valid`](../../docs/core_catalog/bindings/document.lm2#L50024):**

  ```lm2
  document\hdf5\hdf5\H5LTpath_valid(input_loc_id input_path input_check_object_valid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:3403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-3403)

  Source: [H5LTpublic.h:1500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1500) · [H5LTpublic.h:1586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1586)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bc10a94b9eb508c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTread_dataset`](../../docs/core_catalog/bindings/document.lm2#L49824)

  ------------------------------------------------------------------------- H5LTread_dataset() reads a dataset named `dset_name` attached to the object specified by the identifier `loc_id.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  -------------------------------------------------------------------------

  **Call shape [`H5LTread_dataset`](../../docs/core_catalog/bindings/document.lm2#L49824):**

  ```lm2
  document\hdf5\hdf5\H5LTread_dataset(input_loc_id input_dset_name input_type_id input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-927)

  Source: [H5LT.c:916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L916) · [H5LTpublic.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L413)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d57659bc48ceda35).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTread_dataset_char`](../../docs/core_catalog/bindings/document.lm2#L50304)

  ------------------------------------------------------------------------- H5LTread_dataset_char() reads a dataset named `dset_name` attached to the object specified by the identifier `loc_id.` The HDF5 datatype is #H5T_NATIVE_CHAR.

  **Result:** \herr_t

  Success: 0, Failure: -1

  -------------------------------------------------------------------------

  **Call shape [`H5LTread_dataset_char`](../../docs/core_catalog/bindings/document.lm2#L50304):**

  ```lm2
  document\hdf5\hdf5\H5LTread_dataset_char(input_loc_id input_dset_name input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-943)

  Source: [H5LT.c:932](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L932) · [H5LTpublic.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L438)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bba673e5a4e2b9ad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTread_dataset_double`](../../docs/core_catalog/bindings/document.lm2#L50347)

  ------------------------------------------------------------------------- H5LTread_dataset_double() reads a dataset named `dset_name` attached to the object specified by the identifier `loc_id.` The HDF5 datatype is #H5T_NATIVE_DOUBLE.

  **Result:** \herr_t

  Success: 0, Failure: -1

  -------------------------------------------------------------------------

  **Call shape [`H5LTread_dataset_double`](../../docs/core_catalog/bindings/document.lm2#L50347):**

  ```lm2
  document\hdf5\hdf5\H5LTread_dataset_double(input_loc_id input_dset_name input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:1023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1023)

  Source: [H5LT.c:1012](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1012) · [H5LTpublic.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L538)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_abff021d2f55fd41).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTread_dataset_float`](../../docs/core_catalog/bindings/document.lm2#L50366)

  ------------------------------------------------------------------------- H5LTread_dataset_float() reads a dataset named `dset_name` attached to the object specified by the identifier `loc_id.` The HDF5 datatype is #H5T_NATIVE_FLOAT.

  **Result:** \herr_t

  Success: 0, Failure: -1

  -------------------------------------------------------------------------

  **Call shape [`H5LTread_dataset_float`](../../docs/core_catalog/bindings/document.lm2#L50366):**

  ```lm2
  document\hdf5\hdf5\H5LTread_dataset_float(input_loc_id input_dset_name input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1007)

  Source: [H5LT.c:996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L996) · [H5LTpublic.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L517)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_592ac9f53696884a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTread_dataset_int`](../../docs/core_catalog/bindings/document.lm2#L50438)

  ------------------------------------------------------------------------- H5LTread_dataset_int() reads a dataset named `dset_name` attached to the object specified by the identifier `loc_id.` The HDF5 datatype is #H5T_NATIVE_INT.

  **Result:** \herr_t

  Success: 0, Failure: -1

  -------------------------------------------------------------------------

  **Call shape [`H5LTread_dataset_int`](../../docs/core_catalog/bindings/document.lm2#L50438):**

  ```lm2
  document\hdf5\hdf5\H5LTread_dataset_int(input_loc_id input_dset_name input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-975)

  Source: [H5LT.c:964](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L964) · [H5LTpublic.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L476)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3b9981bbd1536d56).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTread_dataset_long`](../../docs/core_catalog/bindings/document.lm2#L50500)

  ------------------------------------------------------------------------- H5LTread_dataset_long() reads a dataset named `dset_name` attached to the object specified by the identifier `loc_id.` The HDF5 datatype is #H5T_NATIVE_LONG.

  **Result:** \herr_t

  Success: 0, Failure: -1

  -------------------------------------------------------------------------

  **Call shape [`H5LTread_dataset_long`](../../docs/core_catalog/bindings/document.lm2#L50500):**

  ```lm2
  document\hdf5\hdf5\H5LTread_dataset_long(input_loc_id input_dset_name input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-991)

  Source: [H5LT.c:980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L980) · [H5LTpublic.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L498)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ee4c7fd88887449e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTread_dataset_short`](../../docs/core_catalog/bindings/document.lm2#L50519)

  ------------------------------------------------------------------------- H5LTread_dataset_short() reads a dataset named `dset_name` attached to the object specified by the identifier `loc_id.` The HDF5 datatype is #H5T_NATIVE_SHORT.

  **Result:** \herr_t

  Success: 0, Failure: -1

  -------------------------------------------------------------------------

  **Call shape [`H5LTread_dataset_short`](../../docs/core_catalog/bindings/document.lm2#L50519):**

  ```lm2
  document\hdf5\hdf5\H5LTread_dataset_short(input_loc_id input_dset_name input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-959)

  Source: [H5LT.c:948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L948) · [H5LTpublic.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L457)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f3d16f9eb41757bd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTread_dataset_string`](../../docs/core_catalog/bindings/document.lm2#L50286)

  ------------------------------------------------------------------------- H5LTread_dataset_string() reads a dataset named `dset_name` attached to the object specified by the identifier `loc_id.` The HDF5 datatype is #H5T_C_S1.

  **Result:** \herr_t

  Success: 0, Failure: -1

  -------------------------------------------------------------------------

  **Call shape [`H5LTread_dataset_string`](../../docs/core_catalog/bindings/document.lm2#L50286):**

  ```lm2
  document\hdf5\hdf5\H5LTread_dataset_string(input_loc_id input_dset_name input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1039)

  Source: [H5LT.c:1028](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1028) · [H5LTpublic.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L559)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4c45d6cd9120afc6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTtext_to_dtype`](../../docs/core_catalog/bindings/document.lm2#L43659)

  ------------------------------------------------------------------------- Given a text description of a datatype, this function creates an HDF5 datatype and returns the datatype identifier. The text description of the datatype has to comply with the lang_type definition of HDF5 datatypes. Currently, only the DDL(#H5LT_DDL) is supported. The complete DDL definition of HDF5 datatypes can be found in the `SPEC` chapter of the HDF5 User's Guide</a>.

  **Result:** Returns the datatype identifier(non-negative) if successful;
  otherwise returns a negative value.

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5LTtext_to_dtype`](../../docs/core_catalog/bindings/document.lm2#L43659):**

  ```lm2
  document\hdf5\hdf5\H5LTtext_to_dtype(input_text input_lang_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5LT.c:1874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=en#line-1874)

  Source: [H5LT.c:1862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1862) · [H5LTpublic.h:1402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1402)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8ef6f99b43fffd97).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)
