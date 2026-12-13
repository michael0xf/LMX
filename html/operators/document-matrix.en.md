# Matrix files

Matrix files — the Matio library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\matrix`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Matio | [Help](../../docs/core_catalog/bindings/knowledge_extra_matio.help.lm2) · [Example](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L69779) | Read and write MATLAB MAT arrays with explicit dimension and element-type information. |

## Contents

- [Variables and their descriptions](#purpose-variables)
- [Files and options](#purpose-files)

<a id="purpose-variables"></a>
## Variables and their descriptions

A MAT variable stores type, dimensions and data. Cells and structs contain nested values; metadata reads can inspect shape before loading contents.

| Arguments | Meaning and use |
| --- | --- |
| `matvar`, `mat`, `index`, `name`, `fields`, `field_name`, `field_index`, `fieldname` | A MAT file, variable or selected cell/struct element. Select a field by name/index and a cell by index. |
| `start`, `stride`, `edge`, `data`, `rank`, `dims`, `opt`, `compress` | Array shape and selection: start/stride/edge specifies per-axis origin, stride and element count. Class_type/data_type describes value class/representation; compress selects write compression. |

- [`document\matrix\Mat_VarAddStructField`](../../docs/core_catalog/bindings/document.lm2#L70632)

  Adds a field to a structure

  **Result:** 0 on success

  **Call shape [`Mat_VarAddStructField`](../../docs/core_catalog/bindings/document.lm2#L70632):**

  ```lm2
  document\matrix\matio\Mat_VarAddStructField(input_matvar input_fieldname)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Adds the given field to the structure. fields should be an array of matvar_t
  pointers of the same size as the structure (i.e. 1 field per structure
  element).

  deprecated: Use Mat_VarAddStructField2 instead.

  </details>

  **C implementation:** [matvar_struct.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-131)

  Source: [matvar_struct.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-119) · [matio.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-304) · [LMX adapter: document.lm2:70623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70623)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_62bdea1956fd1b3b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarCalloc`](../../docs/core_catalog/bindings/document.lm2#L70702)

  MAT variable functions

  **Call shape [`Mat_VarCalloc`](../../docs/core_catalog/bindings/document.lm2#L70702):**

  ```lm2
  document\matrix\matio\Mat_VarCalloc()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Allocates memory for a new matvar_t and initializes all the fields

  </details>

  **C implementation:** [mat.c:1202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1202)

  Source: [mat.c:1196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1196) · [matio.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-285) · [LMX adapter: document.lm2:70696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70696)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_23f1404b2baccebe).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarCreate`](../../docs/core_catalog/bindings/document.lm2#L70144)

  Creates a MAT Variable with the given name and (optionally) data

  **Result:** A MAT variable that can be written to a file or otherwise used

  **Upstream example:**

  ```c
      int rank=2, dims[2] = {3,2}, nfields = 3;
      matvar_t **vars;

      vars = malloc((3*2*nfields+1)*sizeof(matvar_t *));
      vars[0]             = Mat_VarCreate(...);
         :
      vars[3*2*nfields-1] = Mat_VarCreate(...);
      vars[3*2*nfields]   = NULL;
  ```

  **Call shape [`Mat_VarCreate`](../../docs/core_catalog/bindings/document.lm2#L70144):**

  ```lm2
  document\matrix\matio\Mat_VarCreate(input_name input_class_type input_data_type input_rank input_dims input_data input_opt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Creates a MAT variable that can be written to a Matlab MAT file with the
  given name, data type, dimensions and data.  Rank should always be 2 or more.
  i.e. Scalar values would have rank=2 and dims[2] = {1,1}.  Data type is
  one of the MAT_T types.  MAT adds MAT_T_STRUCT and MAT_T_CELL to create
  Structures and Cell Arrays respectively.  For MAT_T_STRUCT, data should be a
  NULL terminated array of matvar_t * variables (i.e. for a 3x2 structure with
  10 fields, there should be 61 matvar_t * variables where the last one is
  NULL).  For cell arrays, the NULL termination isn't necessary.  So to create
  a cell array of size 3x2, data would be the address of an array of 6
  matvar_t * variables.

  EXAMPLE:
  To create a struct of size 3x2 with 3 fields:

  EXAMPLE:
  To create a cell array of size 3x2:

  </details>

  **C implementation:** [mat.c:1308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1308)

  Source: [mat.c:1251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1251) · [matio.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-287) · [LMX adapter: document.lm2:70120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70120)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_0bc89ff60791ba18).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarCreateStruct`](../../docs/core_catalog/bindings/document.lm2#L70197)

  Creates a structure MATLAB variable with the given name and fields

  **Result:** Pointer to the new structure MATLAB variable on success, NULL on error

  **Call shape [`Mat_VarCreateStruct`](../../docs/core_catalog/bindings/document.lm2#L70197):**

  ```lm2
  document\matrix\matio\Mat_VarCreateStruct(input_name input_rank input_dims input_fields input_nfields)
  ```

  **C implementation:** [matvar_struct.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-91)

  Source: [matvar_struct.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-80) · [matio.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-290) · [LMX adapter: document.lm2:70182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70182)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_c3526c350f5e7f2a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarCreateStruct2`](../../docs/core_catalog/bindings/document.lm2#L70177)

  Creates a structure MATLAB variable with the given name and fields

  **Result:** Pointer to the new structure MATLAB variable on success, NULL on error

  **Call shape [`Mat_VarCreateStruct2`](../../docs/core_catalog/bindings/document.lm2#L70177):**

  ```lm2
  document\matrix\matio\Mat_VarCreateStruct2(input_name input_rank input_dims input_fields)
  ```

  **C implementation:** [matvar_struct.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-107)

  Source: [matvar_struct.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-97) · [matio.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-293) · [LMX adapter: document.lm2:70164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70164)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_73592af256724ed5).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarDelete`](../../docs/core_catalog/bindings/document.lm2#L70467)

  Deletes a variable from a file

  **Result:** 0 on success

  **Call shape [`Mat_VarDelete`](../../docs/core_catalog/bindings/document.lm2#L70467):**

  ```lm2
  document\matrix\matio\Mat_VarDelete(input_mat input_name)
  ```

  **C implementation:** [mat.c:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1597)

  Source: [mat.c:1589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1589) · [matio.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-295) · [LMX adapter: document.lm2:70458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70458)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_237f5b0c5033445d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarDuplicate`](../../docs/core_catalog/bindings/document.lm2#L70362)

  Duplicates a matvar_t structure

  **Result:** Pointer to the duplicated matvar_t structure.

  **Call shape [`Mat_VarDuplicate`](../../docs/core_catalog/bindings/document.lm2#L70362):**

  ```lm2
  document\matrix\matio\Mat_VarDuplicate(input_in input_opt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Provides a clean function for duplicating a matvar_t structure.

  </details>

  **C implementation:** [mat.c:1749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1749)

  Source: [mat.c:1736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1736) · [matio.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-296) · [LMX adapter: document.lm2:70350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70350)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_7208cb418400d258).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarFree`](../../docs/core_catalog/bindings/document.lm2#L70849)

  Frees all the allocated memory associated with the structure

  **Call shape [`Mat_VarFree`](../../docs/core_catalog/bindings/document.lm2#L70849):**

  ```lm2
  document\matrix\matio\Mat_VarFree(input_matvar)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Frees memory used by a MAT variable.  Frees the data associated with a
  MAT variable if it's non-NULL and MAT_F_DONT_COPY_DATA was not used.

  </details>

  **C implementation:** [mat.c:1984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1984)

  Source: [mat.c:1976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1976) · [matio.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-297) · [LMX adapter: document.lm2:70843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70843)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_d28005bff9ff7151).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarGetCell`](../../docs/core_catalog/bindings/document.lm2#L70375)

  Returns a pointer to the Cell array at a specific index

  **Result:** Pointer to the Cell Array Field on success, NULL on error

  **Call shape [`Mat_VarGetCell`](../../docs/core_catalog/bindings/document.lm2#L70375):**

  ```lm2
  document\matrix\matio\Mat_VarGetCell(input_matvar input_index)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns a pointer to the Cell Array Field at the given 1-relative index.
  MAT file must be a version 5 matlab file.

  </details>

  **C implementation:** [matvar_cell.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_cell.c&lang=en#line-23)

  Source: [matvar_cell.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_cell.c&lang=en#line-13) · [matio.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-298) · [LMX adapter: document.lm2:70366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70366)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_791506cf277c7a8a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarGetCells`](../../docs/core_catalog/bindings/document.lm2#L70327)

  Indexes a cell array

  **Result:** an array of pointers to the cells

  **Call shape [`Mat_VarGetCells`](../../docs/core_catalog/bindings/document.lm2#L70327):**

  ```lm2
  document\matrix\matio\Mat_VarGetCells(input_matvar input_start input_stride input_edge)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Finds cells of a cell array given a start, stride, and edge for each.
  dimension.  The cells are placed in a pointer array.  The cells should not
  be freed, but the array of pointers should be.  If copies are needed,
  use Mat_VarDuplicate on each cell.

  Note that this function is limited to structure arrays with a rank less than
  10.

  </details>

  **C implementation:** [matvar_cell.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_cell.c&lang=en#line-62)

  Source: [matvar_cell.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_cell.c&lang=en#line-42) · [matio.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-299) · [LMX adapter: document.lm2:70316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70316)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_239ec5a73ac5ce57).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarGetCellsLinear`](../../docs/core_catalog/bindings/document.lm2#L70403)

  Indexes a cell array

  **Result:** an array of pointers to the cells

  **Call shape [`Mat_VarGetCellsLinear`](../../docs/core_catalog/bindings/document.lm2#L70403):**

  ```lm2
  document\matrix\matio\Mat_VarGetCellsLinear(input_matvar input_start input_stride input_edge)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Finds cells of a cell array given a linear indexed start, stride, and edge.
  The cells are placed in a pointer array.  The cells themself should not
  be freed as they are part of the original cell array, but the pointer array
  should be.  If copies are needed, use Mat_VarDuplicate on each of the cells.
  MAT file version must be 5.

  </details>

  **C implementation:** [matvar_cell.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_cell.c&lang=en#line-147)

  Source: [matvar_cell.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_cell.c&lang=en#line-132) · [matio.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-301) · [LMX adapter: document.lm2:70392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70392)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_cd8ffccbfb291340).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarGetClassName`](../../docs/core_catalog/bindings/document.lm2#L70788)

  Returns the MCOS class name for an opaque/object variable

  **Result:** Class name string, or NULL if not an MCOS variable

  **Call shape [`Mat_VarGetClassName`](../../docs/core_catalog/bindings/document.lm2#L70788):**

  ```lm2
  document\matrix\matio\Mat_VarGetClassName(input_matvar)
  ```

  **C implementation:** [mat.c:2649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2649)

  Source: [mat.c:2642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2642) · [matio.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-317) · [LMX adapter: document.lm2:70781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70781)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_04da0cb78b52aa8b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarGetNumberOfFields`](../../docs/core_catalog/bindings/document.lm2#L70766)

  Returns the number of fields in a structure variable

  **Result:** Number of fields

  **Call shape [`Mat_VarGetNumberOfFields`](../../docs/core_catalog/bindings/document.lm2#L70766):**

  ```lm2
  document\matrix\matio\Mat_VarGetNumberOfFields(input_matvar)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns the number of fields in the given structure.

  </details>

  **C implementation:** [matvar_struct.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-192)

  Source: [matvar_struct.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-184) · [matio.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-303) · [LMX adapter: document.lm2:70759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70759)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_9c415487db8ccc25).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarGetSize`](../../docs/core_catalog/bindings/document.lm2#L70755)

  Calculates the size of a matlab variable in bytes

  **Result:** size of the variable in bytes, or 0 on error

  **Call shape [`Mat_VarGetSize`](../../docs/core_catalog/bindings/document.lm2#L70755):**

  ```lm2
  document\matrix\matio\Mat_VarGetSize(input_matvar)
  ```

  <a id="worked-capi_566426dd470ad09a"></a>
  **LMX example · `Mat_VarGetSize`**

  Collect the inputs of `Mat_VarGetSize` in one method description.

  ```lm2
  ReadMatVarGetSize:
      const: @document\matrix\matio\matvar_t: matvar
      return: document\matrix\matio\EXTERN_size_t
      run:
          return: document\matrix\matio\Mat_VarGetSize(matvar)
  ```

  Calling `run` yields a `EXTERN_size_t` value that another method of the same input type can receive.

  **C implementation:** [mat.c:2346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2346)

  Source: [mat.c:2339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2339) · [matio.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-302) · [LMX adapter: document.lm2:70748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70748)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_566426dd470ad09a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarGetStructField`](../../docs/core_catalog/bindings/document.lm2#L70438)

  Finds a field of a structure

  **Result:** Pointer to the Structure Field on success, NULL on error

  **Call shape [`Mat_VarGetStructField`](../../docs/core_catalog/bindings/document.lm2#L70438):**

  ```lm2
  document\matrix\matio\Mat_VarGetStructField(input_matvar input_name_or_index input_opt input_index)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns a pointer to the structure field at the given 0-relative index.

  </details>

  **C implementation:** [matvar_struct.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-325)

  Source: [matvar_struct.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-311) · [matio.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-310) · [LMX adapter: document.lm2:70425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70425)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_7a91f8e86d57b5b4).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarGetStructFieldByIndex`](../../docs/core_catalog/bindings/document.lm2#L70453)

  Finds a field of a structure by the field's index

  **Result:** Pointer to the structure field on success, NULL on error

  **Call shape [`Mat_VarGetStructFieldByIndex`](../../docs/core_catalog/bindings/document.lm2#L70453):**

  ```lm2
  document\matrix\matio\Mat_VarGetStructFieldByIndex(input_matvar input_field_index input_index)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns a pointer to the structure field at the given 0-relative index.

  </details>

  **C implementation:** [matvar_struct.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-235)

  Source: [matvar_struct.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-225) · [matio.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-306) · [LMX adapter: document.lm2:70443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70443)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_1d71c3566bddee65).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarGetStructFieldByName`](../../docs/core_catalog/bindings/document.lm2#L70311)

  Finds a field of a structure by the field's name

  **Result:** Pointer to the structure field on success, NULL on error

  **Call shape [`Mat_VarGetStructFieldByName`](../../docs/core_catalog/bindings/document.lm2#L70311):**

  ```lm2
  document\matrix\matio\Mat_VarGetStructFieldByName(input_matvar input_field_name input_index)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns a pointer to the structure field at the given 0-relative index.

  </details>

  **C implementation:** [matvar_struct.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-275)

  Source: [matvar_struct.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-265) · [matio.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-308) · [LMX adapter: document.lm2:70300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70300)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_f2d2e7cebbf0bc28).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarGetStructFieldnames`](../../docs/core_catalog/bindings/document.lm2#L70777)

  Returns the fieldnames of a structure variable

  **Result:** Array of fieldnames

  **Call shape [`Mat_VarGetStructFieldnames`](../../docs/core_catalog/bindings/document.lm2#L70777):**

  ```lm2
  document\matrix\matio\Mat_VarGetStructFieldnames(input_matvar)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns the fieldnames for the given structure. The returned pointers are
  internal to the structure and should not be free'd.

  </details>

  **C implementation:** [matvar_struct.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-214)

  Source: [matvar_struct.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-205) · [matio.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-305) · [LMX adapter: document.lm2:70770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70770)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_3f3a7e3d35995321).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarGetStructs`](../../docs/core_catalog/bindings/document.lm2#L70345)

  Indexes a structure

  **Result:** A new structure array with fields indexed from `matvar.`

  **Call shape [`Mat_VarGetStructs`](../../docs/core_catalog/bindings/document.lm2#L70345):**

  ```lm2
  document\matrix\matio\Mat_VarGetStructs(input_matvar input_start input_stride input_edge input_copy_fields)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Finds structures of a structure array given a start, stride, and edge for
  each dimension.  The structures are placed in a new structure array.  If
  copy_fields is non-zero, the indexed structures are copied and should be
  freed, but if copy_fields is zero, the indexed structures are shallow
  duplicates of the original with conserved memory and should be freed.

  Note that this function is limited to structure arrays with a rank less than
  10.

  </details>

  **C implementation:** [matvar_struct.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-374)

  Source: [matvar_struct.c:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-352) · [matio.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-312) · [LMX adapter: document.lm2:70332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70332)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_33d85b3493421b06).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarGetStructsLinear`](../../docs/core_catalog/bindings/document.lm2#L70420)

  Indexes a structure

  **Result:** A new structure with fields indexed from matvar

  **Call shape [`Mat_VarGetStructsLinear`](../../docs/core_catalog/bindings/document.lm2#L70420):**

  ```lm2
  document\matrix\matio\Mat_VarGetStructsLinear(input_matvar input_start input_stride input_edge input_copy_fields)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Finds structures of a structure array given a single (linear)start, stride,
  and edge.  The structures are placed in a new structure array.  If
  copy_fields is non-zero, the indexed structures are copied and should be
  freed, but if copy_fields is zero, the indexed structures are shallow
  duplicates of the original with conserved memory and should be freed.
  MAT file version must be 5.

  </details>

  **C implementation:** [matvar_struct.c:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-499)

  Source: [matvar_struct.c:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-482) · [matio.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-314) · [LMX adapter: document.lm2:70408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70408)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_177def12c9bebcc3).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarPrint`](../../docs/core_catalog/bindings/document.lm2#L70387)

  Prints the variable information

  **Call shape [`Mat_VarPrint`](../../docs/core_catalog/bindings/document.lm2#L70387):**

  ```lm2
  document\matrix\matio\Mat_VarPrint(input_matvar input_printdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Prints to stdout the values of the `matvar_t` structure

  </details>

  **C implementation:** [mat.c:2481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2481)

  Source: [mat.c:2473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2473) · [matio.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-316) · [LMX adapter: document.lm2:70379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70379)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_e2d36f969794f612).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarRead`](../../docs/core_catalog/bindings/document.lm2#L70480)

  Reads the variable with the given name from a MAT file

  **Result:** Pointer to the `matvar_t` structure containing the MAT
  variable information

  **Call shape [`Mat_VarRead`](../../docs/core_catalog/bindings/document.lm2#L70480):**

  ```lm2
  document\matrix\matio\Mat_VarRead(input_mat input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Reads the next variable in the Matlab MAT file

  </details>

  **C implementation:** [mat.c:2941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2941)

  Source: [mat.c:2931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2931) · [matio.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-318) · [LMX adapter: document.lm2:70471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70471)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_bf36a80a4343004e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarReadData`](../../docs/core_catalog/bindings/document.lm2#L70584)

  Reads MAT variable data from a file

  **Result:** 0 on success

  **Call shape [`Mat_VarReadData`](../../docs/core_catalog/bindings/document.lm2#L70584):**

  ```lm2
  document\matrix\matio\Mat_VarReadData(input_mat input_matvar input_data input_start input_stride input_edge)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Reads data from a MAT variable.  The variable must have been read by
  Mat_VarReadInfo.

  </details>

  **C implementation:** [mat.c:2675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2675)

  Source: [mat.c:2661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2661) · [matio.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-319) · [LMX adapter: document.lm2:70569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70569)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_31f6e2ce10ae92fc).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarReadDataAll`](../../docs/core_catalog/bindings/document.lm2#L70528)

  Reads all the data for a matlab variable

  **Result:** non-zero on error

  **Call shape [`Mat_VarReadDataAll`](../../docs/core_catalog/bindings/document.lm2#L70528):**

  ```lm2
  document\matrix\matio\Mat_VarReadDataAll(input_mat input_matvar)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Allocates memory and reads the data for a given matlab variable.

  </details>

  **C implementation:** [mat.c:2727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2727)

  Source: [mat.c:2718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2718) · [matio.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-321) · [LMX adapter: document.lm2:70519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70519)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_f90828da1c2361cb).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarReadDataLinear`](../../docs/core_catalog/bindings/document.lm2#L70604)

  Reads a subset of a MAT variable using a 1-D indexing

  **Result:** 0 on success

  **Call shape [`Mat_VarReadDataLinear`](../../docs/core_catalog/bindings/document.lm2#L70604):**

  ```lm2
  document\matrix\matio\Mat_VarReadDataLinear(input_mat input_matvar input_data input_start input_stride input_edge)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Reads data from a MAT variable using a linear (1-D) indexing mode. The
  variable must have been read by Mat_VarReadInfo.

  </details>

  **C implementation:** [mat.c:2753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2753)

  Source: [mat.c:2739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2739) · [matio.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-322) · [LMX adapter: document.lm2:70589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70589)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_9873043966bb4106).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarReadInfo`](../../docs/core_catalog/bindings/document.lm2#L70488)

  Reads the information of a variable with the given name from a MAT file

  **Result:** Pointer to the `matvar_t` structure containing the MAT
  variable information

  **Call shape [`Mat_VarReadInfo`](../../docs/core_catalog/bindings/document.lm2#L70488):**

  ```lm2
  document\matrix\matio\Mat_VarReadInfo(input_mat input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Reads the named variable (or the next variable if name is NULL) information
  (class,flags-complex/global/logical,rank,dimensions,and name) from the
  Matlab MAT file

  </details>

  **C implementation:** [mat.c:2875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2875)

  Source: [mat.c:2863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2863) · [matio.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-324) · [LMX adapter: document.lm2:70471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70471)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_b00ed6a7aa741087).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarReadNext`](../../docs/core_catalog/bindings/document.lm2#L70831)

  Reads the next variable in a MAT file

  **Result:** Pointer to the `matvar_t` structure containing the MAT
  variable information

  **Call shape [`Mat_VarReadNext`](../../docs/core_catalog/bindings/document.lm2#L70831):**

  ```lm2
  document\matrix\matio\Mat_VarReadNext(input_mat)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Reads the next variable in the Matlab MAT file

  </details>

  **C implementation:** [mat.c:2989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2989)

  Source: [mat.c:2980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2980) · [matio.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-325) · [LMX adapter: document.lm2:70824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70824)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_220bffe162dc5319).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarReadNextInfo`](../../docs/core_catalog/bindings/document.lm2#L70838)

  Reads the information of the next variable in a MAT file

  **Result:** Pointer to the `matvar_t` structure containing the MAT
  variable information

  **Call shape [`Mat_VarReadNextInfo`](../../docs/core_catalog/bindings/document.lm2#L70838):**

  ```lm2
  document\matrix\matio\Mat_VarReadNextInfo(input_mat)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Reads the next variable's information (class,flags-complex/global/logical,
  rank,dimensions, name, etc) from the Matlab MAT file. After reading, the MAT
  file is positioned past the current variable.

  </details>

  **C implementation:** [mat.c:2806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2806)

  Source: [mat.c:2795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2795) · [matio.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-327) · [LMX adapter: document.lm2:70824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70824)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_a07a016d3b1b45d7).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarReadNextInfoPredicate`](../../docs/core_catalog/bindings/document.lm2#L70504)

  Reads the information of the next variable in a filtered MAT file

  **Result:** Pointer to the `matvar_t` structure containing the MAT
  variable information

  **Call shape [`Mat_VarReadNextInfoPredicate`](../../docs/core_catalog/bindings/document.lm2#L70504):**

  ```lm2
  document\matrix\matio\Mat_VarReadNextInfoPredicate(input_mat input_pred input_user_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Reads the next variable's information (class,flags-complex/global/logical,
  rank,dimensions, name, etc) from the Matlab MAT file. Calls a user callback
  to check where the variable has to be fully read or skipped.
  If skipped tries to read next till accepted or EOF.
  After reading, the MAT file is positioned past the current variable.

  </details>

  **C implementation:** [mat.c:2826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2826)

  Source: [mat.c:2811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2811) · [matio.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-328) · [LMX adapter: document.lm2:70493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70493)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_ffb737e24610a0ad).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarReadNextPredicate`](../../docs/core_catalog/bindings/document.lm2#L70514)

  Reads the next variable in a filtered MAT file

  **Result:** Pointer to the `matvar_t` structure containing the MAT
  variable information

  **Call shape [`Mat_VarReadNextPredicate`](../../docs/core_catalog/bindings/document.lm2#L70514):**

  ```lm2
  document\matrix\matio\Mat_VarReadNextPredicate(input_mat input_pred input_user_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Reads the next variable in the Matlab MAT file. Calls a user callback
  to check where the variable has to be fully read of skipped.
  If skipped tries to read next till accepted or EOF.

  </details>

  **C implementation:** [mat.c:3006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-3006)

  Source: [mat.c:2994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2994) · [matio.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-326) · [LMX adapter: document.lm2:70493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70493)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_66feeedd1079788b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarSetCell`](../../docs/core_catalog/bindings/document.lm2#L70666)

  Sets the element of the cell array at the specific index

  **Result:** Pointer to the previous cell element, or NULL if there was no
  previous cell element or error.

  **Call shape [`Mat_VarSetCell`](../../docs/core_catalog/bindings/document.lm2#L70666):**

  ```lm2
  document\matrix\matio\Mat_VarSetCell(input_matvar input_index input_cell)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Sets the element of the cell array at the given 0-relative index to `cell.`

  </details>

  **C implementation:** [matvar_cell.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_cell.c&lang=en#line-181)

  Source: [matvar_cell.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_cell.c&lang=en#line-170) · [matio.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-330) · [LMX adapter: document.lm2:70655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70655)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_0af762344c187dc4).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarSetStructFieldByIndex`](../../docs/core_catalog/bindings/document.lm2#L70683)

  Sets the structure field to the given variable

  **Result:** Pointer to the previous field (NULL if no previous field)

  **Call shape [`Mat_VarSetStructFieldByIndex`](../../docs/core_catalog/bindings/document.lm2#L70683):**

  ```lm2
  document\matrix\matio\Mat_VarSetStructFieldByIndex(input_matvar input_field_index input_index input_field)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Sets the structure field specified by the 0-relative field index
  field_index for the given 0-relative structure index `index` to
  field.

  </details>

  **C implementation:** [matvar_struct.c:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-569)

  Source: [matvar_struct.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-556) · [matio.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-331) · [LMX adapter: document.lm2:70671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70671)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_2316a516b93fd30b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarSetStructFieldByName`](../../docs/core_catalog/bindings/document.lm2#L70650)

  Sets the structure field to the given variable

  **Result:** Pointer to the previous field (NULL if no previous field)

  **Call shape [`Mat_VarSetStructFieldByName`](../../docs/core_catalog/bindings/document.lm2#L70650):**

  ```lm2
  document\matrix\matio\Mat_VarSetStructFieldByName(input_matvar input_field_name input_index input_field)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Sets the specified structure fieldname at the given 0-relative `index` to
  field.

  </details>

  **C implementation:** [matvar_struct.c:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-609)

  Source: [matvar_struct.c:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-597) · [matio.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-333) · [LMX adapter: document.lm2:70637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70637)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_910c71733fbca6f6).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarWrite`](../../docs/core_catalog/bindings/document.lm2#L70545)

  Writes the given MAT variable to a MAT file

  **Result:** 0 on success

  **Call shape [`Mat_VarWrite`](../../docs/core_catalog/bindings/document.lm2#L70545):**

  ```lm2
  document\matrix\matio\Mat_VarWrite(input_mat input_matvar input_compress)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Writes the MAT variable information stored in matvar to the given MAT file.
  The variable will be written to the end of the file.

  </details>

  **C implementation:** [mat.c:3101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-3101)

  Source: [mat.c:3088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-3088) · [matio.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-335) · [LMX adapter: document.lm2:70533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70533)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_a687c0f2eaeb2bc7).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

  <a id="scenario-more_data_matio_matrix"></a>
  **Save a matrix in a MAT file**

  Create a MAT file containing a 2×2 double matrix. Values use MAT’s column order: [1, 2] forms the first column and [3, 4] the second.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/knowledge_extra_matio.lm2"

  MatioMatrix:
      return: int
      run:
          [2]size_t: dimensions := [2, 2]
          [4]double: values := [1, 2, 3, 4]
          @document\matrix\matio\mat_t: file := document\matrix\Mat_CreateVer("matrix.mat", "Example matrix", MatioNative\MAT_FT_MAT5())
          Standard\assert(file != 0)
          @document\matrix\matio\matvar_t: variable := document\matrix\Mat_VarCreate("samples", MatioNative\MAT_C_DOUBLE(), MatioNative\MAT_T_DOUBLE(), 2, @dimensions[0], @values[0], 0)
          Standard\assert(variable != 0 && document\matrix\Mat_VarWrite(file, variable, MatioNative\MAT_COMPRESSION_NONE()) = 0)
          document\matrix\Mat_VarFree(variable)
          Standard\assert(document\matrix\Mat_Close(file) = 0)
          file := document\matrix\Mat_Open("matrix.mat", MatioNative\MAT_ACC_RDONLY())
          Standard\assert(file != 0)
          variable := document\matrix\Mat_VarRead(file, "samples")
          Standard\assert(variable != 0 && variable\rank = 2 && variable\dims[0] = 2 && variable\dims[1] = 2)
          Standard\assert(variable\class_type = MatioNative\MAT_C_DOUBLE() && Standard\memcmp(variable\data, @values[0], 4 * sizeof(values[0])) = 0)
          document\matrix\Mat_VarFree(variable)
          Standard\assert(document\matrix\Mat_Close(file) = 0)
          Standard\assert(Standard\remove("matrix.mat") = 0)
          Standard\puts("MAT samples: 2 x 2 matrix restored")
          return: 0
  ```

  Reopen it and verify the variable, type, dimensions and all four values. The variable owns a data copy and is released separately from the file.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_matio_matrix.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_matio_matrix.lm3&lang=en&ref=main#line-1)

- [`document\matrix\Mat_VarWriteAppend`](../../docs/core_catalog/bindings/document.lm2#L70564)

  Writes/appends the given MAT variable to a version 7.3 MAT file

  **Result:** 0 on success

  **Call shape [`Mat_VarWriteAppend`](../../docs/core_catalog/bindings/document.lm2#L70564):**

  ```lm2
  document\matrix\matio\Mat_VarWriteAppend(input_mat input_matvar input_compress input_dim)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Writes the numeric data of the MAT variable stored in matvar to the given
  MAT file. The variable will be written to the end of the file if it does
  not yet exist or appended to the existing variable.

  </details>

  **C implementation:** [mat.c:3198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-3198)

  Source: [mat.c:3183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-3183) · [matio.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-336) · [LMX adapter: document.lm2:70550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70550)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_f8f3ed7c2c0ac8c4).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarWriteData`](../../docs/core_catalog/bindings/document.lm2#L70295)

  Writes the given data to the MAT variable

  **Result:** 1

  **Call shape [`Mat_VarWriteData`](../../docs/core_catalog/bindings/document.lm2#L70295):**

  ```lm2
  document\matrix\matio\Mat_VarWriteData(input_mat input_matvar input_data input_start input_stride input_edge)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Writes data to a MAT variable.  The variable must have previously been
  written with Mat_VarWriteInfo.

  deprecated:
  see: Mat_VarWrite/Mat_VarWriteAppend

  </details>

  **C implementation:** [mat.c:3078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-3078)

  Source: [mat.c:3062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-3062) · [matio.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-339) · [LMX adapter: document.lm2:70280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70280)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_dc8135c294f75046).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarWriteInfo`](../../docs/core_catalog/bindings/document.lm2#L70275)

  Writes the given MAT variable to a MAT file

  **Result:** 1

  **Call shape [`Mat_VarWriteInfo`](../../docs/core_catalog/bindings/document.lm2#L70275):**

  ```lm2
  document\matrix\matio\Mat_VarWriteInfo(input_mat input_matvar)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Writes the MAT variable information stored in matvar to the given MAT file.
  The variable will be written to the end of the file.

  deprecated:
  see: Mat_VarWrite/Mat_VarWriteAppend

  </details>

  **C implementation:** [mat.c:3053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-3053)

  Source: [mat.c:3041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-3041) · [matio.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-338) · [LMX adapter: document.lm2:70266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70266)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_8fe1b55b76e3e58b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

<a id="purpose-files"></a>
## Files and options

Open a MAT file, read or write variables, then close it. Index conversion separately maps multidimensional coordinates to linear offsets.

| Arguments | Meaning and use |
| --- | --- |
| `mat`, `index` | A MAT file, variable or selected cell/struct element. Select a field by name/index and a cell by index. |
| `rank`, `dims`, `class_type`, `data_type` | Array shape and selection: start/stride/edge specifies per-axis origin, stride and element count. Class_type/data_type describes value class/representation; compress selects write compression. |
| `rank`, `dims`, `index`, `matname`, `subs`, `mode`, `hdr_str`, `mat_file_ver` | File path/mode, header and MAT version. Rank/dims/index/subs converts linear and multidimensional indices; major/minor/release receives the library version. |
| `format`, `varargs`, `level`, `prog_name`, `helpstr`, `log_func`, `verb`, `s` | A diagnostic-message format and values, output level and program name. Log_func supplies a custom MATIO message handler. |

- [`document\matrix\Mat_CalcSingleSubscript`](../../docs/core_catalog/bindings/document.lm2#L70212)

  Other functions

  **Result:** Single (linear) subscript

  **Call shape [`Mat_CalcSingleSubscript`](../../docs/core_catalog/bindings/document.lm2#L70212):**

  ```lm2
  document\matrix\matio\Mat_CalcSingleSubscript(input_rank input_dims input_subs)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Calculate a single subscript from a set of subscript values

  Calculates a single linear subscript (0-relative) given a 1-relative
  subscript for each dimension.  The calculation uses the formula below where
  index is the linear index, s is an array of length RANK where each element
  is the subscript for the corresponding dimension, D is an array whose
  elements are the dimensions of the variable.
  [
  index = \sum\limits_{k=0}^{RANK-1} [(s_k - 1) \prod\limits_{l=0}^{k} D_l ]
  ]

  </details>

  **C implementation:** [mat.c:2180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2180)

  Source: [mat.c:2163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2163) · [matio.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-342) · [LMX adapter: document.lm2:70202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70202)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_4b7870784a51d670).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_CalcSingleSubscript2`](../../docs/core_catalog/bindings/document.lm2#L70245)

  Calculate a single subscript from a set of subscript values

  **Result:** 0 on success

  **Call shape [`Mat_CalcSingleSubscript2`](../../docs/core_catalog/bindings/document.lm2#L70245):**

  ```lm2
  document\matrix\matio\Mat_CalcSingleSubscript2(input_rank input_dims input_subs input_index)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Calculates a single linear subscript (0-relative) given a 1-relative
  subscript for each dimension.  The calculation uses the formula below where
  index is the linear index, s is an array of length RANK where each element
  is the subscript for the corresponding dimension, D is an array whose
  elements are the dimensions of the variable.
  [
  index = \sum\limits_{k=0}^{RANK-1} [(s_k - 1) \prod\limits_{l=0}^{k} D_l ]
  ]

  </details>

  **C implementation:** [mat.c:2229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2229)

  Source: [mat.c:2211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2211) · [matio.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-344) · [LMX adapter: document.lm2:70233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70233)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_1bb3065c6ee5943c).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_CalcSubscripts`](../../docs/core_catalog/bindings/document.lm2#L70228)

  Calculate a set of subscript values from a single(linear) subscript

  **Result:** Array of dimension subscripts

  **Call shape [`Mat_CalcSubscripts`](../../docs/core_catalog/bindings/document.lm2#L70228):**

  ```lm2
  document\matrix\matio\Mat_CalcSubscripts(input_rank input_dims input_index)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Calculates 1-relative subscripts for each dimension given a 0-relative
  linear index.  Subscripts are calculated as follows where s is the array
  of dimension subscripts, D is the array of dimensions, and index is the
  linear index.
  [
  s_k = \lfloor\frac{1}{L} \prod\limits_{l = 0}^{k} D_l\rfloor + 1
  ]
  [
  L = index - \sum\limits_{l = k}^{RANK - 1} s_k \prod\limits_{m = 0}^{k} D_m
  ]

  </details>

  **C implementation:** [mat.c:2272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2272)

  Source: [mat.c:2253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2253) · [matio.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-346) · [LMX adapter: document.lm2:70217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70217)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_8495062b4e612b53).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_CalcSubscripts2`](../../docs/core_catalog/bindings/document.lm2#L70261)

  Calculate a set of subscript values from a single(linear) subscript

  **Result:** Array of dimension subscripts

  **Call shape [`Mat_CalcSubscripts2`](../../docs/core_catalog/bindings/document.lm2#L70261):**

  ```lm2
  document\matrix\matio\Mat_CalcSubscripts2(input_rank input_dims input_index)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Calculates 1-relative subscripts for each dimension given a 0-relative
  linear index.  Subscripts are calculated as follows where s is the array
  of dimension subscripts, D is the array of dimensions, and index is the
  linear index.
  [
  s_k = \lfloor\frac{1}{L} \prod\limits_{l = 0}^{k} D_l\rfloor + 1
  ]
  [
  L = index - \sum\limits_{l = k}^{RANK - 1} s_k \prod\limits_{m = 0}^{k} D_m
  ]

  </details>

  **C implementation:** [mat.c:2314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2314)

  Source: [mat.c:2295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2295) · [matio.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-347) · [LMX adapter: document.lm2:70250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70250)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_08e99f1257bce819).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_Close`](../../docs/core_catalog/bindings/document.lm2#L70813)

  Closes an open Matlab MAT file

  **Result:** 0 on success

  **Call shape [`Mat_Close`](../../docs/core_catalog/bindings/document.lm2#L70813):**

  ```lm2
  document\matrix\matio\Mat_Close(input_mat)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Closes the given Matlab MAT file and frees any memory with it.

  </details>

  **C implementation:** [mat.c:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-927)

  Source: [mat.c:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-919) · [matio.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-276) · [LMX adapter: document.lm2:70806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70806)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_970060d7a2afaa63).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_CreateVer`](../../docs/core_catalog/bindings/document.lm2#L70115)

  Create new Matlab MAT file

  **Result:** A pointer to the MAT file or NULL if it failed.  This is not a
  simple FILE * and should not be used as one.

  **Call shape [`Mat_CreateVer`](../../docs/core_catalog/bindings/document.lm2#L70115):**

  ```lm2
  document\matrix\matio\Mat_CreateVer(input_matname input_hdr_str input_mat_file_ver)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Creates a new Matlab MAT file

  Tries to create a new Matlab MAT file with the given name and optional
  header string.  If no header string is given, the default string
  is used containing the software, version, and date in it.  If a header
  string is given, at most the first 116 characters is written to the file.
  The given header string need not be the full 116 characters, but MUST be
  NULL terminated.

  </details>

  **C implementation:** [mat.c:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-683)

  Source: [mat.c:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-667) · [matio.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-273) · [LMX adapter: document.lm2:70104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70104)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_892d5a89fbe4c2b6).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_Critical`](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_764572380f522dcf)

  **Call form `Mat_Critical`:** variadic arguments require a finite typed specialization

  **C implementation:** [io.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-381)

  Source: [matio.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-257) · [LMX description: knowledge_extra_matio.lmx:52](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_matio.lmx&lang=en#line-52) · [io.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-377)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_764572380f522dcf).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_DebugMessage`](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_92577a2fdaafba24)

  **Call form `Mat_DebugMessage`:** variadic arguments require a finite typed specialization

  **C implementation:** [io.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-332)

  Source: [matio.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-266) · [LMX description: knowledge_extra_matio.lmx:53](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_matio.lmx&lang=en#line-53) · [io.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-329)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_92577a2fdaafba24).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_Error`](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_726c9349a840d28c)

  **Call form `Mat_Error`:** variadic arguments require a finite typed specialization

  **C implementation:** [io.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-398)

  Source: [matio.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-258) · [LMX description: knowledge_extra_matio.lmx:54](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_matio.lmx&lang=en#line-54) · [io.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-394)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_726c9349a840d28c).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_GetDir`](../../docs/core_catalog/bindings/document.lm2#L70618)

  Gets a list of the variables of a MAT file

  **Result:** Array of variable names

  **Call shape [`Mat_GetDir`](../../docs/core_catalog/bindings/document.lm2#L70618):**

  ```lm2
  document\matrix\matio\Mat_GetDir(input_mat input_n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Gets a list of the variables of a MAT file

  </details>

  **C implementation:** [mat.c:1046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1046)

  Source: [mat.c:1037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1037) · [matio.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-282) · [LMX adapter: document.lm2:70609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70609)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_7aace6b0c4141e69).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_GetFileAccessMode`](../../docs/core_catalog/bindings/document.lm2#L70714)

  Gets the file access mode of the given MAT file

  **Result:** MAT file access mode

  **Call shape [`Mat_GetFileAccessMode`](../../docs/core_catalog/bindings/document.lm2#L70714):**

  ```lm2
  document\matrix\matio\Mat_GetFileAccessMode(input_mat)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Gets the file access mode of the given MAT file

  </details>

  **C implementation:** [mat.c:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-981)

  Source: [mat.c:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-973) · [matio.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-278) · [LMX adapter: document.lm2:70707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70707)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_628668d4fc2e7f43).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_GetFilename`](../../docs/core_catalog/bindings/document.lm2#L70736)

  Gets the filename for the given MAT file

  **Result:** MAT filename

  **Call shape [`Mat_GetFilename`](../../docs/core_catalog/bindings/document.lm2#L70736):**

  ```lm2
  document\matrix\matio\Mat_GetFilename(input_mat)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Gets the filename for the given MAT file

  </details>

  **C implementation:** [mat.c:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-997)

  Source: [mat.c:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-989) · [matio.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-279) · [LMX adapter: document.lm2:70729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70729)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_c40510c58bb2f1c4).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_GetHeader`](../../docs/core_catalog/bindings/document.lm2#L70743)

  Gets the header for the given MAT file

  **Result:** MAT header

  **Call shape [`Mat_GetHeader`](../../docs/core_catalog/bindings/document.lm2#L70743):**

  ```lm2
  document\matrix\matio\Mat_GetHeader(input_mat)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Gets the header for the given MAT file

  </details>

  **C implementation:** [mat.c:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1013)

  Source: [mat.c:1005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1005) · [matio.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-280) · [LMX adapter: document.lm2:70729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70729)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_5e27162d17a3dbe7).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_GetLibraryVersion`](../../docs/core_catalog/bindings/document.lm2#L70801)

  Library function

  **Call shape [`Mat_GetLibraryVersion`](../../docs/core_catalog/bindings/document.lm2#L70801):**

  ```lm2
  document\matrix\matio\Mat_GetLibraryVersion(input_major input_minor input_release)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Get the version of the library

  Gets the version number of the library

  </details>

  **C implementation:** [mat.c:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-657)

  Source: [mat.c:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-649) · [matio.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-251) · [LMX adapter: document.lm2:70793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70793)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_6e2028f0726b0831).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_GetVersion`](../../docs/core_catalog/bindings/document.lm2#L70725)

  Gets the version of the given MAT file

  **Result:** MAT file version

  **Call shape [`Mat_GetVersion`](../../docs/core_catalog/bindings/document.lm2#L70725):**

  ```lm2
  document\matrix\matio\Mat_GetVersion(input_mat)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Gets the version of the given MAT file

  </details>

  **C implementation:** [mat.c:1029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1029)

  Source: [mat.c:1021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1021) · [matio.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-281) · [LMX adapter: document.lm2:70718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70718)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_dac68f6e93d5db8a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_Help`](../../docs/core_catalog/bindings/document.lm2#L69956)

  Prints a helpstring to stdout and exits with status EXIT_SUCCESS (typically 0)

  **Upstream example:**

  ```c
  char *helpstr[] = {"My Help string line1","My help string line 2",NULL};
  Mat_Help(helpstr);
  ```

  **Call shape [`Mat_Help`](../../docs/core_catalog/bindings/document.lm2#L69956):**

  ```lm2
  document\matrix\matio\Mat_Help(input_helpstr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Prints the array of strings to stdout and exits with status EXIT_SUCCESS.  The array
  of strings should have NULL as its last element

  </details>

  **C implementation:** [io.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-420)

  Source: [io.c:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-408) · [matio.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-260) · [LMX adapter: document.lm2:69950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-69950)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_14a09d69a1866858).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_LogClose`](../../docs/core_catalog/bindings/document.lm2#L70693)

  Closes the logging system

  **Call shape [`Mat_LogClose`](../../docs/core_catalog/bindings/document.lm2#L70693):**

  ```lm2
  document\matrix\matio\Mat_LogClose()
  ```

  **C implementation:** [io.c:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-434)

  Source: [io.c:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-428) · [matio.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-262) · [LMX adapter: document.lm2:70687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70687)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_145845907154d34d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_LogInit`](../../docs/core_catalog/bindings/document.lm2#L69945)

  Initializes the logging system

  **Result:** 0 on success

  **Call shape [`Mat_LogInit`](../../docs/core_catalog/bindings/document.lm2#L69945):**

  ```lm2
  document\matrix\matio\Mat_LogInit(input_prog_name)
  ```

  **C implementation:** [io.c:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-450)

  Source: [io.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-443) · [matio.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-261) · [LMX adapter: document.lm2:69938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-69938)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_d8c13f6aae912530).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_LogInitFunc`](../../docs/core_catalog/bindings/document.lm2#L70099)

  Initializes the logging system

  **Result:** 0 on success

  **Call shape [`Mat_LogInitFunc`](../../docs/core_catalog/bindings/document.lm2#L70099):**

  ```lm2
  document\matrix\matio\Mat_LogInitFunc(input_prog_name input_log_func)
  ```

  **C implementation:** [io.c:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-471)

  Source: [io.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-463) · [matio.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-263) · [LMX adapter: document.lm2:70090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70090)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_ccef6c225b427574).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_Message`](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_34106572540ce0cb)

  **Call form `Mat_Message`:** variadic arguments require a finite typed specialization

  **C implementation:** [io.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-307)

  Source: [matio.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-265) · [LMX description: knowledge_extra_matio.lmx:65](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_matio.lmx&lang=en#line-65) · [io.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-304)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_34106572540ce0cb).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_Open`](../../docs/core_catalog/bindings/document.lm2#L70159)

  Opens an existing Matlab MAT file

  **Result:** A pointer to the MAT file or NULL if it failed.  This is not a
  simple FILE * and should not be used as one.

  **Call shape [`Mat_Open`](../../docs/core_catalog/bindings/document.lm2#L70159):**

  ```lm2
  document\matrix\matio\Mat_Open(input_matname input_mode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Tries to open a Matlab MAT file with the given name

  </details>

  **C implementation:** [mat.c:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-719)

  Source: [mat.c:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-709) · [matio.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-277) · [LMX adapter: document.lm2:70149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70149)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_a87a9710926dc74f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_Rewind`](../../docs/core_catalog/bindings/document.lm2#L70820)

  Rewinds a Matlab MAT file to the first variable

  **Result:** 0 on success

  **Call shape [`Mat_Rewind`](../../docs/core_catalog/bindings/document.lm2#L70820):**

  ```lm2
  document\matrix\matio\Mat_Rewind(input_mat)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Rewinds a Matlab MAT file to the first variable

  </details>

  **C implementation:** [mat.c:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1128)

  Source: [mat.c:1120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1120) · [matio.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-283) · [LMX adapter: document.lm2:70806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70806)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_e4a0fd5db1f648b0).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_SetDebug`](../../docs/core_catalog/bindings/document.lm2#L70038)

  Set debug parameter

  **Call shape [`Mat_SetDebug`](../../docs/core_catalog/bindings/document.lm2#L70038):**

  ```lm2
  document\matrix\matio\Mat_SetDebug(input_d)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Sets the debug level.  This value is used by
  program to determine what information should be printed to the screen

  </details>

  **C implementation:** [io.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-293)

  Source: [io.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-285) · [matio.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-256) · [LMX adapter: document.lm2:70032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70032)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_455163f1ae540e99).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_SetVerbose`](../../docs/core_catalog/bindings/document.lm2#L70049)

  io.c

  **Call shape [`Mat_SetVerbose`](../../docs/core_catalog/bindings/document.lm2#L70049):**

  ```lm2
  document\matrix\matio\Mat_SetVerbose(input_verb input_s)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Sets verbose parameters

  Sets the verbose level and silent level.  These values are used by
  programs to determine what information should be printed to the screen

  </details>

  **C implementation:** [io.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-277)

  Source: [io.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-268) · [matio.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-254) · [LMX adapter: document.lm2:70042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70042)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_a48212b0db5c35bb).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_SizeOf`](../../docs/core_catalog/bindings/document.lm2#L70016)

  Calculate the size of MAT data types

  **Result:** size of the data type in bytes

  **Call shape [`Mat_SizeOf`](../../docs/core_catalog/bindings/document.lm2#L70016):**

  ```lm2
  document\matrix\matio\Mat_SizeOf(input_data_type)
  ```

  <a id="worked-capi_3ded817195ca9354"></a>
  **LMX example · `Mat_SizeOf`**

  Collect the inputs of `Mat_SizeOf` in one method description.

  ```lm2
  ReadMatSizeOf:
      document\matrix\matio\enum_matio_types: data_type
      return: document\matrix\matio\EXTERN_size_t
      run:
          return: document\matrix\matio\Mat_SizeOf(data_type)
  ```

  Calling `run` yields a `EXTERN_size_t` value that another method of the same input type can receive.

  **C implementation:** [io.c:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-507)

  Source: [io.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-500) · [matio.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-269) · [LMX adapter: document.lm2:70009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70009)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_3ded817195ca9354).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_SizeOfClass`](../../docs/core_catalog/bindings/document.lm2#L70028)

  Returns the size of a Matlab Class

  **Result:** Size of the class

  **Call shape [`Mat_SizeOfClass`](../../docs/core_catalog/bindings/document.lm2#L70028):**

  ```lm2
  document\matrix\matio\Mat_SizeOfClass(input_class_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns the size (in bytes) of the matlab class class_type

  </details>

  **C implementation:** [mat.c:1156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1156)

  Source: [mat.c:1148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1148) · [matio.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-270) · [LMX adapter: document.lm2:70021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70021)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_27196d4aa267f7d1).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VerbMessage`](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_48e5e6df4d812756)

  **Call form `Mat_VerbMessage`:** variadic arguments require a finite typed specialization

  **C implementation:** [io.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-357)

  Source: [matio.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-267) · [LMX description: knowledge_extra_matio.lmx:109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_matio.lmx&lang=en#line-109) · [io.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-354)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_48e5e6df4d812756).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_Warning`](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_73704d8df1bc3a3e)

  **Call form `Mat_Warning`:** variadic arguments require a finite typed specialization

  **C implementation:** [io.c:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-491)

  Source: [matio.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-268) · [LMX description: knowledge_extra_matio.lmx:110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_matio.lmx&lang=en#line-110) · [io.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-487)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_73704d8df1bc3a3e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

<a id="example-capi_4b7870784a51d670"></a>
### LMX example · `Mat_CalcSingleSubscript`

A matrix has two rows and three columns. Pass dimensions `[2, 3]` and one-based indices `[2, 3]` for the final element.

```lm2
LastMatrixOffset:
    const: @int: dimensions
    const: @int: indices
    return: document\matrix\matio\EXTERN_int
    run:
        int: rank := 2
        return: document\matrix\matio\Mat_CalcSingleSubscript(rank dimensions indices)
```

The linear offset starts at zero, so the sixth element has offset 5.

[`Mat_CalcSingleSubscript`](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_4b7870784a51d670) · [Reference inputs](../../docs/core_catalog/bindings/knowledge_extra_matio.help.lm2#L62) · [Call check](../../docs/core_catalog/bindings/knowledge_extra_matio.help.lm2#L77)

**Practical examples**

- [Save a matrix in a MAT file](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#scenario-more_data_matio_matrix)
