# Hierarchical scientific data

Hierarchical scientific data — the HDF5 library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\hdf5`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| HDF5 | [Help](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L39623) | Reading and writing hierarchical datasets, multidimensional arrays and metadata. |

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

| Arguments | Meaning and use |
| --- | --- |
| `obj_id` | An open HDF5 object ID. Loc_id supplies the object relative to which a name is resolved; other IDs directly select a file, dataset, attribute or group. |
| `space_id`, `dims`, `rank` | A dataspace/selection: rank/dims describes shape, and start/stride/count/block defines a hyperslab. Mem_space_id and file_space_id map selected memory and file elements. |
| `sel_iter_id`, `maxdims`, `numpoints`, `startpoint`, `startblock`, `numblocks`, `coord`, `nseq` | Maximum dimensions, point coordinates or a block range. The selection iterator returns offset/length sequences; maxseq/maxelmts bounds one step. |
| `start`, `op`, `stride`, `count`, `block` | Start, stride, count and block give per-axis origin, spacing, block count and block size. Op selects replacement, union or intersection with the existing selection. |
| `spaceid`, `buf`, `space1_id`, `space2_id`, `src_id`, `dst_id`, `nalloc`, `offset` | A dataspace or two spaces to compare/copy. Buf/nalloc is used to serialize the description; elmt_size specifies iterator element size in bytes. |

- [`document\hdf5\H5Sclose`](../../docs/core_catalog/bindings/document.lm2#L42777)

  1.4.0 Fortran subroutine introduced in this release.

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Sclose`](../../docs/core_catalog/bindings/document.lm2#L42777):**

  ```lm2
  document\hdf5\hdf5\H5Sclose(input_space_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Sclose

  Purpose:     Release access to a dataspace object.

  since: 1.0.0

  </details>

  **C implementation:** [H5S.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=en#line-474)

  Source: [H5S.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=en#line-464) · [H5Spublic.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-174) · [LMX adapter: document.lm2:42769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42769)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_78d990f6eeb33c54).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Scombine_hyperslab`](../../docs/core_catalog/bindings/document.lm2#L46529)

  H5Scombine_hyperslab() combines a hyperslab selection specified by `start`, `stride`, `count` and `block` with the current selection for the dataspace `space_id`, creating a new dataspace to return the generated selection. If the current selection is not a hyperslab, it is freed and the hyperslab parameters passed in are combined with the #H5S_SEL_ALL hyperslab (ie. a selection composing the entire current extent). If either `stride` or block is NULL, then it will be set to `1.`

  **Result:** \hid_t{dataspace}

  **Call shape [`H5Scombine_hyperslab`](../../docs/core_catalog/bindings/document.lm2#L46529):**

  ```lm2
  document\hdf5\hdf5\H5Scombine_hyperslab(input_space_id input_op input_start input_stride input_count input_block)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  See H5Sselect_hyperslab() for valid operators (`op`).

  --------------------------------------------------------------------------
  NAME
  H5Scombine_hyperslab
  PURPOSE
  Specify a hyperslab to combine with the current hyperslab selection and
  return a new dataspace with the combined selection as the selection in the
  new dataspace.

  USAGE
  hid_t H5Scombine_hyperslab(dsid, op, start, stride, count, block)
  hid_t dsid;             IN: Dataspace ID of selection to use
  H5S_seloper_t op;       IN: Operation to perform on current selection
  const hsize_t *start;        IN: Offset of start of hyperslab
  const hsize_t *stride;       IN: Hyperslab stride
  const hsize_t *count;        IN: Number of blocks included in hyperslab
  const hsize_t *block;        IN: Size of block in hyperslab
  RETURNS
  Dataspace ID on success / H5I_INVALID_HID on failure
  DESCRIPTION
  Combines a hyperslab selection with the current selection for a dataspace,
  creating a new dataspace to return the generated selection.

  If the current selection is not a hyperslab, it is freed and the hyperslab
  parameters passed in are combined with the H5S_SEL_ALL hyperslab (ie. a
  selection composing the entire current extent). If STRIDE or BLOCK is
  NULL, they are assumed to be set to all '1'. GLOBAL VARIABLES
  COMMENTS, BUGS, ASSUMPTIONS
  EXAMPLES
  REVISION LOG
  --------------------------------------------------------------------------

  since: 1.10.6

  </details>

  **C implementation:** [H5Shyper.c:10667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=en#line-10667)

  Source: [H5Shyper.c:10637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=en#line-10637) · [H5Spublic.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-192) · [LMX adapter: document.lm2:46509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46509)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f7b275027135e0a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Scombine_select`](../../docs/core_catalog/bindings/document.lm2#L46569)

  H5Scombine_select() combines two hyperslab selections space1_id and `space2_id` with an operation, returning a new dataspace with the resulting selection. The dataspace extent from `space1_id` is copied for the dataspace extent of the newly created dataspace.

  **Result:** \hid_t{dataspace}

  **Call shape [`H5Scombine_select`](../../docs/core_catalog/bindings/document.lm2#L46569):**

  ```lm2
  document\hdf5\hdf5\H5Scombine_select(input_space1_id input_op input_space2_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  See H5Sselect_hyperslab() for valid operators (`op`).

  --------------------------------------------------------------------------
  NAME
  H5Scombine_select
  PURPOSE
  Combine two hyperslab selections with an operation, returning a dataspace
  with the resulting selection. USAGE
  hid_t H5Scombine_select(space1, op, space2)
  hid_t space1;           IN: First Dataspace ID
  H5S_seloper_t op;       IN: Selection operation
  hid_t space2;           IN: Second Dataspace ID
  RETURNS
  Dataspace ID on success / H5I_INVALID_HID on failure
  DESCRIPTION
  Combine two existing hyperslab selections with an operation, returning
  a new dataspace with the resulting selection.

  The dataspace extent from
  space1 is copied for the dataspace extent of the newly created dataspace. GLOBAL VARIABLES
  COMMENTS, BUGS, ASSUMPTIONS
  EXAMPLES
  REVISION LOG
  --------------------------------------------------------------------------

  since: 1.10.6

  </details>

  **C implementation:** [H5Shyper.c:10787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=en#line-10787)

  Source: [H5Shyper.c:10764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=en#line-10764) · [H5Spublic.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-223) · [LMX adapter: document.lm2:46556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46556)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1d21b348928b9e05).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Scopy`](../../docs/core_catalog/bindings/document.lm2#L42753)

  1.4.0 Fortran subroutine introduced.

  **Result:** Success:    ID of the new dataspace

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Scopy`](../../docs/core_catalog/bindings/document.lm2#L42753):**

  ```lm2
  document\hdf5\hdf5\H5Scopy(input_space_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Scopy

  Purpose:     Copies a dataspace.

  since: 1.0.0

  </details>

  **C implementation:** [H5S.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=en#line-504)

  Source: [H5S.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=en#line-492) · [H5Spublic.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-247) · [LMX adapter: document.lm2:42745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42745)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_80fd6c12dfd19803).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Screate`](../../docs/core_catalog/bindings/document.lm2#L40859)

  H5Screate() creates a new dataspace of a particular type. Currently supported types are #H5S_SCALAR, #H5S_SIMPLE, and #H5S_NULL.

  **Result:** \hid_t{dataspace}

  **Call shape [`H5Screate`](../../docs/core_catalog/bindings/document.lm2#L40859):**

  ```lm2
  document\hdf5\hdf5\H5Screate(input_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Further dataspace types may be added later.

  A scalar dataspace, #H5S_SCALAR, has a single element, though that
  element may be of a composite datatype, such as a compound or array
  datatype. By convention, the rank of a scalar dataspace is always `0`
  (zero); think of it geometrically as a single, dimensionless point,
  though that point can be composite.

  A simple dataspace, #H5S_SIMPLE, consists of a regular array of elements.

  A null dataspace, #H5S_NULL, has no data elements.

  The dataspace identifier returned by this function can be released with
  H5Sclose() so that resource leaks will not occur.

  1.4.0 Fortran subroutine introduced.

  --------------------------------------------------------------------------
  NAME
  H5Screate
  PURPOSE
  Create empty, typed dataspace
  USAGE
  hid_t  H5Screate(type)
  H5S_type_t  type;           IN: Dataspace type to create
  RETURNS
  Valid dataspace ID on success, negative on failure
  DESCRIPTION
  Creates a new dataspace of a given type.  The extent & selection are
  undefined
  GLOBAL VARIABLES
  COMMENTS, BUGS, ASSUMPTIONS
  EXAMPLES
  REVISION LOG
  --------------------------------------------------------------------------

  since: 1.0.0

  </details>

  **C implementation:** [H5S.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=en#line-371)

  Source: [H5S.c:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=en#line-352) · [H5Spublic.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-266) · [LMX adapter: document.lm2:40851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-40851)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9472f5262db4092c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Screate_simple`](../../docs/core_catalog/bindings/document.lm2#L56739)

  H5Screate_simple() creates a new simple dataspace and opens it for access, returning a dataspace identifier.

  **Result:** \hid_t{dataspace}

  **Call shape [`H5Screate_simple`](../../docs/core_catalog/bindings/document.lm2#L56739):**

  ```lm2
  document\hdf5\hdf5\H5Screate_simple(input_rank input_dims input_maxdims)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  rank is the number of dimensions used in the dataspace.

  dims is a one-dimensional array of size rank specifying the
  size of each dimension of the dataset. `maxdims` is an array of
  the same size specifying the upper limit on the size of each
  dimension.

  Any element of `dims` can be `0` (zero). Note that no data can
  be written to a dataset if the size of any dimension of its current
  dataspace is `0.` This is sometimes a useful initial state for
  a dataset.

  maxdims may be the null pointer, in which case the upper limit
  is the same as `dims.` Otherwise, no element of `maxdims`
  should be smaller than the corresponding element of `dims.`

  If an element of `maxdims` is #H5S_UNLIMITED, the maximum size of
  the corresponding dimension is unlimited.

  Any dataset with an unlimited dimension must also be chunked; see
  H5Pset_chunk(). Similarly, a dataset must be chunked if `dims`
  does not equal `maxdims.`

  The dataspace identifier returned from this function must be
  released with H5Sclose() or resource leaks will occur.

  1.4.0 Fortran subroutine introduced.

  note: Once a dataspace has been created, specific regions or elements in
  the dataspace can be selected and selections can be removed, as well.
  For example, H5Sselect_hyperslab() selects a region in a dataspace and
  H5Sselect_elements() selects array elements in a dataspace. These
  functions are used for subsetting. H5Sselect_none() removes all
  selections from a dataspace and is used in Parallel HDF5 when a process
  does not have or need to write data.

  since: 1.0.0

  </details>

  **C implementation:** [H5S.c:1335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=en#line-1335)

  Source: [H5Spublic.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-298) · [LMX adapter: document.lm2:56728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56728) · [H5Spublic.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-350) · [LMX adapter: document.lm2:56728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56728)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c2d5abe6aea0eeb0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sdecode`](../../docs/core_catalog/bindings/document.lm2#L41519)

  Given an object description of a dataspace in binary in a buffer, H5Sdecode() reconstructs the HDF5 data type object and returns a new object handle for it. The binary description of the object is encoded by H5Sencode(). The user is responsible for passing in the right buffer. The types of dataspace addressed in this function are null, scalar, and simple space. For a simple dataspace, the selection information (for example, hyperslab selection) is also encoded and decoded. A complex dataspace has not been implemented in the library.

  **Result:** \hid_t{dataspace}

  Success:    dataspace ID(non-negative)

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Sdecode`](../../docs/core_catalog/bindings/document.lm2#L41519):**

  ```lm2
  document\hdf5\hdf5\H5Sdecode(input_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Sdecode

  Purpose:     Decode a binary object description of dataspace and
  return a new object handle.

  since: 1.8.0

  </details>

  **C implementation:** [H5S.c:1532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=en#line-1532)

  Source: [H5S.c:1519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=en#line-1519) · [H5Spublic.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-351) · [LMX adapter: document.lm2:41499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-41499)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a855b06ceb90d6bf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sencode1`](../../docs/core_catalog/bindings/document.lm2#L53301)

  Given the data space identifier `obj_id`, H5Sencode1() converts a data space description into binary form in a buffer. Using this binary form in the buffer, a data space object can be reconstructed using H5Sdecode() to return a new object handle (`hid_t`) for this data space.

  **Result:** \herr_t

  Success:	non-negative
  Failure:	negative

  -------------------------------------------------------------------------

  **Call shape [`H5Sencode1`](../../docs/core_catalog/bindings/document.lm2#L53301):**

  ```lm2
  document\hdf5\hdf5\H5Sencode1(input_obj_id input_buf input_nalloc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A preliminary H5Sencode1() call can be made to find out the size
  of the buffer needed. This value is returned as `nalloc.` That
  value can then be assigned to `nalloc` for a second H5Sencode1()
  call, which will retrieve the actual encoded object.

  If the library finds out `nalloc` is not big enough for the
  object, it simply returns the size of the buffer needed through
  nalloc without encoding the provided buffer.

  The types of data space addressed in this function are null,
  scalar, and simple space. For a simple data space, the information
  on the selection, for example, hyperslab selection, is also
  encoded and decoded. A complex data space has not been
  implemented in the library.

  1.12.0 The function H5Sencode() was renamed H5Sencode1() and
  deprecated.

  -------------------------------------------------------------------------
  Function:	H5Sencode1

  Purpose:	Given a dataspace ID, converts the object description
  (including selection) into binary in a buffer.

  deprecated: Deprecated in favor of H5Sencode2()

  since: 1.8.0

  </details>

  **C implementation:** [H5Sdeprec.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sdeprec.c&lang=en#line-82)

  Source: [H5Sdeprec.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sdeprec.c&lang=en#line-70) · [H5Spublic.h:1401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-1401) · [LMX adapter: document.lm2:53286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53286)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_03ed1e4ceab4a1f7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sencode2`](../../docs/core_catalog/bindings/document.lm2#L53351)

  Given the data space identifier `obj_id`, H5Sencode2() converts a data space description into binary form in a buffer. Using this binary form in the buffer, a data space object can be reconstructed with H5Sdecode() to return a new object handle (#hid_t) for this data space.

  **Result:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Sencode2`](../../docs/core_catalog/bindings/document.lm2#L53351):**

  ```lm2
  document\hdf5\hdf5\H5Sencode2(input_obj_id input_buf input_nalloc input_fapl)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A preliminary H5Sencode2() call can be made to determine the
  size of the buffer needed. This value is returned in `nalloc.`
  That value can then be assigned to `nalloc` for a second
  H5Sencode2() call, which will retrieve the actual encoded object.

  If the library determines that `nalloc` is not big enough for the
  object, it simply returns the size of the buffer needed through
  nalloc without encoding the provided buffer.

  The file access property list `fapl_id` is used to control the
  encoding via the `libver_bounds` property (see
  H5Pset_libver_bounds()). If the `libver_bounds` property is missing,
  H5Sencode2() proceeds as if the `libver_bounds` property were set to
  (#H5F_LIBVER_EARLIEST, #H5F_LIBVER_LATEST). (Functionally,
  H5Sencode1() is identical to H5Sencode2() with `libver_bounds` set to
  (#H5F_LIBVER_EARLIEST, #H5F_LIBVER_LATEST).)

  The types of data space that are addressed in this function are
  null, scalar, and simple space. For a simple data space, the
  information on the selection, for example, hyperslab selection,
  is also encoded and decoded. A complex data space has not been
  implemented in the library.

  -------------------------------------------------------------------------
  Function:    H5Sencode2

  Purpose:     Given a dataspace ID, converts the object description
  (including selection) into binary in a buffer.
  The selection will be encoded according to the file
  format setting in the fapl.

  note: Motivation: This function was introduced in HDF5-1.12 as part of the
  H5Sencode() format change to enable 64-bit selection encodings and
  a dataspace selection that is tied to a file. See the `sec_rel_spec_112_feat`
  as well as the \ref_sencode_fmt_change.

  since: 1.12.0

  </details>

  **C implementation:** [H5S.c:1424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=en#line-1424)

  Source: [H5S.c:1410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=en#line-1410) · [H5Spublic.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-375) · [LMX adapter: document.lm2:53334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53334)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d559aba8e881d2ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sextent_copy`](../../docs/core_catalog/bindings/document.lm2#L41883)

  1.4.0 Fortran subroutine was introduced.

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Sextent_copy`](../../docs/core_catalog/bindings/document.lm2#L41883):**

  ```lm2
  document\hdf5\hdf5\H5Sextent_copy(input_dst_id input_src_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Sextent_copy

  Purpose:     Copies a dataspace extent.

  since: 1.0.0

  </details>

  **C implementation:** [H5S.c:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=en#line-542)

  Source: [H5S.c:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=en#line-532) · [H5Spublic.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-427) · [LMX adapter: document.lm2:41873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-41873)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c4b2f5a0fc0e9ce9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sextent_equal`](../../docs/core_catalog/bindings/document.lm2#L42731)

  ------------------------------------------------------------------------- Function: H5Sextent_equal

  **Result:** Success:    true if equal, false if unequal

  Failure:    FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Sextent_equal`](../../docs/core_catalog/bindings/document.lm2#L42731):**

  ```lm2
  document\hdf5\hdf5\H5Sextent_equal(input_space1_id input_space2_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Determines if two dataspace extents are equal.

  </details>

  **C implementation:** [H5S.c:1878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=en#line-1878)

  Source: [H5S.c:1866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=en#line-1866) · [H5Spublic.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-445) · [LMX adapter: document.lm2:42721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42721)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_23ebf0dee9cd3045).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_regular_hyperslab`](../../docs/core_catalog/bindings/document.lm2#L51897)

  H5Sget_regular_hyperslab() takes the dataspace identifier, spaceid, and retrieves the values of `start`, `stride`, count, and `block` for the regular hyperslab selection.

  **Result:** \herr_t

  **Call shape [`H5Sget_regular_hyperslab`](../../docs/core_catalog/bindings/document.lm2#L51897):**

  ```lm2
  document\hdf5\hdf5\H5Sget_regular_hyperslab(input_spaceid input_start input_stride input_count input_block)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A regular hyperslab selection is a hyperslab selection
  described by setting the `offset`, `stride`, `count`, and
  block parameters to the H5Sselect_hyperslab() call. If
  several calls to H5Sselect_hyperslab() are needed, the
  hyperslab selection is irregular.

  See H5Sselect_hyperslab() for descriptions of `offset`,
  stride, `count`, and `block.`

  note: If a hyperslab selection is originally regular, then becomes
  irregular through selection operations, and then becomes regular
  again, the final regular selection may be equivalent but not
  identical to the original regular selection.

  since: 1.10.0

  </details>

  **C implementation:** [H5Shyper.c:12473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=en#line-12473)

  Source: [H5Spublic.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-462) · [LMX adapter: document.lm2:51881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51881) · [H5Spublic.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-496) · [LMX adapter: document.lm2:51881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51881)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a4639dfa3bf2c104).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_select_bounds`](../../docs/core_catalog/bindings/document.lm2#L51876)

  H5Sget_select_bounds() retrieves the coordinates of the bounding box containing the current selection and places them into user-supplied buffers.

  **Result:** \herr_t

  **Call shape [`H5Sget_select_bounds`](../../docs/core_catalog/bindings/document.lm2#L51876):**

  ```lm2
  document\hdf5\hdf5\H5Sget_select_bounds(input_spaceid input_start input_end)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The `start` and `end` buffers must be large enough to hold
  the dataspace rank number of coordinates.

  The bounding box exactly contains the selection. I.e., if a
  2-dimensional element selection is currently defined as containing
  the points (4,5), (6,8), and (10,7), then the bounding box
  will be (4, 5), (10, 8).

  The bounding box calculation includes the current offset of the
  selection within the dataspace extent.

  Calling this function on a `none` selection will fail.

  1.6.0 The `start` and `end` parameters have changed from type
  hsize_t * to `hssize_t` *.
  1.4.0 Fortran subroutine was introduced.

  since: 1.2.0

  </details>

  **C implementation:** [H5Sselect.c:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=en#line-613)

  Source: [H5Spublic.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-498) · [LMX adapter: document.lm2:51863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51863) · [H5Spublic.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-533) · [LMX adapter: document.lm2:51863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51863)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8b682029da92001f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_select_elem_npoints`](../../docs/core_catalog/bindings/document.lm2#L42860)

  -------------------------------------------------------------------------- NAME H5Sget_select_elem_npoints PURPOSE Get the number of points in current element selection USAGE hssize_t H5Sget_select_elem_npoints(dsid) hid_t dsid; IN: Dataspace ID of selection to query RETURNS The number of element points in selection on success, negative on failure DESCRIPTION Returns the number of element points in current selection for dataspace. GLOBAL VARIABLES COMMENTS, BUGS, ASSUMPTIONS EXAMPLES REVISION LOG --------------------------------------------------------------------------

  **Call shape [`H5Sget_select_elem_npoints`](../../docs/core_catalog/bindings/document.lm2#L42860):**

  ```lm2
  document\hdf5\hdf5\H5Sget_select_elem_npoints(input_spaceid)
  ```

  **C implementation:** [H5Spoint.c:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spoint.c&lang=en#line-1001)

  Source: [H5Spoint.c:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spoint.c&lang=en#line-983) · [H5Spublic.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-534) · [LMX adapter: document.lm2:42851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42851)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_dfe8711702771f3c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_select_elem_pointlist`](../../docs/core_catalog/bindings/document.lm2#L51993)

  H5Sget_select_elem_pointlist() returns the list of element points in the current dataspace selection `space_id.` Starting with the `startpoint` in the list of points, `numpoints` points are put into the user's buffer. If the user's buffer fills up before `numpoints` points are inserted, the buffer will contain only as many points as fit.

  **Result:** \herr_t

  **Call shape [`H5Sget_select_elem_pointlist`](../../docs/core_catalog/bindings/document.lm2#L51993):**

  ```lm2
  document\hdf5\hdf5\H5Sget_select_elem_pointlist(input_spaceid input_startpoint input_numpoints input_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The element point coordinates have the same dimensionality
  (rank) as the dataspace they are located within. The list of
  element points is formatted as follows:\n
  \<coordinate\>, followed by\n
  the next coordinate,\n
  etc.\n
  until all of the selected element points have been listed.

  The points are returned in the order they will be iterated
  through when the selection is read/written from/to disk.

  since: 1.2.0

  </details>

  **C implementation:** [H5Spoint.c:1649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spoint.c&lang=en#line-1649)

  Source: [H5Spublic.h:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-561) · [LMX adapter: document.lm2:51977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51977) · [H5Spublic.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-594) · [LMX adapter: document.lm2:51977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51977)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_99f039b108968290).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_select_hyper_blocklist`](../../docs/core_catalog/bindings/document.lm2#L51973)

  H5Sget_select_hyper_blocklist() returns a list of the hyperslab blocks currently selected. Starting with the `startblock`-th block in the list of blocks, `numblocks` blocks are put into the user's buffer. If the user's buffer fills up before `numblocks` blocks are inserted, the buffer will contain only as many blocks as fit.

  **Result:** \herr_t

  **Call shape [`H5Sget_select_hyper_blocklist`](../../docs/core_catalog/bindings/document.lm2#L51973):**

  ```lm2
  document\hdf5\hdf5\H5Sget_select_hyper_blocklist(input_spaceid input_startblock input_numblocks input_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The block coordinates have the same dimensionality (rank) as the
  dataspace they are located within. The list of blocks is
  formatted as follows:\n
  \<"start" coordinate\>, immediately followed by\n
  \<"opposite" corner coordinate\>, followed by\n
  the next "start" and "opposite" coordinates,\n
  etc. until all of the selected blocks have been listed.\n
  No guarantee of any order of the blocks is implied.

  since: 1.2.0

  </details>

  **C implementation:** [H5Shyper.c:4864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=en#line-4864)

  Source: [H5Spublic.h:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-596) · [LMX adapter: document.lm2:51958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51958) · [H5Spublic.h:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-627) · [LMX adapter: document.lm2:51958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51958)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1b8a0befd3b4b76d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_select_hyper_nblocks`](../../docs/core_catalog/bindings/document.lm2#L42869)

  -------------------------------------------------------------------------- NAME H5Sget_select_hyper_nblocks PURPOSE Get the number of hyperslab blocks in current hyperslab selection USAGE hssize_t H5Sget_select_hyper_nblocks(dsid) hid_t dsid; IN: Dataspace ID of selection to query RETURNS The number of hyperslab blocks in selection on success, negative on failure DESCRIPTION Returns the number of hyperslab blocks in current selection for dataspace. GLOBAL VARIABLES COMMENTS, BUGS, ASSUMPTIONS EXAMPLES REVISION LOG --------------------------------------------------------------------------

  **Call shape [`H5Sget_select_hyper_nblocks`](../../docs/core_catalog/bindings/document.lm2#L42869):**

  ```lm2
  document\hdf5\hdf5\H5Sget_select_hyper_nblocks(input_spaceid)
  ```

  **C implementation:** [H5Shyper.c:3503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=en#line-3503)

  Source: [H5Shyper.c:3485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=en#line-3485) · [H5Spublic.h:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-629) · [LMX adapter: document.lm2:42851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42851)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_81516fe56d2ba413).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_select_npoints`](../../docs/core_catalog/bindings/document.lm2#L42875)

  1.4.0 Fortran subroutine introduced in this release.

  **Call shape [`H5Sget_select_npoints`](../../docs/core_catalog/bindings/document.lm2#L42875):**

  ```lm2
  document\hdf5\hdf5\H5Sget_select_npoints(input_spaceid)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  --------------------------------------------------------------------------
  NAME
  H5Sget_select_npoints
  PURPOSE
  Get the number of elements in current selection
  USAGE
  hssize_t H5Sget_select_npoints(dsid)
  hid_t dsid;             IN: Dataspace ID of selection to query
  RETURNS
  Non-negative on success/Negative on failure
  DESCRIPTION
  Returns the number of elements in current selection for dataspace.
  GLOBAL VARIABLES
  COMMENTS, BUGS, ASSUMPTIONS
  EXAMPLES
  REVISION LOG
  --------------------------------------------------------------------------

  since: 1.0.0

  </details>

  **C implementation:** [H5Sselect.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=en#line-374)

  Source: [H5Sselect.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=en#line-356) · [H5Spublic.h:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-646) · [LMX adapter: document.lm2:42851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42851)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a2c02a068cda5ba1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_select_type`](../../docs/core_catalog/bindings/document.lm2#L42831)

  -------------------------------------------------------------------------- NAME H5Sget_select_type PURPOSE Retrieve the type of selection in a dataspace USAGE H5S_sel_type H5Sget_select_type(space_id) hid_t space_id; IN: Dataspace object to query RETURNS Non-negative on success/Negative on failure. Return value is from the set of values in the H5S_sel_type enumerated type. DESCRIPTION This function retrieves the type of selection currently defined for a dataspace. --------------------------------------------------------------------------

  **Call shape [`H5Sget_select_type`](../../docs/core_catalog/bindings/document.lm2#L42831):**

  ```lm2
  document\hdf5\hdf5\H5Sget_select_type(input_spaceid)
  ```

  **C implementation:** [H5Sselect.c:1547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=en#line-1547)

  Source: [H5Sselect.c:1531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=en#line-1531) · [H5Spublic.h:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-666) · [LMX adapter: document.lm2:42822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42822)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6a673b778525bc06).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_simple_extent_dims`](../../docs/core_catalog/bindings/document.lm2#L51859)

  H5Sget_simple_extent_dims() returns the size and maximum sizes of each dimension of a dataspace `space_id` through the `dims` and `maxdims` parameters.

  **Result:** Returns the number of dimensions in the dataspace if successful;
  otherwise returns a negative value.

  **Call shape [`H5Sget_simple_extent_dims`](../../docs/core_catalog/bindings/document.lm2#L51859):**

  ```lm2
  document\hdf5\hdf5\H5Sget_simple_extent_dims(input_space_id input_dims input_maxdims)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Either or both of `dims` and `maxdims` may be NULL.

  If a value in the returned array `maxdims` is #H5S_UNLIMITED (-1),
  the maximum size of that dimension is unlimited.

  1.4.0 Fortran subroutine introduced.

  since: 1.0.0

  </details>

  **C implementation:** [H5S.c:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=en#line-918)

  Source: [H5Spublic.h:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-705) · [LMX adapter: document.lm2:51847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51847) · [H5Spublic.h:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-731) · [LMX adapter: document.lm2:51847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51847)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_64382d68f400784b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_simple_extent_ndims`](../../docs/core_catalog/bindings/document.lm2#L42818)

  1.4.0 Fortran subroutine introduced.

  **Result:** Success:    The number of dimensions in a dataspace.
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Sget_simple_extent_ndims`](../../docs/core_catalog/bindings/document.lm2#L42818):**

  ```lm2
  document\hdf5\hdf5\H5Sget_simple_extent_ndims(input_space_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Sget_simple_extent_ndims

  Purpose:     Determines the dimensionality of a dataspace.

  since: 1.0.0

  </details>

  **C implementation:** [H5S.c:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=en#line-844)

  Source: [H5S.c:833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=en#line-833) · [H5Spublic.h:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-732) · [LMX adapter: document.lm2:42810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42810)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a56b9a8f246aec52).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_simple_extent_npoints`](../../docs/core_catalog/bindings/document.lm2#L42796)

  1.4.0 Fortran subroutine introduced.

  **Result:** Success:    Number of data points in the dataset.
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Sget_simple_extent_npoints`](../../docs/core_catalog/bindings/document.lm2#L42796):**

  ```lm2
  document\hdf5\hdf5\H5Sget_simple_extent_npoints(input_space_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Sget_simple_extent_npoints

  Purpose:     Determines how many data points a dataset extent has.

  since: 1.0.0

  </details>

  **C implementation:** [H5S.c:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=en#line-755)

  Source: [H5S.c:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=en#line-744) · [H5Spublic.h:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-750) · [LMX adapter: document.lm2:42788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42788)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ca1d117fae20616d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_simple_extent_type`](../../docs/core_catalog/bindings/document.lm2#L42765)

  1.4.0 Fortran subroutine was introduced.

  **Result:** Success:    The class of the dataspace object

  Failure:    N5S_NO_CLASS

  -------------------------------------------------------------------------

  **Call shape [`H5Sget_simple_extent_type`](../../docs/core_catalog/bindings/document.lm2#L42765):**

  ```lm2
  document\hdf5\hdf5\H5Sget_simple_extent_type(input_space_id)
  ```

  <a id="worked-capi_27e0aa890a1b54c7"></a>
  **LMX example · `H5Sget_simple_extent_type`**

  Collect the inputs of `H5Sget_simple_extent_type` in one method description.

  ```lm2
  ReadH5SgetSimpleExtentType:
      document\hdf5\hdf5\hid_t: space_id
      return: document\hdf5\hdf5\H5S_class_t
      run:
          return: document\hdf5\hdf5\H5Sget_simple_extent_type(space_id)
  ```

  Calling `run` yields a `H5S_class_t` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Sget_simple_extent_type

  Purpose:     Retrieves the type of extent for a dataspace object

  since: 1.0.0

  </details>

  **C implementation:** [H5S.c:1699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=en#line-1699)

  Source: [H5S.c:1687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=en#line-1687) · [H5Spublic.h:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-769) · [LMX adapter: document.lm2:42757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42757)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_27e0aa890a1b54c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sis_regular_hyperslab`](../../docs/core_catalog/bindings/document.lm2#L42885)

  spaceid, and queries the type of the hyperslab selection.

  **Call shape [`H5Sis_regular_hyperslab`](../../docs/core_catalog/bindings/document.lm2#L42885):**

  ```lm2
  document\hdf5\hdf5\H5Sis_regular_hyperslab(input_spaceid)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A regular hyperslab selection is a hyperslab selection described
  by setting the offset, stride, count, and block parameters for
  a single H5Sselect_hyperslab() call. If several calls to
  H5Sselect_hyperslab() are needed, then the hyperslab selection
  is irregular.

  --------------------------------------------------------------------------
  NAME
  H5Sis_regular_hyperslab
  PURPOSE
  Determine if a hyperslab selection is regular
  USAGE
  htri_t H5Sis_regular_hyperslab(dsid)
  hid_t dsid;             IN: Dataspace ID of hyperslab selection to query
  RETURNS
  true/false for hyperslab selection, FAIL on error or when querying other
  selection types. DESCRIPTION
  If a hyperslab can be represented as a single call to H5Sselect_hyperslab,
  with the H5S_SELECT_SET option, it is regular.

  If the hyperslab selection
  would require multiple calls to H5Sselect_hyperslab, it is irregular. GLOBAL VARIABLES
  COMMENTS, BUGS, ASSUMPTIONS
  EXAMPLES
  REVISION LOG
  --------------------------------------------------------------------------

  since: 1.10.0

  </details>

  **C implementation:** [H5Shyper.c:12427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=en#line-12427)

  Source: [H5Shyper.c:12406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=en#line-12406) · [H5Spublic.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-787) · [LMX adapter: document.lm2:42879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42879)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b39c64de88cc0829).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sis_simple`](../../docs/core_catalog/bindings/document.lm2#L42806)

  1.4.0 Fortran subroutine was introduced.

  **Call shape [`H5Sis_simple`](../../docs/core_catalog/bindings/document.lm2#L42806):**

  ```lm2
  document\hdf5\hdf5\H5Sis_simple(input_space_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  --------------------------------------------------------------------------
  NAME
  H5Sis_simple
  PURPOSE
  Check if a dataspace is simple
  USAGE
  htri_t H5Sis_simple(space_id)
  hid_t space_id;         IN: ID of dataspace object to query
  RETURNS
  true/false/FAIL
  DESCRIPTION
  This function determines the if a dataspace is "simple". ie. if it
  has orthogonal, evenly spaced dimensions.
  --------------------------------------------------------------------------

  since: 1.0.0

  </details>

  **C implementation:** [H5S.c:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=en#line-1164)

  Source: [H5S.c:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=en#line-1149) · [H5Spublic.h:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-809) · [LMX adapter: document.lm2:42800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42800)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_383814e7929d7e5c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Smodify_select`](../../docs/core_catalog/bindings/document.lm2#L46586)

  H5Smodify_select() refines an existing hyperslab selection space1_id with an operation `op`, using a second hyperslab space2_id. The first selection is modified to contain the result of `space1_id` operated on by `space2_id.`

  **Result:** \herr_t

  **Call shape [`H5Smodify_select`](../../docs/core_catalog/bindings/document.lm2#L46586):**

  ```lm2
  document\hdf5\hdf5\H5Smodify_select(input_space1_id input_op input_space2_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  See H5Sselect_hyperslab() for valid operators (`op`).

  --------------------------------------------------------------------------
  NAME
  H5Smodify_select
  PURPOSE
  Refine a hyperslab selection with an operation using a second hyperslab
  to modify it
  USAGE
  herr_t H5Smodify_select(space1, op, space2)
  hid_t space1;           IN/OUT: First Dataspace ID
  H5S_seloper_t op;       IN: Selection operation
  hid_t space2;           IN: Second Dataspace ID
  RETURNS
  Non-negative on success/Negative on failure
  DESCRIPTION
  Refine an existing hyperslab selection with an operation, using a second
  hyperslab.

  The first selection is modified to contain the result of
  space1 operated on by space2. GLOBAL VARIABLES
  COMMENTS, BUGS, ASSUMPTIONS
  EXAMPLES
  REVISION LOG
  --------------------------------------------------------------------------

  since: 1.10.6

  </details>

  **C implementation:** [H5Shyper.c:10917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=en#line-10917)

  Source: [H5Shyper.c:10894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=en#line-10894) · [H5Spublic.h:829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-829) · [LMX adapter: document.lm2:46573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46573)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9331efddb8c28abc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Soffset_simple`](../../docs/core_catalog/bindings/document.lm2#L53833)

  H5Soffset_simple() sets the offset of a simple dataspace space_id. The offset array must be the same number of elements as the number of dimensions for the dataspace. If the offset array is set to NULL, the offset for the dataspace is reset to 0 in all dimensions.

  **Result:** \herr_t

  **Call shape [`H5Soffset_simple`](../../docs/core_catalog/bindings/document.lm2#L53833):**

  ```lm2
  document\hdf5\hdf5\H5Soffset_simple(input_space_id input_offset)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function allows the same shaped selection to be moved to
  different locations within a dataspace without requiring it to
  be redefined.

  1.4.0 Fortran subroutine was introduced.

  --------------------------------------------------------------------------
  NAME
  H5Soffset_simple
  PURPOSE
  Changes the offset of a selection within a simple dataspace extent
  USAGE
  herr_t H5Soffset_simple(space_id, offset)
  hid_t space_id;	        IN: Dataspace object to reset
  const hssize_t *offset; IN: Offset to position the selection at
  RETURNS
  Non-negative on success/Negative on failure
  DESCRIPTION
  This function creates an offset for the selection within an extent, allowing
  the same shaped selection to be moved to different locations within a
  dataspace without requiring it to be re-defined.
  --------------------------------------------------------------------------

  note: Until 1.14.4, setting the offset parameter to NULL was considered
  an error, despite the reference manual stating that it had the
  behavior described above.

  since: 1.0.0

  </details>

  **C implementation:** [H5Sselect.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=en#line-125)

  Source: [H5Sselect.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=en#line-108) · [H5Spublic.h:852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-852) · [LMX adapter: document.lm2:53822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53822)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5726f29806f151c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ssel_iter_close`](../../docs/core_catalog/bindings/document.lm2#L42717)

  H5Ssel_iter_close() closes a dataspace selection iterator specified by `sel_iter_id`, releasing its state.

  **Result:** \herr_t

  **Call shape [`H5Ssel_iter_close`](../../docs/core_catalog/bindings/document.lm2#L42717):**

  ```lm2
  document\hdf5\hdf5\H5Ssel_iter_close(input_sel_iter_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  --------------------------------------------------------------------------
  NAME
  H5Ssel_iter_close
  PURPOSE
  Close a dataspace selection iterator
  USAGE
  herr_t H5Ssel_iter_close(sel_iter_id)
  hid_t   sel_iter_id;  IN: ID of the dataspace selection iterator to close
  RETURNS
  Non-negative on success / Negative on failure
  DESCRIPTION
  Close a dataspace selection iterator, releasing its state.
  PROGRAMMER
  GLOBAL VARIABLES
  COMMENTS, BUGS, ASSUMPTIONS
  EXAMPLES
  REVISION LOG
  --------------------------------------------------------------------------

  since: 1.12.0

  </details>

  **C implementation:** [H5Sselect.c:3152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=en#line-3152)

  Source: [H5Sselect.c:3133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=en#line-3133) · [H5Spublic.h:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-881) · [LMX adapter: document.lm2:42710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42710)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a3cc6e824f4c48df).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ssel_iter_create`](../../docs/core_catalog/bindings/document.lm2#L55902)

  `H5S_SEL_ITER_GET_SEQ_LIST_SORTED` `H5S_SEL_ITER_SHARE_WITH_DATASPACE` H5Ssel_iter_create() creates a selection iterator and initializes it to start at the first element selected in the dataspace.

  **Result:** \hid_t{valid dataspace selection iterator}

  **Call shape [`H5Ssel_iter_create`](../../docs/core_catalog/bindings/document.lm2#L55902):**

  ```lm2
  document\hdf5\hdf5\H5Ssel_iter_create(input_spaceid input_elmt_size input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  --------------------------------------------------------------------------
  NAME
  H5Ssel_iter_create
  PURPOSE
  Create a dataspace selection iterator for a dataspace's selection
  USAGE
  hid_t H5Ssel_iter_create(space,elmt_size,flags)
  hid_t   space;     IN: ID of the dataspace with selection to iterate over
  RETURNS
  Valid dataspace selection iterator ID on success, H5I_INVALID_HID on failure
  DESCRIPTION
  Creates a selection iterator and initializes it to start at the first
  element selected in the dataspace.
  PROGRAMMER
  GLOBAL VARIABLES
  COMMENTS, BUGS, ASSUMPTIONS
  EXAMPLES
  REVISION LOG
  --------------------------------------------------------------------------

  since: 1.12.0

  </details>

  **C implementation:** [H5Sselect.c:2834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=en#line-2834)

  Source: [H5Sselect.c:2814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=en#line-2814) · [H5Spublic.h:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-897) · [LMX adapter: document.lm2:55890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55890)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7a701e47c73a9d0c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ssel_iter_get_seq_list`](../../docs/core_catalog/bindings/document.lm2#L55840)

  H5Ssel_iter_get_seq_list() retrieves a list of offset / length pairs (a list of "sequences") matching the selected elements for an iterator `sel_iter_id`, according to the iteration order for the iterator. The lengths returned are in bytes, not elements.

  **Result:** \herr_t

  **Call shape [`H5Ssel_iter_get_seq_list`](../../docs/core_catalog/bindings/document.lm2#L55840):**

  ```lm2
  document\hdf5\hdf5\H5Ssel_iter_get_seq_list(input_sel_iter_id input_maxseq input_maxelmts input_nseq input_nelmts input_off input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that the iteration order for "all" and "hyperslab"
  selections is row-major (i.e. "C-ordered"), but the iteration
  order for "point" selections is "in order selected", unless the
  #H5S_SEL_ITER_GET_SEQ_LIST_SORTED flag is passed to
  H5Ssel_iter_create() for a point selection.

  maxseq and `maxelmts` specify the most sequences or elements
  possible to place into the `off` and `len` arrays. `nseq` and
  nelmts return the actual number of sequences and elements put
  into the arrays.

  Each call to H5Ssel_iter_get_seq_list() will retrieve the next
  set of sequences for the selection being iterated over.

  The total number of bytes possible to retrieve from a selection
  iterator is the `elmt_size` passed to H5Ssel_iter_create()
  multiplied by the number of elements selected in the dataspace
  the iterator was created from (which can be retrieved with
  H5Sget_select_npoints().  When there are no further sequences of
  elements to retrieve, calls to this routine will set `nseq`
  and `nelmts` to zero.

  since: 1.12.0

  </details>

  **C implementation:** [H5Sselect.c:2916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=en#line-2916)

  Source: [H5Spublic.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-915) · [LMX adapter: document.lm2:55819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55819) · [H5Spublic.h:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-961) · [LMX adapter: document.lm2:55819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55819)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f185b22ff9e9a082).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ssel_iter_reset`](../../docs/core_catalog/bindings/document.lm2#L42706)

  H5Ssel_iter_reset() resets a dataspace selection iterator back to an initial state so that the iterator may be used for iteration once again.

  **Result:** \herr_t

  **Call shape [`H5Ssel_iter_reset`](../../docs/core_catalog/bindings/document.lm2#L42706):**

  ```lm2
  document\hdf5\hdf5\H5Ssel_iter_reset(input_sel_iter_id input_space_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  --------------------------------------------------------------------------
  NAME
  H5Ssel_iter_reset
  PURPOSE
  Resets a dataspace selection iterator back to an initial state. USAGE
  herr_t H5Ssel_iter_reset(sel_iter_id,space_id)
  hid_t   sel_iter_id;  IN: ID of the dataspace selection iterator to
  reset
  hid_t   space_id;     IN: ID of the dataspace with selection to
  iterate over
  RETURNS
  Non-negative on success / Negative on failure
  DESCRIPTION
  Resets a dataspace selection iterator back to an initial state so that
  the iterator may be used for iteration once again.

  GLOBAL VARIABLES
  COMMENTS, BUGS, ASSUMPTIONS
  EXAMPLES
  REVISION LOG
  --------------------------------------------------------------------------

  since: 1.12.1

  </details>

  **C implementation:** [H5Sselect.c:3047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=en#line-3047)

  Source: [H5Sselect.c:3025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=en#line-3025) · [H5Spublic.h:963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-963) · [LMX adapter: document.lm2:42696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42696)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_89753ec61e4e2262).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sselect_adjust`](../../docs/core_catalog/bindings/document.lm2#L53846)

  H5Sselect_adjust() shifts a dataspace selection by a specified logical offset within the dataspace extent.

  **Result:** \herr_t

  **Call shape [`H5Sselect_adjust`](../../docs/core_catalog/bindings/document.lm2#L53846):**

  ```lm2
  document\hdf5\hdf5\H5Sselect_adjust(input_spaceid input_offset)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  --------------------------------------------------------------------------
  NAME
  H5Sselect_adjust
  PURPOSE
  Adjust a selection by subtracting an offset
  USAGE
  herr_t H5Sselect_adjust_u(space_id, offset)
  hid_t space_id;        IN: ID of dataspace to adjust
  const hsize_t *offset; IN: Offset to subtract
  RETURNS
  Non-negative on success, negative on failure
  DESCRIPTION
  Moves a selection by subtracting an offset from it.
  GLOBAL VARIABLES
  COMMENTS, BUGS, ASSUMPTIONS
  EXAMPLES
  REVISION LOG
  --------------------------------------------------------------------------

  note: This can be useful for VOL developers to implement chunked datasets.

  since: 1.10.6

  </details>

  **C implementation:** [H5Sselect.c:1000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=en#line-1000)

  Source: [H5Sselect.c:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=en#line-981) · [H5Spublic.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-983) · [LMX adapter: document.lm2:53837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53837)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8a6ed12b759487fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sselect_all`](../../docs/core_catalog/bindings/document.lm2#L42841)

  dspace_id.

  **Call shape [`H5Sselect_all`](../../docs/core_catalog/bindings/document.lm2#L42841):**

  ```lm2
  document\hdf5\hdf5\H5Sselect_all(input_spaceid)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  More specifically, H5Sselect_all() sets the selection type to
  #H5S_SEL_ALL, which specifies the entire dataspace anywhere it
  is applied.

  --------------------------------------------------------------------------
  NAME
  H5Sselect_all
  PURPOSE
  Specify the entire extent is selected
  USAGE
  herr_t H5Sselect_all(dsid)
  hid_t dsid;             IN: Dataspace ID of selection to modify
  RETURNS
  Non-negative on success/Negative on failure
  DESCRIPTION
  This function selects the entire extent for a dataspace.
  GLOBAL VARIABLES
  COMMENTS, BUGS, ASSUMPTIONS
  EXAMPLES
  REVISION LOG
  --------------------------------------------------------------------------

  since: 1.0.0

  </details>

  **C implementation:** [H5Sall.c:1159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sall.c&lang=en#line-1159)

  Source: [H5Sall.c:1141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sall.c&lang=en#line-1141) · [H5Spublic.h:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-1001) · [LMX adapter: document.lm2:42835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42835)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_470224b972a5ca75).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sselect_copy`](../../docs/core_catalog/bindings/document.lm2#L41892)

  -------------------------------------------------------------------------- NAME H5Sselect_copy PURPOSE Copy a selection from one dataspace to another USAGE herr_t H5Sselect_copy(dst, src) hid_t dst; OUT: ID of the destination dataspace hid_t src; IN: ID of the source dataspace

  **Call shape [`H5Sselect_copy`](../../docs/core_catalog/bindings/document.lm2#L41892):**

  ```lm2
  document\hdf5\hdf5\H5Sselect_copy(input_dst_id input_src_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  RETURNS
  Non-negative on success/Negative on failure
  DESCRIPTION
  Copies all the selection information (including offset) from the source
  dataspace to the destination dataspace.

  GLOBAL VARIABLES
  COMMENTS, BUGS, ASSUMPTIONS
  EXAMPLES
  REVISION LOG
  --------------------------------------------------------------------------

  </details>

  **C implementation:** [H5Sselect.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=en#line-171)

  Source: [H5Sselect.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=en#line-149) · [H5Spublic.h:1021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-1021) · [LMX adapter: document.lm2:41873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-41873)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_cae7f2761d4761a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sselect_elements`](../../docs/core_catalog/bindings/document.lm2#L46607)

  H5Sselect_elements() selects array elements to be included in the selection for the `space_id` dataspace. This is referred to as a point selection.

  **Result:** \herr_t

  **Call shape [`H5Sselect_elements`](../../docs/core_catalog/bindings/document.lm2#L46607):**

  ```lm2
  document\hdf5\hdf5\H5Sselect_elements(input_space_id input_op input_num_elem input_coord)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The number of elements selected is set in the `num_elements`
  parameter.

  The `coord` parameter is a pointer to a buffer containing a
  serialized 2-dimensional array of size `num_elements` by the
  rank of the dataspace. The array lists dataset elements in the
  point selection; that is, it's a list of zero-based values
  specifying the coordinates in the dataset of the selected
  elements. The order of the element coordinates in the `coord`
  array specifies the order in which the array elements are
  iterated through when I/O is performed. Duplicate coordinate
  locations are not checked for. See below for examples of the
  mapping between the serialized contents of the buffer and the
  point selection array that it represents.

  The selection operator `op` determines how the new selection
  is to be combined with the previously existing selection for
  the dataspace. The following operators are supported:

  <table>
  <tr>
  <td>#H5S_SELECT_SET</td>
  <td>Replaces the existing selection with the parameters from
  this call. Overlapping blocks are not supported with this
  operator. Adds the new selection to the existing selection.
  </td>
  </tr>
  <tr>
  <td>#H5S_SELECT_APPEND</td>
  <td>Adds the new selection following the last element of the
  existing selection.</td>
  </tr>
  <tr>
  <td>#H5S_SELECT_PREPEND</td>
  <td>Adds the new selection preceding the first element of the
  existing selection.</td>
  </tr>
  </table>

  Mapping the serialized `coord` buffer to a 2-dimensional
  point selection array:
  To illustrate the construction of the contents of the `coord`
  buffer, consider two simple examples: a selection of 5 points in
  a 1-dimensional array and a selection of 3 points in a
  4-dimensional array.

  In the 1D case, we will be selecting five points and a 1D
  dataspace has rank 1, so the selection will be described in a
  5-by-1 array. To select the 1st, 14th, 17th, 23rd and 8th elements
  of the dataset, the selection array would be as follows
  (remembering that point coordinates are zero-based):
  0
  13
  16
  22
  7

  This point selection array will be serialized in the `coord`
  buffer as:
  0 13 16 22 7

  In the 4D case, we will be selecting three points and a 4D
  dataspace has rank 4, so the selection will be described in a
  3-by-4 array. To select the points (1,1,1,1), (14,6,12,18), and
  (8,22,30,22), the point selection array would be as follows:
  0  0  0  0
  13  5 11 17
  7 21 29 21

  This point selection array will be serialized in the `coord`
  buffer as:
  0 0 0 0 13 5 11 17 7 21 29 21

  1.6.4 C coord parameter type changed to `const` hsize_t.
  1.6.4 Fortran `coord` parameter type changed to `INTEGER`(HSIZE_T).

  --------------------------------------------------------------------------
  NAME
  H5Sselect_elements
  PURPOSE
  Specify a series of elements in the dataspace to select
  USAGE
  herr_t H5Sselect_elements(dsid, op, num_elem, coord)
  hid_t dsid;             IN: Dataspace ID of selection to modify
  H5S_seloper_t op;       IN: Operation to perform on current selection
  size_t num_elem;        IN: Number of elements in COORD array.
  const hsize_t *coord;   IN: The location of each element selected
  RETURNS
  Non-negative on success/Negative on failure
  DESCRIPTION
  This function selects array elements to be included in the selection for
  the dataspace.

  The COORD array is a 2-D array of size <dataspace rank>
  by NUM_ELEM (ie. a list of coordinates in the dataspace). The order of
  the element coordinates in the COORD array specifies the order that the
  array elements are iterated through when I/O is performed. Duplicate
  coordinates are not checked for.

  The selection operator, OP, determines
  how the new selection is to be combined with the existing selection for
  the dataspace. Currently, only H5S_SELECT_SET is supported, which replaces
  the existing selection with the one defined in this call. When operators
  other than H5S_SELECT_SET are used to combine a new selection with an
  existing selection, the selection ordering is reset to 'C' array ordering.

  GLOBAL VARIABLES
  COMMENTS, BUGS, ASSUMPTIONS
  EXAMPLES
  REVISION LOG
  --------------------------------------------------------------------------

  since: 1.0.0

  </details>

  **C implementation:** [H5Spoint.c:2458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spoint.c&lang=en#line-2458)

  Source: [H5Spoint.c:2427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spoint.c&lang=en#line-2427) · [H5Spublic.h:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-1039) · [LMX adapter: document.lm2:46591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46591)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fe7457cb56a543ce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sselect_hyperslab`](../../docs/core_catalog/bindings/document.lm2#L46551)

  H5Sselect_hyperslab() selects a hyperslab region to add to the current selected region for the dataspace specified by space_id.

  **Result:** \herr_t

  **Call shape [`H5Sselect_hyperslab`](../../docs/core_catalog/bindings/document.lm2#L46551):**

  ```lm2
  document\hdf5\hdf5\H5Sselect_hyperslab(input_space_id input_op input_start input_stride input_count input_block)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The `start`, `stride`, `count`, and `block` arrays must be the
  same size as the rank of the dataspace. For example, if the
  dataspace is 4-dimensional, each of these parameters must be a
  1-dimensional array of size 4.

  The selection operator `op` determines how the new selection
  is to be combined with the already existing selection for the
  dataspace. The following operators are supported:

  <table>
  <tr>
  <td>#H5S_SELECT_SET</td>
  <td>Replaces the existing selection with the
  parameters from this call. Overlapping blocks
  are not supported with this operator.</td>
  </tr>
  <tr>
  <td>#H5S_SELECT_OR</td>
  <td>Adds the new selection to the existing selection.
  (Binary OR)</td>
  </tr>
  <tr>
  <td>#H5S_SELECT_AND</td>
  <td>Retains only the overlapping portions of the
  new selection and the existing selection.
  (Binary AND)</td>
  </tr>
  <tr>
  <td>#H5S_SELECT_XOR</td>
  <td>Retains only the elements that are members of
  the new selection or the existing selection,
  excluding elements that are members of both
  selections. (Binary exclusive-OR, XOR)
  </td>
  </tr>
  <tr>
  <td>#H5S_SELECT_NOTB</td>
  <td>Retains only elements of the existing selection
  that are not in the new selection.</td>
  </tr>
  <tr>
  <td>#H5S_SELECT_NOTA</td>
  <td>Retains only elements of the new selection that
  are not in the existing selection.</td>
  </tr>
  </table>

  The `start` array specifies the offset of the starting element
  of the specified hyperslab.

  The `stride` array chooses array locations from the dataspace with
  each value in the `stride` array determining how many elements to
  move in each dimension. Setting a value in the `stride` array to
  1 moves to each element in that dimension of the dataspace;
  setting a value of `2` in allocation in the `stride` array moves
  to every other element in that dimension of the dataspace. In
  other words, the `stride` determines the number of elements to
  move from the `start` location in each dimension. Stride values
  of `0` are not allowed. If the `stride` parameter is NULL, a
  contiguous hyperslab is selected (as if each value in the `stride`
  array were set to `1`).

  The `count` array determines how many blocks to select from the
  dataspace, in each dimension.

  The `block` array determines the size of the element block
  selected from the dataspace. If the `block` parameter is set to
  NULL, the block size defaults to a single element in each dimension
  (as if each value in the `block` array were set to `1`).

  For example, consider a 2-dimensional dataspace with hyperslab
  selection settings as follows: the `start` offset is specified as
  [1,1], `stride` is [4,4], `count` is [3,7], and `block` is [2,2].
  In C, these settings will specify a hyperslab consisting of 21
  2x2 blocks of array elements starting with location (1,1) with the
  selected blocks at locations (1,1), (5,1), (9,1), (1,5), (5,5), etc.;
  in Fortran, they will specify a hyperslab consisting of 21 2x2
  blocks of array elements starting with location (2,2), since `start`
  is 0-based indexed, with the selected blocks at
  locations (2,2), (6,2), (10,2), (2,6), (6,6), etc.

  Regions selected with this function call default to C order
  iteration when I/O is performed.

  1.4.0 Fortran subroutine introduced in this release.

  --------------------------------------------------------------------------
  NAME
  H5Sselect_hyperslab
  PURPOSE
  Specify a hyperslab to combine with the current hyperslab selection
  USAGE
  herr_t H5Sselect_hyperslab(dsid, op, start, stride, count, block)
  hid_t dsid;             IN: Dataspace ID of selection to modify
  H5S_seloper_t op;       IN: Operation to perform on current selection
  const hsize_t *start;        IN: Offset of start of hyperslab
  const hsize_t *stride;       IN: Hyperslab stride
  const hsize_t *count;        IN: Number of blocks included in hyperslab
  const hsize_t *block;        IN: Size of block in hyperslab
  RETURNS
  Non-negative on success/Negative on failure
  DESCRIPTION
  Combines a hyperslab selection with the current selection for a dataspace.

  If the current selection is not a hyperslab, it is freed and the hyperslab
  parameters passed in are combined with the H5S_SEL_ALL hyperslab (ie. a
  selection composing the entire current extent). If STRIDE or BLOCK is
  NULL, they are assumed to be set to all '1'. GLOBAL VARIABLES
  COMMENTS, BUGS, ASSUMPTIONS
  EXAMPLES
  REVISION LOG
  --------------------------------------------------------------------------

  since: 1.0.0

  </details>

  **C implementation:** [H5Shyper.c:10344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=en#line-10344)

  Source: [H5Shyper.c:10317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=en#line-10317) · [H5Spublic.h:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-1138) · [LMX adapter: document.lm2:46533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46533)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_35fdb579fa434aac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sselect_intersect_block`](../../docs/core_catalog/bindings/document.lm2#L53754)

  H5Sselect_intersect_block() checks to see if the current selection `space_id` in the dataspace intersects with the block specified by `start` and `end.`

  **Result:** \htri_t

  **Call shape [`H5Sselect_intersect_block`](../../docs/core_catalog/bindings/document.lm2#L53754):**

  ```lm2
  document\hdf5\hdf5\H5Sselect_intersect_block(input_space_id input_start input_end)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  start == `end` value is OK.

  --------------------------------------------------------------------------
  NAME
  H5Sselect_intersect_block
  PURPOSE
  Check if current selection intersects with a block
  USAGE
  htri_t H5Sselect_intersect_block(space_id, start, end)
  hid_t space1_id;         IN: ID of dataspace pointer to compare
  const hsize_t *start;    IN: Starting coordinate of block
  const hsize_t *end;      IN: Opposite ("ending") coordinate of block
  RETURNS
  true / false / FAIL
  DESCRIPTION
  Checks to see if the current selection in the dataspace intersects with
  the block given.

  GLOBAL VARIABLES
  COMMENTS, BUGS, ASSUMPTIONS
  Assumes that start & end block bounds are _inclusive_, so start == end
  value OK. EXAMPLES
  REVISION LOG
  --------------------------------------------------------------------------

  note: Assumes that `start` & `end` block bounds are inclusive, so
  since: 1.10.6

  </details>

  **C implementation:** [H5Sselect.c:2006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=en#line-2006)

  Source: [H5Sselect.c:1983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=en#line-1983) · [H5Spublic.h:1247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-1247) · [LMX adapter: document.lm2:53742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53742)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4c2d7946fb4256db).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sselect_none`](../../docs/core_catalog/bindings/document.lm2#L42847)

  space_id to include no elements.

  **Call shape [`H5Sselect_none`](../../docs/core_catalog/bindings/document.lm2#L42847):**

  ```lm2
  document\hdf5\hdf5\H5Sselect_none(input_spaceid)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  --------------------------------------------------------------------------
  NAME
  H5Sselect_none
  PURPOSE
  Specify that nothing is selected in the extent
  USAGE
  herr_t H5Sselect_none(dsid)
  hid_t dsid;             IN: Dataspace ID of selection to modify
  RETURNS
  Non-negative on success/Negative on failure
  DESCRIPTION
  This function de-selects the entire extent for a dataspace.
  GLOBAL VARIABLES
  COMMENTS, BUGS, ASSUMPTIONS
  EXAMPLES
  REVISION LOG
  --------------------------------------------------------------------------

  since: 1.0.0

  </details>

  **C implementation:** [H5Snone.c:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Snone.c&lang=en#line-1060)

  Source: [H5Snone.c:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Snone.c&lang=en#line-1042) · [H5Spublic.h:1269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-1269) · [LMX adapter: document.lm2:42835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42835)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4b996cfc3a7b767f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sselect_project_intersection`](../../docs/core_catalog/bindings/document.lm2#L42922)

  src_intersect_space_id and `src_space_id` projected from src_space to `dst_space` on success, negative on failure.

  **Call shape [`H5Sselect_project_intersection`](../../docs/core_catalog/bindings/document.lm2#L42922):**

  ```lm2
  document\hdf5\hdf5\H5Sselect_project_intersection(input_src_space_id input_dst_space_id input_src_intersect_space_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Sselect_project_intersection() computes the intersection
  between two dataspace selections and projects that intersection
  into a third selection.This can be useful for VOL developers to
  implement chunked or virtual datasets.

  --------------------------------------------------------------------------
  NAME
  H5Sselect_project_intersection

  PURPOSE
  Projects the intersection of of the selections of src_space_id and
  src_intersect_space_id within the selection of src_space_id as a
  selection within the selection of dst_space_id.

  USAGE
  hid_t H5Sselect_project_intersection(src_space_id,dst_space_d,src_intersect_space_id)
  hid_t src_space_id;         IN: Selection that is mapped to dst_space_id, and intersected with
  src_intersect_space_id hid_t dst_space_id;         IN: Selection that is mapped to src_space_id hid_t
  src_intersect_space_id; IN: Selection whose intersection with src_space_id is projected to dst_space_id to
  obtain the result

  RETURNS
  A dataspace with a selection equal to the intersection of
  src_intersect_space_id and src_space_id projected from src_space to
  dst_space on success, negative on failure.

  DESCRIPTION
  Projects the intersection of of the selections of src_space and
  src_intersect_space within the selection of src_space as a selection
  within the selection of dst_space.  The result is placed in the
  selection of new_space_ptr.

  GLOBAL VARIABLES
  COMMENTS, BUGS, ASSUMPTIONS
  EXAMPLES
  REVISION LOG
  --------------------------------------------------------------------------

  since: 1.10.6

  </details>

  **C implementation:** [H5Sselect.c:2683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=en#line-2683)

  Source: [H5Sselect.c:2650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=en#line-2650) · [H5Spublic.h:1285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-1285) · [LMX adapter: document.lm2:42909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42909)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_80450fca1855570c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sselect_shape_same`](../../docs/core_catalog/bindings/document.lm2#L42741)

  -------------------------------------------------------------------------- NAME H5Sselect_shape_same PURPOSE Check if two selections are the same shape USAGE htri_t H5Sselect_shape_same(space1_id, space2_id) hid_t space1_id; IN: ID of 1st Dataspace pointer to compare hid_t space2_id; IN: ID of 2nd Dataspace pointer to compare RETURNS true/false/FAIL DESCRIPTION Checks to see if the current selection in the dataspaces are the same dimensionality and shape.

  **Call shape [`H5Sselect_shape_same`](../../docs/core_catalog/bindings/document.lm2#L42741):**

  ```lm2
  document\hdf5\hdf5\H5Sselect_shape_same(input_space1_id input_space2_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------- NAME H5Sselect_shape_same PURPOSE Check if two selections are the same shape USAGE htri_t H5Sselect_shape_same(space1_id, space2_id) hid_t space1_id; IN: ID of 1st Dataspace pointer to compare hid_t space2_id; IN: ID of 2nd Dataspace pointer to compare RETURNS true/false/FAIL DESCRIPTION Checks to see if the current selection in the dataspaces are the same dimensionality and shape. This is primarily used for reading the entire selection in one swoop. GLOBAL VARIABLES COMMENTS, BUGS, ASSUMPTIONS EXAMPLES REVISION LOG --------------------------------------------------------------------------

  </details>

  **C implementation:** [H5Sselect.c:1904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=en#line-1904)

  Source: [H5Sselect.c:1883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=en#line-1883) · [H5Spublic.h:1309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-1309) · [LMX adapter: document.lm2:42721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42721)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0ea4eb14e5a5063f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sselect_valid`](../../docs/core_catalog/bindings/document.lm2#L42891)

  space_id is within the extent of the dataspace if the current offset for the dataspace is used.

  **Call shape [`H5Sselect_valid`](../../docs/core_catalog/bindings/document.lm2#L42891):**

  ```lm2
  document\hdf5\hdf5\H5Sselect_valid(input_spaceid)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  1.4.0 Fortran subroutine introduced in this release.

  --------------------------------------------------------------------------
  NAME
  H5Sselect_valid
  PURPOSE
  Check whether the selection fits within the extent, with the current
  offset defined.
  USAGE
  htri_t H5Sselect_valid(dsid)
  hid_t dsid;             IN: Dataspace ID to query
  RETURNS
  true if the selection fits within the extent, false if it does not and
  Negative on an error.
  DESCRIPTION
  Determines if the current selection at the current offset fits within the
  extent for the dataspace.
  GLOBAL VARIABLES
  COMMENTS, BUGS, ASSUMPTIONS
  EXAMPLES
  REVISION LOG
  --------------------------------------------------------------------------

  since: 1.0.0

  </details>

  **C implementation:** [H5Sselect.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=en#line-443)

  Source: [H5Sselect.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=en#line-422) · [H5Spublic.h:1329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-1329) · [LMX adapter: document.lm2:42879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42879)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_30314a405f30a16a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sset_extent_none`](../../docs/core_catalog/bindings/document.lm2#L42784)

  1.10.7, 1.12.1 The function behavior changed. The previous behavior was to set the class to #H5S_NO_CLASS. 1.4.0 Fortran subroutine was introduced.

  **Call shape [`H5Sset_extent_none`](../../docs/core_catalog/bindings/document.lm2#L42784):**

  ```lm2
  document\hdf5\hdf5\H5Sset_extent_none(input_space_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  --------------------------------------------------------------------------
  NAME
  H5Sset_extent_none
  PURPOSE
  Resets the extent of a dataspace back to "none"
  USAGE
  herr_t H5Sset_extent_none(space_id)
  hid_t space_id;         IN: Dataspace object to reset
  RETURNS
  Non-negative on success/Negative on failure
  DESCRIPTION
  This function resets the type of a dataspace to H5S_NULL with no
  extent information stored for the dataspace.
  --------------------------------------------------------------------------

  since: 1.0.0

  </details>

  **C implementation:** [H5S.c:1731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=en#line-1731)

  Source: [H5S.c:1716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=en#line-1716) · [H5Spublic.h:1347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-1347) · [LMX adapter: document.lm2:42769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42769)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_432941369edf0c84).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sset_extent_simple`](../../docs/core_catalog/bindings/document.lm2#L52069)

  H5Sset_extent_simple() sets or resets the size of an existing dataspace.

  **Result:** \herr_t

  **Call shape [`H5Sset_extent_simple`](../../docs/core_catalog/bindings/document.lm2#L52069):**

  ```lm2
  document\hdf5\hdf5\H5Sset_extent_simple(input_space_id input_rank input_dims input_max)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  dims is an array of size `rank` that contains the new size
  of each dimension in the dataspace. `max` is an array of size
  rank that contains the maximum size of each dimension in
  the dataspace.

  Any previous extent is removed from the dataspace, the dataspace
  type is set to #H5S_SIMPLE, and the extent is set as specified.

  1.4.0 Fortran subroutine was introduced.

  since: 1.0.0

  </details>

  **C implementation:** [H5S.c:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=en#line-1208)

  Source: [H5Spublic.h:1366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-1366) · [LMX adapter: document.lm2:52056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52056) · [H5Spublic.h:1392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=en#line-1392) · [LMX adapter: document.lm2:52056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52056)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ec6983e79dbfb335).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5set_free_list_limits`](../../docs/core_catalog/bindings/document.lm2#L43349)

  H5set_free_list_limits() sets size limits on all types of free lists. The HDF5 library uses free lists internally to manage memory. The types of free lists used are as follows: Regular free lists manage memory for single internal data structures. Array free lists manage memory for arrays of internal data structures. Block free lists manage memory for arbitrarily-sized blocks of bytes. Factory free lists manage memory for fixed-size blocks of bytes.

  **Result:** \herr_t

  Success:    non-negative

  Failure:    negative

  -------------------------------------------------------------------------

  **Call shape [`H5set_free_list_limits`](../../docs/core_catalog/bindings/document.lm2#L43349):**

  ```lm2
  document\hdf5\hdf5\H5set_free_list_limits(input_reg_global_lim input_reg_list_lim input_arr_global_lim input_arr_list_lim input_blk_global_lim input_blk_list_lim)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The parameters specify global and per-list limits; for example, \p
  reg_global_limit and `reg_list_limit` limit the accumulated size
  of all regular free lists and the size of each individual regular
  free list, respectively. Therefore, if an application sets a 1Mb
  limit on each of the global lists, up to 4Mb of total storage might
  be allocated, 1Mb for each of the regular, array, block, and
  factory type lists.

  The settings specified for block free lists are duplicated for
  factory free lists. Therefore, increasing the global limit on block
  free lists by x bytes will increase the potential free list memory
  usage by 2x bytes.

  Using a value of -1 for a limit means that no limit is set for the
  specified type of free list.

  1.8.3 Function changed in this release to set factory free list
  memory limits.

  -------------------------------------------------------------------------
  Function:    H5set_free_list_limits

  Purpose:    Sets limits on the different kinds of free lists.  Setting a value
  of -1 for a limit means no limit of that type.  These limits are global
  for the entire library.  Each "global" limit only applies to free lists
  of that type, so if an application sets a limit of 1 MB on each of the
  global lists, up to 3 MB of total storage might be allocated (1MB on
  each of regular, array and block type lists).

  The settings for block free lists are duplicated to factory free lists.
  Factory free list limits cannot be set independently currently.

  Parameters:
  int reg_global_lim;  IN: The limit on all "regular" free list memory used
  int reg_list_lim;    IN: The limit on memory used in each "regular" free list
  int arr_global_lim;  IN: The limit on all "array" free list memory used
  int arr_list_lim;    IN: The limit on memory used in each "array" free list
  int blk_global_lim;  IN: The limit on all "block" free list memory used
  int blk_list_lim;    IN: The limit on memory used in each "block" free list

  since: 1.4.0

  </details>

  **C implementation:** [H5.c:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=en#line-603)

  Source: [H5.c:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=en#line-575) · [H5public.h:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5public.h&lang=en#line-627) · [LMX adapter: document.lm2:43324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43324)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2890725324989596).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

<a id="example-capi_ca1d117fae20616d"></a>
### LMX example · `H5Sget_simple_extent_npoints`

Create a two-dimensional HDF5 dataspace with extents 2 × 3 and pass its identifier.

```lm2
DataPoints:
    document\hdf5\hdf5\hid_t: space
    return: document\hdf5\hdf5\hssize_t
    run:
        return: document\hdf5\hdf5\H5Sget_simple_extent_npoints(space)
```

There are 6 positions. Their number depends on the shape regardless of the type of data stored.

[`H5Sget_simple_extent_npoints`](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ca1d117fae20616d) · [Reference inputs](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lm2#L47) · [Call check](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lm2#L60)

**Practical examples**

- [Store an HDF5 dataset](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#scenario-more_data_hdf5_dataset)

<a id="purpose-attributes"></a>
## Attributes

An attribute attaches a small typed value to an HDF5 object. Open it by name or index for reading or writing, then close the returned identifier.

| Arguments | Meaning and use |
| --- | --- |
| `loc_id`, `attr_id`, `obj_id` | An open HDF5 object ID. Loc_id supplies the object relative to which a name is resolved; other IDs directly select a file, dataset, attribute or group. |
| `obj_name`, `attr_name`, `name`, `old_name`, `new_name` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `type_id`, `dtype_id` | A datatype ID. Mem_type_id describes the in-memory representation separately from a dataset’s stored datatype. |
| `space_id` | A dataspace/selection: rank/dims describes shape, and start/stride/count/block defines a hyperslab. Mem_space_id and file_space_id map selected memory and file elements. |
| `lapl_id`, `aapl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `op_data`, `func`, `ctx` | An iteration/conversion callback and its user state. The callback receives current-object information according to its contract. |
| `idx_type`, `order`, `n`, `buf`, `idx`, `ainfo`, `size` | Index kind, iteration order and position n select an object. An info structure or capacity-bounded buffer receives metadata/name; fields selects requested information. |

- [`document\hdf5\H5Aclose`](../../docs/core_catalog/bindings/document.lm2#L41623)

  attr_id and releases the identifier.

  **Result:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Aclose`](../../docs/core_catalog/bindings/document.lm2#L41623):**

  ```lm2
  document\hdf5\hdf5\H5Aclose(input_attr_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Example
  H5A_examples.c create

  -------------------------------------------------------------------------
  Function:    H5Aclose

  Purpose:     Closes access to an attribute and releases resources used by
  it. It is illegal to subsequently use that same dataset
  ID in calls to other attribute functions.

  since: 1.0.0

  see: H5Acreate(), H5Aopen()

  </details>

  **C implementation:** [H5A.c:2242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-2242)

  Source: [H5A.c:2230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-2230) · [H5Apublic.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-76) · [LMX adapter: document.lm2:41616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-41616)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a0fd26888871d49e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aclose_async`](../../docs/core_catalog/bindings/document.lm2#L44810)

  ------------------------------------------------------------------------- Function: H5Aclose_async

  **Result:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Aclose_async`](../../docs/core_catalog/bindings/document.lm2#L44810):**

  ```lm2
  document\hdf5\hdf5\H5Aclose_async(input_app_file input_app_func input_app_line input_attr_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Asynchronous version of H5Aclose

  </details>

  **C implementation:** [H5A.c:2272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-2272)

  Source: [H5A.c:2262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-2262) · [H5Apublic.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-97) · [LMX adapter: document.lm2:44792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44792)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_71a0162bffe3ebb8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Acreate1`](../../docs/core_catalog/bindings/document.lm2#L49638)

  H5Acreate1() creates an attribute, `name`, which is attached to the object specified by the identifier `loc_id.`

  **Result:** \hid_ti{attribute}

  \deprecation_note{H5Acreate2()}

  \plist_unused{acpl}

  **Call shape [`H5Acreate1`](../../docs/core_catalog/bindings/document.lm2#L49638):**

  ```lm2
  document\hdf5\hdf5\H5Acreate1(input_loc_id input_name input_type_id input_space_id input_acpl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The attribute name, `name`, must be unique for the object.

  The attribute is created with the specified datatype and dataspace,
  type_id and `space_id.`

  1.8.0 The function H5Acreate() was renamed to H5Acreate1() and
  deprecated in this release.

  --------------------------------------------------------------------------
  NAME
  H5Acreate1
  PURPOSE
  Creates an attribute on an object
  USAGE
  hid_t H5Acreate1(loc_id, name, type_id, space_id, acpl_id)
  hid_t loc_id;       IN: Object (dataset or group) to be attached to
  const char *name;   IN: Name of attribute to create
  hid_t type_id;      IN: ID of datatype for attribute
  hid_t space_id;     IN: ID of dataspace for attribute
  hid_t acpl_id;      IN: ID of creation property list (currently not used)
  RETURNS
  Non-negative on success/H5I_INVALID_HID on failure

  DESCRIPTION
  This function creates an attribute which is attached to the object
  specified with 'location_id'.  The name specified with 'name' for each
  attribute for an object must be unique for that object.  The 'type_id'
  and 'space_id' are created with the H5T and H5S interfaces respectively.
  The attribute ID returned from this function must be released with H5Aclose
  or resource leaks will develop.

  NOTE
  Deprecated in favor of H5Acreate2

  --------------------------------------------------------------------------

  since: 1.8.0

  see: H5Aclose()

  </details>

  **C implementation:** [H5Adeprec.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Adeprec.c&lang=en#line-103)

  Source: [H5Adeprec.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Adeprec.c&lang=en#line-75) · [H5Apublic.h:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-1115) · [LMX adapter: document.lm2:49623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-49623)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fe298019fa21641b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Acreate2`](../../docs/core_catalog/bindings/document.lm2#L49688)

  H5Acreate2() creates an attribute, `attr_name`, which is attached to the object specified by the identifier `loc_id.`

  **Result:** \hid_ti{attribute}

  Success:    An ID for the created attribute

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Acreate2`](../../docs/core_catalog/bindings/document.lm2#L49688):**

  ```lm2
  document\hdf5\hdf5\H5Acreate2(input_loc_id input_attr_name input_type_id input_space_id input_acpl_id input_aapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The attribute name, `attr_name`, must be unique for the object.

  The attribute is created with the specified datatype and dataspace,
  type_id and `space_id.`

  \plist_unused{aapl_id}

  The attribute identifier returned by this function must be released
  with H5Aclose() or resource leaks will develop.

  Example
  H5A_examples.c create

  --------------------------------------------------------------------------
  Function:    H5Acreate2

  Purpose:     Creates an attribute on an object

  Usage:
  hid_t H5Acreate2(loc_id, attr_name, type_id, space_id, acpl_id,
  aapl_id)

  Description: This function creates an attribute that is attached to the
  object specified with 'loc_id'. The name specified with
  'attr_name' for each attribute for an object must be unique
  for that object. The 'type_id' and 'space_id' are created
  with the H5T and H5S interfaces, respectively. The 'aapl_id'
  property list is currently unused, but will be used in the
  future for optional attribute access properties. The
  attribute ID returned from this function must be released
  with H5Aclose or resource leaks will develop.

  Parameters:
  hid_t loc_id;           IN: Object (dataset or group) to be attached to
  const char *attr_name;  IN: Name of attribute to locate and open
  hid_t type_id;          IN: ID of datatype for attribute
  hid_t space_id;         IN: ID of dataspace for attribute
  hid_t acpl_id;          IN: ID of creation property list
  hid_t aapl_id;          IN: ID of Attribute access property list (currently not used)

  note: If `loc_id` is a file identifier, the attribute will be attached to
  that file's root group.

  since: 1.8.0

  see: H5Aclose()

  </details>

  **C implementation:** [H5A.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-224)

  Source: [H5A.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-190) · [H5Apublic.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-108) · [LMX adapter: document.lm2:49669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-49669)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5f674b5a598ecd95).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Acreate_async`](../../docs/core_catalog/bindings/document.lm2#L44333)

  -------------------------------------------------------------------------- Function: H5Acreate_sync

  **Result:** Success:    An attribute ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Acreate_async`](../../docs/core_catalog/bindings/document.lm2#L44333):**

  ```lm2
  document\hdf5\hdf5\H5Acreate_async(input_app_file input_app_func input_app_line input_loc_id input_attr_name input_type_id input_space_id input_acpl_id input_aapl_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Asynchronous version of H5Acreate

  </details>

  **C implementation:** [H5A.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-250)

  Source: [H5A.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-239) · [H5Apublic.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-149) · [LMX adapter: document.lm2:44302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44302)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_02345c5862070583).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Acreate_by_name`](../../docs/core_catalog/bindings/document.lm2#L48857)

  H5Acreate_by_name() creates an attribute, `attr_name`, which is attached to the object specified by `loc_id` and `obj_name.`

  **Result:** \hid_ti{attribute}

  **Call shape [`H5Acreate_by_name`](../../docs/core_catalog/bindings/document.lm2#L48857):**

  ```lm2
  document\hdf5\hdf5\H5Acreate_by_name(input_loc_id input_obj_name input_attr_name input_type_id input_space_id input_acpl_id input_aapl_id input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  loc_id is a location identifier; `obj_name` is the object
  name relative to `loc_id.`

  The attribute name, `attr_name`, must be unique for the object.

  The attribute is created with the specified datatype and
  dataspace, `type_id` and `space_id.`

  \plist_unused{aapl_id}

  The link access property list, `lapl_id`, may provide
  information regarding the properties of links required to access
  the object, `obj_name.`

  --------------------------------------------------------------------------
  NAME
  H5Acreate_by_name
  PURPOSE
  Creates an attribute on an object
  USAGE
  hid_t H5Acreate_by_name(loc_id, obj_name, attr_name, type_id, space_id, acpl_id,
  aapl_id, lapl_id)
  hid_t loc_id;       IN: Object (dataset or group) to be attached to
  const char *obj_name;   IN: Name of object relative to location
  const char *attr_name;  IN: Name of attribute to locate and open
  hid_t type_id;          IN: ID of datatype for attribute
  hid_t space_id;         IN: ID of dataspace for attribute
  hid_t acpl_id;          IN: ID of creation property list
  hid_t aapl_id;          IN: ID of Attribute access property list (currently not used)
  hid_t lapl_id;          IN: Link access property list
  RETURNS
  Non-negative on success/H5I_INVALID_HID on failure

  DESCRIPTION
  This function creates an attribute that is attached to the object
  specified with 'loc_id/obj_name'.  The name specified with 'attr_name' for
  each attribute for an object must be unique for that object.  The 'type_id'
  and 'space_id' are created with the H5T and H5S interfaces respectively.
  The 'aapl_id' property list is currently unused, but will be used in the
  future for optional attribute access properties.  The attribute ID returned
  from this function must be released with H5Aclose or resource leaks will
  develop.

  --------------------------------------------------------------------------

  since: 1.8.0

  </details>

  **C implementation:** [H5A.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-372)

  Source: [H5A.c:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-341) · [H5Apublic.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-163) · [LMX adapter: document.lm2:48835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48835)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0514ae6409386204).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Acreate_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L44053)

  -------------------------------------------------------------------------- Function: H5Acreate_by_name_async

  **Result:** Success:    An attribute ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Acreate_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L44053):**

  ```lm2
  document\hdf5\hdf5\H5Acreate_by_name_async(input_app_file input_app_func input_app_line input_loc_id input_obj_name input_attr_name input_type_id input_space_id input_acpl_id input_aapl_id input_lapl_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Asynchronous version of H5Acreate_by_name

  </details>

  **C implementation:** [H5A.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-399)

  Source: [H5A.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-388) · [H5Apublic.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-203) · [LMX adapter: document.lm2:44018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44018)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_efc2a4fcaf713b69).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Adelete`](../../docs/core_catalog/bindings/document.lm2#L47327)

  H5Adelete() removes the attribute specified by its name, attr_name, from a file, dataset, group, or named datatype.

  **Result:** \herr_t

  **Call shape [`H5Adelete`](../../docs/core_catalog/bindings/document.lm2#L47327):**

  ```lm2
  document\hdf5\hdf5\H5Adelete(input_loc_id input_attr_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Example
  H5A_examples.c delete

  --------------------------------------------------------------------------
  NAME
  H5Adelete
  PURPOSE
  Deletes an attribute from a location
  USAGE
  herr_t H5Adelete(loc_id, name)
  hid_t loc_id;       IN: Object (dataset or group) to have attribute deleted from
  const char *name;   IN: Name of attribute to delete
  RETURNS
  Non-negative on success/Negative on failure
  DESCRIPTION
  This function removes the named attribute from a dataset or group.
  --------------------------------------------------------------------------

  attention: This function should not be used when other attribute identifiers
  are open on `loc_id.` This may cause the internal indexes of
  the attributes to change and future writes to the open
  attributes to produce incorrect results.

  since: 1.0.0

  </details>

  **C implementation:** [H5A.c:2047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-2047)

  Source: [H5A.c:2032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-2032) · [H5Apublic.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-219) · [LMX adapter: document.lm2:47317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47317)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b4f05fd1e24a02c6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Adelete_by_idx`](../../docs/core_catalog/bindings/document.lm2#L47894)

  H5Adelete_by_idx() removes an attribute specified by its location in an index, from an object.

  **Result:** \herr_t

  **Call shape [`H5Adelete_by_idx`](../../docs/core_catalog/bindings/document.lm2#L47894):**

  ```lm2
  document\hdf5\hdf5\H5Adelete_by_idx(input_loc_id input_obj_name input_idx_type input_order input_n input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The object from which the attribute is to be removed is
  specified by a location identifier and name, `loc_id` and
  obj_name, respectively.

  The attribute to be removed is specified by a position in an
  index, `n.` The type of index is specified by `idx_type.`
  The order in which the index is to be traversed is specified by
  order. For example, if `idx_type`, `order`,
  and `n` are set to #H5_INDEX_NAME, #H5_ITER_INC, and 5,
  respectively, the fifth attribute in the lexicographic order of
  attribute names will be removed.

  The link access property list, `lapl_id`, may provide
  information regarding the properties of links required to access
  the object, `obj_name.`

  --------------------------------------------------------------------------
  NAME
  H5Adelete_by_idx
  PURPOSE
  Deletes an attribute from a location, according to the order within an index
  USAGE
  herr_t H5Adelete_by_idx(loc_id, obj_name, idx_type, order, n, lapl_id)
  hid_t loc_id;           IN: Base location for object
  const char *obj_name;   IN: Name of object relative to location
  H5_index_t idx_type;    IN: Type of index to use
  H5_iter_order_t order;  IN: Order to iterate over index
  hsize_t n;              IN: Offset within index
  hid_t lapl_id;          IN: Link access property list
  RETURNS
  Non-negative on success/Negative on failure
  DESCRIPTION
  This function removes an attribute from an object, using the IDX_TYPE
  index to delete the N'th attribute in ORDER direction in the index.

  The
  object is specified relative to the LOC_ID with the OBJ_NAME path. To
  remove an attribute on the object specified by LOC_ID, pass in "." for
  OBJ_NAME. The link access property list, LAPL_ID, controls aspects of
  the group hierarchy traversal when using the OBJ_NAME to locate the final
  object to operate on.
  --------------------------------------------------------------------------

  since: 1.8.0

  </details>

  **C implementation:** [H5A.c:2179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-2179)

  Source: [H5A.c:2154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-2154) · [H5Apublic.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-245) · [LMX adapter: document.lm2:47877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47877)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_84035a3dda762a92).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Adelete_by_name`](../../docs/core_catalog/bindings/document.lm2#L48789)

  H5Adelete_by_name() removes the attribute `attr_name` from an object specified by location and name, `loc_id` and obj_name, respectively.

  **Result:** \herr_t

  **Call shape [`H5Adelete_by_name`](../../docs/core_catalog/bindings/document.lm2#L48789):**

  ```lm2
  document\hdf5\hdf5\H5Adelete_by_name(input_loc_id input_obj_name input_attr_name input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The link access property list, `lapl_id`, may provide
  information regarding the properties of links required to
  access the object, `obj_name.`

  --------------------------------------------------------------------------
  NAME
  H5Adelete_by_name
  PURPOSE
  Deletes an attribute from a location
  USAGE
  herr_t H5Adelete_by_name(loc_id, obj_name, attr_name, lapl_id)
  hid_t loc_id;           IN: Base location for object
  const char *obj_name;   IN: Name of object relative to location
  const char *attr_name;  IN: Name of attribute to delete
  hid_t lapl_id;          IN: Link access property list
  RETURNS
  Non-negative on success/Negative on failure
  DESCRIPTION
  This function removes the named attribute from an object.
  --------------------------------------------------------------------------

  since: 1.8.0

  </details>

  **C implementation:** [H5A.c:2108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-2108)

  Source: [H5A.c:2091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-2091) · [H5Apublic.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-285) · [LMX adapter: document.lm2:48775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48775)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1646fdc13000b899).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aexists`](../../docs/core_catalog/bindings/document.lm2#L47458)

  H5Aexists() determines whether the attribute `attr_name` exists on the object specified by `obj_id.`

  **Result:** \htri_t

  Success:	true/false
  Failure:	Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Aexists`](../../docs/core_catalog/bindings/document.lm2#L47458):**

  ```lm2
  document\hdf5\hdf5\H5Aexists(input_obj_id input_attr_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:	H5Aexists

  Purpose:	Checks if an attribute with a given name exists on an opened
  object.

  since: 1.8.0

  </details>

  **C implementation:** [H5A.c:2415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-2415)

  Source: [H5A.c:2403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-2403) · [H5Apublic.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-311) · [LMX adapter: document.lm2:47447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47447)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0e84712e82e06700).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aexists_async`](../../docs/core_catalog/bindings/document.lm2#L44761)

  -------------------------------------------------------------------------- NAME H5Aexists_async PURPOSE Asynchronous version of H5Aexists RETURNS Non-negative on success/Negative on failure --------------------------------------------------------------------------

  **Call shape [`H5Aexists_async`](../../docs/core_catalog/bindings/document.lm2#L44761):**

  ```lm2
  document\hdf5\hdf5\H5Aexists_async(input_app_file input_app_func input_app_line input_obj_id input_attr_name input_exists input_es_id)
  ```

  **C implementation:** [H5A.c:2443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-2443)

  Source: [H5A.c:2434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-2434) · [H5Apublic.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-330) · [LMX adapter: document.lm2:44741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44741)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fcf0d63c7ff3dd8d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aexists_by_name`](../../docs/core_catalog/bindings/document.lm2#L48809)

  H5Aexists_by_name() determines whether the attribute attr_name exists on an object. That object is specified by its location and name, `loc_id` and `obj_name`, respectively.

  **Result:** \htri_t

  Success:	true/false
  Failure:	Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Aexists_by_name`](../../docs/core_catalog/bindings/document.lm2#L48809):**

  ```lm2
  document\hdf5\hdf5\H5Aexists_by_name(input_obj_id input_obj_name input_attr_name input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  loc_id specifies a location in the file containing the object.
  obj_name is the name of the object to which the attribute is
  attached and can be a relative name, relative to `loc_id`,
  or an absolute name, based on the root group of the file.

  The link access property list, `lapl_id`, may provide
  information regarding the properties of links required to access
  obj_name.

  -------------------------------------------------------------------------
  Function:	H5Aexists_by_name

  Purpose:	Checks if an attribute with a given name exists on an object.

  since: 1.8.0

  </details>

  **C implementation:** [H5A.c:2528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-2528)

  Source: [H5A.c:2517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-2517) · [H5Apublic.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-342) · [LMX adapter: document.lm2:48793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48793)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4c7f9d006f5c4bdc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aexists_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L44115)

  -------------------------------------------------------------------------- NAME H5Aexists_by_name_async PURPOSE Asynchronous version of H5Aexists_by_name RETURNS Non-negative on success/Negative on failure --------------------------------------------------------------------------

  **Call shape [`H5Aexists_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L44115):**

  ```lm2
  document\hdf5\hdf5\H5Aexists_by_name_async(input_app_file input_app_func input_app_line input_loc_id input_obj_name input_attr_name input_exists input_lapl_id input_es_id)
  ```

  **C implementation:** [H5A.c:2556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-2556)

  Source: [H5A.c:2547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-2547) · [H5Apublic.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-373) · [LMX adapter: document.lm2:44091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44091)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a758938329d7163b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L41596)

  -------------------------------------------------------------------------- NAME H5Aget_create_plist PURPOSE Gets a copy of the creation property list for an attribute USAGE hssize_t H5Aget_create_plist (attr_id, buf_size, buf) hid_t attr_id; IN: Attribute to get the name of RETURNS This function returns the ID of a copy of the attribute's creation property list, or H5I_INVALID_HID on failure.

  **Call shape [`H5Aget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L41596):**

  ```lm2
  document\hdf5\hdf5\H5Aget_create_plist(input_attr_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ERRORS

  DESCRIPTION
  This function returns a copy of the creation property list for
  an attribute.  The resulting ID must be closed with H5Pclose() or
  resource leaks will occur.
  --------------------------------------------------------------------------

  </details>

  **C implementation:** [H5A.c:1190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-1190)

  Source: [H5A.c:1170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-1170) · [H5Apublic.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-387) · [LMX adapter: document.lm2:41588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-41588)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6bad3d29eebdb24e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aget_info`](../../docs/core_catalog/bindings/document.lm2#L52501)

  H5Aget_info() retrieves attribute information, locating the attribute with an attribute identifier, `attr_id.` The attribute information is returned in the `ainfo` struct.

  **Result:** \herr_t

  **Call shape [`H5Aget_info`](../../docs/core_catalog/bindings/document.lm2#L52501):**

  ```lm2
  document\hdf5\hdf5\H5Aget_info(input_attr_id input_ainfo)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.8.0

  </details>

  **C implementation:** [H5A.c:1423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-1423)

  Source: [H5Apublic.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-408) · [LMX adapter: document.lm2:52491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52491) · [H5Apublic.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-425) · [LMX adapter: document.lm2:52491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52491)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fe0997a5589d0065).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aget_info_by_idx`](../../docs/core_catalog/bindings/document.lm2#L47946)

  H5Aget_info_by_idx() retrieves information for an attribute that is attached to an object, which is specified by its location and name, `loc_id` and `obj_name`, respectively. The attribute is located by its index position, and the attribute information is returned in the `ainfo` struct.

  **Result:** \herr_t

  **Call shape [`H5Aget_info_by_idx`](../../docs/core_catalog/bindings/document.lm2#L47946):**

  ```lm2
  document\hdf5\hdf5\H5Aget_info_by_idx(input_loc_id input_obj_name input_idx_type input_order input_n input_ainfo input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The attribute is located by means of an index type, an index
  traversal order, and a position in the index, `idx_type`,
  order and `n`, respectively.

  The link access property list, `lapl_id`, may provide
  information regarding the properties of links required to access
  the object, `obj_name.`

  since: 1.8.0

  </details>

  **C implementation:** [H5A.c:1522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-1522)

  Source: [H5Apublic.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-427) · [LMX adapter: document.lm2:47924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47924) · [H5Apublic.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-460) · [LMX adapter: document.lm2:47924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47924)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4d4120c7e31283ee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aget_info_by_name`](../../docs/core_catalog/bindings/document.lm2#L48926)

  H5Aget_info_by_name() retrieves information for an attribute, attr_name, that is attached to an object specified by its location and name, `loc_id` and `obj_name`, respectively. The attribute information is returned in the `ainfo` struct.

  **Result:** \herr_t

  **Call shape [`H5Aget_info_by_name`](../../docs/core_catalog/bindings/document.lm2#L48926):**

  ```lm2
  document\hdf5\hdf5\H5Aget_info_by_name(input_loc_id input_obj_name input_attr_name input_ainfo input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The link access property list, `lapl_id`, may provide
  information regarding the properties of links required to
  access the object, `obj_name.`

  since: 1.8.0

  </details>

  **C implementation:** [H5A.c:1463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-1463)

  Source: [H5Apublic.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-463) · [LMX adapter: document.lm2:48908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48908) · [H5Apublic.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-489) · [LMX adapter: document.lm2:48908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48908)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6dac06d814b2b705).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aget_name`](../../docs/core_catalog/bindings/document.lm2#L55650)

  H5Aget_name() retrieves the name of an attribute specified by the identifier, `attr_id.`

  **Result:** Returns the length of the attribute's name, which may be longer
  than `buf_size`, if successful. Otherwise, returns a negative
  value.

  **Call shape [`H5Aget_name`](../../docs/core_catalog/bindings/document.lm2#L55650):**

  ```lm2
  document\hdf5\hdf5\H5Aget_name(input_attr_id input_buf_size input_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  \details_namelen{attribute,H5Aget_name}

  since: 1.0.0

  </details>

  **C implementation:** [H5A.c:1243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-1243)

  Source: [H5Apublic.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-492) · [LMX adapter: document.lm2:55638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55638) · [H5Apublic.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-513) · [LMX adapter: document.lm2:55638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55638)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_20576538e4077374).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aget_name_by_idx`](../../docs/core_catalog/bindings/document.lm2#L48211)

  H5Aget_name_by_idx() retrieves the name of an attribute that is attached to an object, which is specified by its location and name, `loc_id` and `obj_name`, respectively. The attribute is located by its index position, the size of the name is specified in `size`, and the attribute name is returned in `name.`

  **Result:** Returns attribute name size, in bytes, if successful;
  otherwise, returns a negative value.

  **Call shape [`H5Aget_name_by_idx`](../../docs/core_catalog/bindings/document.lm2#L48211):**

  ```lm2
  document\hdf5\hdf5\H5Aget_name_by_idx(input_loc_id input_obj_name input_idx_type input_order input_n input_name input_size input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The attribute is located by means of an index type, an index
  traversal order, and a position in the index, `idx_type`,
  order and `n`, respectively.

  \details_namelen{attribute,H5Aget_name_by_idx}

  The link access property list, `lapl_id`, may provide
  information regarding the properties of links required to access
  the object, `obj_name.`

  since: 1.8.0

  </details>

  **C implementation:** [H5A.c:1308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-1308)

  Source: [H5Apublic.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-515) · [LMX adapter: document.lm2:48188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48188) · [H5Apublic.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-552) · [LMX adapter: document.lm2:48188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48188)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2d6885fa998466fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aget_num_attrs`](../../docs/core_catalog/bindings/document.lm2#L42295)

  -------------------------------------------------------------------------- NAME H5Aget_num_attrs PURPOSE Determines the number of attributes attached to an object NOTE Deprecated in favor of H5Oget_info[_by_idx] USAGE int H5Aget_num_attrs (loc_id) hid_t loc_id; IN: Object (dataset or group) to be queried RETURNS Number of attributes on success, negative on failure DESCRIPTION This function returns the number of attributes attached to a dataset or group, 'location_id'. NOTE Deprecated in favor of H5Oget_info --------------------------------------------------------------------------

  **Call shape [`H5Aget_num_attrs`](../../docs/core_catalog/bindings/document.lm2#L42295):**

  ```lm2
  document\hdf5\hdf5\H5Aget_num_attrs(input_loc_id)
  ```

  **C implementation:** [H5Adeprec.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Adeprec.c&lang=en#line-312)

  Source: [H5Adeprec.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Adeprec.c&lang=en#line-293) · [H5Apublic.h:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-1150) · [LMX adapter: document.lm2:42286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42286)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_975f49262a29152c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aget_space`](../../docs/core_catalog/bindings/document.lm2#L41604)

  -------------------------------------------------------------------------- NAME H5Aget_space PURPOSE Gets a copy of the dataspace for an attribute USAGE hid_t H5Aget_space (attr_id) hid_t attr_id; IN: Attribute to get dataspace of RETURNS A dataspace ID on success, H5I_INVALID_HID on failure

  **Call shape [`H5Aget_space`](../../docs/core_catalog/bindings/document.lm2#L41604):**

  ```lm2
  document\hdf5\hdf5\H5Aget_space(input_attr_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  DESCRIPTION
  This function retrieves a copy of the dataspace for an attribute.
  The dataspace ID returned from this function must be released with H5Sclose
  or resource leaks will develop.
  --------------------------------------------------------------------------

  </details>

  **C implementation:** [H5A.c:1099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-1099)

  Source: [H5A.c:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-1082) · [H5Apublic.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-556) · [LMX adapter: document.lm2:41588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-41588)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8bbcf81a661432e0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aget_storage_size`](../../docs/core_catalog/bindings/document.lm2#L41635)

  ------------------------------------------------------------------------- Function: H5Aget_storage_size

  **Result:** Success:	The amount of storage size allocated for the
  attribute.  The return value may be zero
  if no data has been stored.

  Failure:	Zero

  -------------------------------------------------------------------------

  **Call shape [`H5Aget_storage_size`](../../docs/core_catalog/bindings/document.lm2#L41635):**

  ```lm2
  document\hdf5\hdf5\H5Aget_storage_size(input_attr_id)
  ```

  <a id="worked-capi_5356d9e14626f9b1"></a>
  **LMX example · `H5Aget_storage_size`**

  Collect the inputs of `H5Aget_storage_size` in one method description.

  ```lm2
  ReadH5AgetStorageSize:
      document\hdf5\hdf5\hid_t: attr_id
      return: document\hdf5\hdf5\hsize_t
      run:
          return: document\hdf5\hdf5\H5Aget_storage_size(attr_id)
  ```

  Calling `run` yields a `hsize_t` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:	Returns the amount of storage size that is required for this
  attribute.

  </details>

  **C implementation:** [H5A.c:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-1384)

  Source: [H5A.c:1369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-1369) · [H5Apublic.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-575) · [LMX adapter: document.lm2:41627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-41627)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5356d9e14626f9b1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aget_type`](../../docs/core_catalog/bindings/document.lm2#L41612)

  -------------------------------------------------------------------------- NAME H5Aget_type PURPOSE Gets a copy of the datatype for an attribute USAGE hid_t H5Aget_type (attr_id) hid_t attr_id; IN: Attribute to get datatype of RETURNS A datatype ID on success, H5I_INVALID_HID on failure

  **Call shape [`H5Aget_type`](../../docs/core_catalog/bindings/document.lm2#L41612):**

  ```lm2
  document\hdf5\hdf5\H5Aget_type(input_attr_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  DESCRIPTION
  This function retrieves a copy of the datatype for an attribute.
  The datatype ID returned from this function must be released with H5Tclose
  or resource leaks will develop.
  --------------------------------------------------------------------------

  </details>

  **C implementation:** [H5A.c:1143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-1143)

  Source: [H5A.c:1126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-1126) · [H5Apublic.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-593) · [LMX adapter: document.lm2:41588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-41588)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b7cbf7e27b1750ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aiterate1`](../../docs/core_catalog/bindings/document.lm2#L55215)

  H5Aiterate1() iterates over the attributes of the object specified by its identifier, `loc_id.` The object can be a group, dataset, or named datatype. For each attribute of the object, the `op_data` and some additional information specified below are passed to the operator function `op.` The iteration begins with the attribute specified by its index, `idx`; the index for the next attribute to be processed by the operator, op, is returned in `idx.` If `idx` is the null pointer, then all attributes are processed.

  **Result:** \herr_t

  \deprecation_note{H5Aiterate2()}

  **Call shape [`H5Aiterate1`](../../docs/core_catalog/bindings/document.lm2#L55215):**

  ```lm2
  document\hdf5\hdf5\H5Aiterate1(input_loc_id input_idx input_op input_op_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  1.8.0 The function `H5Aiterate` was renamed to H5Aiterate1()
  and deprecated in this release.

  warning: Adding or removing attributes to the object during iteration
  will lead to undefined behavior.

  \callback_note

  since: 1.0.0

  </details>

  **C implementation:** [H5Adeprec.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Adeprec.c&lang=en#line-387)

  Source: [H5Apublic.h:1170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-1170) · [LMX adapter: document.lm2:55200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55200) · [H5Apublic.h:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-1205) · [LMX adapter: document.lm2:55200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55200)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9d0781221bf87a8a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aiterate2`](../../docs/core_catalog/bindings/document.lm2#L47113)

  H5Aiterate2() iterates over the attributes attached to a dataset, named datatype, or group, as specified by `loc_id.` For each attribute, user-provided data, `op_data`, with additional information, as defined below, is passed to a user-defined function, `op`, which operates on that attribute.

  **Result:** \herr_t
  Further note that this function returns the return value of the
  last operator if it was non-zero, which can be a negative value,
  zero if all attributes were processed, or a positive value
  indicating short-circuit success.

  **Call shape [`H5Aiterate2`](../../docs/core_catalog/bindings/document.lm2#L47113):**

  ```lm2
  document\hdf5\hdf5\H5Aiterate2(input_loc_id input_idx_type input_order input_idx input_op input_op_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The order of the iteration and the attributes iterated over
  are specified by three parameters: the index type,
  idx_type; the order in which the index is to be traversed,
  order; and the attribute's position in the index, `idx.`
  The next attribute to be operated on is specified by `idx`,
  a position in the index.

  For example, if `idx_type`, `order`, and `idx` are set to
  #H5_INDEX_NAME, #H5_ITER_INC, and 5, respectively, the attribute
  in question is the fifth attribute from the beginning of the
  alphanumeric index of attribute names. If `order` were set to
  #H5_ITER_DEC, it would be the fifth attribute from the end of
  the index.

  The parameter `idx` is passed in on an H5Aiterate2() call with
  one value and may be returned with another value. The value
  passed in identifies the parameter to be operated on first;
  the value returned identifies the parameter to be operated on
  in the next step of the iteration.

  note: This function is also available through the H5Aiterate() macro.

  warning: Adding or removing attributes to the object during iteration
  will lead to undefined behavior.

  \callback_note

  since: 1.8.0

  </details>

  **C implementation:** [H5A.c:1884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-1884)

  Source: [H5Apublic.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-615) · [LMX adapter: document.lm2:47092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47092) · [H5Apublic.h:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-671) · [LMX adapter: document.lm2:47092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47092)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1ac777da486ea72a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aiterate_by_name`](../../docs/core_catalog/bindings/document.lm2#L48276)

  H5Aiterate_by_name() iterates over the attributes attached to the dataset or group specified with `loc_id` and `obj_name.` For each attribute, user-provided data, `op_data`, with additional information, as defined below, is passed to a user-defined function, `op`, which operates on that attribute.

  **Result:** \herr_t
  Further note that this function returns the return value of
  the last operator if it is non-zero, which can be a negative
  value, zero if all attributes were processed, or a positive value
  indicating short-circuit success.

  **Call shape [`H5Aiterate_by_name`](../../docs/core_catalog/bindings/document.lm2#L48276):**

  ```lm2
  document\hdf5\hdf5\H5Aiterate_by_name(input_loc_id input_obj_name input_idx_type input_order input_idx input_op input_op_data input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The order of the iteration and the attributes iterated over
  are specified by three parameters: the index type, `idx_type`;
  the order in which the index is to be traversed, `order`;
  and the attribute's position in the index, `idx.`
  The next attribute to be operated on is specified by `idx`,
  a position in the index.

  For example, if `idx_type`, `order`, and `idx` are set to
  #H5_INDEX_NAME, #H5_ITER_INC, and 5, respectively, the attribute
  in question is the fifth attribute from the beginning of the
  alphanumeric index of attribute names. If `order` were set to
  #H5_ITER_DEC, it would be the fifth attribute from the end of
  the index.

  The parameter `idx` is passed in on an H5Aiterate_by_name()
  call with one value and may be returned with another value. The
  value passed in identifies the parameter to be operated on first;
  the value returned identifies the parameter to be operated on in
  the next step of the iteration.

  The link access property list, `lapl_id`, may provide
  information regarding the properties of links required to access
  the object, `obj_name.`

  warning: Adding or removing attributes to the object during iteration
  will lead to undefined behavior.

  since: 1.8.0

  </details>

  **C implementation:** [H5A.c:1976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-1976)

  Source: [H5Apublic.h:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-674) · [LMX adapter: document.lm2:48250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48250) · [H5Apublic.h:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-731) · [LMX adapter: document.lm2:48250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48250)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6d524909ba995f2a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aopen`](../../docs/core_catalog/bindings/document.lm2#L49444)

  H5Aopen() opens an existing attribute, `attr_name`, that is attached to the object specified by an object identifier, `obj_id.`

  **Result:** \hid_ti{attribute}

  **Call shape [`H5Aopen`](../../docs/core_catalog/bindings/document.lm2#L49444):**

  ```lm2
  document\hdf5\hdf5\H5Aopen(input_obj_id input_attr_name input_aapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  \plist_unused{aapl_id}

  This function, H5Aopen_by_idx() or H5Aopen_by_name() must be called
  before the attribute can be accessed for any further purpose,
  including reading, writing, or any modification.

  The attribute identifier returned by this function must be released
  with H5Aclose() or resource leaks will develop.

  Example
  H5A_examples.c read

  --------------------------------------------------------------------------
  NAME
  H5Aopen
  PURPOSE
  Opens an attribute for an object by looking up the attribute name
  USAGE
  hid_t H5Aopen(loc_id, attr_name, aapl_id)
  hid_t loc_id;           IN: Object that attribute is attached to
  const char *attr_name;  IN: Name of attribute to locate and open
  hid_t aapl_id;          IN: Attribute access property list
  RETURNS
  ID of attribute on success, H5I_INVALID_HID on failure

  DESCRIPTION
  This function opens an existing attribute for access.  The attribute
  name specified is used to look up the corresponding attribute for the
  object.  The attribute ID returned from this function must be released with
  H5Aclose or resource leaks will develop.
  --------------------------------------------------------------------------

  since: 1.8.0

  see: H5Aclose(), H5Acreate()

  </details>

  **C implementation:** [H5A.c:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-540)

  Source: [H5A.c:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-520) · [H5Apublic.h:735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-735) · [LMX adapter: document.lm2:49432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-49432)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f1808fe2c82132a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aopen_async`](../../docs/core_catalog/bindings/document.lm2#L44619)

  -------------------------------------------------------------------------- NAME H5Aopen_async PURPOSE Asynchronous version of H5Aopen

  **Call shape [`H5Aopen_async`](../../docs/core_catalog/bindings/document.lm2#L44619):**

  ```lm2
  document\hdf5\hdf5\H5Aopen_async(input_app_file input_app_func input_app_line input_obj_id input_attr_name input_aapl_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  RETURNS
  ID of attribute on success, H5I_INVALID_HID on failure

  --------------------------------------------------------------------------

  </details>

  **C implementation:** [H5A.c:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-565)

  Source: [H5A.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-554) · [H5Apublic.h:768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-768) · [LMX adapter: document.lm2:44595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44595)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_caecdb2af59f269f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aopen_by_idx`](../../docs/core_catalog/bindings/document.lm2#L47919)

  H5Aopen_by_idx() opens an existing attribute that is attached to an object specified by location and name, `loc_id` and obj_name, respectively.

  **Result:** \hid_ti{attribute}

  **Call shape [`H5Aopen_by_idx`](../../docs/core_catalog/bindings/document.lm2#L47919):**

  ```lm2
  document\hdf5\hdf5\H5Aopen_by_idx(input_loc_id input_obj_name input_idx_type input_order input_n input_aapl_id input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The attribute is identified by an index type, an index traversal
  order, and a position in the index, `idx_type`, `order` and
  n, respectively.

  \plist_unused{aapl_id}

  The link access property list, `lapl_id`, may provide
  information regarding the properties of links required to access
  the object, `obj_name.`

  This function, H5Aopen(), or H5Aopen_by_name() must be called
  before an attribute can be accessed for any further purpose,
  including reading, writing, or any modification.

  The attribute identifier returned by this function must be
  released with H5Aclose() or resource leaks will develop.

  --------------------------------------------------------------------------
  NAME
  H5Aopen_by_idx
  PURPOSE
  Opens the n'th attribute for an object, according to the order within
  an index
  USAGE
  hid_t H5Aopen_by_idx(loc_id, obj_ame, idx_type, order, n, aapl_id, lapl_id)
  hid_t loc_id;           IN: Object that attribute is attached to
  const char *obj_name;   IN: Name of the object relative to location
  H5_index_t idx_type;    IN: Type of index to use
  H5_iter_order_t order;  IN: Order to iterate over index
  hsize_t n;              IN: Index (0-based) attribute to open
  hid_t aapl_id;          IN: Attribute access property list
  hid_t lapl_id;          IN: Link access property list
  RETURNS
  ID of attribute on success, H5I_INVALID_HID on failure

  DESCRIPTION
  This function opens an existing attribute for access.  The attribute
  index specified is used to look up the corresponding attribute for the
  object.  The attribute ID returned from this function must be released with
  H5Aclose or resource leaks will develop.
  --------------------------------------------------------------------------

  since: 1.8.0

  </details>

  **C implementation:** [H5A.c:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-807)

  Source: [H5A.c:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-782) · [H5Apublic.h:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-779) · [LMX adapter: document.lm2:47899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47899)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_42e6dc3d3606a4c5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aopen_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L44013)

  -------------------------------------------------------------------------- NAME H5Aopen_by_idx_async PURPOSE Asynchronous version of H5Aopen_by_idx

  **Call shape [`H5Aopen_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L44013):**

  ```lm2
  document\hdf5\hdf5\H5Aopen_by_idx_async(input_app_file input_app_func input_app_line input_loc_id input_obj_name input_idx_type input_order input_n input_aapl_id input_lapl_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  RETURNS
  ID of attribute on success, H5I_INVALID_HID on failure

  --------------------------------------------------------------------------

  </details>

  **C implementation:** [H5A.c:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-834)

  Source: [H5A.c:823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-823) · [H5Apublic.h:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-822) · [LMX adapter: document.lm2:43982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43982)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_59bbf1539650f46c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aopen_by_name`](../../docs/core_catalog/bindings/document.lm2#L48830)

  H5Aopen_by_name() opens an existing attribute, `attr_name`, that is attached to an object specified by location and name, loc_id and `obj_name`, respectively.

  **Result:** \hid_ti{attribute}

  **Call shape [`H5Aopen_by_name`](../../docs/core_catalog/bindings/document.lm2#L48830):**

  ```lm2
  document\hdf5\hdf5\H5Aopen_by_name(input_loc_id input_obj_name input_attr_name input_aapl_id input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  loc_id specifies a location from which the target object can
  be located and `obj_name` is an object name relative to
  loc_id.

  \plist_unused{aapl_id}

  The link access property list, `lapl_id`, may provide
  information regarding the properties of links required to access
  the object, `obj_name.`

  This function, H5Aopen(), or H5Aopen_by_idx() must be called
  before an attribute can be accessed for any further purpose,
  including reading, writing, or any modification.

  The attribute identifier returned by this function must be
  released with H5Aclose() or resource leaks will develop.

  --------------------------------------------------------------------------
  NAME
  H5Aopen_by_name
  PURPOSE
  Opens an attribute for an object by looking up the attribute name
  USAGE
  hid_t H5Aopen_by_name(loc_id, obj_name, attr_name, aapl_id, lapl_id)
  hid_t loc_id;           IN: Object that attribute is attached to
  const char *obj_name;   IN: Name of the object relative to location
  const char *attr_name;  IN: Name of attribute to locate and open
  hid_t aapl_id;          IN: Attribute access property list
  hid_t lapl_id;          IN: Link access property list
  RETURNS
  ID of attribute on success, H5I_INVALID_HID on failure

  DESCRIPTION
  This function opens an existing attribute for access.  The attribute
  name specified is used to look up the corresponding attribute for the
  object.  The attribute ID returned from this function must be released with
  H5Aclose or resource leaks will develop.
  --------------------------------------------------------------------------

  since: 1.8.0

  </details>

  **C implementation:** [H5A.c:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-669)

  Source: [H5A.c:647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-647) · [H5Apublic.h:836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-836) · [LMX adapter: document.lm2:48814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48814)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c8ba96003418b7bd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aopen_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L44086)

  -------------------------------------------------------------------------- NAME H5Aopen_by_name_async PURPOSE Asynchronous version of H5Aopen_by_name

  **Call shape [`H5Aopen_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L44086):**

  ```lm2
  document\hdf5\hdf5\H5Aopen_by_name_async(input_app_file input_app_func input_app_line input_loc_id input_obj_name input_attr_name input_aapl_id input_lapl_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  RETURNS
  ID of attribute on success, H5I_INVALID_HID on failure

  --------------------------------------------------------------------------

  </details>

  **C implementation:** [H5A.c:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-695)

  Source: [H5A.c:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-684) · [H5Apublic.h:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-877) · [LMX adapter: document.lm2:44058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44058)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d4f5e924bb13d793).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aopen_idx`](../../docs/core_catalog/bindings/document.lm2#L56034)

  H5Aopen_idx() opens an attribute that is attached to the object specified with `loc_id.` The location object may be either a group, dataset, or named datatype, all of which may have any sort of attribute. The attribute specified by the index, idx, indicates the attribute to access. The value of `idx` is a 0-based, non-negative integer. The attribute identifier returned from this function must be released with H5Aclose() or resource leaks will develop.

  **Result:** \hid_ti{attribute}

  \deprecation_note{H5Aopen_by_idx()}

  **Call shape [`H5Aopen_idx`](../../docs/core_catalog/bindings/document.lm2#L56034):**

  ```lm2
  document\hdf5\hdf5\H5Aopen_idx(input_loc_id input_idx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  --------------------------------------------------------------------------
  NAME
  H5Aopen_idx
  PURPOSE
  Opens the n'th attribute for an object
  USAGE
  hid_t H5Aopen_idx (loc_id, idx)
  hid_t loc_id;       IN: Object that attribute is attached to
  unsigned idx;       IN: Index (0-based) attribute to open
  RETURNS
  ID of attribute on success, H5I_INVALID_HID on failure

  DESCRIPTION
  This function opens an existing attribute for access.  The attribute
  index specified is used to look up the corresponding attribute for the
  object.  The attribute ID returned from this function must be released with
  H5Aclose or resource leaks will develop.
  The location object may be either a group or a dataset, both of
  which may have any sort of attribute.
  NOTE
  Deprecated in favor of H5Aopen_by_idx
  --------------------------------------------------------------------------

  since: 1.0.0

  </details>

  **C implementation:** [H5Adeprec.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Adeprec.c&lang=en#line-246)

  Source: [H5Adeprec.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Adeprec.c&lang=en#line-223) · [H5Apublic.h:1207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-1207) · [LMX adapter: document.lm2:56023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56023)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c31f27082c7852cb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aopen_name`](../../docs/core_catalog/bindings/document.lm2#L47360)

  H5Aopen_name() opens an attribute specified by its name, name, which is attached to the object specified with loc_id. The location object may be either a group, dataset, or named datatype, which may have any sort of attribute. The attribute identifier returned from this function must be released with H5Aclose() or resource leaks will develop.

  **Result:** \hid_ti{attribute}

  \deprecation_note{H5Aopen_by_name()}

  **Call shape [`H5Aopen_name`](../../docs/core_catalog/bindings/document.lm2#L47360):**

  ```lm2
  document\hdf5\hdf5\H5Aopen_name(input_loc_id input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  --------------------------------------------------------------------------
  NAME
  H5Aopen_name
  PURPOSE
  Opens an attribute for an object by looking up the attribute name
  USAGE
  hid_t H5Aopen_name (loc_id, name)
  hid_t loc_id;       IN: Object (dataset or group) to be attached to
  const char *name;   IN: Name of attribute to locate and open
  RETURNS
  ID of attribute on success, H5I_INVALID_HID on failure

  DESCRIPTION
  This function opens an existing attribute for access.  The attribute
  name specified is used to look up the corresponding attribute for the
  object.  The attribute ID returned from this function must be released with
  H5Aclose or resource leaks will develop.
  The location object may be either a group or a dataset, both of
  which may have any sort of attribute.
  NOTE
  Deprecated in favor of H5Aopen
  --------------------------------------------------------------------------

  since: 1.0.0

  </details>

  **C implementation:** [H5Adeprec.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Adeprec.c&lang=en#line-179)

  Source: [H5Adeprec.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Adeprec.c&lang=en#line-156) · [H5Apublic.h:1233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-1233) · [LMX adapter: document.lm2:47348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47348)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9624f2cc0d69aab3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aread`](../../docs/core_catalog/bindings/document.lm2#L51381)

  H5Aread() reads an attribute, specified with `attr_id.` The attribute's in-memory datatype is specified with `type_id.` The entire attribute is read into `buf` from the file.

  **Result:** \herr_t

  **Call shape [`H5Aread`](../../docs/core_catalog/bindings/document.lm2#L51381):**

  ```lm2
  document\hdf5\hdf5\H5Aread(input_attr_id input_type_id input_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Datatype conversion takes place at the time of a read or write and
  is automatic.

  Example
  H5A_examples.c read

  1.8.8  Fortran updated to Fortran2003.
  1.4.2  The `dims` parameter was added to the Fortran API in this
  release.

  since: 1.0.0

  see: H5Awrite()

  </details>

  **C implementation:** [H5A.c:1029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-1029)

  Source: [H5Apublic.h:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-891) · [LMX adapter: document.lm2:51369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51369) · [H5Apublic.h:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-920) · [LMX adapter: document.lm2:51369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51369)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8ea3087ced3ad214).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aread_async`](../../docs/core_catalog/bindings/document.lm2#L45222)

  **Call shape [`H5Aread_async`](../../docs/core_catalog/bindings/document.lm2#L45222):**

  ```lm2
  document\hdf5\hdf5\H5Aread_async(input_app_file input_app_func input_app_line input_attr_id input_dtype_id input_buf input_es_id)
  ```

  **C implementation:** [H5A.c:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-1052)

  Source: [H5Apublic.h:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-922) · [LMX adapter: document.lm2:45204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45204) · [H5Apublic.h:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-927) · [LMX adapter: document.lm2:45204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45204)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4e36be3bb84e7785).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Arename`](../../docs/core_catalog/bindings/document.lm2#L48385)

  H5Arename() changes the name of the attribute located at loc_id.

  **Result:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Arename`](../../docs/core_catalog/bindings/document.lm2#L48385):**

  ```lm2
  document\hdf5\hdf5\H5Arename(input_loc_id input_old_name input_new_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The old name, `old_name`, is changed to the new name,
  new_name.

  -------------------------------------------------------------------------
  Function:    H5Arename

  Purpose:     Rename an attribute

  since: 1.6.0

  </details>

  **C implementation:** [H5A.c:1673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-1673)

  Source: [H5A.c:1662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-1662) · [H5Apublic.h:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-933) · [LMX adapter: document.lm2:48372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48372)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3ae5b9ebcd438a09).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Arename_async`](../../docs/core_catalog/bindings/document.lm2#L44144)

  -------------------------------------------------------------------------- NAME H5Arename_async PURPOSE Asynchronous version of H5Arename RETURNS Non-negative on success/Negative on failure --------------------------------------------------------------------------

  **Call shape [`H5Arename_async`](../../docs/core_catalog/bindings/document.lm2#L44144):**

  ```lm2
  document\hdf5\hdf5\H5Arename_async(input_app_file input_app_func input_app_line input_loc_id input_old_name input_new_name input_es_id)
  ```

  **C implementation:** [H5A.c:1696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-1696)

  Source: [H5A.c:1687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-1687) · [H5Apublic.h:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-955) · [LMX adapter: document.lm2:44120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44120)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a3429b86eabf419f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Arename_by_name`](../../docs/core_catalog/bindings/document.lm2#L48465)

  H5Arename_by_name() changes the name of attribute that is attached to the object specified by `loc_id` and `obj_name.` The attribute named `old_attr_name` is renamed new_attr_name.

  **Result:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Arename_by_name`](../../docs/core_catalog/bindings/document.lm2#L48465):**

  ```lm2
  document\hdf5\hdf5\H5Arename_by_name(input_loc_id input_obj_name input_old_attr_name input_new_attr_name input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The link access property list, `lapl_id`, may provide
  information regarding the properties of links required to
  access the object, `obj_name.`

  -------------------------------------------------------------------------
  Function:    H5Arename_by_name

  Purpose:     Rename an attribute

  since: 1.8.0

  </details>

  **C implementation:** [H5A.c:1785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-1785)

  Source: [H5A.c:1774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-1774) · [H5Apublic.h:1019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-1019) · [LMX adapter: document.lm2:48447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48447)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ef1841a7c6db475d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Arename_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L44177)

  -------------------------------------------------------------------------- NAME H5Arename_by_name_async PURPOSE Asynchronous version of H5Arename_by_name RETURNS Non-negative on success/Negative on failure --------------------------------------------------------------------------

  **Call shape [`H5Arename_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L44177):**

  ```lm2
  document\hdf5\hdf5\H5Arename_by_name_async(input_app_file input_app_func input_app_line input_loc_id input_obj_name input_old_attr_name input_new_attr_name input_lapl_id input_es_id)
  ```

  **C implementation:** [H5A.c:1810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-1810)

  Source: [H5A.c:1801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-1801) · [H5Apublic.h:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-966) · [LMX adapter: document.lm2:44149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44149)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_03ce5f72ffe869e3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Awrite`](../../docs/core_catalog/bindings/document.lm2#L51065)

  H5Awrite() writes an attribute, specified with `attr_id.` The attribute's in-memory datatype is specified with `type_id.` The entire attribute is written from `buf` to the file.

  **Result:** \herr_t

  **Call shape [`H5Awrite`](../../docs/core_catalog/bindings/document.lm2#L51065):**

  ```lm2
  document\hdf5\hdf5\H5Awrite(input_attr_id input_type_id input_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Datatype conversion takes place at the time of a read or write and
  is automatic.

  Example
  H5A_examples.c update

  1.8.8   Fortran updated to Fortran2003.
  1.4.2   Fortran `dims` parameter added in this release

  --------------------------------------------------------------------------
  NAME
  H5Awrite
  PURPOSE
  Write out data to an attribute
  USAGE
  herr_t H5Awrite (attr_id, dtype_id, buf)
  hid_t attr_id;       IN: Attribute to write
  hid_t dtype_id;       IN: Memory datatype of buffer
  const void *buf;     IN: Buffer of data to write
  RETURNS
  Non-negative on success/Negative on failure

  DESCRIPTION
  This function writes a complete attribute to disk.
  --------------------------------------------------------------------------

  since: 1.0.0
  see: H5Aread()

  </details>

  **C implementation:** [H5A.c:923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-923)

  Source: [H5A.c:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-906) · [H5Apublic.h:979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-979) · [LMX adapter: document.lm2:51053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51053)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_003f811fdec38509).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Awrite_async`](../../docs/core_catalog/bindings/document.lm2#L45128)

  -------------------------------------------------------------------------- NAME H5Awrite_async PURPOSE Asynchronous version of H5Awrite RETURNS Non-negative on success/Negative on failure --------------------------------------------------------------------------

  **Call shape [`H5Awrite_async`](../../docs/core_catalog/bindings/document.lm2#L45128):**

  ```lm2
  document\hdf5\hdf5\H5Awrite_async(input_app_file input_app_func input_app_line input_attr_id input_type_id input_buf input_es_id)
  ```

  **C implementation:** [H5A.c:946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-946)

  Source: [H5A.c:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-937) · [H5Apublic.h:1008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=en#line-1008) · [LMX adapter: document.lm2:45104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45104)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e3cbc6ba4bcaba1c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5allocate_memory`](../../docs/core_catalog/bindings/document.lm2#L58748)

  H5allocate_memory() allocates a memory buffer of size bytes that will later be freed internally by the HDF5 library.

  **Result:** On success, returns pointer to newly allocated buffer or returns
  NULL if size is 0 (zero).\n
  Returns NULL on failure.

  Success:    A pointer to the allocated buffer or NULL if the size
  parameter is zero.

  Failure:    NULL (but may also be NULL w/ size 0!)

  -------------------------------------------------------------------------

  **Call shape [`H5allocate_memory`](../../docs/core_catalog/bindings/document.lm2#L58748):**

  ```lm2
  document\hdf5\hdf5\H5allocate_memory(input_size input_clear)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The boolean `clear` parameter specifies whether the buffer should
  be initialized. If clear is `true`, all bits in the buffer are to be
  set to 0 (zero); if clear is `false`, the buffer will not be
  initialized.

  This function is intended to have the semantics of malloc() and
  calloc(). However, unlike malloc() and calloc(), which allow for a
  "special" pointer to be returned instead of NULL, this function
  always returns NULL on failure or when size is set to 0 (zero).

  -------------------------------------------------------------------------
  Function:    H5allocate_memory

  Purpose:        Allocate a memory buffer with the semantics of malloc().

  NOTE: This function is intended for use with filter
  plugins so that all allocation and free operations
  use the same memory allocator. It is not intended for
  use as a general memory allocator in applications.

  This function is thread-safe and does not take the API
  lock.

  Parameters:

  note: At this time, the only intended use for this function is to allocate
  memory that will be returned to the library as a data buffer from a
  third-party filter.

  note: This function does not take the global thread lock and may be executed
  concurrently.

  attention: To avoid heap corruption, allocated memory should be freed using
  the same library that initially allocated it. In most cases, the
  HDF5 API uses resources that are allocated and freed either
  entirely by the user or entirely by the library, so this is not a
  problem. In rare cases, however, HDF5 API calls will free the memory
  that the user allocated.

  This function allows the user to safely
  allocate this memory.\n
  It is particularly important to use this function to allocate
  memory in Microsoft Windows environments. In Windows, the C
  standard library is implemented in dynamic link libraries (DLLs)
  known as the C run-time (CRT).

  Each version of Visual Studio
  comes with multiple versions of the CRT DLLs (debug, release, et
  cetera) and allocating and freeing memory across DLL boundaries
  can cause resource leaks and subtle bugs due to heap corruption.\n
  Even when using this function, it is best where possible to
  ensure that all components of a C application are built with the
  same version of Visual Studio and configuration (Debug or
  Release), and thus linked against the same CRT.\n
  Use this function only to allocate memory inside third-party HDF5
  filters.

  It will generally not be safe to use this function to
  allocate memory for any other purpose.

  see: H5free_memory(), H5resize_memory()

  since: 1.8.15

  </details>

  **C implementation:** [H5.c:1163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=en#line-1163)

  Source: [H5.c:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=en#line-1134) · [H5public.h:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5public.h&lang=en#line-842) · [LMX adapter: document.lm2:58736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58736)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b0eeab347dac9d5e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5atclose`](../../docs/core_catalog/bindings/document.lm2#L43657)

  H5atclose() registers a callback that the HDF5 library will invoke when closing. The full capabilities of the HDF5 library are available to callbacks invoked through this mechanism, and library shutdown will only begin in earnest when all callbacks have been invoked and have returned.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5atclose`](../../docs/core_catalog/bindings/document.lm2#L43657):**

  ```lm2
  document\hdf5\hdf5\H5atclose(input_func input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Registered callbacks are invoked in LIFO order, similar to the
  Standard C 'atexit' routine.  For example, if 'func1' is registered,
  then 'func2', when the library is closing 'func2', will
  be invoked first, then 'func1'.

  The `ctx` pointer will be passed to `func` when it's invoked.
  NULL is allowed for `ctx.`

  If the HDF5 library is initialized and closed more than once, the
  func callback must be registered within each open/close cycle.

  -------------------------------------------------------------------------
  Function:    H5atclose

  Purpose:    Register a callback for the library to invoke when it's
  closing.  Callbacks are invoked in LIFO order.

  since: 1.14.0

  </details>

  **C implementation:** [H5.c:1083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=en#line-1083)

  Source: [H5.c:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=en#line-1072) · [H5public.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5public.h&lang=en#line-540) · [LMX adapter: document.lm2:43645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43645)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0345751c6eaaf31e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

<a id="purpose-plugins"></a>
## Filter and extension loading

Plugins extend HDF5 filters and other facilities. The path list controls search order, while loading flags select allowed plugin categories.

| Arguments | Meaning and use |
| --- | --- |
| `search_path`, `index`, `plugin_control_mask`, `path_buf`, `buf_size`, `num_paths`, `filter`, `filter_config_flags` | A plugin search path and list position; the mask enables loading categories. Filter/cls supplies a filter or its description, and config_flags reports capabilities. |

- [`document\hdf5\H5PLappend`](../../docs/core_catalog/bindings/document.lm2#L41486)

  H5PLappend() inserts a plugin path at the end of the plugin search path list.

  **Result:** \herr_t

  Success:    Non-negative
  Failure:   Negative

  -------------------------------------------------------------------------

  **Call shape [`H5PLappend`](../../docs/core_catalog/bindings/document.lm2#L41486):**

  ```lm2
  document\hdf5\hdf5\H5PLappend(input_search_path)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5PLappend

  Purpose:     Insert a plugin search path at the end of the list.

  since: 1.10.1

  </details>

  **C implementation:** [H5PL.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=en#line-134)

  Source: [H5PL.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=en#line-123) · [H5PLpublic.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PLpublic.h&lang=en#line-116) · [LMX adapter: document.lm2:41478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-41478)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3fe54b2014835ec7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PLget`](../../docs/core_catalog/bindings/document.lm2#L58857)

  H5PLget() queries the plugin path at a specified index. If `path_buf` is non-NULL then it writes up to `buf_size` bytes into that buffer and always returns the length of the path name.

  **Result:** Returns the length of the path, a non-negative value, if successful; otherwise returns a negative
  value.

  Success:    The length of path
  Failure:    A negative value

  -------------------------------------------------------------------------

  **Call shape [`H5PLget`](../../docs/core_catalog/bindings/document.lm2#L58857):**

  ```lm2
  document\hdf5\hdf5\H5PLget(input_index input_path_buf input_buf_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `path_buf` is NULL, this function will simply return the number of characters required to
  store the path name, ignoring `path_buf` and `buf_size.`

  If an error occurs then the buffer pointed to by `path_buf` (NULL or non-NULL) is unchanged and
  the function returns a negative value. If a zero is returned for the name's length, then there is
  no path name associated with the index. and the `path_buf` buffer will be unchanged.

  -------------------------------------------------------------------------
  Function:    H5PLget

  Purpose:     Query the plugin path at a specified index.

  If 'path_buf' is non-NULL then up to 'buf_size' bytes will be written into
  that buffer and the length of the path name will be returned.

  If 'path_buf' is NULL, this function will simply return the number of
  characters required to store the path name, ignoring 'path_buf' and
  'buf_size'

  If an error occurs then the buffer pointed to by 'path_buf'
  (NULL or non-NULL) will be unchanged and the function will return a
  negative value.

  If a zero is returned for the name's length, then there is no path name
  associated with the index and the 'path_buf' buffer will be unchanged.

  since: 1.10.1

  </details>

  **C implementation:** [H5PL.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=en#line-326)

  Source: [H5PL.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=en#line-301) · [H5PLpublic.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PLpublic.h&lang=en#line-185) · [LMX adapter: document.lm2:58843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58843)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1a2170cfb21850b8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PLget_loading_state`](../../docs/core_catalog/bindings/document.lm2#L59265)

  H5PLget_loading_state() retrieves the bitmask that controls whether a certain type of plugin (e.g.: filters, VOL drivers) will be loaded by the HDF5 library.

  **Result:** \herr_t

  **Call shape [`H5PLget_loading_state`](../../docs/core_catalog/bindings/document.lm2#L59265):**

  ```lm2
  document\hdf5\hdf5\H5PLget_loading_state(input_plugin_control_mask)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Bit positions allocated to date are specified in `H5PL_type_t` as follows:
  this H5PL_type_t_snip

  since: 1.8.15

  </details>

  **C implementation:** [H5PL.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=en#line-106)

  Source: [H5PLpublic.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PLpublic.h&lang=en#line-91) · [LMX adapter: document.lm2:59253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-59253) · [H5PLpublic.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PLpublic.h&lang=en#line-115) · [LMX adapter: document.lm2:59253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-59253)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3fa30a79612661ad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PLget_plugin_info`](../../docs/core_catalog/bindings/document.lm2#L58960)

  **Call shape [`H5PLget_plugin_info`](../../docs/core_catalog/bindings/document.lm2#L58960):**

  ```lm2
  document\hdf5\hdf5\H5PLget_plugin_info()
  ```

  Source: [H5PLextern.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PLextern.h&lang=en#line-37) · [LMX adapter: document.lm2:58955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58955)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2d32dcc3059748a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PLget_plugin_type`](../../docs/core_catalog/bindings/document.lm2#L58882)

  These two functions are necessary to load this plugin using the HDF5 library.

  **Call shape [`H5PLget_plugin_type`](../../docs/core_catalog/bindings/document.lm2#L58882):**

  ```lm2
  document\hdf5\hdf5\H5PLget_plugin_type()
  ```

  Source: [null_vfd_plugin.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Ftest%2Fnull_vfd_plugin.c&lang=en#line-153) · [H5PLextern.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PLextern.h&lang=en#line-36) · [LMX adapter: document.lm2:58876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58876)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f501a0af726d2b60).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PLinsert`](../../docs/core_catalog/bindings/document.lm2#L45650)

  H5PLinsert() inserts a plugin path at the specified index in the plugin search path list, moving other paths after `index.`

  **Result:** \herr_t

  Success:    Non-negative
  Failure:   Negative

  -------------------------------------------------------------------------

  **Call shape [`H5PLinsert`](../../docs/core_catalog/bindings/document.lm2#L45650):**

  ```lm2
  document\hdf5\hdf5\H5PLinsert(input_search_path input_index)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5PLinsert

  Purpose:     Insert a plugin search path at the specified index, moving
  other paths after the index.

  since: 1.10.1

  </details>

  **C implementation:** [H5PL.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=en#line-237)

  Source: [H5PL.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=en#line-225) · [H5PLpublic.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PLpublic.h&lang=en#line-156) · [LMX adapter: document.lm2:45639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45639)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_992188dfe7e11c17).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PLprepend`](../../docs/core_catalog/bindings/document.lm2#L41494)

  H5PLprepend() inserts a plugin path at the end of the plugin search path list.

  **Result:** \herr_t

  Success:    Non-negative
  Failure:   Negative

  -------------------------------------------------------------------------

  **Call shape [`H5PLprepend`](../../docs/core_catalog/bindings/document.lm2#L41494):**

  ```lm2
  document\hdf5\hdf5\H5PLprepend(input_search_path)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5PLprepend

  Purpose:     Insert a plugin search path at the beginning of the list.

  since: 1.10.1

  </details>

  **C implementation:** [H5PL.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=en#line-165)

  Source: [H5PL.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=en#line-154) · [H5PLpublic.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PLpublic.h&lang=en#line-129) · [LMX adapter: document.lm2:41478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-41478)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_63d6188d8137e927).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PLremove`](../../docs/core_catalog/bindings/document.lm2#L59278)

  H5PLremove() removes a plugin path at the specified `index` and compacts the plugin search path list.

  **Result:** \herr_t

  Success:    Non-negative
  Failure:   Negative

  Non-negative or success.

  -------------------------------------------------------------------------

  **Call shape [`H5PLremove`](../../docs/core_catalog/bindings/document.lm2#L59278):**

  ```lm2
  document\hdf5\hdf5\H5PLremove(input_index)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5PLremove

  Purpose:     Remove the plugin path at the specified index and compact
  the list.

  since: 1.10.1

  </details>

  **C implementation:** [H5PL.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=en#line-278)

  Source: [H5PL.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=en#line-264) · [H5PLpublic.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PLpublic.h&lang=en#line-171) · [LMX adapter: document.lm2:59270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-59270)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4821f61c02714a99).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PLreplace`](../../docs/core_catalog/bindings/document.lm2#L45659)

  H5PLreplace() replaces a plugin path at the specified index in the plugin search path list.

  **Result:** \herr_t

  Non-negative or success.

  -------------------------------------------------------------------------

  **Call shape [`H5PLreplace`](../../docs/core_catalog/bindings/document.lm2#L45659):**

  ```lm2
  document\hdf5\hdf5\H5PLreplace(input_search_path input_index)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5PLreplace

  Purpose:     Replace the path at the specified index. The path at the
  index must exist.

  since: 1.10.1

  </details>

  **C implementation:** [H5PL.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=en#line-196)

  Source: [H5PL.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=en#line-185) · [H5PLpublic.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PLpublic.h&lang=en#line-142) · [LMX adapter: document.lm2:45639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45639)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0960f0a27f255079).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PLset_loading_state`](../../docs/core_catalog/bindings/document.lm2#L59323)

  H5PLset_loading_state() uses one argument to enable or disable individual plugin types.

  **Result:** \herr_t

  Success:    Non-negative
  Failure:   Negative

  -------------------------------------------------------------------------

  **Call shape [`H5PLset_loading_state`](../../docs/core_catalog/bindings/document.lm2#L59323):**

  ```lm2
  document\hdf5\hdf5\H5PLset_loading_state(input_plugin_control_mask)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The `plugin_control_mask` parameter is an encoded integer in which each bit controls a specific
  plugin type. Bit positions allocated to date are specified in `H5PL_type_t` as follows:
  this H5PL_type_t_snip

  A plugin bit set to 0 (zero) prevents the use of the dynamic plugin type corresponding to that bit
  position. A plugin bit set to 1 (one) allows the use of that dynamic plugin type.

  All dynamic plugin types can be enabled by setting `plugin_control_mask` to a negative value. A
  value of 0 (zero) will disable all dynamic plugin types.

  The loading of external dynamic plugins can be controlled during runtime with an environment
  variable, `HDF5_PLUGIN_PRELOAD.` H5PLset_loading_state() inspects the `HDF5_PLUGIN_PRELOAD`
  environment variable every time it is called. If the environment variable is set to the special
  :: string, all dynamic plugins are disabled.

  -------------------------------------------------------------------------
  Function:    H5PLset_loading_state

  Purpose:     Control the loading of dynamic plugin types.

  The plugin_control_mask parameter is a bitfield that controls
  whether certain classes of plugins (e.g.: filters,
  VOL drivers) will be loaded by the library.

  plugin bit = 0, will prevent the use of that dynamic plugin type.
  plugin bit = 1, will allow the use of that dynamic plugin type.

  A list of pre-defined masks can be found in H5PLpublic.h.
  Set the mask to 0 to disable all plugins.

  This function will not allow plugin types if the pathname
  from the HDF5_PLUGIN_PRELOAD environment variable is set to
  the special "::" string.

  warning: The environment variable `HDF5_PLUGIN_PRELOAD` controls the loading of dynamic plugin types at
  runtime. If it is set to disable all plugin types, then it will disable them for \Emph{all}
  running programs that access the same variable instance.

  since: 1.8.15

  </details>

  **C implementation:** [H5PL.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=en#line-75)

  Source: [H5PL.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=en#line-50) · [H5PLpublic.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PLpublic.h&lang=en#line-53) · [LMX adapter: document.lm2:59312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-59312)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4f1525747c5eea0f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PLsize`](../../docs/core_catalog/bindings/document.lm2#L59249)

  H5PLsize() retrieves the number of paths stored in the plugin search path list.

  **Result:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5PLsize`](../../docs/core_catalog/bindings/document.lm2#L59249):**

  ```lm2
  document\hdf5\hdf5\H5PLsize(input_num_paths)
  ```

  <a id="worked-capi_8fefa2e716363228"></a>
  **LMX example · `H5PLsize`**

  Check the HDF5 status after `H5PLsize`.

  ```lm2
  document\hdf5\hdf5\herr_t: status := document\hdf5\hdf5\H5PLsize(num_paths)
  int: failed := status < 0
  ```

  Negative values indicate an error. Zero and positive values pass this check.

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5PLsize

  Purpose:     Get the number of stored plugin paths.
  XXX: This is a terrible name. Can it be changed?

  since: 1.10.1

  </details>

  **C implementation:** [H5PL.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=en#line-377)

  Source: [H5PL.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=en#line-366) · [H5PLpublic.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PLpublic.h&lang=en#line-209) · [LMX adapter: document.lm2:59242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-59242)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8fefa2e716363228).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Zfilter_avail`](../../docs/core_catalog/bindings/document.lm2#L41342)

  H5Zfilter_avail() determines whether the filter specified in `id` is available to the application.

  **Result:** \htri_t

  Non-negative (true/false) on success/Negative on failure
  -------------------------------------------------------------------------

  **Call shape [`H5Zfilter_avail`](../../docs/core_catalog/bindings/document.lm2#L41342):**

  ```lm2
  document\hdf5\hdf5\H5Zfilter_avail(input_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5Zfilter_avail

  Purpose:  Check if a filter is available

  since: 1.6.0

  </details>

  **C implementation:** [H5Z.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Z.c&lang=en#line-772)

  Source: [H5Z.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Z.c&lang=en#line-763) · [H5Zpublic.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Zpublic.h&lang=en#line-296) · [LMX adapter: document.lm2:41334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-41334)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bea9600f83f85990).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data compression](https://en.wikipedia.org/wiki/Data_compression) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Zget_filter_info`](../../docs/core_catalog/bindings/document.lm2#L43640)

  H5Zget_filter_info() retrieves information about a filter. At present, this means that the function retrieves a filter's configuration flags, indicating whether the filter is configured to decode data, encode data, neither, or both.

  **Result:** \herr_t

  **Upstream example:**

  ```c
           H5Z_FILTER_CONFIG_ENCODE_ENABLED & filter_config_flags
  ```

  **Call shape [`H5Zget_filter_info`](../../docs/core_catalog/bindings/document.lm2#L43640):**

  ```lm2
  document\hdf5\hdf5\H5Zget_filter_info(input_filter input_filter_config_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `filter_config_flags` is not set to NULL prior to the function
  call, the returned parameter contains a bit field specifying the
  available filter configuration. The configuration flag values can
  then be determined through a series of bitwise AND operations, as
  described below.

  Valid filter configuration flags include the following:
  <table>
  <tr><td>#H5Z_FILTER_CONFIG_ENCODE_ENABLED</td>
  <td>Encoding is enabled for this filter</td></tr>
  <tr><td>#H5Z_FILTER_CONFIG_DECODE_ENABLED</td>
  <td>Decoding is enabled for this filter</td></tr>
  </table>

  A bitwise AND of the returned `filter_config_flags` and a valid
  filter configuration flag will reveal whether the related
  configuration option is available. For example, if the value of
  is true, i.e., greater than 0 (zero), the queried filter
  is configured to encode data; if the value is `false`, i.e., equal to
  0 (zero), the filter is not so configured.

  If a filter is not encode-enabled, the corresponding `H5Pset_*`
  function will return an error if the filter is added to a dataset
  creation property list (which is required if the filter is to be
  used to encode that dataset). For example, if the
  #H5Z_FILTER_CONFIG_ENCODE_ENABLED flag is not returned for the SZIP
  filter, #H5Z_FILTER_SZIP, a call to H5Pset_szip() will fail.

  If a filter is not decode-enabled, the application will not be able
  to read an existing file encoded with that filter.

  This function should be called, and the returned \p
  filter_config_flags should be analyzed, before calling any other function,
  such as H5Pset_szip(), that might require a particular filter
  configuration.

  since: 1.6.0

  </details>

  **C implementation:** [H5Z.c:2077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Z.c&lang=en#line-2077)

  Source: [H5Zpublic.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Zpublic.h&lang=en#line-310) · [LMX adapter: document.lm2:43629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43629) · [H5Zpublic.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Zpublic.h&lang=en#line-366) · [LMX adapter: document.lm2:43629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43629)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_37f515222b4bfaa8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data compression](https://en.wikipedia.org/wiki/Data_compression) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Zregister`](../../docs/core_catalog/bindings/document.lm2#L41541)

  H5Zregister() registers a new filter with the HDF5 library.

  **Result:** \herr_t

  Non-negative on success/Negative on failure
  -------------------------------------------------------------------------

  **Call shape [`H5Zregister`](../../docs/core_catalog/bindings/document.lm2#L41541):**

  ```lm2
  document\hdf5\hdf5\H5Zregister(input_cls)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Making a new filter available to an application is a two-step
  process. The first step is to write the three filter callback
  functions described below: `can_apply`, `set_local`, and \c
  filter. This call to H5Zregister(), registering the filter with the
  library, is the second step. The can_apply and set_local fields can
  be set to NULL if they are not required for the filter being
  registered.

  H5Zregister() accepts a single parameter, a pointer to a buffer for
  the `cls` data structure. That data structure must conform to one
  of the following definitions:
  this H5Z_class1_t_snip
  ,
  this H5Z_class2_t_snip
  , or
  this H5Z_class3_t_snip

  version is a library-defined value reporting the version number
  of the #H5Z_class_t struct. This must be set to #H5Z_CLASS_T_VERS_2
  of H5Z_CLASS_T_VERS if using H5Z_class2_t or #H5Z_CLASS_T_VERS_3 if
  using H5Z_class3_t.

  id is the identifier for the new filter. This is a user-defined
  value between #H5Z_FILTER_RESERVED and #H5Z_FILTER_MAX. These
  values are defined in the HDF5 source file H5Zpublic.h, but the
  symbols #H5Z_FILTER_RESERVED and #H5Z_FILTER_MAX should always be
  used instead of the literal values.

  encoder_present is a library-defined value indicating whether
  the filter's encoding capability is available to the application.

  decoder_present is a library-defined value indicating whether
  the filter's encoding capability is available to the application.

  name is a descriptive comment used for debugging, may contain a
  descriptive name for the filter, and may be the null pointer.

  can_apply, described in detail below, is a user-defined callback
  function that determines whether the combination of the dataset
  creation property list values, the datatype, and the dataspace
  represent a valid combination to apply this filter to.

  set_local, described in detail below, is a user-defined callback
  function that sets any parameters that are specific to this
  dataset, based on the combination of the dataset creation property
  list values, the datatype, and the dataspace.

  filter, described in detail below, is a user-defined callback
  function which performs the action of the filter.

  feature_flags is a bit-flags type parameter indicating features
  this filter supports. Available flags are:
  #H5Z_FEAT_FILTER_THREADSAFE : This should be set if the
  filter callback is thread-safe with respect to its own internal
  structures.
  #H5Z_FEAT_FILTER_NO_H5_CALLS : This should be set if the \p
  filter callback does not make any HDF5 library calls (except
  #H5OPEN, H5allocate_memory(), H5resize_memory(), H5free_memory(),
  and all H5Efunctions).

  All other bits will be ignored. The filter should set all other bits
  to zero so they are not erroneously interpreted as features by a
  future version of the library.

  The statistics associated with a filter are not reset by this
  function; they accumulate over the life of the library.

  #H5Z_class_t is a macro that maps to either H5Z_class1_t,
  H5Z_class2_t, or H5Z_class3_t, depending on the needs of the
  application. To affect only this macro, H5Z_class_t_vers may be
  defined as either 1, 2, or 3. Otherwise, it will behave in the same
  manner as other API compatibility macros. See `api`-compat-macros
  for more information. H5Z_class1_t matches the #H5Z_class_t
  structure that is used in the 1.6.x versions of the HDF5 library,
  while H5Z_class2_t matches the #H5Z_class_t structure used in the
  1.8.x through 2.x.x versions of the library. H5Z_class3_t became
  available in 2.3.0, but will not be made the default until 3.0.0.

  H5Zregister() will automatically detect which structure type has
  been passed in, regardless of the mapping of the #H5Z_class_t macro.
  However, the application must make sure that the fields are filled
  in according to the correct structure definition if the macro is
  used to declare the structure.

  {The callback functions:}\n Before H5Zregister() can link a
  filter into an application, three callback functions must be
  defined as described in the HDF5 library header file H5Zpublic.h.

  When a filter is applied to the fractal heap for a group (e.g.,
  when compressing group metadata) and if they can apply and set local
  callback functions that have been defined for that filter, HDF5 passes
  the value -1 for all parameters for those callback functions. This
  is done to ensure that the filter will not be applied to groups if
  it relies on these parameters, as they are not applicable to group
  fractal heaps; to operate on group fractal heaps, a filter must be
  capable of operating on an opaque block of binary data.

  The \Emph{can-apply} callback function must return a positive value
  for a valid combination, zero for an invalid combination, and a
  negative value for an error.
  this H5Z_can_apply_func_t_snip

  Before a dataset is created, the \Emph{can apply} callbacks for any
  filters used in the dataset creation property list are called with
  the dataset's dataset creation property list, `dcpl_id`, the
  dataset's datatype, `type_id`, and a dataspace describing a chunk,
  space_id, (for chunked dataset storage).

  This callback must determine whether the combination of the dataset
  creation property list settings, the datatype, and the dataspace
  represent a valid combination to which to apply this filter. For
  example, an invalid combination may involve the filter not
  operating correctly on certain datatypes, on certain datatype
  sizes, or on certain sizes of the chunk dataspace. If this filter
  is enabled through H5Pset_filter() as optional and the can apply
  function returns 0, the library will skip the filter in the filter
  pipeline.

  This callback can be the NULL pointer, in which case the library
  will assume that the filter can be applied to a dataset with any
  combination of dataset creation property list values, datatypes,
  and dataspaces.

  The \Emph{set local} callback function is defined as follows:
  this H5Z_set_local_func_t_snip

  After the can apply callbacks are checked for a new dataset, the
  {set local} callback functions for any filters used in the
  dataset creation property list are called. These callbacks receive
  dcpl_id, the dataset's private copy of the dataset creation
  property list passed into H5Dcreate() (i.e. not the actual
  property list passed into H5Dcreate()); `type_id`, the datatype
  identifier passed into H5Dcreate(), which is not copied and should
  not be modified; and `space_id`, a dataspace describing the chunk
  (for chunked dataset storage), which should also not be modified.

  The set local callback must set any filter parameters that are
  specific to this dataset, based on the combination of the dataset
  creation property list values, the datatype, and the dataspace. For
  example, some filters perform different actions based on different
  datatypes, datatype sizes, numbers of dimensions, or dataspace
  sizes.

  The \Emph{set local} callback may be the NULL pointer, in which
  case, the library will assume that there are no dataset-specific
  settings for this filter.

  The \Emph{set local} callback function must return a non-negative
  value on success and a negative value for an error.

  The \Emph{filter operation} callback function, defining the
  filter's operation on the data, is defined as follows:
  this H5Z_func_t_snip

  The parameters `flags`, `cd_nelmts`, and `cd_values` are the
  same as for the function H5Pset_filter(). The one exception is that
  an additional flag, #H5Z_FLAG_REVERSE, is set when the filter is
  called as part of the input pipeline.

  The parameter `buf` points to the input buffer which has a size of
  buf_size bytes, `nbytes` of which are valid data.

  The filter should perform the transformation in place if possible.
  If the transformation cannot be done in place, then the filter
  should allocate a new buffer and assign it to `buf`, assigning
  the allocated size of that buffer to `buf_size.` The old
  buffer should be freed by the filter.

  Some care must be taken with the functions that allocate and free
  memory. Standard C library functions like malloc(3) and free(3)
  will work in many cases, but if there is a mismatch between the
  memory allocators used in the library and any filter that
  reallocates a buffer, there could be problems. This is most often
  the case with Windows and/or when debugging memory allocators are being
  used.

  In both cases, the "state" of the memory allocator lies in
  different libraries and will get corrupted if you allocate in one
  library and free in another. Windows adds the C standard library
  via dlls that can vary with Visual Studio version and debug vs.
  release builds. Static links to the MSVC CRT can also introduce
  a new memory allocator state.

  The library does provide H5allocate_memory() and H5free_memory()
  functions that will use the library's allocation and free functions,
  however using these functions will require linking your filter to
  a particular version of the library, which may be inconvenient.

  If successful, the \Emph{filter operation} callback function
  returns the number of valid bytes of data contained in `buf.` The
  returned `*buf_size` must be large enough to hold the returned (via
  the return value) data size. In the case of failure, the return
  value is 0 (zero) and all pointer arguments are left unchanged.

  When the filter is run in reverse mode, the \Emph{filter operation}
  callback function must return, if successful, a data size that is
  exactly equal to the original data size (`nbytes`) before the
  filter was run in forward mode.

  If this \Emph{filter operation} callback function is registered with
  an H5Z_class3_t whose feature flags include
  #H5Z_FEAT_FILTER_THREADSAFE, then the library may execute it
  concurrently from multiple threads. Internal threading is currently
  only used if every filter in the pipeline sets
  #H5Z_FEAT_FILTER_NO_H5_CALLS.

  2.3.0 Function now accepts a pointer to H5Z_class3_t in addition
  to H5Z_class2_t and H5Z_class1_t.
  1.8.6 Return type for the \Emph{can apply} callback function,
  H5Z_can_apply_func_t, changed to `htri_t`.
  1.8.5 Semantics of the \Emph{can apply} and \Emph{set local}
  callback functions changed to accommodate the use of filters
  with group fractal heaps.
  1.8.3 #H5Z_class_t renamed to H5Z_class2_t, H5Z_class1_t structure
  introduced for backwards compatibility with release 1.6.x,
  and #H5Z_class_t macro introduced in this release.

  Function
  modified to accept either structure type.
  1.8.0 The fields `version`, `encoder_present`, and
  decoder_present were added to the #H5Z_class_t `struct`
  in this release.
  1.6.0 This function was substantially revised in Release 1.6.0 with
  a new #H5Z_class_t struct and new set local and can apply
  callback functions.

  -------------------------------------------------------------------------
  Function: H5Zregister

  Purpose:  This function registers a new filter

  since: 1.0.0

  </details>

  **C implementation:** [H5Z.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Z.c&lang=en#line-223)

  Source: [H5Z.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Z.c&lang=en#line-214) · [H5Zdevelop.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Zdevelop.h&lang=en#line-242) · [LMX adapter: document.lm2:41533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-41533)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_975690f96cb873e6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data compression](https://en.wikipedia.org/wiki/Data_compression) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Zunregister`](../../docs/core_catalog/bindings/document.lm2#L41330)

  H5Zunregister() unregisters the filter specified in `id.`

  **Result:** \herr_t

  Non-negative on success
  Negative on failure
  -------------------------------------------------------------------------

  **Call shape [`H5Zunregister`](../../docs/core_catalog/bindings/document.lm2#L41330):**

  ```lm2
  document\hdf5\hdf5\H5Zunregister(input_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function first iterates through all opened datasets and
  groups. If an open object that uses this filter is found, the
  function will fail with a message indicating that an object using
  the filter is still open. All open files are then flushed to make
  sure that all cached data that may use this filter are written out.

  If the application is a parallel program, all processes that
  participate in collective data writing should call this function to
  ensure that all data is flushed.

  After a call to H5Zunregister(), the filter specified in filter
  will no longer be available to the application.

  1.8.12 Function modified to check for open objects using the
  filter.

  -------------------------------------------------------------------------
  Function:    H5Zunregister

  Purpose:     This function unregisters a filter.

  since: 1.6.0

  </details>

  **C implementation:** [H5Z.c:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Z.c&lang=en#line-425)

  Source: [H5Z.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Z.c&lang=en#line-415) · [H5Zdevelop.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Zdevelop.h&lang=en#line-480) · [LMX adapter: document.lm2:41322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-41322)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_252bdca5a807be84).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data compression](https://en.wikipedia.org/wiki/Data_compression) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

<a id="purpose-identifiers"></a>
## Identifiers and resource management

An identifier denotes an open object and its category. Reference counts control lifetime; general library helpers also configure memory and inspect build information.

| Arguments | Meaning and use |
| --- | --- |
| `map_id`, `loc_id` | An open HDF5 object ID. Loc_id supplies the object relative to which a name is resolved; other IDs directly select a file, dataset, attribute or group. |
| `name` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `key_mem_type_id`, `val_mem_type_id` | A datatype ID. Mem_type_id describes the in-memory representation separately from a dataset’s stored datatype. |
| `dxpl_id`, `lcpl_id`, `lapl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `op_data`, `func` | An iteration/conversion callback and its user state. The callback receives current-object information according to its contract. |
| `type`, `id`, `key`, `value`, `key_type_id`, `val_type_id`, `object`, `free_func` | An ID and its class, or a key/value in an HDF5 map. Registration associates object with a class and free_func; force controls forced identifier-group cleanup. |

- [`document\hdf5\H5Iclear_type`](../../docs/core_catalog/bindings/document.lm2#L43498)

  H5Iclear_type() deletes all identifiers of the type identified by the argument `type.`

  **Result:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Iclear_type`](../../docs/core_catalog/bindings/document.lm2#L43498):**

  ```lm2
  document\hdf5\hdf5\H5Iclear_type(input_type input_force)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The identifier type's free function is first called on all of these
  identifiers to free their memory, then they are removed from the
  type.

  If the `force` flag is set to false, only those identifiers whose
  reference counts are equal to 1 will be deleted, and all other
  identifiers will be entirely unchanged. If the force flag is true,
  all identifiers of this type will be deleted.

  -------------------------------------------------------------------------
  Function:    H5Iclear_type

  Purpose:     Removes all objects from the type, calling the free
  function for each object regardless of the reference count.
  Public interface to H5I_clear_type.

  since: 1.8.0

  </details>

  **C implementation:** [H5I.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-191)

  Source: [H5I.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-179) · [H5Ipublic.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=en#line-417) · [LMX adapter: document.lm2:43489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43489)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b24377d77669068f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Idec_ref`](../../docs/core_catalog/bindings/document.lm2#L42199)

  ------------------------------------------------------------------------- Function: H5Idec_ref

  **Result:** Success:    New reference count
  Failure:    -1

  -------------------------------------------------------------------------

  **Call shape [`H5Idec_ref`](../../docs/core_catalog/bindings/document.lm2#L42199):**

  ```lm2
  document\hdf5\hdf5\H5Idec_ref(input_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Decrements the number of references outstanding for an ID.
  If the reference count for an ID reaches zero, the object
  will be closed.

  </details>

  **C implementation:** [H5I.c:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-402)

  Source: [H5I.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-389) · [H5Ipublic.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=en#line-318) · [LMX adapter: document.lm2:42191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42191)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2dce7fb1d8caeb6e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Idec_type_ref`](../../docs/core_catalog/bindings/document.lm2#L40451)

  H5Idec_type_ref() decrements the reference count on an identifier type. The reference count is used by the library to indicate when an identifier type can be destroyed. If the reference count reaches zero, this function will destroy it.

  **Result:** Returns the current reference count on success, negative on failure.

  Success:    Number of references to type
  Failure:    -1

  -------------------------------------------------------------------------

  **Call shape [`H5Idec_type_ref`](../../docs/core_catalog/bindings/document.lm2#L40451):**

  ```lm2
  document\hdf5\hdf5\H5Idec_type_ref(input_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The type parameter is the identifier for the identifier type whose
  reference count is to be decremented. This identifier must have
  been created by a call to H5Iregister_type().

  -------------------------------------------------------------------------
  Function:    H5Idec_type_ref

  Purpose:     Decrements the reference count on an entire type of IDs.
  If the type reference count becomes zero then the type is
  destroyed along with all IDs in that type regardless of
  their reference counts. Destroying IDs involves calling
  the free-func for each ID's object and then adding the ID
  struct to the ID free list.  Public interface to
  H5I_dec_type_ref.
  Returns the number of references to the type on success; a
  return value of 0 means that the type will have to be
  re-initialized before it can be used again (and should probably
  be set to H5I_UNINIT).

  NOTE:        Using an error type to also represent a count is semantially
  incorrect. We should consider fixing this in a future major
  release (DER).

  since: 1.8.0

  </details>

  **C implementation:** [H5I.c:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-534)

  Source: [H5I.c:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-509) · [H5Ipublic.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=en#line-489) · [LMX adapter: document.lm2:40441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-40441)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_93eb5df9700009a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Idestroy_type`](../../docs/core_catalog/bindings/document.lm2#L40426)

  H5Idestroy_type deletes an entire identifier type `type.` All identifiers of this type are destroyed and no new identifiers of this type can be registered.

  **Result:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Idestroy_type`](../../docs/core_catalog/bindings/document.lm2#L40426):**

  ```lm2
  document\hdf5\hdf5\H5Idestroy_type(input_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The type's free function is called on all of the identifiers which
  are deleted by this function, freeing their memory. In addition,
  all memory used by this type's hash table is freed.

  Since the H5I_type_t values of destroyed identifier types are
  reused when new types are registered, it is a good idea to set the
  variable holding the value of the destroyed type to #H5I_UNINIT.

  -------------------------------------------------------------------------
  Function:    H5Idestroy_type

  Purpose:     Destroys a type along with all IDs in that type
  regardless of their reference counts. Destroying IDs
  involves calling the free-func for each ID's object and
  then adding the ID struct to the ID free list.  Public
  interface to H5I__destroy_type.

  since: 1.8.0

  </details>

  **C implementation:** [H5I.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-220)

  Source: [H5I.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-206) · [H5Ipublic.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=en#line-443) · [LMX adapter: document.lm2:40418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-40418)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1277b10b52ecd099).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iget_file_id`](../../docs/core_catalog/bindings/document.lm2#L42150)

  ------------------------------------------------------------------------- Function: H5Iget_file_id

  **Result:** Success:    The file ID associated with the object

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Iget_file_id`](../../docs/core_catalog/bindings/document.lm2#L42150):**

  ```lm2
  document\hdf5\hdf5\H5Iget_file_id(input_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Obtains the file ID given an object ID.  The user has to
  close this ID.

  </details>

  **C implementation:** [H5I.c:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-792)

  Source: [H5I.c:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-779) · [H5Ipublic.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=en#line-211) · [LMX adapter: document.lm2:42142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42142)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a2f5057392f5ac69).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iget_name`](../../docs/core_catalog/bindings/document.lm2#L53530)

  H5Iget_name() retrieves a name for the object identified by `id.`

  **Result:** ssize_t

  **Call shape [`H5Iget_name`](../../docs/core_catalog/bindings/document.lm2#L53530):**

  ```lm2
  document\hdf5\hdf5\H5Iget_name(input_id input_name input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Up to size characters of the name are returned in `name`;
  additional characters, if any, are not returned to the user
  application.

  \details_namelen{object,H5Iget_name}

  If the object identified by `id` is an attribute, as determined
  via H5Iget_type(), H5Iget_name() retrieves the name of the object
  to which that attribute is attached. To retrieve the name of the
  attribute itself, use H5Aget_name().

  If there is no name associated with the object identifier or if the
  name is NULL, H5Iget_name() returns 0 (zero).

  note: Note that an object in an HDF5 file may have multiple paths if there
  are multiple links pointing to it. This function may return any one of
  these paths. When possible, H5Iget_name() returns the path with which
  the object was opened.

  since: 1.6.0

  </details>

  **C implementation:** [H5I.c:852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-852)

  Source: [H5Ipublic.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=en#line-235) · [LMX adapter: document.lm2:53518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53518) · [H5Ipublic.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=en#line-272) · [LMX adapter: document.lm2:53518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53518)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ea79d9946398cad8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iget_ref`](../../docs/core_catalog/bindings/document.lm2#L42207)

  ------------------------------------------------------------------------- Function: H5Iget_ref

  **Result:** Success:    Reference count
  Failure:    -1

  -------------------------------------------------------------------------

  **Call shape [`H5Iget_ref`](../../docs/core_catalog/bindings/document.lm2#L42207):**

  ```lm2
  document\hdf5\hdf5\H5Iget_ref(input_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Retrieves the number of references outstanding for an ID.

  </details>

  **C implementation:** [H5I.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-460)

  Source: [H5I.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-449) · [H5Ipublic.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=en#line-364) · [LMX adapter: document.lm2:42191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42191)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ead5133a5dec9ca6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iget_type`](../../docs/core_catalog/bindings/document.lm2#L42175)

  id. If no valid type can be determined or the identifier submitted is invalid, the function returns #H5I_BADID.

  **Result:** Success:    A positive integer (corresponding to an H5I_type_t
  enum value for library ID types, but not for user
  ID types).
  Failure:    H5I_BADID

  -------------------------------------------------------------------------

  **Call shape [`H5Iget_type`](../../docs/core_catalog/bindings/document.lm2#L42175):**

  ```lm2
  document\hdf5\hdf5\H5Iget_type(input_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function is of particular use in determining the type of
  object closing function (H5Dclose(), H5Gclose(), etc.) to call
  after a call to H5Rdereference().

  -------------------------------------------------------------------------
  Function:    H5Iget_type

  Purpose:     The public version of H5I_get_type(), obtains a type number
  when given an ID.  The ID need not be the ID of an
  object which currently exists because the type number is
  encoded as part of the ID.

  note: Note that this function returns only the type of object that `id`
  would identify if it were valid; it does not determine whether `id`
  is valid identifier. Validity can be determined with a call to
  H5Iis_valid().

  since: 1.0.0

  </details>

  **C implementation:** [H5I.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-343)

  Source: [H5I.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-327) · [H5Ipublic.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=en#line-185) · [LMX adapter: document.lm2:42167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42167)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_91f7b31b574d40b1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iget_type_ref`](../../docs/core_catalog/bindings/document.lm2#L40460)

  H5Iget_type_ref() retrieves the reference count on an ID type. The reference count is used by the library to indicate when an ID type can be destroyed.

  **Result:** Returns the current reference count on success, negative on failure.

  Success:    Reference count
  Failure:    -1

  -------------------------------------------------------------------------

  **Call shape [`H5Iget_type_ref`](../../docs/core_catalog/bindings/document.lm2#L40460):**

  ```lm2
  document\hdf5\hdf5\H5Iget_type_ref(input_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The type parameter is the identifier for the ID type whose
  reference count is to be retrieved. This identifier must have been
  created by a call to H5Iregister_type().

  -------------------------------------------------------------------------
  Function:    H5Iget_type_ref

  Purpose:     Retrieves the number of references outstanding for a type.

  since: 1.8.0

  </details>

  **C implementation:** [H5I.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-560)

  Source: [H5I.c:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-549) · [H5Ipublic.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=en#line-511) · [LMX adapter: document.lm2:40441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-40441)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ff6c5df7fc5a9fa4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iinc_ref`](../../docs/core_catalog/bindings/document.lm2#L42215)

  ------------------------------------------------------------------------- Function: H5Iinc_ref

  **Result:** Success:    New reference count
  Failure:    -1

  -------------------------------------------------------------------------

  **Call shape [`H5Iinc_ref`](../../docs/core_catalog/bindings/document.lm2#L42215):**

  ```lm2
  document\hdf5\hdf5\H5Iinc_ref(input_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Increments the number of references outstanding for an ID.

  </details>

  **C implementation:** [H5I.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-431)

  Source: [H5I.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-420) · [H5Ipublic.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=en#line-273) · [LMX adapter: document.lm2:42191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42191)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8122ef68ff2dce32).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iinc_type_ref`](../../docs/core_catalog/bindings/document.lm2#L40469)

  H5Iinc_type_ref() increments the reference count on an ID type. The reference count is used by the library to indicate when an ID type can be destroyed.

  **Result:** Returns the current reference count on success, negative on failure.

  Success:    New reference count
  Failure:    -1

  -------------------------------------------------------------------------

  **Call shape [`H5Iinc_type_ref`](../../docs/core_catalog/bindings/document.lm2#L40469):**

  ```lm2
  document\hdf5\hdf5\H5Iinc_type_ref(input_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The type parameter is the identifier for the ID type whose
  reference count is to be incremented. This identifier must have
  been created by a call to H5Iregister_type().

  -------------------------------------------------------------------------
  Function:    H5Iinc_type_ref

  Purpose:     Increments the number of references outstanding for an ID type.

  since: 1.8.0

  </details>

  **C implementation:** [H5I.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-489)

  Source: [H5I.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-478) · [H5Ipublic.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=en#line-468) · [LMX adapter: document.lm2:40441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-40441)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_be6b686ed230a93e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iis_valid`](../../docs/core_catalog/bindings/document.lm2#L42187)

  Out-of-range values: negative, for example Previously-valid identifiers that have been released: for example, a dataset identifier for which the dataset has been closed

  **Result:** true/false/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Iis_valid`](../../docs/core_catalog/bindings/document.lm2#L42187):**

  ```lm2
  document\hdf5\hdf5\H5Iis_valid(input_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Iis_valid() can be used with any type of identifier: object
  identifier, property list identifier, attribute identifier, error
  message identifier, etc. When necessary, a call to H5Iget_type()
  can determine the type of object that the `id` identifies.

  -------------------------------------------------------------------------
  Function:    H5Iis_valid

  Purpose:     Check if the given id is valid.  An id is valid if it is in
  use and has an application reference count of at least 1.

  since: 1.8.3

  </details>

  **C implementation:** [H5I.c:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-591)

  Source: [H5I.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-580) · [H5Ipublic.h:647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=en#line-647) · [LMX adapter: document.lm2:42179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42179)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4a886d02a6721315).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iiterate`](../../docs/core_catalog/bindings/document.lm2#L43426)

  H5Iiterate() calls the callback function `op` for each member of the identifier type `type.` The callback function type for `op`, H5I_iterate_func_t, is defined in H5Ipublic.h as: this H5I_iterate_func_t_snip op takes as parameters the identifier and a pass through of op_data, and returns an herr_t.

  **Result:** The last value returned by `op`

  The last value returned by op

  -------------------------------------------------------------------------

  **Call shape [`H5Iiterate`](../../docs/core_catalog/bindings/document.lm2#L43426):**

  ```lm2
  document\hdf5\hdf5\H5Iiterate(input_type input_op input_op_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A positive return from op will cause the iteration to stop and
  H5Iiterate() will return the value returned by `op.` A negative
  return from `op` will cause the iteration to stop and H5Iiterate()
  will return failure. A zero return from `op` will allow iteration
  to continue, as long as there are other identifiers remaining in
  type.

  -------------------------------------------------------------------------
  Function:    H5Iiterate

  Purpose:     Call the callback function op for each member of the id
  type type.  op takes as parameters the id and a
  passthrough of op_data, and returns an herr_t.  A positive
  return from op will cause the iteration to stop and
  H5Iiterate will return the value returned by op.  A
  negative return from op will cause the iteration to stop
  and H5Iiterate will return failure.  A zero return from op
  will allow iteration to continue, as long as there are
  other ids remaining in type.

  Limitation:  Currently there is no way to start searching from where a
  previous search left off.

  warning: Adding or removing members of the identifier type during iteration
  will lead to undefined behavior.

  \callback_note

  since: 1.12.0

  </details>

  **C implementation:** [H5I.c:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-758)

  Source: [H5I.c:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-737) · [H5Ipublic.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=en#line-575) · [LMX adapter: document.lm2:43412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43412)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d835e3025ea3ce09).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Inmembers`](../../docs/core_catalog/bindings/document.lm2#L43512)

  H5Inmembers() returns the number of identifiers of the identifier type specified in `type.`

  **Result:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Inmembers`](../../docs/core_catalog/bindings/document.lm2#L43512):**

  ```lm2
  document\hdf5\hdf5\H5Inmembers(input_type input_num_members)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The number of identifiers is returned in `num_members.` If no
  identifiers of this type have been registered, the type does not
  exist, or it has been destroyed, `num_members` is returned with
  the value 0.

  -------------------------------------------------------------------------
  Function:    H5Inmembers

  Purpose:     Returns the number of members in a type.  Public interface to
  H5I_nmembers.  The public interface throws an error if the
  supplied type does not exist.  This is different than the
  private interface, which will just return 0.

  since: 1.8.0

  </details>

  **C implementation:** [H5I.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-148)

  Source: [H5I.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-135) · [H5Ipublic.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=en#line-609) · [LMX adapter: document.lm2:43503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43503)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_63ba381b0f479ae0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iobject_verify`](../../docs/core_catalog/bindings/document.lm2#L46299)

  H5Iobject_verify() returns a pointer to the memory referenced by id after verifying that `id` is of type `type.` This function is analogous to dereferencing a pointer in C with type checking.

  **Result:** Pointer to the object referenced by `id` on success, NULL on failure.

  Success:    Non-NULL object pointer associated with the
  specified ID.
  Failure:    NULL

  -------------------------------------------------------------------------

  **Call shape [`H5Iobject_verify`](../../docs/core_catalog/bindings/document.lm2#L46299):**

  ```lm2
  document\hdf5\hdf5\H5Iobject_verify(input_id input_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Iobject_verify

  Purpose:     Find an object pointer for the specified ID, verifying that
  its in a particular type.  Public interface to
  H5I_object_verify.

  note: H5Iobject_verify() does not change the ID it is called on in any way
  (as opposed to H5Iremove_verify(), which removes the ID from its
  type's hash table).

  see: H5Iregister()

  since: 1.8.0

  </details>

  **C implementation:** [H5I.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-309)

  Source: [H5I.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-295) · [H5Ipublic.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=en#line-128) · [LMX adapter: document.lm2:46287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46287)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_63182b54477d7125).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iregister`](../../docs/core_catalog/bindings/document.lm2#L43462)

  H5Iregister() creates and returns a new ID for an object.

  **Result:** \hid_t{object}

  Success:    New object ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Iregister`](../../docs/core_catalog/bindings/document.lm2#L43462):**

  ```lm2
  document\hdf5\hdf5\H5Iregister(input_type input_object)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The `type` parameter is the identifier for the ID type to which
  this new ID will belong. This identifier must have been created by
  a call to H5Iregister_type().

  The `object` parameter is a pointer to the memory which the new ID
  will be a reference to. This pointer will be stored by the library
  and returned via a call to H5Iobject_verify().

  -------------------------------------------------------------------------
  Function:    H5Iregister

  Purpose:     Register an object.

  since: 1.8.0

  </details>

  **C implementation:** [H5I.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-246)

  Source: [H5I.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-235) · [H5Ipublic.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=en#line-104) · [LMX adapter: document.lm2:43452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43452)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9456557d4f526d76).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iregister_future`](../../docs/core_catalog/bindings/document.lm2#L43484)

  H5Iregister_future() creates and returns a new ID for a "future" object. Future objects are a special kind of object and represent a placeholder for an object that has not yet been created or opened. The `realize_cb` will be invoked by the HDF5 library to 'realize' the future object as an actual object. A call to H5Iobject_verify() will invoke the `realize_cb` callback and if it successfully returns, will return the actual object, not the future object.

  **Result:** \hid_t{object}

  Success:    New future object ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Iregister_future`](../../docs/core_catalog/bindings/document.lm2#L43484):**

  ```lm2
  document\hdf5\hdf5\H5Iregister_future(input_type input_object input_realize_cb input_discard_cb)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The `type` parameter is the identifier for the ID type to which
  this new future ID will belong. This identifier may have been created
  by a call to H5Iregister_type() or may be one of the HDF5 pre-defined
  ID classes (e.g. H5I_FILE, H5I_GROUP, H5I_DATASPACE, etc).

  The `object` parameter is a pointer to the memory which the new ID
  will be a reference to. This pointer will be stored by the library,
  but will not be returned to a call to H5Iobject_verify() until the
  realize_cb callback has returned the actual pointer for the object.

  A  NULL value for `object` is allowed.

  The `realize_cb` parameter is a function pointer that will be
  invoked by the HDF5 library to convert a future object into an
  actual object.   The `realize_cb` function may be invoked by
  H5Iobject_verify() to return the actual object for a user-defined
  ID class (i.e. an ID class registered with H5Iregister_type()) or
  internally by the HDF5 library in order to use or get information
  from an HDF5 pre-defined ID type.  For example, the `realize_cb`
  for a future dataspace object will be called during the process
  of returning information from H5Sget_simple_extent_dims().

  Note that although the `realize_cb` routine returns
  an ID (as a parameter) for the actual object, the HDF5 library
  will swap the actual object in that ID for the future object in
  the future ID.  This ensures that the ID value for the object
  doesn't change for the user when the object is realized.

  Note that the `realize_cb` callback could receive a NULL value
  for a future object pointer, if one was used when H5Iregister_future()
  was initially called.  This is permitted as a means of allowing
  the `realize_cb` to act as a generator of new objects, without
  requiring creation of unnecessary future objects.

  It is an error to pass NULL for `realize_cb.`

  The `discard_cb` parameter is a function pointer that will be
  invoked by the HDF5 library to destroy a future object.  This
  callback will always be invoked for _every_ future object, whether
  the `realize_cb` is invoked on it or not.  It's possible that
  the `discard_cb` is invoked on a future object without the
  realize_cb being invoked, e.g. when a future ID is closed without
  requiring the future object to be realized into an actual one.

  Note that the `discard_cb` callback could receive a NULL value
  for a future object pointer, if one was used when H5Iregister_future()
  was initially called.

  It is an error to pass NULL for `discard_cb.`

  -------------------------------------------------------------------------
  Function:    H5Iregister_future

  Purpose:     Register a "future" object.

  note: The H5Iregister_future() function is primarily targeted at VOL connector
  authors and is _not_ designed for general-purpose application use.

  since: 1.14.0

  </details>

  **C implementation:** [H5I.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-274)

  Source: [H5I.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-263) · [H5Idevelop.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Idevelop.h&lang=en#line-58) · [LMX adapter: document.lm2:43467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43467)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_083cf3e83a0d9e09).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iregister_type1`](../../docs/core_catalog/bindings/document.lm2#L58765)

  H5Iregister_type1() allocates space for a new ID type and returns an identifier for it.

  **Result:** Returns the type identifier on success, negative on failure.

  **Call shape [`H5Iregister_type1`](../../docs/core_catalog/bindings/document.lm2#L58765):**

  ```lm2
  document\hdf5\hdf5\H5Iregister_type1(input_hash_size input_reserved input_free_func)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The `hash_size` parameter indicates the minimum size of the hash
  table used to store IDs in the new type. This parameter is unused
  in 1.8.13 and later, when the implementation of ID storage changed.

  The `reserved` parameter indicates the number of IDs in this new
  type to be reserved. Reserved IDs are valid IDs which are not
  associated with any storage within the library.

  The `free_func` parameter is a function pointer to a function
  which returns an herr_t and accepts a `void*.` The purpose of this
  function is to deallocate memory for a single ID. It will be called
  by H5Iclear_type() and H5Idestroy_type() on each ID. This function
  is NOT called by H5Iremove_verify(). The `void*` will be the same
  pointer which was passed in to the H5Iregister() function. The \p
  free_func function should return 0 on success and -1 on failure.

  since: 1.8.0
  deprecated: 2.0.0 Deprecated in favor of the function H5Iregister_type2()

  </details>

  **C implementation:** [H5Ideprec.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ideprec.c&lang=en#line-85)

  Source: [H5Ipublic.h:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=en#line-682) · [LMX adapter: document.lm2:58753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58753) · [H5Ipublic.h:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=en#line-717) · [LMX adapter: document.lm2:58753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58753)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6b0394fd4bbfe67c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iregister_type2`](../../docs/core_catalog/bindings/document.lm2#L58838)

  H5Iregister_type2() allocates space for a new ID type and returns an identifier for it.

  **Result:** Returns the type identifier on success, negative on failure.

  Success:    Type ID of the new type
  Failure:    H5I_BADID

  -------------------------------------------------------------------------

  **Call shape [`H5Iregister_type2`](../../docs/core_catalog/bindings/document.lm2#L58838):**

  ```lm2
  document\hdf5\hdf5\H5Iregister_type2(input_reserved input_free_func)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The `reserved` parameter indicates the number of IDs in this new
  type to be reserved. Reserved IDs are valid IDs which are not
  associated with any storage within the library.

  The `free_func` parameter is a function pointer to a function
  which returns an herr_t and accepts a `void*.` The purpose of this
  function is to deallocate memory for a single ID. It will be called
  by H5Iclear_type() and H5Idestroy_type() on each ID. This function
  is NOT called by H5Iremove_verify(). The `void*` will be the same
  pointer which was passed in to the H5Iregister() function. The \p
  free_func function should return 0 on success and -1 on failure.

  -------------------------------------------------------------------------
  Function:    H5Iregister_type2

  Purpose:     Public interface to H5I_register_type2.  Creates a new type
  of ID's to give out.  A specific number (RESERVED) of type
  entries may be reserved to enable "constant" values to be handed
  out which are valid IDs in the type, but which do not map to any
  data structures and are not allocated dynamically later.
  FREE_FUNC is called with an object pointer when the object is
  removed from the type.

  since: 2.0.0

  </details>

  **C implementation:** [H5I.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-92)

  Source: [H5I.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-75) · [H5Ipublic.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=en#line-388) · [LMX adapter: document.lm2:58828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58828)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3ec462f95d846561).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iremove_verify`](../../docs/core_catalog/bindings/document.lm2#L46311)

  H5Iremove_verify() first ensures that `id` belongs to `type.` If so, it removes `id` from its type and returns the pointer to the memory it referred to. This pointer is the same pointer that was placed in storage by H5Iregister(). If id does not belong to type, then NULL is returned.

  **Result:** Returns a pointer to the memory referred to by `id` on success,
  NULL on failure.

  Success:    A pointer to the object that was removed, the
  same pointer which would have been found by
  calling H5I_object().
  Failure:    NULL

  -------------------------------------------------------------------------

  **Call shape [`H5Iremove_verify`](../../docs/core_catalog/bindings/document.lm2#L46311):**

  ```lm2
  document\hdf5\hdf5\H5Iremove_verify(input_id input_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The `id` parameter is the ID which is to be removed from its type.

  The `type` parameter is the identifier for the ID type which `id`
  is supposed to belong to. This identifier must have been created by
  a call to H5Iregister_type().

  -------------------------------------------------------------------------
  Function:    H5Iremove_verify

  Purpose:     Removes the specified ID from its type, first checking that the
  type of the ID and the type type are the same.  Public interface to
  H5I__remove_verify.

  note: This function does NOT deallocate the memory that `id` refers to.
  The pointer returned by H5Iregister() must be deallocated by the user
  to avoid memory leaks.

  since: 1.8.0

  </details>

  **C implementation:** [H5I.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-373)

  Source: [H5I.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-358) · [H5Ipublic.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=en#line-153) · [LMX adapter: document.lm2:46287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46287)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ca7ab8b66dafe12c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Isearch`](../../docs/core_catalog/bindings/document.lm2#L43447)

  H5Isearch() searches through a given ID type to find an object that satisfies the criteria defined by `func.` If such an object is found, the pointer to the memory containing this object is returned. Otherwise, NULL is returned. To do this, `func` is called on every member of type `type.` The first member to satisfy func is returned.

  **Result:** Returns a pointer to the object which satisfies the search function
  on success, NULL on failure.

  Success:    The first object in the type for which FUNC
  returns non-zero. NULL if FUNC returned zero
  for every object in the type.

  Failure:    NULL

  -------------------------------------------------------------------------

  **Call shape [`H5Isearch`](../../docs/core_catalog/bindings/document.lm2#L43447):**

  ```lm2
  document\hdf5\hdf5\H5Isearch(input_type input_func input_key)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The `type` parameter is the identifier for the ID type which is to
  be searched. This identifier must have been created by a call to
  H5Iregister_type().

  The parameter `func` is a function pointer to a function which
  takes three parameters. The first parameter is a `void*` and will
  be a pointer to the object to be tested. This is the same object
  that was placed in storage using H5Iregister().

  The second
  parameter is a hid_t and is the ID of the object to be tested. The
  last parameter is a `void*.` This is the `key` parameter and can
  be used however the user finds helpful, or it can be ignored if it
  is not needed. `func` returns 0 if the object it is testing does
  not pass its criteria. A non-zero value should be returned if the
  object does pass its criteria.

  H5I_search_func_t is defined in
  H5Ipublic.h and is shown below.
  this H5I_search_func_t_snip
  The `key` parameter will be passed to the search function as a
  parameter. It can be used to further define the search at run-time.

  -------------------------------------------------------------------------
  Function:    H5Isearch

  Purpose:     Apply function FUNC to each member of type TYPE and return a
  pointer to the first object for which FUNC returns non-zero.
  The FUNC should take a pointer to the object and the KEY as
  arguments and return non-zero to terminate the search (zero
  to continue).  Public interface to H5I_search.

  Limitation:  Currently there is no way to start searching from where a
  previous search left off.

  since: 1.8.0

  </details>

  **C implementation:** [H5I.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-668)

  Source: [H5I.c:647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-647) · [H5Ipublic.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=en#line-532) · [LMX adapter: document.lm2:43431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43431)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8fb0d860a29b4870).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Itype_exists`](../../docs/core_catalog/bindings/document.lm2#L40437)

  H5Itype_exists() determines whether the given identifier type, type, is registered with the library.

  **Result:** \htri_t

  true/false/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Itype_exists`](../../docs/core_catalog/bindings/document.lm2#L40437):**

  ```lm2
  document\hdf5\hdf5\H5Itype_exists(input_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Itype_exists

  Purpose:     Query function to inform the user if a given type is
  currently registered with the library.

  since: 1.8.0

  </details>

  **C implementation:** [H5I.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-116)

  Source: [H5I.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-105) · [H5Ipublic.h:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=en#line-631) · [LMX adapter: document.lm2:40430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-40430)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1dde3716b7c51fa0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mclose`](../../docs/core_catalog/bindings/document.lm2#L42389)

  ------------------------------------------------------------------------- Function: H5Mclose

  **Result:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Mclose`](../../docs/core_catalog/bindings/document.lm2#L42389):**

  ```lm2
  document\hdf5\hdf5\H5Mclose(input_map_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Closes access to a map and releases resources used by it.
  It is illegal to subsequently use that same map ID in
  calls to other map functions.

  </details>

  **C implementation:** [H5M.c:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-638)

  Source: [H5M.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-626) · [H5Mpublic.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Mpublic.h&lang=en#line-320) · [LMX adapter: document.lm2:42382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42382)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_855d548ac0f15e7f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mclose_async`](../../docs/core_catalog/bindings/document.lm2#L44945)

  ------------------------------------------------------------------------- Function: H5Mclose_async

  **Result:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Mclose_async`](../../docs/core_catalog/bindings/document.lm2#L44945):**

  ```lm2
  document\hdf5\hdf5\H5Mclose_async(input_app_file input_app_func input_app_line input_map_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Asynchronous version of H5Mclose

  </details>

  **C implementation:** [H5M.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-668)

  Source: [H5M.c:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-658) · [H5Mpublic.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Mpublic.h&lang=en#line-344) · [LMX adapter: document.lm2:44927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44927)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fbcaf8205cfc8ce1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mcreate`](../../docs/core_catalog/bindings/document.lm2#L49743)

  H5Mcreate() creates a new map object for storing key-value pairs. The in-file datatype for keys is defined by `key_type_id` and the in-file datatype for values is defined by `val_type_id.` \p loc_id specifies the location to create the map object and \p name specifies the name of the link to the map object relative to loc_id.

  **Result:** \hid_t{map object}

  Success:    The object ID of the new map.

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Mcreate`](../../docs/core_catalog/bindings/document.lm2#L49743):**

  ```lm2
  document\hdf5\hdf5\H5Mcreate(input_loc_id input_name input_key_type_id input_val_type_id input_lcpl_id input_mcpl_id input_mapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Mcreate

  Purpose:     Creates a new map object for storing key-value pairs.  The
  in-file datatype for keys is defined by KEY_TYPE_ID and
  the in-file datatype for values is defined by VAL_TYPE_ID.
  LOC_ID specifies the location to create the map object and
  NAME specifies the name of the link to the object
  (relative to LOC_ID).  Other options can be specified
  through the property lists LCPL_ID, MCPL_ID, and MAPL_ID.

  since: 1.12.0

  </details>

  **C implementation:** [H5M.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-337)

  Source: [H5M.c:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-319) · [H5Mpublic.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Mpublic.h&lang=en#line-219) · [LMX adapter: document.lm2:49719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-49719)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e85e8a13080b96c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mcreate_anon`](../../docs/core_catalog/bindings/document.lm2#L42282)

  ------------------------------------------------------------------------- Function: H5Mcreate_anon

  **Result:** Success:    The object ID of the new map. The map should
  be linked into the group hierarchy before being closed or
  it will be deleted. The dataset should be
  closed when the caller is no longer interested
  in it.

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Mcreate_anon`](../../docs/core_catalog/bindings/document.lm2#L42282):**

  ```lm2
  document\hdf5\hdf5\H5Mcreate_anon(input_loc_id input_key_type_id input_val_type_id input_mcpl_id input_mapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Creates a new map object for storing key-value pairs.  The
  in-file datatype for keys is defined by KEY_TYPE_ID and
  the in-file datatype for values is defined by VAL_TYPE_ID.
  LOC_ID specifies the file to create the map object, but no
  link to the object is created.  Other options can be
  specified through the property lists MCPL_ID and MAPL_ID.

  The resulting ID should be linked into the file with
  H5Olink or it will be deleted when closed.

  </details>

  **C implementation:** [H5M.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-424)

  Source: [H5M.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-400) · [H5Mpublic.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Mpublic.h&lang=en#line-259) · [LMX adapter: document.lm2:42264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42264)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_cae17ff9b5b7b2cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mcreate_async`](../../docs/core_catalog/bindings/document.lm2#L44214)

  ------------------------------------------------------------------------- Function: H5Mcreate_async

  **Result:** Success:    The object ID of the new map.

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Mcreate_async`](../../docs/core_catalog/bindings/document.lm2#L44214):**

  ```lm2
  document\hdf5\hdf5\H5Mcreate_async(input_app_file input_app_func input_app_line input_loc_id input_name input_key_type_id input_val_type_id input_lcpl_id input_mcpl_id input_mapl_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Asynchronous version of H5Mcreate

  </details>

  **C implementation:** [H5M.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-365)

  Source: [H5M.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-353) · [H5Mpublic.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Mpublic.h&lang=en#line-251) · [LMX adapter: document.lm2:44182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44182)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f47253dbcf873d06).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mdelete`](../../docs/core_catalog/bindings/document.lm2#L51137)

  H5Mdelete() deletes a key-value pair from the map object specified by `map_id.` `key_mem_type_id` specifies the datatype for the provided key buffer key, and if different from that used to create the map object, the key will be internally converted to the datatype for the map object.

  **Result:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Mdelete`](../../docs/core_catalog/bindings/document.lm2#L51137):**

  ```lm2
  document\hdf5\hdf5\H5Mdelete(input_map_id input_key_mem_type_id input_key input_dxpl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Any further options can be specified through the property list `dxpl_id.`

  -------------------------------------------------------------------------
  Function:    H5Mdelete

  Purpose:     H5Mdelete deletes a key-value pair from the Map
  specified by MAP_ID. KEY_MEM_TYPE_ID specifies the
  datatype for the provided key buffers, and if different
  from that used to create the Map object, the key will be
  internally converted to the datatype for the map object.
  Any further options can be specified through the property
  list DXPL_ID.

  since: 1.12.0

  </details>

  **C implementation:** [H5M.c:1449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-1449)

  Source: [H5M.c:1433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-1433) · [H5Mpublic.h:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Mpublic.h&lang=en#line-642) · [LMX adapter: document.lm2:51122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51122)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_34a5f6a08806834f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mexists`](../../docs/core_catalog/bindings/document.lm2#L51206)

  H5Mexists() checks if the provided key is stored in the map object specified by `map_id.` If `key_mem_type_id` is different from that used to create the map object the key will be internally converted to the datatype for the map object for the query.

  **Result:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Mexists`](../../docs/core_catalog/bindings/document.lm2#L51206):**

  ```lm2
  document\hdf5\hdf5\H5Mexists(input_map_id input_key_mem_type_id input_key input_exists input_dxpl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Any further options can be specified through the property list
  dxpl_id.

  -------------------------------------------------------------------------
  Function:    H5Mexists

  Purpose:     H5Mexists checks if the provided key is stored in the map
  specified by MAP_ID. If KEY_MEM_TYPE_ID is different from
  that used to create the map object the key will be
  internally converted to the datatype for the map object
  for the query.

  since: 1.12.0

  </details>

  **C implementation:** [H5M.c:1222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-1222)

  Source: [H5M.c:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-1208) · [H5Mpublic.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Mpublic.h&lang=en#line-527) · [LMX adapter: document.lm2:51189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51189)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0cad4ab4d91134f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mget`](../../docs/core_catalog/bindings/document.lm2#L51184)

  H5Mget() retrieves from a map object specified by `map_id`, the value associated with the provided key `key.` `key_mem_type_id` and `val_mem_type_id` specify the datatypes for the provided key and value buffers.

  **Result:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Mget`](../../docs/core_catalog/bindings/document.lm2#L51184):**

  ```lm2
  document\hdf5\hdf5\H5Mget(input_map_id input_key_mem_type_id input_key input_val_mem_type_id input_value input_dxpl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Mget() retrieves from a map object specified by `map_id`, the value associated with the provided key `key.` `key_mem_type_id` and `val_mem_type_id` specify the datatypes for the provided key and value buffers. If if the datatype specified by \p key_mem_type_id is different from that used to create the map object the key will be internally converted to the datatype for the map object for the query, and if the datatype specified by \p val_mem_type_id is different from that used to create the map object the returned value will be converted to have a datatype as specified by `val_mem_type_id` before the function returns.

  Any further options can be specified through the property list
  dxpl_id.

  -------------------------------------------------------------------------
  Function:    H5Mget

  Purpose:     H5Mget retrieves, from the Map specified by MAP_ID, the
  value associated with the provided key.  KEY_MEM_TYPE_ID
  and VAL_MEM_TYPE_ID specify the datatypes for the provided
  KEY and VALUE buffers. If KEY_MEM_TYPE_ID is different
  from that used to create the map object, the key will be
  internally converted to the datatype for the map object
  for the query, and if VAL_MEM_TYPE_ID is different from
  that used to create the map object, the returned value
  will be converted to VAL_MEM_TYPE_ID before the function
  returns. Any further options can be specified through the
  property list DXPL_ID.

  since: 1.12.0

  </details>

  **C implementation:** [H5M.c:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-1150)

  Source: [H5M.c:1130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-1130) · [H5Mpublic.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Mpublic.h&lang=en#line-481) · [LMX adapter: document.lm2:51165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51165)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a0a80e63b26075ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mget_access_plist`](../../docs/core_catalog/bindings/document.lm2#L42354)

  ------------------------------------------------------------------------- Function: H5Mget_access_plist

  **Result:** Success:    ID for a copy of the map access
  property list.  The template should be
  released by calling H5Pclose().

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Mget_access_plist`](../../docs/core_catalog/bindings/document.lm2#L42354):**

  ```lm2
  document\hdf5\hdf5\H5Mget_access_plist(input_map_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Returns a copy of the map access property list.

  Description: H5Mget_access_plist returns the map access property
  list identifier of the specified map.

  </details>

  **C implementation:** [H5M.c:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-867)

  Source: [H5M.c:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-850) · [H5Mpublic.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Mpublic.h&lang=en#line-403) · [LMX adapter: document.lm2:42346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42346)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c41499fa764b41b0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mget_async`](../../docs/core_catalog/bindings/document.lm2#L45066)

  ------------------------------------------------------------------------- Function: H5Mget_async

  **Result:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Mget_async`](../../docs/core_catalog/bindings/document.lm2#L45066):**

  ```lm2
  document\hdf5\hdf5\H5Mget_async(input_app_file input_app_func input_app_line input_map_id input_key_mem_type_id input_key input_val_mem_type_id input_value input_dxpl_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Asynchronous version of H5Mget

  </details>

  **C implementation:** [H5M.c:1176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-1176)

  Source: [H5M.c:1166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-1166) · [H5Mpublic.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Mpublic.h&lang=en#line-519) · [LMX adapter: document.lm2:45038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45038)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7a86bb8675709502).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mget_count`](../../docs/core_catalog/bindings/document.lm2#L54096)

  H5Mget_count() retrieves the number of key-value pairs stored in a map specified by map_id.

  **Result:** \herr_t

  **Call shape [`H5Mget_count`](../../docs/core_catalog/bindings/document.lm2#L54096):**

  ```lm2
  document\hdf5\hdf5\H5Mget_count(input_map_id input_count input_dxpl_id)
  ```

  <a id="worked-capi_53553a851c4a1597"></a>
  **LMX example · `H5Mget_count`**

  Check the HDF5 status after `H5Mget_count`.

  ```lm2
  document\hdf5\hdf5\herr_t: status := document\hdf5\hdf5\H5Mget_count(map_id count dxpl_id)
  int: failed := status < 0
  ```

  Negative values indicate an error. Zero and positive values pass this check.

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.12.0

  </details>

  **C implementation:** [H5M.c:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-910)

  Source: [H5Mpublic.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Mpublic.h&lang=en#line-419) · [LMX adapter: document.lm2:54085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54085) · [H5Mpublic.h:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Mpublic.h&lang=en#line-435) · [LMX adapter: document.lm2:54085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54085)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_53553a851c4a1597).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L42362)

  ------------------------------------------------------------------------- Function: H5Mget_create_plist

  **Result:** Success:    ID for a copy of the map creation
  property list.  The template should be
  released by calling H5P_close().

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Mget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L42362):**

  ```lm2
  document\hdf5\hdf5\H5Mget_create_plist(input_map_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Returns a copy of the map creation property list.

  </details>

  **C implementation:** [H5M.c:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-820)

  Source: [H5M.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-806) · [H5Mpublic.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Mpublic.h&lang=en#line-384) · [LMX adapter: document.lm2:42346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42346)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c4b7f684259ca313).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mget_key_type`](../../docs/core_catalog/bindings/document.lm2#L42370)

  ------------------------------------------------------------------------- Function: H5Mget_key_type

  **Result:** Success:    ID for a copy of the datatype. The data
  type should be released by calling
  H5Tclose().

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Mget_key_type`](../../docs/core_catalog/bindings/document.lm2#L42370):**

  ```lm2
  document\hdf5\hdf5\H5Mget_key_type(input_map_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Returns a copy of the key datatype for a map.

  </details>

  **C implementation:** [H5M.c:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-732)

  Source: [H5M.c:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-718) · [H5Mpublic.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Mpublic.h&lang=en#line-350) · [LMX adapter: document.lm2:42346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42346)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b8ad36a230cabf7e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mget_val_type`](../../docs/core_catalog/bindings/document.lm2#L42378)

  ------------------------------------------------------------------------- Function: H5Mget_val_type

  **Result:** Success:    ID for a copy of the datatype. The data
  type should be released by calling
  H5Tclose().

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Mget_val_type`](../../docs/core_catalog/bindings/document.lm2#L42378):**

  ```lm2
  document\hdf5\hdf5\H5Mget_val_type(input_map_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Returns a copy of the value datatype for a map.

  </details>

  **C implementation:** [H5M.c:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-776)

  Source: [H5M.c:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-762) · [H5Mpublic.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Mpublic.h&lang=en#line-367) · [LMX adapter: document.lm2:42346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42346)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6c3733dc90c1fb4e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Miterate`](../../docs/core_catalog/bindings/document.lm2#L54122)

  H5Miterate() iterates over all key-value pairs stored in the map object specified by `map_id`, making the callback specified by \p op for each. The `idx` parameter is an in/out parameter that may be used to restart a previously interrupted iteration. At the start of iteration `idx` should be set to 0, and to restart iteration at the same location on a subsequent call to H5Miterate(), `idx` should be the same value as returned by the previous call.

  **Result:** \herr_t

  Last value returned by op

  -------------------------------------------------------------------------

  **Call shape [`H5Miterate`](../../docs/core_catalog/bindings/document.lm2#L54122):**

  ```lm2
  document\hdf5\hdf5\H5Miterate(input_map_id input_idx input_key_mem_type_id input_op input_op_data input_dxpl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Miterate() iterates over all key-value pairs stored in the map object specified by `map_id`, making the callback specified by \p op for each. The `idx` parameter is an in/out parameter that may be used to restart a previously interrupted iteration. At the start of iteration `idx` should be set to 0, and to restart iteration at the same location on a subsequent call to H5Miterate(), `idx` should be the same value as returned by the previous call.

  Iterate callback is defined as: this H5M_iterate_t_snip The `key` parameter is the buffer for the key for this iteration, converted to the datatype specified by `key_mem_type_id.` The \p op_data parameter is a simple pass through of the value passed to H5Miterate(), which can be used to store application-defined data for iteration. A negative return value from this function will cause H5Miterate() to issue an error, while a positive return value will cause H5Miterate() to stop iterating and return this value without issuing an error. A return value of zero allows iteration to continue.

  Any further options can be specified through the property list `dxpl_id.`

  -------------------------------------------------------------------------
  Function:    H5Miterate

  Purpose:     H5Miterate iterates over all key-value pairs stored in the
  map specified by MAP_ID, making the callback specified by
  OP for each. The IDX parameter is an in/out parameter that
  may be used to restart a previously interrupted iteration.
  At the start of iteration IDX should be set to 0, and to
  restart iteration at the same location on a subsequent
  call to H5Miterate, IDX should be the same value as
  returned by the previous call.

  H5M_iterate_t is defined as:
  herr_t (*H5M_iterate_t)(hid_t map_id, const void *key,
  void *ctx)

  The KEY parameter is the buffer for the key for this
  iteration, converted to the datatype specified by
  KEY_MEM_TYPE_ID. The OP_DATA parameter is a simple pass
  through of the value passed to H5Miterate, which can be
  used to store application-defined data for iteration. A
  negative return value from this function will cause
  H5Miterate to issue an error, while a positive return
  value will cause H5Miterate to stop iterating and return
  this value without issuing an error. A return value of
  zero allows iteration to continue.

  warning: Adding or removing key-value pairs to the map during iteration
  will lead to undefined behavior.

  \callback_note

  since: 1.12.0

  </details>

  **C implementation:** [H5M.c:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-1296)

  Source: [H5M.c:1264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-1264) · [H5Mpublic.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Mpublic.h&lang=en#line-552) · [LMX adapter: document.lm2:54101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54101)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_19e0caa2fdd17d7a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Miterate_by_name`](../../docs/core_catalog/bindings/document.lm2#L50434)

  H5Miterate_by_name() iterates over all key-value pairs stored in the map object specified by `map_id`, making the callback specified by op for each. The `idx` parameter is an in/out parameter that may be used to restart a previously interrupted iteration. At the start of iteration `idx` should be set to 0, and to restart iteration at the same location on a subsequent call to H5Miterate(), `idx` should be the same value as returned by the previous call.

  **Result:** \herr_t

  Last value returned by op

  -------------------------------------------------------------------------

  **Call shape [`H5Miterate_by_name`](../../docs/core_catalog/bindings/document.lm2#L50434):**

  ```lm2
  document\hdf5\hdf5\H5Miterate_by_name(input_loc_id input_map_name input_idx input_key_mem_type_id input_op input_op_data input_dxpl_id input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Miterate_by_name() iterates over all key-value pairs stored in the map object specified by `map_id`, making the callback specified by op for each. The `idx` parameter is an in/out parameter that may be used to restart a previously interrupted iteration. At the start of iteration `idx` should be set to 0, and to restart iteration at the same location on a subsequent call to H5Miterate(), `idx` should be the same value as returned by the previous call.

  Iterate callback is defined as: this H5M_iterate_t_snip The`key` parameter is the buffer for the key for this iteration, converted to the datatype specified by `key_mem_type_id.` The \p op_data parameter is a simple pass through of the value passed to H5Miterate(), which can be used to store application-defined data for iteration. A negative return value from this function will cause H5Miterate() to issue an error, while a positive return value will cause H5Miterate() to stop iterating and return this value without issuing an error. A return value of zero allows iteration to continue.

  Any further options can be specified through the property list `dxpl_id.`

  -------------------------------------------------------------------------
  Function:    H5Miterate_by_name

  Purpose:     H5Miterate_by_name iterates over all key-value pairs
  stored in the map specified by MAP_ID, making the callback
  specified by OP for each. The IDX parameter is an in/out
  parameter that may be used to restart a previously
  interrupted iteration.  At the start of iteration IDX
  should be set to 0, and to restart iteration at the same
  location on a subsequent call to H5Miterate, IDX should be
  the same value as returned by the previous call.

  H5M_iterate_t is defined as:
  herr_t (*H5M_iterate_t)(hid_t map_id, const void *key,
  void *ctx)

  The KEY parameter is the buffer for the key for this
  iteration, converted to the datatype specified by
  KEY_MEM_TYPE_ID. The OP_DATA parameter is a simple pass
  through of the value passed to H5Miterate, which can be
  used to store application-defined data for iteration. A
  negative return value from this function will cause
  H5Miterate to issue an error, while a positive return
  value will cause H5Miterate to stop iterating and return
  this value without issuing an error. A return value of
  zero allows iteration to continue.

  warning: Adding or removing key-value pairs to the map during iteration
  will lead to undefined behavior.

  \callback_note

  since: 1.12.0

  </details>

  **C implementation:** [H5M.c:1377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-1377)

  Source: [H5M.c:1345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-1345) · [H5Mpublic.h:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Mpublic.h&lang=en#line-596) · [LMX adapter: document.lm2:50409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50409)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8e6fbb7576d85d28).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mopen`](../../docs/core_catalog/bindings/document.lm2#L49393)

  H5Mopen() finds a map object specified by `name` under the location specified by `loc_id.` The map object should be close with H5Mclose() when the application is not longer interested in accessing it.

  **Result:** \hid_t{map object}

  Success:    Object ID of the map

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Mopen`](../../docs/core_catalog/bindings/document.lm2#L49393):**

  ```lm2
  document\hdf5\hdf5\H5Mopen(input_loc_id input_name input_mapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ------------------------------------------------------------------------
  Function:    H5Mopen

  Purpose:     Finds a map named NAME at LOC_ID, opens it, and returns
  its ID. The map should be close when the caller is no
  longer interested in it.

  Takes a map access property list

  since: 1.12.0

  </details>

  **C implementation:** [H5M.c:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-567)

  Source: [H5M.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-551) · [H5Mpublic.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Mpublic.h&lang=en#line-289) · [LMX adapter: document.lm2:49379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-49379)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_44cf859111e0dadb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mopen_async`](../../docs/core_catalog/bindings/document.lm2#L44567)

  ------------------------------------------------------------------------ Function: H5Mopen_async

  **Result:** Success:    Object ID of the map

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Mopen_async`](../../docs/core_catalog/bindings/document.lm2#L44567):**

  ```lm2
  document\hdf5\hdf5\H5Mopen_async(input_app_file input_app_func input_app_line input_loc_id input_name input_mapl_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Asynchronous version of H5Mopen

  </details>

  **C implementation:** [H5M.c:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-593)

  Source: [H5M.c:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-581) · [H5Mpublic.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Mpublic.h&lang=en#line-314) · [LMX adapter: document.lm2:44543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44543)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1d94b7d0994b8f85).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mput`](../../docs/core_catalog/bindings/document.lm2#L51160)

  H5Mput() adds a key-value pair to a map object specified by \p map_id, or updates the value for the specified key if one was set previously.

  **Result:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Mput`](../../docs/core_catalog/bindings/document.lm2#L51160):**

  ```lm2
  document\hdf5\hdf5\H5Mput(input_map_id input_key_mem_type_id input_key input_val_mem_type_id input_value input_dxpl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  key_mem_type_id and `val_mem_type_id` specify the datatypes for
  the provided key and value buffers, and if different from those used
  to create the map object, the key and value will be internally
  converted to the datatypes for the map object.

  Any further options can be specified through the property list
  dxpl_id.

  -------------------------------------------------------------------------
  Function:    H5Mput

  Purpose:     H5Mput adds a key-value pair to the Map specified by
  MAP_ID, or updates the value for the specified key if one
  was set previously. KEY_MEM_TYPE_ID and VAL_MEM_TYPE_ID
  specify the datatypes for the provided KEY and VALUE
  buffers, and if different from those used to create the
  map object, the key and value will be internally converted
  to the datatypes for the map object. Any further options
  can be specified through the property list DXPL_ID.

  since: 1.12.0

  </details>

  **C implementation:** [H5M.c:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-1018)

  Source: [H5M.c:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-1001) · [H5Mpublic.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Mpublic.h&lang=en#line-437) · [LMX adapter: document.lm2:51142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51142)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fec1989f7fababb0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mput_async`](../../docs/core_catalog/bindings/document.lm2#L45099)

  ------------------------------------------------------------------------- Function: H5Mput_async

  **Result:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Mput_async`](../../docs/core_catalog/bindings/document.lm2#L45099):**

  ```lm2
  document\hdf5\hdf5\H5Mput_async(input_app_file input_app_func input_app_line input_map_id input_key_mem_type_id input_key input_val_mem_type_id input_value input_dxpl_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Asynchronous version of H5Mput

  </details>

  **C implementation:** [H5M.c:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-1044)

  Source: [H5M.c:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-1034) · [H5Mpublic.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Mpublic.h&lang=en#line-473) · [LMX adapter: document.lm2:45071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45071)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ced5f8e9346d6f36).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5check_version`](../../docs/core_catalog/bindings/document.lm2#L59295)

  H5check_version() verifies that the version of the HDF5 library with which an application was compiled, as indicated by the passed parameters, matches the version of the HDF5 library against which the application is currently linked.

  **Result:** \herr_t

  **Call shape [`H5check_version`](../../docs/core_catalog/bindings/document.lm2#L59295):**

  ```lm2
  document\hdf5\hdf5\H5check_version(input_majnum input_minnum input_relnum)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  majnum is the major version number of the HDF library with which
  the application was compiled, `minnum` is the minor version
  number, and `relnum` is the release number. Consider the following
  example:

  An official HDF5 release is labelled as follows:
  HDF5 Release \TText{\<majnum\>.\<minnum\>.\<relnum\>}\n
  For example, in HDF5 Release 1.8.5:
  1 is the major version number, `majnum.`
  8 is the minor version number, `minnum.`
  5 is the release number, `relnum.`

  As stated above, H5check_version() first verifies that the version
  of the HDF5 library with which an application was compiled matches
  the version of the HDF5 library against which the application is
  currently linked. If this check fails, H5check_version() causes the
  application to abort (by means of a standard C abort() call) and
  prints information that is usually useful for debugging. This
  precaution is taken to avoid the risks of data corruption or
  segmentation faults.

  The most common cause of this failure is that an application was
  compiled with one version of HDF5 and is dynamically linked with a
  different version different version.

  If the above test passes, H5check_version() proceeds to verify the
  consistency of additional library version information. This is
  designed to catch source code inconsistencies that do not normally
  cause failures; if this check reveals an inconsistency, an
  informational warning is printed but the application is allowed to
  run.

  since: 1.0.0

  </details>

  **C implementation:** [H5.c:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=en#line-1034)

  Source: [H5public.h:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5public.h&lang=en#line-717) · [LMX adapter: document.lm2:59282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-59282) · [H5public.h:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5public.h&lang=en#line-766) · [LMX adapter: document.lm2:59282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-59282)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ba203ec55e9a0205).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5close`](../../docs/core_catalog/bindings/document.lm2#L58901)

  ------------------------------------------------------------------------- Function: H5close

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5close`](../../docs/core_catalog/bindings/document.lm2#L58901):**

  ```lm2
  document\hdf5\hdf5\H5close()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:    Terminate the library and release all resources.

  </details>

  **C implementation:** [H5.c:1120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=en#line-1120)

  Source: [H5.c:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=en#line-1110) · [H5public.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5public.h&lang=en#line-567) · [LMX adapter: document.lm2:58885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58885)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1a0efdbe661f255a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5is_library_terminating`](../../docs/core_catalog/bindings/document.lm2#L59140)

  H5is_library_terminating() queries whether the HDF5 library is in the process of shutting down. The `is_terminating` flag will only be set to true after shutdown starts, it will be false before the library has been initialized, while the library is initialized, and after it has been closed. The value of `is_terminating` is undefined if this routine fails.

  **Result:** \herr_t

  **Call shape [`H5is_library_terminating`](../../docs/core_catalog/bindings/document.lm2#L59140):**

  ```lm2
  document\hdf5\hdf5\H5is_library_terminating(input_is_terminating)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.14.0

  </details>

  **C implementation:** [H5.c:1291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=en#line-1291)

  Source: [H5public.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5public.h&lang=en#line-767) · [LMX adapter: document.lm2:59130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-59130) · [H5public.h:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5public.h&lang=en#line-782) · [LMX adapter: document.lm2:59130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-59130)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ef104d1a9c9e53c9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5is_library_threadsafe`](../../docs/core_catalog/bindings/document.lm2#L59153)

  The HDF5 library, although not internally multi-threaded, can be built with a thread-safety feature enabled that protects internal data structures with a mutex. In certain circumstances, it may be useful to determine, at run-time, whether the linked HDF5 library was built with the thread-safety feature enabled.

  **Result:** \herr_t

  **Call shape [`H5is_library_threadsafe`](../../docs/core_catalog/bindings/document.lm2#L59153):**

  ```lm2
  document\hdf5\hdf5\H5is_library_threadsafe(input_is_ts)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.10.0

  </details>

  **C implementation:** [H5.c:1257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=en#line-1257)

  Source: [H5public.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5public.h&lang=en#line-783) · [LMX adapter: document.lm2:59144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-59144) · [H5public.h:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5public.h&lang=en#line-801) · [LMX adapter: document.lm2:59144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-59144)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_084bde637358dcb6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

<a id="purpose-errors"></a>
## Diagnostics and asynchronous events

An error stack retains details of failed operations. An event set collects asynchronous actions and supports waiting, cancellation and error inspection.

| Arguments | Meaning and use |
| --- | --- |
| `name` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `func`, `client_data`, `ctx` | An iteration/conversion callback and its user state. The callback receives current-object information according to its contract. |
| `err_stack`, `stack_id`, `msg`, `estack_id`, `direction`, `size`, `maj`, `min` | An error stack, traversal direction and message with major/minor codes. Stream is the diagnostic output, and file/line identifies its origin. |
| `es_id`, `err_occurred`, `request`, `requests`, `timeout`, `num_in_progress`, `num_not_canceled` | An event set or asynchronous request; wait/cancel reports state and counts of pending/not-cancelled operations. Timeout bounds the wait as specified by HDF5. |

- [`document\hdf5\H5EScancel`](../../docs/core_catalog/bindings/document.lm2#L54712)

  H5EScancel() attempts to cancel operations in an event set specified by `es_id.` H5ES_NONE is a valid value for `es_id`, but functions as a no-op.

  **Result:** \herr_t

  **Call shape [`H5EScancel`](../../docs/core_catalog/bindings/document.lm2#L54712):**

  ```lm2
  document\hdf5\hdf5\H5EScancel(input_es_id input_num_not_canceled input_err_occurred)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.14.0

  </details>

  **C implementation:** [H5ES.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=en#line-327)

  Source: [H5ESpublic.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ESpublic.h&lang=en#line-200) · [LMX adapter: document.lm2:54700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54700) · [H5ESpublic.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ESpublic.h&lang=en#line-216) · [LMX adapter: document.lm2:54700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54700)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a3032c8bb3383add).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESclose`](../../docs/core_catalog/bindings/document.lm2#L41952)

  ------------------------------------------------------------------------- Function: H5ESclose

  **Result:** SUCCEED / FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5ESclose`](../../docs/core_catalog/bindings/document.lm2#L41952):**

  ```lm2
  document\hdf5\hdf5\H5ESclose(input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Closes an event set.

  Note:        Fails if active operations are present.

  Note:        H5ES_NONE is a valid value for 'es_id', but functions as a no-op

  </details>

  **C implementation:** [H5ES.c:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=en#line-609)

  Source: [H5ES.c:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=en#line-595) · [H5ESpublic.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ESpublic.h&lang=en#line-372) · [LMX adapter: document.lm2:41945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-41945)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9d6e92d439a6495b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5EScreate`](../../docs/core_catalog/bindings/document.lm2#L58936)

  ------------------------------------------------------------------------- Function: H5EScreate

  **Result:** Success:    An ID for the event set
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5EScreate`](../../docs/core_catalog/bindings/document.lm2#L58936):**

  ```lm2
  document\hdf5\hdf5\H5EScreate()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Creates an event set.

  </details>

  **C implementation:** [H5ES.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=en#line-80)

  Source: [H5ES.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=en#line-69) · [H5ESpublic.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ESpublic.h&lang=en#line-152) · [LMX adapter: document.lm2:58928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58928)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1e7658a2dadf8254).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESfree_err_info`](../../docs/core_catalog/bindings/document.lm2#L58676)

  ------------------------------------------------------------------------- Function: H5ESfree_err_info

  **Result:** \herr_t

  SUCCEED / FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5ESfree_err_info`](../../docs/core_catalog/bindings/document.lm2#L58676):**

  ```lm2
  document\hdf5\hdf5\H5ESfree_err_info(input_num_err_info input_err_info)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Convenience routine to free 1+ H5ES_err_info_t structs.

  since: 1.14.0

  </details>

  **C implementation:** [H5ES.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=en#line-486)

  Source: [H5ES.c:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=en#line-476) · [H5ESpublic.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ESpublic.h&lang=en#line-318) · [LMX adapter: document.lm2:58667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58667)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ff1e6d93ff6246ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESget_count`](../../docs/core_catalog/bindings/document.lm2#L54617)

  H5ESget_count() retrieves number of events in an event set specified by `es_id.`

  **Result:** \herr_t

  **Call shape [`H5ESget_count`](../../docs/core_catalog/bindings/document.lm2#L54617):**

  ```lm2
  document\hdf5\hdf5\H5ESget_count(input_es_id input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.14.0

  </details>

  **C implementation:** [H5ES.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=en#line-148)

  Source: [H5ESpublic.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ESpublic.h&lang=en#line-218) · [LMX adapter: document.lm2:54608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54608) · [H5ESpublic.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ESpublic.h&lang=en#line-233) · [LMX adapter: document.lm2:54608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54608)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5b4596ea4272cecb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESget_err_count`](../../docs/core_catalog/bindings/document.lm2#L54630)

  H5ESget_err_count() retrieves the number of failed operations in an event set specified by `es_id.`

  **Result:** \herr_t

  **Call shape [`H5ESget_err_count`](../../docs/core_catalog/bindings/document.lm2#L54630):**

  ```lm2
  document\hdf5\hdf5\H5ESget_err_count(input_es_id input_num_errs)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The function does not wait for active operations to complete, so
  count may not include all failures.

  since: 1.14.0

  </details>

  **C implementation:** [H5ES.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=en#line-404)

  Source: [H5ESpublic.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ESpublic.h&lang=en#line-274) · [LMX adapter: document.lm2:54621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54621) · [H5ESpublic.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ESpublic.h&lang=en#line-292) · [LMX adapter: document.lm2:54621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54621)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e51a68d38c2d3cc1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESget_err_info`](../../docs/core_catalog/bindings/document.lm2#L55536)

  H5ESget_err_info() retrieves information about failed operations in an event set specified by `es_id.` The strings retrieved for each error info must be released by calling H5free_memory().

  **Result:** \herr_t

  **Call shape [`H5ESget_err_info`](../../docs/core_catalog/bindings/document.lm2#L55536):**

  ```lm2
  document\hdf5\hdf5\H5ESget_err_info(input_es_id input_num_err_info input_err_info input_err_cleared)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Below is the description of the `H5ES_err_info_t` structure:
  this H5ES_err_info_t_snip
  \click4more

  since: 1.14.0

  </details>

  **C implementation:** [H5ES.c:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=en#line-446)

  Source: [H5ESpublic.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ESpublic.h&lang=en#line-294) · [LMX adapter: document.lm2:55522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55522) · [H5ESpublic.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ESpublic.h&lang=en#line-316) · [LMX adapter: document.lm2:55522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55522)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1fb746707012d8a4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESget_err_status`](../../docs/core_catalog/bindings/document.lm2#L54244)

  H5ESget_err_status() checks if event set specified by es_id has failed operations.

  **Result:** \herr_t

  **Call shape [`H5ESget_err_status`](../../docs/core_catalog/bindings/document.lm2#L54244):**

  ```lm2
  document\hdf5\hdf5\H5ESget_err_status(input_es_id input_err_occurred)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.14.0

  </details>

  **C implementation:** [H5ES.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=en#line-366)

  Source: [H5ESpublic.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ESpublic.h&lang=en#line-256) · [LMX adapter: document.lm2:54235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54235) · [H5ESpublic.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ESpublic.h&lang=en#line-272) · [LMX adapter: document.lm2:54235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54235)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_875fbddd740ad7aa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESget_op_counter`](../../docs/core_catalog/bindings/document.lm2#L55166)

  H5ESget_op_counter() retrieves the current accumulative count of event set operations since the event set creation of `es_id.`

  **Result:** \herr_t

  **Call shape [`H5ESget_op_counter`](../../docs/core_catalog/bindings/document.lm2#L55166):**

  ```lm2
  document\hdf5\hdf5\H5ESget_op_counter(input_es_id input_counter)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This is designed for wrapper libraries mainly, to use as a mechanism
  for matching operations inserted into the event set with possible
  errors that occur.

  since: 1.14.0

  </details>

  **C implementation:** [H5ES.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=en#line-188)

  Source: [H5ESpublic.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ESpublic.h&lang=en#line-235) · [LMX adapter: document.lm2:55156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55156) · [H5ESpublic.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ESpublic.h&lang=en#line-254) · [LMX adapter: document.lm2:55156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55156)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a99c63ee7780723d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESget_requests`](../../docs/core_catalog/bindings/document.lm2#L47191)

  **Call shape [`H5ESget_requests`](../../docs/core_catalog/bindings/document.lm2#L47191):**

  ```lm2
  document\hdf5\hdf5\H5ESget_requests(input_es_id input_order input_connector_ids input_requests input_array_len input_count)
  ```

  **C implementation:** [H5ES.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=en#line-235)

  Source: [H5ESdevelop.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ESdevelop.h&lang=en#line-45) · [LMX adapter: document.lm2:47176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47176)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f8d6135dab601960).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESinsert_request`](../../docs/core_catalog/bindings/document.lm2#L51396)

  ------------------------------------------------------------------------- Function: H5ESinsert_request

  **Result:** SUCCEED / FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5ESinsert_request`](../../docs/core_catalog/bindings/document.lm2#L51396):**

  ```lm2
  document\hdf5\hdf5\H5ESinsert_request(input_es_id input_connector_id input_request)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Insert a request from a VOL connector into an event set.

  Note:        This function is primarily targeted at VOL connector
  authors and is _not_ designed for general-purpose application use.

  </details>

  **C implementation:** [H5ES.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=en#line-112)

  Source: [H5ES.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=en#line-99) · [H5ESdevelop.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ESdevelop.h&lang=en#line-44) · [LMX adapter: document.lm2:51385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51385)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8cc2793685d387c8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESregister_complete_func`](../../docs/core_catalog/bindings/document.lm2#L45955)

  Only one complete callback can be registered for each event set. Registering a new callback will replace the existing one. H5ES_NONE is a valid value for 'es_id', but functions as a no-op

  **Result:** \herr_t

  SUCCEED / FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5ESregister_complete_func`](../../docs/core_catalog/bindings/document.lm2#L45955):**

  ```lm2
  document\hdf5\hdf5\H5ESregister_complete_func(input_es_id input_func input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5ESregister_complete_func

  Purpose:     Registers a callback to invoke when an operation completes
  within an event set.

  Note:        Only one complete callback can be registered for each event set.
  Registering a new callback will replace the existing one.

  Note:        H5ES_NONE is a valid value for 'es_id', but functions as a no-op

  since: 1.14.0

  </details>

  **C implementation:** [H5ES.c:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=en#line-570)

  Source: [H5ES.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=en#line-554) · [H5ESpublic.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ESpublic.h&lang=en#line-352) · [LMX adapter: document.lm2:45943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45943)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_09b5a8363d28c129).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESregister_insert_func`](../../docs/core_catalog/bindings/document.lm2#L45972)

  Only one insert callback can be registered for each event set. Registering a new callback will replace the existing one. H5ES_NONE is a valid value for 'es_id', but functions as a no-op

  **Result:** \herr_t

  SUCCEED / FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5ESregister_insert_func`](../../docs/core_catalog/bindings/document.lm2#L45972):**

  ```lm2
  document\hdf5\hdf5\H5ESregister_insert_func(input_es_id input_func input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5ESregister_insert_func

  Purpose:     Registers a callback to invoke when a new operation is inserted
  into an event set.

  Note:        Only one insert callback can be registered for each event set.
  Registering a new callback will replace the existing one.

  Note:        H5ES_NONE is a valid value for 'es_id', but functions as a no-op

  since: 1.14.0

  </details>

  **C implementation:** [H5ES.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=en#line-529)

  Source: [H5ES.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=en#line-513) · [H5ESpublic.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ESpublic.h&lang=en#line-332) · [LMX adapter: document.lm2:45960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45960)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6e2fbe47efb49f4f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESwait`](../../docs/core_catalog/bindings/document.lm2#L56286)

  H5ESwait() waits for operations in an event set `es_id` to wait with `timeout.`

  **Result:** \herr_t

  **Call shape [`H5ESwait`](../../docs/core_catalog/bindings/document.lm2#L56286):**

  ```lm2
  document\hdf5\hdf5\H5ESwait(input_es_id input_timeout input_num_in_progress input_err_occurred)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Timeout value is in nanoseconds, and is for the H5ESwait() call and
  not for each individual operation in the event set. For example, if
  "10" is passed as a timeout value and the event set waited 4
  nanoseconds for the first operation to complete, the remaining
  operations would be allowed to wait for at most 6 nanoseconds more,
  i.e., the timeout value used across all operations in the event set
  until it reaches 0, then any remaining operations are only checked
  for completion, not waited on.

  This call will stop waiting on operations and will return
  immediately if an operation fails. If a failure occurs, the value
  returned for the number of operations in progress may be inaccurate.

  since: 1.14.0

  </details>

  **C implementation:** [H5ES.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=en#line-288)

  Source: [H5ESpublic.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ESpublic.h&lang=en#line-167) · [LMX adapter: document.lm2:56273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56273) · [H5ESpublic.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ESpublic.h&lang=en#line-198) · [LMX adapter: document.lm2:56273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56273)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_96c7133f8f137bfc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eappend_stack`](../../docs/core_catalog/bindings/document.lm2#L51364)

  -------------------------------------------------------------------------- H5Eappend_stack() appends the messages from error stack src_stack_id to the error stack `dst_stack_id.` If `close_source_stack` is `true`, the source error stack will be closed.

  **Result:** \herr_t

  Non-negative value on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Eappend_stack`](../../docs/core_catalog/bindings/document.lm2#L51364):**

  ```lm2
  document\hdf5\hdf5\H5Eappend_stack(input_dst_stack_id input_src_stack_id input_close_source_stack)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Eappend_stack

  Purpose:     Appends one error stack to another, optionally closing the
  source stack.

  since: 1.14.0

  </details>

  **C implementation:** [H5E.c:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-895)

  Source: [H5E.c:884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-884) · [H5Epublic.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=en#line-298) · [LMX adapter: document.lm2:51350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51350)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_dc4ae73947c38550).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eauto_is_v2`](../../docs/core_catalog/bindings/document.lm2#L54915)

  -------------------------------------------------------------------------- H5Eauto_is_v2() determines whether the error auto reporting function for an error stack conforms to the #H5E_auto2_t `typedef` or the #H5E_auto1_t `typedef.`

  **Result:** \herr_t

  Non-negative value on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Eauto_is_v2`](../../docs/core_catalog/bindings/document.lm2#L54915):**

  ```lm2
  document\hdf5\hdf5\H5Eauto_is_v2(input_err_stack input_is_stack)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The `is_stack` parameter is set to 1 if the error stack conforms to
  #H5E_auto2_t and 0 if it conforms to #H5E_auto1_t.

  -------------------------------------------------------------------------
  Function:    H5Eauto_is_v2

  Purpose:     Determines if the error auto reporting function for an
  error stack conforms to the H5E_auto_stack_t typedef
  or the H5E_auto_t typedef.  The IS_STACK parameter is set
  to 1 for the first case and 0 for the latter case.

  since: 1.8.0

  </details>

  **C implementation:** [H5E.c:852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-852)

  Source: [H5E.c:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-839) · [H5Epublic.h:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=en#line-665) · [LMX adapter: document.lm2:54902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54902)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2d2e1f370f0af7f5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eclear1`](../../docs/core_catalog/bindings/document.lm2#L58893)

  ------------------------------------------------------------------------- Function: H5Eclear1

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Eclear1`](../../docs/core_catalog/bindings/document.lm2#L58893):**

  ```lm2
  document\hdf5\hdf5\H5Eclear1()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     This function is for backward compatibility.
  Clears the error stack for the specified error stack.

  </details>

  **C implementation:** [H5Edeprec.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=en#line-252)

  Source: [H5Edeprec.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=en#line-241) · [H5Epublic.h:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=en#line-807) · [LMX adapter: document.lm2:58885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58885)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c618efaa642ded3d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eclear2`](../../docs/core_catalog/bindings/document.lm2#L41929)

  -------------------------------------------------------------------------- err_stack is set to #H5E_DEFAULT, the error stack for the current thread.

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Eclear2`](../../docs/core_catalog/bindings/document.lm2#L41929):**

  ```lm2
  document\hdf5\hdf5\H5Eclear2(input_err_stack)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  err_stack is an error stack identifier, such as that returned by
  H5Eget_current_stack().

  The current error stack is also cleared whenever an API function is
  called, with certain exceptions (for instance, H5Eprint1() or
  H5Eprint2()).

  -------------------------------------------------------------------------
  Function:    H5Eclear2

  Purpose:     Clears the error stack for the specified error stack.

  since: 1.8.0

  </details>

  **C implementation:** [H5E.c:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-625)

  Source: [H5E.c:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-615) · [H5Epublic.h:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=en#line-642) · [LMX adapter: document.lm2:41920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-41920)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9244d063926f5c72).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eclose_msg`](../../docs/core_catalog/bindings/document.lm2#L41904)

  -------------------------------------------------------------------------- H5Eclose_msg() closes an error message identifier, which can be either a major or minor message.

  **Result:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Eclose_msg`](../../docs/core_catalog/bindings/document.lm2#L41904):**

  ```lm2
  document\hdf5\hdf5\H5Eclose_msg(input_err_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Eclose_msg

  Purpose:     Closes a major or minor error.

  since: 1.8.0

  </details>

  **C implementation:** [H5E.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-200)

  Source: [H5E.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-190) · [H5Epublic.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=en#line-233) · [LMX adapter: document.lm2:41896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-41896)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ac3260f9a4058eb7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eclose_stack`](../../docs/core_catalog/bindings/document.lm2#L42934)

  ------------------------------------------------------------------------- Function: H5Eclose_stack

  **Result:** Non-negative value on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Eclose_stack`](../../docs/core_catalog/bindings/document.lm2#L42934):**

  ```lm2
  document\hdf5\hdf5\H5Eclose_stack(input_stack_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Closes an error stack.

  </details>

  **C implementation:** [H5E.c:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-402)

  Source: [H5E.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-392) · [H5Epublic.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=en#line-398) · [LMX adapter: document.lm2:42926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42926)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_27bc49926deab216).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ecreate_msg`](../../docs/core_catalog/bindings/document.lm2#L46031)

  -------------------------------------------------------------------------- H5Ecreate_msg() adds an error message to an error class defined by client library or application program. The error message can be either major or minor as indicated by the parameter `msg_type.`

  **Result:** An error ID (success), H5I_INVALID_HID (failure)

  Success:    An error ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Ecreate_msg`](../../docs/core_catalog/bindings/document.lm2#L46031):**

  ```lm2
  document\hdf5\hdf5\H5Ecreate_msg(input_cls input_msg_type input_msg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Use H5Eclose_msg() to close the message identifier returned by this
  function.

  -------------------------------------------------------------------------
  Function:    H5Ecreate_msg

  Purpose:     Creates a major or minor error, returns an ID.

  since: 1.8.0

  </details>

  **C implementation:** [H5E.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-229)

  Source: [H5E.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-218) · [H5Epublic.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=en#line-248) · [LMX adapter: document.lm2:46017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46017)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_edb7a5d3b687e64f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ecreate_stack`](../../docs/core_catalog/bindings/document.lm2#L58944)

  ------------------------------------------------------------------------- Function: H5Ecreate_stack

  **Result:** Success:    An error stack ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Ecreate_stack`](../../docs/core_catalog/bindings/document.lm2#L58944):**

  ```lm2
  document\hdf5\hdf5\H5Ecreate_stack()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Creates a new, empty, error stack.

  </details>

  **C implementation:** [H5E.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-300)

  Source: [H5E.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-289) · [H5Epublic.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=en#line-283) · [LMX adapter: document.lm2:58928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58928)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1908d68f9f877362).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eget_auto1`](../../docs/core_catalog/bindings/document.lm2#L56755)

  -------------------------------------------------------------------------- H5Eget_auto1() returns the current settings for the automatic error stack traversal function, `func`, and its data, client_data. Either or both arguments may be `NULL`, in which case the value is not returned.

  **Result:** \herr_t

  **Call shape [`H5Eget_auto1`](../../docs/core_catalog/bindings/document.lm2#L56755):**

  ```lm2
  document\hdf5\hdf5\H5Eget_auto1(input_func input_client_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The library initializes its default error stack traversal functions
  to H5Eprint1() and H5Eprint2(). A call to H5Eget_auto2() returns
  H5Eprint2() or the user-defined function passed in through
  H5Eset_auto2(). A call to H5Eget_auto1() returns H5Eprint1() or the
  user-defined function passed in through H5Eset_auto1(). However, if
  the application passes in a user-defined function through
  H5Eset_auto1(), it should call H5Eget_auto1() to query the traversal
  function. If the application passes in a user-defined function
  through H5Eset_auto2(), it should call H5Eget_auto2() to query the
  traversal function.

  Mixing the new style and the old style functions will cause a
  failure. For example, if the application sets a user-defined
  old-style traversal function through H5Eset_auto1(), a call to
  H5Eget_auto2() will fail and will indicate that the application has
  mixed H5Eset_auto1() and H5Eget_auto2(). On the other hand, mixing
  H5Eset_auto2() and H5Eget_auto1() will also cause a failure. But if
  the traversal functions are the library's default H5Eprint1() or
  H5Eprint2(), mixing H5Eset_auto1() and H5Eget_auto2() or mixing
  H5Eset_auto2() and H5Eget_auto1() does not fail.

  deprecated: 1.8.0 Function H5Eget_auto() renamed to H5Eget_auto1() and
  deprecated in this release.

  since: 1.0.0

  </details>

  **C implementation:** [H5Edeprec.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=en#line-349)

  Source: [H5Epublic.h:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=en#line-808) · [LMX adapter: document.lm2:56744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56744) · [H5Epublic.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=en#line-853) · [LMX adapter: document.lm2:56744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56744)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bd68fd34e273e400).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eget_auto2`](../../docs/core_catalog/bindings/document.lm2#L52656)

  -------------------------------------------------------------------------- H5Eget_auto2() returns the settings for the automatic error stack traversal function, `func`, and its data, `client_data`, that are associated with the error stack specified by `estack_id.`

  **Result:** \herr_t

  **Call shape [`H5Eget_auto2`](../../docs/core_catalog/bindings/document.lm2#L52656):**

  ```lm2
  document\hdf5\hdf5\H5Eget_auto2(input_estack_id input_func input_client_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Either or both of the `func` and `client_data` arguments may be
  NULL, in which case the value is not returned.

  The library initializes its default error stack traversal functions
  to H5Eprint1() and H5Eprint2(). A call to H5Eget_auto2() returns
  H5Eprint2() or the user-defined function passed in through
  H5Eset_auto2(). A call to H5Eget_auto1() returns H5Eprint1() or the
  user-defined function passed in through H5Eset_auto1(). However, if
  the application passes in a user-defined function through
  H5Eset_auto1(), it should call H5Eget_auto1() to query the traversal
  function. If the application passes in a user-defined function
  through H5Eset_auto2(), it should call H5Eget_auto2() to query the
  traversal function.

  Mixing the new style and the old style functions will cause a
  failure. For example, if the application sets a user-defined
  old-style traversal function through H5Eset_auto1(), a call to
  H5Eget_auto2() will fail and will indicate that the application has
  mixed H5Eset_auto1() and H5Eget_auto2(). On the other hand, mixing
  H5Eset_auto2() and H5Eget_auto1() will also cause a failure. But if
  the traversal functions are the library's default H5Eprint1() or
  H5Eprint2(), mixing H5Eset_auto1() and H5Eget_auto2() or mixing
  H5Eset_auto2() and H5Eget_auto1() does not fail.

  since: 1.8.0

  </details>

  **C implementation:** [H5E.c:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-736)

  Source: [H5Epublic.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=en#line-563) · [LMX adapter: document.lm2:52643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52643) · [H5Epublic.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=en#line-605) · [LMX adapter: document.lm2:52643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52643)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2f76230a9ef96c97).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eget_class_name`](../../docs/core_catalog/bindings/document.lm2#L53449)

  -------------------------------------------------------------------------- H5Eget_class_name() retrieves the name of the error class specified by the class identifier. If a non-NULL pointer is passed in for \p name and `size` is greater than zero, the class name of `size` long is returned. The length of the error class name is also returned.

  **Result:** Returns non-negative value as on success; otherwise returns negative value.

  **Call shape [`H5Eget_class_name`](../../docs/core_catalog/bindings/document.lm2#L53449):**

  ```lm2
  document\hdf5\hdf5\H5Eget_class_name(input_class_id input_name input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  \details_namelen{error class,H5Eget_class_name}

  If zero is returned, it means the error class has no name.

  since: 1.8.0

  </details>

  **C implementation:** [H5E.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-171)

  Source: [H5Epublic.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=en#line-399) · [LMX adapter: document.lm2:53434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53434) · [H5Epublic.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=en#line-423) · [LMX adapter: document.lm2:53434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53434)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0f44f9a314fd5975).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eget_current_stack`](../../docs/core_catalog/bindings/document.lm2#L58952)

  ------------------------------------------------------------------------- Function: H5Eget_current_stack

  **Result:** Success:    An error stack ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Eget_current_stack`](../../docs/core_catalog/bindings/document.lm2#L58952):**

  ```lm2
  document\hdf5\hdf5\H5Eget_current_stack()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Registers current error stack, returns object handle for it,
  clears it.

  </details>

  **C implementation:** [H5E.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-334)

  Source: [H5E.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-322) · [H5Epublic.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=en#line-297) · [LMX adapter: document.lm2:58928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58928)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6716eecc04e1b88c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eget_major`](../../docs/core_catalog/bindings/document.lm2#L39915)

  -------------------------------------------------------------------------- H5Eget_major() returns a constant character string that describes the error, given a major error number.

  **Result:** Pointer to the message (success), or NULL (failure)

  Success:    Pointer to the message
  Failure:    NULL

  -------------------------------------------------------------------------

  **Call shape [`H5Eget_major`](../../docs/core_catalog/bindings/document.lm2#L39915):**

  ```lm2
  document\hdf5\hdf5\H5Eget_major(input_maj)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Eget_major

  Purpose:     Retrieves a major error message.

  deprecated: 1.8.0 Function deprecated in this release.

  attention: This function returns a dynamically allocated string (`char`
  array). An application calling this function must free the memory
  associated with the return value to prevent a memory leak.

  since: 1.0.0

  </details>

  **C implementation:** [H5Edeprec.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=en#line-80)

  Source: [H5Edeprec.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=en#line-69) · [H5Epublic.h:978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=en#line-978) · [LMX adapter: document.lm2:39906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-39906)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e5e11135b937aeff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eget_minor`](../../docs/core_catalog/bindings/document.lm2#L39939)

  -------------------------------------------------------------------------- H5Eget_minor() returns a constant character string that describes the error, given a minor error number.

  **Result:** Pointer to the message (success), or NULL (failure)

  Success:    Pointer to the message
  Failure:    NULL

  -------------------------------------------------------------------------

  **Call shape [`H5Eget_minor`](../../docs/core_catalog/bindings/document.lm2#L39939):**

  ```lm2
  document\hdf5\hdf5\H5Eget_minor(input_min)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Eget_minor

  Purpose:     Retrieves a minor error message.

  deprecated: 1.8.0 Function deprecated and return type changed in this release.

  attention: In the Release 1.8.x series, H5Eget_minor() returns a string of
  dynamic allocated `char` array. An application calling this
  function from an HDF5 library of Release 1.8.0 or later must free
  the memory associated with the return value to prevent a memory
  leak. This is a change from the 1.6.x release series.

  since: 1.0.0

  </details>

  **C implementation:** [H5Edeprec.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=en#line-128)

  Source: [H5Edeprec.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=en#line-117) · [H5Epublic.h:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=en#line-1001) · [LMX adapter: document.lm2:39930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-39930)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9a01afafcca0d95c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eget_msg`](../../docs/core_catalog/bindings/document.lm2#L52677)

  -------------------------------------------------------------------------- H5Eget_msg() retrieves the error message including its length and type. The error message is specified by `msg_id.` The user is responsible for passing in sufficient buffer space for the message. If `msg` is not NULL and `size` is greater than zero, the error message of `size` long is returned. The length of the message is also returned. If NULL is passed in as `msg`, only the length and type of the message is returned. If the return value is zero, it means there is no message.

  **Result:** Returns the size of the error message in bytes on success; otherwise
  returns a negative value.

  **Call shape [`H5Eget_msg`](../../docs/core_catalog/bindings/document.lm2#L52677):**

  ```lm2
  document\hdf5\hdf5\H5Eget_msg(input_msg_id input_type input_msg input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.8.0

  </details>

  **C implementation:** [H5E.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-270)

  Source: [H5Epublic.h:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=en#line-687) · [LMX adapter: document.lm2:52661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52661) · [H5Epublic.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=en#line-712) · [LMX adapter: document.lm2:52661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52661)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a6f38fa86ab5bb80).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eget_num`](../../docs/core_catalog/bindings/document.lm2#L41941)

  ------------------------------------------------------------------------- Function: H5Eget_num

  **Result:** Success:    The number of errors
  Failure:    -1

  -------------------------------------------------------------------------

  **Call shape [`H5Eget_num`](../../docs/core_catalog/bindings/document.lm2#L41941):**

  ```lm2
  document\hdf5\hdf5\H5Eget_num(input_error_stack_id)
  ```

  <a id="worked-capi_0c78f8eda4e94572"></a>
  **LMX example · `H5Eget_num`**

  Collect the inputs of `H5Eget_num` in one method description.

  ```lm2
  ReadH5EgetNum:
      document\hdf5\hdf5\hid_t: error_stack_id
      return: native_ssize_t
      run:
          return: document\hdf5\hdf5\H5Eget_num(error_stack_id)
  ```

  Calling `run` yields a `native_ssize_t` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Retrieves the number of error messages.

  </details>

  **C implementation:** [H5E.c:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-436)

  Source: [H5E.c:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-425) · [H5Epublic.h:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=en#line-729) · [LMX adapter: document.lm2:41933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-41933)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0c78f8eda4e94572).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eis_paused`](../../docs/core_catalog/bindings/document.lm2#L54423)

  -------------------------------------------------------------------------- H5Eis_paused() can be used within HDF5 VOL connectors and other dynamically loaded components to check if the HDF5 library, or other component has paused pushing error on the default error stack or an application stack.

  **Result:** \herr_t

  Non-negative value on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Eis_paused`](../../docs/core_catalog/bindings/document.lm2#L54423):**

  ```lm2
  document\hdf5\hdf5\H5Eis_paused(input_stack_id input_is_paused)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The library may pause pushing errors on the default error stack
  when performing "speculative" operations, such as testing for the
  existence of something that could be located at one of many
  locations. `stack_id` is the error stack to query, and the value
  pointed to by `is_paused` is set to TRUE/FALSE.

  If an error occurs while attempting to query the status of `stack_id`,
  the value pointed to by `is_paused` is unchanged.

  -------------------------------------------------------------------------
  Function:    H5Eis_paused

  Purpose:     Check if pushing errors on an error stack is paused

  since: 1.14.5

  </details>

  **C implementation:** [H5E.c:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-934)

  Source: [H5E.c:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-924) · [H5Epublic.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=en#line-318) · [LMX adapter: document.lm2:54411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54411)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_57092c7540f55d44).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Epause_stack`](../../docs/core_catalog/bindings/document.lm2#L42942)

  ------------------------------------------------------------------------- Function: H5Epause_stack

  **Result:** Non-negative value on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Epause_stack`](../../docs/core_catalog/bindings/document.lm2#L42942):**

  ```lm2
  document\hdf5\hdf5\H5Epause_stack(input_stack_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Pause pushing errors on an error stack

  </details>

  **C implementation:** [H5E.c:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-977)

  Source: [H5E.c:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-967) · [H5Epublic.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=en#line-364) · [LMX adapter: document.lm2:42926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42926)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_dede052fca256741).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Epop`](../../docs/core_catalog/bindings/document.lm2#L55393)

  -------------------------------------------------------------------------- H5Epop() deletes the number of error records specified in `count` from the top of the error stack specified by `err_stack` (including major, minor messages and description). The number of error messages to be deleted is specified by `count.`

  **Result:** \herr_t

  Non-negative value on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Epop`](../../docs/core_catalog/bindings/document.lm2#L55393):**

  ```lm2
  document\hdf5\hdf5\H5Epop(input_err_stack input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Epop

  Purpose:     Deletes some error messages from the top of error stack.

  since: 1.8.0

  </details>

  **C implementation:** [H5E.c:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-476)

  Source: [H5E.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-466) · [H5Epublic.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=en#line-477) · [LMX adapter: document.lm2:55381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55381)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5ace43a7cd5f79a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eprint1`](../../docs/core_catalog/bindings/document.lm2#L59014)

  -------------------------------------------------------------------------- H5Eprint1() prints the error stack for the current thread on the specified stream, `stream.` Even if the error stack is empty, a one-line message of the following form will be printed: H5Eprint1() is a convenience function for H5Ewalk1() with a function that prints error messages. Users are encouraged to write their own more specific error handlers.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Upstream example:**

  ```unparsed
           HDF5-DIAG: Error detected in thread 0.
  ```

  **Call shape [`H5Eprint1`](../../docs/core_catalog/bindings/document.lm2#L59014):**

  ```lm2
  document\hdf5\hdf5\H5Eprint1(input_stream)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Eprint1

  Purpose:     This function is for backward compatibility.
  Prints the error stack in some default way.  This is just a
  convenience function for H5Ewalk() with a function that
  prints error messages.  Users are encouraged to write there
  own more specific error handlers.

  deprecated: 1.8.0 Function H5Eprint() renamed to H5Eprint1() and
  deprecated in this release.

  since: 1.0.0

  </details>

  **C implementation:** [H5Edeprec.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=en#line-281)

  Source: [H5Edeprec.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=en#line-267) · [H5Epublic.h:884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=en#line-884) · [LMX adapter: document.lm2:59003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-59003)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_85542c68bf735099).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eprint2`](../../docs/core_catalog/bindings/document.lm2#L52418)

  -------------------------------------------------------------------------- H5Eprint2() prints the error stack specified by `err_stack` on the specified stream, `stream.` Even if the error stack is empty, a one-line message of the following form will be printed:

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Upstream example:**

  ```unparsed
           HDF5-DIAG: Error detected in HDF5 library version: 1.5.62 thread 0.
  ```

  **Call shape [`H5Eprint2`](../../docs/core_catalog/bindings/document.lm2#L52418):**

  ```lm2
  document\hdf5\hdf5\H5Eprint2(input_err_stack input_stream)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A similar line will appear before the error messages of each error
  class stating the library name, library version number, and thread
  identifier.

  If `err_stack` is #H5E_DEFAULT, the current error stack will be
  printed.

  H5Eprint2() is a convenience function for H5Ewalk2() with a function
  that prints error messages. Users are encouraged to write their own
  more specific error handlers.

  -------------------------------------------------------------------------
  Function:    H5Eprint2

  Purpose:     Prints the error stack in some default way. This is just a
  convenience function for H5Ewalk() with a function that
  prints error messages. Users are encouraged to write their
  own more specific error handlers.

  since: 1.8.0

  </details>

  **C implementation:** [H5E.c:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-665)

  Source: [H5E.c:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-652) · [H5Epublic.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=en#line-496) · [LMX adapter: document.lm2:52406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52406)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_991c456400fb431b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Epush1`](../../docs/core_catalog/bindings/document.lm2#L43727)

  -------------------------------------------------------------------------- H5Epush1() pushes a new error record onto the error stack for the current thread.\n The error has major and minor numbers `maj_num` and `min_num`, the function `func` where the error was detected, the name of the file `file` where the error was detected, the line `line` within that file, and an error description string `str.`\n The function name, filename, and error description strings must be statically allocated.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Epush1`](../../docs/core_catalog/bindings/document.lm2#L43727):**

  ```lm2
  document\hdf5\hdf5\H5Epush1(input_file input_func input_line input_maj input_min input_str)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Epush1

  Purpose:     This function definition is for backward compatibility only.
  It doesn't have error stack and error class as parameters.
  The old definition of major and minor is casted as HID_T
  in H5Epublic.h

  Notes:       Basically a public API wrapper around the H5E_push2
  function.  For backward compatibility, it maintains the
  same parameter as the old function, in contrary to
  H5Epush2.

  deprecated: 1.8.0 Function H5Epush() renamed to H5Epush1() and
  deprecated in this release.

  since: 1.4.0

  </details>

  **C implementation:** [H5Edeprec.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=en#line-183)

  Source: [H5Edeprec.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=en#line-165) · [H5Epublic.h:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=en#line-854) · [LMX adapter: document.lm2:43706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43706)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1a82c77303b218e4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Epush2`](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3b513c4d16c9b10b)

  -------------------------------------------------------------------------- H5Epush2() pushes a new error record onto the error stack specified by `err_stack.`\n The error record contains the error class identifier `cls_id`, the major and minor message identifiers `maj_id` and `min_id`, the function name `func` where the error was detected, the file name \p file and line number `line` in the file where the error was detected, and an error description `msg.`\n The major and minor errors must be in the same error class.\n The function name, filename, and error description strings must be statically allocated.\n msg can be a format control string with additional arguments.

  **Result:** \herr_t

  **Call form `H5Epush2`:** variadic arguments require a finite typed specialization

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------- H5Epush2() pushes a new error record onto the error stack specified by `err_stack.`\n The error record contains the error class identifier `cls_id`, the major and minor message identifiers `maj_id` and `min_id`, the function name `func` where the error was detected, the file name \p file and line number `line` in the file where the error was detected, and an error description `msg.`\n The major and minor errors must be in the same error class.\n The function name, filename, and error description strings must be statically allocated.\n msg can be a format control string with additional arguments.

  This design of appending additional arguments is similar to the system and C functions printf() and fprintf().

  since: 1.8.0

  </details>

  **C implementation:** [H5E.c:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-530)

  Source: [H5Epublic.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=en#line-442) · [LMX description: scientific_formats_hdf5.lmx:624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_hdf5.lmx&lang=en#line-624) · [H5Epublic.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=en#line-475) · [LMX description: scientific_formats_hdf5.lmx:624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_hdf5.lmx&lang=en#line-624)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3b513c4d16c9b10b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eregister_class`](../../docs/core_catalog/bindings/document.lm2#L41423)

  -------------------------------------------------------------------------- H5Eregister_class() registers a client library or application program to the HDF5 error API so that the client library or application program can report errors together with the HDF5 library. It receives an identifier for this error class for further error operations. The library name and version number will be printed out in the error message as a preamble.

  **Result:** Returns a class identifier on success; otherwise returns H5I_INVALID_ID.

  Success:    An ID for the error class
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Eregister_class`](../../docs/core_catalog/bindings/document.lm2#L41423):**

  ```lm2
  document\hdf5\hdf5\H5Eregister_class(input_cls_name input_lib_name input_version)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Eregister_class

  Purpose:     Registers an error class.

  since: 1.8.0

  </details>

  **C implementation:** [H5E.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-106)

  Source: [H5E.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-95) · [H5Epublic.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=en#line-195) · [LMX adapter: document.lm2:41407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-41407)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2d892d0f2800e2a4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eresume_stack`](../../docs/core_catalog/bindings/document.lm2#L42950)

  ------------------------------------------------------------------------- Function: H5Eresume_stack

  **Result:** Non-negative value on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Eresume_stack`](../../docs/core_catalog/bindings/document.lm2#L42950):**

  ```lm2
  document\hdf5\hdf5\H5Eresume_stack(input_stack_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Resume pushing errors on an error stack

  </details>

  **C implementation:** [H5E.c:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-1011)

  Source: [H5E.c:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-1001) · [H5Epublic.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=en#line-382) · [LMX adapter: document.lm2:42926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42926)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3718dc40a2b422e5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eset_auto1`](../../docs/core_catalog/bindings/document.lm2#L43389)

  -------------------------------------------------------------------------- H5Eset_auto1() turns on or off automatic printing of errors. When turned on (non-null `func` pointer), any API function which returns an error indication will first call `func`, passing it \p client_data as an argument.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Eset_auto1`](../../docs/core_catalog/bindings/document.lm2#L43389):**

  ```lm2
  document\hdf5\hdf5\H5Eset_auto1(input_func input_client_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  func, a function conforming to the #H5E_auto1_t prototype, is
  defined in the H5Epublic.h source code file as:
  this H5E_auto1_t_snip

  When the library is first initialized, the auto printing function is
  set to H5Eprint1() (cast appropriately) and `client_data` is the
  standard error stream pointer, `stderr.`

  Automatic stack traversal is always in the #H5E_WALK_DOWNWARD
  direction.

  -------------------------------------------------------------------------
  Function:    H5Eset_auto1

  Purpose:     This function is for backward compatibility.
  Turns on or off automatic printing of errors for certain
  error stack.  When turned on (non-null FUNC pointer) any
  API function which returns an error indication will first
  call FUNC passing it CLIENT_DATA as an argument.

  The default values before this function is called are
  H5Eprint1() with client data being the standard error stream,
  stderr.

  Automatic stack traversal is always in the H5E_WALK_DOWNWARD
  direction.

  deprecated: 1.8.0 Function H5Eset_auto() renamed to H5Eset_auto1() and
  deprecated in this release.

  since: 1.0.0

  </details>

  **C implementation:** [H5Edeprec.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=en#line-397)

  Source: [H5Edeprec.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=en#line-376) · [H5Epublic.h:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=en#line-910) · [LMX adapter: document.lm2:43377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43377)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9c59fd5e807ff63b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eset_auto2`](../../docs/core_catalog/bindings/document.lm2#L45991)

  -------------------------------------------------------------------------- H5Eset_auto2() turns on or off automatic printing of errors for the error stack specified with `estack_id.` An `estack_id` value of #H5E_DEFAULT indicates the current stack.

  **Result:** \herr_t

  Non-negative value on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Eset_auto2`](../../docs/core_catalog/bindings/document.lm2#L45991):**

  ```lm2
  document\hdf5\hdf5\H5Eset_auto2(input_estack_id input_func input_client_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  When automatic printing is turned on, by the use of a non-null `func`
  pointer, any API function which returns an error indication will
  first call `func`, passing it `client_data` as an argument.

  func, a function compliant with the #H5E_auto2_t prototype, is
  defined in the H5Epublic.h source code file as:
  this H5E_auto2_t_snip

  When the library is first initialized, the auto printing function is
  set to H5Eprint2() (cast appropriately) and `client_data` is the
  standard error stream pointer, `stderr.`

  Automatic stack traversal is always in the #H5E_WALK_DOWNWARD
  direction.

  Automatic error printing is turned off with a H5Eset_auto2() call
  with a `NULL` `func` pointer.

  -------------------------------------------------------------------------
  Function:    H5Eset_auto2

  Purpose:     Turns on or off automatic printing of errors for certain
  error stack.  When turned on (non-null FUNC pointer) any
  API function which returns an error indication will first
  call FUNC passing it CLIENT_DATA as an argument.

  The default values before this function is called are
  H5Eprint2() with client data being the standard error stream,
  stderr.

  Automatic stack traversal is always in the H5E_WALK_DOWNWARD
  direction.

  since: 1.8.0

  </details>

  **C implementation:** [H5E.c:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-794)

  Source: [H5E.c:774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-774) · [H5Epublic.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=en#line-606) · [LMX adapter: document.lm2:45977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45977)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7b2c31d298062100).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eset_current_stack`](../../docs/core_catalog/bindings/document.lm2#L41916)

  ------------------------------------------------------------------------- Function: H5Eset_current_stack

  **Result:** Non-negative value on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Eset_current_stack`](../../docs/core_catalog/bindings/document.lm2#L41916):**

  ```lm2
  document\hdf5\hdf5\H5Eset_current_stack(input_err_stack_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Replaces current stack with specified stack. This closes the
  stack ID also.

  </details>

  **C implementation:** [H5E.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-365)

  Source: [H5E.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-354) · [H5Epublic.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=en#line-441) · [LMX adapter: document.lm2:41908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-41908)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bc9dfb6ff6024d5d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eunregister_class`](../../docs/core_catalog/bindings/document.lm2#L41682)

  -------------------------------------------------------------------------- H5Eunregister_class() removes the error class specified by \p class_id. All the major and minor errors in this class will also be closed.

  **Result:** \herr_t

  Non-negative value on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Eunregister_class`](../../docs/core_catalog/bindings/document.lm2#L41682):**

  ```lm2
  document\hdf5\hdf5\H5Eunregister_class(input_class_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Eunregister_class

  Purpose:     Closes an error class.

  since: 1.8.0

  </details>

  **C implementation:** [H5E.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-139)

  Source: [H5E.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-129) · [H5Epublic.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=en#line-217) · [LMX adapter: document.lm2:41673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-41673)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_105033282fde96ed).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ewalk1`](../../docs/core_catalog/bindings/document.lm2#L43407)

  -------------------------------------------------------------------------- H5Ewalk1() walks the error stack for the current thread and calls the function specified in `func` for each error along the way.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Ewalk1`](../../docs/core_catalog/bindings/document.lm2#L43407):**

  ```lm2
  document\hdf5\hdf5\H5Ewalk1(input_direction input_func input_client_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  direction specifies whether the stack is walked from the inside
  out or the outside in. A value of #H5E_WALK_UPWARD means to begin
  with the most specific error and end at the API; a value of
  #H5E_WALK_DOWNWARD means to start at the API and end at the
  innermost function where the error was first detected.

  func, a function conforming to the #H5E_walk1_t prototype, will
  be called for each error in the error stack. Its arguments will
  include an index number `n` (beginning at zero regardless of stack
  traversal direction), an error stack entry `err_desc`, and the \c
  client_data pointer passed to H5Eprint(). The #H5E_walk1_t prototype
  is as follows:
  this H5E_walk1_t_snip

  -------------------------------------------------------------------------
  Function:    H5Ewalk1

  Purpose:     This function is for backward compatibility.
  Walks the error stack for the current thread and calls some
  function for each error along the way.

  deprecated: 1.8.0 Function H5Ewalk() renamed to H5Ewalk1() and
  deprecated in this release.

  since: 1.0.0

  </details>

  **C implementation:** [H5Edeprec.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=en#line-313)

  Source: [H5Edeprec.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=en#line-301) · [H5Epublic.h:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=en#line-943) · [LMX adapter: document.lm2:43394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43394)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_667e1287bccab41c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ewalk2`](../../docs/core_catalog/bindings/document.lm2#L46012)

  -------------------------------------------------------------------------- H5Ewalk2() walks the error stack specified by err_stack for the current thread and calls the function specified in `func` for each error along the way.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Ewalk2`](../../docs/core_catalog/bindings/document.lm2#L46012):**

  ```lm2
  document\hdf5\hdf5\H5Ewalk2(input_err_stack input_direction input_func input_client_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the value of `err_stack` is #H5E_DEFAULT, then H5Ewalk2() walks
  the current error stack.

  direction specifies whether the stack is walked from the inside
  out or the outside in. A value of #H5E_WALK_UPWARD means to begin
  with the most specific error and end at the API; a value of
  #H5E_WALK_DOWNWARD means to start at the API and end at the
  innermost function where the error was first detected.

  func, a function conforming to the #H5E_walk2_t prototype, will
  be called for each error in the error stack. Its arguments will
  include an index number `n` (beginning at zero regardless of stack
  traversal direction), an error stack entry `err_desc`, and the \c
  client_data pointer passed to H5Eprint(). The #H5E_walk2_t prototype
  is as follows:
  this H5E_walk2_t_snip

  -------------------------------------------------------------------------
  Function:    H5Ewalk2

  Purpose:     Walks the error stack for the current thread and calls some
  function for each error along the way.

  since: 1.8.0

  </details>

  **C implementation:** [H5E.c:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-691)

  Source: [H5E.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-680) · [H5Epublic.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=en#line-527) · [LMX adapter: document.lm2:45996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45996)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1810cc695dbe8fce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

[All operator groups](../operators.en.md)
