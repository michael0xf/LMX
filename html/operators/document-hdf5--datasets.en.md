# Datasets

Datasets — the HDF5 library.

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\hdf5`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| HDF5 | [Help](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L40337) | Reading and writing hierarchical datasets, multidimensional arrays and metadata. |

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

- [`document\hdf5\H5DSattach_scale`](../../docs/core_catalog/bindings/document.lm2#L52290)

  -------------------------------------------------------------------------- Define Dimension Scale `dsid` to be associated with dimension `idx` of dataset `did.`

  **Result:** \herr_t

  Success: SUCCEED
  Failure: FAIL

  Fails if: Bad arguments
  If DSID is not a Dimension Scale
  If DID is a Dimension Scale (A Dimension Scale cannot have scales)

  -------------------------------------------------------------------------

  **Call shape [`H5DSattach_scale`](../../docs/core_catalog/bindings/document.lm2#L52290):**

  ```lm2
  document\hdf5\hdf5\H5DSattach_scale(input_did input_dsid input_idx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Entries are created in the #DIMENSION_LIST and
  #REFERENCE_LIST attributes, as defined in `subsec_dim_scales_spec_store` section of
  the `H5DS_UG`.

  Fails if:
  - Bad arguments
  - If `dsid` is not a Dimension Scale
  - If `did` is a Dimension Scale
  (A Dimension Scale cannot have scales.)

  -------------------------------------------------------------------------
  Function: H5DSattach_scale

  Purpose: Define Dimension Scale DSID to be associated with dimension IDX
  of Dataset DID. Entries are created in the DIMENSION_LIST and
  REFERENCE_LIST attributes.

  note: The Dimension Scale `dsid` can be attached to the
  same dimension more than once, which has no effect.

  </details>

  **C implementation:** [H5DS.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=en#line-133)

  Source: [H5DS.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=en#line-115) · [H5DSpublic.h:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DSpublic.h&lang=en#line-811) · [LMX adapter: document.lm2:52277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1c28e43967f3e2c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5DSdetach_scale`](../../docs/core_catalog/bindings/document.lm2#L52304)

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

  **Call shape [`H5DSdetach_scale`](../../docs/core_catalog/bindings/document.lm2#L52304):**

  ```lm2
  document\hdf5\hdf5\H5DSdetach_scale(input_did input_dsid input_idx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Fails if:
  - Bad arguments
  - The dataset `did` or `dsid` do not exist
  - The `dsid` is not a Dimension Scale
  - `dsid` is not attached to `did`

  -------------------------------------------------------------------------
  Function: H5DSdetach_scale

  Purpose: If possible, deletes association of Dimension Scale DSID with
  dimension IDX of Dataset DID. This deletes the entries in the
  DIMENSION_LIST and REFERENCE_LIST attributes.

  note: A scale may be associated with more than dimension of the
  same dataset. If so, the detach operation only deletes one
  of the associations, for `did.`

  </details>

  **C implementation:** [H5DS.c:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=en#line-747)

  Source: [H5DS.c:726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=en#line-726) · [H5DSpublic.h:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DSpublic.h&lang=en#line-842) · [LMX adapter: document.lm2:52277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9a1814225ac4680f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5DSget_label`](../../docs/core_catalog/bindings/document.lm2#L57093)

  -------------------------------------------------------------------------- Returns the value of the #DIMENSION_LABELS for dimension `idx` of dataset `did`, if set. Up to `size` characters of the name are copied into the buffer `label.` If the label is longer than size, it will be truncated to fit. The parameter size is set to the size of the returned `label.`

  **Result:** Upon success, size of label or zero if no label found.
  Negative if fail.

  0 if no label found, size of label if found, Failure: FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5DSget_label`](../../docs/core_catalog/bindings/document.lm2#L57093):**

  ```lm2
  document\hdf5\hdf5\H5DSget_label(input_did input_idx input_label input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `did` has no label, the return value of
  label is NULL.

  Fails if:
  - Bad arguments

  -------------------------------------------------------------------------
  Function: H5DSget_label

  Purpose: Read the label LABEL for dimension IDX of dataset DID
  Up to 'size' characters are stored in 'label' followed by a '\0' string
  terminator.  If the label is longer than 'size'-1,
  the string terminator is stored in the last position of the buffer to
  properly terminate the string.

  </details>

  **C implementation:** [H5DS.c:1992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=en#line-1992)

  Source: [H5DS.c:1978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=en#line-1978) · [H5DSpublic.h:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DSpublic.h&lang=en#line-952) · [LMX adapter: document.lm2:57076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57076)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c6a40b2c8be2b300).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5DSget_num_scales`](../../docs/core_catalog/bindings/document.lm2#L56588)

  -------------------------------------------------------------------------- H5DSget_num_scales() determines how many Dimension Scales are attached to dimension `idx` of dataset `did.`

  **Result:** Returns the number of Dimension Scales associated
  with `did`, if successful, otherwise returns a
  negative value.

  Success: number of scales
  Failure: FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5DSget_num_scales`](../../docs/core_catalog/bindings/document.lm2#L56588):**

  ```lm2
  document\hdf5\hdf5\H5DSget_num_scales(input_did input_idx)
  ```

  <a id="worked-capi_7c70ae63a6457ee4"></a>
  **LMX example · `H5DSget_num_scales`**

  Collect the inputs of `H5DSget_num_scales` in one method description.

  ```lm2
  ReadH5DSgetNumScales:
      document\hdf5\hdf5\hid_t: did
      uint: idx
      return: document\hdf5\hdf5\H5HL_DLL_int
      run:
          return: document\hdf5\hdf5\H5DSget_num_scales(did idx)
  ```

  Calling `run` yields a `H5HL_DLL_int` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5DSget_num_scales

  Purpose: get the number of scales linked to the IDX dimension of dataset DID

  </details>

  **C implementation:** [H5DS.c:2375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=en#line-2375)

  Source: [H5DS.c:2363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=en#line-2363) · [H5DSpublic.h:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DSpublic.h&lang=en#line-908) · [LMX adapter: document.lm2:56576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56576)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7c70ae63a6457ee4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5DSget_scale_name`](../../docs/core_catalog/bindings/document.lm2#L54186)

  -------------------------------------------------------------------------- H5DSget_scale_name() retrieves the name attribute for scale `did.`

  **Result:** Upon success, the length of the scale name or zero if no name found.
  Negative if fail.

  size of name if found, zero if not found,  Failure: FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5DSget_scale_name`](../../docs/core_catalog/bindings/document.lm2#L54186):**

  ```lm2
  document\hdf5\hdf5\H5DSget_scale_name(input_did input_name input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Up to `size` characters of the scale name are returned
  in `name`; additional characters, if any, are not returned
  to the user application.

  If the length of the name, which determines the required value of
  size, is unknown, a preliminary H5DSget_scale_name() call can
  be made by setting `name` to NULL.

  The return value of this call
  will be the size of the scale name; that value plus one (1) can then
  be assigned to `size` for a second H5DSget_scale_name() call,
  which will retrieve the actual name.  (The value passed in with the
  parameter `size` must be one greater than size in bytes of the actual
  name in order to accommodate the null terminator;
  if `size` is set to the exact size of the name, the last byte
  passed back will contain the null terminator and the last character
  will be missing from the name passed back to the calling application.)

  -------------------------------------------------------------------------
  Function: H5DSget_scale_name

  Purpose: Read the name of dataset scale DID into buffer NAME
  Up to 'size' characters are stored in 'name' followed by a '\0' string
  terminator.  If the name is longer than 'size'-1,
  the string terminator is stored in the last position of the buffer to
  properly terminate the string.

  </details>

  **C implementation:** [H5DS.c:2136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=en#line-2136)

  Source: [H5DS.c:2122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=en#line-2122) · [H5DSpublic.h:982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DSpublic.h&lang=en#line-982) · [LMX adapter: document.lm2:54172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54172)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0fd128f704c2599a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5DSis_attached`](../../docs/core_catalog/bindings/document.lm2#L52321)

  -------------------------------------------------------------------------- Report if dimension scale `dsid` is currently attached to dimension `idx` of dataset `did.`

  **Result:** \htri_t

  1: both the DS and the dataset pointers match
  0: one of them or both do not match
  FAIL (-1): error

  Fails if: Bad arguments
  If DSID is not a Dimension Scale
  If DID is a Dimension Scale (A Dimension Scale cannot have scales)

  -------------------------------------------------------------------------

  **Call shape [`H5DSis_attached`](../../docs/core_catalog/bindings/document.lm2#L52321):**

  ```lm2
  document\hdf5\hdf5\H5DSis_attached(input_did input_dsid input_idx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Fails if:
  - Bad arguments
  - If `dsid` is not a Dimension Scale
  - The `dsid` is not a Dimension Scale
  - If `did` is a Dimension Scale (A Dimension Scale cannot have scales.)

  -------------------------------------------------------------------------
  Function: H5DSis_attached

  Purpose: Report if dimension scale DSID is currently attached to
  dimension IDX of dataset DID by checking if DID has a pointer in the REFERENCE_LIST
  attribute and DSID (scale ) has a pointer in the DIMENSION_LIST attribute

  </details>

  **C implementation:** [H5DS.c:1242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=en#line-1242)

  Source: [H5DS.c:1223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=en#line-1223) · [H5DSpublic.h:1089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DSpublic.h&lang=en#line-1089) · [LMX adapter: document.lm2:52308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52308)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7d411276bdc6ba6c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5DSis_scale`](../../docs/core_catalog/bindings/document.lm2#L42787)

  -------------------------------------------------------------------------- H5DSis_scale() determines if `did` is a Dimension Scale, i.e., has class="DIMENSION_SCALE").

  **Result:** \htri_t

  1, is, 0, not, FAIL, error

  -------------------------------------------------------------------------

  **Call shape [`H5DSis_scale`](../../docs/core_catalog/bindings/document.lm2#L42787):**

  ```lm2
  document\hdf5\hdf5\H5DSis_scale(input_did)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5DSis_scale

  Purpose: check if the dataset DID is a dimension scale

  </details>

  **C implementation:** [H5DS.c:2248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=en#line-2248)

  Source: [H5DS.c:2238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=en#line-2238) · [H5DSpublic.h:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DSpublic.h&lang=en#line-1016) · [LMX adapter: document.lm2:42778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42778)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_83b26a7b8da7a3c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5DSiterate_scales`](../../docs/core_catalog/bindings/document.lm2#L57116)

  -------------------------------------------------------------------------- H5DSiterate_scales() iterates over the scales attached to dimension `dim` of dataset `did.` For each scale in the list, the `visitor_data` and some additional information, specified below, are passed to the `visitor` function.

  **Result:** Returns the return value of the last operator if it was
  non-zero, or zero if all scales were processed.

  **Call shape [`H5DSiterate_scales`](../../docs/core_catalog/bindings/document.lm2#L57116):**

  ```lm2
  document\hdf5\hdf5\H5DSiterate_scales(input_did input_dim input_idx input_visitor input_visitor_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------- H5DSiterate_scales() iterates over the scales attached to dimension `dim` of dataset `did.` For each scale in the list, the `visitor_data` and some additional information, specified below, are passed to the `visitor` function. The iteration begins with the `idx` object in the group and the next element to be processed by the operator is returned in `idx.` If `idx` is NULL, then the iterator starts at the first group member; since no stopping point is returned in this case, the iterator cannot be restarted if one of the calls to its operator returns non-zero.

  The prototype for `H5DS_iterate_t` is:
  this H5DS_iterate_t_snip

  The operation receives the Dimension Scale dataset
  identifier, `scale`, and the pointer to the operator
  data passed in to H5DSiterate_scales(), `visitor_data.`

  The return values from an operator are:

  - Zero causes the iterator to continue, returning zero
  when all group members have been processed.
  - Positive causes the iterator to immediately return that
  positive value, indicating short-circuit success.
  The iterator can be restarted at the next group member.
  - Negative causes the iterator to immediately return
  that value, indicating failure. The iterator can be
  restarted at the next group member.

  H5DSiterate_scales() assumes that the scales of the
  dimension identified by `dim` remain unchanged through
  the iteration. If the membership changes during the iteration,
  the function's behavior is undefined.

  -------------------------------------------------------------------------
  Function: H5DSiterate_scales

  Purpose: H5DSiterate_scales iterates over the scales attached to dimension DIM
  of dataset DID. For each scale in the list, the visitor_data and some
  additional information, specified below, are passed to the visitor function.
  The iteration begins with the IDX object in the group and the next element
  to be processed by the operator is returned in IDX. If IDX is NULL, then the
  iterator starts at zero.

  Parameters:

  hid_t DID;               IN: the dataset
  unsigned int DIM;        IN: the dimension of the dataset
  int *DS_IDX;             IN/OUT: on input the dimension scale index to start iterating,
  on output the next index to visit. If NULL, start at
  the first position.
  H5DS_iterate_t VISITOR;  IN: the visitor function
  void *VISITOR_DATA;      IN: arbitrary data to pass to the visitor function.

  Iterate over all scales of DIM, calling an application callback
  with the item, key and any operator data.

  The operator callback receives a pointer to the item ,
  and the pointer to the operator data passed
  in to H5SL_iterate ('op_data').  The return values from an operator are:
  A. Zero causes the iterator to continue, returning zero when all
  nodes of that type have been processed.
  B. Positive causes the iterator to immediately return that positive
  value, indicating short-circuit success.
  C. Negative causes the iterator to immediately return that value,
  indicating failure.

  -------------------------------------------------------------------------

  </details>

  **C implementation:** [H5DS.c:1608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=en#line-1608)

  Source: [H5DS.c:1572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=en#line-1572) · [H5DSpublic.h:1032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DSpublic.h&lang=en#line-1032) · [LMX adapter: document.lm2:57098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57098)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4a600f0464de1016).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5DSset_label`](../../docs/core_catalog/bindings/document.lm2#L56997)

  -------------------------------------------------------------------------- Sets the #DIMENSION_LABELS for dimension `idx` of dataset `did.` If the dimension had a label, the new value replaces the old.

  **Result:** \herr_t

  Success: SUCCEED, Failure: FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5DSset_label`](../../docs/core_catalog/bindings/document.lm2#L56997):**

  ```lm2
  document\hdf5\hdf5\H5DSset_label(input_did input_idx input_label)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Fails if:
  - Bad arguments

  -------------------------------------------------------------------------
  Function: H5DSset_label

  Purpose: Set label for the dimension IDX of dataset DID to the value LABEL

  </details>

  **C implementation:** [H5DS.c:1793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=en#line-1793)

  Source: [H5DS.c:1783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=en#line-1783) · [H5DSpublic.h:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DSpublic.h&lang=en#line-929) · [LMX adapter: document.lm2:56984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56984)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_69d38e326bd7d584).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5DSset_scale`](../../docs/core_catalog/bindings/document.lm2#L48110)

  -------------------------------------------------------------------------- The dataset `dsid` is converted to a Dimension Scale dataset, as defined above. Creates the CLASS attribute, set to the value "DIMENSION_SCALE" and an empty #REFERENCE_LIST attribute, as described in `subsec_dim_scales_spec_store` section of the `H5DS_UG`.

  **Result:** \herr_t

  Success: SUCCEED, Failure: FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5DSset_scale`](../../docs/core_catalog/bindings/document.lm2#L48110):**

  ```lm2
  document\hdf5\hdf5\H5DSset_scale(input_dsid input_dimname)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `dimname` is specified, then an attribute called NAME
  is created, with the value `dimname.`

  Fails if:
  - Bad arguments
  - If `dsid` is already a scale
  - If `dsid` is a dataset which already has dimension scales

  If the dataset was created with the Table, Image, or Palette interface [9],
  it is not recommended to convert to a Dimension Scale.
  (These Datasets will have a CLASS Table, Image, or Palette.)

  what is [9] after Palette interface?

  -------------------------------------------------------------------------
  Function: H5DSset_scale

  Purpose: The dataset DSID is converted to a Dimension Scale dataset.
  Creates the CLASS attribute, set to the value "DIMENSION_SCALE"
  and an empty REFERENCE_LIST attribute.
  If DIMNAME is specified, then an attribute called NAME is created,
  with the value DIMNAME.

  </details>

  **C implementation:** [H5DS.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=en#line-72)

  Source: [H5DS.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=en#line-58) · [H5DSpublic.h:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DSpublic.h&lang=en#line-873) · [LMX adapter: document.lm2:48098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48098)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2c1c0d2767e2189c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5DSwith_new_ref`](../../docs/core_catalog/bindings/document.lm2#L55003)

  -------------------------------------------------------------------------- H5DSwith_new_ref() takes any object identifier and checks if new references are used for dimension scales. Currently, new references are used when the object's terminal VOL connector is not the native one -- a pass-through connector stacked over the native connector still has a native terminal connector, and so does not count -- or when H5_DIMENSION_SCALES_WITH_NEW_REF is set up via configure option.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5DSwith_new_ref`](../../docs/core_catalog/bindings/document.lm2#L55003):**

  ```lm2
  document\hdf5\hdf5\H5DSwith_new_ref(input_obj_id input_with_new_ref)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5DSwith_new_ref

  Purpose: Determines if new references are used with dimension scales.
  The function H5DSwith_new_ref takes any object identifier and checks
  if new references are used for dimension scales. Currently,
  new references are used when the object's terminal VOL connector is not
  the native one -- note that a pass-through connector stacked over the
  native connector still has a native terminal connector, and so does not
  count -- or when H5_DIMENSION_SCALES_WITH_NEW_REF is set up via configure
  option.

  </details>

  **C implementation:** [H5DS.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=en#line-38)

  Source: [H5DS.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=en#line-21) · [H5DSpublic.h:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DSpublic.h&lang=en#line-789) · [LMX adapter: document.lm2:54991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54991)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9f6ea9808700f8a0).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dscatter`](../../docs/core_catalog/bindings/document.lm2#L44384)

  -------------------------------------------------------------------------- H5Dscatter() retrieves data from the supplied callback op and scatters it to the supplied buffer `dst_buf` in a manner similar to data being written to a dataset.

  **Result:** \herr_t

  **Call shape [`H5Dscatter`](../../docs/core_catalog/bindings/document.lm2#L44384):**

  ```lm2
  document\hdf5\hdf5\H5Dscatter(input_op input_op_data input_type_id input_dst_space_id input_dst_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  dst_space_id is a dataspace that defines the extent of \p
  dst_buf and the selection within it to scatter the data to.

  type_id is the datatype of the data to be scattered in both
  the source and destination buffers.

  dst_buf must be at least as large as the number of elements
  in the extent of `dst_space_id` times the size in bytes of
  type_id.

  To retrieve the data to be scattered, H5Dscatter() repeatedly
  calls `op`, which should return a valid source buffer, until
  enough data to fill the selection has been retrieved.

  since: 1.10.2

  </details>

  **C implementation:** [H5D.c:1547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-1547)

  Source: [H5Dpublic.h:1620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-1620) · [LMX adapter: document.lm2:44367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44367) · [H5Dpublic.h:1656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-1656) · [LMX adapter: document.lm2:44367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44367)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9489667bf54c8b81).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dset_extent`](../../docs/core_catalog/bindings/document.lm2#L51590)

  -------------------------------------------------------------------------- H5Dset_extent() sets the current dimensions of the chunked dataset `dset_id` to the sizes specified in size.

  **Result:** \herr_t

  Non-negative on success, negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Dset_extent`](../../docs/core_catalog/bindings/document.lm2#L51590):**

  ```lm2
  document\hdf5\hdf5\H5Dset_extent(input_dset_id input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  size is a 1-dimensional array with n elements, where `n` is
  the rank of the dataset's current dataspace.

  This function can be applied to the following datasets:
  - A chunked dataset with unlimited dimensions
  - A chunked dataset with fixed dimensions if the new dimension
  sizes are less than the maximum sizes set with maxdims (see
  H5Screate_simple())
  - An external dataset with unlimited dimensions
  - An external dataset with fixed dimensions if the new dimension
  sizes are less than the maximum sizes set with `maxdims`

  Note that external datasets are always contiguous and can be
  extended only along the first dimension.

  Space on disk is immediately allocated for the new dataset extent if
  the dataset's space allocation time is set to #H5D_ALLOC_TIME_EARLY.

  Fill values will be written to the dataset in either of the
  following situations, but not otherwise:

  - If the dataset's fill time is set to #H5D_FILL_TIME_IFSET and a
  fill value is defined (see H5Pset_fill_time() and
  H5Pset_fill_value())
  - If the dataset's fill time is set to #H5D_FILL_TIME_ALLOC
  (see H5Pset_alloc_time())

  -------------------------------------------------------------------------
  Function:    H5Dset_extent

  Purpose:     Modifies the dimensions of a dataset.
  Can change to a smaller dimension.

  note: If the sizes specified in `size` array are smaller than the dataset's
  current dimension sizes, H5Dset_extent() will reduce the dataset's
  dimension sizes to the specified values. It is the user application's
  responsibility to ensure that valuable data is not lost as
  H5Dset_extent() does not check.

  note: Except for external datasets, H5Dset_extent() is for use with
  chunked datasets only, not contiguous datasets.

  note: A call to H5Dset_extent() affects the dataspace of a dataset.  If a
  dataspace handle was opened for a dataset prior to a call to
  H5Dset_extent() then that dataspace handle will no longer reflect the
  correct dataspace extent of the dataset. H5Dget_space() must be called
  (after closing the previous handle) to obtain the current dataspace
  extent.

  since: 1.8.0

  </details>

  **C implementation:** [H5D.c:1991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-1991)

  Source: [H5D.c:1980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-1980) · [H5Dpublic.h:1496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-1496) · [LMX adapter: document.lm2:51568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51568)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_137ce6b1ee518e4b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dset_extent_async`](../../docs/core_catalog/bindings/document.lm2#L45700)

  ------------------------------------------------------------------------- Function: H5Dset_extent_async

  **Result:** Non-negative on success, negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Dset_extent_async`](../../docs/core_catalog/bindings/document.lm2#L45700):**

  ```lm2
  document\hdf5\hdf5\H5Dset_extent_async(input_app_file input_app_func input_app_line input_dset_id input_size input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Asynchronous version of H5Dset_extent

  </details>

  **C implementation:** [H5D.c:2015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-2015)

  Source: [H5D.c:2005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-2005) · [H5Dpublic.h:1565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-1565) · [LMX adapter: document.lm2:45680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45680)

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

- [`document\hdf5\H5DOappend`](../../docs/core_catalog/bindings/document.lm2#L52392)

  -------------------------------------------------------------------------- The H5DOappend() routine extends a dataset by `extension` number of elements along a dimension specified by a dimension `axis` and writes `buf` of elements to the dataset. Dimension `axis` is 0-based. Elements’ type is described by `memtype.`

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5DOappend`](../../docs/core_catalog/bindings/document.lm2#L52392):**

  ```lm2
  document\hdf5\hdf5\H5DOappend(input_dset_id input_dxpl_id input_axis input_extension input_memtype input_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This routine combines calling H5Dset_extent(),
  H5Sselect_hyperslab(), and H5Dwrite() into a single routine
  that simplifies application development for the common case
  of appending elements to an existing dataset.

  For a multi-dimensional dataset, appending to one dimension
  will write a contiguous hyperslab over the other dimensions.
  For example, if a 3-D dataset has dimension sizes (3, 5, 8),
  extending the 0th dimension (currently of size 3) by 3 will
  append 3*5*8 = 120 elements (which must be pointed to by the
  buffer parameter) to the dataset, making its final
  dimension sizes (6, 5, 8).

  If a dataset has more than one unlimited dimension, any of
  those dimensions may be appended to, although only along
  one dimension per call to H5DOappend().

  -------------------------------------------------------------------------
  Function:    H5DOappend()

  Purpose:     To append elements to a dataset.

  since: 1.10.0

  </details>

  **C implementation:** [H5DO.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DO.c&lang=en#line-86)

  Source: [H5DO.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DO.c&lang=en#line-71) · [H5DOpublic.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DOpublic.h&lang=en#line-283) · [LMX adapter: document.lm2:52373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52373)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_cd74acb08dbccf5b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5DOread_chunk`](../../docs/core_catalog/bindings/document.lm2#L52152)

  -------------------------------------------------------------------------- The H5DOread_chunk() reads a raw data chunk as specified by its logical `offset` in a chunked dataset `dset_id` from the dataset in the file into the application memory buffer `buf.` The data in `buf` is read directly from the file bypassing the library's internal data transfer pipeline, including filters.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  ---------------------------------------------------------------------------

  **Call shape [`H5DOread_chunk`](../../docs/core_catalog/bindings/document.lm2#L52152):**

  ```lm2
  document\hdf5\hdf5\H5DOread_chunk(input_dset_id input_dxpl_id input_offset input_filters input_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  dxpl_id is a data transfer property list identifier.

  The mask `filters` indicates which filters are used with the
  chunk when written. A zero value indicates that all enabled filters
  are applied on the chunk. A filter is skipped if the bit corresponding
  to the filter's position in the pipeline
  (<tt>0 ≤ position < 32</tt>) is turned on.

  offset is an array specifying the logical position of the first
  element of the chunk in the dataset's dataspace. The length of the
  offset array must equal the number of dimensions, or rank, of the
  dataspace. The values in `offset` must not exceed the dimension
  limits and must specify a point that falls on a dataset chunk boundary.

  buf is the memory buffer containing the chunk read from the dataset
  in the file.

  Example
  The following code illustrates the use of H5DOread_chunk()
  to read a chunk from a dataset:
  H5DO_examples.c H5DOread

  1.10.3  Function deprecated in favor of H5Dread_chunk.

  -------------------------------------------------------------------------
  Function:    H5DOread_chunk

  Purpose:     Reads an entire chunk from the file directly.

  The H5DOread_chunk() call was moved to H5Dread_chunk. This
  simple wrapper remains so that people can still link to the
  high-level library without changing their code.

  deprecated: This function was deprecated in favor of the function
  H5Dread_chunk() as of HDF5-1.10.3.
  In HDF5 1.10.3, the functionality of H5DOread_chunk()
  was moved to H5Dread_chunk().
  deprecated: For compatibility, this API call has been left as a stub which
  simply calls H5Dread_chunk().  New code should use H5Dread_chunk().

  since: 1.10.2, 1.8.19

  </details>

  **C implementation:** [H5DO.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DO.c&lang=en#line-60)

  Source: [H5DO.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DO.c&lang=en#line-46) · [H5DOpublic.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DOpublic.h&lang=en#line-413) · [LMX adapter: document.lm2:52135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52135)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b0dacd73f1207d05).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5DOwrite_chunk`](../../docs/core_catalog/bindings/document.lm2#L52345)

  -------------------------------------------------------------------------- The H5DOwrite_chunk() writes a raw data chunk as specified by its logical `offset` in a chunked dataset `dset_id` from the application memory buffer `buf` to the dataset in the file. Typically, the data in `buf` is preprocessed in memory by a custom transformation, such as compression. The chunk will bypass the library's internal data transfer pipeline, including filters, and will be written directly to the file.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5DOwrite_chunk`](../../docs/core_catalog/bindings/document.lm2#L52345):**

  ```lm2
  document\hdf5\hdf5\H5DOwrite_chunk(input_dset_id input_dxpl_id input_filters input_offset input_data_size input_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  dxpl_id is a data transfer property list identifier.

  filters is a mask providing a record of which filters are used
  with the chunk. The default value of the mask is zero (`0`),
  indicating that all enabled filters are applied. A filter is skipped
  if the bit corresponding to the filter's position in the pipeline
  (<tt>0 ≤ position < 32</tt>) is turned on. This mask is saved
  with the chunk in the file.

  offset is an array specifying the logical position of the first
  element of the chunk in the dataset's dataspace. The length of the
  offset array must equal the number of dimensions, or rank, of the
  dataspace. The values in `offset` must not exceed the dimension limits
  and must specify a point that falls on a dataset chunk boundary.

  data_size is the size in bytes of the chunk, representing the number of
  bytes to be read from the buffer `buf.` If the data chunk has been
  precompressed, `data_size` should be the size of the compressed data.

  buf is the memory buffer containing data to be written to the chunk in the file.
  It must encode an entire chunk, including any elements of a partial edge chunk
  that lie outside the dataspace; see H5Dwrite_chunk() for details.

  Example
  The following code illustrates the use of H5DOwrite_chunk to write
  an entire dataset, chunk by chunk:
  H5DO_examples.c H5DOwrite

  1.10.3  Function deprecated in favor of H5Dwrite_chunk.

  -------------------------------------------------------------------------
  Function:    H5DOwrite_chunk

  Purpose:     Writes an entire chunk to the file directly.

  The H5DOwrite_chunk() call was moved to H5Dwrite_chunk. This
  simple wrapper remains so that people can still link to the
  high-level library without changing their code.

  deprecated: This function was deprecated in favor of the function
  H5Dwrite_chunk() of HDF5-1.10.3.
  The functionality of H5DOwrite_chunk() was moved
  to H5Dwrite_chunk().
  deprecated: For compatibility, this API call has been left as a stub which
  simply calls H5Dwrite_chunk(). New code should use H5Dwrite_chunk().

  attention: Exercise caution when using H5DOread_chunk() and H5DOwrite_chunk(),
  as they read and write data chunks directly in a file.
  H5DOwrite_chunk() bypasses hyperslab selection, the conversion of data
  from one datatype to another, and the filter pipeline to write the chunk.
  Developers should have experience with these processes before
  using this function. Please see `H5DO_UG`
  for more information.

  note: H5DOread_chunk() and H5DOwrite_chunk() are not
  supported under parallel and do not support variable length types.

  since: 1.8.11

  </details>

  **C implementation:** [H5DO.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DO.c&lang=en#line-35)

  Source: [H5DO.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DO.c&lang=en#line-21) · [H5DOpublic.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DOpublic.h&lang=en#line-336) · [LMX adapter: document.lm2:52326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52326)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c9990ad43b017f51).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dchunk_iter`](../../docs/core_catalog/bindings/document.lm2#L51709)

  -------------------------------------------------------------------------- H5Dchunk_iter iterates over all chunks in the dataset, calling the user supplied callback with the details of the chunk and the supplied context `op_data.`

  **Result:** \herr_t

  Non-negative on success, negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Dchunk_iter`](../../docs/core_catalog/bindings/document.lm2#L51709):**

  ```lm2
  document\hdf5\hdf5\H5Dchunk_iter(input_dset_id input_dxpl_id input_cb input_op_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Example
  For each chunk, print the allocated chunk size (0 for unallocated chunks).
  H5D_examples.c H5Dchunk_iter_cb
  Iterate over all chunked datasets and chunks in a file.
  H5D_examples.c H5Ovisit_cb

  \callback_note

  -------------------------------------------------------------------------
  Function:    H5Dchunk_iter

  Purpose:     Iterates over all chunks in dataset with given callback and user data.

  Parameters:
  hid_t dset_id;          IN: Chunked dataset ID
  hid_t dxpl_id;          IN: Dataset transfer property list ID
  H5D_chunk_iter_op_t cb  IN: User callback function, called for every chunk.
  void *op_data           IN/OUT: Optional user data passed on to user callback.

  note: Prior to HDF5 1.14.4, the address passed to the callback did not take
  the user block into account.

  since: 1.14.0

  </details>

  **C implementation:** [H5D.c:2437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-2437)

  Source: [H5D.c:2421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-2421) · [H5Dpublic.h:726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-726) · [LMX adapter: document.lm2:51694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51694)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_66864263f89ba23f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dget_chunk_index_type`](../../docs/core_catalog/bindings/document.lm2#L53221)

  **Call shape [`H5Dget_chunk_index_type`](../../docs/core_catalog/bindings/document.lm2#L53221):**

  ```lm2
  document\hdf5\hdf5\H5Dget_chunk_index_type(input_did input_idx_type)
  ```

  **C implementation:** [H5D.c:2177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-2177)

  Source: [H5Dpublic.h:1759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-1759) · [LMX adapter: document.lm2:53214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53214)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e888192cef6e8d64).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dget_chunk_info`](../../docs/core_catalog/bindings/document.lm2#L52065)

  -------------------------------------------------------------------------- H5Dget_chunk_info() retrieves the offset coordinates, offset, filter mask, `filter_mask`, size, `size`, and address addr for the dataset specified by the identifier `dset_id` and the chunk specified by the index `index.` The chunk belongs to a set of chunks in the selection specified by `fspace_id.` If the queried chunk does not exist in the file, the size will be set to 0 and address to #HADDR_UNDEF. The value pointed to by filter_mask will not be modified. `NULL` can be passed in for any `out` parameters.

  **Result:** \herr_t

  **Call shape [`H5Dget_chunk_info`](../../docs/core_catalog/bindings/document.lm2#L52065):**

  ```lm2
  document\hdf5\hdf5\H5Dget_chunk_info(input_dset_id input_fspace_id input_chk_idx input_offset input_filter_mask input_addr input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  chk_idx is the chunk index in the selection. The index value
  may have a value of 0 up to the number of chunks stored in
  the file that has a nonempty intersection with the file
  dataspace selection.

  fspace_id specifies the file dataspace selection.  It is
  intended to take #H5S_ALL to specify the current selection.

  note: Prior to HDF5 1.14.4, the reported address did not take the
  user block into account.

  note: As of 1.10.5, the dataspace intersection is not yet
  supported. Hence, the index is of all the written chunks.

  note: Please be aware that this function currently does not
  support non-trivial selections; thus `fspace_id` has no
  effect. Also, the implementation does not handle the #H5S_ALL
  macro correctly.  As a workaround, an application can get
  the dataspace for the dataset using H5Dget_space() and pass that
  in for `fspace_id.`  This will be fixed in a future release.

  since: 1.10.5

  </details>

  **C implementation:** [H5D.c:2317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-2317)

  Source: [H5Dpublic.h:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-759) · [LMX adapter: document.lm2:52044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52044) · [H5Dpublic.h:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-808) · [LMX adapter: document.lm2:52044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52044)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f69e274a69adfa74).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dget_chunk_info_by_coord`](../../docs/core_catalog/bindings/document.lm2#L54504)

  -------------------------------------------------------------------------- H5Dget_chunk_info_by_coord() retrieves the `filter_mask`, `size`, and `addr` for a chunk in the dataset specified by `dset_id`, using the coordinates specified by `offset.`

  **Result:** \herr_t

  **Call shape [`H5Dget_chunk_info_by_coord`](../../docs/core_catalog/bindings/document.lm2#L54504):**

  ```lm2
  document\hdf5\hdf5\H5Dget_chunk_info_by_coord(input_dset_id input_offset input_filter_mask input_addr input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the queried chunk does not exist in the file, `size` will
  be set to 0, `addr` to `HADDR_UNDEF`, and the buffer \p
  filter_mask will not be modified.

  offset is a pointer to a one-dimensional array with a size
  equal to the dataset's rank. Each element is the logical
  position of the chunk's first element in a dimension.

  note: Prior to HDF5 1.14.4, the reported address did not take the
  user block into account.

  since: 1.10.5

  </details>

  **C implementation:** [H5D.c:2386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-2386)

  Source: [H5Dpublic.h:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-691) · [LMX adapter: document.lm2:54487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54487) · [H5Dpublic.h:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-723) · [LMX adapter: document.lm2:54487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54487)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_56ea129504df02b1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dget_chunk_storage_size`](../../docs/core_catalog/bindings/document.lm2#L54482)

  -------------------------------------------------------------------------- H5Dget_chunk_storage_size() returns the size in bytes allocated in the file for a raw data chunk as specified by its logical `offset` in the dataset `dset_id.` The size is returned in `chunk_nbytes.` It is the size of the compressed data if the chunk is filtered and the size may be zero if no storage is allocated yet for the dataset.

  **Result:** \herr_t

  **Call shape [`H5Dget_chunk_storage_size`](../../docs/core_catalog/bindings/document.lm2#L54482):**

  ```lm2
  document\hdf5\hdf5\H5Dget_chunk_storage_size(input_dset_id input_offset input_chunk_bytes)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.10.2

  </details>

  **C implementation:** [H5D.c:2218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-2218)

  Source: [H5Dpublic.h:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-632) · [LMX adapter: document.lm2:54469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54469) · [H5Dpublic.h:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-655) · [LMX adapter: document.lm2:54469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54469)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f91c20a53d63a804).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dget_num_chunks`](../../docs/core_catalog/bindings/document.lm2#L52215)

  -------------------------------------------------------------------------- H5Dget_num_chunks() retrieves the number of chunks nchunks in a set of selected elements specified by `fspace_id` for a dataset specified by the identifier `dset_id.` If \p fspace_id is #H5S_ALL, the function will retrieve the total number of chunks stored for the dataset.

  **Result:** \herr_t

  **Call shape [`H5Dget_num_chunks`](../../docs/core_catalog/bindings/document.lm2#L52215):**

  ```lm2
  document\hdf5\hdf5\H5Dget_num_chunks(input_dset_id input_fspace_id input_nchunks)
  ```

  <a id="worked-capi_b4f86ceac6ec246b"></a>
  **LMX example · `H5Dget_num_chunks`**

  Check the HDF5 status after `H5Dget_num_chunks`.

  ```lm2
  document\hdf5\hdf5\herr_t: status := document\hdf5\hdf5\H5Dget_num_chunks(dset_id fspace_id nchunks)
  int: failed := status < 0
  ```

  Negative values indicate an error. Zero and positive values pass this check.

  <details>
  <summary>Details from the library documentation</summary>

  fspace_id specifies the file dataspace selection.  It is
  intended to take #H5S_ALL for specifying the current selection.

  note: Please be aware that this function currently does not
  support non-trivial selections, thus `fspace_id` has no
  effect. Also, the implementation does not handle the #H5S_ALL
  macro correctly.  As a workaround, application can get
  the dataspace for the dataset using H5Dget_space() and pass that
  in for `fspace_id.`  This will be fixed in a future release.

  since: 1.10.5

  </details>

  **C implementation:** [H5D.c:2268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-2268)

  Source: [H5Dpublic.h:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-657) · [LMX adapter: document.lm2:52202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52202) · [H5Dpublic.h:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-689) · [LMX adapter: document.lm2:52202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52202)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b4f86ceac6ec246b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dopen1`](../../docs/core_catalog/bindings/document.lm2#L48202)

  -------------------------------------------------------------------------- H5Dopen1() opens an existing dataset for access at the location specified by `loc_id.` `loc_id` may be a file, group, dataset, named datatype or attribute. If an attribute, dataset, or named datatype is specified for loc_id then the dataset will be opened at the location where the attribute, dataset, or named datatype is attached. name is a dataset name and is used to identify the dataset in the file.

  **Result:** \hid_t{dataset}

  \deprecation_note{H5Dopen2() or the macro H5Dopen()}

  Success:    A new dataset ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Dopen1`](../../docs/core_catalog/bindings/document.lm2#L48202):**

  ```lm2
  document\hdf5\hdf5\H5Dopen1(input_loc_id input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A dataset opened with this function should be closed with H5Dclose()
  when the dataset is no longer needed so that resource leaks will not
  develop.

  1.8.0 Function H5Dopen() renamed to H5Dopen1() and deprecated in this release.

  -------------------------------------------------------------------------
  Function:    H5Dopen1

  Purpose:     Finds a dataset named NAME at LOC_ID, opens it, and returns
  its ID. The dataset should be close when the caller is no
  longer interested in it.

  Note:        Deprecated in favor of H5Dopen2

  since: 1.0.0

  </details>

  **C implementation:** [H5Ddeprec.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ddeprec.c&lang=en#line-167)

  Source: [H5Ddeprec.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ddeprec.c&lang=en#line-152) · [H5Dpublic.h:1891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-1891) · [LMX adapter: document.lm2:48177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48177)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f5b154323dc826cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dopen2`](../../docs/core_catalog/bindings/document.lm2#L50066)

  -------------------------------------------------------------------------- H5Dopen2() opens the existing dataset specified by a location identifier and name, `loc_id` and `name`, respectively.

  **Result:** \hid_t{dataset}

  Success:    Object ID of the dataset

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Dopen2`](../../docs/core_catalog/bindings/document.lm2#L50066):**

  ```lm2
  document\hdf5\hdf5\H5Dopen2(input_loc_id input_name input_dapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  loc_id may specify a file, group, dataset, named datatype,
  or attribute.  If an attribute, dataset, or named datatype is
  specified then the dataset will be opened at the location
  where the attribute, dataset, or named datatype is attached.

  -------------------------------------------------------------------------
  Function:    H5Dopen2

  Purpose:     Finds a dataset named NAME at LOC_ID, opens it, and returns
  its ID. The dataset should be close when the caller is no
  longer interested in it.

  Takes a dataset access property list

  since: 1.8.0

  see: H5Dcreate2(), H5Dclose()

  </details>

  **C implementation:** [H5D.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-393)

  Source: [H5D.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-377) · [H5Dpublic.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-397) · [LMX adapter: document.lm2:50052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50052)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ab8b0176e0528d47).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dopen_async`](../../docs/core_catalog/bindings/document.lm2#L45392)

  ------------------------------------------------------------------------- Function: H5Dopen_async

  **Result:** Success:    A group ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Dopen_async`](../../docs/core_catalog/bindings/document.lm2#L45392):**

  ```lm2
  document\hdf5\hdf5\H5Dopen_async(input_app_file input_app_func input_app_line input_loc_id input_name input_dapl_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Asynchronous version of H5Dopen2

  </details>

  **C implementation:** [H5D.c:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-418)

  Source: [H5D.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-407) · [H5Dpublic.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-431) · [LMX adapter: document.lm2:45370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45370)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_da7fba976bad53f7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dread_chunk1`](../../docs/core_catalog/bindings/document.lm2#L52173)

  -------------------------------------------------------------------------- H5Dread_chunk1() reads a raw data chunk as specified by its logical offset `offset` in a chunked dataset `dset_id` from the dataset in the file into the application memory buffer `buf.` The data in `buf` is read directly from the file bypassing the library's internal data transfer pipeline, including filters.

  **Result:** \herr_t

  \deprecation_note{H5Dread_chunk2() or the macro H5Dread_chunk()}

  **Call shape [`H5Dread_chunk1`](../../docs/core_catalog/bindings/document.lm2#L52173):**

  ```lm2
  document\hdf5\hdf5\H5Dread_chunk1(input_dset_id input_dxpl_id input_offset input_filters input_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  offset is an array specifying the logical position of the
  first element of the chunk in the dataset's dataspace. The
  length of the `offset` array must equal the number of dimensions,
  or rank, of the dataspace. The values in `offset` must not exceed
  the dimension limits and must specify a point that falls on
  a dataset chunk boundary.

  The mask `filters` indicates which filters were used when the
  chunk was written. A zero value (all bits 0) indicates that all
  enabled filters are applied on the chunk. A filter is skipped if
  the bit corresponding to the filter's position in the pipeline
  (0 ≤ position < 32) is turned on.

  buf is the memory buffer containing the chunk read from
  the dataset in the file.

  subsec_hldo_direct_chunk_using for more information.

  2.0.0 Function was deprecated

  attention: It is strongly recommended to use H5Dread_chunk2() instead of this
  function due to the potential for memory corruption. During the
  typical usage pattern of this function, the application has no way
  of knowing the size of the chunk on disk, or even a maximum size
  (filters can increase the size of a chunk). The library also has no
  way of knowing the size of `buf`, so there is a potential for the
  library to write past the end of the buffer. The only general way to
  avoid this problem, besides upgrading to H5Dread_chunk2(), is to
  query the chunk size beforehand, which can be expensive.

  attention: Exercise caution when using H5Dread_chunk1() and
  H5Dwrite_chunk(), as they read and write data chunks directly
  in a file. H5Dwrite_chunk() bypasses hyperslab selection, the
  conversion of data from one datatype to another, and the filter
  pipeline to write the chunk. Developers should have experience
  with these processes before using this function. Please see
  note: H5Dread_chunk1() and H5Dwrite_chunk() are currently not supported
  with parallel HDF5 and do not support variable-length datatypes.

  since: 1.10.2

  </details>

  **C implementation:** [H5Ddeprec.c:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ddeprec.c&lang=en#line-352)

  Source: [H5Dpublic.h:1998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-1998) · [LMX adapter: document.lm2:52156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52156) · [H5Dpublic.h:2065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-2065) · [LMX adapter: document.lm2:52156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52156)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8ac616c4cfeaa621).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dread_chunk2`](../../docs/core_catalog/bindings/document.lm2#L52197)

  -------------------------------------------------------------------------- H5Dread_chunk2() reads a raw data chunk as specified by its logical offset `offset` in a chunked dataset `dset_id` from the dataset in the file into the application memory buffer `buf.` The data in `buf` is read directly from the file bypassing the library's internal data transfer pipeline, including filters.

  **Result:** \herr_t

  **Call shape [`H5Dread_chunk2`](../../docs/core_catalog/bindings/document.lm2#L52197):**

  ```lm2
  document\hdf5\hdf5\H5Dread_chunk2(input_dset_id input_dxpl_id input_offset input_filters input_buf input_buf_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  offset is an array specifying the logical position of the
  first element of the chunk in the dataset's dataspace. The
  length of the `offset` array must equal the number of dimensions,
  or rank, of the dataspace. The values in `offset` must not exceed
  the dimension limits and must specify a point that falls on
  a dataset chunk boundary.

  The mask `filters` indicates which filters were used when the
  chunk was written. A zero value (all bits 0) indicates that all
  enabled filters are applied on the chunk. A filter is skipped if
  the bit corresponding to the filter's position in the pipeline
  (0 ≤ position < 32) is turned on.

  buf is the memory buffer containing the chunk read from
  the dataset in the file.

  buf_size must be passed as a pointer to a variable holding the
  allocated size, in bytes, of the memory buffer `buf.` On exit,
  *buf_size is set to the buffer size needed to read the chunk, which
  is the same as the size of the chunk on disk. If the value of
  *buf_size passed in was insufficient to read the entire, chunk, no
  data is read. `buf` may be passed as NULL as long as `*buf_size`
  is 0. `filters` is always set by this function even if the chunk
  was not read.

  subsec_hldo_direct_chunk_using for more information.

  attention: Exercise caution when using H5Dread_chunk2() and
  H5Dwrite_chunk(), as they read and write data chunks directly
  in a file. H5Dwrite_chunk() bypasses hyperslab selection, the
  conversion of data from one datatype to another, and the filter
  pipeline to write the chunk. Developers should have experience
  with these processes before using this function. Please see
  note: H5Dread_chunk2() and H5Dwrite_chunk() are currently not supported
  with parallel HDF5 and do not support variable-length datatypes.

  since: 2.0.0

  </details>

  **C implementation:** [H5D.c:1181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-1181)

  Source: [H5Dpublic.h:1328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-1328) · [LMX adapter: document.lm2:52178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52178) · [H5Dpublic.h:1391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-1391) · [LMX adapter: document.lm2:52178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52178)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ee93ff2a44ad44d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dwrite_chunk`](../../docs/core_catalog/bindings/document.lm2#L52368)

  -------------------------------------------------------------------------- H5Dwrite_chunk() writes a raw data chunk as specified by its logical offset `offset` in a chunked dataset `dset_id` from the application memory buffer `buf` to the dataset in the file. Typically, the data in `buf` is preprocessed in memory by a custom transformation, such as compression. The chunk will bypass the library's internal data transfer pipeline, including filters, and will be written directly to the file. Only one chunk can be written with this function.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Dwrite_chunk`](../../docs/core_catalog/bindings/document.lm2#L52368):**

  ```lm2
  document\hdf5\hdf5\H5Dwrite_chunk(input_dset_id input_dxpl_id input_filters input_offset input_data_size input_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  filters is a mask providing a record of which filters are
  used with the chunk. The default value of the mask is
  zero (0), indicating that all enabled filters are applied. A
  filter is skipped if the bit corresponding to the filter's
  position in the pipeline (0 ≤ position < 32) is turned on.
  This mask is saved with the chunk in the file.

  offset is an array specifying the logical position of the
  first element of the chunk in the dataset's dataspace. The
  length of the offset array must equal the number of dimensions,
  or rank, of the dataspace. The values in offset must not exceed
  the dimension limits and must specify a point that falls on
  a dataset chunk boundary.

  data_size is the size in bytes of the chunk, representing
  the number of bytes to be read from the buffer `buf.` If the
  data chunk has been precompressed, `data_size` should be the
  size of the compressed data.

  buf is the memory buffer containing data to be written to
  the chunk in the file.

  The data in `buf` must encode an entire chunk. Before
  filtering, a chunk always holds every element covered by the
  chunk dimensions, so its size in bytes is the product of the
  chunk dimensions and the datatype size. This is also true of
  partial edge chunks, which extend past the current extent of
  the dataspace: the elements outside the dataspace must still be
  present, and are normally set to the fill value.

  If no filters
  are applied to the chunk, `data_size` must equal the full chunk
  size. If filters are applied, reversing them on `buf` must
  produce exactly the full chunk size. A chunk that encodes only
  the elements inside the dataspace is not a valid chunk.

  H5Dwrite_chunk() does not verify the contents of `buf`, so the
  caller is responsible for meeting these requirements.

  -------------------------------------------------------------------------
  Function:    H5Dwrite_chunk

  Purpose:     Writes an entire chunk to the file directly.

  attention: Exercise caution when using H5Dread_chunk2() and
  H5Dwrite_chunk(), as they read and write data chunks directly
  in a file. H5Dwrite_chunk() bypasses hyperslab selection, the
  conversion of data from one datatype to another, and the filter
  pipeline to write the chunk. Developers should have experience
  with these processes before using this function.

  note: H5Dread_chunk2() and H5Dwrite_chunk() are currently not supported
  with parallel HDF5 and do not support variable-length types.

  since: 1.10.2

  </details>

  **C implementation:** [H5D.c:1491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-1491)

  Source: [H5D.c:1481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-1481) · [H5Dpublic.h:1251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-1251) · [LMX adapter: document.lm2:52349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52349)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_99a557f42e75a702).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5dont_atexit`](../../docs/core_catalog/bindings/document.lm2#L59479)

  ------------------------------------------------------------------------- Function: H5dont_atexit

  **Result:** Success:    non-negative

  Failure:    negative if this function is called more than
  once or if it is called too late.

  -------------------------------------------------------------------------

  **Call shape [`H5dont_atexit`](../../docs/core_catalog/bindings/document.lm2#L59479):**

  ```lm2
  document\hdf5\hdf5\H5dont_atexit()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:    Indicates that the library is not to clean up after itself
  when the application exits by calling exit() or returning
  from main().  This function must be called before any other
  HDF5 function or constant is used or it will have no effect.

  If this function is used then certain memory buffers will not
  be de-allocated nor will open files be flushed automatically.
  The application may still call H5close() explicitly to
  accomplish these things.

  </details>

  **C implementation:** [H5.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=en#line-529)

  Source: [H5.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=en#line-508) · [H5public.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5public.h&lang=en#line-582) · [LMX adapter: document.lm2:59455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-59455)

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

- [`document\hdf5\H5Dfill`](../../docs/core_catalog/bindings/document.lm2#L46625)

  -------------------------------------------------------------------------- H5Dfill() fills the dataspace selection, `space_id`, in memory with the fill value specified in `fill.` If `fill` is NULL, a fill value of 0 (zero) is used.

  **Result:** \herr_t

  **Call shape [`H5Dfill`](../../docs/core_catalog/bindings/document.lm2#L46625):**

  ```lm2
  document\hdf5\hdf5\H5Dfill(input_fill input_fill_type_id input_buf input_buf_type_id input_space_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  fill_type_id specifies the datatype of the fill value.
  buf specifies the buffer in which the fill elements
  will be written. `buf_type_id` specifies the datatype of
  those data elements.

  --------------------------------------------------------------------------
  NAME
  H5Dfill
  PURPOSE
  Fill a selection in memory with a value
  USAGE
  herr_t H5Dfill(fill, fill_type, space, buf, buf_type)
  const void *fill;       IN: Pointer to fill value to use
  hid_t fill_type_id;     IN: Datatype of the fill value
  void *buf;              IN/OUT: Memory buffer to fill selection within
  hid_t buf_type_id;      IN: Datatype of the elements in buffer
  hid_t space_id;         IN: Dataspace describing memory buffer &
  containing selection to use. RETURNS
  Non-negative on success/Negative on failure.

  DESCRIPTION
  Use the selection in the dataspace to fill elements in a memory buffer. GLOBAL VARIABLES
  COMMENTS, BUGS, ASSUMPTIONS
  If "fill" parameter is NULL, use all zeros as fill value
  EXAMPLES
  REVISION LOG
  --------------------------------------------------------------------------

  note: Note that if the fill value datatype differs from the memory
  buffer datatype, the fill value will be converted to the memory
  buffer datatype before filling the selection.

  note: Applications sometimes write data only to portions of an
  allocated dataset. It is often useful in such cases to fill
  the unused space with a known fill value.

  see: H5Pset_fill_value(), H5Pget_fill_value(), H5Pfill_value_defined(),
  H5Pset_fill_time(), H5Pget_fill_time(), H5Pcreate(), H5Dcreate_anon()
  since: 1.6.0

  </details>

  **C implementation:** [H5D.c:1758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-1758)

  Source: [H5D.c:1734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-1734) · [H5Dpublic.h:1457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-1457) · [LMX adapter: document.lm2:46609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46609)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_103bd66a352cb855).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Diterate`](../../docs/core_catalog/bindings/document.lm2#L58208)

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

  **Call shape [`H5Diterate`](../../docs/core_catalog/bindings/document.lm2#L58208):**

  ```lm2
  document\hdf5\hdf5\H5Diterate(input_buf input_type_id input_space_id input_op input_operator_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Diterate

  Purpose: This routine iterates over all the elements selected in a memory
  buffer.  The callback function is called once for each element selected
  in the dataspace.  The selection in the dataspace is modified so
  that any elements already iterated over are removed from the selection
  if the iteration is interrupted (by the H5D_operator_t function
  returning non-zero) in the "middle" of the iteration and may be
  re-started by the user where it left off.

  NOTE: Until "subtracting" elements from a selection is implemented,
  the selection is not modified.

  Parameters:
  void *buf;          IN/OUT: Pointer to the buffer in memory containing
  the elements to iterate over.
  hid_t type_id;      IN: Datatype ID for the elements stored in BUF.
  hid_t space_id;     IN: Dataspace ID for BUF, also contains the
  selection to iterate over.
  H5D_operator_t op; IN: Function pointer to the routine to be
  called for each element in BUF iterated over.
  void *operator_data;    IN/OUT: Pointer to any user-defined data
  associated with the operation.

  Operation information:
  H5D_operator_t is defined as:
  typedef herr_t (*H5D_operator_t)(void *elem, hid_t type_id,
  unsigned ndim, const hsize_t *point, void *operator_data);

  H5D_operator_t parameters:
  void *elem;         IN/OUT: Pointer to the element in memory containing
  the current point.
  hid_t type_id;      IN: Datatype ID for the elements stored in ELEM.
  unsigned ndim;       IN: Number of dimensions for POINT array
  const hsize_t *point; IN: Array containing the location of the element
  within the original dataspace.
  void *operator_data;    IN/OUT: Pointer to any user-defined data
  associated with the operation.

  The return values from an operator are:
  Zero causes the iterator to continue, returning zero when all
  elements have been processed.
  Positive causes the iterator to immediately return that positive
  value, indicating short-circuit success.  The iterator can be
  restarted at the next element.
  Negative causes the iterator to immediately return that value,
  indicating failure. The iterator can be restarted at the next
  element.

  attention: Unlike other HDF5 iterators, this iteration operation cannot
  be restarted at the point of exit; a second H5Diterate()
  call will always restart at the beginning.

  warning: Modifying the selection of `space_id` during iteration
  will lead to undefined behavior.

  \callback_note

  since: 1.10.2

  </details>

  **C implementation:** [H5D.c:1842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-1842)

  Source: [H5D.c:1785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-1785) · [H5Dpublic.h:1394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-1394) · [LMX adapter: document.lm2:58189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58189)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0bc5f03784190de8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dread`](../../docs/core_catalog/bindings/document.lm2#L51984)

  -------------------------------------------------------------------------- H5Dread() reads a dataset, specified by its identifier dset_id, from the file into an application memory buffer \p buf. Data transfer properties are defined by the argument \p dxpl_id. The memory datatype of the (partial) dataset is identified by the identifier `mem_type_id.` The part of the dataset to read is defined by `mem_space_id` and \p file_space_id.

  **Result:** \herr_t

  **Call shape [`H5Dread`](../../docs/core_catalog/bindings/document.lm2#L51984):**

  ```lm2
  document\hdf5\hdf5\H5Dread(input_dset_id input_mem_type_id input_mem_space_id input_file_space_id input_dxpl_id input_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  file_space_id is used to specify only the selection within
  the file dataset's dataspace. Any dataspace specified in \p
  file_space_id is ignored by the library and the dataset's
  dataspace is always used. `file_space_id` can be the constant
  #H5S_ALL, which indicates that the entire file dataspace,
  as defined by the current dimensions of the dataset, is to
  be selected.

  mem_space_id is used to specify both the memory dataspace
  and the selection within that dataspace. `mem_space_id` can
  be the constant #H5S_ALL, in which case the file dataspace is
  used for the memory dataspace and the selection defined with \p
  file_space_id is used for the selection within that dataspace.
  mem_space_id can also be the constant #H5S_BLOCK, which
  indicates that the buffer provided is a single contiguous block
  of memory, with the same # of elements as specified in the
  file_space_id selection, equivalent to a 1-D dataspace
  containing this number of elements and all elements selected.

  The number of elements selected in the memory dataspace \Emph{must}
  be equal to the number of elements selected in the file dataspace.

  The behavior of the library for the various combinations of
  valid dataspace identifiers, #H5S_ALL, and #H5S_BLOCK for the \p
  mem_space_id and the `file_space_id` parameters is described
  below:

  <table>
  <tr>
  <th>mem_space_id</th>
  <th>file_space_id</th>
  <th>Behavior</th>
  </tr>
  <tr>
  <td>valid dataspace ID</td>
  <td>valid dataspace ID</td>
  <td>`mem_space_id` specifies the memory dataspace and the
  selection within it. `file_space_id` specifies the
  selection within the file dataset's dataspace.</td>
  </tr>
  <tr>
  <td>#H5S_ALL</td>
  <td>valid dataspace ID</td>
  <td>The file dataset's dataspace is used for the file
  dataspace and the selection specified with `file_space_id`
  specifies the selection within it. The combination of the
  file dataset's dataspace and the selection from
  file_space_id is used for memory also.</td>
  </tr>
  <tr>
  <td>#H5S_BLOCK</td>
  <td>valid dataspace ID</td>
  <td>The file dataset's dataspace is used for the file
  dataspace and the selection specified with `file_space_id`
  specifies the selection within it. The memory buffer is a
  pointer to a contiguous block of a number of elements equal
  to the number of elements selected in `file_space_id.`</td>
  </tr>
  <tr>
  <td>valid dataspace ID</td>
  <td>#H5S_ALL</td>
  <td>`mem_space_id` specifies the memory dataspace and the
  selection within it. The selection within the file
  dataset's dataspace is set to the "all" selection.</td>
  </tr>
  <tr>
  <td>#H5S_ALL</td>
  <td>#H5S_ALL</td>
  <td>The file dataset's dataspace is used for the memory
  dataspace and the selection within the memory dataspace
  is set to the "all" selection. The selection within the
  file dataset's dataspace is set to the "all" selection.</td>
  </tr>
  <tr>
  <td>#H5S_BLOCK</td>
  <td>#H5S_ALL</td>
  <td>The selection within the file dataset's dataspace is set to
  the "all" selection. The memory buffer is a pointer to a
  contiguous block of a number of elements equal to the number
  of elements in the file dataset's dataspace
  extent.</td>
  </tr>
  </table>

  Example
  H5D_examples.c read

  note: If no storage space was allocated for the dataset
  and a fill value is defined, the returned buffer `buf`
  is filled with the fill value.

  since: 1.0.0

  </details>

  **C implementation:** [H5D.c:1041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-1041)

  Source: [H5Dpublic.h:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-831) · [LMX adapter: document.lm2:51968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51968) · [H5Dpublic.h:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-948) · [LMX adapter: document.lm2:51968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51968)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c8fc3c00ee71a347).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dread_async`](../../docs/core_catalog/bindings/document.lm2#L46072)

  **Call shape [`H5Dread_async`](../../docs/core_catalog/bindings/document.lm2#L46072):**

  ```lm2
  document\hdf5\hdf5\H5Dread_async(input_app_file input_app_func input_app_line input_dset_id input_mem_type_id input_mem_space_id input_file_space_id input_dxpl_id input_buf input_es_id)
  ```

  **C implementation:** [H5D.c:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-1067)

  Source: [H5Dpublic.h:1003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-1003) · [LMX adapter: document.lm2:46048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46048) · [H5Dpublic.h:1770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-1770) · [LMX adapter: document.lm2:46048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46048)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1a9a8602fac331af).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dread_multi`](../../docs/core_catalog/bindings/document.lm2#L59305)

  -------------------------------------------------------------------------- H5Dread_multi() reads data from `count` datasets, whose identifiers are listed in the `dset_id` array, from the file into multiple application memory buffers listed in the `buf` array.

  **Result:** \herr_t

  **Call shape [`H5Dread_multi`](../../docs/core_catalog/bindings/document.lm2#L59305):**

  ```lm2
  document\hdf5\hdf5\H5Dread_multi(input_count input_dset_id input_mem_type_id input_mem_space_id input_file_space_id input_dxpl_id input_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------- H5Dread_multi() reads data from `count` datasets, whose identifiers are listed in the `dset_id` array, from the file into multiple application memory buffers listed in the `buf` array. Data transfer properties are defined by the argument `dxpl_id.` The memory datatypes of each dataset are listed by identifier in the \p mem_type_id array. The parts of each dataset to read are listed by identifier in the `file_space_id` array, and the parts of each application memory buffer to read to are listed by identifier in the mem_space_id array. All array parameters have length `count.`

  This function will produce the same results as `count` calls to
  H5Dread(). Information listed in that function about the specifics
  of its behavior also applies to H5Dread_multi(). By calling
  H5Dread_multi() instead of multiple calls to H5Dread(), however, the
  library can in some cases pass information about the entire I/O
  operation to the file driver, which can improve performance.

  All datasets must be in the same HDF5 file, and each unique dataset
  may only be listed once. If this function is called collectively in
  parallel, each rank must pass exactly the same list of datasets in
  dset_id , though the other parameters may differ.

  since: 1.14.0

  see: H5Dread()

  </details>

  **C implementation:** [H5D.c:1109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-1109)

  Source: [H5Dpublic.h:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-951) · [LMX adapter: document.lm2:59286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-59286) · [H5Dpublic.h:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-994) · [LMX adapter: document.lm2:59286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-59286)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_57f0eec12f5f8042).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dread_multi_async`](../../docs/core_catalog/bindings/document.lm2#L46330)

  **Call shape [`H5Dread_multi_async`](../../docs/core_catalog/bindings/document.lm2#L46330):**

  ```lm2
  document\hdf5\hdf5\H5Dread_multi_async(input_app_file input_app_func input_app_line input_count input_dset_id input_mem_type_id input_mem_space_id input_file_space_id input_dxpl_id input_buf input_es_id)
  ```

  **C implementation:** [H5D.c:1139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-1139)

  Source: [H5Dpublic.h:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-1017) · [LMX adapter: document.lm2:46303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46303) · [H5Dpublic.h:1771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-1771) · [LMX adapter: document.lm2:46303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46303)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c4ed27cdac5ff92b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dvlen_get_buf_size`](../../docs/core_catalog/bindings/document.lm2#L52039)

  -------------------------------------------------------------------------- H5Dvlen_get_buf_size() determines the number of bytes required to store the VL data from the dataset, using \p space_id for the selection in the dataset on disk and the \p type_id for the memory representation of the VL data in memory. size is returned with the number of bytes required to store the VL data in memory.

  **Result:** \herr_t

  **Call shape [`H5Dvlen_get_buf_size`](../../docs/core_catalog/bindings/document.lm2#L52039):**

  ```lm2
  document\hdf5\hdf5\H5Dvlen_get_buf_size(input_dset_id input_type_id input_space_id input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.10.2

  </details>

  **C implementation:** [H5D.c:1889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-1889)

  Source: [H5Dpublic.h:1430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-1430) · [LMX adapter: document.lm2:52025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52025) · [H5Dpublic.h:1455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-1455) · [LMX adapter: document.lm2:52025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52025)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_29bbc2ca4004d2cb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dvlen_reclaim`](../../docs/core_catalog/bindings/document.lm2#L52002)

  -------------------------------------------------------------------------- H5Dvlen_reclaim() reclaims memory buffers created to store VL datatypes.

  **Result:** \herr_t

  \deprecation_note{H5Treclaim()}

  Non-negative on success, negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Dvlen_reclaim`](../../docs/core_catalog/bindings/document.lm2#L52002):**

  ```lm2
  document\hdf5\hdf5\H5Dvlen_reclaim(input_type_id input_space_id input_dxpl_id input_buf)
  ```

  <a id="worked-capi_311b16c29a2c052b"></a>
  **LMX example · `H5Dvlen_reclaim`**

  Check the HDF5 status after `H5Dvlen_reclaim`.

  ```lm2
  document\hdf5\hdf5\herr_t: status := document\hdf5\hdf5\H5Dvlen_reclaim(type_id space_id dxpl_id buf)
  int: failed := status < 0
  ```

  Negative values indicate an error. Zero and positive values pass this check.

  <details>
  <summary>Details from the library documentation</summary>

  The `type_id` must be the datatype stored in the buffer. The \p
  space_id describes the selection for the memory buffer to free the
  VL datatypes within. The `dxpl_id` is the dataset transfer property
  list that was used for the I/O transfer to create the buffer. And
  buf is the pointer to the buffer to be reclaimed.

  The VL structures (`hvl_t`) in the user's buffer are modified to
  zero out the VL information after the memory has been reclaimed.

  If nested VL datatypes were used to create the buffer, this routine
  frees them from the bottom up, releasing all the memory without
  creating memory leaks.

  1.12.0 Function was deprecated

  -------------------------------------------------------------------------
  Function:    H5Dvlen_reclaim

  Purpose: Frees the buffers allocated for storing variable-length data
  in memory.  Only frees the VL data in the selection defined in the
  dataspace.  The dataset transfer property list is required to find the
  correct allocation/free methods for the VL data in the buffer.

  since: 1.2.0

  </details>

  **C implementation:** [H5Ddeprec.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ddeprec.c&lang=en#line-306)

  Source: [H5Ddeprec.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ddeprec.c&lang=en#line-293) · [H5Dpublic.h:1961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-1961) · [LMX adapter: document.lm2:51989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51989)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_311b16c29a2c052b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dwrite`](../../docs/core_catalog/bindings/document.lm2#L51963)

  -------------------------------------------------------------------------- H5Dwrite() writes a (partial) dataset, specified by its identifier `dset_id`, from the application memory buffer \p buf into the file. Data transfer properties are defined by the argument `dxpl_id.` The memory datatype of the (partial) dataset is identified by the identifier `mem_type_id.` The part of the dataset to write is defined by `mem_space_id` and `file_space_id.`

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Dwrite`](../../docs/core_catalog/bindings/document.lm2#L51963):**

  ```lm2
  document\hdf5\hdf5\H5Dwrite(input_dset_id input_mem_type_id input_mem_space_id input_file_space_id input_dxpl_id input_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `mem_type_id` is either a fixed-length or variable-length
  string, it is important to set the string length when defining
  the datatype. String datatypes are derived from #H5T_C_S1
  (or #H5T_FORTRAN_S1 for Fortran codes), which defaults
  to 1 character in size. See H5Tset_size() and Creating
  variable-length string datatypes.

  file_space_id is used to specify only the selection within
  the file dataset's dataspace. Any dataspace specified in \p
  file_space_id is ignored by the library and the dataset's
  dataspace is always used. `file_space_id` can be the constant
  #H5S_ALL, which indicates that the entire file dataspace,
  as defined by the current dimensions of the dataset, is to
  be selected.

  mem_space_id is used to specify both the memory dataspace
  and the selection within that dataspace. `mem_space_id` can be
  the constant #H5S_ALL, in which case the file dataspace is
  used for the memory dataspace and the selection defined with \p
  file_space_id is used for the selection within that dataspace.
  mem_space_id can also be the constant #H5S_BLOCK, which
  indicates that the buffer provided is a single contiguous block
  of memory, with the same # of elements as specified in the
  file_space_id selection, equivalent to a 1-D dataspace
  containing this number of elements and all elements selected.

  The behavior of the library for the various combinations of
  valid dataspace IDs, #H5S_ALL, and #H5S_BLOCK for the \p
  mem_space_id and the `file_space_id` parameters is described
  below:

  <table>
  <tr>
  <th>`mem_space_id`</th>
  <th>`file_space_id`</th>
  <th>Behavior</th>
  </tr>
  <tr>
  <td>valid dataspace ID</td>
  <td>valid dataspace ID</td>
  <td>`mem_space_id` specifies the memory dataspace and the
  selection within it. `file_space_id` specifies the
  selection within the file dataset's dataspace.</td>
  </tr>
  <tr>
  <td>#H5S_ALL</td>
  <td>valid dataspace ID</td>
  <td>The file dataset's dataspace is used for the file
  dataspace and the selection specified with `file_space_id`
  specifies the selection within it. The combination of the
  file dataset's dataspace and the selection from \p
  file_space_id is used for memory also.</td>
  </tr>
  <tr>
  <td>#H5S_BLOCK</td>
  <td>valid dataspace ID</td>
  <td>The file dataset's dataspace is used for the file
  dataspace and the selection specified with `file_space_id`
  specifies the selection within it. The memory buffer is a
  pointer to a contiguous block of a number of elements equal
  to the number of elements selected in `file_space_id.`</td>
  </tr>
  <tr>
  <td>valid dataspace ID</td>
  <td>#H5S_ALL</td>
  <td>`mem_space_id` specifies the memory dataspace and the
  selection within it. The selection within the file
  dataset's dataspace is set to "all" selection.</td>
  </tr>
  <tr>
  <td>#H5S_ALL</td>
  <td>#H5S_ALL</td>
  <td>The file dataset's dataspace is used for the memory
  dataspace and the selection within the memory dataspace is
  set to the "all" selection. The selection within the file
  dataset's dataspace is set to the "all"
  selection.</td>
  </tr>
  <tr>
  <td>#H5S_BLOCK</td>
  <td>#H5S_ALL</td>
  <td>The selection within the file dataset's dataspace is set to
  the "all" selection. The memory buffer is a pointer to a
  contiguous block of a number of elements equal to the number
  of elements in the file dataset's dataspace
  extent.</td>
  </tr>
  </table>
  Setting an "all" selection indicates that the entire dataspace,
  as defined by the current dimensions of a dataspace, will
  be selected. The number of elements selected in the memory
  dataspace must match the number of elements selected in the
  file dataspace.

  dxpl_id can be the constant #H5P_DEFAULT, in which
  case the default data transfer properties are used.

  Writing to a dataset will fail if the HDF5 file was not opened
  with write access permissions.

  If the dataset's space allocation time is set to
  #H5D_ALLOC_TIME_LATE or #H5D_ALLOC_TIME_INCR and the space for
  the dataset has not yet been allocated, that space is allocated
  when the first raw data is written to the dataset. Unused space
  in the dataset will be written with fill values at the same
  time if the dataset's fill time is set to #H5D_FILL_TIME_IFSET
  or #H5D_FILL_TIME_ALLOC.

  \par_compr_note

  Example
  H5D_examples.c update

  -------------------------------------------------------------------------
  Function:    H5Dwrite

  Purpose:     Writes (part of) a DSET from application memory BUF to the
  file. The part of the dataset to write is defined with the
  MEM_SPACE_ID and FILE_SPACE_ID arguments. The data points
  are converted from their current type (MEM_TYPE_ID) to their
  file datatype. Additional miscellaneous data transfer
  properties can be passed to this function with the
  PLIST_ID argument.

  The FILE_SPACE_ID can be the constant H5S_ALL which indicates
  that the entire file dataspace is to be referenced.

  The MEM_SPACE_ID can be the constant H5S_ALL in which case
  the memory dataspace is the same as the file dataspace
  defined when the dataset was created.  The MEM_SPACE_ID can
  also be the constant H5S_BLOCK, which indicates that the
  buffer provided is a single contiguous block of memory, with
  the same # of elements as specified in the FILE_SPACE_ID
  selection.

  The number of elements in the memory dataspace must match
  the number of elements in the file dataspace.

  The PLIST_ID can be the constant H5P_DEFAULT in which
  case the default data transfer properties are used.

  attention: If a dataset's storage layout is 'compact', care must be
  taken when writing data to the dataset in parallel. A compact
  dataset's raw data is cached in memory and may be flushed
  to the file from any of the parallel processes, so parallel
  applications should always attempt to write identical data to
  the dataset from all processes.

  since: 1.0.0

  see: H5Pset_fill_time(), H5Pset_alloc_time()

  </details>

  **C implementation:** [H5D.c:1350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-1350)

  Source: [H5D.c:1317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-1317) · [H5Dpublic.h:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-1025) · [LMX adapter: document.lm2:51946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51946)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_90def09158f4d107).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

  <a id="scenario-more_data_hdf5_dataset"></a>
  **Store an HDF5 dataset**

  Create an HDF5 file with a one-dimensional samples dataset containing three integers. Its dataspace describes array shape, while the file type specifies portable 32-bit integers.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/scientific_formats_hdf5.lm2"

  Hdf5Dataset:
      return: int
      run:
          [1]document\hdf5\hdf5\hsize_t: dimensions := [3]
          [3]int:
              input := [2, 4, 8]
              output
          document\hdf5\hdf5\hid_t: file := document\hdf5\H5Fcreate("samples.h5", Hdf5Native\H5F_ACC_TRUNC(), Hdf5Native\H5P_DEFAULT(), Hdf5Native\H5P_DEFAULT())
          Standard\assert(file >= 0)
          document\hdf5\hdf5\hid_t: space := document\hdf5\H5Screate_simple(1, @dimensions[0], 0)
          Standard\assert(space >= 0)
          document\hdf5\hdf5\hid_t: dataset := document\hdf5\H5Dcreate2(file, "samples", Hdf5Native\H5T_STD_I32LE(), space, Hdf5Native\H5P_DEFAULT(), Hdf5Native\H5P_DEFAULT(), Hdf5Native\H5P_DEFAULT())
          Standard\assert(dataset >= 0)
          Standard\assert(document\hdf5\H5Dwrite(dataset, Hdf5Native\H5T_NATIVE_INT(), Hdf5Native\H5S_ALL(), Hdf5Native\H5S_ALL(), Hdf5Native\H5P_DEFAULT(), @input[0]) >= 0)
          Standard\assert(document\hdf5\H5Dclose(dataset) >= 0 && document\hdf5\H5Sclose(space) >= 0 && document\hdf5\H5Fclose(file) >= 0)
          file := document\hdf5\H5Fopen("samples.h5", Hdf5Native\H5F_ACC_RDONLY(), Hdf5Native\H5P_DEFAULT())
          Standard\assert(file >= 0)
          dataset := document\hdf5\H5Dopen2(file, "samples", Hdf5Native\H5P_DEFAULT())
          Standard\assert(dataset >= 0)
          Standard\assert(document\hdf5\H5Dread(dataset, Hdf5Native\H5T_NATIVE_INT(), Hdf5Native\H5S_ALL(), Hdf5Native\H5S_ALL(), Hdf5Native\H5P_DEFAULT(), @output[0]) >= 0)
          Standard\assert(Standard\memcmp(@input[0], @output[0], 3 * sizeof(input[0])) = 0)
          Standard\assert(document\hdf5\H5Dclose(dataset) >= 0 && document\hdf5\H5Fclose(file) >= 0 && Standard\remove("samples.h5") = 0)
          Standard\puts("HDF5 samples: 2, 4, 8")
          return: 0
  ```

  On reopening, the library converts the stored values to native int and returns 2, 4, 8. Close each handle in ownership order and delete the file.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_hdf5_dataset.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_hdf5_dataset.lm3&lang=en&ref=main#line-1)

- [`document\hdf5\H5Dwrite_async`](../../docs/core_catalog/bindings/document.lm2#L46043)

  ------------------------------------------------------------------------- Function: H5Dwrite_async

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Dwrite_async`](../../docs/core_catalog/bindings/document.lm2#L46043):**

  ```lm2
  document\hdf5\hdf5\H5Dwrite_async(input_app_file input_app_func input_app_line input_dset_id input_mem_type_id input_mem_space_id input_file_space_id input_dxpl_id input_buf input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     For asynchronous VOL with request token

  </details>

  **C implementation:** [H5D.c:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-1376)

  Source: [H5D.c:1366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-1366) · [H5Dpublic.h:1229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-1229) · [LMX adapter: document.lm2:46016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46016)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a3e9487251c6ce12).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dwrite_multi`](../../docs/core_catalog/bindings/document.lm2#L59281)

  -------------------------------------------------------------------------- H5Dwrite_multi() writes data to `count` datasets, whose identifiers are listed in the `dset_id` array, from multiple application memory buffers listed in the `buf` array.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Dwrite_multi`](../../docs/core_catalog/bindings/document.lm2#L59281):**

  ```lm2
  document\hdf5\hdf5\H5Dwrite_multi(input_count input_dset_id input_mem_type_id input_mem_space_id input_file_space_id input_dxpl_id input_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------- H5Dwrite_multi() writes data to `count` datasets, whose identifiers are listed in the `dset_id` array, from multiple application memory buffers listed in the `buf` array. Data transfer properties are defined by the argument `dxpl_id.` The memory datatypes of each dataset are listed by identifier in the `mem_type_id` array. The parts of each dataset to write are listed by identifier in the \p file_space_id array, and the parts of each application memory buffer to write from are listed by identifier in the `mem_space_id` array. All array parameters have length `count.`

  This function will produce the same results as `count` calls to
  H5Dwrite(). Information listed in that function's documentation
  about the specifics of its behaviour also apply to H5Dwrite_multi().
  By calling H5Dwrite_multi() instead of multiple calls to H5Dwrite(),
  however, the library can in some cases pass information about the
  entire I/O operation to the file driver, which can improve
  performance.

  All datasets must be in the same HDF5 file, and each unique dataset
  may only be listed once. If this function is called collectively in
  parallel, each rank must pass exactly the same list of datasets in
  dset_id , though the other parameters may differ.

  -------------------------------------------------------------------------
  Function:	H5Dwrite_multi

  Purpose:	Multi-version of H5Dwrite(), which writes selections from
  application memory BUFs into multiple datasets in a file.

  since: 1.14.0

  see: H5Dwrite()

  </details>

  **C implementation:** [H5D.c:1419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-1419)

  Source: [H5D.c:1408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-1408) · [H5Dpublic.h:1176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-1176) · [LMX adapter: document.lm2:59261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-59261)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_966b54bc358fdcf2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dwrite_multi_async`](../../docs/core_catalog/bindings/document.lm2#L46365)

  ------------------------------------------------------------------------- Function: H5Dwrite_multi_async

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Dwrite_multi_async`](../../docs/core_catalog/bindings/document.lm2#L46365):**

  ```lm2
  document\hdf5\hdf5\H5Dwrite_multi_async(input_app_file input_app_func input_app_line input_count input_dset_id input_mem_type_id input_mem_space_id input_file_space_id input_dxpl_id input_buf input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Asynchronously write dataset elements to multiple
  datasets.

  </details>

  **C implementation:** [H5D.c:1449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-1449)

  Source: [H5D.c:1438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-1438) · [H5Dpublic.h:1243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-1243) · [LMX adapter: document.lm2:46335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46335)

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

- [`document\hdf5\H5Dclose`](../../docs/core_catalog/bindings/document.lm2#L42858)

  ------------------------------------------------------------------------- Function: H5Dclose

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Dclose`](../../docs/core_catalog/bindings/document.lm2#L42858):**

  ```lm2
  document\hdf5\hdf5\H5Dclose(input_dset_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Closes access to a dataset and releases resources used by
  it. It is illegal to subsequently use that same dataset
  ID in calls to other dataset functions.

  </details>

  **C implementation:** [H5D.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-463)

  Source: [H5D.c:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-451) · [H5Dpublic.h:1742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-1742) · [LMX adapter: document.lm2:42850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42850)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6febc02ca9f8a542).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dclose_async`](../../docs/core_catalog/bindings/document.lm2#L45742)

  ------------------------------------------------------------------------- Function: H5Dclose_async

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Dclose_async`](../../docs/core_catalog/bindings/document.lm2#L45742):**

  ```lm2
  document\hdf5\hdf5\H5Dclose_async(input_app_file input_app_func input_app_line input_dset_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Asynchronous version of H5Dclose

  </details>

  **C implementation:** [H5D.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-493)

  Source: [H5D.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-483) · [H5Dpublic.h:1750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-1750) · [LMX adapter: document.lm2:45725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45725)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fc1bcb2841a922a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dcreate1`](../../docs/core_catalog/bindings/document.lm2#L50432)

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

  **Call shape [`H5Dcreate1`](../../docs/core_catalog/bindings/document.lm2#L50432):**

  ```lm2
  document\hdf5\hdf5\H5Dcreate1(input_loc_id input_name input_type_id input_space_id input_dcpl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  name can be a relative path based at `loc_id` or an absolute
  path from the root of the file. Use of this function requires that
  any intermediate groups specified in the path already exist.

  The dataset's datatype and dataspace are specified by `type_id` and
  space_id, respectively. These are the datatype and dataspace of
  the dataset as it will exist in the file, which may differ from the
  datatype and dataspace in application memory.

  Names within a group are unique: H5Dcreate1() will return an error
  if a link with the name specified in name already exists at the
  location specified in `loc_id.`

  As is the case for any object in a group, the length of a dataset
  name is not limited.

  dcpl_id is an #H5P_DATASET_CREATE property list created with \p
  H5Dcreate1() and initialized with various property list functions
  described in Property List Interface.

  H5Dcreate() and H5Dcreate_anon() return an error if the dataset's
  datatype includes a variable-length (VL) datatype and the fill value
  is undefined, i.e., set to `NULL` in the dataset creation property
  list. Such a VL datatype may be directly included, indirectly
  included as part of a compound or array datatype, or indirectly
  included as part of a nested compound or array datatype.

  H5Dcreate() and H5Dcreate_anon() return a dataset identifier for
  success or a negative value for failure. The dataset identifier
  should eventually be closed by calling H5Dclose() to release the
  resources it uses.

  See H5Dcreate_anon() for a discussion of the differences between
  H5Dcreate() and H5Dcreate_anon().

  The HDF5 library provides flexible means of specifying a fill value,
  of specifying when space will be allocated for a dataset, and of
  specifying when fill values will be written to a dataset.

  1.8.0 Function H5Dcreate() renamed to H5Dcreate1() and deprecated in this release.

  -------------------------------------------------------------------------
  Function:    H5Dcreate1

  Purpose:     Creates a new dataset named NAME at LOC_ID, opens the
  dataset for access, and associates with that dataset constant
  and initial persistent properties including the type of each
  datapoint as stored in the file (TYPE_ID), the size of the
  dataset (SPACE_ID), and other initial miscellaneous
  properties (DCPL_ID).

  All arguments are copied into the dataset, so the caller is
  allowed to derive new types, data spaces, and creation
  parameters from the old ones and reuse them in calls to
  create other datasets.

  since: 1.0.0

  see: H5Dopen2(), H5Dclose(), H5Tset_size()

  </details>

  **C implementation:** [H5Ddeprec.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ddeprec.c&lang=en#line-98)

  Source: [H5Ddeprec.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ddeprec.c&lang=en#line-71) · [H5Dpublic.h:1822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-1822) · [LMX adapter: document.lm2:50412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50412)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a91500c86416c558).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dcreate2`](../../docs/core_catalog/bindings/document.lm2#L50527)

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

  **Call shape [`H5Dcreate2`](../../docs/core_catalog/bindings/document.lm2#L50527):**

  ```lm2
  document\hdf5\hdf5\H5Dcreate2(input_loc_id input_name input_type_id input_space_id input_lcpl_id input_dcpl_id input_dapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  loc_id may specify a file, group, dataset, named datatype,
  or attribute.  If an attribute, dataset, or named datatype is
  specified, then the dataset will be created at the location
  where the attribute, dataset, or named datatype is attached.

  name may be either an absolute path in the file or a relative
  path from `loc_id` naming the dataset.

  If `dtype_id` is a committed datatype, and if the file location
  associated with the committed datatype is different from the
  file location where the dataset will be created, the datatype
  is copied and converted to a transient type.

  The link creation property list, `lcpl_id`, governs the creation
  of the link(s) by which the new dataset is accessed and the
  creation of any intermediate groups that may be missing.

  The datatype and dataspace properties and the dataset creation
  and access property lists are attached to the dataset, so the
  caller may derive new datatypes, dataspaces, and creation and
  access properties from the old ones and reuse them in calls to
  create additional datasets.  Once created, the dataset can be
  read from or written to. Reading data from a dataset that was
  not previously written, the HDF5 library will return default
  or user-defined fill values.

  Example
  H5D_examples.c create

  -------------------------------------------------------------------------
  Function:    H5Dcreate2

  Purpose:     Creates a new dataset named NAME at LOC_ID, opens the
  dataset for access, and associates with that dataset constant
  and initial persistent properties including the type of each
  datapoint as stored in the file (TYPE_ID), the size of the
  dataset (SPACE_ID), and other initial miscellaneous
  properties (DCPL_ID).

  All arguments are copied into the dataset, so the caller is
  allowed to derive new types, dataspaces, and creation
  parameters from the old ones and reuse them in calls to
  create other datasets.

  since: 1.8.0

  see: H5Dopen2(), H5Dclose(), H5Tset_size()

  </details>

  **C implementation:** [H5D.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-179)

  Source: [H5D.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-152) · [H5Dpublic.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-281) · [LMX adapter: document.lm2:50505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50505)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_aa81feb52d639e90).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dcreate_anon`](../../docs/core_catalog/bindings/document.lm2#L43343)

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

  **Call shape [`H5Dcreate_anon`](../../docs/core_catalog/bindings/document.lm2#L43343):**

  ```lm2
  document\hdf5\hdf5\H5Dcreate_anon(input_loc_id input_type_id input_space_id input_dcpl_id input_dapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The dataset's datatype and dataspace are specified by
  type_id and `space_id`, respectively. These are the
  datatype and dataspace of the dataset as they will exist in
  the file, which may differ from the datatype and dataspace
  in application memory.

  H5Dcreate_anon() returns a new dataset identifier. Using
  this identifier, the new dataset must be linked into the
  HDF5 file structure with H5Olink() or it will be deleted
  when the file is closed.

  -------------------------------------------------------------------------
  Function:    H5Dcreate_anon

  Purpose:     Creates a new dataset named NAME at LOC_ID, opens the
  dataset for access, and associates with that dataset constant
  and initial persistent properties including the type of each
  datapoint as stored in the file (TYPE_ID), the size of the
  dataset (SPACE_ID), and other initial miscellaneous
  properties (DCPL_ID).

  All arguments are copied into the dataset, so the caller is
  allowed to derive new types, dataspaces, and creation
  parameters from the old ones and reuse them in calls to
  create other datasets.

  The resulting ID should be linked into the file with
  H5Olink or it will be deleted when closed.

  since: 1.8.0

  see: H5Olink(), H5Dcreate()

  </details>

  **C implementation:** [H5D.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-273)

  Source: [H5D.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-240) · [H5Dpublic.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-356) · [LMX adapter: document.lm2:43325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43325)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_01dcc2738ca9c1cb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dcreate_async`](../../docs/core_catalog/bindings/document.lm2#L45207)

  ------------------------------------------------------------------------- Function: H5Dcreate_async

  **Result:** Success:    A dataset ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Dcreate_async`](../../docs/core_catalog/bindings/document.lm2#L45207):**

  ```lm2
  document\hdf5\hdf5\H5Dcreate_async(input_app_file input_app_func input_app_line input_loc_id input_name input_type_id input_space_id input_lcpl_id input_dcpl_id input_dapl_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Asynchronous version of H5Dcreate

  </details>

  **C implementation:** [H5D.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-206)

  Source: [H5D.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-195) · [H5Dpublic.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-348) · [LMX adapter: document.lm2:45181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45181)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_92fb554fc0933dda).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ddebug`](../../docs/core_catalog/bindings/document.lm2#L42865)

  Internal API routines

  **Result:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Ddebug`](../../docs/core_catalog/bindings/document.lm2#L42865):**

  ```lm2
  document\hdf5\hdf5\H5Ddebug(input_dset_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Ddebug

  Purpose:     Prints various information about a dataset.  This function is
  not to be documented in the API at this time.

  </details>

  **C implementation:** [H5Ddbg.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ddbg.c&lang=en#line-63)

  Source: [H5Ddbg.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ddbg.c&lang=en#line-52) · [H5Dpublic.h:1756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-1756) · [LMX adapter: document.lm2:42850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42850)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e61a33257dbe5454).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dextend`](../../docs/core_catalog/bindings/document.lm2#L51580)

  -------------------------------------------------------------------------- H5Dextend() verifies that the dataset is at least of size `size`, extending it if necessary. The length of `size` is the same as that of the dataspace of the dataset being changed.

  **Result:** \herr_t

  \deprecation_note{H5Dset_extent()}

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Dextend`](../../docs/core_catalog/bindings/document.lm2#L51580):**

  ```lm2
  document\hdf5\hdf5\H5Dextend(input_dset_id input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function can be applied to the following datasets:
  Any dataset with unlimited dimensions
  A dataset with fixed dimensions if the current dimension sizes
  are less than the maximum sizes set with `maxdims`
  (see H5Screate_simple())

  Space on disk is immediately allocated for the new dataset extent if
  the dataset's space allocation time is set to
  #H5D_ALLOC_TIME_EARLY. Fill values will be written to the dataset if
  the dataset's fill time is set to #H5D_FILL_TIME_IFSET or
  #H5D_FILL_TIME_ALLOC. (See H5Pset_fill_time() and
  H5Pset_alloc_time().)

  This function ensures that the dataset dimensions are of at least
  the sizes specified in size. The function H5Dset_extent() must be
  used if the dataset dimension sizes are to be reduced.

  1.8.0 Function deprecated in this release. Parameter size
  syntax changed to \TText{const hsize_t size[]} in this release.

  -------------------------------------------------------------------------
  Function:    H5Dextend

  Purpose:     This function makes sure that the dataset is at least of size
  SIZE. The dimensionality of SIZE is the same as the data
  space of the dataset being changed.

  Note:        Deprecated in favor of H5Dset_extent

  since: 1.0.0

  </details>

  **C implementation:** [H5Ddeprec.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ddeprec.c&lang=en#line-222)

  Source: [H5Ddeprec.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ddeprec.c&lang=en#line-208) · [H5Dpublic.h:1921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-1921) · [LMX adapter: document.lm2:51568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51568)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_08f60e28328ff5f7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dflush`](../../docs/core_catalog/bindings/document.lm2#L42873)

  ------------------------------------------------------------------------- Function: H5Dflush

  **Result:** Non-negative on success, negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Dflush`](../../docs/core_catalog/bindings/document.lm2#L42873):**

  ```lm2
  document\hdf5\hdf5\H5Dflush(input_dset_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Flushes all buffers associated with a dataset.

  </details>

  **C implementation:** [H5D.c:2055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-2055)

  Source: [H5D.c:2045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-2045) · [H5Dpublic.h:1594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-1594) · [LMX adapter: document.lm2:42850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42850)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fceb3cc9d2c7b373).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dformat_convert`](../../docs/core_catalog/bindings/document.lm2#L42881)

  ------------------------------------------------------------------------- Function: H5Dformat_convert (Internal)

  **Result:** Non-negative on success, negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Dformat_convert`](../../docs/core_catalog/bindings/document.lm2#L42881):**

  ```lm2
  document\hdf5\hdf5\H5Dformat_convert(input_dset_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     For chunked:
  Convert the chunk indexing type to version 1 B-tree if not
  For compact/contiguous:
  Downgrade layout version to 3 if greater than 3
  For virtual:
  No conversion

  </details>

  **C implementation:** [H5D.c:2139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-2139)

  Source: [H5D.c:2124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-2124) · [H5Dpublic.h:1758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-1758) · [LMX adapter: document.lm2:42850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42850)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6871b91b1aa51b75).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dgather`](../../docs/core_catalog/bindings/document.lm2#L51616)

  -------------------------------------------------------------------------- H5Dgather() retrieves data from a selection within the supplied buffer src_buf and passes it to the supplied callback function op in a contiguous form.

  **Result:** \herr_t

  **Call shape [`H5Dgather`](../../docs/core_catalog/bindings/document.lm2#L51616):**

  ```lm2
  document\hdf5\hdf5\H5Dgather(input_src_space_id input_src_buf input_type_id input_dst_buf_size input_dst_buf input_op input_op_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The dataspace `src_space_id` describes both the dimensions of
  the source buffer and the selection within the source buffer
  to gather data from.

  src_buf must be at least the size of the gathered data, that
  is, the number of elements in the extent of `src_space_id`
  times the size in bytes of `type_id.`

  The datatype `type_id` describes the data in both the source
  and destination buffers. This information is used to calculate
  the element size.

  The data is gathered into `dst_buf`, which needs to be large
  enough to hold all the data if the callback function `op` is
  not provided.

  op is a callback function that handles the gathered data.
  It is optional if `dst_buf` is large enough to hold all of the
  gathered data; required otherwise.

  If no callback function is provided, H5Dgather() simply gathers
  the data into `dst_buf` and returns. If a callback function is
  provided, H5Dgather() repeatedly gathers up to `dst_buf_size`
  bytes to process the serialized data.

  The callback function `op` should process, store, or otherwise,
  make use of the data returned in `dst_buf` before it returns,
  because the buffer will be overwritten unless it is the last
  call to the callback. This function will be repeatedly called
  until all gathered elements have been passed to the callback
  in `dst_buf.` The callback function should return zero (0)
  to indicate success, and a negative value to indicate failure.

  \callback_note

  since: 1.10.2

  </details>

  **C implementation:** [H5D.c:1645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-1645)

  Source: [H5Dpublic.h:1659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-1659) · [LMX adapter: document.lm2:51595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51595) · [H5Dpublic.h:1718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-1718) · [LMX adapter: document.lm2:51595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51595)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_446f4fc0e25fb30e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dget_access_plist`](../../docs/core_catalog/bindings/document.lm2#L42810)

  ------------------------------------------------------------------------- Function: H5Dget_access_plist

  **Result:** Success:    ID for a copy of the dataset access
  property list.  The template should be
  released by calling H5Pclose().

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Dget_access_plist`](../../docs/core_catalog/bindings/document.lm2#L42810):**

  ```lm2
  document\hdf5\hdf5\H5Dget_access_plist(input_dset_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Returns a copy of the dataset access property list.

  Description: H5Dget_access_plist returns the dataset access property
  list identifier of the specified dataset.

  The chunk cache parameters in the returned property lists will be
  those used by the dataset.  If the properties in the file access
  property list were used to determine the dataset's chunk cache
  configuration, then those properties will be present in the
  returned dataset access property list.  If the dataset does not
  use a chunked layout, then the chunk cache properties will be set
  to the default.  The chunk cache properties in the returned list
  are considered to be “set”, and any use of this list will override
  the corresponding properties in the file's file access property
  list.

  All link access properties in the returned list will be set to the
  default values.

  </details>

  **C implementation:** [H5D.c:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-805)

  Source: [H5D.c:774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-774) · [H5Dpublic.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-588) · [LMX adapter: document.lm2:42802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42802)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_daab6f9dd632aff6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L42818)

  ------------------------------------------------------------------------- Function: H5Dget_create_plist

  **Result:** Success:    ID for a copy of the dataset creation
  property list.  The template should be
  released by calling H5P_close().

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Dget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L42818):**

  ```lm2
  document\hdf5\hdf5\H5Dget_create_plist(input_dset_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Returns a copy of the dataset creation property list.

  </details>

  **C implementation:** [H5D.c:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-747)

  Source: [H5D.c:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-733) · [H5Dpublic.h:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-553) · [LMX adapter: document.lm2:42802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42802)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ab20eed975c4a66d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dget_offset`](../../docs/core_catalog/bindings/document.lm2#L42846)

  ------------------------------------------------------------------------- Function: H5Dget_offset

  **Result:** Success:    The address of dataset

  Failure:    HADDR_UNDEF (can also be a valid return value!)

  -------------------------------------------------------------------------

  **Call shape [`H5Dget_offset`](../../docs/core_catalog/bindings/document.lm2#L42846):**

  ```lm2
  document\hdf5\hdf5\H5Dget_offset(input_dset_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Returns the address of dataset in file.

  </details>

  **C implementation:** [H5D.c:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-888)

  Source: [H5D.c:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-876) · [H5Dpublic.h:829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-829) · [LMX adapter: document.lm2:42838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42838)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_409fe26fb32392ad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dget_space`](../../docs/core_catalog/bindings/document.lm2#L42826)

  ------------------------------------------------------------------------- Function: H5Dget_space

  **Result:** Success:    ID for a copy of the dataspace.  The data
  space should be released by calling
  H5Sclose().

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Dget_space`](../../docs/core_catalog/bindings/document.lm2#L42826):**

  ```lm2
  document\hdf5\hdf5\H5Dget_space(input_dset_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Returns a copy of the file dataspace for a dataset.

  </details>

  **C implementation:** [H5D.c:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-597)

  Source: [H5D.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-583) · [H5Dpublic.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-463) · [LMX adapter: document.lm2:42802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42802)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_70fa8944cb0cd9da).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dget_space_async`](../../docs/core_catalog/bindings/document.lm2#L45763)

  ------------------------------------------------------------------------- Function: H5Dget_space_async

  **Result:** Success:    ID for a copy of the dataspace.  The data
  space should be released by calling
  H5Sclose().

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Dget_space_async`](../../docs/core_catalog/bindings/document.lm2#L45763):**

  ```lm2
  document\hdf5\hdf5\H5Dget_space_async(input_app_file input_app_func input_app_line input_dset_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Asynchronous version of H5Dget_space

  </details>

  **C implementation:** [H5D.c:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-625)

  Source: [H5D.c:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-611) · [H5Dpublic.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-471) · [LMX adapter: document.lm2:45746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45746)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_95d39270edf32678).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dget_space_status`](../../docs/core_catalog/bindings/document.lm2#L53316)

  -------------------------------------------------------------------------- H5Dget_space_status() determines whether space has been allocated for the dataset `dset_id.`

  **Result:** \herr_t

  **Call shape [`H5Dget_space_status`](../../docs/core_catalog/bindings/document.lm2#L53316):**

  ```lm2
  document\hdf5\hdf5\H5Dget_space_status(input_dset_id input_allocation)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: \Bold{BUG:} Prior to the HDF5 1.14.0, 1.12.2 and 1.10.9 releases,
  H5Dget_space_status() may return incorrect space allocation status
  values for datasets with filters applied to them. H5Dget_space_status() calculated the space allocation status by
  comparing the sum of the sizes of all the allocated chunks in the
  dataset against the total data size of the dataset, as calculated by
  the number of elements in the dataset's dataspace multiplied by the
  dataset's datatype size.

  If the dataset had any compression filters
  applied to it and the dataset chunks were successfully compressed,
  the sum of the sizes of the allocated dataset chunks would generally
  always be less than the total data size of the dataset, and
  H5Dget_space_status() wouldn't ever return
  `H5D_SPACE_STATUS_ALLOCATED`.

  since: 1.6.0

  </details>

  **C implementation:** [H5D.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-668)

  Source: [H5Dpublic.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-477) · [LMX adapter: document.lm2:53306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53306) · [H5Dpublic.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-508) · [LMX adapter: document.lm2:53306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53306)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c9dd2def1f4998fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dget_storage_size`](../../docs/core_catalog/bindings/document.lm2#L42904)

  -------------------------------------------------------------------------- For contiguous datasets, the returned size equals the current allocated size of the raw data. For unfiltered chunked datasets, the returned size is the number of allocated chunks times the chunk size. For filtered chunked datasets, the returned size is the space required to store the filtered data. For example, if a compression filter is in use, H5Dget_storage_size() will return the total space required to store the compressed chunks.

  **Result:** Success:    The amount of storage space allocated for the
  dataset, not counting meta data. The return
  value may be zero if no data has been stored.

  Failure:    Zero

  -------------------------------------------------------------------------

  **Call shape [`H5Dget_storage_size`](../../docs/core_catalog/bindings/document.lm2#L42904):**

  ```lm2
  document\hdf5\hdf5\H5Dget_storage_size(input_dset_id)
  ```

  <a id="worked-capi_08a1add6458fb598"></a>
  **LMX example · `H5Dget_storage_size`**

  Collect the inputs of `H5Dget_storage_size` in one method description.

  ```lm2
  ReadH5DgetStorageSize:
      document\hdf5\hdf5\hid_t: dset_id
      return: document\hdf5\hdf5\hsize_t
      run:
          return: document\hdf5\hdf5\H5Dget_storage_size(dset_id)
  ```

  Calling `run` yields a `hsize_t` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Dget_storage_size

  Purpose:     Returns the amount of storage that is required for the
  dataset. For chunked datasets this is the number of allocated
  chunks times the chunk size.

  note: Note that H5Dget_storage_size() is not generally an
  appropriate function to use when determining the amount
  of memory required to work with a dataset. In such
  circumstances, you must determine the number of data
  points in a dataset and the size of an individual dataset
  element. H5Sget_simple_extent_npoints() and H5Tget_size()
  can be used to calculate that amount.

  warning: H5Dget_storage_size() does not differentiate between 0 (zero),
  the value returned for the storage size of a dataset
  with no stored values, and 0 (zero), the value returned to
  indicate an error.

  since: 1.2.0

  </details>

  **C implementation:** [H5D.c:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-848)

  Source: [H5D.c:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-832) · [H5Dpublic.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-590) · [LMX adapter: document.lm2:42893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42893)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_08a1add6458fb598).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dget_type`](../../docs/core_catalog/bindings/document.lm2#L42834)

  ------------------------------------------------------------------------- Function: H5Dget_type

  **Result:** Success:    ID for a copy of the datatype. The data
  type should be released by calling
  H5Tclose().

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Dget_type`](../../docs/core_catalog/bindings/document.lm2#L42834):**

  ```lm2
  document\hdf5\hdf5\H5Dget_type(input_dset_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Returns a copy of the file datatype for a dataset.

  </details>

  **C implementation:** [H5D.c:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-706)

  Source: [H5D.c:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-692) · [H5Dpublic.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-530) · [LMX adapter: document.lm2:42802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42802)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_172feab45dbe0796).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Drefresh`](../../docs/core_catalog/bindings/document.lm2#L42889)

  ------------------------------------------------------------------------- Function: H5Drefresh

  **Result:** Non-negative on success, negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Drefresh`](../../docs/core_catalog/bindings/document.lm2#L42889):**

  ```lm2
  document\hdf5\hdf5\H5Drefresh(input_dset_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Refreshes all buffers associated with a dataset.

  </details>

  **C implementation:** [H5D.c:2096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-2096)

  Source: [H5D.c:2086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=en#line-2086) · [H5Dpublic.h:1618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=en#line-1618) · [LMX adapter: document.lm2:42850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42850)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4e926ea0b54ecc35).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)
