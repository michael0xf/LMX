# Matrix files

Matrix files — the Matio library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\matrix`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Matio | [Help](../../docs/core_catalog/bindings/knowledge_extra_matio.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L62522) | Read and write MATLAB MAT arrays with explicit dimension and element-type information. |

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

- [`document\matrix\Mat_VarAddStructField`](../../docs/core_catalog/bindings/document.lm2#L63241)

  Adds a field to a structure

  **Result:** 0 on success

  **Call shape [`Mat_VarAddStructField`](../../docs/core_catalog/bindings/document.lm2#L63241):**

  ```lm2
  document\matrix\matio\Mat_VarAddStructField(input_matvar input_fieldname)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [matvar_struct.c:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L119) · [matio.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L304)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_62bdea1956fd1b3b).

- [`document\matrix\Mat_VarCalloc`](../../docs/core_catalog/bindings/document.lm2#L63312)

  MAT variable functions

  **Call shape [`Mat_VarCalloc`](../../docs/core_catalog/bindings/document.lm2#L63312):**

  ```lm2
  document\matrix\matio\Mat_VarCalloc()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [mat.c:1196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1196) · [matio.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L285)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_23f1404b2baccebe).

- [`document\matrix\Mat_VarCreate`](../../docs/core_catalog/bindings/document.lm2#L62704)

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

  Example included in the pinned source documentation; not executed here.

  **Call shape [`Mat_VarCreate`](../../docs/core_catalog/bindings/document.lm2#L62704):**

  ```lm2
  document\matrix\matio\Mat_VarCreate(input_name input_class_type input_data_type input_rank input_dims input_data input_opt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat.c:1251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1251) · [matio.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L287)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_0bc89ff60791ba18).

- [`document\matrix\Mat_VarCreateStruct`](../../docs/core_catalog/bindings/document.lm2#L62788)

  Creates a structure MATLAB variable with the given name and fields

  **Result:** Pointer to the new structure MATLAB variable on success, NULL on error

  **Call shape [`Mat_VarCreateStruct`](../../docs/core_catalog/bindings/document.lm2#L62788):**

  ```lm2
  document\matrix\matio\Mat_VarCreateStruct(input_name input_rank input_dims input_fields input_nfields)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [matvar_struct.c:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L80) · [matio.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L290)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_c3526c350f5e7f2a).

- [`document\matrix\Mat_VarCreateStruct2`](../../docs/core_catalog/bindings/document.lm2#L62768)

  Creates a structure MATLAB variable with the given name and fields

  **Result:** Pointer to the new structure MATLAB variable on success, NULL on error

  **Call shape [`Mat_VarCreateStruct2`](../../docs/core_catalog/bindings/document.lm2#L62768):**

  ```lm2
  document\matrix\matio\Mat_VarCreateStruct2(input_name input_rank input_dims input_fields)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [matvar_struct.c:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L97) · [matio.h:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L293)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_73592af256724ed5).

- [`document\matrix\Mat_VarDelete`](../../docs/core_catalog/bindings/document.lm2#L63073)

  Deletes a variable from a file

  **Result:** 0 on success

  **Call shape [`Mat_VarDelete`](../../docs/core_catalog/bindings/document.lm2#L63073):**

  ```lm2
  document\matrix\matio\Mat_VarDelete(input_mat input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat.c:1589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1589) · [matio.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L295)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_237f5b0c5033445d).

- [`document\matrix\Mat_VarDuplicate`](../../docs/core_catalog/bindings/document.lm2#L62895)

  Duplicates a matvar_t structure

  **Result:** Pointer to the duplicated matvar_t structure.

  **Call shape [`Mat_VarDuplicate`](../../docs/core_catalog/bindings/document.lm2#L62895):**

  ```lm2
  document\matrix\matio\Mat_VarDuplicate(input_in input_opt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat.c:1736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1736) · [matio.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L296)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_7208cb418400d258).

- [`document\matrix\Mat_VarFree`](../../docs/core_catalog/bindings/document.lm2#L63360)

  Frees all the allocated memory associated with the structure

  **Call shape [`Mat_VarFree`](../../docs/core_catalog/bindings/document.lm2#L63360):**

  ```lm2
  document\matrix\matio\Mat_VarFree(input_matvar)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat.c:1976](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1976) · [matio.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L297)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_d28005bff9ff7151).

- [`document\matrix\Mat_VarGetCell`](../../docs/core_catalog/bindings/document.lm2#L62908)

  Returns a pointer to the Cell array at a specific index

  **Result:** Pointer to the Cell Array Field on success, NULL on error

  **Call shape [`Mat_VarGetCell`](../../docs/core_catalog/bindings/document.lm2#L62908):**

  ```lm2
  document\matrix\matio\Mat_VarGetCell(input_matvar input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [matvar_cell.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_cell.c#L13) · [matio.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L298)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_791506cf277c7a8a).

- [`document\matrix\Mat_VarGetCells`](../../docs/core_catalog/bindings/document.lm2#L62842)

  Indexes a cell array

  **Result:** an array of pointers to the cells

  **Call shape [`Mat_VarGetCells`](../../docs/core_catalog/bindings/document.lm2#L62842):**

  ```lm2
  document\matrix\matio\Mat_VarGetCells(input_matvar input_start input_stride input_edge)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [matvar_cell.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_cell.c#L42) · [matio.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L299)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_239ec5a73ac5ce57).

- [`document\matrix\Mat_VarGetCellsLinear`](../../docs/core_catalog/bindings/document.lm2#L62938)

  Indexes a cell array

  **Result:** an array of pointers to the cells

  **Call shape [`Mat_VarGetCellsLinear`](../../docs/core_catalog/bindings/document.lm2#L62938):**

  ```lm2
  document\matrix\matio\Mat_VarGetCellsLinear(input_matvar input_start input_stride input_edge)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [matvar_cell.c:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_cell.c#L132) · [matio.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L301)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_cd8ffccbfb291340).

- [`document\matrix\Mat_VarGetClassName`](../../docs/core_catalog/bindings/document.lm2#L62619)

  Returns the MCOS class name for an opaque/object variable

  **Result:** Class name string, or NULL if not an MCOS variable

  **Call shape [`Mat_VarGetClassName`](../../docs/core_catalog/bindings/document.lm2#L62619):**

  ```lm2
  document\matrix\matio\Mat_VarGetClassName(input_matvar)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat.c:2642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2642) · [matio.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L317)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_04da0cb78b52aa8b).

- [`document\matrix\Mat_VarGetNumberOfFields`](../../docs/core_catalog/bindings/document.lm2#L62641)

  Returns the number of fields in a structure variable

  **Result:** Number of fields

  **Call shape [`Mat_VarGetNumberOfFields`](../../docs/core_catalog/bindings/document.lm2#L62641):**

  ```lm2
  document\matrix\matio\Mat_VarGetNumberOfFields(input_matvar)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [matvar_struct.c:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L184) · [matio.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L303)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_9c415487db8ccc25).

- [`document\matrix\Mat_VarGetSize`](../../docs/core_catalog/bindings/document.lm2#L62630)

  Calculates the size of a matlab variable in bytes

  **Result:** size of the variable in bytes, or 0 on error

  **Call shape [`Mat_VarGetSize`](../../docs/core_catalog/bindings/document.lm2#L62630):**

  ```lm2
  document\matrix\matio\Mat_VarGetSize(input_matvar)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat.c:2339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2339) · [matio.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L302)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_566426dd470ad09a).

- [`document\matrix\Mat_VarGetStructField`](../../docs/core_catalog/bindings/document.lm2#L62977)

  Finds a field of a structure

  **Result:** Pointer to the Structure Field on success, NULL on error

  **Call shape [`Mat_VarGetStructField`](../../docs/core_catalog/bindings/document.lm2#L62977):**

  ```lm2
  document\matrix\matio\Mat_VarGetStructField(input_matvar input_name_or_index input_opt input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [matvar_struct.c:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L311) · [matio.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L310)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_7a91f8e86d57b5b4).

- [`document\matrix\Mat_VarGetStructFieldByIndex`](../../docs/core_catalog/bindings/document.lm2#L62993)

  Finds a field of a structure by the field's index

  **Result:** Pointer to the structure field on success, NULL on error

  **Call shape [`Mat_VarGetStructFieldByIndex`](../../docs/core_catalog/bindings/document.lm2#L62993):**

  ```lm2
  document\matrix\matio\Mat_VarGetStructFieldByIndex(input_matvar input_field_index input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [matvar_struct.c:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L225) · [matio.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L306)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_1d71c3566bddee65).

- [`document\matrix\Mat_VarGetStructFieldByName`](../../docs/core_catalog/bindings/document.lm2#L62878)

  Finds a field of a structure by the field's name

  **Result:** Pointer to the structure field on success, NULL on error

  **Call shape [`Mat_VarGetStructFieldByName`](../../docs/core_catalog/bindings/document.lm2#L62878):**

  ```lm2
  document\matrix\matio\Mat_VarGetStructFieldByName(input_matvar input_field_name input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [matvar_struct.c:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L265) · [matio.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L308)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_f2d2e7cebbf0bc28).

- [`document\matrix\Mat_VarGetStructFieldnames`](../../docs/core_catalog/bindings/document.lm2#L62608)

  Returns the fieldnames of a structure variable

  **Result:** Array of fieldnames

  **Call shape [`Mat_VarGetStructFieldnames`](../../docs/core_catalog/bindings/document.lm2#L62608):**

  ```lm2
  document\matrix\matio\Mat_VarGetStructFieldnames(input_matvar)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [matvar_struct.c:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L205) · [matio.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L305)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_3f3a7e3d35995321).

- [`document\matrix\Mat_VarGetStructs`](../../docs/core_catalog/bindings/document.lm2#L62862)

  Indexes a structure

  **Result:** A new structure array with fields indexed from `matvar.`

  **Call shape [`Mat_VarGetStructs`](../../docs/core_catalog/bindings/document.lm2#L62862):**

  ```lm2
  document\matrix\matio\Mat_VarGetStructs(input_matvar input_start input_stride input_edge input_copy_fields)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [matvar_struct.c:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L352) · [matio.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L312)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_33d85b3493421b06).

- [`document\matrix\Mat_VarGetStructsLinear`](../../docs/core_catalog/bindings/document.lm2#L62958)

  Indexes a structure

  **Result:** A new structure with fields indexed from matvar

  **Call shape [`Mat_VarGetStructsLinear`](../../docs/core_catalog/bindings/document.lm2#L62958):**

  ```lm2
  document\matrix\matio\Mat_VarGetStructsLinear(input_matvar input_start input_stride input_edge input_copy_fields)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [matvar_struct.c:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L482) · [matio.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L314)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_177def12c9bebcc3).

- [`document\matrix\Mat_VarPrint`](../../docs/core_catalog/bindings/document.lm2#L62920)

  Prints the variable information

  **Call shape [`Mat_VarPrint`](../../docs/core_catalog/bindings/document.lm2#L62920):**

  ```lm2
  document\matrix\matio\Mat_VarPrint(input_matvar input_printdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat.c:2473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2473) · [matio.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L316)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_e2d36f969794f612).

- [`document\matrix\Mat_VarRead`](../../docs/core_catalog/bindings/document.lm2#L63086)

  Reads the variable with the given name from a MAT file

  **Result:** Pointer to the `matvar_t` structure containing the MAT
  variable information

  **Call shape [`Mat_VarRead`](../../docs/core_catalog/bindings/document.lm2#L63086):**

  ```lm2
  document\matrix\matio\Mat_VarRead(input_mat input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat.c:2931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2931) · [matio.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L318)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_bf36a80a4343004e).

- [`document\matrix\Mat_VarReadData`](../../docs/core_catalog/bindings/document.lm2#L63191)

  Reads MAT variable data from a file

  **Result:** 0 on success

  **Call shape [`Mat_VarReadData`](../../docs/core_catalog/bindings/document.lm2#L63191):**

  ```lm2
  document\matrix\matio\Mat_VarReadData(input_mat input_matvar input_data input_start input_stride input_edge)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat.c:2661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2661) · [matio.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L319)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_31f6e2ce10ae92fc).

- [`document\matrix\Mat_VarReadDataAll`](../../docs/core_catalog/bindings/document.lm2#L63133)

  Reads all the data for a matlab variable

  **Result:** non-zero on error

  **Call shape [`Mat_VarReadDataAll`](../../docs/core_catalog/bindings/document.lm2#L63133):**

  ```lm2
  document\matrix\matio\Mat_VarReadDataAll(input_mat input_matvar)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat.c:2718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2718) · [matio.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L321)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_f90828da1c2361cb).

- [`document\matrix\Mat_VarReadDataLinear`](../../docs/core_catalog/bindings/document.lm2#L63213)

  Reads a subset of a MAT variable using a 1-D indexing

  **Result:** 0 on success

  **Call shape [`Mat_VarReadDataLinear`](../../docs/core_catalog/bindings/document.lm2#L63213):**

  ```lm2
  document\matrix\matio\Mat_VarReadDataLinear(input_mat input_matvar input_data input_start input_stride input_edge)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat.c:2739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2739) · [matio.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L322)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_9873043966bb4106).

- [`document\matrix\Mat_VarReadInfo`](../../docs/core_catalog/bindings/document.lm2#L63094)

  Reads the information of a variable with the given name from a MAT file

  **Result:** Pointer to the `matvar_t` structure containing the MAT
  variable information

  **Call shape [`Mat_VarReadInfo`](../../docs/core_catalog/bindings/document.lm2#L63094):**

  ```lm2
  document\matrix\matio\Mat_VarReadInfo(input_mat input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat.c:2863](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2863) · [matio.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L324)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_b00ed6a7aa741087).

- [`document\matrix\Mat_VarReadNext`](../../docs/core_catalog/bindings/document.lm2#L63342)

  Reads the next variable in a MAT file

  **Result:** Pointer to the `matvar_t` structure containing the MAT
  variable information

  **Call shape [`Mat_VarReadNext`](../../docs/core_catalog/bindings/document.lm2#L63342):**

  ```lm2
  document\matrix\matio\Mat_VarReadNext(input_mat)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat.c:2980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2980) · [matio.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L325)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_220bffe162dc5319).

- [`document\matrix\Mat_VarReadNextInfo`](../../docs/core_catalog/bindings/document.lm2#L63349)

  Reads the information of the next variable in a MAT file

  **Result:** Pointer to the `matvar_t` structure containing the MAT
  variable information

  **Call shape [`Mat_VarReadNextInfo`](../../docs/core_catalog/bindings/document.lm2#L63349):**

  ```lm2
  document\matrix\matio\Mat_VarReadNextInfo(input_mat)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat.c:2795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2795) · [matio.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L327)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_a07a016d3b1b45d7).

- [`document\matrix\Mat_VarReadNextInfoPredicate`](../../docs/core_catalog/bindings/document.lm2#L63110)

  Reads the information of the next variable in a filtered MAT file

  **Result:** Pointer to the `matvar_t` structure containing the MAT
  variable information

  **Call shape [`Mat_VarReadNextInfoPredicate`](../../docs/core_catalog/bindings/document.lm2#L63110):**

  ```lm2
  document\matrix\matio\Mat_VarReadNextInfoPredicate(input_mat input_pred input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat.c:2811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2811) · [matio.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L328)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_ffb737e24610a0ad).

- [`document\matrix\Mat_VarReadNextPredicate`](../../docs/core_catalog/bindings/document.lm2#L63119)

  Reads the next variable in a filtered MAT file

  **Result:** Pointer to the `matvar_t` structure containing the MAT
  variable information

  **Call shape [`Mat_VarReadNextPredicate`](../../docs/core_catalog/bindings/document.lm2#L63119):**

  ```lm2
  document\matrix\matio\Mat_VarReadNextPredicate(input_mat input_pred input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat.c:2994](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2994) · [matio.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L326)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_66feeedd1079788b).

- [`document\matrix\Mat_VarSetCell`](../../docs/core_catalog/bindings/document.lm2#L63275)

  Sets the element of the cell array at the specific index

  **Result:** Pointer to the previous cell element, or NULL if there was no
  previous cell element or error.

  **Call shape [`Mat_VarSetCell`](../../docs/core_catalog/bindings/document.lm2#L63275):**

  ```lm2
  document\matrix\matio\Mat_VarSetCell(input_matvar input_index input_cell)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [matvar_cell.c:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_cell.c#L170) · [matio.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L330)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_0af762344c187dc4).

- [`document\matrix\Mat_VarSetStructFieldByIndex`](../../docs/core_catalog/bindings/document.lm2#L63293)

  Sets the structure field to the given variable

  **Result:** Pointer to the previous field (NULL if no previous field)

  **Call shape [`Mat_VarSetStructFieldByIndex`](../../docs/core_catalog/bindings/document.lm2#L63293):**

  ```lm2
  document\matrix\matio\Mat_VarSetStructFieldByIndex(input_matvar input_field_index input_index input_field)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [matvar_struct.c:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L556) · [matio.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L331)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_2316a516b93fd30b).

- [`document\matrix\Mat_VarSetStructFieldByName`](../../docs/core_catalog/bindings/document.lm2#L63259)

  Sets the structure field to the given variable

  **Result:** Pointer to the previous field (NULL if no previous field)

  **Call shape [`Mat_VarSetStructFieldByName`](../../docs/core_catalog/bindings/document.lm2#L63259):**

  ```lm2
  document\matrix\matio\Mat_VarSetStructFieldByName(input_matvar input_field_name input_index input_field)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [matvar_struct.c:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L597) · [matio.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L333)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_910c71733fbca6f6).

- [`document\matrix\Mat_VarWrite`](../../docs/core_catalog/bindings/document.lm2#L63150)

  Writes the given MAT variable to a MAT file

  **Result:** 0 on success

  **Call shape [`Mat_VarWrite`](../../docs/core_catalog/bindings/document.lm2#L63150):**

  ```lm2
  document\matrix\matio\Mat_VarWrite(input_mat input_matvar input_compress)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat.c:3088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L3088) · [matio.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L335)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_a687c0f2eaeb2bc7).

- [`document\matrix\Mat_VarWriteAppend`](../../docs/core_catalog/bindings/document.lm2#L63169)

  Writes/appends the given MAT variable to a version 7.3 MAT file

  **Result:** 0 on success

  **Call shape [`Mat_VarWriteAppend`](../../docs/core_catalog/bindings/document.lm2#L63169):**

  ```lm2
  document\matrix\matio\Mat_VarWriteAppend(input_mat input_matvar input_compress input_dim)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat.c:3183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L3183) · [matio.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L336)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_f8f3ed7c2c0ac8c4).

- [`document\matrix\Mat_VarWriteData`](../../docs/core_catalog/bindings/document.lm2#L62810)

  Writes the given data to the MAT variable

  **Result:** 1

  **Call shape [`Mat_VarWriteData`](../../docs/core_catalog/bindings/document.lm2#L62810):**

  ```lm2
  document\matrix\matio\Mat_VarWriteData(input_mat input_matvar input_data input_start input_stride input_edge)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat.c:3062](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L3062) · [matio.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L339)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_dc8135c294f75046).

- [`document\matrix\Mat_VarWriteInfo`](../../docs/core_catalog/bindings/document.lm2#L62824)

  Writes the given MAT variable to a MAT file

  **Result:** 1

  **Call shape [`Mat_VarWriteInfo`](../../docs/core_catalog/bindings/document.lm2#L62824):**

  ```lm2
  document\matrix\matio\Mat_VarWriteInfo(input_mat input_matvar)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat.c:3041](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L3041) · [matio.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L338)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_8fe1b55b76e3e58b).

<a id="purpose-files"></a>
## Files and options

Open a MAT file, read or write variables, then close it. Index conversion separately maps multidimensional coordinates to linear offsets.

| Arguments | Meaning and use |
| --- | --- |
| `mat`, `index` | A MAT file, variable or selected cell/struct element. Select a field by name/index and a cell by index. |
| `rank`, `dims`, `class_type`, `data_type` | Array shape and selection: start/stride/edge specifies per-axis origin, stride and element count. Class_type/data_type describes value class/representation; compress selects write compression. |
| `rank`, `dims`, `index`, `matname`, `subs`, `mode`, `hdr_str`, `mat_file_ver` | File path/mode, header and MAT version. Rank/dims/index/subs converts linear and multidimensional indices; major/minor/release receives the library version. |
| `format`, `varargs`, `level`, `prog_name`, `helpstr`, `log_func`, `verb`, `s` | A diagnostic-message format and values, output level and program name. Log_func supplies a custom MATIO message handler. |

- [`document\matrix\Mat_CalcSingleSubscript`](../../docs/core_catalog/bindings/document.lm2#L63009)

  Other functions

  **Result:** Single (linear) subscript

  **Call shape [`Mat_CalcSingleSubscript`](../../docs/core_catalog/bindings/document.lm2#L63009):**

  ```lm2
  document\matrix\matio\Mat_CalcSingleSubscript(input_rank input_dims input_subs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat.c:2163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2163) · [matio.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L342)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_4b7870784a51d670).

- [`document\matrix\Mat_CalcSingleSubscript2`](../../docs/core_catalog/bindings/document.lm2#L63043)

  Calculate a single subscript from a set of subscript values

  **Result:** 0 on success

  **Call shape [`Mat_CalcSingleSubscript2`](../../docs/core_catalog/bindings/document.lm2#L63043):**

  ```lm2
  document\matrix\matio\Mat_CalcSingleSubscript2(input_rank input_dims input_subs input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat.c:2211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2211) · [matio.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L344)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_1bb3065c6ee5943c).

- [`document\matrix\Mat_CalcSubscripts`](../../docs/core_catalog/bindings/document.lm2#L63025)

  Calculate a set of subscript values from a single(linear) subscript

  **Result:** Array of dimension subscripts

  **Call shape [`Mat_CalcSubscripts`](../../docs/core_catalog/bindings/document.lm2#L63025):**

  ```lm2
  document\matrix\matio\Mat_CalcSubscripts(input_rank input_dims input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat.c:2253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2253) · [matio.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L346)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_8495062b4e612b53).

- [`document\matrix\Mat_CalcSubscripts2`](../../docs/core_catalog/bindings/document.lm2#L63059)

  Calculate a set of subscript values from a single(linear) subscript

  **Result:** Array of dimension subscripts

  **Call shape [`Mat_CalcSubscripts2`](../../docs/core_catalog/bindings/document.lm2#L63059):**

  ```lm2
  document\matrix\matio\Mat_CalcSubscripts2(input_rank input_dims input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat.c:2295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2295) · [matio.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L347)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_08e99f1257bce819).

- [`document\matrix\Mat_Close`](../../docs/core_catalog/bindings/document.lm2#L63324)

  Closes an open Matlab MAT file

  **Result:** 0 on success

  **Call shape [`Mat_Close`](../../docs/core_catalog/bindings/document.lm2#L63324):**

  ```lm2
  document\matrix\matio\Mat_Close(input_mat)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat.c:919](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L919) · [matio.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L276)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_970060d7a2afaa63).

- [`document\matrix\Mat_CreateVer`](../../docs/core_catalog/bindings/document.lm2#L62721)

  Create new Matlab MAT file

  **Result:** A pointer to the MAT file or NULL if it failed.  This is not a
  simple FILE * and should not be used as one.

  **Call shape [`Mat_CreateVer`](../../docs/core_catalog/bindings/document.lm2#L62721):**

  ```lm2
  document\matrix\matio\Mat_CreateVer(input_matname input_hdr_str input_mat_file_ver)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat.c:667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L667) · [matio.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L273)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_892d5a89fbe4c2b6).

- [`document\matrix\Mat_Critical`](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_764572380f522dcf)

  **Call form `Mat_Critical`:** variadic arguments require a finite typed specialization

  Source: [matio.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L257) · [io.c:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L377)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_764572380f522dcf).

- [`document\matrix\Mat_DebugMessage`](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_92577a2fdaafba24)

  **Call form `Mat_DebugMessage`:** variadic arguments require a finite typed specialization

  Source: [matio.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L266) · [io.c:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L329)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_92577a2fdaafba24).

- [`document\matrix\Mat_Error`](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_726c9349a840d28c)

  **Call form `Mat_Error`:** variadic arguments require a finite typed specialization

  Source: [matio.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L258) · [io.c:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L394)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_726c9349a840d28c).

- [`document\matrix\Mat_GetDir`](../../docs/core_catalog/bindings/document.lm2#L63227)

  Gets a list of the variables of a MAT file

  **Result:** Array of variable names

  **Call shape [`Mat_GetDir`](../../docs/core_catalog/bindings/document.lm2#L63227):**

  ```lm2
  document\matrix\matio\Mat_GetDir(input_mat input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat.c:1037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1037) · [matio.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L282)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_7aace6b0c4141e69).

- [`document\matrix\Mat_GetFileAccessMode`](../../docs/core_catalog/bindings/document.lm2#L62567)

  Gets the file access mode of the given MAT file

  **Result:** MAT file access mode

  **Call shape [`Mat_GetFileAccessMode`](../../docs/core_catalog/bindings/document.lm2#L62567):**

  ```lm2
  document\matrix\matio\Mat_GetFileAccessMode(input_mat)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat.c:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L973) · [matio.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L278)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_628668d4fc2e7f43).

- [`document\matrix\Mat_GetFilename`](../../docs/core_catalog/bindings/document.lm2#L62589)

  Gets the filename for the given MAT file

  **Result:** MAT filename

  **Call shape [`Mat_GetFilename`](../../docs/core_catalog/bindings/document.lm2#L62589):**

  ```lm2
  document\matrix\matio\Mat_GetFilename(input_mat)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat.c:989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L989) · [matio.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L279)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_c40510c58bb2f1c4).

- [`document\matrix\Mat_GetHeader`](../../docs/core_catalog/bindings/document.lm2#L62596)

  Gets the header for the given MAT file

  **Result:** MAT header

  **Call shape [`Mat_GetHeader`](../../docs/core_catalog/bindings/document.lm2#L62596):**

  ```lm2
  document\matrix\matio\Mat_GetHeader(input_mat)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat.c:1005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1005) · [matio.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L280)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_5e27162d17a3dbe7).

- [`document\matrix\Mat_GetLibraryVersion`](../../docs/core_catalog/bindings/document.lm2#L63375)

  Library function

  **Call shape [`Mat_GetLibraryVersion`](../../docs/core_catalog/bindings/document.lm2#L63375):**

  ```lm2
  document\matrix\matio\Mat_GetLibraryVersion(input_major input_minor input_release)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat.c:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L649) · [matio.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L251)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_6e2028f0726b0831).

- [`document\matrix\Mat_GetVersion`](../../docs/core_catalog/bindings/document.lm2#L62578)

  Gets the version of the given MAT file

  **Result:** MAT file version

  **Call shape [`Mat_GetVersion`](../../docs/core_catalog/bindings/document.lm2#L62578):**

  ```lm2
  document\matrix\matio\Mat_GetVersion(input_mat)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat.c:1021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1021) · [matio.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L281)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_dac68f6e93d5db8a).

- [`document\matrix\Mat_Help`](../../docs/core_catalog/bindings/document.lm2#L62555)

  Prints a helpstring to stdout and exits with status EXIT_SUCCESS (typically 0)

  **Upstream example:**

  ```c
  char *helpstr[] = {"My Help string line1","My help string line 2",NULL};
  Mat_Help(helpstr);
  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`Mat_Help`](../../docs/core_catalog/bindings/document.lm2#L62555):**

  ```lm2
  document\matrix\matio\Mat_Help(input_helpstr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [io.c:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L408) · [matio.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L260)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_14a09d69a1866858).

- [`document\matrix\Mat_LogClose`](../../docs/core_catalog/bindings/document.lm2#L63303)

  Closes the logging system

  **Call shape [`Mat_LogClose`](../../docs/core_catalog/bindings/document.lm2#L63303):**

  ```lm2
  document\matrix\matio\Mat_LogClose()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [io.c:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L428) · [matio.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L262)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_145845907154d34d).

- [`document\matrix\Mat_LogInit`](../../docs/core_catalog/bindings/document.lm2#L62544)

  Initializes the logging system

  **Result:** 0 on success

  **Call shape [`Mat_LogInit`](../../docs/core_catalog/bindings/document.lm2#L62544):**

  ```lm2
  document\matrix\matio\Mat_LogInit(input_prog_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [io.c:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L443) · [matio.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L261)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_d8c13f6aae912530).

- [`document\matrix\Mat_LogInitFunc`](../../docs/core_catalog/bindings/document.lm2#L62735)

  Initializes the logging system

  **Result:** 0 on success

  **Call shape [`Mat_LogInitFunc`](../../docs/core_catalog/bindings/document.lm2#L62735):**

  ```lm2
  document\matrix\matio\Mat_LogInitFunc(input_prog_name input_log_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [io.c:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L463) · [matio.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L263)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_ccef6c225b427574).

- [`document\matrix\Mat_Message`](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_34106572540ce0cb)

  **Call form `Mat_Message`:** variadic arguments require a finite typed specialization

  Source: [matio.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L265) · [io.c:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L304)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_34106572540ce0cb).

- [`document\matrix\Mat_Open`](../../docs/core_catalog/bindings/document.lm2#L62750)

  Opens an existing Matlab MAT file

  **Result:** A pointer to the MAT file or NULL if it failed.  This is not a
  simple FILE * and should not be used as one.

  **Call shape [`Mat_Open`](../../docs/core_catalog/bindings/document.lm2#L62750):**

  ```lm2
  document\matrix\matio\Mat_Open(input_matname input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat.c:709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L709) · [matio.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L277)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_a87a9710926dc74f).

- [`document\matrix\Mat_Rewind`](../../docs/core_catalog/bindings/document.lm2#L63331)

  Rewinds a Matlab MAT file to the first variable

  **Result:** 0 on success

  **Call shape [`Mat_Rewind`](../../docs/core_catalog/bindings/document.lm2#L63331):**

  ```lm2
  document\matrix\matio\Mat_Rewind(input_mat)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat.c:1120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1120) · [matio.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L283)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_e4a0fd5db1f648b0).

- [`document\matrix\Mat_SetDebug`](../../docs/core_catalog/bindings/document.lm2#L62663)

  Set debug parameter

  **Call shape [`Mat_SetDebug`](../../docs/core_catalog/bindings/document.lm2#L62663):**

  ```lm2
  document\matrix\matio\Mat_SetDebug(input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [io.c:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L285) · [matio.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L256)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_455163f1ae540e99).

- [`document\matrix\Mat_SetVerbose`](../../docs/core_catalog/bindings/document.lm2#L62675)

  io.c

  **Call shape [`Mat_SetVerbose`](../../docs/core_catalog/bindings/document.lm2#L62675):**

  ```lm2
  document\matrix\matio\Mat_SetVerbose(input_verb input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [io.c:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L268) · [matio.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L254)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_a48212b0db5c35bb).

- [`document\matrix\Mat_SizeOf`](../../docs/core_catalog/bindings/document.lm2#L62532)

  Calculate the size of MAT data types

  **Result:** size of the data type in bytes

  **Call shape [`Mat_SizeOf`](../../docs/core_catalog/bindings/document.lm2#L62532):**

  ```lm2
  document\matrix\matio\Mat_SizeOf(input_data_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [io.c:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L500) · [matio.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L269)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_3ded817195ca9354).

- [`document\matrix\Mat_SizeOfClass`](../../docs/core_catalog/bindings/document.lm2#L62653)

  Returns the size of a Matlab Class

  **Result:** Size of the class

  **Call shape [`Mat_SizeOfClass`](../../docs/core_catalog/bindings/document.lm2#L62653):**

  ```lm2
  document\matrix\matio\Mat_SizeOfClass(input_class_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat.c:1148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1148) · [matio.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L270)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_27196d4aa267f7d1).

- [`document\matrix\Mat_VerbMessage`](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_48e5e6df4d812756)

  **Call form `Mat_VerbMessage`:** variadic arguments require a finite typed specialization

  Source: [matio.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L267) · [io.c:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L354)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_48e5e6df4d812756).

- [`document\matrix\Mat_Warning`](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_73704d8df1bc3a3e)

  **Call form `Mat_Warning`:** variadic arguments require a finite typed specialization

  Source: [matio.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L268) · [io.c:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L487)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_73704d8df1bc3a3e).

<a id="example-capi_4b7870784a51d670"></a>
### Call template: `document\matrix\Mat_CalcSingleSubscript`

Convert one-based subscripts [2,3] in dimensions [2,3] to zero-based linear offset 5.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        int: rank
        c.lmx_knowledge_extra_matio_readonly_int_f3e979897c: dims
        c.lmx_knowledge_extra_matio_readonly_int_f3e979897c: subs
        return: c.lmx_knowledge_extra_matio_EXTERN_int_f6cda881bc
        run:
            return: document\matrix\Mat_CalcSingleSubscript(rank dims subs)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `rank` | `2` — Number of dimensions. |
| `dims` | Readable native int array [2,3]. |
| `subs` | Readable native int array [2,3], using MATIO one-based multidimensional subscripts. |

The check expects the native result: `5`.

[LMX example](../../docs/core_catalog/bindings/knowledge_extra_matio.help.lm2#L54) · [LMX test](../../docs/core_catalog/bindings/knowledge_extra_matio.help.lm2#L69)

Test execution status: `NOT_RUN`.
