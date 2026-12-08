# Datasets

Datasets — the HDF5 library.

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\hdf5`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| HDF5 | [Help](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L39436) | Reading and writing hierarchical datasets, multidimensional arrays and metadata. |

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

- [`document\hdf5\H5DSattach_scale`](../../docs/core_catalog/bindings/document.lm2#L51545)

  -------------------------------------------------------------------------- Define Dimension Scale `dsid` to be associated with dimension `idx` of dataset `did.`

  **Result:** \herr_t

  Success: SUCCEED
  Failure: FAIL

  Fails if: Bad arguments
  If DSID is not a Dimension Scale
  If DID is a Dimension Scale (A Dimension Scale cannot have scales)

  -------------------------------------------------------------------------

  **Call shape [`H5DSattach_scale`](../../docs/core_catalog/bindings/document.lm2#L51545):**

  ```lm2
  document\hdf5\hdf5\H5DSattach_scale(input_did input_dsid input_idx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5DS.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=en#line-133)

  Source: [H5DS.c:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DS.c#L115) · [H5DSpublic.h:811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DSpublic.h#L811)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1c28e43967f3e2c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5DSdetach_scale`](../../docs/core_catalog/bindings/document.lm2#L51559)

  -------------------------------------------------------------------------- If possible, deletes association of Dimension Scale `dsid` with dimension `idx` of dataset `did.` This deletes the entries in the #DIMENSION_LIST and #REFERENCE_LIST attributes, as defined in `subsec_dim_scales_spec_store` section of the `H5DS_UG`.

  **Result:** \herr_t

  Success: SUCCEED
  Failure: FAIL

  Fails if: Bad arguments
  The dataset DID or DSID do not exist.
  The DSID is not a Dimension Scale
  DSID is not attached to DID.
  Note that a scale may be associated with more than dimension of the same dataset.
  If so, the detach operation only deletes one of the associations, for DID.

  -------------------------------------------------------------------------

  **Call shape [`H5DSdetach_scale`](../../docs/core_catalog/bindings/document.lm2#L51559):**

  ```lm2
  document\hdf5\hdf5\H5DSdetach_scale(input_did input_dsid input_idx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5DS.c:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=en#line-747)

  Source: [H5DS.c:726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DS.c#L726) · [H5DSpublic.h:842](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DSpublic.h#L842)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9a1814225ac4680f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5DSget_label`](../../docs/core_catalog/bindings/document.lm2#L56417)

  -------------------------------------------------------------------------- Returns the value of the #DIMENSION_LABELS for dimension `idx` of dataset `did`, if set. Up to `size` characters of the name are copied into the buffer `label.` If the label is longer than size, it will be truncated to fit. The parameter size is set to the size of the returned `label.`

  **Result:** Upon success, size of label or zero if no label found.
  Negative if fail.

  0 if no label found, size of label if found, Failure: FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5DSget_label`](../../docs/core_catalog/bindings/document.lm2#L56417):**

  ```lm2
  document\hdf5\hdf5\H5DSget_label(input_did input_idx input_label input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5DS.c:1992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=en#line-1992)

  Source: [H5DS.c:1978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DS.c#L1978) · [H5DSpublic.h:952](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DSpublic.h#L952)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c6a40b2c8be2b300).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5DSget_num_scales`](../../docs/core_catalog/bindings/document.lm2#L55905)

  -------------------------------------------------------------------------- H5DSget_num_scales() determines how many Dimension Scales are attached to dimension `idx` of dataset `did.`

  **Result:** Returns the number of Dimension Scales associated
  with `did`, if successful, otherwise returns a
  negative value.

  Success: number of scales
  Failure: FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5DSget_num_scales`](../../docs/core_catalog/bindings/document.lm2#L55905):**

  ```lm2
  document\hdf5\hdf5\H5DSget_num_scales(input_did input_idx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5DS.c:2375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=en#line-2375)

  Source: [H5DS.c:2363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DS.c#L2363) · [H5DSpublic.h:908](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DSpublic.h#L908)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7c70ae63a6457ee4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5DSget_scale_name`](../../docs/core_catalog/bindings/document.lm2#L53458)

  -------------------------------------------------------------------------- H5DSget_scale_name() retrieves the name attribute for scale `did.`

  **Result:** Upon success, the length of the scale name or zero if no name found.
  Negative if fail.

  size of name if found, zero if not found,  Failure: FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5DSget_scale_name`](../../docs/core_catalog/bindings/document.lm2#L53458):**

  ```lm2
  document\hdf5\hdf5\H5DSget_scale_name(input_did input_name input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5DS.c:2136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=en#line-2136)

  Source: [H5DS.c:2122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DS.c#L2122) · [H5DSpublic.h:982](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DSpublic.h#L982)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0fd128f704c2599a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5DSis_attached`](../../docs/core_catalog/bindings/document.lm2#L51577)

  -------------------------------------------------------------------------- Report if dimension scale `dsid` is currently attached to dimension `idx` of dataset `did.`

  **Result:** \htri_t

  1: both the DS and the dataset pointers match
  0: one of them or both do not match
  FAIL (-1): error

  Fails if: Bad arguments
  If DSID is not a Dimension Scale
  If DID is a Dimension Scale (A Dimension Scale cannot have scales)

  -------------------------------------------------------------------------

  **Call shape [`H5DSis_attached`](../../docs/core_catalog/bindings/document.lm2#L51577):**

  ```lm2
  document\hdf5\hdf5\H5DSis_attached(input_did input_dsid input_idx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5DS.c:1242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=en#line-1242)

  Source: [H5DS.c:1223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DS.c#L1223) · [H5DSpublic.h:1089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DSpublic.h#L1089)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7d411276bdc6ba6c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5DSis_scale`](../../docs/core_catalog/bindings/document.lm2#L41715)

  -------------------------------------------------------------------------- H5DSis_scale() determines if `did` is a Dimension Scale, i.e., has class="DIMENSION_SCALE").

  **Result:** \htri_t

  1, is, 0, not, FAIL, error

  -------------------------------------------------------------------------

  **Call shape [`H5DSis_scale`](../../docs/core_catalog/bindings/document.lm2#L41715):**

  ```lm2
  document\hdf5\hdf5\H5DSis_scale(input_did)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5DS.c:2248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=en#line-2248)

  Source: [H5DS.c:2238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DS.c#L2238) · [H5DSpublic.h:1016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DSpublic.h#L1016)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_83b26a7b8da7a3c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5DSiterate_scales`](../../docs/core_catalog/bindings/document.lm2#L56440)

  -------------------------------------------------------------------------- H5DSiterate_scales() iterates over the scales attached to dimension `dim` of dataset `did.` For each scale in the list, the `visitor_data` and some additional information, specified below, are passed to the `visitor` function. The iteration begins with the `idx` object in the group and the next element to be processed by the operator is returned in `idx.` If `idx` is NULL, then the iterator starts at the first group member; since no stopping point is returned in this case, the iterator cannot be restarted if one of the calls to its operator returns non-zero.

  **Result:** Returns the return value of the last operator if it was
  non-zero, or zero if all scales were processed.

  **Call shape [`H5DSiterate_scales`](../../docs/core_catalog/bindings/document.lm2#L56440):**

  ```lm2
  document\hdf5\hdf5\H5DSiterate_scales(input_did input_dim input_idx input_visitor input_visitor_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5DS.c:1608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=en#line-1608)

  Source: [H5DS.c:1572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DS.c#L1572) · [H5DSpublic.h:1032](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DSpublic.h#L1032)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4a600f0464de1016).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5DSset_label`](../../docs/core_catalog/bindings/document.lm2#L56321)

  -------------------------------------------------------------------------- Sets the #DIMENSION_LABELS for dimension `idx` of dataset `did.` If the dimension had a label, the new value replaces the old.

  **Result:** \herr_t

  Success: SUCCEED, Failure: FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5DSset_label`](../../docs/core_catalog/bindings/document.lm2#L56321):**

  ```lm2
  document\hdf5\hdf5\H5DSset_label(input_did input_idx input_label)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5DS.c:1793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=en#line-1793)

  Source: [H5DS.c:1783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DS.c#L1783) · [H5DSpublic.h:929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DSpublic.h#L929)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_69d38e326bd7d584).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5DSset_scale`](../../docs/core_catalog/bindings/document.lm2#L47243)

  -------------------------------------------------------------------------- The dataset `dsid` is converted to a Dimension Scale dataset, as defined above. Creates the CLASS attribute, set to the value "DIMENSION_SCALE" and an empty #REFERENCE_LIST attribute, as described in `subsec_dim_scales_spec_store` section of the `H5DS_UG`.

  **Result:** \herr_t

  Success: SUCCEED, Failure: FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5DSset_scale`](../../docs/core_catalog/bindings/document.lm2#L47243):**

  ```lm2
  document\hdf5\hdf5\H5DSset_scale(input_dsid input_dimname)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5DS.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=en#line-72)

  Source: [H5DS.c:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DS.c#L58) · [H5DSpublic.h:873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DSpublic.h#L873)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2c1c0d2767e2189c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5DSwith_new_ref`](../../docs/core_catalog/bindings/document.lm2#L54282)

  -------------------------------------------------------------------------- H5DSwith_new_ref() takes any object identifier and checks if new references are used for dimension scales. Currently, new references are used when the object's terminal VOL connector is not the native one -- a pass-through connector stacked over the native connector still has a native terminal connector, and so does not count -- or when H5_DIMENSION_SCALES_WITH_NEW_REF is set up via configure option.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5DSwith_new_ref`](../../docs/core_catalog/bindings/document.lm2#L54282):**

  ```lm2
  document\hdf5\hdf5\H5DSwith_new_ref(input_obj_id input_with_new_ref)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5DS.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=en#line-38)

  Source: [H5DS.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DS.c#L21) · [H5DSpublic.h:789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DSpublic.h#L789)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9f6ea9808700f8a0).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dscatter`](../../docs/core_catalog/bindings/document.lm2#L43355)

  -------------------------------------------------------------------------- H5Dscatter() retrieves data from the supplied callback op and scatters it to the supplied buffer `dst_buf` in a manner similar to data being written to a dataset.

  **Result:** \herr_t

  **Call shape [`H5Dscatter`](../../docs/core_catalog/bindings/document.lm2#L43355):**

  ```lm2
  document\hdf5\hdf5\H5Dscatter(input_op input_op_data input_type_id input_dst_space_id input_dst_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5D.c:1547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-1547)

  Source: [H5Dpublic.h:1620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1620) · [H5Dpublic.h:1656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1656)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9489667bf54c8b81).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dset_extent`](../../docs/core_catalog/bindings/document.lm2#L50800)

  -------------------------------------------------------------------------- H5Dset_extent() sets the current dimensions of the chunked dataset `dset_id` to the sizes specified in size.

  **Result:** \herr_t

  Non-negative on success, negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Dset_extent`](../../docs/core_catalog/bindings/document.lm2#L50800):**

  ```lm2
  document\hdf5\hdf5\H5Dset_extent(input_dset_id input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5D.c:1991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-1991)

  Source: [H5D.c:1980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L1980) · [H5Dpublic.h:1496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1496)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_137ce6b1ee518e4b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dset_extent_async`](../../docs/core_catalog/bindings/document.lm2#L44768)

  ------------------------------------------------------------------------- Function: H5Dset_extent_async

  **Result:** Non-negative on success, negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Dset_extent_async`](../../docs/core_catalog/bindings/document.lm2#L44768):**

  ```lm2
  document\hdf5\hdf5\H5Dset_extent_async(input_app_file input_app_func input_app_line input_dset_id input_size input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5D.c:2015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-2015)

  Source: [H5D.c:2005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L2005) · [H5Dpublic.h:1565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1565)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ef0d1862ff93ce6d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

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

- [`document\hdf5\H5DOappend`](../../docs/core_catalog/bindings/document.lm2#L51651)

  -------------------------------------------------------------------------- The H5DOappend() routine extends a dataset by `extension` number of elements along a dimension specified by a dimension `axis` and writes `buf` of elements to the dataset. Dimension `axis` is 0-based. Elements’ type is described by `memtype.`

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5DOappend`](../../docs/core_catalog/bindings/document.lm2#L51651):**

  ```lm2
  document\hdf5\hdf5\H5DOappend(input_dset_id input_dxpl_id input_axis input_extension input_memtype input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5DO.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DO.c&lang=en#line-86)

  Source: [H5DO.c:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DO.c#L71) · [H5DOpublic.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DOpublic.h#L283)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_cd74acb08dbccf5b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5DOread_chunk`](../../docs/core_catalog/bindings/document.lm2#L51399)

  -------------------------------------------------------------------------- The H5DOread_chunk() reads a raw data chunk as specified by its logical `offset` in a chunked dataset `dset_id` from the dataset in the file into the application memory buffer `buf.` The data in `buf` is read directly from the file bypassing the library's internal data transfer pipeline, including filters.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  ---------------------------------------------------------------------------

  **Call shape [`H5DOread_chunk`](../../docs/core_catalog/bindings/document.lm2#L51399):**

  ```lm2
  document\hdf5\hdf5\H5DOread_chunk(input_dset_id input_dxpl_id input_offset input_filters input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5DO.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DO.c&lang=en#line-60)

  Source: [H5DO.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DO.c#L46) · [H5DOpublic.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DOpublic.h#L413)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b0dacd73f1207d05).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5DOwrite_chunk`](../../docs/core_catalog/bindings/document.lm2#L51602)

  -------------------------------------------------------------------------- The H5DOwrite_chunk() writes a raw data chunk as specified by its logical `offset` in a chunked dataset `dset_id` from the application memory buffer `buf` to the dataset in the file. Typically, the data in `buf` is preprocessed in memory by a custom transformation, such as compression. The chunk will bypass the library's internal data transfer pipeline, including filters, and will be written directly to the file.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5DOwrite_chunk`](../../docs/core_catalog/bindings/document.lm2#L51602):**

  ```lm2
  document\hdf5\hdf5\H5DOwrite_chunk(input_dset_id input_dxpl_id input_filters input_offset input_data_size input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5DO.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DO.c&lang=en#line-35)

  Source: [H5DO.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DO.c#L21) · [H5DOpublic.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DOpublic.h#L336)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c9990ad43b017f51).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dchunk_iter`](../../docs/core_catalog/bindings/document.lm2#L50922)

  -------------------------------------------------------------------------- H5Dchunk_iter iterates over all chunks in the dataset, calling the user supplied callback with the details of the chunk and the supplied context `op_data.`

  **Result:** \herr_t

  Non-negative on success, negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Dchunk_iter`](../../docs/core_catalog/bindings/document.lm2#L50922):**

  ```lm2
  document\hdf5\hdf5\H5Dchunk_iter(input_dset_id input_dxpl_id input_cb input_op_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5D.c:2437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-2437)

  Source: [H5D.c:2421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L2421) · [H5Dpublic.h:726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L726)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_66864263f89ba23f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dget_chunk_index_type`](../../docs/core_catalog/bindings/document.lm2#L52491)

  **Call shape [`H5Dget_chunk_index_type`](../../docs/core_catalog/bindings/document.lm2#L52491):**

  ```lm2
  document\hdf5\hdf5\H5Dget_chunk_index_type(input_did input_idx_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5D.c:2177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-2177)

  Source: [H5Dpublic.h:1759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1759)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e888192cef6e8d64).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dget_chunk_info`](../../docs/core_catalog/bindings/document.lm2#L51307)

  -------------------------------------------------------------------------- H5Dget_chunk_info() retrieves the offset coordinates, offset, filter mask, `filter_mask`, size, `size`, and address addr for the dataset specified by the identifier `dset_id` and the chunk specified by the index `index.` The chunk belongs to a set of chunks in the selection specified by `fspace_id.` If the queried chunk does not exist in the file, the size will be set to 0 and address to #HADDR_UNDEF. The value pointed to by filter_mask will not be modified. `NULL` can be passed in for any `out` parameters.

  **Result:** \herr_t

  **Call shape [`H5Dget_chunk_info`](../../docs/core_catalog/bindings/document.lm2#L51307):**

  ```lm2
  document\hdf5\hdf5\H5Dget_chunk_info(input_dset_id input_fspace_id input_chk_idx input_offset input_filter_mask input_addr input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5D.c:2317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-2317)

  Source: [H5Dpublic.h:759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L759) · [H5Dpublic.h:808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L808)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f69e274a69adfa74).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dget_chunk_info_by_coord`](../../docs/core_catalog/bindings/document.lm2#L53779)

  -------------------------------------------------------------------------- H5Dget_chunk_info_by_coord() retrieves the `filter_mask`, `size`, and `addr` for a chunk in the dataset specified by `dset_id`, using the coordinates specified by `offset.`

  **Result:** \herr_t

  **Call shape [`H5Dget_chunk_info_by_coord`](../../docs/core_catalog/bindings/document.lm2#L53779):**

  ```lm2
  document\hdf5\hdf5\H5Dget_chunk_info_by_coord(input_dset_id input_offset input_filter_mask input_addr input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5D.c:2386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-2386)

  Source: [H5Dpublic.h:691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L691) · [H5Dpublic.h:723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L723)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_56ea129504df02b1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dget_chunk_storage_size`](../../docs/core_catalog/bindings/document.lm2#L53757)

  -------------------------------------------------------------------------- H5Dget_chunk_storage_size() returns the size in bytes allocated in the file for a raw data chunk as specified by its logical `offset` in the dataset `dset_id.` The size is returned in `chunk_nbytes.` It is the size of the compressed data if the chunk is filtered and the size may be zero if no storage is allocated yet for the dataset.

  **Result:** \herr_t

  **Call shape [`H5Dget_chunk_storage_size`](../../docs/core_catalog/bindings/document.lm2#L53757):**

  ```lm2
  document\hdf5\hdf5\H5Dget_chunk_storage_size(input_dset_id input_offset input_chunk_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5D.c:2218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-2218)

  Source: [H5Dpublic.h:632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L632) · [H5Dpublic.h:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L655)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f91c20a53d63a804).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dget_num_chunks`](../../docs/core_catalog/bindings/document.lm2#L51465)

  -------------------------------------------------------------------------- H5Dget_num_chunks() retrieves the number of chunks nchunks in a set of selected elements specified by `fspace_id` for a dataset specified by the identifier `dset_id.` If \p fspace_id is #H5S_ALL, the function will retrieve the total number of chunks stored for the dataset.

  **Result:** \herr_t

  **Call shape [`H5Dget_num_chunks`](../../docs/core_catalog/bindings/document.lm2#L51465):**

  ```lm2
  document\hdf5\hdf5\H5Dget_num_chunks(input_dset_id input_fspace_id input_nchunks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5D.c:2268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-2268)

  Source: [H5Dpublic.h:657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L657) · [H5Dpublic.h:689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L689)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b4f86ceac6ec246b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dopen1`](../../docs/core_catalog/bindings/document.lm2#L47335)

  -------------------------------------------------------------------------- H5Dopen1() opens an existing dataset for access at the location specified by `loc_id.` `loc_id` may be a file, group, dataset, named datatype or attribute. If an attribute, dataset, or named datatype is specified for loc_id then the dataset will be opened at the location where the attribute, dataset, or named datatype is attached. name is a dataset name and is used to identify the dataset in the file.

  **Result:** \hid_t{dataset}

  \deprecation_note{H5Dopen2() or the macro H5Dopen()}

  Success:    A new dataset ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Dopen1`](../../docs/core_catalog/bindings/document.lm2#L47335):**

  ```lm2
  document\hdf5\hdf5\H5Dopen1(input_loc_id input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Ddeprec.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ddeprec.c&lang=en#line-167)

  Source: [H5Ddeprec.c:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ddeprec.c#L152) · [H5Dpublic.h:1891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1891)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f5b154323dc826cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dopen2`](../../docs/core_catalog/bindings/document.lm2#L49250)

  -------------------------------------------------------------------------- H5Dopen2() opens the existing dataset specified by a location identifier and name, `loc_id` and `name`, respectively.

  **Result:** \hid_t{dataset}

  Success:    Object ID of the dataset

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Dopen2`](../../docs/core_catalog/bindings/document.lm2#L49250):**

  ```lm2
  document\hdf5\hdf5\H5Dopen2(input_loc_id input_name input_dapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5D.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-393)

  Source: [H5D.c:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L377) · [H5Dpublic.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L397)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ab8b0176e0528d47).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dopen_async`](../../docs/core_catalog/bindings/document.lm2#L44436)

  ------------------------------------------------------------------------- Function: H5Dopen_async

  **Result:** Success:    A group ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Dopen_async`](../../docs/core_catalog/bindings/document.lm2#L44436):**

  ```lm2
  document\hdf5\hdf5\H5Dopen_async(input_app_file input_app_func input_app_line input_loc_id input_name input_dapl_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5D.c:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-418)

  Source: [H5D.c:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L407) · [H5Dpublic.h:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L431)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_da7fba976bad53f7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dread_chunk1`](../../docs/core_catalog/bindings/document.lm2#L51421)

  -------------------------------------------------------------------------- H5Dread_chunk1() reads a raw data chunk as specified by its logical offset `offset` in a chunked dataset `dset_id` from the dataset in the file into the application memory buffer `buf.` The data in `buf` is read directly from the file bypassing the library's internal data transfer pipeline, including filters.

  **Result:** \herr_t

  \deprecation_note{H5Dread_chunk2() or the macro H5Dread_chunk()}

  **Call shape [`H5Dread_chunk1`](../../docs/core_catalog/bindings/document.lm2#L51421):**

  ```lm2
  document\hdf5\hdf5\H5Dread_chunk1(input_dset_id input_dxpl_id input_offset input_filters input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Ddeprec.c:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ddeprec.c&lang=en#line-352)

  Source: [H5Dpublic.h:1998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1998) · [H5Dpublic.h:2065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L2065)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8ac616c4cfeaa621).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dread_chunk2`](../../docs/core_catalog/bindings/document.lm2#L51446)

  -------------------------------------------------------------------------- H5Dread_chunk2() reads a raw data chunk as specified by its logical offset `offset` in a chunked dataset `dset_id` from the dataset in the file into the application memory buffer `buf.` The data in `buf` is read directly from the file bypassing the library's internal data transfer pipeline, including filters.

  **Result:** \herr_t

  **Call shape [`H5Dread_chunk2`](../../docs/core_catalog/bindings/document.lm2#L51446):**

  ```lm2
  document\hdf5\hdf5\H5Dread_chunk2(input_dset_id input_dxpl_id input_offset input_filters input_buf input_buf_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5D.c:1181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-1181)

  Source: [H5Dpublic.h:1328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1328) · [H5Dpublic.h:1391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1391)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ee93ff2a44ad44d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dwrite_chunk`](../../docs/core_catalog/bindings/document.lm2#L51626)

  -------------------------------------------------------------------------- H5Dwrite_chunk() writes a raw data chunk as specified by its logical offset `offset` in a chunked dataset `dset_id` from the application memory buffer `buf` to the dataset in the file. Typically, the data in `buf` is preprocessed in memory by a custom transformation, such as compression. The chunk will bypass the library's internal data transfer pipeline, including filters, and will be written directly to the file. Only one chunk can be written with this function.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Dwrite_chunk`](../../docs/core_catalog/bindings/document.lm2#L51626):**

  ```lm2
  document\hdf5\hdf5\H5Dwrite_chunk(input_dset_id input_dxpl_id input_filters input_offset input_data_size input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5D.c:1491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-1491)

  Source: [H5D.c:1481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L1481) · [H5Dpublic.h:1251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1251)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_99a557f42e75a702).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5dont_atexit`](../../docs/core_catalog/bindings/document.lm2#L58806)

  ------------------------------------------------------------------------- Function: H5dont_atexit

  **Result:** Success:    non-negative

  Failure:    negative if this function is called more than
  once or if it is called too late.

  -------------------------------------------------------------------------

  **Call shape [`H5dont_atexit`](../../docs/core_catalog/bindings/document.lm2#L58806):**

  ```lm2
  document\hdf5\hdf5\H5dont_atexit()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [H5.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=en#line-529)

  Source: [H5.c:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5.c#L508) · [H5public.h:582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L582)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b7ee4e2341aa02b3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Reading and writing values

| Arguments | Meaning and use |
| --- | --- |
| `dset_id` | An open HDF5 object ID. Loc_id supplies the object relative to which a name is resolved; other IDs directly select a file, dataset, attribute or group. |
| `mem_type_id`, `type_id` | A datatype ID. Mem_type_id describes the in-memory representation separately from a dataset’s stored datatype. |
| `mem_space_id`, `file_space_id`, `space_id` | A dataspace/selection: rank/dims describes shape, and start/stride/count/block defines a hyperslab. Mem_space_id and file_space_id map selected memory and file elements. |
| `dxpl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `operator_data` | An iteration/conversion callback and its user state. The callback receives current-object information according to its contract. |
| `buf`, `fill`, `fill_type_id`, `buf_type_id`, `size` | Read/write data or a fill value with separate types. Read fills a destination, while write takes a source; buffer capacity and element size are separate. |

- [`document\hdf5\H5Dfill`](../../docs/core_catalog/bindings/document.lm2#L45747)

  -------------------------------------------------------------------------- H5Dfill() fills the dataspace selection, `space_id`, in memory with the fill value specified in `fill.` If `fill` is NULL, a fill value of 0 (zero) is used.

  **Result:** \herr_t

  **Call shape [`H5Dfill`](../../docs/core_catalog/bindings/document.lm2#L45747):**

  ```lm2
  document\hdf5\hdf5\H5Dfill(input_fill input_fill_type_id input_buf input_buf_type_id input_space_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5D.c:1758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-1758)

  Source: [H5D.c:1734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L1734) · [H5Dpublic.h:1457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1457)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_103bd66a352cb855).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Diterate`](../../docs/core_catalog/bindings/document.lm2#L57508)

  -------------------------------------------------------------------------- H5Diterate() iterates over all the data elements in the memory buffer `buf`, executing the callback function op once for each such data element.

  **Result:** \success{The return value of the first operator that returns
  non-zero, or zero if all members were processed with no
  operator returning non-zero.}
  \failure{Negative if an error occurs in the library, or the negative
  value returned by one of the operators.}

  Returns the return value of the last operator if it was non-zero,
  or zero if all elements were processed. Otherwise returns a
  negative value.

  -------------------------------------------------------------------------

  **Call shape [`H5Diterate`](../../docs/core_catalog/bindings/document.lm2#L57508):**

  ```lm2
  document\hdf5\hdf5\H5Diterate(input_buf input_type_id input_space_id input_op input_operator_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5D.c:1842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-1842)

  Source: [H5D.c:1785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L1785) · [H5Dpublic.h:1394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1394)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0bc5f03784190de8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dread`](../../docs/core_catalog/bindings/document.lm2#L51219)

  -------------------------------------------------------------------------- H5Dread() reads a dataset, specified by its identifier dset_id, from the file into an application memory buffer \p buf. Data transfer properties are defined by the argument \p dxpl_id. The memory datatype of the (partial) dataset is identified by the identifier `mem_type_id.` The part of the dataset to read is defined by `mem_space_id` and \p file_space_id.

  **Result:** \herr_t

  **Call shape [`H5Dread`](../../docs/core_catalog/bindings/document.lm2#L51219):**

  ```lm2
  document\hdf5\hdf5\H5Dread(input_dset_id input_mem_type_id input_mem_space_id input_file_space_id input_dxpl_id input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5D.c:1041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-1041)

  Source: [H5Dpublic.h:831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L831) · [H5Dpublic.h:948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L948)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c8fc3c00ee71a347).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dread_async`](../../docs/core_catalog/bindings/document.lm2#L45173)

  **Call shape [`H5Dread_async`](../../docs/core_catalog/bindings/document.lm2#L45173):**

  ```lm2
  document\hdf5\hdf5\H5Dread_async(input_app_file input_app_func input_app_line input_dset_id input_mem_type_id input_mem_space_id input_file_space_id input_dxpl_id input_buf input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5D.c:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-1067)

  Source: [H5Dpublic.h:1003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1003) · [H5Dpublic.h:1770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1770)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1a9a8602fac331af).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dread_multi`](../../docs/core_catalog/bindings/document.lm2#L58634)

  -------------------------------------------------------------------------- H5Dread_multi() reads data from `count` datasets, whose identifiers are listed in the `dset_id` array, from the file into multiple application memory buffers listed in the `buf` array. Data transfer properties are defined by the argument `dxpl_id.` The memory datatypes of each dataset are listed by identifier in the \p mem_type_id array. The parts of each dataset to read are listed by identifier in the `file_space_id` array, and the parts of each application memory buffer to read to are listed by identifier in the mem_space_id array. All array parameters have length `count.`

  **Result:** \herr_t

  **Call shape [`H5Dread_multi`](../../docs/core_catalog/bindings/document.lm2#L58634):**

  ```lm2
  document\hdf5\hdf5\H5Dread_multi(input_count input_dset_id input_mem_type_id input_mem_space_id input_file_space_id input_dxpl_id input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5D.c:1109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-1109)

  Source: [H5Dpublic.h:951](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L951) · [H5Dpublic.h:994](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L994)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_57f0eec12f5f8042).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dread_multi_async`](../../docs/core_catalog/bindings/document.lm2#L45445)

  **Call shape [`H5Dread_multi_async`](../../docs/core_catalog/bindings/document.lm2#L45445):**

  ```lm2
  document\hdf5\hdf5\H5Dread_multi_async(input_app_file input_app_func input_app_line input_count input_dset_id input_mem_type_id input_mem_space_id input_file_space_id input_dxpl_id input_buf input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5D.c:1139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-1139)

  Source: [H5Dpublic.h:1017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1017) · [H5Dpublic.h:1771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1771)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c4ed27cdac5ff92b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dvlen_get_buf_size`](../../docs/core_catalog/bindings/document.lm2#L51280)

  -------------------------------------------------------------------------- H5Dvlen_get_buf_size() determines the number of bytes required to store the VL data from the dataset, using \p space_id for the selection in the dataset on disk and the \p type_id for the memory representation of the VL data in memory. size is returned with the number of bytes required to store the VL data in memory.

  **Result:** \herr_t

  **Call shape [`H5Dvlen_get_buf_size`](../../docs/core_catalog/bindings/document.lm2#L51280):**

  ```lm2
  document\hdf5\hdf5\H5Dvlen_get_buf_size(input_dset_id input_type_id input_space_id input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5D.c:1889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-1889)

  Source: [H5Dpublic.h:1430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1430) · [H5Dpublic.h:1455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1455)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_29bbc2ca4004d2cb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dvlen_reclaim`](../../docs/core_catalog/bindings/document.lm2#L51239)

  -------------------------------------------------------------------------- H5Dvlen_reclaim() reclaims memory buffers created to store VL datatypes.

  **Result:** \herr_t

  \deprecation_note{H5Treclaim()}

  Non-negative on success, negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Dvlen_reclaim`](../../docs/core_catalog/bindings/document.lm2#L51239):**

  ```lm2
  document\hdf5\hdf5\H5Dvlen_reclaim(input_type_id input_space_id input_dxpl_id input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Ddeprec.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ddeprec.c&lang=en#line-306)

  Source: [H5Ddeprec.c:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ddeprec.c#L293) · [H5Dpublic.h:1961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1961)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_311b16c29a2c052b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dwrite`](../../docs/core_catalog/bindings/document.lm2#L51194)

  -------------------------------------------------------------------------- H5Dwrite() writes a (partial) dataset, specified by its identifier `dset_id`, from the application memory buffer \p buf into the file. Data transfer properties are defined by the argument `dxpl_id.` The memory datatype of the (partial) dataset is identified by the identifier `mem_type_id.` The part of the dataset to write is defined by `mem_space_id` and `file_space_id.`

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Dwrite`](../../docs/core_catalog/bindings/document.lm2#L51194):**

  ```lm2
  document\hdf5\hdf5\H5Dwrite(input_dset_id input_mem_type_id input_mem_space_id input_file_space_id input_dxpl_id input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5D.c:1350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-1350)

  Source: [H5D.c:1317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L1317) · [H5Dpublic.h:1025](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1025)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_90def09158f4d107).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dwrite_async`](../../docs/core_catalog/bindings/document.lm2#L45142)

  ------------------------------------------------------------------------- Function: H5Dwrite_async

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Dwrite_async`](../../docs/core_catalog/bindings/document.lm2#L45142):**

  ```lm2
  document\hdf5\hdf5\H5Dwrite_async(input_app_file input_app_func input_app_line input_dset_id input_mem_type_id input_mem_space_id input_file_space_id input_dxpl_id input_buf input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5D.c:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-1376)

  Source: [H5D.c:1366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L1366) · [H5Dpublic.h:1229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1229)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a3e9487251c6ce12).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dwrite_multi`](../../docs/core_catalog/bindings/document.lm2#L58607)

  -------------------------------------------------------------------------- H5Dwrite_multi() writes data to `count` datasets, whose identifiers are listed in the `dset_id` array, from multiple application memory buffers listed in the `buf` array. Data transfer properties are defined by the argument `dxpl_id.` The memory datatypes of each dataset are listed by identifier in the `mem_type_id` array. The parts of each dataset to write are listed by identifier in the \p file_space_id array, and the parts of each application memory buffer to write from are listed by identifier in the `mem_space_id` array. All array parameters have length `count.`

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Dwrite_multi`](../../docs/core_catalog/bindings/document.lm2#L58607):**

  ```lm2
  document\hdf5\hdf5\H5Dwrite_multi(input_count input_dset_id input_mem_type_id input_mem_space_id input_file_space_id input_dxpl_id input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5D.c:1419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-1419)

  Source: [H5D.c:1408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L1408) · [H5Dpublic.h:1176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1176)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_966b54bc358fdcf2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dwrite_multi_async`](../../docs/core_catalog/bindings/document.lm2#L45481)

  ------------------------------------------------------------------------- Function: H5Dwrite_multi_async

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Dwrite_multi_async`](../../docs/core_catalog/bindings/document.lm2#L45481):**

  ```lm2
  document\hdf5\hdf5\H5Dwrite_multi_async(input_app_file input_app_func input_app_line input_count input_dset_id input_mem_type_id input_mem_space_id input_file_space_id input_dxpl_id input_buf input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5D.c:1449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-1449)

  Source: [H5D.c:1438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L1438) · [H5Dpublic.h:1243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1243)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_658c26e7403a8afb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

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

- [`document\hdf5\H5Dclose`](../../docs/core_catalog/bindings/document.lm2#L41786)

  ------------------------------------------------------------------------- Function: H5Dclose

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Dclose`](../../docs/core_catalog/bindings/document.lm2#L41786):**

  ```lm2
  document\hdf5\hdf5\H5Dclose(input_dset_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5D.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-463)

  Source: [H5D.c:451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L451) · [H5Dpublic.h:1742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1742)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6febc02ca9f8a542).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dclose_async`](../../docs/core_catalog/bindings/document.lm2#L44814)

  ------------------------------------------------------------------------- Function: H5Dclose_async

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Dclose_async`](../../docs/core_catalog/bindings/document.lm2#L44814):**

  ```lm2
  document\hdf5\hdf5\H5Dclose_async(input_app_file input_app_func input_app_line input_dset_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5D.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-493)

  Source: [H5D.c:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L483) · [H5Dpublic.h:1750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1750)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fc1bcb2841a922a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dcreate1`](../../docs/core_catalog/bindings/document.lm2#L49626)

  -------------------------------------------------------------------------- H5Dcreate1() creates a data set with a name, `name`, in the location specified by the identifier `loc_id.` `loc_id` may be a file, group, dataset, named datatype or attribute. If an attribute, dataset, or named datatype is specified for `loc_id` then the dataset will be created at the location where the attribute, dataset, or named datatype is attached.

  **Result:** \hid_t{dataset}

  \deprecation_note{H5Dcreate2() or the macro H5Dcreate()}

  Success:    The object ID of the new dataset. At this
  point, the dataset is ready to receive its
  raw data. Attempting to read raw data from
  the dataset will probably return the fill
  value. The dataset should be closed when
  the caller is no longer interested in it.

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Dcreate1`](../../docs/core_catalog/bindings/document.lm2#L49626):**

  ```lm2
  document\hdf5\hdf5\H5Dcreate1(input_loc_id input_name input_type_id input_space_id input_dcpl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Ddeprec.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ddeprec.c&lang=en#line-98)

  Source: [H5Ddeprec.c:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ddeprec.c#L71) · [H5Dpublic.h:1822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1822)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a91500c86416c558).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dcreate2`](../../docs/core_catalog/bindings/document.lm2#L49735)

  -------------------------------------------------------------------------- H5Dcreate2() creates a new dataset named `name` at the location specified by `loc_id`, and associates constant and initial persistent properties with that dataset, including the datatype `dtype_id`, the dataspace `space_id`, and other properties as specified by the dataset creation property list `dcpl_id` and the access property list `dapl_id`, respectively. Once created, the dataset is opened for access.

  **Result:** \hid_t{dataset}

  Success:    The object ID of the new dataset. At this
  point, the dataset is ready to receive its
  raw data. Attempting to read raw data from
  the dataset will probably return the fill
  value. The dataset should be closed when the
  caller is no longer interested in it.

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Dcreate2`](../../docs/core_catalog/bindings/document.lm2#L49735):**

  ```lm2
  document\hdf5\hdf5\H5Dcreate2(input_loc_id input_name input_type_id input_space_id input_lcpl_id input_dcpl_id input_dapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5D.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-179)

  Source: [H5D.c:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L152) · [H5Dpublic.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L281)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_aa81feb52d639e90).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dcreate_anon`](../../docs/core_catalog/bindings/document.lm2#L42284)

  -------------------------------------------------------------------------- loc_id may specify a file, group, dataset, named datatype, or attribute. If an attribute, dataset, or named datatype is specified, then the dataset will be created at the location where the attribute, dataset, or named datatype is attached.

  **Result:** Success:    The object ID of the new dataset. At this
  point, the dataset is ready to receive its
  raw data. Attempting to read raw data from
  the dataset will probably return the fill
  value. The dataset should be linked into
  the group hierarchy before being closed or
  it will be deleted. The dataset should be
  closed when the caller is no longer interested
  in it.

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Dcreate_anon`](../../docs/core_catalog/bindings/document.lm2#L42284):**

  ```lm2
  document\hdf5\hdf5\H5Dcreate_anon(input_loc_id input_type_id input_space_id input_dcpl_id input_dapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5D.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-273)

  Source: [H5D.c:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L240) · [H5Dpublic.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L356)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_01dcc2738ca9c1cb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dcreate_async`](../../docs/core_catalog/bindings/document.lm2#L44233)

  ------------------------------------------------------------------------- Function: H5Dcreate_async

  **Result:** Success:    A dataset ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Dcreate_async`](../../docs/core_catalog/bindings/document.lm2#L44233):**

  ```lm2
  document\hdf5\hdf5\H5Dcreate_async(input_app_file input_app_func input_app_line input_loc_id input_name input_type_id input_space_id input_lcpl_id input_dcpl_id input_dapl_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5D.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-206)

  Source: [H5D.c:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L195) · [H5Dpublic.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L348)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_92fb554fc0933dda).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ddebug`](../../docs/core_catalog/bindings/document.lm2#L41793)

  Internal API routines

  **Result:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Ddebug`](../../docs/core_catalog/bindings/document.lm2#L41793):**

  ```lm2
  document\hdf5\hdf5\H5Ddebug(input_dset_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Ddbg.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ddbg.c&lang=en#line-63)

  Source: [H5Ddbg.c:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ddbg.c#L52) · [H5Dpublic.h:1756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1756)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e61a33257dbe5454).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dextend`](../../docs/core_catalog/bindings/document.lm2#L50790)

  -------------------------------------------------------------------------- H5Dextend() verifies that the dataset is at least of size `size`, extending it if necessary. The length of `size` is the same as that of the dataspace of the dataset being changed.

  **Result:** \herr_t

  \deprecation_note{H5Dset_extent()}

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Dextend`](../../docs/core_catalog/bindings/document.lm2#L50790):**

  ```lm2
  document\hdf5\hdf5\H5Dextend(input_dset_id input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Ddeprec.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ddeprec.c&lang=en#line-222)

  Source: [H5Ddeprec.c:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ddeprec.c#L208) · [H5Dpublic.h:1921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1921)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_08f60e28328ff5f7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dflush`](../../docs/core_catalog/bindings/document.lm2#L41801)

  ------------------------------------------------------------------------- Function: H5Dflush

  **Result:** Non-negative on success, negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Dflush`](../../docs/core_catalog/bindings/document.lm2#L41801):**

  ```lm2
  document\hdf5\hdf5\H5Dflush(input_dset_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5D.c:2055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-2055)

  Source: [H5D.c:2045](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L2045) · [H5Dpublic.h:1594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1594)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fceb3cc9d2c7b373).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dformat_convert`](../../docs/core_catalog/bindings/document.lm2#L41809)

  ------------------------------------------------------------------------- Function: H5Dformat_convert (Internal)

  **Result:** Non-negative on success, negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Dformat_convert`](../../docs/core_catalog/bindings/document.lm2#L41809):**

  ```lm2
  document\hdf5\hdf5\H5Dformat_convert(input_dset_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5D.c:2139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-2139)

  Source: [H5D.c:2124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L2124) · [H5Dpublic.h:1758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1758)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6871b91b1aa51b75).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dgather`](../../docs/core_catalog/bindings/document.lm2#L50826)

  -------------------------------------------------------------------------- H5Dgather() retrieves data from a selection within the supplied buffer src_buf and passes it to the supplied callback function op in a contiguous form.

  **Result:** \herr_t

  **Call shape [`H5Dgather`](../../docs/core_catalog/bindings/document.lm2#L50826):**

  ```lm2
  document\hdf5\hdf5\H5Dgather(input_src_space_id input_src_buf input_type_id input_dst_buf_size input_dst_buf input_op input_op_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5D.c:1645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-1645)

  Source: [H5Dpublic.h:1659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1659) · [H5Dpublic.h:1718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1718)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_446f4fc0e25fb30e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dget_access_plist`](../../docs/core_catalog/bindings/document.lm2#L41738)

  ------------------------------------------------------------------------- Function: H5Dget_access_plist

  **Result:** Success:    ID for a copy of the dataset access
  property list.  The template should be
  released by calling H5Pclose().

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Dget_access_plist`](../../docs/core_catalog/bindings/document.lm2#L41738):**

  ```lm2
  document\hdf5\hdf5\H5Dget_access_plist(input_dset_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5D.c:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-805)

  Source: [H5D.c:774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L774) · [H5Dpublic.h:588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L588)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_daab6f9dd632aff6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L41746)

  ------------------------------------------------------------------------- Function: H5Dget_create_plist

  **Result:** Success:    ID for a copy of the dataset creation
  property list.  The template should be
  released by calling H5P_close().

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Dget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L41746):**

  ```lm2
  document\hdf5\hdf5\H5Dget_create_plist(input_dset_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5D.c:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-747)

  Source: [H5D.c:733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L733) · [H5Dpublic.h:553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L553)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ab20eed975c4a66d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dget_offset`](../../docs/core_catalog/bindings/document.lm2#L41774)

  ------------------------------------------------------------------------- Function: H5Dget_offset

  **Result:** Success:    The address of dataset

  Failure:    HADDR_UNDEF (can also be a valid return value!)

  -------------------------------------------------------------------------

  **Call shape [`H5Dget_offset`](../../docs/core_catalog/bindings/document.lm2#L41774):**

  ```lm2
  document\hdf5\hdf5\H5Dget_offset(input_dset_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5D.c:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-888)

  Source: [H5D.c:876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L876) · [H5Dpublic.h:829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L829)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_409fe26fb32392ad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dget_space`](../../docs/core_catalog/bindings/document.lm2#L41754)

  ------------------------------------------------------------------------- Function: H5Dget_space

  **Result:** Success:    ID for a copy of the dataspace.  The data
  space should be released by calling
  H5Sclose().

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Dget_space`](../../docs/core_catalog/bindings/document.lm2#L41754):**

  ```lm2
  document\hdf5\hdf5\H5Dget_space(input_dset_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5D.c:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-597)

  Source: [H5D.c:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L583) · [H5Dpublic.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L463)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_70fa8944cb0cd9da).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dget_space_async`](../../docs/core_catalog/bindings/document.lm2#L44837)

  ------------------------------------------------------------------------- Function: H5Dget_space_async

  **Result:** Success:    ID for a copy of the dataspace.  The data
  space should be released by calling
  H5Sclose().

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Dget_space_async`](../../docs/core_catalog/bindings/document.lm2#L44837):**

  ```lm2
  document\hdf5\hdf5\H5Dget_space_async(input_app_file input_app_func input_app_line input_dset_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5D.c:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-625)

  Source: [H5D.c:611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L611) · [H5Dpublic.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L471)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_95d39270edf32678).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dget_space_status`](../../docs/core_catalog/bindings/document.lm2#L52586)

  -------------------------------------------------------------------------- H5Dget_space_status() determines whether space has been allocated for the dataset `dset_id.`

  **Result:** \herr_t

  **Call shape [`H5Dget_space_status`](../../docs/core_catalog/bindings/document.lm2#L52586):**

  ```lm2
  document\hdf5\hdf5\H5Dget_space_status(input_dset_id input_allocation)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5D.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-668)

  Source: [H5Dpublic.h:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L477) · [H5Dpublic.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L508)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c9dd2def1f4998fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dget_storage_size`](../../docs/core_catalog/bindings/document.lm2#L41832)

  -------------------------------------------------------------------------- For contiguous datasets, the returned size equals the current allocated size of the raw data. For unfiltered chunked datasets, the returned size is the number of allocated chunks times the chunk size. For filtered chunked datasets, the returned size is the space required to store the filtered data. For example, if a compression filter is in use, H5Dget_storage_size() will return the total space required to store the compressed chunks.

  **Result:** Success:    The amount of storage space allocated for the
  dataset, not counting meta data. The return
  value may be zero if no data has been stored.

  Failure:    Zero

  -------------------------------------------------------------------------

  **Call shape [`H5Dget_storage_size`](../../docs/core_catalog/bindings/document.lm2#L41832):**

  ```lm2
  document\hdf5\hdf5\H5Dget_storage_size(input_dset_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5D.c:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-848)

  Source: [H5D.c:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L832) · [H5Dpublic.h:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L590)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_08a1add6458fb598).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dget_type`](../../docs/core_catalog/bindings/document.lm2#L41762)

  ------------------------------------------------------------------------- Function: H5Dget_type

  **Result:** Success:    ID for a copy of the datatype. The data
  type should be released by calling
  H5Tclose().

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Dget_type`](../../docs/core_catalog/bindings/document.lm2#L41762):**

  ```lm2
  document\hdf5\hdf5\H5Dget_type(input_dset_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5D.c:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-706)

  Source: [H5D.c:692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L692) · [H5Dpublic.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L530)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_172feab45dbe0796).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Drefresh`](../../docs/core_catalog/bindings/document.lm2#L41817)

  ------------------------------------------------------------------------- Function: H5Drefresh

  **Result:** Non-negative on success, negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Drefresh`](../../docs/core_catalog/bindings/document.lm2#L41817):**

  ```lm2
  document\hdf5\hdf5\H5Drefresh(input_dset_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5D.c:2096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-2096)

  Source: [H5D.c:2086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L2086) · [H5Dpublic.h:1618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1618)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4e926ea0b54ecc35).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)
