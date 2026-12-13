# Tabular data

Tabular data — the HDF5 library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\table`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| HDF5 | [Help](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L106401) | Reading and writing hierarchical datasets, multidimensional arrays and metadata. |

## Contents

- [Fields and table reads](#purpose-reading)
- [Writing data](#purpose-writing)
- [Creating and modifying records](#purpose-configuration)

<a id="purpose-reading"></a>
## Fields and table reads

H5TB represents an HDF5 table as records with named fields. Read the whole table, a record range or selected fields by name or index; field descriptions specify the in-memory layout.

| Arguments | Meaning and use |
| --- | --- |
| `loc_id`, `dset_name`, `dset_id`, `table_title` | The HDF5 location, table name and title. Suffixes 1/2/3 distinguish source tables and the merged result. |
| `nrecords`, `start`, `nfields`, `field_name`, `field_names`, `field_index`, `position` | A 0-based starting record, record count and selected fields. Select fields by names or indices; position identifies where to insert a new field. |
| `type_size`, `dst_sizes`, `field_offset`, `dst_offset`, `dst_size`, `field_sizes`, `field_offsets`, `field_type` | The in-memory record layout: total size, field byte offsets/sizes and datatypes. It maps records in buf to table fields. |
| `buf`, `dst_buf`, `fill_data` | Record data: read fills the buffer, while write/append takes its contents. Fill_data supplies fill values; chunk_size and compress configure new-table storage. |

- [`document\table\H5TBAget_fill`](../../docs/core_catalog/bindings/document.lm2#L106664)

  -------------------------------------------------------------------------- H5TBget_fill() reads the table attribute fill values into the buffer `dst_buf` for the table specified by `dset_id` and `dset_name` located in `loc_id.`

  **Result:** A return value of 1 indicates that a fill value is present.
  A return value of 0 indicates a fill value is not present.
  A return value <0 indicates an error.

  Success: true/false, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5TBAget_fill`](../../docs/core_catalog/bindings/document.lm2#L106664):**

  ```lm2
  document\table\hdf5\H5TBAget_fill(input_loc_id input_dset_name input_dset_id input_dst_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Example
  H5TBAget_fill.c

  -------------------------------------------------------------------------
  Function: H5TBAget_fill

  Purpose: Read the table attribute fill values

  </details>

  **C implementation:** [H5TB.c:2842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=en#line-2842)

  Source: [H5TB.c:2830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=en#line-2830) · [H5TBpublic.h:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TBpublic.h&lang=en#line-723) · [LMX adapter: document.lm2:106647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106647)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ca358577df2c63d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\table\H5TBAget_title`](../../docs/core_catalog/bindings/document.lm2#L106953)

  -------------------------------------------------------------------------- H5TBget_title() returns the title of the table identified by `loc_id` in a buffer `table_title.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5TBAget_title`](../../docs/core_catalog/bindings/document.lm2#L106953):**

  ```lm2
  document\table\hdf5\H5TBAget_title(input_loc_id input_table_title)
  ```

  <a id="worked-capi_922e0df6f22b67f8"></a>
  **LMX example · `H5TBAget_title`**

  Check the HDF5 status after `H5TBAget_title`.

  ```lm2
  document\table\hdf5\H5HL_DLL_herr_t: status := document\table\hdf5\H5TBAget_title(loc_id table_title)
  int: failed := status < 0
  ```

  Negative values indicate an error. Zero and positive values pass this check.

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5TBAget_title

  Purpose: Read the table title

  </details>

  **C implementation:** [H5TB.c:2820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=en#line-2820)

  Source: [H5TB.c:2808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=en#line-2808) · [H5TBpublic.h:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TBpublic.h&lang=en#line-705) · [LMX adapter: document.lm2:106942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106942)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_922e0df6f22b67f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\table\H5TBdelete_field`](../../docs/core_catalog/bindings/document.lm2#L106527)

  -------------------------------------------------------------------------- H5TBdelete_field() deletes a field named `field_name` from the table `dset_name.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5TBdelete_field`](../../docs/core_catalog/bindings/document.lm2#L106527):**

  ```lm2
  document\table\hdf5\H5TBdelete_field(input_loc_id input_dset_name input_field_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------- H5TBdelete_field() deletes a field named `field_name` from the table `dset_name.`

  Note: this function requires the table to be re-created and rewritten in its entirety, and this can result in some unused space in the file, and can also take a great deal of time if the table is large.

  -------------------------------------------------------------------------
  Function: H5TBdelete_field

  Purpose: Deletes a field

  </details>

  **C implementation:** [H5TB.c:2362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=en#line-2362)

  Source: [H5TB.c:2350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=en#line-2350) · [H5TBpublic.h:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TBpublic.h&lang=en#line-676) · [LMX adapter: document.lm2:106512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106512)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b5aebd550a1f3dde).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\table\H5TBget_field_info`](../../docs/core_catalog/bindings/document.lm2#L106507)

  -------------------------------------------------------------------------- H5TBget_field_info() gets information about a dataset named `dset_name` attached to the object specified by the identifier `loc_id.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5TBget_field_info`](../../docs/core_catalog/bindings/document.lm2#L106507):**

  ```lm2
  document\table\hdf5\H5TBget_field_info(input_loc_id input_dset_name input_field_names input_field_sizes input_field_offsets input_type_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5TBget_field_info

  Purpose: Get information about fields

  </details>

  **C implementation:** [H5TB.c:2989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=en#line-2989)

  Source: [H5TB.c:2977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=en#line-2977) · [H5TBpublic.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TBpublic.h&lang=en#line-493) · [LMX adapter: document.lm2:106483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106483)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e449f75908d025a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\table\H5TBget_table_info`](../../docs/core_catalog/bindings/document.lm2#L106911)

  -------------------------------------------------------------------------- H5TBget_table_info() retrieves the table dimensions from a dataset named `dset_name` attached to the object specified by the identifier `loc_id.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5TBget_table_info`](../../docs/core_catalog/bindings/document.lm2#L106911):**

  ```lm2
  document\table\hdf5\H5TBget_table_info(input_loc_id input_dset_name input_nfields input_nrecords)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5TBget_table_info

  Purpose: Gets the number of records and fields of a table

  </details>

  **C implementation:** [H5TB.c:2908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=en#line-2908)

  Source: [H5TB.c:2896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=en#line-2896) · [H5TBpublic.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TBpublic.h&lang=en#line-472) · [LMX adapter: document.lm2:106896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106896)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c9e6b3eaf3ba7654).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\table\H5TBinsert_field`](../../docs/core_catalog/bindings/document.lm2#L106555)

  -------------------------------------------------------------------------- H5TBinsert_field() inserts a new field named `field_name` into the table `dset_name.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5TBinsert_field`](../../docs/core_catalog/bindings/document.lm2#L106555):**

  ```lm2
  document\table\hdf5\H5TBinsert_field(input_loc_id input_dset_name input_field_name input_field_type input_position input_fill_data input_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------- H5TBinsert_field() inserts a new field named `field_name` into the table `dset_name.`

  Note: this function requires the table to be re-created and rewritten in its entirety, and this can result in some unused space in the file, and can also take a great deal of time if the table is large.

  -------------------------------------------------------------------------
  Function: H5TBinsert_field

  Purpose: Inserts a field

  </details>

  **C implementation:** [H5TB.c:1940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=en#line-1940)

  Source: [H5TB.c:1928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=en#line-1928) · [H5TBpublic.h:647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TBpublic.h&lang=en#line-647) · [LMX adapter: document.lm2:106532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106532)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_62b79a00ec5250d1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\table\H5TBread_fields_index`](../../docs/core_catalog/bindings/document.lm2#L106697)

  -------------------------------------------------------------------------- field_index array.) fields to read H5TBread_fields_index() reads the fields identified by `field_index` from a dataset named `dset_name` attached to the object specified by the identifier `loc_id.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5TBread_fields_index`](../../docs/core_catalog/bindings/document.lm2#L106697):**

  ```lm2
  document\table\hdf5\H5TBread_fields_index(input_loc_id input_dset_name input_nfields input_field_index input_start input_nrecords input_type_size input_field_offset input_dst_sizes input_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  type_size can be obtained with `sizeof`(), if the data is
  stored in a predefined C struct. Otherwise, it can be obtained
  by calling H5TBget_field_info() if not already known.

  -------------------------------------------------------------------------
  Function: H5TBread_fields_index

  Purpose: Reads fields

  </details>

  **C implementation:** [H5TB.c:1005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=en#line-1005)

  Source: [H5TB.c:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=en#line-993) · [H5TBpublic.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TBpublic.h&lang=en#line-392) · [LMX adapter: document.lm2:106669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106669)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6aaf18747b6e8cbf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\table\H5TBread_fields_name`](../../docs/core_catalog/bindings/document.lm2#L106586)

  -------------------------------------------------------------------------- H5TBread_fields_name() reads the fields identified by `field_names` from a dataset named `dset_name` attached to the object specified by the identifier `loc_id.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5TBread_fields_name`](../../docs/core_catalog/bindings/document.lm2#L106586):**

  ```lm2
  document\table\hdf5\H5TBread_fields_name(input_loc_id input_dset_name input_field_names input_start input_nrecords input_type_size input_field_offset input_dst_sizes input_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  type_size can be obtained with `sizeof`(), if the data is
  stored in a predefined C struct. Otherwise, it can be obtained
  by calling H5TBget_field_info() if not already known.

  -------------------------------------------------------------------------
  Function: H5TBread_fields_name

  Purpose: Reads fields

  </details>

  **C implementation:** [H5TB.c:852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=en#line-852)

  Source: [H5TB.c:840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=en#line-840) · [H5TBpublic.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TBpublic.h&lang=en#line-358) · [LMX adapter: document.lm2:106560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106560)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e8fd141e0202b2ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\table\H5TBread_records`](../../docs/core_catalog/bindings/document.lm2#L106863)

  -------------------------------------------------------------------------- H5TBread_records() reads some records identified from a dataset named `dset_name` attached to the object specified by the identifier `loc_id.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5TBread_records`](../../docs/core_catalog/bindings/document.lm2#L106863):**

  ```lm2
  document\table\hdf5\H5TBread_records(input_loc_id input_dset_name input_start input_nrecords input_type_size input_dst_offset input_dst_sizes input_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  type_size can be obtained with `sizeof`(), if the data is
  stored in a predefined C struct. Otherwise, it can be obtained
  by calling H5TBget_field_info() if not already known.

  -------------------------------------------------------------------------
  Function: H5TBread_records

  Purpose: Reads records

  </details>

  **C implementation:** [H5TB.c:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=en#line-790)

  Source: [H5TB.c:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=en#line-778) · [H5TBpublic.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TBpublic.h&lang=en#line-431) · [LMX adapter: document.lm2:106839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106839)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_62bcf05ec8209220).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\table\H5TBread_table`](../../docs/core_catalog/bindings/document.lm2#L106937)

  -------------------------------------------------------------------------- H5TBread_table() reads a table named dset_name attached to the object specified by the identifier `loc_id.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5TBread_table`](../../docs/core_catalog/bindings/document.lm2#L106937):**

  ```lm2
  document\table\hdf5\H5TBread_table(input_loc_id input_dset_name input_dst_size input_dst_offset input_dst_sizes input_dst_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  dst_size can be obtained with `sizeof`(), if the data is
  stored in a predefined C struct. Otherwise, it can be obtained
  by calling H5TBget_field_info() if not already known.

  -------------------------------------------------------------------------
  Function: H5TBread_table

  Purpose: Reads a table

  </details>

  **C implementation:** [H5TB.c:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=en#line-721)

  Source: [H5TB.c:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=en#line-709) · [H5TBpublic.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TBpublic.h&lang=en#line-327) · [LMX adapter: document.lm2:106916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106916)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d9610425e9a03995).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

<a id="purpose-writing"></a>
## Writing data

Overwriting records preserves table structure and replaces data from a specified index. Field-only writes take field names or indexes and the corresponding buffer layout.

| Arguments | Meaning and use |
| --- | --- |
| `loc_id`, `dset_name` | The HDF5 location, table name and title. Suffixes 1/2/3 distinguish source tables and the merged result. |
| `start`, `nrecords`, `nfields`, `field_names`, `field_index` | A 0-based starting record, record count and selected fields. Select fields by names or indices; position identifies where to insert a new field. |
| `type_size`, `dst_sizes`, `field_offset` | The in-memory record layout: total size, field byte offsets/sizes and datatypes. It maps records in buf to table fields. |
| `buf` | Record data: read fills the buffer, while write/append takes its contents. Fill_data supplies fill values; chunk_size and compress configure new-table storage. |

- [`document\table\H5TBwrite_records`](../../docs/core_catalog/bindings/document.lm2#L106807)

  -------------------------------------------------------------------------- H5TBwrite_records() overwrites records starting at the zero index position start of the table named `dset_name` attached to the object specified by the identifier `loc_id.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments: Uses memory offsets

  -------------------------------------------------------------------------

  **Call shape [`H5TBwrite_records`](../../docs/core_catalog/bindings/document.lm2#L106807):**

  ```lm2
  document\table\hdf5\H5TBwrite_records(input_loc_id input_dset_name input_start input_nrecords input_type_size input_field_offset input_dst_sizes input_buf)
  ```

  <a id="worked-capi_9075c7fb5f39c955"></a>
  **LMX example · `H5TBwrite_records`**

  Check the HDF5 status after `H5TBwrite_records`.

  ```lm2
  document\table\hdf5\H5HL_DLL_herr_t: status := document\table\hdf5\H5TBwrite_records(loc_id dset_name start nrecords type_size field_offset dst_sizes buf)
  int: failed := status < 0
  ```

  Negative values indicate an error. Zero and positive values pass this check.

  <details>
  <summary>Details from the library documentation</summary>

  type_size can be obtained with `sizeof`(), if the data is
  stored in a predefined C struct. Otherwise, it can be obtained
  by calling H5TBget_field_info() if not already known.

  -------------------------------------------------------------------------
  Function: H5TBwrite_records

  Purpose: Writes records

  </details>

  **C implementation:** [H5TB.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=en#line-313)

  Source: [H5TB.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=en#line-301) · [H5TBpublic.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TBpublic.h&lang=en#line-213) · [LMX adapter: document.lm2:106782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106782)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9075c7fb5f39c955).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\table\H5TBwrite_fields_index`](../../docs/core_catalog/bindings/document.lm2#L106731)

  -------------------------------------------------------------------------- field_index array. H5TBwrite_fields_index() overwrites one or several fields specified by `field_index` with a buffer `buf` from a dataset named `dset_name` attached to the object specified by the identifier `loc_id.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments: Uses memory offsets

  -------------------------------------------------------------------------

  **Call shape [`H5TBwrite_fields_index`](../../docs/core_catalog/bindings/document.lm2#L106731):**

  ```lm2
  document\table\hdf5\H5TBwrite_fields_index(input_loc_id input_dset_name input_nfields input_field_index input_start input_nrecords input_type_size input_field_offset input_dst_sizes input_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  type_size can be obtained with `sizeof`(), if the data is
  stored in a predefined C struct. Otherwise, it can be obtained
  by calling H5TBget_field_info() if not already known.

  -------------------------------------------------------------------------
  Function: H5TBwrite_fields_index

  Purpose: Writes fields

  </details>

  **C implementation:** [H5TB.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=en#line-560)

  Source: [H5TB.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=en#line-548) · [H5TBpublic.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TBpublic.h&lang=en#line-281) · [LMX adapter: document.lm2:106702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106702)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e313e7de1973f7b3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\table\H5TBwrite_fields_name`](../../docs/core_catalog/bindings/document.lm2#L106618)

  -------------------------------------------------------------------------- H5TBwrite_fields_name() overwrites one or several fields specified by `field_names` with data in `buf` from a dataset named `dset_name` attached to the object specified by the identifier `loc_id.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5TBwrite_fields_name`](../../docs/core_catalog/bindings/document.lm2#L106618):**

  ```lm2
  document\table\hdf5\H5TBwrite_fields_name(input_loc_id input_dset_name input_field_names input_start input_nrecords input_type_size input_field_offset input_dst_sizes input_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  type_size can be obtained with `sizeof`(), if the data is
  stored in a predefined C struct. Otherwise, it can be obtained
  by calling H5TBget_field_info() if not already known.

  -------------------------------------------------------------------------
  Function: H5TBwrite_fields_name

  Purpose: Writes fields

  </details>

  **C implementation:** [H5TB.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=en#line-401)

  Source: [H5TB.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=en#line-389) · [H5TBpublic.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TBpublic.h&lang=en#line-246) · [LMX adapter: document.lm2:106591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106591)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_83cc1476aa59ffaf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

<a id="purpose-configuration"></a>
## Creating and modifying records

Creation defines fields and initial records. Appending, insertion and deletion change the record sequence; combining builds a table from two sources.

| Arguments | Meaning and use |
| --- | --- |
| `loc_id`, `dset_name`, `dset_name1`, `dset_name2`, `loc_id1`, `loc_id2`, `dset_name3`, `table_title` | The HDF5 location, table name and title. Suffixes 1/2/3 distinguish source tables and the merged result. |
| `nrecords`, `start`, `start1`, `start2`, `nfields`, `field_names` | A 0-based starting record, record count and selected fields. Select fields by names or indices; position identifies where to insert a new field. |
| `type_size`, `dst_sizes`, `field_offset`, `dst_size`, `dst_offset`, `field_types` | The in-memory record layout: total size, field byte offsets/sizes and datatypes. It maps records in buf to table fields. |
| `buf`, `fill_data`, `chunk_size`, `compress` | Record data: read fills the buffer, while write/append takes its contents. Fill_data supplies fill values; chunk_size and compress configure new-table storage. |

- [`document\table\H5TBadd_records_from`](../../docs/core_catalog/bindings/document.lm2#L106777)

  -------------------------------------------------------------------------- H5TBadd_records_from() adds records from a dataset named dset_name1 to a dataset named `dset_name2.` Both tables are attached to the object specified by the identifier loc_id.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5TBadd_records_from`](../../docs/core_catalog/bindings/document.lm2#L106777):**

  ```lm2
  document\table\hdf5\H5TBadd_records_from(input_loc_id input_dset_name1 input_start1 input_nrecords input_dset_name2 input_start2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5TBadd_records_from

  Purpose: Add records from first table to second table

  </details>

  **C implementation:** [H5TB.c:1463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=en#line-1463)

  Source: [H5TB.c:1451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=en#line-1451) · [H5TBpublic.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TBpublic.h&lang=en#line-590) · [LMX adapter: document.lm2:106757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106757)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4e8afa64ba4396b9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\table\H5TBappend_records`](../../docs/core_catalog/bindings/document.lm2#L106891)

  -------------------------------------------------------------------------- H5TBappend_records() adds records to the end of the table named `dset_name` attached to the object specified by the identifier `loc_id.` The dataset is extended to hold the new records.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments: Uses memory offsets

  -------------------------------------------------------------------------

  **Call shape [`H5TBappend_records`](../../docs/core_catalog/bindings/document.lm2#L106891):**

  ```lm2
  document\table\hdf5\H5TBappend_records(input_loc_id input_dset_name input_nrecords input_type_size input_field_offset input_dst_sizes input_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  type_size can be obtained with `sizeof`(), if the data is
  stored in a predefined C struct. Otherwise, it can be obtained
  by calling H5TBget_field_info() if not already known.

  -------------------------------------------------------------------------
  Function: H5TBappend_records

  Purpose: Appends records to a table

  </details>

  **C implementation:** [H5TB.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=en#line-252)

  Source: [H5TB.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=en#line-240) · [H5TBpublic.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TBpublic.h&lang=en#line-181) · [LMX adapter: document.lm2:106868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106868)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_62f4506d51860708).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\table\H5TBcombine_tables`](../../docs/core_catalog/bindings/document.lm2#L106642)

  -------------------------------------------------------------------------- H5TBcombine_tables() combines records from two datasets named dset_name1 and `dset_name2`, to a new table named dset_name3. These tables can be located on different files, identified by `loc_id1` and `loc_id2` (identifiers obtained with H5Fcreate()). They can also be located on the same file. In this case one uses the same identifier for both parameters loc_id1 and `loc_id2.` If two files are used, the third table is written in the first file.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5TBcombine_tables`](../../docs/core_catalog/bindings/document.lm2#L106642):**

  ```lm2
  document\table\hdf5\H5TBcombine_tables(input_loc_id1 input_dset_name1 input_loc_id2 input_dset_name2 input_dset_name3)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5TBcombine_tables

  Purpose: Combine records from two tables into a third

  </details>

  **C implementation:** [H5TB.c:1588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=en#line-1588)

  Source: [H5TB.c:1576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=en#line-1576) · [H5TBpublic.h:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TBpublic.h&lang=en#line-617) · [LMX adapter: document.lm2:106623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106623)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_075453d797ecb596).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\table\H5TBdelete_record`](../../docs/core_catalog/bindings/document.lm2#L106752)

  -------------------------------------------------------------------------- H5TBdelete_record() deletes nrecords number of records starting from `start` from the middle of the table `dset_name` ("pulling up" all the records after it).

  **Result:** \herr_t

  Success: 0, Failure: -1

  -------------------------------------------------------------------------

  **Call shape [`H5TBdelete_record`](../../docs/core_catalog/bindings/document.lm2#L106752):**

  ```lm2
  document\table\hdf5\H5TBdelete_record(input_loc_id input_dset_name input_start input_nrecords)
  ```

  <a id="worked-capi_14386abbf30561c6"></a>
  **LMX example · `H5TBdelete_record`**

  Check the HDF5 status after `H5TBdelete_record`.

  ```lm2
  document\table\hdf5\H5HL_DLL_herr_t: status := document\table\hdf5\H5TBdelete_record(loc_id dset_name start nrecords)
  int: failed := status < 0
  ```

  Negative values indicate an error. Zero and positive values pass this check.

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5TBdelete_record

  Purpose: Delete records from middle of table ("pulling up" all the records after it)

  </details>

  **C implementation:** [H5TB.c:1157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=en#line-1157)

  Source: [H5TB.c:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=en#line-1147) · [H5TBpublic.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TBpublic.h&lang=en#line-536) · [LMX adapter: document.lm2:106736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106736)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_14386abbf30561c6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\table\H5TBinsert_record`](../../docs/core_catalog/bindings/document.lm2#L106835)

  -------------------------------------------------------------------------- H5TBinsert_record() inserts records into the middle of the table ("pushing down" all the records after it)

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments: Uses memory offsets

  -------------------------------------------------------------------------

  **Call shape [`H5TBinsert_record`](../../docs/core_catalog/bindings/document.lm2#L106835):**

  ```lm2
  document\table\hdf5\H5TBinsert_record(input_loc_id input_dset_name input_start input_nrecords input_dst_size input_dst_offset input_dst_sizes input_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  dst_size can be obtained with `sizeof`() if the predefined C
  structure is available, otherwise, use H5Tget_size() on the
  compound datatype.

  -------------------------------------------------------------------------
  Function: H5TBinsert_record

  Purpose: Inserts records into middle of table ("pushing down" all the records after it)

  </details>

  **C implementation:** [H5TB.c:1315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=en#line-1315)

  Source: [H5TB.c:1303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=en#line-1303) · [H5TBpublic.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TBpublic.h&lang=en#line-557) · [LMX adapter: document.lm2:106812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106812)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_22f3e9d5099115f0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\table\H5TBmake_table`](../../docs/core_catalog/bindings/document.lm2#L106478)

  -------------------------------------------------------------------------- H5TBmake_table() creates and writes a dataset named dset_name attached to the object specified by the identifier loc_id.

  **Result:** \herr_t

  Success: 0, Failure: -1
  -------------------------------------------------------------------------

  **Call shape [`H5TBmake_table`](../../docs/core_catalog/bindings/document.lm2#L106478):**

  ```lm2
  document\table\hdf5\H5TBmake_table(input_table_title input_loc_id input_dset_name input_nfields input_nrecords input_type_size input_field_names input_field_offset input_field_types input_chunk_size input_fill_data input_compress input_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  type_size can be obtained with `sizeof`(), if the data is
  stored in a predefined C struct.  Otherwise, `type_size` should
  be calculated based on the highest offset in `field_offset`, the
  size of its corresponding datatype in `field_types`, and any
  padding bytes desired after that field.

  -------------------------------------------------------------------------
  Function:    H5TBmake_table

  Purpose:     Make a table

  </details>

  **C implementation:** [H5TB.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=en#line-47)

  Source: [H5TB.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=en#line-38) · [H5TBpublic.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TBpublic.h&lang=en#line-130) · [LMX adapter: document.lm2:106444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106444)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_30f69b296f4d21c5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

[All operator groups](../operators.en.md)
