# Hierarchical scientific data

Hierarchical scientific data — the HDF5 library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\hdf5`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| HDF5 | [Help](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L39436) | Reading and writing hierarchical datasets, multidimensional arrays and metadata. |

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

- [`document\hdf5\H5Sclose`](../../docs/core_catalog/bindings/document.lm2#L42740)

  1.4.0 Fortran subroutine introduced in this release.

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Sclose`](../../docs/core_catalog/bindings/document.lm2#L42740):**

  ```lm2
  document\hdf5\hdf5\H5Sclose(input_space_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5S.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=en#line-474)

  Source: [H5S.c:464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5S.c#L464) · [H5Spublic.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L174)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_78d990f6eeb33c54).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Scombine_hyperslab`](../../docs/core_catalog/bindings/document.lm2#L46491)

  H5Scombine_hyperslab() combines a hyperslab selection specified by `start`, `stride`, `count` and `block` with the current selection for the dataspace `space_id`, creating a new dataspace to return the generated selection. If the current selection is not a hyperslab, it is freed and the hyperslab parameters passed in are combined with the #H5S_SEL_ALL hyperslab (ie. a selection composing the entire current extent). If either `stride` or block is NULL, then it will be set to `1.`

  **Result:** \hid_t{dataspace}

  **Call shape [`H5Scombine_hyperslab`](../../docs/core_catalog/bindings/document.lm2#L46491):**

  ```lm2
  document\hdf5\hdf5\H5Scombine_hyperslab(input_space_id input_op input_start input_stride input_count input_block)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Shyper.c:10667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=en#line-10667)

  Source: [H5Shyper.c:10637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Shyper.c#L10637) · [H5Spublic.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L192)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f7b275027135e0a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Scombine_select`](../../docs/core_catalog/bindings/document.lm2#L46531)

  H5Scombine_select() combines two hyperslab selections space1_id and `space2_id` with an operation, returning a new dataspace with the resulting selection. The dataspace extent from `space1_id` is copied for the dataspace extent of the newly created dataspace.

  **Result:** \hid_t{dataspace}

  **Call shape [`H5Scombine_select`](../../docs/core_catalog/bindings/document.lm2#L46531):**

  ```lm2
  document\hdf5\hdf5\H5Scombine_select(input_space1_id input_op input_space2_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Shyper.c:10787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=en#line-10787)

  Source: [H5Shyper.c:10764](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Shyper.c#L10764) · [H5Spublic.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L223)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1d21b348928b9e05).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Scopy`](../../docs/core_catalog/bindings/document.lm2#L42716)

  1.4.0 Fortran subroutine introduced.

  **Result:** Success:    ID of the new dataspace

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Scopy`](../../docs/core_catalog/bindings/document.lm2#L42716):**

  ```lm2
  document\hdf5\hdf5\H5Scopy(input_space_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5S.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=en#line-504)

  Source: [H5S.c:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5S.c#L492) · [H5Spublic.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L247)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_80fd6c12dfd19803).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Screate`](../../docs/core_catalog/bindings/document.lm2#L40662)

  H5Screate() creates a new dataspace of a particular type. Currently supported types are #H5S_SCALAR, #H5S_SIMPLE, and #H5S_NULL.

  **Result:** \hid_t{dataspace}

  **Call shape [`H5Screate`](../../docs/core_catalog/bindings/document.lm2#L40662):**

  ```lm2
  document\hdf5\hdf5\H5Screate(input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5S.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=en#line-371)

  Source: [H5S.c:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5S.c#L352) · [H5Spublic.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L266)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9472f5262db4092c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Screate_simple`](../../docs/core_catalog/bindings/document.lm2#L56701)

  H5Screate_simple() creates a new simple dataspace and opens it for access, returning a dataspace identifier.

  **Result:** \hid_t{dataspace}

  **Call shape [`H5Screate_simple`](../../docs/core_catalog/bindings/document.lm2#L56701):**

  ```lm2
  document\hdf5\hdf5\H5Screate_simple(input_rank input_dims input_maxdims)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5S.c:1335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=en#line-1335)

  Source: [H5Spublic.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L298) · [H5Spublic.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L350)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c2d5abe6aea0eeb0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sdecode`](../../docs/core_catalog/bindings/document.lm2#L41472)

  Given an object description of a dataspace in binary in a buffer, H5Sdecode() reconstructs the HDF5 data type object and returns a new object handle for it. The binary description of the object is encoded by H5Sencode(). The user is responsible for passing in the right buffer. The types of dataspace addressed in this function are null, scalar, and simple space. For a simple dataspace, the selection information (for example, hyperslab selection) is also encoded and decoded. A complex dataspace has not been implemented in the library.

  **Result:** \hid_t{dataspace}

  Success:    dataspace ID(non-negative)

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Sdecode`](../../docs/core_catalog/bindings/document.lm2#L41472):**

  ```lm2
  document\hdf5\hdf5\H5Sdecode(input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5S.c:1532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=en#line-1532)

  Source: [H5S.c:1519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5S.c#L1519) · [H5Spublic.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L351)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a855b06ceb90d6bf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sencode1`](../../docs/core_catalog/bindings/document.lm2#L53263)

  Given the data space identifier `obj_id`, H5Sencode1() converts a data space description into binary form in a buffer. Using this binary form in the buffer, a data space object can be reconstructed using H5Sdecode() to return a new object handle (`hid_t`) for this data space.

  **Result:** \herr_t

  Success:	non-negative
  Failure:	negative

  -------------------------------------------------------------------------

  **Call shape [`H5Sencode1`](../../docs/core_catalog/bindings/document.lm2#L53263):**

  ```lm2
  document\hdf5\hdf5\H5Sencode1(input_obj_id input_buf input_nalloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Sdeprec.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sdeprec.c&lang=en#line-82)

  Source: [H5Sdeprec.c:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Sdeprec.c#L70) · [H5Spublic.h:1401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L1401)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_03ed1e4ceab4a1f7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sencode2`](../../docs/core_catalog/bindings/document.lm2#L53313)

  Given the data space identifier `obj_id`, H5Sencode2() converts a data space description into binary form in a buffer. Using this binary form in the buffer, a data space object can be reconstructed with H5Sdecode() to return a new object handle (#hid_t) for this data space.

  **Result:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Sencode2`](../../docs/core_catalog/bindings/document.lm2#L53313):**

  ```lm2
  document\hdf5\hdf5\H5Sencode2(input_obj_id input_buf input_nalloc input_fapl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5S.c:1424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=en#line-1424)

  Source: [H5S.c:1410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5S.c#L1410) · [H5Spublic.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L375)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d559aba8e881d2ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sextent_copy`](../../docs/core_catalog/bindings/document.lm2#L41846)

  1.4.0 Fortran subroutine was introduced.

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Sextent_copy`](../../docs/core_catalog/bindings/document.lm2#L41846):**

  ```lm2
  document\hdf5\hdf5\H5Sextent_copy(input_dst_id input_src_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5S.c:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=en#line-542)

  Source: [H5S.c:532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5S.c#L532) · [H5Spublic.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L427)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c4b2f5a0fc0e9ce9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sextent_equal`](../../docs/core_catalog/bindings/document.lm2#L42694)

  ------------------------------------------------------------------------- Function: H5Sextent_equal

  **Result:** Success:    true if equal, false if unequal

  Failure:    FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Sextent_equal`](../../docs/core_catalog/bindings/document.lm2#L42694):**

  ```lm2
  document\hdf5\hdf5\H5Sextent_equal(input_space1_id input_space2_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5S.c:1878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=en#line-1878)

  Source: [H5S.c:1866](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5S.c#L1866) · [H5Spublic.h:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L445)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_23ebf0dee9cd3045).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_regular_hyperslab`](../../docs/core_catalog/bindings/document.lm2#L51859)

  H5Sget_regular_hyperslab() takes the dataspace identifier, spaceid, and retrieves the values of `start`, `stride`, count, and `block` for the regular hyperslab selection.

  **Result:** \herr_t

  **Call shape [`H5Sget_regular_hyperslab`](../../docs/core_catalog/bindings/document.lm2#L51859):**

  ```lm2
  document\hdf5\hdf5\H5Sget_regular_hyperslab(input_spaceid input_start input_stride input_count input_block)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Shyper.c:12473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=en#line-12473)

  Source: [H5Spublic.h:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L462) · [H5Spublic.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L496)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a4639dfa3bf2c104).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_select_bounds`](../../docs/core_catalog/bindings/document.lm2#L51838)

  H5Sget_select_bounds() retrieves the coordinates of the bounding box containing the current selection and places them into user-supplied buffers.

  **Result:** \herr_t

  **Call shape [`H5Sget_select_bounds`](../../docs/core_catalog/bindings/document.lm2#L51838):**

  ```lm2
  document\hdf5\hdf5\H5Sget_select_bounds(input_spaceid input_start input_end)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Sselect.c:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=en#line-613)

  Source: [H5Spublic.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L498) · [H5Spublic.h:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L533)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8b682029da92001f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_select_elem_npoints`](../../docs/core_catalog/bindings/document.lm2#L42823)

  -------------------------------------------------------------------------- NAME H5Sget_select_elem_npoints PURPOSE Get the number of points in current element selection USAGE hssize_t H5Sget_select_elem_npoints(dsid) hid_t dsid; IN: Dataspace ID of selection to query RETURNS The number of element points in selection on success, negative on failure DESCRIPTION Returns the number of element points in current selection for dataspace. GLOBAL VARIABLES COMMENTS, BUGS, ASSUMPTIONS EXAMPLES REVISION LOG --------------------------------------------------------------------------

  **Call shape [`H5Sget_select_elem_npoints`](../../docs/core_catalog/bindings/document.lm2#L42823):**

  ```lm2
  document\hdf5\hdf5\H5Sget_select_elem_npoints(input_spaceid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Spoint.c:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spoint.c&lang=en#line-1001)

  Source: [H5Spoint.c:983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spoint.c#L983) · [H5Spublic.h:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L534)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_dfe8711702771f3c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_select_elem_pointlist`](../../docs/core_catalog/bindings/document.lm2#L51955)

  H5Sget_select_elem_pointlist() returns the list of element points in the current dataspace selection `space_id.` Starting with the `startpoint` in the list of points, `numpoints` points are put into the user's buffer. If the user's buffer fills up before `numpoints` points are inserted, the buffer will contain only as many points as fit.

  **Result:** \herr_t

  **Call shape [`H5Sget_select_elem_pointlist`](../../docs/core_catalog/bindings/document.lm2#L51955):**

  ```lm2
  document\hdf5\hdf5\H5Sget_select_elem_pointlist(input_spaceid input_startpoint input_numpoints input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Spoint.c:1649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spoint.c&lang=en#line-1649)

  Source: [H5Spublic.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L561) · [H5Spublic.h:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L594)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_99f039b108968290).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_select_hyper_blocklist`](../../docs/core_catalog/bindings/document.lm2#L51935)

  H5Sget_select_hyper_blocklist() returns a list of the hyperslab blocks currently selected. Starting with the `startblock`-th block in the list of blocks, `numblocks` blocks are put into the user's buffer. If the user's buffer fills up before `numblocks` blocks are inserted, the buffer will contain only as many blocks as fit.

  **Result:** \herr_t

  **Call shape [`H5Sget_select_hyper_blocklist`](../../docs/core_catalog/bindings/document.lm2#L51935):**

  ```lm2
  document\hdf5\hdf5\H5Sget_select_hyper_blocklist(input_spaceid input_startblock input_numblocks input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Shyper.c:4864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=en#line-4864)

  Source: [H5Spublic.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L596) · [H5Spublic.h:627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L627)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1b8a0befd3b4b76d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_select_hyper_nblocks`](../../docs/core_catalog/bindings/document.lm2#L42832)

  -------------------------------------------------------------------------- NAME H5Sget_select_hyper_nblocks PURPOSE Get the number of hyperslab blocks in current hyperslab selection USAGE hssize_t H5Sget_select_hyper_nblocks(dsid) hid_t dsid; IN: Dataspace ID of selection to query RETURNS The number of hyperslab blocks in selection on success, negative on failure DESCRIPTION Returns the number of hyperslab blocks in current selection for dataspace. GLOBAL VARIABLES COMMENTS, BUGS, ASSUMPTIONS EXAMPLES REVISION LOG --------------------------------------------------------------------------

  **Call shape [`H5Sget_select_hyper_nblocks`](../../docs/core_catalog/bindings/document.lm2#L42832):**

  ```lm2
  document\hdf5\hdf5\H5Sget_select_hyper_nblocks(input_spaceid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Shyper.c:3503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=en#line-3503)

  Source: [H5Shyper.c:3485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Shyper.c#L3485) · [H5Spublic.h:629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L629)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_81516fe56d2ba413).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_select_npoints`](../../docs/core_catalog/bindings/document.lm2#L42838)

  1.4.0 Fortran subroutine introduced in this release.

  **Call shape [`H5Sget_select_npoints`](../../docs/core_catalog/bindings/document.lm2#L42838):**

  ```lm2
  document\hdf5\hdf5\H5Sget_select_npoints(input_spaceid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Sselect.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=en#line-374)

  Source: [H5Sselect.c:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Sselect.c#L356) · [H5Spublic.h:646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L646)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a2c02a068cda5ba1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_select_type`](../../docs/core_catalog/bindings/document.lm2#L42794)

  -------------------------------------------------------------------------- NAME H5Sget_select_type PURPOSE Retrieve the type of selection in a dataspace USAGE H5S_sel_type H5Sget_select_type(space_id) hid_t space_id; IN: Dataspace object to query RETURNS Non-negative on success/Negative on failure. Return value is from the set of values in the H5S_sel_type enumerated type. DESCRIPTION This function retrieves the type of selection currently defined for a dataspace. --------------------------------------------------------------------------

  **Call shape [`H5Sget_select_type`](../../docs/core_catalog/bindings/document.lm2#L42794):**

  ```lm2
  document\hdf5\hdf5\H5Sget_select_type(input_spaceid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Sselect.c:1547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=en#line-1547)

  Source: [H5Sselect.c:1531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Sselect.c#L1531) · [H5Spublic.h:666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L666)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6a673b778525bc06).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_simple_extent_dims`](../../docs/core_catalog/bindings/document.lm2#L51821)

  H5Sget_simple_extent_dims() returns the size and maximum sizes of each dimension of a dataspace `space_id` through the `dims` and `maxdims` parameters.

  **Result:** Returns the number of dimensions in the dataspace if successful;
  otherwise returns a negative value.

  **Call shape [`H5Sget_simple_extent_dims`](../../docs/core_catalog/bindings/document.lm2#L51821):**

  ```lm2
  document\hdf5\hdf5\H5Sget_simple_extent_dims(input_space_id input_dims input_maxdims)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5S.c:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=en#line-918)

  Source: [H5Spublic.h:705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L705) · [H5Spublic.h:731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L731)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_64382d68f400784b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_simple_extent_ndims`](../../docs/core_catalog/bindings/document.lm2#L42781)

  1.4.0 Fortran subroutine introduced.

  **Result:** Success:    The number of dimensions in a dataspace.
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Sget_simple_extent_ndims`](../../docs/core_catalog/bindings/document.lm2#L42781):**

  ```lm2
  document\hdf5\hdf5\H5Sget_simple_extent_ndims(input_space_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5S.c:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=en#line-844)

  Source: [H5S.c:833](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5S.c#L833) · [H5Spublic.h:732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L732)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a56b9a8f246aec52).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_simple_extent_npoints`](../../docs/core_catalog/bindings/document.lm2#L42759)

  1.4.0 Fortran subroutine introduced.

  **Result:** Success:    Number of data points in the dataset.
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Sget_simple_extent_npoints`](../../docs/core_catalog/bindings/document.lm2#L42759):**

  ```lm2
  document\hdf5\hdf5\H5Sget_simple_extent_npoints(input_space_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5S.c:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=en#line-755)

  Source: [H5S.c:744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5S.c#L744) · [H5Spublic.h:750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L750)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ca1d117fae20616d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_simple_extent_type`](../../docs/core_catalog/bindings/document.lm2#L42728)

  1.4.0 Fortran subroutine was introduced.

  **Result:** Success:    The class of the dataspace object

  Failure:    N5S_NO_CLASS

  -------------------------------------------------------------------------

  **Call shape [`H5Sget_simple_extent_type`](../../docs/core_catalog/bindings/document.lm2#L42728):**

  ```lm2
  document\hdf5\hdf5\H5Sget_simple_extent_type(input_space_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5S.c:1699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=en#line-1699)

  Source: [H5S.c:1687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5S.c#L1687) · [H5Spublic.h:769](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L769)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_27e0aa890a1b54c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sis_regular_hyperslab`](../../docs/core_catalog/bindings/document.lm2#L42848)

  spaceid, and queries the type of the hyperslab selection.

  **Call shape [`H5Sis_regular_hyperslab`](../../docs/core_catalog/bindings/document.lm2#L42848):**

  ```lm2
  document\hdf5\hdf5\H5Sis_regular_hyperslab(input_spaceid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Shyper.c:12427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=en#line-12427)

  Source: [H5Shyper.c:12406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Shyper.c#L12406) · [H5Spublic.h:787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L787)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b39c64de88cc0829).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sis_simple`](../../docs/core_catalog/bindings/document.lm2#L42769)

  1.4.0 Fortran subroutine was introduced.

  **Call shape [`H5Sis_simple`](../../docs/core_catalog/bindings/document.lm2#L42769):**

  ```lm2
  document\hdf5\hdf5\H5Sis_simple(input_space_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5S.c:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=en#line-1164)

  Source: [H5S.c:1149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5S.c#L1149) · [H5Spublic.h:809](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L809)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_383814e7929d7e5c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Smodify_select`](../../docs/core_catalog/bindings/document.lm2#L46548)

  H5Smodify_select() refines an existing hyperslab selection space1_id with an operation `op`, using a second hyperslab space2_id. The first selection is modified to contain the result of `space1_id` operated on by `space2_id.`

  **Result:** \herr_t

  **Call shape [`H5Smodify_select`](../../docs/core_catalog/bindings/document.lm2#L46548):**

  ```lm2
  document\hdf5\hdf5\H5Smodify_select(input_space1_id input_op input_space2_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Shyper.c:10917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=en#line-10917)

  Source: [H5Shyper.c:10894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Shyper.c#L10894) · [H5Spublic.h:829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L829)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9331efddb8c28abc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Soffset_simple`](../../docs/core_catalog/bindings/document.lm2#L53795)

  H5Soffset_simple() sets the offset of a simple dataspace space_id. The offset array must be the same number of elements as the number of dimensions for the dataspace. If the offset array is set to NULL, the offset for the dataspace is reset to 0 in all dimensions.

  **Result:** \herr_t

  **Call shape [`H5Soffset_simple`](../../docs/core_catalog/bindings/document.lm2#L53795):**

  ```lm2
  document\hdf5\hdf5\H5Soffset_simple(input_space_id input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Sselect.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=en#line-125)

  Source: [H5Sselect.c:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Sselect.c#L108) · [H5Spublic.h:852](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L852)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5726f29806f151c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ssel_iter_close`](../../docs/core_catalog/bindings/document.lm2#L42680)

  H5Ssel_iter_close() closes a dataspace selection iterator specified by `sel_iter_id`, releasing its state.

  **Result:** \herr_t

  **Call shape [`H5Ssel_iter_close`](../../docs/core_catalog/bindings/document.lm2#L42680):**

  ```lm2
  document\hdf5\hdf5\H5Ssel_iter_close(input_sel_iter_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Sselect.c:3152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=en#line-3152)

  Source: [H5Sselect.c:3133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Sselect.c#L3133) · [H5Spublic.h:881](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L881)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a3cc6e824f4c48df).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ssel_iter_create`](../../docs/core_catalog/bindings/document.lm2#L55864)

  `H5S_SEL_ITER_GET_SEQ_LIST_SORTED` `H5S_SEL_ITER_SHARE_WITH_DATASPACE` H5Ssel_iter_create() creates a selection iterator and initializes it to start at the first element selected in the dataspace.

  **Result:** \hid_t{valid dataspace selection iterator}

  **Call shape [`H5Ssel_iter_create`](../../docs/core_catalog/bindings/document.lm2#L55864):**

  ```lm2
  document\hdf5\hdf5\H5Ssel_iter_create(input_spaceid input_elmt_size input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Sselect.c:2834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=en#line-2834)

  Source: [H5Sselect.c:2814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Sselect.c#L2814) · [H5Spublic.h:897](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L897)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7a701e47c73a9d0c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ssel_iter_get_seq_list`](../../docs/core_catalog/bindings/document.lm2#L55802)

  H5Ssel_iter_get_seq_list() retrieves a list of offset / length pairs (a list of "sequences") matching the selected elements for an iterator `sel_iter_id`, according to the iteration order for the iterator. The lengths returned are in bytes, not elements.

  **Result:** \herr_t

  **Call shape [`H5Ssel_iter_get_seq_list`](../../docs/core_catalog/bindings/document.lm2#L55802):**

  ```lm2
  document\hdf5\hdf5\H5Ssel_iter_get_seq_list(input_sel_iter_id input_maxseq input_maxelmts input_nseq input_nelmts input_off input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Sselect.c:2916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=en#line-2916)

  Source: [H5Spublic.h:915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L915) · [H5Spublic.h:961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L961)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f185b22ff9e9a082).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ssel_iter_reset`](../../docs/core_catalog/bindings/document.lm2#L42669)

  H5Ssel_iter_reset() resets a dataspace selection iterator back to an initial state so that the iterator may be used for iteration once again.

  **Result:** \herr_t

  **Call shape [`H5Ssel_iter_reset`](../../docs/core_catalog/bindings/document.lm2#L42669):**

  ```lm2
  document\hdf5\hdf5\H5Ssel_iter_reset(input_sel_iter_id input_space_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Sselect.c:3047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=en#line-3047)

  Source: [H5Sselect.c:3025](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Sselect.c#L3025) · [H5Spublic.h:963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L963)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_89753ec61e4e2262).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sselect_adjust`](../../docs/core_catalog/bindings/document.lm2#L53808)

  H5Sselect_adjust() shifts a dataspace selection by a specified logical offset within the dataspace extent.

  **Result:** \herr_t

  **Call shape [`H5Sselect_adjust`](../../docs/core_catalog/bindings/document.lm2#L53808):**

  ```lm2
  document\hdf5\hdf5\H5Sselect_adjust(input_spaceid input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Sselect.c:1000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=en#line-1000)

  Source: [H5Sselect.c:981](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Sselect.c#L981) · [H5Spublic.h:983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L983)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8a6ed12b759487fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sselect_all`](../../docs/core_catalog/bindings/document.lm2#L42804)

  dspace_id.

  **Call shape [`H5Sselect_all`](../../docs/core_catalog/bindings/document.lm2#L42804):**

  ```lm2
  document\hdf5\hdf5\H5Sselect_all(input_spaceid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Sall.c:1159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sall.c&lang=en#line-1159)

  Source: [H5Sall.c:1141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Sall.c#L1141) · [H5Spublic.h:1001](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L1001)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_470224b972a5ca75).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sselect_copy`](../../docs/core_catalog/bindings/document.lm2#L41855)

  -------------------------------------------------------------------------- NAME H5Sselect_copy PURPOSE Copy a selection from one dataspace to another USAGE herr_t H5Sselect_copy(dst, src) hid_t dst; OUT: ID of the destination dataspace hid_t src; IN: ID of the source dataspace

  **Call shape [`H5Sselect_copy`](../../docs/core_catalog/bindings/document.lm2#L41855):**

  ```lm2
  document\hdf5\hdf5\H5Sselect_copy(input_dst_id input_src_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Sselect.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=en#line-171)

  Source: [H5Sselect.c:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Sselect.c#L149) · [H5Spublic.h:1021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L1021)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_cae7f2761d4761a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sselect_elements`](../../docs/core_catalog/bindings/document.lm2#L46569)

  H5Sselect_elements() selects array elements to be included in the selection for the `space_id` dataspace. This is referred to as a point selection.

  **Result:** \herr_t

  **Call shape [`H5Sselect_elements`](../../docs/core_catalog/bindings/document.lm2#L46569):**

  ```lm2
  document\hdf5\hdf5\H5Sselect_elements(input_space_id input_op input_num_elem input_coord)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Spoint.c:2458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spoint.c&lang=en#line-2458)

  Source: [H5Spoint.c:2427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spoint.c#L2427) · [H5Spublic.h:1039](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L1039)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fe7457cb56a543ce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sselect_hyperslab`](../../docs/core_catalog/bindings/document.lm2#L46513)

  H5Sselect_hyperslab() selects a hyperslab region to add to the current selected region for the dataspace specified by space_id.

  **Result:** \herr_t

  **Call shape [`H5Sselect_hyperslab`](../../docs/core_catalog/bindings/document.lm2#L46513):**

  ```lm2
  document\hdf5\hdf5\H5Sselect_hyperslab(input_space_id input_op input_start input_stride input_count input_block)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Shyper.c:10344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=en#line-10344)

  Source: [H5Shyper.c:10317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Shyper.c#L10317) · [H5Spublic.h:1138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L1138)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_35fdb579fa434aac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sselect_intersect_block`](../../docs/core_catalog/bindings/document.lm2#L53716)

  H5Sselect_intersect_block() checks to see if the current selection `space_id` in the dataspace intersects with the block specified by `start` and `end.`

  **Result:** \htri_t

  **Call shape [`H5Sselect_intersect_block`](../../docs/core_catalog/bindings/document.lm2#L53716):**

  ```lm2
  document\hdf5\hdf5\H5Sselect_intersect_block(input_space_id input_start input_end)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Sselect.c:2006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=en#line-2006)

  Source: [H5Sselect.c:1983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Sselect.c#L1983) · [H5Spublic.h:1247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L1247)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4c2d7946fb4256db).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sselect_none`](../../docs/core_catalog/bindings/document.lm2#L42810)

  space_id to include no elements.

  **Call shape [`H5Sselect_none`](../../docs/core_catalog/bindings/document.lm2#L42810):**

  ```lm2
  document\hdf5\hdf5\H5Sselect_none(input_spaceid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Snone.c:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Snone.c&lang=en#line-1060)

  Source: [H5Snone.c:1042](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Snone.c#L1042) · [H5Spublic.h:1269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L1269)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4b996cfc3a7b767f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sselect_project_intersection`](../../docs/core_catalog/bindings/document.lm2#L42885)

  src_intersect_space_id and `src_space_id` projected from src_space to `dst_space` on success, negative on failure.

  **Call shape [`H5Sselect_project_intersection`](../../docs/core_catalog/bindings/document.lm2#L42885):**

  ```lm2
  document\hdf5\hdf5\H5Sselect_project_intersection(input_src_space_id input_dst_space_id input_src_intersect_space_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Sselect.c:2683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=en#line-2683)

  Source: [H5Sselect.c:2650](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Sselect.c#L2650) · [H5Spublic.h:1285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L1285)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_80450fca1855570c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sselect_shape_same`](../../docs/core_catalog/bindings/document.lm2#L42704)

  -------------------------------------------------------------------------- NAME H5Sselect_shape_same PURPOSE Check if two selections are the same shape USAGE htri_t H5Sselect_shape_same(space1_id, space2_id) hid_t space1_id; IN: ID of 1st Dataspace pointer to compare hid_t space2_id; IN: ID of 2nd Dataspace pointer to compare RETURNS true/false/FAIL DESCRIPTION Checks to see if the current selection in the dataspaces are the same dimensionality and shape. This is primarily used for reading the entire selection in one swoop. GLOBAL VARIABLES COMMENTS, BUGS, ASSUMPTIONS EXAMPLES REVISION LOG --------------------------------------------------------------------------

  **Call shape [`H5Sselect_shape_same`](../../docs/core_catalog/bindings/document.lm2#L42704):**

  ```lm2
  document\hdf5\hdf5\H5Sselect_shape_same(input_space1_id input_space2_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Sselect.c:1904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=en#line-1904)

  Source: [H5Sselect.c:1883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Sselect.c#L1883) · [H5Spublic.h:1309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L1309)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0ea4eb14e5a5063f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sselect_valid`](../../docs/core_catalog/bindings/document.lm2#L42854)

  space_id is within the extent of the dataspace if the current offset for the dataspace is used.

  **Call shape [`H5Sselect_valid`](../../docs/core_catalog/bindings/document.lm2#L42854):**

  ```lm2
  document\hdf5\hdf5\H5Sselect_valid(input_spaceid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Sselect.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=en#line-443)

  Source: [H5Sselect.c:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Sselect.c#L422) · [H5Spublic.h:1329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L1329)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_30314a405f30a16a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sset_extent_none`](../../docs/core_catalog/bindings/document.lm2#L42747)

  1.10.7, 1.12.1 The function behavior changed. The previous behavior was to set the class to #H5S_NO_CLASS. 1.4.0 Fortran subroutine was introduced.

  **Call shape [`H5Sset_extent_none`](../../docs/core_catalog/bindings/document.lm2#L42747):**

  ```lm2
  document\hdf5\hdf5\H5Sset_extent_none(input_space_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5S.c:1731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=en#line-1731)

  Source: [H5S.c:1716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5S.c#L1716) · [H5Spublic.h:1347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L1347)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_432941369edf0c84).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sset_extent_simple`](../../docs/core_catalog/bindings/document.lm2#L52031)

  H5Sset_extent_simple() sets or resets the size of an existing dataspace.

  **Result:** \herr_t

  **Call shape [`H5Sset_extent_simple`](../../docs/core_catalog/bindings/document.lm2#L52031):**

  ```lm2
  document\hdf5\hdf5\H5Sset_extent_simple(input_space_id input_rank input_dims input_max)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5S.c:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=en#line-1208)

  Source: [H5Spublic.h:1366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L1366) · [H5Spublic.h:1392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L1392)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ec6983e79dbfb335).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5set_free_list_limits`](../../docs/core_catalog/bindings/document.lm2#L43332)

  H5set_free_list_limits() sets size limits on all types of free lists. The HDF5 library uses free lists internally to manage memory. The types of free lists used are as follows: Regular free lists manage memory for single internal data structures. Array free lists manage memory for arrays of internal data structures. Block free lists manage memory for arbitrarily-sized blocks of bytes. Factory free lists manage memory for fixed-size blocks of bytes.

  **Result:** \herr_t

  Success:    non-negative

  Failure:    negative

  -------------------------------------------------------------------------

  **Call shape [`H5set_free_list_limits`](../../docs/core_catalog/bindings/document.lm2#L43332):**

  ```lm2
  document\hdf5\hdf5\H5set_free_list_limits(input_reg_global_lim input_reg_list_lim input_arr_global_lim input_arr_list_lim input_blk_global_lim input_blk_list_lim)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5.c:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=en#line-603)

  Source: [H5.c:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5.c#L575) · [H5public.h:627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L627)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2890725324989596).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

<a id="example-capi_ca1d117fae20616d"></a>
### Call template: `document\hdf5\H5Sget_simple_extent_npoints`

Count all points in a simple two-dimensional dataspace with extents 2 by 3.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        document\hdf5\hdf5\hid_t: space_id
        return: document\hdf5\hdf5\hssize_t
        run:
            return: document\hdf5\H5Sget_simple_extent_npoints(space_id)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `space_id` | A valid hid_t returned by successful H5Screate_simple with rank=2, dims=[2,3], maxdims=NULL. |

Conditions of this example:

- The fixture owns the dataspace ID and closes it with H5Sclose after the query. No HDF5 file is required.

The check expects the native result: `6`.

[LMX example](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lm2#L47) · [LMX test](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lm2#L60)

Test execution status: `NOT_RUN`.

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

- [`document\hdf5\H5Aclose`](../../docs/core_catalog/bindings/document.lm2#L41586)

  attr_id and releases the identifier.

  **Result:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Aclose`](../../docs/core_catalog/bindings/document.lm2#L41586):**

  ```lm2
  document\hdf5\hdf5\H5Aclose(input_attr_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5A.c:2242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-2242)

  Source: [H5A.c:2230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L2230) · [H5Apublic.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a0fd26888871d49e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aclose_async`](../../docs/core_catalog/bindings/document.lm2#L44791)

  ------------------------------------------------------------------------- Function: H5Aclose_async

  **Result:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Aclose_async`](../../docs/core_catalog/bindings/document.lm2#L44791):**

  ```lm2
  document\hdf5\hdf5\H5Aclose_async(input_app_file input_app_func input_app_line input_attr_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5A.c:2272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-2272)

  Source: [H5A.c:2262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L2262) · [H5Apublic.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_71a0162bffe3ebb8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Acreate1`](../../docs/core_catalog/bindings/document.lm2#L49600)

  H5Acreate1() creates an attribute, `name`, which is attached to the object specified by the identifier `loc_id.`

  **Result:** \hid_ti{attribute}

  \deprecation_note{H5Acreate2()}

  \plist_unused{acpl}

  **Call shape [`H5Acreate1`](../../docs/core_catalog/bindings/document.lm2#L49600):**

  ```lm2
  document\hdf5\hdf5\H5Acreate1(input_loc_id input_name input_type_id input_space_id input_acpl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Adeprec.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Adeprec.c&lang=en#line-103)

  Source: [H5Adeprec.c:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Adeprec.c#L75) · [H5Apublic.h:1115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L1115)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fe298019fa21641b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Acreate2`](../../docs/core_catalog/bindings/document.lm2#L49650)

  H5Acreate2() creates an attribute, `attr_name`, which is attached to the object specified by the identifier `loc_id.`

  **Result:** \hid_ti{attribute}

  Success:    An ID for the created attribute

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Acreate2`](../../docs/core_catalog/bindings/document.lm2#L49650):**

  ```lm2
  document\hdf5\hdf5\H5Acreate2(input_loc_id input_attr_name input_type_id input_space_id input_acpl_id input_aapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5A.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-224)

  Source: [H5A.c:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L190) · [H5Apublic.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5f674b5a598ecd95).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Acreate_async`](../../docs/core_catalog/bindings/document.lm2#L44314)

  -------------------------------------------------------------------------- Function: H5Acreate_sync

  **Result:** Success:    An attribute ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Acreate_async`](../../docs/core_catalog/bindings/document.lm2#L44314):**

  ```lm2
  document\hdf5\hdf5\H5Acreate_async(input_app_file input_app_func input_app_line input_loc_id input_attr_name input_type_id input_space_id input_acpl_id input_aapl_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5A.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-250)

  Source: [H5A.c:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L239) · [H5Apublic.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L149)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_02345c5862070583).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Acreate_by_name`](../../docs/core_catalog/bindings/document.lm2#L48819)

  H5Acreate_by_name() creates an attribute, `attr_name`, which is attached to the object specified by `loc_id` and `obj_name.`

  **Result:** \hid_ti{attribute}

  **Call shape [`H5Acreate_by_name`](../../docs/core_catalog/bindings/document.lm2#L48819):**

  ```lm2
  document\hdf5\hdf5\H5Acreate_by_name(input_loc_id input_obj_name input_attr_name input_type_id input_space_id input_acpl_id input_aapl_id input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5A.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-372)

  Source: [H5A.c:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L341) · [H5Apublic.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L163)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0514ae6409386204).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Acreate_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L44036)

  -------------------------------------------------------------------------- Function: H5Acreate_by_name_async

  **Result:** Success:    An attribute ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Acreate_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L44036):**

  ```lm2
  document\hdf5\hdf5\H5Acreate_by_name_async(input_app_file input_app_func input_app_line input_loc_id input_obj_name input_attr_name input_type_id input_space_id input_acpl_id input_aapl_id input_lapl_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5A.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-399)

  Source: [H5A.c:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L388) · [H5Apublic.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L203)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_efc2a4fcaf713b69).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Adelete`](../../docs/core_catalog/bindings/document.lm2#L47289)

  H5Adelete() removes the attribute specified by its name, attr_name, from a file, dataset, group, or named datatype.

  **Result:** \herr_t

  **Call shape [`H5Adelete`](../../docs/core_catalog/bindings/document.lm2#L47289):**

  ```lm2
  document\hdf5\hdf5\H5Adelete(input_loc_id input_attr_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5A.c:2047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-2047)

  Source: [H5A.c:2032](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L2032) · [H5Apublic.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L219)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b4f05fd1e24a02c6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Adelete_by_idx`](../../docs/core_catalog/bindings/document.lm2#L47856)

  H5Adelete_by_idx() removes an attribute specified by its location in an index, from an object.

  **Result:** \herr_t

  **Call shape [`H5Adelete_by_idx`](../../docs/core_catalog/bindings/document.lm2#L47856):**

  ```lm2
  document\hdf5\hdf5\H5Adelete_by_idx(input_loc_id input_obj_name input_idx_type input_order input_n input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5A.c:2179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-2179)

  Source: [H5A.c:2154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L2154) · [H5Apublic.h:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L245)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_84035a3dda762a92).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Adelete_by_name`](../../docs/core_catalog/bindings/document.lm2#L48751)

  H5Adelete_by_name() removes the attribute `attr_name` from an object specified by location and name, `loc_id` and obj_name, respectively.

  **Result:** \herr_t

  **Call shape [`H5Adelete_by_name`](../../docs/core_catalog/bindings/document.lm2#L48751):**

  ```lm2
  document\hdf5\hdf5\H5Adelete_by_name(input_loc_id input_obj_name input_attr_name input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5A.c:2108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-2108)

  Source: [H5A.c:2091](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L2091) · [H5Apublic.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L285)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1646fdc13000b899).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aexists`](../../docs/core_catalog/bindings/document.lm2#L47420)

  H5Aexists() determines whether the attribute `attr_name` exists on the object specified by `obj_id.`

  **Result:** \htri_t

  Success:	true/false
  Failure:	Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Aexists`](../../docs/core_catalog/bindings/document.lm2#L47420):**

  ```lm2
  document\hdf5\hdf5\H5Aexists(input_obj_id input_attr_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5A.c:2415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-2415)

  Source: [H5A.c:2403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L2403) · [H5Apublic.h:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L311)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0e84712e82e06700).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aexists_async`](../../docs/core_catalog/bindings/document.lm2#L44742)

  -------------------------------------------------------------------------- NAME H5Aexists_async PURPOSE Asynchronous version of H5Aexists RETURNS Non-negative on success/Negative on failure --------------------------------------------------------------------------

  **Call shape [`H5Aexists_async`](../../docs/core_catalog/bindings/document.lm2#L44742):**

  ```lm2
  document\hdf5\hdf5\H5Aexists_async(input_app_file input_app_func input_app_line input_obj_id input_attr_name input_exists input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5A.c:2443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-2443)

  Source: [H5A.c:2434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L2434) · [H5Apublic.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L330)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fcf0d63c7ff3dd8d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aexists_by_name`](../../docs/core_catalog/bindings/document.lm2#L48771)

  H5Aexists_by_name() determines whether the attribute attr_name exists on an object. That object is specified by its location and name, `loc_id` and `obj_name`, respectively.

  **Result:** \htri_t

  Success:	true/false
  Failure:	Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Aexists_by_name`](../../docs/core_catalog/bindings/document.lm2#L48771):**

  ```lm2
  document\hdf5\hdf5\H5Aexists_by_name(input_obj_id input_obj_name input_attr_name input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5A.c:2528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-2528)

  Source: [H5A.c:2517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L2517) · [H5Apublic.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L342)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4c7f9d006f5c4bdc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aexists_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L44098)

  -------------------------------------------------------------------------- NAME H5Aexists_by_name_async PURPOSE Asynchronous version of H5Aexists_by_name RETURNS Non-negative on success/Negative on failure --------------------------------------------------------------------------

  **Call shape [`H5Aexists_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L44098):**

  ```lm2
  document\hdf5\hdf5\H5Aexists_by_name_async(input_app_file input_app_func input_app_line input_loc_id input_obj_name input_attr_name input_exists input_lapl_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5A.c:2556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-2556)

  Source: [H5A.c:2547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L2547) · [H5Apublic.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L373)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a758938329d7163b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L41559)

  -------------------------------------------------------------------------- NAME H5Aget_create_plist PURPOSE Gets a copy of the creation property list for an attribute USAGE hssize_t H5Aget_create_plist (attr_id, buf_size, buf) hid_t attr_id; IN: Attribute to get the name of RETURNS This function returns the ID of a copy of the attribute's creation property list, or H5I_INVALID_HID on failure.

  **Call shape [`H5Aget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L41559):**

  ```lm2
  document\hdf5\hdf5\H5Aget_create_plist(input_attr_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5A.c:1190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-1190)

  Source: [H5A.c:1170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L1170) · [H5Apublic.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L387)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6bad3d29eebdb24e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aget_info`](../../docs/core_catalog/bindings/document.lm2#L52463)

  H5Aget_info() retrieves attribute information, locating the attribute with an attribute identifier, `attr_id.` The attribute information is returned in the `ainfo` struct.

  **Result:** \herr_t

  **Call shape [`H5Aget_info`](../../docs/core_catalog/bindings/document.lm2#L52463):**

  ```lm2
  document\hdf5\hdf5\H5Aget_info(input_attr_id input_ainfo)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5A.c:1423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-1423)

  Source: [H5Apublic.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L408) · [H5Apublic.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L425)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fe0997a5589d0065).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aget_info_by_idx`](../../docs/core_catalog/bindings/document.lm2#L47908)

  H5Aget_info_by_idx() retrieves information for an attribute that is attached to an object, which is specified by its location and name, `loc_id` and `obj_name`, respectively. The attribute is located by its index position, and the attribute information is returned in the `ainfo` struct.

  **Result:** \herr_t

  **Call shape [`H5Aget_info_by_idx`](../../docs/core_catalog/bindings/document.lm2#L47908):**

  ```lm2
  document\hdf5\hdf5\H5Aget_info_by_idx(input_loc_id input_obj_name input_idx_type input_order input_n input_ainfo input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5A.c:1522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-1522)

  Source: [H5Apublic.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L427) · [H5Apublic.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L460)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4d4120c7e31283ee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aget_info_by_name`](../../docs/core_catalog/bindings/document.lm2#L48888)

  H5Aget_info_by_name() retrieves information for an attribute, attr_name, that is attached to an object specified by its location and name, `loc_id` and `obj_name`, respectively. The attribute information is returned in the `ainfo` struct.

  **Result:** \herr_t

  **Call shape [`H5Aget_info_by_name`](../../docs/core_catalog/bindings/document.lm2#L48888):**

  ```lm2
  document\hdf5\hdf5\H5Aget_info_by_name(input_loc_id input_obj_name input_attr_name input_ainfo input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5A.c:1463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-1463)

  Source: [H5Apublic.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L463) · [H5Apublic.h:489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L489)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6dac06d814b2b705).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aget_name`](../../docs/core_catalog/bindings/document.lm2#L55612)

  H5Aget_name() retrieves the name of an attribute specified by the identifier, `attr_id.`

  **Result:** Returns the length of the attribute's name, which may be longer
  than `buf_size`, if successful. Otherwise, returns a negative
  value.

  **Call shape [`H5Aget_name`](../../docs/core_catalog/bindings/document.lm2#L55612):**

  ```lm2
  document\hdf5\hdf5\H5Aget_name(input_attr_id input_buf_size input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5A.c:1243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-1243)

  Source: [H5Apublic.h:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L492) · [H5Apublic.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L513)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_20576538e4077374).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aget_name_by_idx`](../../docs/core_catalog/bindings/document.lm2#L48173)

  H5Aget_name_by_idx() retrieves the name of an attribute that is attached to an object, which is specified by its location and name, `loc_id` and `obj_name`, respectively. The attribute is located by its index position, the size of the name is specified in `size`, and the attribute name is returned in `name.`

  **Result:** Returns attribute name size, in bytes, if successful;
  otherwise, returns a negative value.

  **Call shape [`H5Aget_name_by_idx`](../../docs/core_catalog/bindings/document.lm2#L48173):**

  ```lm2
  document\hdf5\hdf5\H5Aget_name_by_idx(input_loc_id input_obj_name input_idx_type input_order input_n input_name input_size input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5A.c:1308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-1308)

  Source: [H5Apublic.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L515) · [H5Apublic.h:552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L552)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2d6885fa998466fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aget_num_attrs`](../../docs/core_catalog/bindings/document.lm2#L42258)

  -------------------------------------------------------------------------- NAME H5Aget_num_attrs PURPOSE Determines the number of attributes attached to an object NOTE Deprecated in favor of H5Oget_info[_by_idx] USAGE int H5Aget_num_attrs (loc_id) hid_t loc_id; IN: Object (dataset or group) to be queried RETURNS Number of attributes on success, negative on failure DESCRIPTION This function returns the number of attributes attached to a dataset or group, 'location_id'. NOTE Deprecated in favor of H5Oget_info --------------------------------------------------------------------------

  **Call shape [`H5Aget_num_attrs`](../../docs/core_catalog/bindings/document.lm2#L42258):**

  ```lm2
  document\hdf5\hdf5\H5Aget_num_attrs(input_loc_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Adeprec.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Adeprec.c&lang=en#line-312)

  Source: [H5Adeprec.c:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Adeprec.c#L293) · [H5Apublic.h:1150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L1150)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_975f49262a29152c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aget_space`](../../docs/core_catalog/bindings/document.lm2#L41567)

  -------------------------------------------------------------------------- NAME H5Aget_space PURPOSE Gets a copy of the dataspace for an attribute USAGE hid_t H5Aget_space (attr_id) hid_t attr_id; IN: Attribute to get dataspace of RETURNS A dataspace ID on success, H5I_INVALID_HID on failure

  **Call shape [`H5Aget_space`](../../docs/core_catalog/bindings/document.lm2#L41567):**

  ```lm2
  document\hdf5\hdf5\H5Aget_space(input_attr_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5A.c:1099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-1099)

  Source: [H5A.c:1082](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L1082) · [H5Apublic.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L556)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8bbcf81a661432e0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aget_storage_size`](../../docs/core_catalog/bindings/document.lm2#L41598)

  ------------------------------------------------------------------------- Function: H5Aget_storage_size

  **Result:** Success:	The amount of storage size allocated for the
  attribute.  The return value may be zero
  if no data has been stored.

  Failure:	Zero

  -------------------------------------------------------------------------

  **Call shape [`H5Aget_storage_size`](../../docs/core_catalog/bindings/document.lm2#L41598):**

  ```lm2
  document\hdf5\hdf5\H5Aget_storage_size(input_attr_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5A.c:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-1384)

  Source: [H5A.c:1369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L1369) · [H5Apublic.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L575)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5356d9e14626f9b1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aget_type`](../../docs/core_catalog/bindings/document.lm2#L41575)

  -------------------------------------------------------------------------- NAME H5Aget_type PURPOSE Gets a copy of the datatype for an attribute USAGE hid_t H5Aget_type (attr_id) hid_t attr_id; IN: Attribute to get datatype of RETURNS A datatype ID on success, H5I_INVALID_HID on failure

  **Call shape [`H5Aget_type`](../../docs/core_catalog/bindings/document.lm2#L41575):**

  ```lm2
  document\hdf5\hdf5\H5Aget_type(input_attr_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5A.c:1143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-1143)

  Source: [H5A.c:1126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L1126) · [H5Apublic.h:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L593)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b7cbf7e27b1750ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aiterate1`](../../docs/core_catalog/bindings/document.lm2#L55177)

  H5Aiterate1() iterates over the attributes of the object specified by its identifier, `loc_id.` The object can be a group, dataset, or named datatype. For each attribute of the object, the `op_data` and some additional information specified below are passed to the operator function `op.` The iteration begins with the attribute specified by its index, `idx`; the index for the next attribute to be processed by the operator, op, is returned in `idx.` If `idx` is the null pointer, then all attributes are processed.

  **Result:** \herr_t

  \deprecation_note{H5Aiterate2()}

  **Call shape [`H5Aiterate1`](../../docs/core_catalog/bindings/document.lm2#L55177):**

  ```lm2
  document\hdf5\hdf5\H5Aiterate1(input_loc_id input_idx input_op input_op_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Adeprec.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Adeprec.c&lang=en#line-387)

  Source: [H5Apublic.h:1170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L1170) · [H5Apublic.h:1205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L1205)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9d0781221bf87a8a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aiterate2`](../../docs/core_catalog/bindings/document.lm2#L47075)

  H5Aiterate2() iterates over the attributes attached to a dataset, named datatype, or group, as specified by `loc_id.` For each attribute, user-provided data, `op_data`, with additional information, as defined below, is passed to a user-defined function, `op`, which operates on that attribute.

  **Result:** \herr_t
  Further note that this function returns the return value of the
  last operator if it was non-zero, which can be a negative value,
  zero if all attributes were processed, or a positive value
  indicating short-circuit success.

  **Call shape [`H5Aiterate2`](../../docs/core_catalog/bindings/document.lm2#L47075):**

  ```lm2
  document\hdf5\hdf5\H5Aiterate2(input_loc_id input_idx_type input_order input_idx input_op input_op_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5A.c:1884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-1884)

  Source: [H5Apublic.h:615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L615) · [H5Apublic.h:671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L671)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1ac777da486ea72a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aiterate_by_name`](../../docs/core_catalog/bindings/document.lm2#L48238)

  H5Aiterate_by_name() iterates over the attributes attached to the dataset or group specified with `loc_id` and `obj_name.` For each attribute, user-provided data, `op_data`, with additional information, as defined below, is passed to a user-defined function, `op`, which operates on that attribute.

  **Result:** \herr_t
  Further note that this function returns the return value of
  the last operator if it is non-zero, which can be a negative
  value, zero if all attributes were processed, or a positive value
  indicating short-circuit success.

  **Call shape [`H5Aiterate_by_name`](../../docs/core_catalog/bindings/document.lm2#L48238):**

  ```lm2
  document\hdf5\hdf5\H5Aiterate_by_name(input_loc_id input_obj_name input_idx_type input_order input_idx input_op input_op_data input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5A.c:1976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-1976)

  Source: [H5Apublic.h:674](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L674) · [H5Apublic.h:731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L731)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6d524909ba995f2a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aopen`](../../docs/core_catalog/bindings/document.lm2#L49406)

  H5Aopen() opens an existing attribute, `attr_name`, that is attached to the object specified by an object identifier, `obj_id.`

  **Result:** \hid_ti{attribute}

  **Call shape [`H5Aopen`](../../docs/core_catalog/bindings/document.lm2#L49406):**

  ```lm2
  document\hdf5\hdf5\H5Aopen(input_obj_id input_attr_name input_aapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5A.c:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-540)

  Source: [H5A.c:520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L520) · [H5Apublic.h:735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L735)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f1808fe2c82132a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aopen_async`](../../docs/core_catalog/bindings/document.lm2#L44600)

  -------------------------------------------------------------------------- NAME H5Aopen_async PURPOSE Asynchronous version of H5Aopen

  **Call shape [`H5Aopen_async`](../../docs/core_catalog/bindings/document.lm2#L44600):**

  ```lm2
  document\hdf5\hdf5\H5Aopen_async(input_app_file input_app_func input_app_line input_obj_id input_attr_name input_aapl_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5A.c:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-565)

  Source: [H5A.c:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L554) · [H5Apublic.h:768](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L768)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_caecdb2af59f269f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aopen_by_idx`](../../docs/core_catalog/bindings/document.lm2#L47881)

  H5Aopen_by_idx() opens an existing attribute that is attached to an object specified by location and name, `loc_id` and obj_name, respectively.

  **Result:** \hid_ti{attribute}

  **Call shape [`H5Aopen_by_idx`](../../docs/core_catalog/bindings/document.lm2#L47881):**

  ```lm2
  document\hdf5\hdf5\H5Aopen_by_idx(input_loc_id input_obj_name input_idx_type input_order input_n input_aapl_id input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5A.c:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-807)

  Source: [H5A.c:782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L782) · [H5Apublic.h:779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L779)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_42e6dc3d3606a4c5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aopen_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L43996)

  -------------------------------------------------------------------------- NAME H5Aopen_by_idx_async PURPOSE Asynchronous version of H5Aopen_by_idx

  **Call shape [`H5Aopen_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L43996):**

  ```lm2
  document\hdf5\hdf5\H5Aopen_by_idx_async(input_app_file input_app_func input_app_line input_loc_id input_obj_name input_idx_type input_order input_n input_aapl_id input_lapl_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5A.c:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-834)

  Source: [H5A.c:823](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L823) · [H5Apublic.h:822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L822)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_59bbf1539650f46c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aopen_by_name`](../../docs/core_catalog/bindings/document.lm2#L48792)

  H5Aopen_by_name() opens an existing attribute, `attr_name`, that is attached to an object specified by location and name, loc_id and `obj_name`, respectively.

  **Result:** \hid_ti{attribute}

  **Call shape [`H5Aopen_by_name`](../../docs/core_catalog/bindings/document.lm2#L48792):**

  ```lm2
  document\hdf5\hdf5\H5Aopen_by_name(input_loc_id input_obj_name input_attr_name input_aapl_id input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5A.c:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-669)

  Source: [H5A.c:647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L647) · [H5Apublic.h:836](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L836)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c8ba96003418b7bd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aopen_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L44069)

  -------------------------------------------------------------------------- NAME H5Aopen_by_name_async PURPOSE Asynchronous version of H5Aopen_by_name

  **Call shape [`H5Aopen_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L44069):**

  ```lm2
  document\hdf5\hdf5\H5Aopen_by_name_async(input_app_file input_app_func input_app_line input_loc_id input_obj_name input_attr_name input_aapl_id input_lapl_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5A.c:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-695)

  Source: [H5A.c:684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L684) · [H5Apublic.h:877](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L877)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d4f5e924bb13d793).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aopen_idx`](../../docs/core_catalog/bindings/document.lm2#L55996)

  H5Aopen_idx() opens an attribute that is attached to the object specified with `loc_id.` The location object may be either a group, dataset, or named datatype, all of which may have any sort of attribute. The attribute specified by the index, idx, indicates the attribute to access. The value of `idx` is a 0-based, non-negative integer. The attribute identifier returned from this function must be released with H5Aclose() or resource leaks will develop.

  **Result:** \hid_ti{attribute}

  \deprecation_note{H5Aopen_by_idx()}

  **Call shape [`H5Aopen_idx`](../../docs/core_catalog/bindings/document.lm2#L55996):**

  ```lm2
  document\hdf5\hdf5\H5Aopen_idx(input_loc_id input_idx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Adeprec.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Adeprec.c&lang=en#line-246)

  Source: [H5Adeprec.c:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Adeprec.c#L223) · [H5Apublic.h:1207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L1207)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c31f27082c7852cb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aopen_name`](../../docs/core_catalog/bindings/document.lm2#L47322)

  H5Aopen_name() opens an attribute specified by its name, name, which is attached to the object specified with loc_id. The location object may be either a group, dataset, or named datatype, which may have any sort of attribute. The attribute identifier returned from this function must be released with H5Aclose() or resource leaks will develop.

  **Result:** \hid_ti{attribute}

  \deprecation_note{H5Aopen_by_name()}

  **Call shape [`H5Aopen_name`](../../docs/core_catalog/bindings/document.lm2#L47322):**

  ```lm2
  document\hdf5\hdf5\H5Aopen_name(input_loc_id input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Adeprec.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Adeprec.c&lang=en#line-179)

  Source: [H5Adeprec.c:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Adeprec.c#L156) · [H5Apublic.h:1233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L1233)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9624f2cc0d69aab3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aread`](../../docs/core_catalog/bindings/document.lm2#L51343)

  H5Aread() reads an attribute, specified with `attr_id.` The attribute's in-memory datatype is specified with `type_id.` The entire attribute is read into `buf` from the file.

  **Result:** \herr_t

  **Call shape [`H5Aread`](../../docs/core_catalog/bindings/document.lm2#L51343):**

  ```lm2
  document\hdf5\hdf5\H5Aread(input_attr_id input_type_id input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5A.c:1029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-1029)

  Source: [H5Apublic.h:891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L891) · [H5Apublic.h:920](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L920)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8ea3087ced3ad214).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aread_async`](../../docs/core_catalog/bindings/document.lm2#L45195)

  **Call shape [`H5Aread_async`](../../docs/core_catalog/bindings/document.lm2#L45195):**

  ```lm2
  document\hdf5\hdf5\H5Aread_async(input_app_file input_app_func input_app_line input_attr_id input_dtype_id input_buf input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5A.c:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-1052)

  Source: [H5Apublic.h:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L922) · [H5Apublic.h:927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L927)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4e36be3bb84e7785).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Arename`](../../docs/core_catalog/bindings/document.lm2#L48347)

  H5Arename() changes the name of the attribute located at loc_id.

  **Result:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Arename`](../../docs/core_catalog/bindings/document.lm2#L48347):**

  ```lm2
  document\hdf5\hdf5\H5Arename(input_loc_id input_old_name input_new_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5A.c:1673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-1673)

  Source: [H5A.c:1662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L1662) · [H5Apublic.h:933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L933)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3ae5b9ebcd438a09).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Arename_async`](../../docs/core_catalog/bindings/document.lm2#L44127)

  -------------------------------------------------------------------------- NAME H5Arename_async PURPOSE Asynchronous version of H5Arename RETURNS Non-negative on success/Negative on failure --------------------------------------------------------------------------

  **Call shape [`H5Arename_async`](../../docs/core_catalog/bindings/document.lm2#L44127):**

  ```lm2
  document\hdf5\hdf5\H5Arename_async(input_app_file input_app_func input_app_line input_loc_id input_old_name input_new_name input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5A.c:1696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-1696)

  Source: [H5A.c:1687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L1687) · [H5Apublic.h:955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L955)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a3429b86eabf419f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Arename_by_name`](../../docs/core_catalog/bindings/document.lm2#L48427)

  H5Arename_by_name() changes the name of attribute that is attached to the object specified by `loc_id` and `obj_name.` The attribute named `old_attr_name` is renamed new_attr_name.

  **Result:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Arename_by_name`](../../docs/core_catalog/bindings/document.lm2#L48427):**

  ```lm2
  document\hdf5\hdf5\H5Arename_by_name(input_loc_id input_obj_name input_old_attr_name input_new_attr_name input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5A.c:1785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-1785)

  Source: [H5A.c:1774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L1774) · [H5Apublic.h:1019](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L1019)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ef1841a7c6db475d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Arename_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L44160)

  -------------------------------------------------------------------------- NAME H5Arename_by_name_async PURPOSE Asynchronous version of H5Arename_by_name RETURNS Non-negative on success/Negative on failure --------------------------------------------------------------------------

  **Call shape [`H5Arename_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L44160):**

  ```lm2
  document\hdf5\hdf5\H5Arename_by_name_async(input_app_file input_app_func input_app_line input_loc_id input_obj_name input_old_attr_name input_new_attr_name input_lapl_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5A.c:1810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-1810)

  Source: [H5A.c:1801](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L1801) · [H5Apublic.h:966](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L966)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_03ce5f72ffe869e3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Awrite`](../../docs/core_catalog/bindings/document.lm2#L51027)

  H5Awrite() writes an attribute, specified with `attr_id.` The attribute's in-memory datatype is specified with `type_id.` The entire attribute is written from `buf` to the file.

  **Result:** \herr_t

  **Call shape [`H5Awrite`](../../docs/core_catalog/bindings/document.lm2#L51027):**

  ```lm2
  document\hdf5\hdf5\H5Awrite(input_attr_id input_type_id input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5A.c:923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-923)

  Source: [H5A.c:906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L906) · [H5Apublic.h:979](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L979)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_003f811fdec38509).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Awrite_async`](../../docs/core_catalog/bindings/document.lm2#L45108)

  -------------------------------------------------------------------------- NAME H5Awrite_async PURPOSE Asynchronous version of H5Awrite RETURNS Non-negative on success/Negative on failure --------------------------------------------------------------------------

  **Call shape [`H5Awrite_async`](../../docs/core_catalog/bindings/document.lm2#L45108):**

  ```lm2
  document\hdf5\hdf5\H5Awrite_async(input_app_file input_app_func input_app_line input_attr_id input_type_id input_buf input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5A.c:946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=en#line-946)

  Source: [H5A.c:937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L937) · [H5Apublic.h:1008](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L1008)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e3cbc6ba4bcaba1c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5allocate_memory`](../../docs/core_catalog/bindings/document.lm2#L58651)

  H5allocate_memory() allocates a memory buffer of size bytes that will later be freed internally by the HDF5 library.

  **Result:** On success, returns pointer to newly allocated buffer or returns
  NULL if size is 0 (zero).\n
  Returns NULL on failure.

  Success:    A pointer to the allocated buffer or NULL if the size
  parameter is zero.

  Failure:    NULL (but may also be NULL w/ size 0!)

  -------------------------------------------------------------------------

  **Call shape [`H5allocate_memory`](../../docs/core_catalog/bindings/document.lm2#L58651):**

  ```lm2
  document\hdf5\hdf5\H5allocate_memory(input_size input_clear)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5.c:1163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=en#line-1163)

  Source: [H5.c:1134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5.c#L1134) · [H5public.h:842](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L842)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b0eeab347dac9d5e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5atclose`](../../docs/core_catalog/bindings/document.lm2#L43640)

  H5atclose() registers a callback that the HDF5 library will invoke when closing. The full capabilities of the HDF5 library are available to callbacks invoked through this mechanism, and library shutdown will only begin in earnest when all callbacks have been invoked and have returned.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5atclose`](../../docs/core_catalog/bindings/document.lm2#L43640):**

  ```lm2
  document\hdf5\hdf5\H5atclose(input_func input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5.c:1083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=en#line-1083)

  Source: [H5.c:1072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5.c#L1072) · [H5public.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L540)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0345751c6eaaf31e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

<a id="purpose-plugins"></a>
## Filter and extension loading

Plugins extend HDF5 filters and other facilities. The path list controls search order, while loading flags select allowed plugin categories.

| Arguments | Meaning and use |
| --- | --- |
| `search_path`, `index`, `plugin_control_mask`, `path_buf`, `buf_size`, `num_paths`, `filter`, `filter_config_flags` | A plugin search path and list position; the mask enables loading categories. Filter/cls supplies a filter or its description, and config_flags reports capabilities. |

- [`document\hdf5\H5PLappend`](../../docs/core_catalog/bindings/document.lm2#L41389)

  H5PLappend() inserts a plugin path at the end of the plugin search path list.

  **Result:** \herr_t

  Success:    Non-negative
  Failure:   Negative

  -------------------------------------------------------------------------

  **Call shape [`H5PLappend`](../../docs/core_catalog/bindings/document.lm2#L41389):**

  ```lm2
  document\hdf5\hdf5\H5PLappend(input_search_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5PL.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=en#line-134)

  Source: [H5PL.c:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5PL.c#L123) · [H5PLpublic.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5PLpublic.h#L116)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3fe54b2014835ec7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PLget`](../../docs/core_catalog/bindings/document.lm2#L58754)

  H5PLget() queries the plugin path at a specified index. If `path_buf` is non-NULL then it writes up to `buf_size` bytes into that buffer and always returns the length of the path name.

  **Result:** Returns the length of the path, a non-negative value, if successful; otherwise returns a negative
  value.

  Success:    The length of path
  Failure:    A negative value

  -------------------------------------------------------------------------

  **Call shape [`H5PLget`](../../docs/core_catalog/bindings/document.lm2#L58754):**

  ```lm2
  document\hdf5\hdf5\H5PLget(input_index input_path_buf input_buf_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5PL.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=en#line-326)

  Source: [H5PL.c:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5PL.c#L301) · [H5PLpublic.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5PLpublic.h#L185)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1a2170cfb21850b8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PLget_loading_state`](../../docs/core_catalog/bindings/document.lm2#L59161)

  H5PLget_loading_state() retrieves the bitmask that controls whether a certain type of plugin (e.g.: filters, VOL drivers) will be loaded by the HDF5 library.

  **Result:** \herr_t

  **Call shape [`H5PLget_loading_state`](../../docs/core_catalog/bindings/document.lm2#L59161):**

  ```lm2
  document\hdf5\hdf5\H5PLget_loading_state(input_plugin_control_mask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5PL.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=en#line-106)

  Source: [H5PLpublic.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5PLpublic.h#L91) · [H5PLpublic.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5PLpublic.h#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3fa30a79612661ad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PLget_plugin_info`](../../docs/core_catalog/bindings/document.lm2#L58857)

  **Call shape [`H5PLget_plugin_info`](../../docs/core_catalog/bindings/document.lm2#L58857):**

  ```lm2
  document\hdf5\hdf5\H5PLget_plugin_info()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [H5PLextern.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5PLextern.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2d32dcc3059748a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PLget_plugin_type`](../../docs/core_catalog/bindings/document.lm2#L58779)

  These two functions are necessary to load this plugin using the HDF5 library.

  **Call shape [`H5PLget_plugin_type`](../../docs/core_catalog/bindings/document.lm2#L58779):**

  ```lm2
  document\hdf5\hdf5\H5PLget_plugin_type()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [null_vfd_plugin.c:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/test/null_vfd_plugin.c#L153) · [H5PLextern.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5PLextern.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f501a0af726d2b60).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PLinsert`](../../docs/core_catalog/bindings/document.lm2#L45612)

  H5PLinsert() inserts a plugin path at the specified index in the plugin search path list, moving other paths after `index.`

  **Result:** \herr_t

  Success:    Non-negative
  Failure:   Negative

  -------------------------------------------------------------------------

  **Call shape [`H5PLinsert`](../../docs/core_catalog/bindings/document.lm2#L45612):**

  ```lm2
  document\hdf5\hdf5\H5PLinsert(input_search_path input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5PL.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=en#line-237)

  Source: [H5PL.c:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5PL.c#L225) · [H5PLpublic.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5PLpublic.h#L156)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_992188dfe7e11c17).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PLprepend`](../../docs/core_catalog/bindings/document.lm2#L41397)

  H5PLprepend() inserts a plugin path at the end of the plugin search path list.

  **Result:** \herr_t

  Success:    Non-negative
  Failure:   Negative

  -------------------------------------------------------------------------

  **Call shape [`H5PLprepend`](../../docs/core_catalog/bindings/document.lm2#L41397):**

  ```lm2
  document\hdf5\hdf5\H5PLprepend(input_search_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5PL.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=en#line-165)

  Source: [H5PL.c:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5PL.c#L154) · [H5PLpublic.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5PLpublic.h#L129)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_63d6188d8137e927).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PLremove`](../../docs/core_catalog/bindings/document.lm2#L59174)

  H5PLremove() removes a plugin path at the specified `index` and compacts the plugin search path list.

  **Result:** \herr_t

  Success:    Non-negative
  Failure:   Negative

  Non-negative or success.

  -------------------------------------------------------------------------

  **Call shape [`H5PLremove`](../../docs/core_catalog/bindings/document.lm2#L59174):**

  ```lm2
  document\hdf5\hdf5\H5PLremove(input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5PL.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=en#line-278)

  Source: [H5PL.c:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5PL.c#L264) · [H5PLpublic.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5PLpublic.h#L171)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4821f61c02714a99).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PLreplace`](../../docs/core_catalog/bindings/document.lm2#L45621)

  H5PLreplace() replaces a plugin path at the specified index in the plugin search path list.

  **Result:** \herr_t

  Non-negative or success.

  -------------------------------------------------------------------------

  **Call shape [`H5PLreplace`](../../docs/core_catalog/bindings/document.lm2#L45621):**

  ```lm2
  document\hdf5\hdf5\H5PLreplace(input_search_path input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5PL.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=en#line-196)

  Source: [H5PL.c:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5PL.c#L185) · [H5PLpublic.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5PLpublic.h#L142)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0960f0a27f255079).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PLset_loading_state`](../../docs/core_catalog/bindings/document.lm2#L59219)

  H5PLset_loading_state() uses one argument to enable or disable individual plugin types.

  **Result:** \herr_t

  Success:    Non-negative
  Failure:   Negative

  -------------------------------------------------------------------------

  **Call shape [`H5PLset_loading_state`](../../docs/core_catalog/bindings/document.lm2#L59219):**

  ```lm2
  document\hdf5\hdf5\H5PLset_loading_state(input_plugin_control_mask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5PL.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=en#line-75)

  Source: [H5PL.c:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5PL.c#L50) · [H5PLpublic.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5PLpublic.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4f1525747c5eea0f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PLsize`](../../docs/core_catalog/bindings/document.lm2#L59145)

  H5PLsize() retrieves the number of paths stored in the plugin search path list.

  **Result:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5PLsize`](../../docs/core_catalog/bindings/document.lm2#L59145):**

  ```lm2
  document\hdf5\hdf5\H5PLsize(input_num_paths)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5PL.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=en#line-377)

  Source: [H5PL.c:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5PL.c#L366) · [H5PLpublic.h:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5PLpublic.h#L209)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8fefa2e716363228).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Zfilter_avail`](../../docs/core_catalog/bindings/document.lm2#L41125)

  H5Zfilter_avail() determines whether the filter specified in `id` is available to the application.

  **Result:** \htri_t

  Non-negative (true/false) on success/Negative on failure
  -------------------------------------------------------------------------

  **Call shape [`H5Zfilter_avail`](../../docs/core_catalog/bindings/document.lm2#L41125):**

  ```lm2
  document\hdf5\hdf5\H5Zfilter_avail(input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Z.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Z.c&lang=en#line-772)

  Source: [H5Z.c:763](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Z.c#L763) · [H5Zpublic.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Zpublic.h#L296)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bea9600f83f85990).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data compression](https://en.wikipedia.org/wiki/Data_compression) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Zget_filter_info`](../../docs/core_catalog/bindings/document.lm2#L43623)

  H5Zget_filter_info() retrieves information about a filter. At present, this means that the function retrieves a filter's configuration flags, indicating whether the filter is configured to decode data, encode data, neither, or both.

  **Result:** \herr_t

  **Upstream example:**

  ```c
           H5Z_FILTER_CONFIG_ENCODE_ENABLED & filter_config_flags
  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`H5Zget_filter_info`](../../docs/core_catalog/bindings/document.lm2#L43623):**

  ```lm2
  document\hdf5\hdf5\H5Zget_filter_info(input_filter input_filter_config_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Z.c:2077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Z.c&lang=en#line-2077)

  Source: [H5Zpublic.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Zpublic.h#L310) · [H5Zpublic.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Zpublic.h#L366)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_37f515222b4bfaa8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data compression](https://en.wikipedia.org/wiki/Data_compression) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Zregister`](../../docs/core_catalog/bindings/document.lm2#L41494)

  H5Zregister() registers a new filter with the HDF5 library.

  **Result:** \herr_t

  Non-negative on success/Negative on failure
  -------------------------------------------------------------------------

  **Call shape [`H5Zregister`](../../docs/core_catalog/bindings/document.lm2#L41494):**

  ```lm2
  document\hdf5\hdf5\H5Zregister(input_cls)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Z.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Z.c&lang=en#line-223)

  Source: [H5Z.c:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Z.c#L214) · [H5Zdevelop.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Zdevelop.h#L242)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_975690f96cb873e6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data compression](https://en.wikipedia.org/wiki/Data_compression) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Zunregister`](../../docs/core_catalog/bindings/document.lm2#L41113)

  H5Zunregister() unregisters the filter specified in `id.`

  **Result:** \herr_t

  Non-negative on success
  Negative on failure
  -------------------------------------------------------------------------

  **Call shape [`H5Zunregister`](../../docs/core_catalog/bindings/document.lm2#L41113):**

  ```lm2
  document\hdf5\hdf5\H5Zunregister(input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Z.c:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Z.c&lang=en#line-425)

  Source: [H5Z.c:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Z.c#L415) · [H5Zdevelop.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Zdevelop.h#L480)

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

- [`document\hdf5\H5Iclear_type`](../../docs/core_catalog/bindings/document.lm2#L43481)

  H5Iclear_type() deletes all identifiers of the type identified by the argument `type.`

  **Result:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Iclear_type`](../../docs/core_catalog/bindings/document.lm2#L43481):**

  ```lm2
  document\hdf5\hdf5\H5Iclear_type(input_type input_force)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5I.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-191)

  Source: [H5I.c:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5I.c#L179) · [H5Ipublic.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L417)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b24377d77669068f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Idec_ref`](../../docs/core_catalog/bindings/document.lm2#L42162)

  ------------------------------------------------------------------------- Function: H5Idec_ref

  **Result:** Success:    New reference count
  Failure:    -1

  -------------------------------------------------------------------------

  **Call shape [`H5Idec_ref`](../../docs/core_catalog/bindings/document.lm2#L42162):**

  ```lm2
  document\hdf5\hdf5\H5Idec_ref(input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5I.c:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-402)

  Source: [H5I.c:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5I.c#L389) · [H5Ipublic.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L318)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2dce7fb1d8caeb6e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Idec_type_ref`](../../docs/core_catalog/bindings/document.lm2#L40264)

  H5Idec_type_ref() decrements the reference count on an identifier type. The reference count is used by the library to indicate when an identifier type can be destroyed. If the reference count reaches zero, this function will destroy it.

  **Result:** Returns the current reference count on success, negative on failure.

  Success:    Number of references to type
  Failure:    -1

  -------------------------------------------------------------------------

  **Call shape [`H5Idec_type_ref`](../../docs/core_catalog/bindings/document.lm2#L40264):**

  ```lm2
  document\hdf5\hdf5\H5Idec_type_ref(input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5I.c:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-534)

  Source: [H5I.c:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5I.c#L509) · [H5Ipublic.h:489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L489)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_93eb5df9700009a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Idestroy_type`](../../docs/core_catalog/bindings/document.lm2#L40239)

  H5Idestroy_type deletes an entire identifier type `type.` All identifiers of this type are destroyed and no new identifiers of this type can be registered.

  **Result:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Idestroy_type`](../../docs/core_catalog/bindings/document.lm2#L40239):**

  ```lm2
  document\hdf5\hdf5\H5Idestroy_type(input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5I.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-220)

  Source: [H5I.c:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5I.c#L206) · [H5Ipublic.h:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L443)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1277b10b52ecd099).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iget_file_id`](../../docs/core_catalog/bindings/document.lm2#L42113)

  ------------------------------------------------------------------------- Function: H5Iget_file_id

  **Result:** Success:    The file ID associated with the object

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Iget_file_id`](../../docs/core_catalog/bindings/document.lm2#L42113):**

  ```lm2
  document\hdf5\hdf5\H5Iget_file_id(input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5I.c:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-792)

  Source: [H5I.c:779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5I.c#L779) · [H5Ipublic.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L211)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a2f5057392f5ac69).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iget_name`](../../docs/core_catalog/bindings/document.lm2#L53492)

  H5Iget_name() retrieves a name for the object identified by `id.`

  **Result:** ssize_t

  **Call shape [`H5Iget_name`](../../docs/core_catalog/bindings/document.lm2#L53492):**

  ```lm2
  document\hdf5\hdf5\H5Iget_name(input_id input_name input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5I.c:852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-852)

  Source: [H5Ipublic.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L235) · [H5Ipublic.h:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L272)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ea79d9946398cad8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iget_ref`](../../docs/core_catalog/bindings/document.lm2#L42170)

  ------------------------------------------------------------------------- Function: H5Iget_ref

  **Result:** Success:    Reference count
  Failure:    -1

  -------------------------------------------------------------------------

  **Call shape [`H5Iget_ref`](../../docs/core_catalog/bindings/document.lm2#L42170):**

  ```lm2
  document\hdf5\hdf5\H5Iget_ref(input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5I.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-460)

  Source: [H5I.c:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5I.c#L449) · [H5Ipublic.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L364)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ead5133a5dec9ca6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iget_type`](../../docs/core_catalog/bindings/document.lm2#L42138)

  id. If no valid type can be determined or the identifier submitted is invalid, the function returns #H5I_BADID.

  **Result:** Success:    A positive integer (corresponding to an H5I_type_t
  enum value for library ID types, but not for user
  ID types).
  Failure:    H5I_BADID

  -------------------------------------------------------------------------

  **Call shape [`H5Iget_type`](../../docs/core_catalog/bindings/document.lm2#L42138):**

  ```lm2
  document\hdf5\hdf5\H5Iget_type(input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5I.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-343)

  Source: [H5I.c:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5I.c#L327) · [H5Ipublic.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L185)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_91f7b31b574d40b1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iget_type_ref`](../../docs/core_catalog/bindings/document.lm2#L40273)

  H5Iget_type_ref() retrieves the reference count on an ID type. The reference count is used by the library to indicate when an ID type can be destroyed.

  **Result:** Returns the current reference count on success, negative on failure.

  Success:    Reference count
  Failure:    -1

  -------------------------------------------------------------------------

  **Call shape [`H5Iget_type_ref`](../../docs/core_catalog/bindings/document.lm2#L40273):**

  ```lm2
  document\hdf5\hdf5\H5Iget_type_ref(input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5I.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-560)

  Source: [H5I.c:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5I.c#L549) · [H5Ipublic.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L511)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ff6c5df7fc5a9fa4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iinc_ref`](../../docs/core_catalog/bindings/document.lm2#L42178)

  ------------------------------------------------------------------------- Function: H5Iinc_ref

  **Result:** Success:    New reference count
  Failure:    -1

  -------------------------------------------------------------------------

  **Call shape [`H5Iinc_ref`](../../docs/core_catalog/bindings/document.lm2#L42178):**

  ```lm2
  document\hdf5\hdf5\H5Iinc_ref(input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5I.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-431)

  Source: [H5I.c:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5I.c#L420) · [H5Ipublic.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L273)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8122ef68ff2dce32).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iinc_type_ref`](../../docs/core_catalog/bindings/document.lm2#L40282)

  H5Iinc_type_ref() increments the reference count on an ID type. The reference count is used by the library to indicate when an ID type can be destroyed.

  **Result:** Returns the current reference count on success, negative on failure.

  Success:    New reference count
  Failure:    -1

  -------------------------------------------------------------------------

  **Call shape [`H5Iinc_type_ref`](../../docs/core_catalog/bindings/document.lm2#L40282):**

  ```lm2
  document\hdf5\hdf5\H5Iinc_type_ref(input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5I.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-489)

  Source: [H5I.c:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5I.c#L478) · [H5Ipublic.h:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L468)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_be6b686ed230a93e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iis_valid`](../../docs/core_catalog/bindings/document.lm2#L42150)

  Out-of-range values: negative, for example Previously-valid identifiers that have been released: for example, a dataset identifier for which the dataset has been closed

  **Result:** true/false/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Iis_valid`](../../docs/core_catalog/bindings/document.lm2#L42150):**

  ```lm2
  document\hdf5\hdf5\H5Iis_valid(input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5I.c:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-591)

  Source: [H5I.c:580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5I.c#L580) · [H5Ipublic.h:647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L647)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4a886d02a6721315).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iiterate`](../../docs/core_catalog/bindings/document.lm2#L43409)

  H5Iiterate() calls the callback function `op` for each member of the identifier type `type.` The callback function type for `op`, H5I_iterate_func_t, is defined in H5Ipublic.h as: this H5I_iterate_func_t_snip op takes as parameters the identifier and a pass through of op_data, and returns an herr_t.

  **Result:** The last value returned by `op`

  The last value returned by op

  -------------------------------------------------------------------------

  **Call shape [`H5Iiterate`](../../docs/core_catalog/bindings/document.lm2#L43409):**

  ```lm2
  document\hdf5\hdf5\H5Iiterate(input_type input_op input_op_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5I.c:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-758)

  Source: [H5I.c:737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5I.c#L737) · [H5Ipublic.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L575)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d835e3025ea3ce09).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Inmembers`](../../docs/core_catalog/bindings/document.lm2#L43495)

  H5Inmembers() returns the number of identifiers of the identifier type specified in `type.`

  **Result:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Inmembers`](../../docs/core_catalog/bindings/document.lm2#L43495):**

  ```lm2
  document\hdf5\hdf5\H5Inmembers(input_type input_num_members)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5I.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-148)

  Source: [H5I.c:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5I.c#L135) · [H5Ipublic.h:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L609)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_63ba381b0f479ae0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iobject_verify`](../../docs/core_catalog/bindings/document.lm2#L46261)

  H5Iobject_verify() returns a pointer to the memory referenced by id after verifying that `id` is of type `type.` This function is analogous to dereferencing a pointer in C with type checking.

  **Result:** Pointer to the object referenced by `id` on success, NULL on failure.

  Success:    Non-NULL object pointer associated with the
  specified ID.
  Failure:    NULL

  -------------------------------------------------------------------------

  **Call shape [`H5Iobject_verify`](../../docs/core_catalog/bindings/document.lm2#L46261):**

  ```lm2
  document\hdf5\hdf5\H5Iobject_verify(input_id input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5I.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-309)

  Source: [H5I.c:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5I.c#L295) · [H5Ipublic.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L128)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_63182b54477d7125).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iregister`](../../docs/core_catalog/bindings/document.lm2#L43445)

  H5Iregister() creates and returns a new ID for an object.

  **Result:** \hid_t{object}

  Success:    New object ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Iregister`](../../docs/core_catalog/bindings/document.lm2#L43445):**

  ```lm2
  document\hdf5\hdf5\H5Iregister(input_type input_object)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5I.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-246)

  Source: [H5I.c:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5I.c#L235) · [H5Ipublic.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9456557d4f526d76).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iregister_future`](../../docs/core_catalog/bindings/document.lm2#L43467)

  H5Iregister_future() creates and returns a new ID for a "future" object. Future objects are a special kind of object and represent a placeholder for an object that has not yet been created or opened. The `realize_cb` will be invoked by the HDF5 library to 'realize' the future object as an actual object. A call to H5Iobject_verify() will invoke the `realize_cb` callback and if it successfully returns, will return the actual object, not the future object.

  **Result:** \hid_t{object}

  Success:    New future object ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Iregister_future`](../../docs/core_catalog/bindings/document.lm2#L43467):**

  ```lm2
  document\hdf5\hdf5\H5Iregister_future(input_type input_object input_realize_cb input_discard_cb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5I.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-274)

  Source: [H5I.c:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5I.c#L263) · [H5Idevelop.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Idevelop.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_083cf3e83a0d9e09).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iregister_type1`](../../docs/core_catalog/bindings/document.lm2#L58668)

  H5Iregister_type1() allocates space for a new ID type and returns an identifier for it.

  **Result:** Returns the type identifier on success, negative on failure.

  **Call shape [`H5Iregister_type1`](../../docs/core_catalog/bindings/document.lm2#L58668):**

  ```lm2
  document\hdf5\hdf5\H5Iregister_type1(input_hash_size input_reserved input_free_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Ideprec.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ideprec.c&lang=en#line-85)

  Source: [H5Ipublic.h:682](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L682) · [H5Ipublic.h:717](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L717)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6b0394fd4bbfe67c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iregister_type2`](../../docs/core_catalog/bindings/document.lm2#L58735)

  H5Iregister_type2() allocates space for a new ID type and returns an identifier for it.

  **Result:** Returns the type identifier on success, negative on failure.

  Success:    Type ID of the new type
  Failure:    H5I_BADID

  -------------------------------------------------------------------------

  **Call shape [`H5Iregister_type2`](../../docs/core_catalog/bindings/document.lm2#L58735):**

  ```lm2
  document\hdf5\hdf5\H5Iregister_type2(input_reserved input_free_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5I.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-92)

  Source: [H5I.c:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5I.c#L75) · [H5Ipublic.h:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L388)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3ec462f95d846561).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iremove_verify`](../../docs/core_catalog/bindings/document.lm2#L46273)

  H5Iremove_verify() first ensures that `id` belongs to `type.` If so, it removes `id` from its type and returns the pointer to the memory it referred to. This pointer is the same pointer that was placed in storage by H5Iregister(). If id does not belong to type, then NULL is returned.

  **Result:** Returns a pointer to the memory referred to by `id` on success,
  NULL on failure.

  Success:    A pointer to the object that was removed, the
  same pointer which would have been found by
  calling H5I_object().
  Failure:    NULL

  -------------------------------------------------------------------------

  **Call shape [`H5Iremove_verify`](../../docs/core_catalog/bindings/document.lm2#L46273):**

  ```lm2
  document\hdf5\hdf5\H5Iremove_verify(input_id input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5I.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-373)

  Source: [H5I.c:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5I.c#L358) · [H5Ipublic.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L153)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ca7ab8b66dafe12c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Isearch`](../../docs/core_catalog/bindings/document.lm2#L43430)

  H5Isearch() searches through a given ID type to find an object that satisfies the criteria defined by `func.` If such an object is found, the pointer to the memory containing this object is returned. Otherwise, NULL is returned. To do this, `func` is called on every member of type `type.` The first member to satisfy func is returned.

  **Result:** Returns a pointer to the object which satisfies the search function
  on success, NULL on failure.

  Success:    The first object in the type for which FUNC
  returns non-zero. NULL if FUNC returned zero
  for every object in the type.

  Failure:    NULL

  -------------------------------------------------------------------------

  **Call shape [`H5Isearch`](../../docs/core_catalog/bindings/document.lm2#L43430):**

  ```lm2
  document\hdf5\hdf5\H5Isearch(input_type input_func input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5I.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-668)

  Source: [H5I.c:647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5I.c#L647) · [H5Ipublic.h:532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L532)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8fb0d860a29b4870).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Itype_exists`](../../docs/core_catalog/bindings/document.lm2#L40250)

  H5Itype_exists() determines whether the given identifier type, type, is registered with the library.

  **Result:** \htri_t

  true/false/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Itype_exists`](../../docs/core_catalog/bindings/document.lm2#L40250):**

  ```lm2
  document\hdf5\hdf5\H5Itype_exists(input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5I.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=en#line-116)

  Source: [H5I.c:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5I.c#L105) · [H5Ipublic.h:631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L631)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1dde3716b7c51fa0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mclose`](../../docs/core_catalog/bindings/document.lm2#L42352)

  ------------------------------------------------------------------------- Function: H5Mclose

  **Result:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Mclose`](../../docs/core_catalog/bindings/document.lm2#L42352):**

  ```lm2
  document\hdf5\hdf5\H5Mclose(input_map_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5M.c:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-638)

  Source: [H5M.c:626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5M.c#L626) · [H5Mpublic.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L320)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_855d548ac0f15e7f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mclose_async`](../../docs/core_catalog/bindings/document.lm2#L44926)

  ------------------------------------------------------------------------- Function: H5Mclose_async

  **Result:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Mclose_async`](../../docs/core_catalog/bindings/document.lm2#L44926):**

  ```lm2
  document\hdf5\hdf5\H5Mclose_async(input_app_file input_app_func input_app_line input_map_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5M.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-668)

  Source: [H5M.c:658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5M.c#L658) · [H5Mpublic.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L344)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fbcaf8205cfc8ce1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mcreate`](../../docs/core_catalog/bindings/document.lm2#L49705)

  H5Mcreate() creates a new map object for storing key-value pairs. The in-file datatype for keys is defined by `key_type_id` and the in-file datatype for values is defined by `val_type_id.` \p loc_id specifies the location to create the map object and \p name specifies the name of the link to the map object relative to loc_id.

  **Result:** \hid_t{map object}

  Success:    The object ID of the new map.

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Mcreate`](../../docs/core_catalog/bindings/document.lm2#L49705):**

  ```lm2
  document\hdf5\hdf5\H5Mcreate(input_loc_id input_name input_key_type_id input_val_type_id input_lcpl_id input_mcpl_id input_mapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5M.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-337)

  Source: [H5M.c:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5M.c#L319) · [H5Mpublic.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L219)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e85e8a13080b96c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mcreate_anon`](../../docs/core_catalog/bindings/document.lm2#L42245)

  ------------------------------------------------------------------------- Function: H5Mcreate_anon

  **Result:** Success:    The object ID of the new map. The map should
  be linked into the group hierarchy before being closed or
  it will be deleted. The dataset should be
  closed when the caller is no longer interested
  in it.

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Mcreate_anon`](../../docs/core_catalog/bindings/document.lm2#L42245):**

  ```lm2
  document\hdf5\hdf5\H5Mcreate_anon(input_loc_id input_key_type_id input_val_type_id input_mcpl_id input_mapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5M.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-424)

  Source: [H5M.c:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5M.c#L400) · [H5Mpublic.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L259)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_cae17ff9b5b7b2cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mcreate_async`](../../docs/core_catalog/bindings/document.lm2#L44197)

  ------------------------------------------------------------------------- Function: H5Mcreate_async

  **Result:** Success:    The object ID of the new map.

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Mcreate_async`](../../docs/core_catalog/bindings/document.lm2#L44197):**

  ```lm2
  document\hdf5\hdf5\H5Mcreate_async(input_app_file input_app_func input_app_line input_loc_id input_name input_key_type_id input_val_type_id input_lcpl_id input_mcpl_id input_mapl_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5M.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-365)

  Source: [H5M.c:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5M.c#L353) · [H5Mpublic.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L251)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f47253dbcf873d06).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mdelete`](../../docs/core_catalog/bindings/document.lm2#L51099)

  H5Mdelete() deletes a key-value pair from the map object specified by `map_id.` `key_mem_type_id` specifies the datatype for the provided key buffer key, and if different from that used to create the map object, the key will be internally converted to the datatype for the map object.

  **Result:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Mdelete`](../../docs/core_catalog/bindings/document.lm2#L51099):**

  ```lm2
  document\hdf5\hdf5\H5Mdelete(input_map_id input_key_mem_type_id input_key input_dxpl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5M.c:1449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-1449)

  Source: [H5M.c:1433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5M.c#L1433) · [H5Mpublic.h:642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L642)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_34a5f6a08806834f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mexists`](../../docs/core_catalog/bindings/document.lm2#L51168)

  H5Mexists() checks if the provided key is stored in the map object specified by `map_id.` If `key_mem_type_id` is different from that used to create the map object the key will be internally converted to the datatype for the map object for the query.

  **Result:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Mexists`](../../docs/core_catalog/bindings/document.lm2#L51168):**

  ```lm2
  document\hdf5\hdf5\H5Mexists(input_map_id input_key_mem_type_id input_key input_exists input_dxpl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5M.c:1222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-1222)

  Source: [H5M.c:1208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5M.c#L1208) · [H5Mpublic.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L527)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0cad4ab4d91134f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mget`](../../docs/core_catalog/bindings/document.lm2#L51146)

  H5Mget() retrieves from a map object specified by `map_id`, the value associated with the provided key `key.` `key_mem_type_id` and `val_mem_type_id` specify the datatypes for the provided key and value buffers. If if the datatype specified by \p key_mem_type_id is different from that used to create the map object the key will be internally converted to the datatype for the map object for the query, and if the datatype specified by \p val_mem_type_id is different from that used to create the map object the returned value will be converted to have a datatype as specified by `val_mem_type_id` before the function returns.

  **Result:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Mget`](../../docs/core_catalog/bindings/document.lm2#L51146):**

  ```lm2
  document\hdf5\hdf5\H5Mget(input_map_id input_key_mem_type_id input_key input_val_mem_type_id input_value input_dxpl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5M.c:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-1150)

  Source: [H5M.c:1130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5M.c#L1130) · [H5Mpublic.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L481)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a0a80e63b26075ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mget_access_plist`](../../docs/core_catalog/bindings/document.lm2#L42317)

  ------------------------------------------------------------------------- Function: H5Mget_access_plist

  **Result:** Success:    ID for a copy of the map access
  property list.  The template should be
  released by calling H5Pclose().

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Mget_access_plist`](../../docs/core_catalog/bindings/document.lm2#L42317):**

  ```lm2
  document\hdf5\hdf5\H5Mget_access_plist(input_map_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5M.c:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-867)

  Source: [H5M.c:850](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5M.c#L850) · [H5Mpublic.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L403)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c41499fa764b41b0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mget_async`](../../docs/core_catalog/bindings/document.lm2#L45047)

  ------------------------------------------------------------------------- Function: H5Mget_async

  **Result:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Mget_async`](../../docs/core_catalog/bindings/document.lm2#L45047):**

  ```lm2
  document\hdf5\hdf5\H5Mget_async(input_app_file input_app_func input_app_line input_map_id input_key_mem_type_id input_key input_val_mem_type_id input_value input_dxpl_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5M.c:1176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-1176)

  Source: [H5M.c:1166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5M.c#L1166) · [H5Mpublic.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L519)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7a86bb8675709502).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mget_count`](../../docs/core_catalog/bindings/document.lm2#L54058)

  H5Mget_count() retrieves the number of key-value pairs stored in a map specified by map_id.

  **Result:** \herr_t

  **Call shape [`H5Mget_count`](../../docs/core_catalog/bindings/document.lm2#L54058):**

  ```lm2
  document\hdf5\hdf5\H5Mget_count(input_map_id input_count input_dxpl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5M.c:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-910)

  Source: [H5Mpublic.h:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L419) · [H5Mpublic.h:435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L435)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_53553a851c4a1597).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L42325)

  ------------------------------------------------------------------------- Function: H5Mget_create_plist

  **Result:** Success:    ID for a copy of the map creation
  property list.  The template should be
  released by calling H5P_close().

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Mget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L42325):**

  ```lm2
  document\hdf5\hdf5\H5Mget_create_plist(input_map_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5M.c:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-820)

  Source: [H5M.c:806](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5M.c#L806) · [H5Mpublic.h:384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L384)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c4b7f684259ca313).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mget_key_type`](../../docs/core_catalog/bindings/document.lm2#L42333)

  ------------------------------------------------------------------------- Function: H5Mget_key_type

  **Result:** Success:    ID for a copy of the datatype. The data
  type should be released by calling
  H5Tclose().

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Mget_key_type`](../../docs/core_catalog/bindings/document.lm2#L42333):**

  ```lm2
  document\hdf5\hdf5\H5Mget_key_type(input_map_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5M.c:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-732)

  Source: [H5M.c:718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5M.c#L718) · [H5Mpublic.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L350)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b8ad36a230cabf7e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mget_val_type`](../../docs/core_catalog/bindings/document.lm2#L42341)

  ------------------------------------------------------------------------- Function: H5Mget_val_type

  **Result:** Success:    ID for a copy of the datatype. The data
  type should be released by calling
  H5Tclose().

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Mget_val_type`](../../docs/core_catalog/bindings/document.lm2#L42341):**

  ```lm2
  document\hdf5\hdf5\H5Mget_val_type(input_map_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5M.c:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-776)

  Source: [H5M.c:762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5M.c#L762) · [H5Mpublic.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L367)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6c3733dc90c1fb4e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Miterate`](../../docs/core_catalog/bindings/document.lm2#L54084)

  H5Miterate() iterates over all key-value pairs stored in the map object specified by `map_id`, making the callback specified by \p op for each. The `idx` parameter is an in/out parameter that may be used to restart a previously interrupted iteration. At the start of iteration `idx` should be set to 0, and to restart iteration at the same location on a subsequent call to H5Miterate(), `idx` should be the same value as returned by the previous call. Iterate callback is defined as: this H5M_iterate_t_snip The `key` parameter is the buffer for the key for this iteration, converted to the datatype specified by `key_mem_type_id.` The \p op_data parameter is a simple pass through of the value passed to H5Miterate(), which can be used to store application-defined data for iteration. A negative return value from this function will cause H5Miterate() to issue an error, while a positive return value will cause H5Miterate() to stop iterating and return this value without issuing an error. A return value of zero allows iteration to continue.

  **Result:** \herr_t

  Last value returned by op

  -------------------------------------------------------------------------

  **Call shape [`H5Miterate`](../../docs/core_catalog/bindings/document.lm2#L54084):**

  ```lm2
  document\hdf5\hdf5\H5Miterate(input_map_id input_idx input_key_mem_type_id input_op input_op_data input_dxpl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5M.c:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-1296)

  Source: [H5M.c:1264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5M.c#L1264) · [H5Mpublic.h:552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L552)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_19e0caa2fdd17d7a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Miterate_by_name`](../../docs/core_catalog/bindings/document.lm2#L50396)

  H5Miterate_by_name() iterates over all key-value pairs stored in the map object specified by `map_id`, making the callback specified by op for each. The `idx` parameter is an in/out parameter that may be used to restart a previously interrupted iteration. At the start of iteration `idx` should be set to 0, and to restart iteration at the same location on a subsequent call to H5Miterate(), `idx` should be the same value as returned by the previous call. Iterate callback is defined as: this H5M_iterate_t_snip The`key` parameter is the buffer for the key for this iteration, converted to the datatype specified by `key_mem_type_id.` The \p op_data parameter is a simple pass through of the value passed to H5Miterate(), which can be used to store application-defined data for iteration. A negative return value from this function will cause H5Miterate() to issue an error, while a positive return value will cause H5Miterate() to stop iterating and return this value without issuing an error. A return value of zero allows iteration to continue.

  **Result:** \herr_t

  Last value returned by op

  -------------------------------------------------------------------------

  **Call shape [`H5Miterate_by_name`](../../docs/core_catalog/bindings/document.lm2#L50396):**

  ```lm2
  document\hdf5\hdf5\H5Miterate_by_name(input_loc_id input_map_name input_idx input_key_mem_type_id input_op input_op_data input_dxpl_id input_lapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5M.c:1377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-1377)

  Source: [H5M.c:1345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5M.c#L1345) · [H5Mpublic.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L596)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8e6fbb7576d85d28).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mopen`](../../docs/core_catalog/bindings/document.lm2#L49355)

  H5Mopen() finds a map object specified by `name` under the location specified by `loc_id.` The map object should be close with H5Mclose() when the application is not longer interested in accessing it.

  **Result:** \hid_t{map object}

  Success:    Object ID of the map

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Mopen`](../../docs/core_catalog/bindings/document.lm2#L49355):**

  ```lm2
  document\hdf5\hdf5\H5Mopen(input_loc_id input_name input_mapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5M.c:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-567)

  Source: [H5M.c:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5M.c#L551) · [H5Mpublic.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L289)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_44cf859111e0dadb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mopen_async`](../../docs/core_catalog/bindings/document.lm2#L44548)

  ------------------------------------------------------------------------ Function: H5Mopen_async

  **Result:** Success:    Object ID of the map

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Mopen_async`](../../docs/core_catalog/bindings/document.lm2#L44548):**

  ```lm2
  document\hdf5\hdf5\H5Mopen_async(input_app_file input_app_func input_app_line input_loc_id input_name input_mapl_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5M.c:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-593)

  Source: [H5M.c:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5M.c#L581) · [H5Mpublic.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L314)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1d94b7d0994b8f85).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mput`](../../docs/core_catalog/bindings/document.lm2#L51122)

  H5Mput() adds a key-value pair to a map object specified by \p map_id, or updates the value for the specified key if one was set previously.

  **Result:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Mput`](../../docs/core_catalog/bindings/document.lm2#L51122):**

  ```lm2
  document\hdf5\hdf5\H5Mput(input_map_id input_key_mem_type_id input_key input_val_mem_type_id input_value input_dxpl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5M.c:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-1018)

  Source: [H5M.c:1001](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5M.c#L1001) · [H5Mpublic.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L437)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fec1989f7fababb0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mput_async`](../../docs/core_catalog/bindings/document.lm2#L45080)

  ------------------------------------------------------------------------- Function: H5Mput_async

  **Result:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Mput_async`](../../docs/core_catalog/bindings/document.lm2#L45080):**

  ```lm2
  document\hdf5\hdf5\H5Mput_async(input_app_file input_app_func input_app_line input_map_id input_key_mem_type_id input_key input_val_mem_type_id input_value input_dxpl_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5M.c:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=en#line-1044)

  Source: [H5M.c:1034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5M.c#L1034) · [H5Mpublic.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L473)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ced5f8e9346d6f36).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5check_version`](../../docs/core_catalog/bindings/document.lm2#L59191)

  H5check_version() verifies that the version of the HDF5 library with which an application was compiled, as indicated by the passed parameters, matches the version of the HDF5 library against which the application is currently linked.

  **Result:** \herr_t

  **Call shape [`H5check_version`](../../docs/core_catalog/bindings/document.lm2#L59191):**

  ```lm2
  document\hdf5\hdf5\H5check_version(input_majnum input_minnum input_relnum)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5.c:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=en#line-1034)

  Source: [H5public.h:717](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L717) · [H5public.h:766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L766)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ba203ec55e9a0205).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5close`](../../docs/core_catalog/bindings/document.lm2#L58798)

  ------------------------------------------------------------------------- Function: H5close

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5close`](../../docs/core_catalog/bindings/document.lm2#L58798):**

  ```lm2
  document\hdf5\hdf5\H5close()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [H5.c:1120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=en#line-1120)

  Source: [H5.c:1110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5.c#L1110) · [H5public.h:567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L567)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1a0efdbe661f255a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5is_library_terminating`](../../docs/core_catalog/bindings/document.lm2#L59036)

  H5is_library_terminating() queries whether the HDF5 library is in the process of shutting down. The `is_terminating` flag will only be set to true after shutdown starts, it will be false before the library has been initialized, while the library is initialized, and after it has been closed. The value of `is_terminating` is undefined if this routine fails.

  **Result:** \herr_t

  **Call shape [`H5is_library_terminating`](../../docs/core_catalog/bindings/document.lm2#L59036):**

  ```lm2
  document\hdf5\hdf5\H5is_library_terminating(input_is_terminating)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5.c:1291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=en#line-1291)

  Source: [H5public.h:767](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L767) · [H5public.h:782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L782)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ef104d1a9c9e53c9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5is_library_threadsafe`](../../docs/core_catalog/bindings/document.lm2#L59049)

  The HDF5 library, although not internally multi-threaded, can be built with a thread-safety feature enabled that protects internal data structures with a mutex. In certain circumstances, it may be useful to determine, at run-time, whether the linked HDF5 library was built with the thread-safety feature enabled.

  **Result:** \herr_t

  **Call shape [`H5is_library_threadsafe`](../../docs/core_catalog/bindings/document.lm2#L59049):**

  ```lm2
  document\hdf5\hdf5\H5is_library_threadsafe(input_is_ts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5.c:1257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=en#line-1257)

  Source: [H5public.h:783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L783) · [H5public.h:801](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L801)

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

- [`document\hdf5\H5EScancel`](../../docs/core_catalog/bindings/document.lm2#L54674)

  H5EScancel() attempts to cancel operations in an event set specified by `es_id.` H5ES_NONE is a valid value for `es_id`, but functions as a no-op.

  **Result:** \herr_t

  **Call shape [`H5EScancel`](../../docs/core_catalog/bindings/document.lm2#L54674):**

  ```lm2
  document\hdf5\hdf5\H5EScancel(input_es_id input_num_not_canceled input_err_occurred)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5ES.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=en#line-327)

  Source: [H5ESpublic.h:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ESpublic.h#L200) · [H5ESpublic.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ESpublic.h#L216)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a3032c8bb3383add).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESclose`](../../docs/core_catalog/bindings/document.lm2#L41915)

  ------------------------------------------------------------------------- Function: H5ESclose

  **Result:** SUCCEED / FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5ESclose`](../../docs/core_catalog/bindings/document.lm2#L41915):**

  ```lm2
  document\hdf5\hdf5\H5ESclose(input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5ES.c:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=en#line-609)

  Source: [H5ES.c:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ES.c#L595) · [H5ESpublic.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ESpublic.h#L372)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9d6e92d439a6495b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5EScreate`](../../docs/core_catalog/bindings/document.lm2#L58833)

  ------------------------------------------------------------------------- Function: H5EScreate

  **Result:** Success:    An ID for the event set
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5EScreate`](../../docs/core_catalog/bindings/document.lm2#L58833):**

  ```lm2
  document\hdf5\hdf5\H5EScreate()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [H5ES.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=en#line-80)

  Source: [H5ES.c:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ES.c#L69) · [H5ESpublic.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ESpublic.h#L152)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1e7658a2dadf8254).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESfree_err_info`](../../docs/core_catalog/bindings/document.lm2#L58579)

  ------------------------------------------------------------------------- Function: H5ESfree_err_info

  **Result:** \herr_t

  SUCCEED / FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5ESfree_err_info`](../../docs/core_catalog/bindings/document.lm2#L58579):**

  ```lm2
  document\hdf5\hdf5\H5ESfree_err_info(input_num_err_info input_err_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5ES.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=en#line-486)

  Source: [H5ES.c:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ES.c#L476) · [H5ESpublic.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ESpublic.h#L318)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ff1e6d93ff6246ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESget_count`](../../docs/core_catalog/bindings/document.lm2#L54579)

  H5ESget_count() retrieves number of events in an event set specified by `es_id.`

  **Result:** \herr_t

  **Call shape [`H5ESget_count`](../../docs/core_catalog/bindings/document.lm2#L54579):**

  ```lm2
  document\hdf5\hdf5\H5ESget_count(input_es_id input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5ES.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=en#line-148)

  Source: [H5ESpublic.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ESpublic.h#L218) · [H5ESpublic.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ESpublic.h#L233)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5b4596ea4272cecb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESget_err_count`](../../docs/core_catalog/bindings/document.lm2#L54592)

  H5ESget_err_count() retrieves the number of failed operations in an event set specified by `es_id.`

  **Result:** \herr_t

  **Call shape [`H5ESget_err_count`](../../docs/core_catalog/bindings/document.lm2#L54592):**

  ```lm2
  document\hdf5\hdf5\H5ESget_err_count(input_es_id input_num_errs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5ES.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=en#line-404)

  Source: [H5ESpublic.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ESpublic.h#L274) · [H5ESpublic.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ESpublic.h#L292)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e51a68d38c2d3cc1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESget_err_info`](../../docs/core_catalog/bindings/document.lm2#L55498)

  H5ESget_err_info() retrieves information about failed operations in an event set specified by `es_id.` The strings retrieved for each error info must be released by calling H5free_memory().

  **Result:** \herr_t

  **Call shape [`H5ESget_err_info`](../../docs/core_catalog/bindings/document.lm2#L55498):**

  ```lm2
  document\hdf5\hdf5\H5ESget_err_info(input_es_id input_num_err_info input_err_info input_err_cleared)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5ES.c:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=en#line-446)

  Source: [H5ESpublic.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ESpublic.h#L294) · [H5ESpublic.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ESpublic.h#L316)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1fb746707012d8a4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESget_err_status`](../../docs/core_catalog/bindings/document.lm2#L54206)

  H5ESget_err_status() checks if event set specified by es_id has failed operations.

  **Result:** \herr_t

  **Call shape [`H5ESget_err_status`](../../docs/core_catalog/bindings/document.lm2#L54206):**

  ```lm2
  document\hdf5\hdf5\H5ESget_err_status(input_es_id input_err_occurred)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5ES.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=en#line-366)

  Source: [H5ESpublic.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ESpublic.h#L256) · [H5ESpublic.h:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ESpublic.h#L272)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_875fbddd740ad7aa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESget_op_counter`](../../docs/core_catalog/bindings/document.lm2#L55128)

  H5ESget_op_counter() retrieves the current accumulative count of event set operations since the event set creation of `es_id.`

  **Result:** \herr_t

  **Call shape [`H5ESget_op_counter`](../../docs/core_catalog/bindings/document.lm2#L55128):**

  ```lm2
  document\hdf5\hdf5\H5ESget_op_counter(input_es_id input_counter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5ES.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=en#line-188)

  Source: [H5ESpublic.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ESpublic.h#L235) · [H5ESpublic.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ESpublic.h#L254)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a99c63ee7780723d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESget_requests`](../../docs/core_catalog/bindings/document.lm2#L47153)

  **Call shape [`H5ESget_requests`](../../docs/core_catalog/bindings/document.lm2#L47153):**

  ```lm2
  document\hdf5\hdf5\H5ESget_requests(input_es_id input_order input_connector_ids input_requests input_array_len input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5ES.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=en#line-235)

  Source: [H5ESdevelop.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ESdevelop.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f8d6135dab601960).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESinsert_request`](../../docs/core_catalog/bindings/document.lm2#L51358)

  ------------------------------------------------------------------------- Function: H5ESinsert_request

  **Result:** SUCCEED / FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5ESinsert_request`](../../docs/core_catalog/bindings/document.lm2#L51358):**

  ```lm2
  document\hdf5\hdf5\H5ESinsert_request(input_es_id input_connector_id input_request)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5ES.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=en#line-112)

  Source: [H5ES.c:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ES.c#L99) · [H5ESdevelop.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ESdevelop.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8cc2793685d387c8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESregister_complete_func`](../../docs/core_catalog/bindings/document.lm2#L45917)

  Only one complete callback can be registered for each event set. Registering a new callback will replace the existing one. H5ES_NONE is a valid value for 'es_id', but functions as a no-op

  **Result:** \herr_t

  SUCCEED / FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5ESregister_complete_func`](../../docs/core_catalog/bindings/document.lm2#L45917):**

  ```lm2
  document\hdf5\hdf5\H5ESregister_complete_func(input_es_id input_func input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5ES.c:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=en#line-570)

  Source: [H5ES.c:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ES.c#L554) · [H5ESpublic.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ESpublic.h#L352)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_09b5a8363d28c129).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESregister_insert_func`](../../docs/core_catalog/bindings/document.lm2#L45934)

  Only one insert callback can be registered for each event set. Registering a new callback will replace the existing one. H5ES_NONE is a valid value for 'es_id', but functions as a no-op

  **Result:** \herr_t

  SUCCEED / FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5ESregister_insert_func`](../../docs/core_catalog/bindings/document.lm2#L45934):**

  ```lm2
  document\hdf5\hdf5\H5ESregister_insert_func(input_es_id input_func input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5ES.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=en#line-529)

  Source: [H5ES.c:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ES.c#L513) · [H5ESpublic.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ESpublic.h#L332)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6e2fbe47efb49f4f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESwait`](../../docs/core_catalog/bindings/document.lm2#L56248)

  H5ESwait() waits for operations in an event set `es_id` to wait with `timeout.`

  **Result:** \herr_t

  **Call shape [`H5ESwait`](../../docs/core_catalog/bindings/document.lm2#L56248):**

  ```lm2
  document\hdf5\hdf5\H5ESwait(input_es_id input_timeout input_num_in_progress input_err_occurred)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5ES.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=en#line-288)

  Source: [H5ESpublic.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ESpublic.h#L167) · [H5ESpublic.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ESpublic.h#L198)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_96c7133f8f137bfc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eappend_stack`](../../docs/core_catalog/bindings/document.lm2#L51326)

  -------------------------------------------------------------------------- H5Eappend_stack() appends the messages from error stack src_stack_id to the error stack `dst_stack_id.` If `close_source_stack` is `true`, the source error stack will be closed.

  **Result:** \herr_t

  Non-negative value on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Eappend_stack`](../../docs/core_catalog/bindings/document.lm2#L51326):**

  ```lm2
  document\hdf5\hdf5\H5Eappend_stack(input_dst_stack_id input_src_stack_id input_close_source_stack)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5E.c:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-895)

  Source: [H5E.c:884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5E.c#L884) · [H5Epublic.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_dc4ae73947c38550).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eauto_is_v2`](../../docs/core_catalog/bindings/document.lm2#L54877)

  -------------------------------------------------------------------------- H5Eauto_is_v2() determines whether the error auto reporting function for an error stack conforms to the #H5E_auto2_t `typedef` or the #H5E_auto1_t `typedef.`

  **Result:** \herr_t

  Non-negative value on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Eauto_is_v2`](../../docs/core_catalog/bindings/document.lm2#L54877):**

  ```lm2
  document\hdf5\hdf5\H5Eauto_is_v2(input_err_stack input_is_stack)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5E.c:852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-852)

  Source: [H5E.c:839](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5E.c#L839) · [H5Epublic.h:665](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L665)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2d2e1f370f0af7f5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eclear1`](../../docs/core_catalog/bindings/document.lm2#L58790)

  ------------------------------------------------------------------------- Function: H5Eclear1

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Eclear1`](../../docs/core_catalog/bindings/document.lm2#L58790):**

  ```lm2
  document\hdf5\hdf5\H5Eclear1()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [H5Edeprec.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=en#line-252)

  Source: [H5Edeprec.c:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Edeprec.c#L241) · [H5Epublic.h:807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L807)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c618efaa642ded3d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eclear2`](../../docs/core_catalog/bindings/document.lm2#L41892)

  -------------------------------------------------------------------------- err_stack is set to #H5E_DEFAULT, the error stack for the current thread.

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Eclear2`](../../docs/core_catalog/bindings/document.lm2#L41892):**

  ```lm2
  document\hdf5\hdf5\H5Eclear2(input_err_stack)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5E.c:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-625)

  Source: [H5E.c:615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5E.c#L615) · [H5Epublic.h:642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L642)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9244d063926f5c72).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eclose_msg`](../../docs/core_catalog/bindings/document.lm2#L41867)

  -------------------------------------------------------------------------- H5Eclose_msg() closes an error message identifier, which can be either a major or minor message.

  **Result:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Eclose_msg`](../../docs/core_catalog/bindings/document.lm2#L41867):**

  ```lm2
  document\hdf5\hdf5\H5Eclose_msg(input_err_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5E.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-200)

  Source: [H5E.c:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5E.c#L190) · [H5Epublic.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L233)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ac3260f9a4058eb7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eclose_stack`](../../docs/core_catalog/bindings/document.lm2#L42897)

  ------------------------------------------------------------------------- Function: H5Eclose_stack

  **Result:** Non-negative value on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Eclose_stack`](../../docs/core_catalog/bindings/document.lm2#L42897):**

  ```lm2
  document\hdf5\hdf5\H5Eclose_stack(input_stack_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5E.c:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-402)

  Source: [H5E.c:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5E.c#L392) · [H5Epublic.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L398)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_27bc49926deab216).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ecreate_msg`](../../docs/core_catalog/bindings/document.lm2#L45993)

  -------------------------------------------------------------------------- H5Ecreate_msg() adds an error message to an error class defined by client library or application program. The error message can be either major or minor as indicated by the parameter `msg_type.`

  **Result:** An error ID (success), H5I_INVALID_HID (failure)

  Success:    An error ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Ecreate_msg`](../../docs/core_catalog/bindings/document.lm2#L45993):**

  ```lm2
  document\hdf5\hdf5\H5Ecreate_msg(input_cls input_msg_type input_msg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5E.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-229)

  Source: [H5E.c:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5E.c#L218) · [H5Epublic.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L248)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_edb7a5d3b687e64f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ecreate_stack`](../../docs/core_catalog/bindings/document.lm2#L58841)

  ------------------------------------------------------------------------- Function: H5Ecreate_stack

  **Result:** Success:    An error stack ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Ecreate_stack`](../../docs/core_catalog/bindings/document.lm2#L58841):**

  ```lm2
  document\hdf5\hdf5\H5Ecreate_stack()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [H5E.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-300)

  Source: [H5E.c:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5E.c#L289) · [H5Epublic.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L283)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1908d68f9f877362).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eget_auto1`](../../docs/core_catalog/bindings/document.lm2#L56717)

  -------------------------------------------------------------------------- H5Eget_auto1() returns the current settings for the automatic error stack traversal function, `func`, and its data, client_data. Either or both arguments may be `NULL`, in which case the value is not returned.

  **Result:** \herr_t

  **Call shape [`H5Eget_auto1`](../../docs/core_catalog/bindings/document.lm2#L56717):**

  ```lm2
  document\hdf5\hdf5\H5Eget_auto1(input_func input_client_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Edeprec.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=en#line-349)

  Source: [H5Epublic.h:808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L808) · [H5Epublic.h:853](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L853)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bd68fd34e273e400).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eget_auto2`](../../docs/core_catalog/bindings/document.lm2#L52618)

  -------------------------------------------------------------------------- H5Eget_auto2() returns the settings for the automatic error stack traversal function, `func`, and its data, `client_data`, that are associated with the error stack specified by `estack_id.`

  **Result:** \herr_t

  **Call shape [`H5Eget_auto2`](../../docs/core_catalog/bindings/document.lm2#L52618):**

  ```lm2
  document\hdf5\hdf5\H5Eget_auto2(input_estack_id input_func input_client_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5E.c:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-736)

  Source: [H5Epublic.h:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L563) · [H5Epublic.h:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L605)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2f76230a9ef96c97).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eget_class_name`](../../docs/core_catalog/bindings/document.lm2#L53411)

  -------------------------------------------------------------------------- H5Eget_class_name() retrieves the name of the error class specified by the class identifier. If a non-NULL pointer is passed in for \p name and `size` is greater than zero, the class name of `size` long is returned. The length of the error class name is also returned.

  **Result:** Returns non-negative value as on success; otherwise returns negative value.

  **Call shape [`H5Eget_class_name`](../../docs/core_catalog/bindings/document.lm2#L53411):**

  ```lm2
  document\hdf5\hdf5\H5Eget_class_name(input_class_id input_name input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5E.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-171)

  Source: [H5Epublic.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L399) · [H5Epublic.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L423)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0f44f9a314fd5975).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eget_current_stack`](../../docs/core_catalog/bindings/document.lm2#L58849)

  ------------------------------------------------------------------------- Function: H5Eget_current_stack

  **Result:** Success:    An error stack ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Eget_current_stack`](../../docs/core_catalog/bindings/document.lm2#L58849):**

  ```lm2
  document\hdf5\hdf5\H5Eget_current_stack()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [H5E.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-334)

  Source: [H5E.c:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5E.c#L322) · [H5Epublic.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L297)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6716eecc04e1b88c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eget_major`](../../docs/core_catalog/bindings/document.lm2#L39728)

  -------------------------------------------------------------------------- H5Eget_major() returns a constant character string that describes the error, given a major error number.

  **Result:** Pointer to the message (success), or NULL (failure)

  Success:    Pointer to the message
  Failure:    NULL

  -------------------------------------------------------------------------

  **Call shape [`H5Eget_major`](../../docs/core_catalog/bindings/document.lm2#L39728):**

  ```lm2
  document\hdf5\hdf5\H5Eget_major(input_maj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Edeprec.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=en#line-80)

  Source: [H5Edeprec.c:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Edeprec.c#L69) · [H5Epublic.h:978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L978)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e5e11135b937aeff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eget_minor`](../../docs/core_catalog/bindings/document.lm2#L39752)

  -------------------------------------------------------------------------- H5Eget_minor() returns a constant character string that describes the error, given a minor error number.

  **Result:** Pointer to the message (success), or NULL (failure)

  Success:    Pointer to the message
  Failure:    NULL

  -------------------------------------------------------------------------

  **Call shape [`H5Eget_minor`](../../docs/core_catalog/bindings/document.lm2#L39752):**

  ```lm2
  document\hdf5\hdf5\H5Eget_minor(input_min)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Edeprec.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=en#line-128)

  Source: [H5Edeprec.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Edeprec.c#L117) · [H5Epublic.h:1001](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L1001)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9a01afafcca0d95c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eget_msg`](../../docs/core_catalog/bindings/document.lm2#L52639)

  -------------------------------------------------------------------------- H5Eget_msg() retrieves the error message including its length and type. The error message is specified by `msg_id.` The user is responsible for passing in sufficient buffer space for the message. If `msg` is not NULL and `size` is greater than zero, the error message of `size` long is returned. The length of the message is also returned. If NULL is passed in as `msg`, only the length and type of the message is returned. If the return value is zero, it means there is no message.

  **Result:** Returns the size of the error message in bytes on success; otherwise
  returns a negative value.

  **Call shape [`H5Eget_msg`](../../docs/core_catalog/bindings/document.lm2#L52639):**

  ```lm2
  document\hdf5\hdf5\H5Eget_msg(input_msg_id input_type input_msg input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5E.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-270)

  Source: [H5Epublic.h:687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L687) · [H5Epublic.h:712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L712)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a6f38fa86ab5bb80).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eget_num`](../../docs/core_catalog/bindings/document.lm2#L41904)

  ------------------------------------------------------------------------- Function: H5Eget_num

  **Result:** Success:    The number of errors
  Failure:    -1

  -------------------------------------------------------------------------

  **Call shape [`H5Eget_num`](../../docs/core_catalog/bindings/document.lm2#L41904):**

  ```lm2
  document\hdf5\hdf5\H5Eget_num(input_error_stack_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5E.c:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-436)

  Source: [H5E.c:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5E.c#L425) · [H5Epublic.h:729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L729)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0c78f8eda4e94572).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eis_paused`](../../docs/core_catalog/bindings/document.lm2#L54385)

  -------------------------------------------------------------------------- H5Eis_paused() can be used within HDF5 VOL connectors and other dynamically loaded components to check if the HDF5 library, or other component has paused pushing error on the default error stack or an application stack.

  **Result:** \herr_t

  Non-negative value on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Eis_paused`](../../docs/core_catalog/bindings/document.lm2#L54385):**

  ```lm2
  document\hdf5\hdf5\H5Eis_paused(input_stack_id input_is_paused)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5E.c:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-934)

  Source: [H5E.c:924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5E.c#L924) · [H5Epublic.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L318)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_57092c7540f55d44).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Epause_stack`](../../docs/core_catalog/bindings/document.lm2#L42905)

  ------------------------------------------------------------------------- Function: H5Epause_stack

  **Result:** Non-negative value on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Epause_stack`](../../docs/core_catalog/bindings/document.lm2#L42905):**

  ```lm2
  document\hdf5\hdf5\H5Epause_stack(input_stack_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5E.c:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-977)

  Source: [H5E.c:967](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5E.c#L967) · [H5Epublic.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L364)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_dede052fca256741).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Epop`](../../docs/core_catalog/bindings/document.lm2#L55355)

  -------------------------------------------------------------------------- H5Epop() deletes the number of error records specified in `count` from the top of the error stack specified by `err_stack` (including major, minor messages and description). The number of error messages to be deleted is specified by `count.`

  **Result:** \herr_t

  Non-negative value on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Epop`](../../docs/core_catalog/bindings/document.lm2#L55355):**

  ```lm2
  document\hdf5\hdf5\H5Epop(input_err_stack input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5E.c:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-476)

  Source: [H5E.c:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5E.c#L466) · [H5Epublic.h:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L477)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5ace43a7cd5f79a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eprint1`](../../docs/core_catalog/bindings/document.lm2#L58911)

  -------------------------------------------------------------------------- H5Eprint1() prints the error stack for the current thread on the specified stream, `stream.` Even if the error stack is empty, a one-line message of the following form will be printed: H5Eprint1() is a convenience function for H5Ewalk1() with a function that prints error messages. Users are encouraged to write their own more specific error handlers.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Upstream example:**

  ```unparsed
           HDF5-DIAG: Error detected in thread 0.
  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`H5Eprint1`](../../docs/core_catalog/bindings/document.lm2#L58911):**

  ```lm2
  document\hdf5\hdf5\H5Eprint1(input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Edeprec.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=en#line-281)

  Source: [H5Edeprec.c:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Edeprec.c#L267) · [H5Epublic.h:884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L884)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_85542c68bf735099).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eprint2`](../../docs/core_catalog/bindings/document.lm2#L52380)

  -------------------------------------------------------------------------- H5Eprint2() prints the error stack specified by `err_stack` on the specified stream, `stream.` Even if the error stack is empty, a one-line message of the following form will be printed:

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Upstream example:**

  ```unparsed
           HDF5-DIAG: Error detected in HDF5 library version: 1.5.62 thread 0.
  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`H5Eprint2`](../../docs/core_catalog/bindings/document.lm2#L52380):**

  ```lm2
  document\hdf5\hdf5\H5Eprint2(input_err_stack input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5E.c:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-665)

  Source: [H5E.c:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5E.c#L652) · [H5Epublic.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L496)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_991c456400fb431b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Epush1`](../../docs/core_catalog/bindings/document.lm2#L43710)

  -------------------------------------------------------------------------- H5Epush1() pushes a new error record onto the error stack for the current thread.\n The error has major and minor numbers `maj_num` and `min_num`, the function `func` where the error was detected, the name of the file `file` where the error was detected, the line `line` within that file, and an error description string `str.`\n The function name, filename, and error description strings must be statically allocated.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Epush1`](../../docs/core_catalog/bindings/document.lm2#L43710):**

  ```lm2
  document\hdf5\hdf5\H5Epush1(input_file input_func input_line input_maj input_min input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Edeprec.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=en#line-183)

  Source: [H5Edeprec.c:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Edeprec.c#L165) · [H5Epublic.h:854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L854)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1a82c77303b218e4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Epush2`](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3b513c4d16c9b10b)

  -------------------------------------------------------------------------- H5Epush2() pushes a new error record onto the error stack specified by `err_stack.`\n The error record contains the error class identifier `cls_id`, the major and minor message identifiers `maj_id` and `min_id`, the function name `func` where the error was detected, the file name \p file and line number `line` in the file where the error was detected, and an error description `msg.`\n The major and minor errors must be in the same error class.\n The function name, filename, and error description strings must be statically allocated.\n msg can be a format control string with additional arguments. This design of appending additional arguments is similar to the system and C functions printf() and fprintf().

  **Result:** \herr_t

  **Call form `H5Epush2`:** variadic arguments require a finite typed specialization

  **C implementation:** [H5E.c:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-530)

  Source: [H5Epublic.h:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L442) · [H5Epublic.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L475)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3b513c4d16c9b10b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eregister_class`](../../docs/core_catalog/bindings/document.lm2#L41326)

  -------------------------------------------------------------------------- H5Eregister_class() registers a client library or application program to the HDF5 error API so that the client library or application program can report errors together with the HDF5 library. It receives an identifier for this error class for further error operations. The library name and version number will be printed out in the error message as a preamble.

  **Result:** Returns a class identifier on success; otherwise returns H5I_INVALID_ID.

  Success:    An ID for the error class
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Eregister_class`](../../docs/core_catalog/bindings/document.lm2#L41326):**

  ```lm2
  document\hdf5\hdf5\H5Eregister_class(input_cls_name input_lib_name input_version)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5E.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-106)

  Source: [H5E.c:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5E.c#L95) · [H5Epublic.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2d892d0f2800e2a4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eresume_stack`](../../docs/core_catalog/bindings/document.lm2#L42913)

  ------------------------------------------------------------------------- Function: H5Eresume_stack

  **Result:** Non-negative value on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Eresume_stack`](../../docs/core_catalog/bindings/document.lm2#L42913):**

  ```lm2
  document\hdf5\hdf5\H5Eresume_stack(input_stack_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5E.c:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-1011)

  Source: [H5E.c:1001](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5E.c#L1001) · [H5Epublic.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L382)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3718dc40a2b422e5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eset_auto1`](../../docs/core_catalog/bindings/document.lm2#L43372)

  -------------------------------------------------------------------------- H5Eset_auto1() turns on or off automatic printing of errors. When turned on (non-null `func` pointer), any API function which returns an error indication will first call `func`, passing it \p client_data as an argument.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Eset_auto1`](../../docs/core_catalog/bindings/document.lm2#L43372):**

  ```lm2
  document\hdf5\hdf5\H5Eset_auto1(input_func input_client_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Edeprec.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=en#line-397)

  Source: [H5Edeprec.c:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Edeprec.c#L376) · [H5Epublic.h:910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L910)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9c59fd5e807ff63b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eset_auto2`](../../docs/core_catalog/bindings/document.lm2#L45953)

  -------------------------------------------------------------------------- H5Eset_auto2() turns on or off automatic printing of errors for the error stack specified with `estack_id.` An `estack_id` value of #H5E_DEFAULT indicates the current stack.

  **Result:** \herr_t

  Non-negative value on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Eset_auto2`](../../docs/core_catalog/bindings/document.lm2#L45953):**

  ```lm2
  document\hdf5\hdf5\H5Eset_auto2(input_estack_id input_func input_client_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5E.c:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-794)

  Source: [H5E.c:774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5E.c#L774) · [H5Epublic.h:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L606)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7b2c31d298062100).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eset_current_stack`](../../docs/core_catalog/bindings/document.lm2#L41879)

  ------------------------------------------------------------------------- Function: H5Eset_current_stack

  **Result:** Non-negative value on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Eset_current_stack`](../../docs/core_catalog/bindings/document.lm2#L41879):**

  ```lm2
  document\hdf5\hdf5\H5Eset_current_stack(input_err_stack_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5E.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-365)

  Source: [H5E.c:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5E.c#L354) · [H5Epublic.h:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L441)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bc9dfb6ff6024d5d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eunregister_class`](../../docs/core_catalog/bindings/document.lm2#L41645)

  -------------------------------------------------------------------------- H5Eunregister_class() removes the error class specified by \p class_id. All the major and minor errors in this class will also be closed.

  **Result:** \herr_t

  Non-negative value on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Eunregister_class`](../../docs/core_catalog/bindings/document.lm2#L41645):**

  ```lm2
  document\hdf5\hdf5\H5Eunregister_class(input_class_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5E.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-139)

  Source: [H5E.c:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5E.c#L129) · [H5Epublic.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L217)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_105033282fde96ed).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ewalk1`](../../docs/core_catalog/bindings/document.lm2#L43390)

  -------------------------------------------------------------------------- H5Ewalk1() walks the error stack for the current thread and calls the function specified in `func` for each error along the way.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Ewalk1`](../../docs/core_catalog/bindings/document.lm2#L43390):**

  ```lm2
  document\hdf5\hdf5\H5Ewalk1(input_direction input_func input_client_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Edeprec.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=en#line-313)

  Source: [H5Edeprec.c:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Edeprec.c#L301) · [H5Epublic.h:943](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L943)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_667e1287bccab41c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ewalk2`](../../docs/core_catalog/bindings/document.lm2#L45974)

  -------------------------------------------------------------------------- H5Ewalk2() walks the error stack specified by err_stack for the current thread and calls the function specified in `func` for each error along the way.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Ewalk2`](../../docs/core_catalog/bindings/document.lm2#L45974):**

  ```lm2
  document\hdf5\hdf5\H5Ewalk2(input_err_stack input_direction input_func input_client_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5E.c:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=en#line-691)

  Source: [H5E.c:680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5E.c#L680) · [H5Epublic.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L527)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1810cc695dbe8fce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

[All operator groups](../operators.en.md)
