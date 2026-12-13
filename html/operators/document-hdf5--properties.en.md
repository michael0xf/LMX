# Access and storage properties

Access and storage properties — the HDF5 library.

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\hdf5`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| HDF5 | [Help](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L40337) | Reading and writing hierarchical datasets, multidimensional arrays and metadata. |

<a id="purpose-properties"></a>
## Access and storage properties

A property list configures creation, access or data transfer. Choose its class, set options and pass it to the matching operation; chunks, filters and caches control different aspects of storage.

### Sequential packet tables

| Arguments | Meaning and use |
| --- | --- |
| `table_id`, `loc_id` | An open HDF5 object ID. Loc_id supplies the object relative to which a name is resolved; other IDs directly select a file, dataset, attribute or group. |
| `dset_name` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `dtype_id` | A datatype ID. Mem_type_id describes the in-memory representation separately from a dataset’s stored datatype. |
| `plist_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `table_id`, `nrecords`, `data`, `pt_index`, `chunk_size`, `start`, `buff`, `bufflen` | Packet table, starting record and record count to transfer. The buffer holds records; chunk_size and compression configure storage at creation. |

- [`document\hdf5\H5PTappend`](../../docs/core_catalog/bindings/document.lm2#L56215)

  -------------------------------------------------------------------------- The H5PTappend() writes `nrecords` packets to the end of a packet table specified by `table_id.` `data` is a buffer containing the data to be written. For a packet table holding fixed-length packets, this data should be in the packet table's datatype. For a variable-length packet table, the data should be in the form of #hvl_t structs.

  **Result:** \herr_t

  Success: SUCCEED, Failure: FAIL
  -------------------------------------------------------------------------

  **Call shape [`H5PTappend`](../../docs/core_catalog/bindings/document.lm2#L56215):**

  ```lm2
  document\hdf5\hdf5\H5PTappend(input_table_id input_nrecords input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5PTappend

  Purpose: Appends packets to the end of a packet table

  </details>

  **C implementation:** [H5PT.c:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=en#line-462)

  Source: [H5PT.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=en#line-453) · [H5PTpublic.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PTpublic.h&lang=en#line-249) · [LMX adapter: document.lm2:56200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56200)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_835dbd6858c147e0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTclose`](../../docs/core_catalog/bindings/document.lm2#L43976)

  -------------------------------------------------------------------------- The H5PTclose() ends access to a packet table specified by `table_id.`

  **Result:** \herr_t

  Success: SUCCEED, Failure: FAIL
  -------------------------------------------------------------------------

  **Call shape [`H5PTclose`](../../docs/core_catalog/bindings/document.lm2#L43976):**

  ```lm2
  document\hdf5\hdf5\H5PTclose(input_table_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5PTclose

  Purpose: Closes a table (i.e. cleans up all open resources used by a
  table).

  </details>

  **C implementation:** [H5PT.c:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=en#line-418)

  Source: [H5PT.c:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=en#line-408) · [H5PTpublic.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PTpublic.h&lang=en#line-183) · [LMX adapter: document.lm2:43967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43967)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_29d5ba0ef8a4076f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTcreate`](../../docs/core_catalog/bindings/document.lm2#L50574)

  -------------------------------------------------------------------------- The H5PTcreate() creates and opens a packet table named dset_name attached to the object specified by the identifier `loc_id.` The created packet table should be closed with H5PTclose(), eventually.

  **Result:** Returns an identifier for the new packet table or
  #H5I_INVALID_HID on error.

  Success: table ID, Failure: FAIL
  -------------------------------------------------------------------------

  **Call shape [`H5PTcreate`](../../docs/core_catalog/bindings/document.lm2#L50574):**

  ```lm2
  document\hdf5\hdf5\H5PTcreate(input_loc_id input_dset_name input_dtype_id input_chunk_size input_plist_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The datatype, `dtype_id`, may specify any datatype, including
  variable-length data.  If `dtype_id` specifies a compound
  datatype, one or more fields in that compound type may be
  variable-length.

  chunk_size is the size in number of table entries per chunk.
  Packet table datasets use HDF5 chunked storage
  to allow them to grow. This value allows the user
  to set the size of a chunk. The chunk size affects
  performance.

  -------------------------------------------------------------------------
  Function:    H5PTcreate

  Purpose:     Creates a dataset containing a table and returns the Identifier
  of the table. (Copied mostly from H5PTcreate_fl)

  This function does not handle fill data
  currently.  Fill data is not necessary because the
  table is initially of size 0.

  since: 1.10.0 and 1.8.17

  </details>

  **C implementation:** [H5PT.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=en#line-56)

  Source: [H5PT.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=en#line-42) · [H5PTpublic.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PTpublic.h&lang=en#line-122) · [LMX adapter: document.lm2:50555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50555)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6ceb8cce54449c46).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTcreate_fl`](../../docs/core_catalog/bindings/document.lm2#L50595)

  This function may be removed from the packet table in release 1.8.19.

  **Result:** Success: table ID, Failure: Negative

  -------------------------------------------------------------------------

  **Call shape [`H5PTcreate_fl`](../../docs/core_catalog/bindings/document.lm2#L50595):**

  ```lm2
  document\hdf5\hdf5\H5PTcreate_fl(input_loc_id input_dset_name input_dtype_id input_chunk_size input_compression)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5PTcreate_fl

  Purpose:     Creates a dataset containing a table and returns the
  identifier of the table.

  This function does not handle fill data
  currently.  Fill data is not necessary because the
  table is initially of size 0.

  </details>

  **C implementation:** [H5PT.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=en#line-169)

  Source: [H5PT.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=en#line-153) · [H5PTpublic.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PTpublic.h&lang=en#line-241) · [LMX adapter: document.lm2:50579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50579)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e512d6430de51e7c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTcreate_index`](../../docs/core_catalog/bindings/document.lm2#L43987)

  -------------------------------------------------------------------------- Each packet table keeps an index of the "current" packet so that `get_next` can iterate through the packets in order. H5PTcreate_index() initializes a packet table's index, and should be called before using `get_next.` The index must be initialized every time a packet table is created or opened; this information is lost when the packet table is closed.

  **Result:** \herr_t

  Success: SUCCEED, Failure: FAIL
  -------------------------------------------------------------------------

  **Call shape [`H5PTcreate_index`](../../docs/core_catalog/bindings/document.lm2#L43987):**

  ```lm2
  document\hdf5\hdf5\H5PTcreate_index(input_table_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5PTcreate_index, H5PTset_index, H5PTget_index

  Purpose: Resets, sets, and gets the current record index for a packet table

  </details>

  **C implementation:** [H5PT.c:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=en#line-616)

  Source: [H5PT.c:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=en#line-607) · [H5PTpublic.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PTpublic.h&lang=en#line-445) · [LMX adapter: document.lm2:43967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43967)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_eb2287b39ef6be12).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTfree_vlen_buff`](../../docs/core_catalog/bindings/document.lm2#L56251)

  -------------------------------------------------------------------------- When variable-length packets are read, memory is automatically allocated to hold them, and must be freed. H5PTfree_vlen_buff() frees this memory, and should be called whenever packets are read from a variable-length packet table.

  **Result:** \herr_t

  Success: SUCCEED, Failure: FAIL
  -2 if memory was reclaimed but another error occurred
  -------------------------------------------------------------------------

  **Call shape [`H5PTfree_vlen_buff`](../../docs/core_catalog/bindings/document.lm2#L56251):**

  ```lm2
  document\hdf5\hdf5\H5PTfree_vlen_buff(input_table_id input_bufflen input_buff)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  1.10.0 and 1.8.17 Function re-introduced.
  Function had been removed in 1.8.3.

  -------------------------------------------------------------------------
  Function: H5PTfree_vlen_buff

  Purpose: Frees memory used when reading from a variable length packet
  table.

  </details>

  **C implementation:** [H5PT.c:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=en#line-752)

  Source: [H5PT.c:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=en#line-740) · [H5PTpublic.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PTpublic.h&lang=en#line-511) · [LMX adapter: document.lm2:56237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56237)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a118c06844c68da0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTget_dataset`](../../docs/core_catalog/bindings/document.lm2#L44020)

  -------------------------------------------------------------------------- The H5PTget_dataset() returns the identifier of the dataset storing the packet table `table_id.` This dataset identifier will be closed by H5PTclose().

  **Result:** Returns a dataset identifier or H5I_INVALID_HID on error.

  SUCCEED/FAIL
  -------------------------------------------------------------------------

  **Call shape [`H5PTget_dataset`](../../docs/core_catalog/bindings/document.lm2#L44020):**

  ```lm2
  document\hdf5\hdf5\H5PTget_dataset(input_table_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5PTget_dataset

  Purpose:     Returns the backend dataset of this packet table

  since: 1.10.0 and 1.8.17

  </details>

  **C implementation:** [H5PT.c:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=en#line-799)

  Source: [H5PT.c:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=en#line-790) · [H5PTpublic.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PTpublic.h&lang=en#line-400) · [LMX adapter: document.lm2:44010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44010)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_060ecd13586b5ad6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTget_index`](../../docs/core_catalog/bindings/document.lm2#L54765)

  -------------------------------------------------------------------------- The H5PTget_index() returns the current record index pt_index for the table identified by `table_id.`

  **Result:** \herr_t

  **Call shape [`H5PTget_index`](../../docs/core_catalog/bindings/document.lm2#L54765):**

  ```lm2
  document\hdf5\hdf5\H5PTget_index(input_table_id input_pt_index)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.8.0

  </details>

  **C implementation:** [H5PT.c:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=en#line-640)

  Source: [H5PTpublic.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PTpublic.h&lang=en#line-485) · [LMX adapter: document.lm2:54755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54755) · [H5PTpublic.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PTpublic.h&lang=en#line-502) · [LMX adapter: document.lm2:54755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54755)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_39ffe14d22c7fb1f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTget_next`](../../docs/core_catalog/bindings/document.lm2#L56270)

  -------------------------------------------------------------------------- The H5PTget_next() reads `nrecords` packets starting with the "current index" from a packet table specified by `table_id.` The packet table's index is set and reset with H5PTset_index() and H5PTcreate_index(). `data` is a buffer into which the data should be read.

  **Result:** \herr_t

  Success: SUCCEED, Failure: FAIL
  -------------------------------------------------------------------------

  **Call shape [`H5PTget_next`](../../docs/core_catalog/bindings/document.lm2#L56270):**

  ```lm2
  document\hdf5\hdf5\H5PTget_next(input_table_id input_nrecords input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  For a packet table holding variable-length records, the data
  returned in the buffer will be in form of a #hvl_t struct
  containing the length of the data and a pointer to it in memory.
  The memory used by this data must be freed using H5PTfree_vlen_buff().

  -------------------------------------------------------------------------
  Function: H5PTget_next

  Purpose: Reads packets starting at the current index and updates
  that index

  </details>

  **C implementation:** [H5PT.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=en#line-502)

  Source: [H5PT.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=en#line-492) · [H5PTpublic.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PTpublic.h&lang=en#line-276) · [LMX adapter: document.lm2:56255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56255)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0eb804ddb6982b62).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTget_num_packets`](../../docs/core_catalog/bindings/document.lm2#L54751)

  -------------------------------------------------------------------------- The H5PTget_num_packets() returns by reference the number of packets in a packet table specified by `table_id.`

  **Result:** \herr_t

  Success: SUCCEED, Failure: FAIL
  -------------------------------------------------------------------------

  **Call shape [`H5PTget_num_packets`](../../docs/core_catalog/bindings/document.lm2#L54751):**

  ```lm2
  document\hdf5\hdf5\H5PTget_num_packets(input_table_id input_nrecords)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5PTget_num_packets

  Purpose: Returns by reference the number of packets in the packet table

  </details>

  **C implementation:** [H5PT.c:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=en#line-667)

  Source: [H5PT.c:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=en#line-658) · [H5PTpublic.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PTpublic.h&lang=en#line-334) · [LMX adapter: document.lm2:54740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54740)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1e5fbf7fddd529f3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTget_type`](../../docs/core_catalog/bindings/document.lm2#L44030)

  -------------------------------------------------------------------------- The H5PTget_type() returns the identifier of the datatype used by the packet table `table_id.` This datatype identifier will be closed by H5PTclose().

  **Result:** Returns a datatype identifier or H5I_INVALID_HID on error.

  Success: datatype ID, Failure: H5I_INVALID_HID
  -------------------------------------------------------------------------

  **Call shape [`H5PTget_type`](../../docs/core_catalog/bindings/document.lm2#L44030):**

  ```lm2
  document\hdf5\hdf5\H5PTget_type(input_table_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5PTget_type

  Purpose:     Returns the backend type of this packet table

  since: 1.10.0 and 1.8.17

  </details>

  **C implementation:** [H5PT.c:824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=en#line-824)

  Source: [H5PT.c:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=en#line-815) · [H5PTpublic.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PTpublic.h&lang=en#line-419) · [LMX adapter: document.lm2:44010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44010)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fd72b182cd3371e1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTis_valid`](../../docs/core_catalog/bindings/document.lm2#L43996)

  -------------------------------------------------------------------------- The H5PTis_valid() returns a non-negative value if table_id corresponds to an open packet table, and returns a negative value otherwise.

  **Result:** Returns a non-negative value if `table_id` is
  a valid packet table, otherwise returns a negative value.

  Success: SUCCEED, Failure: FAIL
  -------------------------------------------------------------------------

  **Call shape [`H5PTis_valid`](../../docs/core_catalog/bindings/document.lm2#L43996):**

  ```lm2
  document\hdf5\hdf5\H5PTis_valid(input_table_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5PTis_valid

  Purpose: Validates a table identifier

  </details>

  **C implementation:** [H5PT.c:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=en#line-693)

  Source: [H5PT.c:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=en#line-684) · [H5PTpublic.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PTpublic.h&lang=en#line-351) · [LMX adapter: document.lm2:43967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43967)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_749dae7362c62e9a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTis_varlen`](../../docs/core_catalog/bindings/document.lm2#L44006)

  -------------------------------------------------------------------------- The H5PTis_varlen() returns 1 (TRUE) if `table_id` is a packet table containing variable-length records. It returns 0 (FALSE) if `table_id` is a packet table containing fixed-length records. If `table_id` is not a packet table, a negative value is returned.

  **Result:** Returns 1 for a variable-length packet table,
  0 for fixed-length, or a negative value on error.

  True: 1, False: 0, Failure: FAIL
  -------------------------------------------------------------------------

  **Call shape [`H5PTis_varlen`](../../docs/core_catalog/bindings/document.lm2#L44006):**

  ```lm2
  document\hdf5\hdf5\H5PTis_varlen(input_table_id)
  ```

  <a id="worked-capi_83aabe3eacfc255a"></a>
  **LMX example · `H5PTis_varlen`**

  Check the HDF5 status after `H5PTis_varlen`.

  ```lm2
  document\hdf5\hdf5\H5HL_DLL_herr_t: status := document\hdf5\hdf5\H5PTis_varlen(table_id)
  int: failed := status < 0
  ```

  Negative values indicate an error. Zero and positive values pass this check.

  <details>
  <summary>Details from the library documentation</summary>

  1.10.0 and 1.8.17 Function re-introduced.
  Function had been removed in 1.8.3.

  -------------------------------------------------------------------------
  Function: H5PTis_varlen

  Purpose: Returns 1 if a table_id corresponds to a packet table of variable-
  length records or 0 for fixed-length records.

  </details>

  **C implementation:** [H5PT.c:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=en#line-712)

  Source: [H5PT.c:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=en#line-702) · [H5PTpublic.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PTpublic.h&lang=en#line-369) · [LMX adapter: document.lm2:43967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43967)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_83aabe3eacfc255a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTopen`](../../docs/core_catalog/bindings/document.lm2#L48173)

  -------------------------------------------------------------------------- H5PTopen() opens an existing packet table in the file or group specified by `loc_id.` `dset_name` is the name of the packet table and is used to identify it in the file. This function is used to open both fixed-length packet tables and variable-length packet tables. The packet table should later be closed with H5PTclose().

  **Result:** Returns an identifier for the packet table or
  #H5I_INVALID_HID on error.

  Success: table ID, Failure: Negative
  -------------------------------------------------------------------------

  **Call shape [`H5PTopen`](../../docs/core_catalog/bindings/document.lm2#L48173):**

  ```lm2
  document\hdf5\hdf5\H5PTopen(input_loc_id input_dset_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5PTopen

  Purpose: Opens a dataset containing a table and returns the Identifier
  of the table.

  </details>

  **C implementation:** [H5PT.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=en#line-271)

  Source: [H5PT.c:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=en#line-261) · [H5PTpublic.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PTpublic.h&lang=en#line-161) · [LMX adapter: document.lm2:48160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48160)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1013a9cb79f72a0a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTread_packets`](../../docs/core_catalog/bindings/document.lm2#L52729)

  -------------------------------------------------------------------------- The H5PTread_packets() reads `nrecords` packets starting at packet number `start` from a packet table specified by table_id. `data` is a buffer into which the data should be read.

  **Result:** \herr_t

  Success: SUCCEED, Failure: FAIL
  -------------------------------------------------------------------------

  **Call shape [`H5PTread_packets`](../../docs/core_catalog/bindings/document.lm2#L52729):**

  ```lm2
  document\hdf5\hdf5\H5PTread_packets(input_table_id input_start input_nrecords input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  For a packet table holding variable-length records, the data
  returned in the buffer will be in form of #hvl_t structs,
  each containing the length of the data and a pointer to it in
  memory. The memory used by this data must be freed using
  H5PTfree_vlen_buff().

  -------------------------------------------------------------------------
  Function: H5PTread_packets

  Purpose: Reads packets from anywhere in a packet table

  </details>

  **C implementation:** [H5PT.c:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=en#line-535)

  Source: [H5PT.c:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=en#line-526) · [H5PTpublic.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PTpublic.h&lang=en#line-302) · [LMX adapter: document.lm2:52713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52713)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9f8ca267378ebcfc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTset_index`](../../docs/core_catalog/bindings/document.lm2#L52529)

  -------------------------------------------------------------------------- Each packet table keeps an index of the "current" packet so that `get_next` can iterate through the packets in order. H5PTset_index() sets this index to point to a user-specified packet (the packets are zero-indexed).

  **Result:** \herr_t

  **Call shape [`H5PTset_index`](../../docs/core_catalog/bindings/document.lm2#L52529):**

  ```lm2
  document\hdf5\hdf5\H5PTset_index(input_table_id input_pt_index)
  ```

  **C implementation:** [H5PT.c:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=en#line-628)

  Source: [H5PTpublic.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PTpublic.h&lang=en#line-466) · [LMX adapter: document.lm2:52518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52518) · [H5PTpublic.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PTpublic.h&lang=en#line-483) · [LMX adapter: document.lm2:52518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52518)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d01a1fad9312396a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Driver selection and parallel access

| Arguments | Meaning and use |
| --- | --- |
| `fapl_id`, `plist_id`, `dxpl_id`, `lapl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `fa`, `fa_out`, `block_size`, `comm`, `info`, `xfer_mode`, `driver_config`, `config_ptr` | MPI communicator/Info, I/O mode and file-driver settings. Get variants return settings through the corresponding result, while set variants receive them. |

- [`document\hdf5\H5Pget_driver`](../../docs/core_catalog/bindings/document.lm2#L43563)

  {doc} tables/fileDriverLists.dox supported_file_driver_table </div>

  **Result:** Success:    A low-level driver ID which is the same ID
  used when the driver was set for the property
  list. The driver ID is only valid as long as
  the file driver remains registered.

  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Pget_driver`](../../docs/core_catalog/bindings/document.lm2#L43563):**

  ```lm2
  document\hdf5\hdf5\H5Pget_driver(input_plist_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This list does not include custom drivers that might be
  defined and registered by a user.

  The returned driver identifier is only valid as long as the
  file driver remains registered.

  -------------------------------------------------------------------------
  Function:    H5Pget_driver

  Purpose:    Return the ID of the low-level file driver.  PLIST_ID should
  be a file access property list.

  Note:    The ID returned should not be closed.

  since: 1.2.0

  </details>

  **C implementation:** [H5Pfapl.c:1462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-1462)

  Source: [H5Pfapl.c:1444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-1444) · [H5Ppublic.h:3486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3486) · [LMX adapter: document.lm2:43539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43539)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_13872409af45d138).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_driver_config_str`](../../docs/core_catalog/bindings/document.lm2#L54204)

  H5Pget_driver_config_str() retrieves a string representation of the configuration for the driver set on the given FAPL. The returned string can be used to configure the same driver in an identical way.

  **Result:** Returns the length of the driver configuration string on
  success (not including the NUL terminator). Returns negative
  on failure.

  Length of the driver configuration string on success (not
  including the NUL terminator)
  Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pget_driver_config_str`](../../docs/core_catalog/bindings/document.lm2#L54204):**

  ```lm2
  document\hdf5\hdf5\H5Pget_driver_config_str(input_fapl_id input_config_buf input_buf_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `config_buf` is NULL, the length of the driver configuration
  string is simply returned. The caller can then allocate a buffer
  of the appropriate size and call this routine again.

  -------------------------------------------------------------------------
  Function:    H5Pget_driver_config_str

  Purpose:     Retrieves a string representation of the configuration for
  the driver set on the given FAPL. The returned string can
  be used to configure the same driver in an identical way.

  `config_buf` may be NULL, in which case the length of the
  driver configuration string is simply returned. The caller
  can then allocate a buffer of the appropriate size and call
  this routine again.

  since: 1.14.0

  </details>

  **C implementation:** [H5Pfapl.c:1620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-1620)

  Source: [H5Pfapl.c:1601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-1601) · [H5Ppublic.h:3556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3556) · [LMX adapter: document.lm2:54190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54190)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_be7378db9d6e36d5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_driver_info`](../../docs/core_catalog/bindings/document.lm2#L43616)

  H5Pget_driver_info() returns a pointer to file driver-specific information for the low-level driver associated with the file access or data transfer property list `plist_id.`

  **Result:** Returns a pointer to a struct containing low-level driver
  information. Otherwise returns NULL. NULL is also returned if
  no driver-specific properties have been registered. No error
  is pushed on the stack in this case.

  Success:    Ptr to *uncopied* driver specific data
  structure if any.

  Failure:    NULL. Null is also returned if the driver has
  not registered any driver-specific properties
  although no error is pushed on the stack in
  this case.

  -------------------------------------------------------------------------

  **Call shape [`H5Pget_driver_info`](../../docs/core_catalog/bindings/document.lm2#L43616):**

  ```lm2
  document\hdf5\hdf5\H5Pget_driver_info(input_plist_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The pointer returned by this function points to an “uncopied”
  struct. Driver-specific versions of that struct are defined
  for each low-level driver in the relevant source code file
  H5FD*.c. For example, the struct used for the MULTI driver is
  H5FD_multi_fapl_t defined in H5FDmulti.c.

  If no driver-specific properties have been registered,
  H5Pget_driver_info() returns NULL.

  1.10.1 Return value was changed from \em void * to
  const \em void *.
  1.8.2 Function publicized in this release; previous releases
  described this function only in the virtual file driver
  documentation.

  -------------------------------------------------------------------------
  Function:    H5Pget_driver_info

  Purpose:    Returns a pointer directly to the file driver-specific
  information of a file access.

  note: H5Pget_driver_info() and H5Pset_driver() are used only when
  creating a virtual file driver (VFD) in the virtual file
  layer (VFL).

  since: 1.4.0

  </details>

  **C implementation:** [H5Pfapl.c:1534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-1534)

  Source: [H5Pfapl.c:1517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-1517) · [H5Ppublic.h:3516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3516) · [LMX adapter: document.lm2:43604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43604)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_04274cdf114a8d82).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_dxpl_mpio`](../../docs/core_catalog/bindings/document.lm2#L53538)

  H5Pget_dxpl_mpio() queries the data transfer mode currently set in the data transfer property list `dxpl_id.`

  **Result:** \herr_t

  **Call shape [`H5Pget_dxpl_mpio`](../../docs/core_catalog/bindings/document.lm2#L53538):**

  ```lm2
  document\hdf5\hdf5\H5Pget_dxpl_mpio(input_dxpl_id input_xfer_mode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Upon return, `xfer_mode` contains the data transfer mode, if it is
  non-null.

  H5Pget_dxpl_mpio() is not a collective function.

  since: 1.4.0

  </details>

  **C implementation:** [H5FDmpio.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.c&lang=en#line-584)

  Source: [H5FDmpio.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.h&lang=en#line-152) · [LMX adapter: document.lm2:53529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53529) · [H5FDmpio.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.h&lang=en#line-172) · [LMX adapter: document.lm2:53529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53529)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_334a063f44fa0b03).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_elink_fapl`](../../docs/core_catalog/bindings/document.lm2#L43260)

  ------------------------------------------------------------------------- Function: H5Pget_elink_fapl

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pget_elink_fapl`](../../docs/core_catalog/bindings/document.lm2#L43260):**

  ```lm2
  document\hdf5\hdf5\H5Pget_elink_fapl(input_lapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:	Gets the file access property list identifier that is
  set for link access property.

  </details>

  **C implementation:** [H5Plapl.c:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plapl.c&lang=en#line-1033)

  Source: [H5Plapl.c:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plapl.c&lang=en#line-1022) · [H5Ppublic.h:9437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-9437) · [LMX adapter: document.lm2:43252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43252)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_921d74ea0f5bc193).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_core`](../../docs/core_catalog/bindings/document.lm2#L55408)

  H5Pget_fapl_core() queries the #H5FD_CORE driver properties as set by H5Pset_fapl_core().

  **Result:** \herr_t

  **Call shape [`H5Pget_fapl_core`](../../docs/core_catalog/bindings/document.lm2#L55408):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_core(input_fapl_id input_increment input_backing_store)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.4.0

  </details>

  **C implementation:** [H5FDcore.c:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDcore.c&lang=en#line-620)

  Source: [H5FDcore.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDcore.h&lang=en#line-83) · [LMX adapter: document.lm2:55396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55396) · [H5FDcore.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDcore.h&lang=en#line-100) · [LMX adapter: document.lm2:55396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55396)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_aa2c1d25dc8b274a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_direct`](../../docs/core_catalog/bindings/document.lm2#L55500)

  H5Pget_fapl_direct() retrieves the required memory alignment (\p alignment), file system block size (`block_size`), and copy buffer size (`cbuf_size`) settings for the direct I/O driver, #H5FD_DIRECT, from the file access property list `fapl_id.`

  **Result:** \herr_t

  **Call shape [`H5Pget_fapl_direct`](../../docs/core_catalog/bindings/document.lm2#L55500):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_direct(input_fapl_id input_boundary input_block_size input_cbuf_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  See H5Pset_fapl_direct() for discussion of these values,
  requirements, and important considerations.

  since: 1.8.0

  </details>

  **C implementation:** [H5FDdirect.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdirect.c&lang=en#line-252)

  Source: [H5FDdirect.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdirect.h&lang=en#line-99) · [LMX adapter: document.lm2:55487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55487) · [H5FDdirect.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdirect.h&lang=en#line-121) · [LMX adapter: document.lm2:55487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55487)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_55fe0032cc343e6c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_family`](../../docs/core_catalog/bindings/document.lm2#L54824)

  H5Pget_fapl_family() returns file access property list for use with the family driver. This information is returned through the output parameters.

  **Result:** \herr_t

  **Call shape [`H5Pget_fapl_family`](../../docs/core_catalog/bindings/document.lm2#L54824):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_family(input_fapl_id input_memb_size input_memb_fapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.4.0

  </details>

  **C implementation:** [H5FDfamily.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDfamily.c&lang=en#line-373)

  Source: [H5FDfamily.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDfamily.h&lang=en#line-89) · [LMX adapter: document.lm2:54812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54812) · [H5FDfamily.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDfamily.h&lang=en#line-107) · [LMX adapter: document.lm2:54812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54812)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_49ecb019a4f817c3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_hdfs`](../../docs/core_catalog/bindings/document.lm2#L53413)

  H5Pget_fapl_hdfs() queries the #H5FD_HDFS driver properties as set by H5Pset_fapl_hdfs().

  **Result:** \herr_t

  **Call shape [`H5Pget_fapl_hdfs`](../../docs/core_catalog/bindings/document.lm2#L53413):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_hdfs(input_fapl_id input_fa_out)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.10.6

  </details>

  **C implementation:** [H5FDhdfs.c:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDhdfs.c&lang=en#line-610)

  Source: [H5FDhdfs.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDhdfs.h&lang=en#line-123) · [LMX adapter: document.lm2:53404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53404) · [H5FDhdfs.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDhdfs.h&lang=en#line-137) · [LMX adapter: document.lm2:53404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53404)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_33ea4a0b9e1bc21e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_ioc`](../../docs/core_catalog/bindings/document.lm2#L53444)

  H5Pget_fapl_ioc() queries the specified File Access Property List for #H5FD_IOC driver properties as set by H5Pset_fapl_ioc(). If the #H5FD_IOC driver has not been set on the File Access Property List, a default configuration is returned. An HDF5 application may use this functionality to manually configure the #H5FD_IOC driver by calling H5Pget_fapl_ioc() on a newly-created File Access Property List, adjusting the default values and then calling H5Pset_fapl_ioc() with the configured H5FD_ioc_config_t structure.

  **Result:** \herr_t

  SUCCEED/FAIL
  -------------------------------------------------------------------------

  **Call shape [`H5Pget_fapl_ioc`](../../docs/core_catalog/bindings/document.lm2#L53444):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_ioc(input_fapl_id input_config_out)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Pget_fapl_ioc

  Purpose:     Returns information about the IOC file access property
  list through the structure config_out.

  Will fail if config_out is received without pre-set valid
  magic and version information.

  since: 1.14.0

  </details>

  **C implementation:** [H5FDioc.c:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsubfiling%2FH5FDioc.c&lang=en#line-360)

  Source: [H5FDioc.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsubfiling%2FH5FDioc.c&lang=en#line-347) · [H5FDioc.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsubfiling%2FH5FDioc.h&lang=en#line-160) · [LMX adapter: document.lm2:53431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53431)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2681fd6bd430bea9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_mirror`](../../docs/core_catalog/bindings/document.lm2#L53511)

  H5Pget_fapl_mirror() queries the #H5FD_MIRROR driver properties as set by H5Pset_fapl_mirror().

  **Result:** \herr_t

  **Call shape [`H5Pget_fapl_mirror`](../../docs/core_catalog/bindings/document.lm2#L53511):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_mirror(input_fapl_id input_fa_out)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.10.7

  </details>

  **C implementation:** [H5FDmirror.c:1237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmirror.c&lang=en#line-1237)

  Source: [H5FDmirror.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmirror.h&lang=en#line-85) · [LMX adapter: document.lm2:53502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53502) · [H5FDmirror.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmirror.h&lang=en#line-99) · [LMX adapter: document.lm2:53502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53502)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_cc155812d86e124c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_mpio`](../../docs/core_catalog/bindings/document.lm2#L53962)

  If the file access property list is set to the #H5FD_MPIO driver, H5Pget_fapl_mpio() returns duplicates of the stored MPI communicator and Info object through the `comm` and `info` pointers, if those values are non-null.

  **Result:** \herr_t

  **Call shape [`H5Pget_fapl_mpio`](../../docs/core_catalog/bindings/document.lm2#L53962):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_mpio(input_fapl_id input_comm input_info)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Since the MPI communicator and Info object are duplicates of the
  stored information, future modifications to the access property list
  will not affect them. It is the responsibility of the application to
  free these objects.

  1.4.5 Handling of the MPI Communicator and Info object changed at
  this release. A duplicate of each of these is now stored in the
  property list instead of pointers to each.

  since: 1.4.0

  </details>

  **C implementation:** [H5FDmpio.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.c&lang=en#line-474)

  Source: [H5FDmpio.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.h&lang=en#line-103) · [LMX adapter: document.lm2:53950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53950) · [H5FDmpio.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.h&lang=en#line-129) · [LMX adapter: document.lm2:53950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53950)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8c36402371872c76).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_multi`](../../docs/core_catalog/bindings/document.lm2#L53497)

  H5Pget_fapl_multi() returns information about the multi-file access property list.

  **Result:** \herr_t

  **Call shape [`H5Pget_fapl_multi`](../../docs/core_catalog/bindings/document.lm2#L53497):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_multi(input_fapl_id input_memb_map input_memb_fapl input_memb_name input_memb_addr input_relax)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.4.0

  </details>

  **C implementation:** [H5FDmulti.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmulti.c&lang=en#line-326)

  Source: [H5FDmulti.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmulti.h&lang=en#line-166) · [LMX adapter: document.lm2:53479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53479) · [H5FDmulti.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmulti.h&lang=en#line-186) · [LMX adapter: document.lm2:53479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53479)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d240c1fee2ae0d17).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_onion`](../../docs/core_catalog/bindings/document.lm2#L53554)

  -------------------------------------------------------------------------- H5Pget_fapl_onion() retrieves the structure H5FD_onion_fapl_info_t from the file access property list that is set for the onion VFD driver.

  **Result:** \herr_t

  Success: Non-negative value (SUCCEED).
  Failure: Negative value (FAIL).
  -----------------------------------------------------------------------------

  **Call shape [`H5Pget_fapl_onion`](../../docs/core_catalog/bindings/document.lm2#L53554):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_onion(input_fapl_id input_fa_out)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -----------------------------------------------------------------------------
  Function:    H5Pget_fapl_onion

  Purpose:     Copy the Onion configuration information from the FAPL at
  `fapl_id` to the destination pointer `fa_out`.

  since: 1.14.0

  </details>

  **C implementation:** [H5FDonion.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDonion.c&lang=en#line-271)

  Source: [H5FDonion.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDonion.c&lang=en#line-260) · [H5FDonion.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDonion.h&lang=en#line-125) · [LMX adapter: document.lm2:53543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53543)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3a2fed2090cb8f5c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_ros3`](../../docs/core_catalog/bindings/document.lm2#L53567)

  **Result:** \herr_t

  **Call shape [`H5Pget_fapl_ros3`](../../docs/core_catalog/bindings/document.lm2#L53567):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_ros3(input_fapl_id input_fa_out)
  ```

  **C implementation:** [H5FDros3.c:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.c&lang=en#line-499)

  Source: [H5FDros3.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.h&lang=en#line-283) · [LMX adapter: document.lm2:53559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53559) · [H5FDros3.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.h&lang=en#line-292) · [LMX adapter: document.lm2:53559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53559)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9f307b3f5aae1e81).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_ros3_block_caching`](../../docs/core_catalog/bindings/document.lm2#L55482)

  ------------------------------------------------------------------------- Function: H5Pget_fapl_ros3_block_caching

  **Result:** \herr_t

  SUCCEED/FAIL
  -------------------------------------------------------------------------

  **Call shape [`H5Pget_fapl_ros3_block_caching`](../../docs/core_catalog/bindings/document.lm2#L55482):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_ros3_block_caching(input_fapl_id input_block_size input_block_cache_size input_lock_superblock)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Retrieves any I/O block caching parameters set for the ros3
  VFD.

  since: 2.2.0

  </details>

  **C implementation:** [H5FDros3.c:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.c&lang=en#line-1119)

  Source: [H5FDros3.c:1109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.c&lang=en#line-1109) · [H5FDros3.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.h&lang=en#line-397) · [LMX adapter: document.lm2:55462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55462)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ee441543f190061c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_ros3_endpoint`](../../docs/core_catalog/bindings/document.lm2#L56322)

  **Result:** \herr_t

  **Call shape [`H5Pget_fapl_ros3_endpoint`](../../docs/core_catalog/bindings/document.lm2#L56322):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_ros3_endpoint(input_fapl_id input_size input_endpoint)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 2.0.0

  </details>

  **C implementation:** [H5FDros3.c:987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.c&lang=en#line-987)

  Source: [H5FDros3.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.h&lang=en#line-351) · [LMX adapter: document.lm2:56312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56312) · [H5FDros3.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.h&lang=en#line-363) · [LMX adapter: document.lm2:56312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56312)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_092187cd51eebefc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_ros3_token`](../../docs/core_catalog/bindings/document.lm2#L56336)

  **Result:** \herr_t

  **Call shape [`H5Pget_fapl_ros3_token`](../../docs/core_catalog/bindings/document.lm2#L56336):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_ros3_token(input_fapl_id input_size input_token)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.14.2

  </details>

  **C implementation:** [H5FDros3.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.c&lang=en#line-626)

  Source: [H5FDros3.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.h&lang=en#line-313) · [LMX adapter: document.lm2:56326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56326) · [H5FDros3.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.h&lang=en#line-326) · [LMX adapter: document.lm2:56326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56326)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0f84ef2d6bb41b24).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_splitter`](../../docs/core_catalog/bindings/document.lm2#L53581)

  H5Pset_fapl_splitter() sets the file access property list identifier, fapl_id, to use the splitter driver.

  **Result:** \herr_t

  **Call shape [`H5Pget_fapl_splitter`](../../docs/core_catalog/bindings/document.lm2#L53581):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_splitter(input_fapl_id input_config_ptr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The splitter VFD echoes file manipulation (e.g. create, truncate)
  and write calls to a second file.

  note: The splitter VFD should not be confused with the split VFD,
  which is a simplification of the multi VFD and creates separate
  files for metadata and data.

  since: 1.12.1, back-ported to 1.10.7

  </details>

  **C implementation:** [H5FDsplitter.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsplitter.c&lang=en#line-306)

  Source: [H5FDsplitter.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsplitter.h&lang=en#line-95) · [LMX adapter: document.lm2:53572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53572) · [H5FDsplitter.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsplitter.h&lang=en#line-116) · [LMX adapter: document.lm2:53572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53572)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ce2d07a07bb2b73c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_subfiling`](../../docs/core_catalog/bindings/document.lm2#L53607)

  H5Pget_fapl_subfiling() queries the specified File Access Property List for #H5FD_SUBFILING driver properties as set by H5Pset_fapl_subfiling(). If the #H5FD_SUBFILING driver has not been set on the File Access Property List, a default configuration is returned. An HDF5 application may use this functionality to manually configure the #H5FD_SUBFILING driver by calling H5Pget_fapl_subfiling() on a newly-created File Access Property List, adjusting the default values and then calling H5Pset_fapl_subfiling() with the configured H5FD_subfiling_config_t structure.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pget_fapl_subfiling`](../../docs/core_catalog/bindings/document.lm2#L53607):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_subfiling(input_fapl_id input_config_out)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The `ioc_fapl_id` field of the returned structure will be the ID of a copied or
  newly-created property list which should be closed with H5Pclose() when the
  configuration structure is no longer in use. An application should also be sure to
  close this property list ID first if a different property list ID will be assigned
  to the `ioc_fapl_id` field.

  -------------------------------------------------------------------------
  Function:    H5Pget_fapl_subfiling

  Purpose:     Returns information about the subfiling file access
  property list though the function arguments.

  note: H5Pget_fapl_subfiling() returns the #H5FD_SUBFILING driver properties as they
  were initially set for the File Access Property List using H5Pset_fapl_subfiling().
  Alternatively, the driver properties can be modified at runtime according to values
  set for the #H5FD_SUBFILING_STRIPE_SIZE, #H5FD_SUBFILING_IOC_PER_NODE and
  #H5FD_SUBFILING_IOC_SELECTION_CRITERIA environment variables. However, driver
  properties set through environment variables will not be reflected in what is
  returned by H5Pget_fapl_subfiling(), so an application may need to check those
  environment variables to get accurate values for the #H5FD_SUBFILING driver
  properties.

  since: 1.14.0

  </details>

  **C implementation:** [H5FDsubfiling.c:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsubfiling%2FH5FDsubfiling.c&lang=en#line-524)

  Source: [H5FDsubfiling.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsubfiling%2FH5FDsubfiling.c&lang=en#line-513) · [H5FDsubfiling.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsubfiling%2FH5FDsubfiling.h&lang=en#line-379) · [LMX adapter: document.lm2:53594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53594)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6123c3f1c12b3cd7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_mpio_actual_chunk_opt_mode`](../../docs/core_catalog/bindings/document.lm2#L53270)

  Motivation: A user can request collective I/O via a data transfer property list (DXPL) that has been suitably modified with H5Pset_dxpl_mpio(). However, HDF5 will sometimes ignore this request and perform independent I/O instead. This property allows the user to see what kind of I/O HDF5 actually performed. Used in conjunction with H5Pget_mpio_actual_io_mode(), this property allows the user to determine exactly what HDF5 did when attempting collective I/O.

  **Result:** \herr_t

  **Call shape [`H5Pget_mpio_actual_chunk_opt_mode`](../../docs/core_catalog/bindings/document.lm2#L53270):**

  ```lm2
  document\hdf5\hdf5\H5Pget_mpio_actual_chunk_opt_mode(input_plist_id input_actual_chunk_opt_mode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Pget_mpio_actual_chunk_opt_mode() retrieves the type of chunk
  optimization performed when collective I/O was requested. This
  property is set before I/O takes place, and will be set even if I/O
  fails.

  Valid values returned in `actual_chunk_opt_mode`:
  this H5D_mpio_actual_chunk_opt_mode_t_snip
  \click4more

  since: 1.8.8

  </details>

  **C implementation:** [H5Pdxpl.c:1899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-1899)

  Source: [H5Ppublic.h:8403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-8403) · [LMX adapter: document.lm2:53257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53257) · [H5Ppublic.h:8434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-8434) · [LMX adapter: document.lm2:53257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53257)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e8d5eb7e81fa1363).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_mpio_actual_io_mode`](../../docs/core_catalog/bindings/document.lm2#L53287)

  Motivation: A user can request collective I/O via a data transfer property list (DXPL) that has been suitably modified with H5Pset_dxpl_mpio(). However, HDF5 will sometimes ignore this request and perform independent I/O instead. This property allows the user to see what kind of I/O HDF5 actually performed. Used in conjunction with H5Pget_mpio_actual_chunk_opt_mode(), this property allows the user to determine exactly HDF5 did when attempting collective I/O.

  **Result:** \herr_t

  **Call shape [`H5Pget_mpio_actual_io_mode`](../../docs/core_catalog/bindings/document.lm2#L53287):**

  ```lm2
  document\hdf5\hdf5\H5Pget_mpio_actual_io_mode(input_plist_id input_actual_io_mode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Pget_mpio_actual_io_mode() retrieves the type of I/O performed on
  the selection of the current process. This property is set after all
  I/O is completed; if I/O fails, it will not be set.

  Valid values returned in `actual_io_mode`:
  this H5D_mpio_actual_io_mode_t_snip
  \click4more

  attention: All processes do not need to have the same value. For example, if
  I/O is being performed using the multi chunk optimization scheme,
  one process's selection may include only chunks accessed
  collectively, while another may include chunks accessed
  independently. In this case, the first process will report
  #H5D_MPIO_CHUNK_COLLECTIVE while the second will report
  #H5D_MPIO_CHUNK_INDEPENDENT.

  see: H5Pget_mpio_no_collective_cause(), H5Pget_mpio_actual_chunk_opt_mode()

  since: 1.8.8

  </details>

  **C implementation:** [H5Pdxpl.c:1931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-1931)

  Source: [H5Ppublic.h:8436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-8436) · [LMX adapter: document.lm2:53275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53275) · [H5Ppublic.h:8476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-8476) · [LMX adapter: document.lm2:53275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53275)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8e2ed63431920940).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_mpio_no_collective_cause`](../../docs/core_catalog/bindings/document.lm2#L55806)

  Motivation: A user can request collective I/O via a data transfer property list (DXPL) that has been suitably modified with H5P_SET_DXPL_MPIO. However, there are conditions that can cause HDF5 to forgo collective I/O and perform independent I/O. Such causes can be different across the processes of a parallel application. This function allows the user to determine what caused the HDF5 library to skip collective I/O locally, that is in the local process, and globally, across all processes.

  **Result:** \herr_t

  **Call shape [`H5Pget_mpio_no_collective_cause`](../../docs/core_catalog/bindings/document.lm2#L55806):**

  ```lm2
  document\hdf5\hdf5\H5Pget_mpio_no_collective_cause(input_plist_id input_local_no_collective_cause input_global_no_collective_cause)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Pget_mpio_no_collective_cause() serves two purposes. It can be
  used to determine whether collective I/O was used for the last
  preceding parallel I/O call. If collective I/O was not used, the
  function retrieves the local and global causes that broke collective
  I/O on that parallel I/O call. The properties retrieved by this
  function are set before I/O takes place and are retained even when
  I/O fails.

  Valid values returned in `local_no_collective_cause` and \p
  global_no_collective_cause are as follows or, if there are multiple
  causes, a bitwise OR of the relevant causes; the numbers in the
  center column are the bitmask values:
  this H5D_mpio_no_collective_cause_t_snip
  \click4more

  attention: Each process determines whether it can perform collective I/O and
  broadcasts the result. Those results are combined to make a
  collective decision; collective I/O will be performed only if all
  processes can perform collective I/O.\n
  If collective I/O was not used, the causes that prevented it are
  reported by individual process by means of an enumerated set. The
  causes may differ among processes, so H5Pget_mpio_no_collective_cause()
  returns two property values.

  The first value is the one produced
  by the local process to report local causes. This local information
  is encoded in an enumeration, the `H5D_mpio_no_collective_cause_t`
  described above, with all individual causes combined into a single
  enumeration value by means of a bitwise OR operation. The second
  value reports global causes; this global value is the result of a
  bitwise-OR operation across the values returned by all the processes.

  since: 1.8.10

  </details>

  **C implementation:** [H5Pdxpl.c:1961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-1961)

  Source: [H5Ppublic.h:8477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-8477) · [LMX adapter: document.lm2:55791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55791) · [H5Ppublic.h:8532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-8532) · [LMX adapter: document.lm2:55791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55791)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e186c1865548ebda).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_driver`](../../docs/core_catalog/bindings/document.lm2#L51823)

  H5Pset_driver() sets the file driver, driver_id, for a file access or data transfer property list, `plist_id`, and supplies an optional struct containing the driver-specific properties, `driver_info.`

  **Result:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_driver`](../../docs/core_catalog/bindings/document.lm2#L51823):**

  ```lm2
  document\hdf5\hdf5\H5Pset_driver(input_plist_id input_driver_id input_driver_info)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The driver properties will be copied into the property list
  and the reference count on the driver will be incremented,
  allowing the caller to close the driver identifier but still
  use the property list.

  1.8.2 Function publicized in this release; previous releases
  described this function only in the virtual file driver
  documentation.

  -------------------------------------------------------------------------
  Function:    H5Pset_driver

  Purpose:    Set the file driver (DRIVER_ID) for a file access
  property list (PLIST_ID) and supply an optional
  struct containing the driver-specific properties
  (DRIVER_INFO).  The driver properties will be copied into the
  property list and the reference count on the driver will be
  incremented, allowing the caller to close the driver ID but
  still use the property list.

  since: 1.4.0

  </details>

  **C implementation:** [H5Pfapl.c:1211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-1211)

  Source: [H5Pfapl.c:1194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-1194) · [H5Ppublic.h:4390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-4390) · [LMX adapter: document.lm2:51811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51811)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e2d7b897a6fde860).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_driver_by_name`](../../docs/core_catalog/bindings/document.lm2#L49226)

  H5Pset_driver_by_name() sets the file driver, by the name driver_name, for a file access or data transfer property list, plist_id, and supplies an optional string containing the driver-specific properties, `driver_config.` The driver properties string will be copied into the property list.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_driver_by_name`](../../docs/core_catalog/bindings/document.lm2#L49226):**

  ```lm2
  document\hdf5\hdf5\H5Pset_driver_by_name(input_plist_id input_driver_name input_driver_config)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the driver specified by `driver_name` is not currently
  registered, an attempt will be made to load the driver as a
  plugin.

  -------------------------------------------------------------------------
  Function:    H5Pset_driver_by_name

  Purpose:     Set the file driver name (DRIVER_NAME) for a file access
  property list (PLIST_ID) and supply an optional string
  containing the driver-specific properties (DRIVER_CONFIG).
  The driver properties string will be copied into the
  property list.

  If the file driver specified by DRIVER_NAME is not
  currently registered, an attempt will be made to load the
  driver as a plugin.

  since: 1.14.0

  </details>

  **C implementation:** [H5Pfapl.c:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-1296)

  Source: [H5Pfapl.c:1278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-1278) · [H5Ppublic.h:4419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-4419) · [LMX adapter: document.lm2:49213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-49213)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4ab894822b099f7f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_driver_by_value`](../../docs/core_catalog/bindings/document.lm2#L46889)

  H5Pset_driver_by_value() sets the file driver, by the value driver_value, for a file access or data transfer property list, plist_id, and supplies an optional string containing the driver-specific properties, `driver_config.` The driver properties string will be copied into the property list.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_driver_by_value`](../../docs/core_catalog/bindings/document.lm2#L46889):**

  ```lm2
  document\hdf5\hdf5\H5Pset_driver_by_value(input_plist_id input_driver_value input_driver_config)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the driver specified by `driver_value` is not currently
  registered, an attempt will be made to load the driver as a
  plugin.

  -------------------------------------------------------------------------
  Function:    H5Pset_driver_by_value

  Purpose:     Set the file driver value (DRIVER_VALUE) for a file access
  property list (PLIST_ID) and supply an optional string
  containing the driver-specific properties (DRIVER_CONFIG).
  The driver properties string will be copied into the
  property list.

  If the file driver specified by DRIVER_VALUE is not
  currently registered, an attempt will be made to load the
  driver as a plugin.

  since: 1.14.0

  </details>

  **C implementation:** [H5Pfapl.c:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-1383)

  Source: [H5Pfapl.c:1365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-1365) · [H5Ppublic.h:4444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-4444) · [LMX adapter: document.lm2:46875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46875)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5905af7e3411f59e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_dxpl_mpio`](../../docs/core_catalog/bindings/document.lm2#L46957)

  H5Pset_dxpl_mpio() sets the data transfer property list `dxpl_id` to use transfer mode `xfer_mode.` The property list can then be used to control the I/O transfer mode during data I/O operations.

  **Result:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_dxpl_mpio`](../../docs/core_catalog/bindings/document.lm2#L46957):**

  ```lm2
  document\hdf5\hdf5\H5Pset_dxpl_mpio(input_dxpl_id input_xfer_mode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Valid transfer modes are #H5FD_MPIO_INDEPENDENT (default) and
  #H5FD_MPIO_COLLECTIVE.

  -------------------------------------------------------------------------
  Function:    H5Pset_dxpl_mpio

  Purpose:     Set the data transfer property list DXPL_ID to use transfer
  mode XFER_MODE. The property list can then be used to control
  the I/O transfer mode during data I/O operations. The valid
  transfer modes are:

  H5FD_MPIO_INDEPENDENT:
  Use independent I/O access (the default).

  H5FD_MPIO_COLLECTIVE:
  Use collective I/O access.

  since: 1.4.0

  </details>

  **C implementation:** [H5FDmpio.c:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.c&lang=en#line-542)

  Source: [H5FDmpio.c:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.c&lang=en#line-522) · [H5FDmpio.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.h&lang=en#line-131) · [LMX adapter: document.lm2:46946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46946)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_45afd92cbca1227d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_dxpl_mpio_chunk_opt`](../../docs/core_catalog/bindings/document.lm2#L46923)

  H5Pset_dxpl_mpio_chunk_opt() specifies whether I/O is to be performed as linked-chunk I/O or as multi-chunk I/O. This function overrides the HDF5 library's internal algorithm for determining which mechanism to use.

  **Result:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_dxpl_mpio_chunk_opt`](../../docs/core_catalog/bindings/document.lm2#L46923):**

  ```lm2
  document\hdf5\hdf5\H5Pset_dxpl_mpio_chunk_opt(input_dxpl_id input_opt_mode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  When an application uses collective I/O with chunked storage, the
  HDF5 library normally uses an internal algorithm to determine
  whether that I/O activity should be conducted as one linked-chunk
  I/O or as multi-chunk I/O. H5Pset_dxpl_mpio_chunk_opt() is provided
  so that an application can override the library's algorithm in
  circumstances where the library might lack the information needed to
  make an optimal decision.

  H5Pset_dxpl_mpio_chunk_opt() works by setting one of the following
  flags in the parameter `opt_mode`:
  - #H5FD_MPIO_CHUNK_ONE_IO -	Do one-link chunked I/O
  - #H5FD_MPIO_CHUNK_MULTI_IO - Do multi-chunked I/O

  This function works by setting a corresponding property in the
  dataset transfer property list `dxpl_id.`

  The library performs I/O in the specified manner unless it
  determines that the low-level MPI IO package does not support the
  requested behavior; in such cases, the HDF5 library will internally
  use independent I/O.

  Use of this function is optional.

  -------------------------------------------------------------------------
  Function:    H5Pset_dxpl_mpio_chunk_opt

  Purpose:     To set a flag to choose linked chunk I/O or multi-chunk I/O
  without involving decision-making inside HDF5

  Note:        The library will do linked chunk I/O or multi-chunk I/O without
  involving communications for decision-making process.
  The library won't behave as it asks for only when we find
  that the low-level MPI-IO package doesn't support this.

  since: 1.8.0

  </details>

  **C implementation:** [H5FDmpio.c:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.c&lang=en#line-669)

  Source: [H5FDmpio.c:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.c&lang=en#line-652) · [H5FDmpio.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.h&lang=en#line-201) · [LMX adapter: document.lm2:46912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46912)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_33bfd08bdd55a113).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_dxpl_mpio_chunk_opt_num`](../../docs/core_catalog/bindings/document.lm2#L56602)

  H5Pset_dxpl_mpio_chunk_opt_num() sets a numeric threshold for the use of linked-chunk I/O.

  **Result:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_dxpl_mpio_chunk_opt_num`](../../docs/core_catalog/bindings/document.lm2#L56602):**

  ```lm2
  document\hdf5\hdf5\H5Pset_dxpl_mpio_chunk_opt_num(input_dxpl_id input_num_chunk_per_proc)
  ```

  <a id="worked-capi_7b8052692efb06bc"></a>
  **LMX example · `H5Pset_dxpl_mpio_chunk_opt_num`**

  Check the HDF5 status after `H5Pset_dxpl_mpio_chunk_opt_num`.

  ```lm2
  document\hdf5\hdf5\herr_t: status := document\hdf5\hdf5\H5Pset_dxpl_mpio_chunk_opt_num(dxpl_id num_chunk_per_proc)
  int: failed := status < 0
  ```

  Negative values indicate an error. Zero and positive values pass this check.

  <details>
  <summary>Details from the library documentation</summary>

  The library will calculate the average number of chunks selected by
  each process when doing collective access with chunked storage. If
  the number is greater than the threshold set in \p
  num_chunk_per_proc, the library will use linked-chunk I/O;
  otherwise, a separate I/O process will be invoked for each chunk
  (multi-chunk I/O).

  -------------------------------------------------------------------------
  Function:    H5Pset_dxpl_mpio_chunk_opt_num

  Purpose:     To set a threshold for doing linked chunk IO

  Note:        If the number is greater than the threshold set by the user,
  the library will do linked chunk I/O; otherwise, I/O will be
  done for every chunk.

  since: 1.8.0

  </details>

  **C implementation:** [H5FDmpio.c:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.c&lang=en#line-710)

  Source: [H5FDmpio.c:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.c&lang=en#line-695) · [H5FDmpio.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.h&lang=en#line-243) · [LMX adapter: document.lm2:56592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56592)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7b8052692efb06bc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_dxpl_mpio_chunk_opt_ratio`](../../docs/core_catalog/bindings/document.lm2#L56618)

  H5Pset_dxpl_mpio_chunk_opt_ratio() sets a threshold for the use of collective I/O based on the ratio of processes with collective access to a dataset with chunked storage. The decision whether to use collective I/O is made on a per-chunk basis.

  **Result:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_dxpl_mpio_chunk_opt_ratio`](../../docs/core_catalog/bindings/document.lm2#L56618):**

  ```lm2
  document\hdf5\hdf5\H5Pset_dxpl_mpio_chunk_opt_ratio(input_dxpl_id input_percent_num_proc_per_chunk)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The library will calculate the percentage of the total number of
  processes, the ratio, that hold selections in each chunk. If that
  percentage is greater than the threshold set in \p
  percent_proc_per_chunk, the library will do collective I/O for this
  chunk; otherwise, independent I/O will be done for the chunk.

  -------------------------------------------------------------------------
  Function:    H5Pset_dxpl_mpio_chunk_opt_ratio

  Purpose:     To set a threshold for doing collective I/O for each chunk

  Note:        The library will calculate the percentage of the number of
  process holding selections at each chunk. If that percentage
  of number of process in the individual chunk is greater than
  the threshold set by the user, the library will do collective
  chunk I/O for this chunk; otherwise, independent I/O will be
  done for this chunk.

  since: 1.8.0

  </details>

  **C implementation:** [H5FDmpio.c:754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.c&lang=en#line-754)

  Source: [H5FDmpio.c:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.c&lang=en#line-736) · [H5FDmpio.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.h&lang=en#line-267) · [LMX adapter: document.lm2:56606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56606)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_40ea1f89bb1681ea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_dxpl_mpio_collective_opt`](../../docs/core_catalog/bindings/document.lm2#L46941)

  H5Pset_dxpl_mpio_collective_opt() sets the data transfer property list `dxpl_id` to use transfer mode `opt_mode` when performing I/O. This allows the application to specify collective I/O at the HDF5 interface level (with the H5Pset_dxpl_mpio() API routine), while controlling whether the actual I/O is performed collectively (e.g., via MPI_File_write_at_all) or independently (e.g., via MPI_File_write_at). If the collectivity setting at the HDF5 interface level (set via H5Pset_dxpl_mpio()) is not set to H5FD_MPIO_COLLECTIVE, this setting will be ignored.

  **Result:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_dxpl_mpio_collective_opt`](../../docs/core_catalog/bindings/document.lm2#L46941):**

  ```lm2
  document\hdf5\hdf5\H5Pset_dxpl_mpio_collective_opt(input_dxpl_id input_opt_mode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Valid transfer modes are #H5FD_MPIO_COLLECTIVE_IO (default) and
  #H5FD_MPIO_INDIVIDUAL_IO.

  -------------------------------------------------------------------------
  Function:    H5Pset_dxpl_mpio_collective_opt

  Purpose:     Set the data transfer property list DXPL_ID to use transfer
  mode OPT_MODE during I/O. This allows the application to
  specify collective I/O at the HDF5 interface level (with
  the H5Pset_dxpl_mpio routine), while controlling whether
  the actual I/O is performed collectively (e.g., via
  MPI_File_write_at_all) or independently (e.g., via
  MPI_File_write_at).

  since: 1.4.0

  </details>

  **C implementation:** [H5FDmpio.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.c&lang=en#line-626)

  Source: [H5FDmpio.c:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.c&lang=en#line-609) · [H5FDmpio.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.h&lang=en#line-174) · [LMX adapter: document.lm2:46928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46928)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7616d24c6fd8e28e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_elink_fapl`](../../docs/core_catalog/bindings/document.lm2#L43273)

  fapl_id, to be used when accessing the target file of an external link associated with `lapl_id.`

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_elink_fapl`](../../docs/core_catalog/bindings/document.lm2#L43273):**

  ```lm2
  document\hdf5\hdf5\H5Pset_elink_fapl(input_lapl_id input_fapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Pset_elink_fapl

  Purpose:     Sets the file access property list for link access

  since: 1.8.0

  </details>

  **C implementation:** [H5Plapl.c:1003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plapl.c&lang=en#line-1003)

  Source: [H5Plapl.c:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plapl.c&lang=en#line-993) · [H5Ppublic.h:9641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-9641) · [LMX adapter: document.lm2:43264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43264)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_772b3803a43001f5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_core`](../../docs/core_catalog/bindings/document.lm2#L56232)

  H5Pset_fapl_core() modifies the file access property list to use the #H5FD_CORE driver.

  **Result:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_fapl_core`](../../docs/core_catalog/bindings/document.lm2#L56232):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_core(input_fapl_id input_increment input_backing_store)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The #H5FD_CORE driver enables an application to work with a file in
  memory, speeding reads and writes as no disk access is made. File
  contents are stored only in memory until the file is closed. The \p
  backing_store parameter determines whether file contents are ever
  written to disk.

  increment specifies the increment by which allocated memory is to
  be increased each time more memory is required.

  While using H5Fcreate() to create a core file, if the \p
  backing_store is set to 1 (true), the file contents are flushed to a
  file with the same name as this core file when the file is closed or
  access to the file is terminated in memory.

  The application is allowed to open an existing file with #H5FD_CORE
  driver. While using H5Fopen() to open an existing file, if the \p
  backing_store is set to 1 (true) and the `flags` for H5Fopen() is set to
  #H5F_ACC_RDWR, any change to the file contents are saved to the file
  when the file is closed. If `backing_store` is set to 0 (false) and the \c
  flags for H5Fopen() is set to #H5F_ACC_RDWR, any change to the file
  contents will be lost when the file is closed. If the flags for
  H5Fopen() is set to #H5F_ACC_RDONLY, no change to the file is
  allowed either in memory or on file.

  -------------------------------------------------------------------------
  Function:    H5Pset_fapl_core

  Purpose:     Modify the file access property list to use the H5FD_CORE
  driver defined in this source file.  The INCREMENT specifies
  how much to grow the memory each time we need more.

  note: Currently this driver cannot create or open family or multi files.

  since: 1.4.0

  </details>

  **C implementation:** [H5FDcore.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDcore.c&lang=en#line-583)

  Source: [H5FDcore.c:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDcore.c&lang=en#line-571) · [H5FDcore.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDcore.h&lang=en#line-38) · [LMX adapter: document.lm2:56220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56220)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_05767aad8d113360).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_direct`](../../docs/core_catalog/bindings/document.lm2#L56510)

  H5Pset_fapl_direct() sets the file access property list, `fapl_id`, to use the direct I/O driver, #H5FD_DIRECT. With this driver, data is written to or read from the file synchronously without being cached by the system.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_fapl_direct`](../../docs/core_catalog/bindings/document.lm2#L56510):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_direct(input_fapl_id input_alignment input_block_size input_cbuf_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  File systems usually require the data address in memory, the file
  address, and the size of the data to be aligned. The HDF5 library's
  direct I/O driver is able to handle unaligned data, though that will
  consume some additional memory resources and may slow
  performance. To get better performance, use the system function \p
  posix_memalign to align the data buffer in memory and the HDF5
  function H5Pset_alignment() to align the data in the file. Be aware,
  however, that aligned data I/O may cause the HDF5 file to be bigger
  than the actual data size would otherwise require because the
  alignment may leave some holes in the file.

  alignment specifies the required alignment boundary in memory.

  block_size specifies the file system block size. A value of 0
  (zero) means to use HDF5 library's default value of 4KB.

  cbuf_size specifies the copy buffer size.

  -------------------------------------------------------------------------
  Function:  H5Pset_fapl_direct

  Purpose:  Modify the file access property list to use the H5FD_DIRECT
  driver defined in this source file.  There are no driver
  specific properties.

  since: 1.8.0

  </details>

  **C implementation:** [H5FDdirect.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdirect.c&lang=en#line-219)

  Source: [H5FDdirect.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdirect.c&lang=en#line-207) · [H5FDdirect.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdirect.h&lang=en#line-60) · [LMX adapter: document.lm2:56497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56497)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a5bb5f96ff48cc90).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_family`](../../docs/core_catalog/bindings/document.lm2#L52630)

  H5Pset_fapl_family() sets the file access property list identifier, fapl_id, to use the family driver.

  **Result:** \herr_t

  Success:    Non-negative

  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_fapl_family`](../../docs/core_catalog/bindings/document.lm2#L52630):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_family(input_fapl_id input_memb_size input_memb_fapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  memb_size is the size in bytes of each file member. This size
  will be saved in file when the property list `fapl_id` is used to
  create a new file. If `fapl_id` is used to open an existing file,
  memb_size has to be equal to the original size saved in file. A
  failure with an error message indicating the correct member size
  will be returned if `memb_size` does not match the size saved. If
  any user does not know the original size, #H5F_FAMILY_DEFAULT can be
  passed in. The library will retrieve the saved size.

  memb_fapl_id is the identifier of the file access property list
  to be used for each family member.

  The family file driver uses \TText{snprintf} to generate the member file
  names, passing the member number as an unsigned int.  The file name
  used with the family file driver must therefore contain a single
  {printf} format specifier that indicates a variable of the correct
  width and produces unique strings for each member number passed as a
  parameter to snprintf. For example one might insert \TText{%06d}
  into the file name string. There must be no other format specifiers
  in the string.

  If this file driver is for the source file of a virtual dataset
  (VDS) \TText{printf}-style mapping, special care must be taken. In this case
  the VDS code expands the file name with \TText{snprintf} first, then the
  family driver second. This means that, while the format specifier
  for the VDS block number is inserted normally, the format specifier
  for the family file driver member number must be escaped such that
  it is only recognized as a format specifier the second time it is
  run through \TText{snprintf}. As an example one may use \TText{%%06d} as
  the member file number format specifier in the source file name.

  1.8.0 Behavior of the `memb_size` parameter was changed.

  -------------------------------------------------------------------------
  Function:    H5Pset_fapl_family

  Purpose:    Sets the file access property list FAPL_ID to use the family
  driver. The MEMB_SIZE is the size in bytes of each file
  member (used only when creating a new file) and the
  MEMB_FAPL_ID is a file access property list to be used for
  each family member.

  since: 1.4.0

  </details>

  **C implementation:** [H5FDfamily.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDfamily.c&lang=en#line-328)

  Source: [H5FDfamily.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDfamily.c&lang=en#line-312) · [H5FDfamily.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDfamily.h&lang=en#line-38) · [LMX adapter: document.lm2:52618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52618)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2ce4d96b83a40458).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_hdfs`](../../docs/core_catalog/bindings/document.lm2#L53426)

  H5Pset_fapl_hdfs() modifies the file access property list to use the #H5FD_HDFS driver.

  **Result:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_fapl_hdfs`](../../docs/core_catalog/bindings/document.lm2#L53426):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_hdfs(input_fapl_id input_fa)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Pset_fapl_hdfs

  Purpose:     Modify the file access property list to use the H5FD_HDFS
  driver defined in this source file.  All driver specific
  properties are passed in as a pointer to a suitably
  initialized instance of H5FD_hdfs_fapl_t

  since: 1.10.6

  </details>

  **C implementation:** [H5FDhdfs.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDhdfs.c&lang=en#line-572)

  Source: [H5FDhdfs.c:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDhdfs.c&lang=en#line-559) · [H5FDhdfs.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDhdfs.h&lang=en#line-106) · [LMX adapter: document.lm2:53417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53417)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a1365e8796df1e5f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_ioc`](../../docs/core_catalog/bindings/document.lm2#L53457)

  H5Pset_fapl_ioc() modifies the File Access Property List to use the #H5FD_IOC driver.

  **Result:** \herr_t

  SUCCEED/FAIL
  -------------------------------------------------------------------------

  **Call shape [`H5Pset_fapl_ioc`](../../docs/core_catalog/bindings/document.lm2#L53457):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_ioc(input_fapl_id input_vfd_config)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The #H5FD_IOC driver is a reference implementation of an "I/O concentrator"
  file driver that works in conjunction with the #H5FD_SUBFILING driver and
  provides the I/O backend for servicing I/O requests to subfiles.

  Typically, an HDF5 application won't need to call this routine directly.
  The #H5FD_IOC driver is usually set up as a side effect of an HDF5 application
  using the #H5FD_SUBFILING driver, but this routine is provided in case the
  application wishes to manually configure the #H5FD_IOC driver.

  -------------------------------------------------------------------------
  Function:    H5Pset_fapl_ioc

  Purpose:     Sets the file access property list to use the
  IOC driver.

  note: The `vfd_config` parameter may be NULL. In this case, the driver will
  be setup with default settings. Note that in this case, it is assumed
  the parent #H5FD_SUBFILING driver was also setup with default settings.
  If the two drivers differ in configuration settings, application behavior
  may not be as expected.

  since: 1.14.0

  </details>

  **C implementation:** [H5FDioc.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsubfiling%2FH5FDioc.c&lang=en#line-314)

  Source: [H5FDioc.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsubfiling%2FH5FDioc.c&lang=en#line-304) · [H5FDioc.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsubfiling%2FH5FDioc.h&lang=en#line-129) · [LMX adapter: document.lm2:53448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53448)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8890d6cbd20222c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_log`](../../docs/core_catalog/bindings/document.lm2#L51563)

  H5Pset_fapl_log() modifies the file access property list to use the logging driver, #H5FD_LOG. The logging virtual file driver (VFD) is a clone of the standard SEC2 (#H5FD_SEC2) driver with additional facilities for logging VFD metrics and activity to a file.

  **Result:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_fapl_log`](../../docs/core_catalog/bindings/document.lm2#L51563):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_log(input_fapl_id input_logfile input_flags input_buf_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  logfile is the name of the file in which the logging entries are
  to be recorded.

  The actions to be logged are specified in the parameter `flags`
  using the pre-defined constants described in the following
  table. Multiple flags can be set through the use of a logical `OR`
  contained in parentheses. For example, logging read and write
  locations would be specified as
  {(H5FD_LOG_LOC_READ|H5FD_LOG_LOC_WRITE)}.

  <table>
  <caption>Table1: Logging Flags</caption>
  <tr>
  <td>
  #H5FD_LOG_LOC_READ
  </td>
  <td rowspan="3">
  Track the location and length of every read, write, or seek operation.
  </td>
  </tr>
  <tr><td>#H5FD_LOG_LOC_WRITE</td></tr>
  <tr><td>#H5FD_LOG_LOC_SEEK</td></tr>
  <tr>
  <td>
  #H5FD_LOG_LOC_IO
  </td>
  <td>
  Track all I/O locations and lengths. The logical equivalent of the following:
  {(#H5FD_LOG_LOC_READ | #H5FD_LOG_LOC_WRITE | #H5FD_LOG_LOC_SEEK)}
  </td>
  </tr>
  <tr>
  <td>
  #H5FD_LOG_FILE_READ
  </td>
  <td rowspan="2">
  Track the number of times each byte is read or written.
  </td>
  </tr>
  <tr><td>#H5FD_LOG_FILE_WRITE</td></tr>
  <tr>
  <td>
  #H5FD_LOG_FILE_IO
  </td>
  <td>
  Track the number of times each byte is read and written. The logical
  equivalent of the following:
  {(#H5FD_LOG_FILE_READ | #H5FD_LOG_FILE_WRITE)}
  </td>
  </tr>
  <tr>
  <td>
  #H5FD_LOG_FLAVOR
  </td>
  <td>
  Track the type, or flavor, of information stored at each byte.
  </td>
  </tr>
  <tr>
  <td>
  #H5FD_LOG_NUM_READ
  </td>
  <td rowspan="4">
  Track the total number of read, write, seek, or truncate operations that occur.
  </td>
  </tr>
  <tr><td>#H5FD_LOG_NUM_WRITE</td></tr>
  <tr><td>#H5FD_LOG_NUM_SEEK</td></tr>
  <tr><td>#H5FD_LOG_NUM_TRUNCATE</td></tr>
  <tr>
  <td>
  #H5FD_LOG_NUM_IO
  </td>
  <td>
  Track the total number of all types of I/O operations. The logical equivalent
  of the following:
  {(#H5FD_LOG_NUM_READ | #H5FD_LOG_NUM_WRITE | #H5FD_LOG_NUM_SEEK | #H5FD_LOG_NUM_TRUNCATE)}
  </td>
  </tr>
  <tr>
  <td>
  #H5FD_LOG_TIME_OPEN
  </td>
  <td rowspan="6">
  Track the time spent in open, stat, read, write, seek, or close operations.
  </td>
  </tr>
  <tr><td>#H5FD_LOG_TIME_STAT</td></tr>
  <tr><td>#H5FD_LOG_TIME_READ</td></tr>
  <tr><td>#H5FD_LOG_TIME_WRITE</td></tr>
  <tr><td>#H5FD_LOG_TIME_SEEK</td></tr>
  <tr><td>#H5FD_LOG_TIME_CLOSE</td></tr>
  <tr>
  <td>
  #H5FD_LOG_TIME_IO
  </td>
  <td>
  Track the time spent in each of the above operations. The logical equivalent
  of the following:
  {(#H5FD_LOG_TIME_OPEN | #H5FD_LOG_TIME_STAT | #H5FD_LOG_TIME_READ | #H5FD_LOG_TIME_WRITE |
  #H5FD_LOG_TIME_SEEK | #H5FD_LOG_TIME_CLOSE)}
  </td>
  </tr>
  <tr>
  <td>
  #H5FD_LOG_ALLOC
  </td>
  <td>
  Track the allocation of space in the file.
  </td>
  </tr>
  <tr>
  <td>
  #H5FD_LOG_ALL
  </td>
  <td>
  Track everything. The logical equivalent of the following:
  {(#H5FD_LOG_ALLOC | #H5FD_LOG_TIME_IO | #H5FD_LOG_NUM_IO | #H5FD_LOG_FLAVOR | #H5FD_LOG_FILE_IO |
  #H5FD_LOG_LOC_IO)}
  </td>
  </tr>
  </table>
  The logging driver can track the number of times each byte in the file is
  read from or written to (using #H5FD_LOG_FILE_READ and #H5FD_LOG_FILE_WRITE)
  and what kind of data is at that location (e.g., metadata, raw data; using
  #H5FD_LOG_FLAVOR). This information is tracked in internal buffers of size
  buf_size, which must be at least the maximum size in bytes of the file to be
  logged while the log driver is in use.\n
  One buffer of size buf_size will be created for each of #H5FD_LOG_FILE_READ,
  #H5FD_LOG_FILE_WRITE and #H5FD_LOG_FLAVOR when those flags are set; these
  buffers will not grow as the file increases in size.

  Output:
  This section describes the logging driver (LOG VFD) output.\n
  The table, immediately below, describes output of the various logging driver
  flags and function calls. A list of valid flavor values, describing the type
  of data stored, follows the table.
  <table>
  <caption>Table2: Logging Output</caption>
  <tr>
  <th>Flag</th><th>VFD Call</th><th>Output and Comments</th>
  </tr>
  <tr>
  <td>#H5FD_LOG_LOC_READ</td>
  <td>Read</td>
  <td>
  {%10a-%10a (%10Zu bytes) (%s) Read}\n\n
  Start position\n
  End position\n
  Number of bytes\n
  Flavor of read\n\n
  Adds \TText{(\%f s)} and seek time if #H5FD_LOG_TIME_SEEK is also set.
  </td>
  </tr>
  <tr>
  <td>#H5FD_LOG_LOC_READ</td>
  <td>Read Error</td>
  <td>
  {Error! Reading: %10a-%10a (%10Zu bytes)}\n\n
  Same parameters as non-error entry.
  </td>
  </tr>
  <tr>
  <td>#H5FD_LOG_LOC_WRITE</td>
  <td>Write</td>
  <td>
  {%10a-%10a (%10Zu bytes) (%s) Written}\n\n
  Start position\n
  End position\n
  Number of bytes\n
  Flavor of write\n\n
  Adds \TText{(\%f s)} and seek time if #H5FD_LOG_TIME_SEEK is also set.
  </td>
  </tr>
  <tr>
  <td>#H5FD_LOG_LOC_WRITE</td>
  <td>Write Error</td>
  <td>
  {Error! Writing: %10a-%10a (%10Zu bytes)}\n\n
  Same parameters as non-error entry.
  </td>
  </tr>
  <tr>
  <td>#H5FD_LOG_LOC_SEEK</td>
  <td>Read, Write</td>
  <td>
  {Seek: From %10a-%10a}\n\n
  Start position\n
  End position\n\n
  Adds \TText{(\%f s)} and seek time if #H5FD_LOG_TIME_SEEK is also set.
  </td>
  </tr>
  <tr>
  <td>#H5FD_LOG_FILE_READ</td>
  <td>Close</td>
  <td>
  Begins with:\n
  Dumping read I/O information\n\n
  Then, for each range of identical values, there is this line:\n
  {Addr %10-%10 (%10lu bytes) read from %3d times}\n\n
  Start address\n
  End address\n
  Number of bytes\n
  Number of times read\n\n

  Note: The data buffer is scanned and each range of identical values
  gets one entry in the log file to save space and make it easier to read.
  </td>
  </tr>
  <tr>
  <td>#H5FD_LOG_FILE_WRITE</td>
  <td>Close</td>
  <td>
  Begins with:\n
  Dumping read I/O information\n\n
  Then, for each range of identical values, there is this line:\n
  {Addr %10-%10 (%10lu bytes) written to %3d times}\n\n
  Start address\n
  End address\n
  Number of bytes\n
  Number of times written\n\n

  Note: The data buffer is scanned and each range of identical values
  gets one entry in the log file to save space and make it easier to read.
  </td>
  </tr>
  <tr>
  <td>#H5FD_LOG_FLAVOR</td>
  <td>Close</td>
  <td>
  Begins with:\n
  Dumping I/O flavor information\n\n
  Then, for each range of identical values, there is this line:\n
  {Addr %10-%10 (%10lu bytes) flavor is %s}\n\n
  Start address\n
  End address\n
  Number of bytes\n
  Flavor\n\n

  Note: The data buffer is scanned and each range of identical values
  gets one entry in the log file to save space and make it easier to read.
  </td>
  </tr>
  <tr>
  <td>#H5FD_LOG_NUM_READ</td>
  <td>Close</td>
  <td>
  Total number of read operations: \TText{%11u}
  </td>
  </tr>
  <tr>
  <td>#H5FD_LOG_NUM_WRITE</td>
  <td>Close</td>
  <td>
  Total number of write operations: \TText{%11u}
  </td>
  </tr>
  <tr>
  <td>#H5FD_LOG_NUM_SEEK</td>
  <td>Close</td>
  <td>
  Total number of seek operations: \TText{%11u}
  </td>
  </tr>
  <tr>
  <td>#H5FD_LOG_NUM_TRUNCATE</td>
  <td>Close</td>
  <td>
  Total number of truncate operations: \TText{%11u}
  </td>
  </tr>
  <tr>
  <td>#H5FD_LOG_TIME_OPEN</td>
  <td>Open</td>
  <td>
  Open took: \TText{(\%f s)}
  </td>
  </tr>
  <tr>
  <td>#H5FD_LOG_TIME_READ</td>
  <td>Close, Read</td>
  <td>
  Total time in read operations: \TText{\%f s}\n\n

  See also: #H5FD_LOG_LOC_READ
  </td>
  </tr>
  <tr>
  <td>#H5FD_LOG_TIME_WRITE</td>
  <td>Close, Write</td>
  <td>
  Total time in write operations: \TText{\%f s}\n\n

  See also: #H5FD_LOG_LOC_WRITE
  </td>
  </tr>
  <tr>
  <td>#H5FD_LOG_TIME_SEEK</td>
  <td>Close, Read, Write</td>
  <td>
  Total time in write operations: \TText{\%f s}\n\n

  See also: #H5FD_LOG_LOC_SEEK or #H5FD_LOG_LOC_WRITE
  </td>
  </tr>
  <tr>
  <td>#H5FD_LOG_TIME_CLOSE</td>
  <td>Close</td>
  <td>
  Close took: \TText{(\%f s)}
  </td>
  </tr>
  <tr>
  <td>#H5FD_LOG_TIME_STAT</td>
  <td>Open</td>
  <td>
  Stat took: \TText{(\%f s)}
  </td>
  </tr>
  <tr>
  <td>#H5FD_LOG_ALLOC</td>
  <td>Alloc</td>
  <td>
  {%10-%10 (%10Hu bytes) (\%s) Allocated}\n\n
  Start of address space\n
  End of address space\n
  Total size allocation\n
  Flavor of allocation
  </td>
  </tr>
  </table>

  Flavors:
  The \Emph{flavor} describes the type of stored information. The following
  table lists the flavors that appear in log output and briefly describes each.
  These terms are provided here to aid in the construction of log message
  parsers; a full description is beyond the scope of this document.
  <table>
  <caption>Table3: Flavors of logged data</caption>
  <tr>
  <th>Flavor</th><th>Description</th>
  </tr>
  <tr>
  <td>#H5FD_MEM_NOLIST</td>
  <td>Error value</td>
  </tr>
  <tr>
  <td>#H5FD_MEM_DEFAULT</td>
  <td>Value not yet set.\n
  May also be a datatype set in a larger allocation that will be
  suballocated by the library.</td>
  </tr>
  <tr>
  <td>#H5FD_MEM_SUPER</td>
  <td>Superblock data</td>
  </tr>
  <tr>
  <td>#H5FD_MEM_BTREE</td>
  <td>B-tree data</td>
  </tr>
  <tr>
  <td>#H5FD_MEM_DRAW</td>
  <td>Raw data (for example, contents of a dataset)</td>
  </tr>
  <tr>
  <td>#H5FD_MEM_GHEAP</td>
  <td>Global heap data</td>
  </tr>
  <tr>
  <td>#H5FD_MEM_LHEAP</td>
  <td>Local heap data</td>
  </tr>
  <tr>
  <td>#H5FD_MEM_OHDR</td>
  <td>Object header data</td>
  </tr>
  </table>

  1.8.7 The flags parameter has been changed from \TText{unsigned int}
  to \TText{unsigned long long}.
  The implementation of the #H5FD_LOG_TIME_OPEN, #H5FD_LOG_TIME_READ,
  #H5FD_LOG_TIME_WRITE, and #H5FD_LOG_TIME_SEEK flags has been finished.
  New flags were added: #H5FD_LOG_NUM_TRUNCATE and #H5FD_LOG_TIME_STAT.
  1.6.0 The `verbosity` parameter has been removed.
  Two new parameters have been added: `flags` of type \TText{unsigned} and
  buf_size of type \TText{size_t}.

  -------------------------------------------------------------------------
  Function:    H5Pset_fapl_log

  Purpose:     Modify the file access property list to use the H5FD_LOG
  driver defined in this source file.

  since: 1.4.0

  </details>

  **C implementation:** [H5FDlog.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDlog.c&lang=en#line-259)

  Source: [H5FDlog.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDlog.c&lang=en#line-248) · [H5FDlog.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDlog.h&lang=en#line-98) · [LMX adapter: document.lm2:51548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51548)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_445019f7f08459b6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_mirror`](../../docs/core_catalog/bindings/document.lm2#L53524)

  H5Pset_fapl_mirror() modifies the file access property list to use the #H5FD_MIRROR driver.

  **Result:** \herr_t

  SUCCEED/FAIL
  -------------------------------------------------------------------------

  **Call shape [`H5Pset_fapl_mirror`](../../docs/core_catalog/bindings/document.lm2#L53524):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_mirror(input_fapl_id input_fa)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Pset_fapl_mirror

  Purpose:     Modify the file access property list to use the mirror
  driver (H5FD_MIRROR) defined in this source file.

  since: 1.10.7

  </details>

  **C implementation:** [H5FDmirror.c:1278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmirror.c&lang=en#line-1278)

  Source: [H5FDmirror.c:1268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmirror.c&lang=en#line-1268) · [H5FDmirror.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmirror.h&lang=en#line-101) · [LMX adapter: document.lm2:53515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53515)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ec440af50abd95f0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_mpio`](../../docs/core_catalog/bindings/document.lm2#L48039)

  H5Pset_fapl_mpio() stores the user-supplied MPI IO parameters \p comm, for communicator, and `info`, for information, in the file access property list `fapl_id.` That property list can then be used to create and/or open a file.

  **Result:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_fapl_mpio`](../../docs/core_catalog/bindings/document.lm2#L48039):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_mpio(input_fapl_id input_comm input_info)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Pset_fapl_mpio() is available only in the parallel HDF5 library
  and is not a collective function.

  comm is the MPI communicator to be used for file open, as defined
  in `MPI_File_open` of MPI. This function makes a duplicate of the
  communicator, so modifications to `comm` after this function call
  returns have no effect on the file access property list.

  info is the MPI Info object to be used for file open, as defined
  in MPI_File_open() of MPI. This function makes a duplicate copy of
  the Info object, so modifications to the Info object after this
  function call returns will have no effect on the file access
  property list.

  If the file access property list already contains previously-set
  communicator and Info values, those values will be replaced and the
  old communicator and Info object will be freed.

  1.4.5 Handling of the MPI Communicator and Info object changed at
  this release. A duplicate of each of these is now stored in the property
  list instead of pointers to each.

  -------------------------------------------------------------------------
  Function:    H5Pset_fapl_mpio

  Purpose:     Store the user supplied MPIO communicator comm and info in
  the file access property list FAPL_ID which can then be used
  to create and/or open the file.  This function is available
  only in the parallel HDF5 library and is not collective.

  comm is the MPI communicator to be used for file open as
  defined in MPI_FILE_OPEN of MPI. This function makes a
  duplicate of comm. Any modification to comm after this function
  call returns has no effect on the access property list.

  info is the MPI Info object to be used for file open as
  defined in MPI_FILE_OPEN of MPI. This function makes a
  duplicate of info. Any modification to info after this
  function call returns has no effect on the access property
  list.

  If fapl_id has previously set comm and info values, they
  will be replaced and the old communicator and Info object
  are freed.

  note: Raw dataset chunk caching is not currently supported when using this
  file driver in read/write mode. All calls to H5Dread() and H5Dwrite()
  will access the disk directly, and H5Pset_cache() and
  H5Pset_chunk_cache() will have no effect on performance.\n
  Raw dataset chunk caching is supported when this driver is used in
  read-only mode.

  since: 1.4.0

  </details>

  **C implementation:** [H5FDmpio.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.c&lang=en#line-420)

  Source: [H5FDmpio.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.c&lang=en#line-391) · [H5FDmpio.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.h&lang=en#line-55) · [LMX adapter: document.lm2:48025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48025)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1f72049abd7aa781).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_multi`](../../docs/core_catalog/bindings/document.lm2#L54339)

  H5Pset_fapl_multi() sets the file access property list `fapl_id` to use the multi-file driver.

  **Result:** \herr_t

  Success:    Non-negative

  Failure:    Negative

  -------------------------------------------------------------------------

  **Upstream example:**

  ```c
  H5FD_mem_t mt, memb_map[H5FD_MEM_NTYPES];
  hid_t memb_fapl[H5FD_MEM_NTYPES];
  const char *memb[H5FD_MEM_NTYPES];
  haddr_t memb_addr[H5FD_MEM_NTYPES];

  // The mapping...
  for (mt=0; mt<H5FD_MEM_NTYPES; mt++) {
    memb_map[mt] = H5FD_MEM_SUPER;
  }
  memb_map[H5FD_MEM_DRAW] = H5FD_MEM_DRAW;

  // Member information
  memb_fapl[H5FD_MEM_SUPER] = H5P_DEFAULT;
  memb_name[H5FD_MEM_SUPER] = "%s.meta";
  memb_addr[H5FD_MEM_SUPER] = 0;

  memb_fapl[H5FD_MEM_DRAW] = H5P_DEFAULT;
  memb_name[H5FD_MEM_DRAW] = "%s.raw";
  memb_addr[H5FD_MEM_DRAW] = HADDR_MAX/2;

  hid_t fapl = H5Pcreate(H5P_FILE_ACCESS);
  H5Pset_fapl_multi(fapl, memb_map, memb_fapl,
                    memb_name, memb_addr, true);
  ```

  **Call shape [`H5Pset_fapl_multi`](../../docs/core_catalog/bindings/document.lm2#L54339):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_multi(input_fapl_id input_memb_map input_memb_fapl input_memb_name input_memb_addr input_relax)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The multi-file driver enables different types of HDF5 data and
  metadata to be written to separate files. These files are viewed by
  the HDF5 library and the application as a single virtual HDF5 file
  with a single HDF5 file address space. The types of data that can be
  broken out into separate files include raw data, the superblock,
  B-tree data, global heap data, local heap data, and object
  headers. At the programmer's discretion, two or more types of data
  can be written to the same file while other types of data are
  written to separate files.

  The array `memb_map` maps memory usage types to other memory usage
  types and is the mechanism that allows the caller to specify how
  many files are created. The array contains #H5FD_MEM_NTYPES entries,
  which are either the value #H5FD_MEM_DEFAULT or a memory usage
  type. The number of unique values determines the number of files
  that are opened.

  The array `memb_fapl` contains a property list for each memory
  usage type that will be associated with a file.

  The array `memb_name` should be a name generator (a
  {printf}-style format with a \TText{%%s} which will be replaced
  with the name passed to H5FDopen(), usually from H5Fcreate() or
  H5Fopen()). There must be no other format specifiers in the string.

  The array `memb_addr` specifies the offsets within the virtual
  address space, from 0 (zero) to #HADDR_MAX, at which each type of
  data storage begins.

  If `relax` is set to 1 (true), then opening an existing file for
  read-only access will not fail if some file members are
  missing. This allows a file to be accessed in a limited sense if
  just the meta data is available.

  Default values for each of the optional arguments are as follows:
  <table>
  <tr>
  <td>`memb_map`</td>
  <td>The default member map contains the value #H5FD_MEM_DEFAULT for each element.</td>
  </tr>
  <tr>
  <td>
  memb_fapl
  </td>
  <td>
  The default value is #H5P_DEFAULT for each element.
  </td>
  </tr>
  <tr>
  <td>
  memb_name
  </td>
  <td>
  The default string is \TText{%%s-X.h5} where `X` is one of the following letters:
  - `s` for #H5FD_MEM_SUPER
  - `b` for #H5FD_MEM_BTREE
  - `r` for #H5FD_MEM_DRAW
  - `g` for #H5FD_MEM_GHEAP
  - `l` for #H5FD_MEM_LHEAP
  - `o` for #H5FD_MEM_OHDR
  </td>
  </tr>
  <tr>
  <td>
  memb_addr
  </td>
  <td>
  The default setting is that the address space is equally divided
  among all of the elements:
  - #H5FD_MEM_SUPER \TText{-> 0 * (HADDR_MAX/6)}
  - #H5FD_MEM_BTREE \TText{-> 1 * (HADDR_MAX/6)}
  - #H5FD_MEM_DRAW \TText{-> 2 * (HADDR_MAX/6)}
  - #H5FD_MEM_GHEAP \TText{-> 3 * (HADDR_MAX/6)}
  - #H5FD_MEM_LHEAP \TText{-> 4 * (HADDR_MAX/6)}
  - #H5FD_MEM_OHDR \TText{-> 5 * (HADDR_MAX/6)}
  </td>
  </tr>
  </table>

  Example:
  The following code sample sets up a multi-file access property list that
  partitions data into meta and raw files, each being one-half of the address:\n

  1.6.3 `memb_name` parameter type changed to \TText{const char* const*}.

  -------------------------------------------------------------------------
  Function:    H5Pset_fapl_multi

  Purpose:    Sets the file access property list FAPL_ID to use the multi
  driver. The MEMB_MAP array maps memory usage types to other
  memory usage types and is the mechanism which allows the
  caller to specify how many files are created. The array
  contains H5FD_MEM_NTYPES entries which are either the value
  H5FD_MEM_DEFAULT or a memory usage type and the number of
  unique values determines the number of files which are
  opened.

  For each memory usage type which will be associated
  with a file the MEMB_FAPL array should have a property list
  and the MEMB_NAME array should be a name generator (a
  printf-style format with a %s which will be replaced with the
  name passed to H5FDopen(), usually from H5Fcreate() or
  H5Fopen()).

  If RELAX is set then opening an existing file for read-only
  access will not fail if some file members are missing.  This
  allows a file to be accessed in a limited sense if just the
  meta data is available.

  Defaults:    Default values for each of the optional arguments are:

  H5FD_MEM_DEFAULT for each element.

  letters `s' (H5FD_MEM_SUPER),
  `b' (H5FD_MEM_BTREE), `r' (H5FD_MEM_DRAW),
  `g' (H5FD_MEM_GHEAP), 'l' (H5FD_MEM_LHEAP),
  `o' (H5FD_MEM_OHDR).

  Example:    To set up a multi file access property list which partitions
  data into meta and raw files each being 1/2 of the address
  space one would say:

  H5FD_mem_t mt, memb_map[H5FD_MEM_NTYPES];
  hid_t memb_fapl[H5FD_MEM_NTYPES];
  const char *memb[H5FD_MEM_NTYPES];
  haddr_t memb_addr[H5FD_MEM_NTYPES];

  // The mapping...
  for (mt=0; mt<H5FD_MEM_NTYPES; mt++) {
  memb_map[mt] = H5FD_MEM_SUPER;
  }
  memb_map[H5FD_MEM_DRAW] = H5FD_MEM_DRAW;

  // Member information
  memb_fapl[H5FD_MEM_SUPER] = H5P_DEFAULT;
  memb_name[H5FD_MEM_SUPER] = "%s.meta";
  memb_addr[H5FD_MEM_SUPER] = 0;

  memb_fapl[H5FD_MEM_DRAW] = H5P_DEFAULT;
  memb_name[H5FD_MEM_DRAW] = "%s.raw";
  memb_addr[H5FD_MEM_DRAW] = HADDR_MAX/2;

  hid_t fapl = H5Pcreate(H5P_FILE_ACCESS);
  H5Pset_fapl_multi(fapl, memb_map, memb_fapl,
  memb_name, memb_addr, true);

  since: 1.4.0

  </details>

  **C implementation:** [H5FDmulti.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmulti.c&lang=en#line-295)

  Source: [H5FDmulti.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmulti.c&lang=en#line-221) · [H5FDmulti.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmulti.h&lang=en#line-35) · [LMX adapter: document.lm2:54320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54320)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e91f2858a48ec7d0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_onion`](../../docs/core_catalog/bindings/document.lm2#L54355)

  -------------------------------------------------------------------------- H5Pset_fapl_onion() sets the structure H5FD_onion_fapl_info_t for the file access property list that is set for the onion VFD driver.

  **Result:** \herr_t

  Success: Non-negative value (SUCCEED).
  Failure: Negative value (FAIL).
  -----------------------------------------------------------------------------

  **Call shape [`H5Pset_fapl_onion`](../../docs/core_catalog/bindings/document.lm2#L54355):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_onion(input_fapl_id input_fa)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -----------------------------------------------------------------------------
  Function:    H5Pset_fapl_onion

  Purpose      Set the file access property list at `fapl_id` to use the
  Onion virtual file driver with the given configuration.
  The info structure may be modified or deleted after this call,
  as its contents are copied into the FAPL.

  since: 1.14.0

  </details>

  **C implementation:** [H5FDonion.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDonion.c&lang=en#line-311)

  Source: [H5FDonion.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDonion.c&lang=en#line-298) · [H5FDonion.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDonion.h&lang=en#line-144) · [LMX adapter: document.lm2:54344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54344)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a83583a781106f70).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_ros3`](../../docs/core_catalog/bindings/document.lm2#L54369)

  ------------------------------------------------------------------------- Function: H5Pset_fapl_ros3

  **Result:** \herr_t

  SUCCEED/FAIL
  -------------------------------------------------------------------------

  **Call shape [`H5Pset_fapl_ros3`](../../docs/core_catalog/bindings/document.lm2#L54369):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_ros3(input_fapl_id input_fa)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Modify the file access property list to use the H5FD_ROS3
  driver defined in this source file.

  note: As of HDF5 2.0.0, as a side effect of calling this function, if the
  page buffer size has not been set on fapl_id, it is set to 64 MiB.
  To set a different page buffer size, simply call
  H5Pset_page_buffer() with fapl_id and your desired page buffer size.
  To disable the page buffer, call H5Pset_page_buffer() with a size of
  0. Disabling the page buffer with the ROS3 driver may cause severe
  performance degradation.

  </details>

  **C implementation:** [H5FDros3.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.c&lang=en#line-430)

  Source: [H5FDros3.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.c&lang=en#line-420) · [H5FDros3.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.h&lang=en#line-294) · [LMX adapter: document.lm2:54360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54360)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_25c4d6428b1afe4c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_ros3_block_caching`](../../docs/core_catalog/bindings/document.lm2#L56468)

  H5Pset_fapl_ros3_block_caching() sets parameters that control how the #H5FD_ROS3 driver caches I/O to reduce requests to S3. By default, the #H5FD_ROS3 driver performs I/O in large, fixed-size (#HDF5_ROS3_VFD_DEFAULT_BLOCK_SIZE bytes, by default) blocks which are cached in memory and used to serve I/O requests. This function can be used to modify the default parameters to better suit a particular I/O pattern.

  **Result:** SUCCEED/FAIL
  -------------------------------------------------------------------------

  **Call shape [`H5Pset_fapl_ros3_block_caching`](../../docs/core_catalog/bindings/document.lm2#L56468):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_ros3_block_caching(input_fapl_id input_block_size input_block_cache_size input_lock_superblock)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  For `block_size`, the macro #HDF5_ROS3_VFD_DEFAULT_BLOCK_SIZE may be used
  to specify that the default block size is desired. For `block_cache_size`,
  the macro #HDF5_ROS3_VFD_DEFAULT_BLOCK_CACHE_SIZE may be used to specify that
  the default block cache size is desired. Setting either `block_size` or
  block_cache_size to 0 will disable I/O block caching in the #H5FD_ROS3
  driver. This can be useful for reading small amounts of data from a file when
  the default `block_size` is much larger than the amount of data being read.

  block_cache_size is an upper limit of the amount of bytes which will be
  allocated for caching I/O blocks, excluding a small amount of additional
  metadata bytes allocated for each block. The block cache will only keep whole
  blocks, so `block_cache_size` should be set to some multiple of `block_size.`
  If `block_cache_size` is specified as a value smaller than `block_size`,
  block_size will be adjusted down to be equal to `block_cache_size` and
  the block cache will only hold a single cached I/O block.

  lock_superblock determines whether the I/O block containing a file's
  superblock metadata should be locked in the block cache and prevented from
  being evicted when trying to make space for other I/O blocks. Depending on
  the layout of a file, this can be useful for keeping specific often-used
  metadata in the block cache.

  The value chosen for `block_size` involves a tradeoff between the number of
  S3 requests the #H5FD_ROS3 driver might issue and how many bytes may be
  transferred as a result of those requests. Larger `block_size` values may
  result in less S3 requests being made, while potentially increasing the total
  number of bytes transferred if more data than necessary is cached. If
  block_cache_size is too small, I/O blocks may be evicted from the block
  cache and re-cached later, possibly resulting in the transferring of
  significantly more bytes than the size of the file.

  The value chosen for `block_cache_size` involves a tradeoff between performance
  and memory usage, with larger `block_cache_size` values causing more memory to
  be used to cache more I/O blocks.

  block_size, this will cause the I/O block containing the file's superblock
  metadata to  NOT  be locked in the I/O block cache. For this case,
  block_size should be adjusted accordingly to be at least as large as the user
  block plus some bytes for the superblock metadata.

  -------------------------------------------------------------------------
  Function:    H5Pset_fapl_ros3_block_caching

  Purpose:     Sets I/O block caching parameters for the ros3 VFD.

  note: The #H5FD_ROS3 driver only performs I/O block caching when a file does
  NOT  use paged file space allocation. If a file uses paged file
  space allocation, the library's existing page buffering mechanism will be used
  instead.
  warning: When `lock_superblock` is specified as `true`, the first I/O block cached when
  attempting to locate a file's superblock is assumed to contain the superblock
  metadata. If a file contains a user block that is as large as, or larger than,
  since: 2.2.0

  </details>

  **C implementation:** [H5FDros3.c:1059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.c&lang=en#line-1059)

  Source: [H5FDros3.c:1050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.c&lang=en#line-1050) · [H5FDros3.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.h&lang=en#line-424) · [LMX adapter: document.lm2:56450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56450)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ce4dff3e40e94fa7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_ros3_endpoint`](../../docs/core_catalog/bindings/document.lm2#L48126)

  H5Pset_fapl_ros3_endpoint() modifies an existing File Access Property List which is used by #H5FD_ROS3 driver by adding or updating the endpoint URL of the property list. When not specified, the #H5FD_ROS3 driver uses the standard s3.<region-code>.amazonaws.com, unless an alternative endpoint URL is specified in the AWS_ENDPOINT_URL_S3 or AWS_ENDPOINT_URL environment variable. Be aware, to set the endpoint first you need to create a proper File Access Property List using H5Pset_fapl_ros3() and use this list as input argument of the function H5Pset_fapl_ros3_endpoint().

  **Result:** \herr_t

  Non-negative on success/Negative on failure
  -------------------------------------------------------------------------

  **Call shape [`H5Pset_fapl_ros3_endpoint`](../../docs/core_catalog/bindings/document.lm2#L48126):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_ros3_endpoint(input_fapl_id input_endpoint)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The full list of places the driver looks for an endpoint URL, and
  how to suppress every source but this one, is given in
  sec_ros3_endpoint.

  Note, the endpoint URL is only needed when you want to access a S3 bucket
  using an alternate URL. For example, this can be useful when using s3:// object
  URIs to access files which are located somewhere other than the standard
  s3.<region-code>.amazonaws.com.

  -------------------------------------------------------------------------
  Function:    H5Pset_fapl_ros3_endpoint

  Purpose:     Modify the file access property list by adding or modifying
  the endpoint url property.

  since: 2.0.0

  </details>

  **C implementation:** [H5FDros3.c:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.c&lang=en#line-934)

  Source: [H5FDros3.c:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.c&lang=en#line-924) · [H5FDros3.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.h&lang=en#line-365) · [LMX adapter: document.lm2:48114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48114)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_87232d12a080b40a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_ros3_token`](../../docs/core_catalog/bindings/document.lm2#L48142)

  H5Pset_fapl_ros3_token() modifies an existing File Access Property List which is used by #H5FD_ROS3 driver by adding or updating the session/security token of the property list. Be aware, to set the token first you need to create a proper File Access Property List using H5Pset_fapl_ros() and use this list as input argument of the function H5Pset_fapl_ros3_token().

  **Result:** \herr_t

  Non-negative on success/Negative on failure
  -------------------------------------------------------------------------

  **Call shape [`H5Pset_fapl_ros3_token`](../../docs/core_catalog/bindings/document.lm2#L48142):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_ros3_token(input_fapl_id input_token)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note, the session token is only needed when you want to access a S3 bucket
  using temporary security credentials.

  -------------------------------------------------------------------------
  Function:    H5Pset_fapl_ros3_token

  Purpose:     Modify the file access property list to use the H5FD_ROS3
  driver defined in this source file by adding or
  modifying the session/security token property.

  since: 1.14.2

  </details>

  **C implementation:** [H5FDros3.c:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.c&lang=en#line-778)

  Source: [H5FDros3.c:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.c&lang=en#line-767) · [H5FDros3.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.h&lang=en#line-328) · [LMX adapter: document.lm2:48130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48130)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a5decdc7de1a0573).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_sec2`](../../docs/core_catalog/bindings/document.lm2#L42997)

  ------------------------------------------------------------------------- Function: H5Pset_fapl_sec2

  **Result:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_fapl_sec2`](../../docs/core_catalog/bindings/document.lm2#L42997):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_sec2(input_fapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Modify the file access property list to use the H5FD_SEC2
  driver defined in this source file.  There are no driver
  specific properties.

  </details>

  **C implementation:** [H5FDsec2.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsec2.c&lang=en#line-219)

  Source: [H5FDsec2.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsec2.c&lang=en#line-207) · [H5FDsec2.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsec2.h&lang=en#line-39) · [LMX adapter: document.lm2:42990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42990)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_85f37aa27b00ce41).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_split`](../../docs/core_catalog/bindings/document.lm2#L50264)

  H5Pset_fapl_split() is a compatibility function that enables the multi-file driver to emulate the split driver from HDF5 Releases 1.0 and 1.2. The split file driver stored metadata and raw data in separate files but provided no mechanism for separating types of metadata.

  **Result:** \herr_t

  Success:    0

  Failure:    -1

  -------------------------------------------------------------------------

  **Upstream example:**

  ```c
  // Example 1: Both metadata and raw data files are in the same
  //            directory. Use Station1-m.h5 and Station1-r.h5 as
  //            the metadata and raw data files.
  hid_t fapl, fid;
  fapl = H5Pcreate(H5P_FILE_ACCESS);
  H5Pset_fapl_split(fapl, "-m.h5", H5P_DEFAULT, "-r.h5", H5P_DEFAULT);
  fid=H5Fcreate("Station1",H5F_ACC_TRUNC,H5P_DEFAULT,fapl);

  // Example 2: metadata and raw data files are in different
  //            directories.  Use PointA-m.h5 and /pfs/PointA-r.h5 as
  //            the metadata and raw data files.
  hid_t fapl, fid;
  fapl = H5Pcreate(H5P_FILE_ACCESS);
  H5Pset_fapl_split(fapl, "-m.h5", H5P_DEFAULT, "/pfs/%s-r.h5", H5P_DEFAULT);
  fid=H5Fcreate("PointA",H5F_ACC_TRUNC,H5P_DEFAULT,fapl);
  ```

  **Call shape [`H5Pset_fapl_split`](../../docs/core_catalog/bindings/document.lm2#L50264):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_split(input_fapl input_meta_ext input_meta_plist_id input_raw_ext input_raw_plist_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  fapl is a file access property list identifier.

  meta_ext is the filename extension for the metadata file. The
  extension is appended to the name passed to H5FDopen(), usually from
  H5Fcreate() or H5Fopen(), to form the name of the metadata file. If
  the string \TText{%%s} is used in the extension, it works like the
  name generator as in H5Pset_fapl_multi().

  meta_plist_id is the file access property list identifier for the
  metadata file.

  raw_ext is the filename extension for the raw data file. The
  extension is appended to the name passed to H5FDopen(), usually from
  H5Fcreate() or H5Fopen(), to form the name of the raw data file. If
  the string \TText{%%s} is used in the extension, it works like the
  name generator as in H5Pset_fapl_multi(). There must be no other
  format specifiers in the string.

  raw_plist_id is the file access property list identifier for the
  raw data file.

  If a user wishes to check to see whether this driver is in use, the
  user must call H5Pget_driver() and compare the returned value to the
  string #H5FD_MULTI. A positive match will confirm that the multi
  driver is in use; HDF5 provides no mechanism to determine whether it
  was called as the special case invoked by H5Pset_fapl_split().

  Example:

  -------------------------------------------------------------------------
  Function:    H5Pset_fapl_split

  Purpose:    Compatibility function. Makes the multi driver act like the
  old split driver which stored meta data in one file and raw
  data in another file.

  since: 1.4.0

  </details>

  **C implementation:** [H5FDmulti.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmulti.c&lang=en#line-206)

  Source: [H5FDmulti.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmulti.c&lang=en#line-192) · [H5FDmulti.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmulti.h&lang=en#line-189) · [LMX adapter: document.lm2:50247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50247)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b5dfd45641e69d9a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_splitter`](../../docs/core_catalog/bindings/document.lm2#L53589)

  H5Pset_fapl_splitter() sets the file access property list identifier, fapl_id, to use the splitter driver.

  **Result:** \herr_t

  SUCCEED/FAIL
  -------------------------------------------------------------------------

  **Call shape [`H5Pset_fapl_splitter`](../../docs/core_catalog/bindings/document.lm2#L53589):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_splitter(input_fapl_id input_config_ptr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The splitter VFD echoes file manipulation (e.g. create, truncate)
  and write calls to a second, write-only file.

  -------------------------------------------------------------------------
  Function:    H5Pset_fapl_splitter

  Purpose:     Sets the file access property list to use the
  splitter driver.

  note: The splitter VFD should not be confused with the split VFD,
  which is a simplification of the multi VFD and creates separate
  files for metadata and data.

  since: 1.12.1, back-ported to 1.10.7

  </details>

  **C implementation:** [H5FDsplitter.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsplitter.c&lang=en#line-260)

  Source: [H5FDsplitter.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsplitter.c&lang=en#line-250) · [H5FDsplitter.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsplitter.h&lang=en#line-72) · [LMX adapter: document.lm2:53572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53572)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f5e786bafdc5cae1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_stdio`](../../docs/core_catalog/bindings/document.lm2#L43005)

  ------------------------------------------------------------------------- Function: H5Pset_fapl_stdio

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_fapl_stdio`](../../docs/core_catalog/bindings/document.lm2#L43005):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_stdio(input_fapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:  Modify the file access property list to use the H5FD_STDIO
  driver defined in this source file.  There are no driver
  specific properties.

  </details>

  **C implementation:** [H5FDstdio.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDstdio.c&lang=en#line-267)

  Source: [H5FDstdio.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDstdio.c&lang=en#line-255) · [H5FDstdio.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDstdio.h&lang=en#line-35) · [LMX adapter: document.lm2:42990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42990)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bfa7150faa909c2a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_subfiling`](../../docs/core_catalog/bindings/document.lm2#L54384)

  H5Pset_fapl_subfiling() modifies the File Access Property List to use the #H5FD_SUBFILING driver.

  **Result:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_fapl_subfiling`](../../docs/core_catalog/bindings/document.lm2#L54384):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_subfiling(input_fapl_id input_vfd_config)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The #H5FD_SUBFILING driver is an MPI-based file driver that allows an
  HDF5 application to distribute a logical HDF5 file across a collection
  of "subfiles" in equal-sized data segment "stripes". I/O to the logical
  HDF5 file is then directed to the appropriate "subfile" according to the
  #H5FD_SUBFILING configuration and a system of I/O concentrators, which
  are MPI ranks operating worker threads.

  By allowing a configurable stripe size, number of I/O concentrators and
  method for selecting MPI ranks as I/O concentrators, the #H5FD_SUBFILING
  driver aims to enable an HDF5 application to find a middle ground between
  the single shared file and file-per-process approaches to parallel file I/O
  for the particular machine the application is running on. In general, the
  goal is to avoid some of the complexity of the file-per-process approach
  while also minimizing the locking issues of the single shared file approach
  on a parallel file system.

  -------------------------------------------------------------------------
  Function:    H5Pset_fapl_subfiling

  Purpose:     Modify the file access property list to use the
  H5FD_SUBFILING driver defined in this source file.  All
  driver specific properties are passed in as a pointer to
  a suitably initialized instance of H5FD_subfiling_config_t.
  If NULL is passed for the H5FD_subfiling_config_t
  structure, a default structure will be used instead.

  note: Since the #H5FD_SUBFILING driver is an MPI-based file driver, the HDF5
  application should ensure that H5Pset_mpi_params() is called before this
  routine so that the appropriate MPI communicator and info objects will be
  setup for use by the #H5FD_SUBFILING and #H5FD_IOC drivers.

  note: The current architecture of the #H5FD_SUBFILING driver requires that the
  HDF5 application must have been initialized with MPI_Init_thread() using
  a value of MPI_THREAD_MULTIPLE for the thread support level.

  note: The `vfd_config` parameter may be NULL. In this case, the reference
  implementation I/O concentrator VFD will be used with the default settings
  of one I/O concentrator per node and a stripe size of 32MiB. Refer to the
  H5FD_subfiling_config_t documentation for information about configuration
  for the #H5FD_SUBFILING driver.

  since: 1.14.0

  </details>

  **C implementation:** [H5FDsubfiling.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsubfiling%2FH5FDsubfiling.c&lang=en#line-443)

  Source: [H5FDsubfiling.c:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsubfiling%2FH5FDsubfiling.c&lang=en#line-428) · [H5FDsubfiling.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsubfiling%2FH5FDsubfiling.h&lang=en#line-332) · [LMX adapter: document.lm2:54374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54374)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_51c4da2d5a1c683a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_windows`](../../docs/core_catalog/bindings/document.lm2#L43013)

  ------------------------------------------------------------------------- Function: H5Pset_fapl_windows

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_fapl_windows`](../../docs/core_catalog/bindings/document.lm2#L43013):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_windows(input_fapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose: Modify the file access property list to use the H5FD_WINDOWS
  driver defined in this source file.  There are no driver
  specific properties.

  NOTE: The Windows VFD was merely a merge of the SEC2 and STDIO drivers
  so it has been retired.  Selecting the Windows VFD will actually
  set the SEC2 VFD (though for backwards compatibility, we'll keep
  the H5FD_WINDOWS symbol).

  </details>

  **C implementation:** [H5FDwindows.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDwindows.c&lang=en#line-43)

  Source: [H5FDwindows.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDwindows.c&lang=en#line-25) · [H5FDwindows.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDwindows.h&lang=en#line-34) · [LMX adapter: document.lm2:42990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42990)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_64039ee07a212183).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Layout, chunks and filters

| Arguments | Meaning and use |
| --- | --- |
| `name` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `type_id` | A datatype ID. Mem_type_id describes the in-memory representation separately from a dataset’s stored datatype. |
| `plist_id`, `dcpl_id`, `dapl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `op_data`, `func` | An iteration/conversion callback and its user state. The callback receives current-object information according to its contract. |
| `cd_nelmts`, `cd_values`, `flags`, `filter`, `dim`, `fill_time`, `alloc_time`, `value` | Chunk dimensions, filter and parameter array, compression level and fill/allocation mode. Supply a fill value with its type_id. |

- [`document\hdf5\H5Pall_filters_avail`](../../docs/core_catalog/bindings/document.lm2#L43682)

  1.8.5 Function extended to work with group creation property lists.

  **Result:** Success:    true if all filters available, false if one or
  more filters not currently available.
  Failure:    FAIL on error

  -------------------------------------------------------------------------

  **Call shape [`H5Pall_filters_avail`](../../docs/core_catalog/bindings/document.lm2#L43682):**

  ```lm2
  document\hdf5\hdf5\H5Pall_filters_avail(input_plist_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Pall_filters_avail

  Purpose:    This is a query routine to verify that all the filters set
  in the dataset creation property list are available currently.

  since: 1.6.0

  </details>

  **C implementation:** [H5Pocpl.c:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=en#line-930)

  Source: [H5Pocpl.c:917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=en#line-917) · [H5Ppublic.h:1975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-1975) · [LMX adapter: document.lm2:43674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43674)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bfc9d9864bfd4502).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pfill_value_defined`](../../docs/core_catalog/bindings/document.lm2#L53252)

  H5Pfill_value_defined() determines whether a fill value is defined in the dataset creation property list `plist.` Valid values returned in status are as follows:

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pfill_value_defined`](../../docs/core_catalog/bindings/document.lm2#L53252):**

  ```lm2
  document\hdf5\hdf5\H5Pfill_value_defined(input_plist input_status)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  <table>
  <tr>
  <td>#H5D_FILL_VALUE_UNDEFINED</td>
  <td>Fill value is undefined.</td>
  </tr>
  <tr>
  <td>#H5D_FILL_VALUE_DEFAULT</td>
  <td>Fill value is the library default.</td>
  </tr>
  <tr>
  <td>#H5D_FILL_VALUE_USER_DEFINED</td>
  <td>Fill value is defined by the application.</td>
  </tr>
  </table>

  -------------------------------------------------------------------------
  Function:    H5Pfill_value_defined

  Purpose:	Check if fill value is defined.

  since: 1.6.0

  </details>

  **C implementation:** [H5Pdcpl.c:3384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-3384)

  Source: [H5Pdcpl.c:3374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-3374) · [H5Ppublic.h:5887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-5887) · [LMX adapter: document.lm2:53241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53241)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b423843e91771bb1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_alloc_time`](../../docs/core_catalog/bindings/document.lm2#L53209)

  H5Pget_alloc_time() retrieves the timing for allocating storage space for a dataset's raw data. This property is set in the dataset creation property list `plist_id.` The timing setting is returned in `alloc_time` as one of the following values:

  **Result:** \herr_t

  **Call shape [`H5Pget_alloc_time`](../../docs/core_catalog/bindings/document.lm2#L53209):**

  ```lm2
  document\hdf5\hdf5\H5Pget_alloc_time(input_plist_id input_alloc_time)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  <table>
  <tr>
  <td>#H5D_ALLOC_TIME_DEFAULT  </td>
  <td>Uses the default allocation time, based on the dataset
  storage method.  See the `alloc_time` description in
  H5Pset_alloc_time() for default allocation times for
  various storage methods.</td>
  </tr>
  <tr>
  <td>#H5D_ALLOC_TIME_EARLY</td>
  <td>All space is allocated when the dataset is created.</td>
  </tr>
  <tr>
  <td>#H5D_ALLOC_TIME_INCR</td>
  <td>Space is allocated incrementally as data is written
  to the dataset.</td>
  </tr>
  <tr>
  <td>#H5D_ALLOC_TIME_LATE</td>
  <td>All space is allocated when data is first written to
  the dataset.</td>
  </tr>
  </table>

  note: H5Pget_alloc_time() is designed to work in concert with the
  dataset fill value and fill value write time properties, set
  with the functions H5Pget_fill_value() and H5Pget_fill_time().

  since: 1.6.0

  </details>

  **C implementation:** [H5Pdcpl.c:3502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-3502)

  Source: [H5Ppublic.h:5920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-5920) · [LMX adapter: document.lm2:53198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53198) · [H5Ppublic.h:5967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-5967) · [LMX adapter: document.lm2:53198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53198)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ce034d0de3d62768).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_chunk`](../../docs/core_catalog/bindings/document.lm2#L52799)

  H5Pget_chunk() retrieves the size of chunks for the raw data of a chunked layout dataset. This function is only valid for dataset creation property lists. At most, `max_ndims` elements of `dim` will be initialized.

  **Result:** Returns chunk dimensionality if successful;
  otherwise returns a negative value.

  **Call shape [`H5Pget_chunk`](../../docs/core_catalog/bindings/document.lm2#L52799):**

  ```lm2
  document\hdf5\hdf5\H5Pget_chunk(input_plist_id input_max_ndims input_dim)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.0.0

  </details>

  **C implementation:** [H5Pdcpl.c:2060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-2060)

  Source: [H5Ppublic.h:5968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-5968) · [LMX adapter: document.lm2:52787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52787) · [H5Ppublic.h:5989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-5989) · [LMX adapter: document.lm2:52787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52787)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_55fd136050832bba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L55457)

  H5Pget_chunk_cache() retrieves the number of chunk slots in the raw data chunk cache hash table, the maximum possible number of bytes in the raw data chunk cache, and the preemption policy value.

  **Result:** \herr_t

  **Call shape [`H5Pget_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L55457):**

  ```lm2
  document\hdf5\hdf5\H5Pget_chunk_cache(input_dapl_id input_rdcc_nslots input_rdcc_nbytes input_rdcc_w0)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  These values are retrieved from a dataset access property
  list. If the values have not been set on the property list,
  then values returned will be the corresponding values from
  a default file access property list.

  Any (or all) pointer arguments may be null pointers, in which
  case the corresponding data is not returned.

  since: 1.8.3

  </details>

  **C implementation:** [H5Pdapl.c:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=en#line-816)

  Source: [H5Ppublic.h:7343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-7343) · [LMX adapter: document.lm2:55444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55444) · [H5Ppublic.h:7373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-7373) · [LMX adapter: document.lm2:55444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55444)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_762e75df3d158d30).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_chunk_opts`](../../docs/core_catalog/bindings/document.lm2#L55752)

  H5Pget_chunk_opts() retrieves the edge chunk option setting stored in the dataset creation property list `plist_id.`

  **Result:** \herr_t

  **Call shape [`H5Pget_chunk_opts`](../../docs/core_catalog/bindings/document.lm2#L55752):**

  ```lm2
  document\hdf5\hdf5\H5Pget_chunk_opts(input_plist_id input_opts)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.10.0

  </details>

  **C implementation:** [H5Pdcpl.c:2667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-2667)

  Source: [H5Ppublic.h:5990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-5990) · [LMX adapter: document.lm2:55739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55739) · [H5Ppublic.h:6015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-6015) · [LMX adapter: document.lm2:55739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55739)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_02770b92c5284250).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_external`](../../docs/core_catalog/bindings/document.lm2#L57217)

  H5Pget_external() returns information about an external file. The external file is specified by its index, `idx`, which is a number from zero to N-1, where N is the value returned by H5Pget_external_count(). At most `name_size` characters are copied into the `name` array. If the external file name is longer than `name_size` with the null terminator, the return value is not null terminated (similar to strncpy()).

  **Result:** \herr_t

  **Call shape [`H5Pget_external`](../../docs/core_catalog/bindings/document.lm2#L57217):**

  ```lm2
  document\hdf5\hdf5\H5Pget_external(input_plist_id input_idx input_name_size input_name input_offset input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `name_size` is zero or `name` is the null pointer, the
  external file name is not returned. If `offset` or `size`
  are null pointers then the corresponding information is not
  returned.

  2.0.0 `offset` parameter type changed to HDoff_t from off_t.
  1.6.4 `idx` parameter type changed to unsigned.

  note: In 1.14.x and earlier, the offset parameter was of type off_t,
  which is a 32-bit signed long value on Windows, which limited
  the valid offset that can be returned to 2 GiB.

  since: 1.0.0

  </details>

  **C implementation:** [H5Pdcpl.c:2833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-2833)

  Source: [H5Ppublic.h:6073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-6073) · [LMX adapter: document.lm2:57197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57197) · [H5Ppublic.h:6110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-6110) · [LMX adapter: document.lm2:57197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57197)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3ad5beb765137509).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_external_count`](../../docs/core_catalog/bindings/document.lm2#L43694)

  ------------------------------------------------------------------------- Function: H5Pget_external_count

  **Result:** Success:	Number of external files

  Failure:	Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Pget_external_count`](../../docs/core_catalog/bindings/document.lm2#L43694):**

  ```lm2
  document\hdf5\hdf5\H5Pget_external_count(input_plist_id)
  ```

  <a id="worked-capi_1de738d357c04e3b"></a>
  **LMX example · `H5Pget_external_count`**

  Compare the result of `H5Pget_external_count` with a threshold of 16, including the boundary.

  ```lm2
  int:
      measured := document\hdf5\hdf5\H5Pget_external_count(plist_id)
      atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:	Returns the number of external files for this dataset.

  </details>

  **C implementation:** [H5Pdcpl.c:2788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-2788)

  Source: [H5Pdcpl.c:2776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-2776) · [H5Ppublic.h:6112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-6112) · [LMX adapter: document.lm2:43686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43686)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1de738d357c04e3b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fill_time`](../../docs/core_catalog/bindings/document.lm2#L53236)

  H5Pget_fill_time() examines the dataset creation property list plist_id to determine when fill values are to be written to a dataset. Valid values returned in `fill_time` are as follows:

  **Result:** \herr_t

  **Call shape [`H5Pget_fill_time`](../../docs/core_catalog/bindings/document.lm2#L53236):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fill_time(input_plist_id input_fill_time)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  <table>
  <tr>
  <td>#H5D_FILL_TIME_IFSET</td>
  <td>Fill values are written to the dataset when storage
  space is allocated only if there is a user-defined fill
  value, i.e., one set with H5Pset_fill_value(). (Default)
  </td>
  </tr>
  <tr>
  <td>#H5D_FILL_TIME_ALLOC</td>
  <td>Fill values are written to the dataset when storage
  space is allocated.</td>
  </tr>
  <tr>
  <td>#H5D_FILL_TIME_NEVER</td>
  <td>Fill values are never written to the dataset.</td>
  </tr>
  </table>

  note: H5Pget_fill_time() is designed to work in coordination with the
  dataset fill value and dataset storage allocation time properties,
  retrieved with the functions H5Pget_fill_value() and
  H5Pget_alloc_time().type == H5FD_MEM_DRAW

  since: 1.6.0

  </details>

  **C implementation:** [H5Pdcpl.c:3582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-3582)

  Source: [H5Ppublic.h:6129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-6129) · [LMX adapter: document.lm2:53226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53226) · [H5Ppublic.h:6172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-6172) · [LMX adapter: document.lm2:53226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53226)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_be646090f00f23da).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fill_value`](../../docs/core_catalog/bindings/document.lm2#L52130)

  value H5Pget_fill_value() returns the dataset fill value defined in the dataset creation property list `plist_id.` The fill value is returned through the `value` pointer and will be converted to the datatype specified by `type_id.` This datatype may differ from the fill value datatype in the property list, but the HDF5 library must be able to convert between the two datatypes.

  **Result:** \herr_t

  **Call shape [`H5Pget_fill_value`](../../docs/core_catalog/bindings/document.lm2#L52130):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fill_value(input_plist_id input_type_id input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the fill value is undefined, i.e., set to NULL in the
  property list, H5Pget_fill_value() will return an error.
  H5Pfill_value_defined() should be used to check for this
  condition before H5Pget_fill_value() is called.

  Memory must be allocated by the calling application.

  note: H5Pget_fill_value() is designed to coordinate with the dataset
  storage allocation time and fill value write time properties,
  which can be retrieved with the functions H5Pget_alloc_time()
  and H5Pget_fill_time(), respectively.

  since: 1.0.0

  </details>

  **C implementation:** [H5Pdcpl.c:3280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-3280)

  Source: [H5Ppublic.h:6173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-6173) · [LMX adapter: document.lm2:52117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52117) · [H5Ppublic.h:6209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-6209) · [LMX adapter: document.lm2:52117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52117)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_02de394fb483fee3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_filter1`](../../docs/core_catalog/bindings/document.lm2#L57174)

  H5Pget_filter1() returns information about a filter, specified by its filter number, in a filter pipeline, specified by the property list with which it is associated.

  **Result:** Returns the filter identifier if successful;  Otherwise returns
  a negative value. See: #H5Z_filter_t

  **Call shape [`H5Pget_filter1`](../../docs/core_catalog/bindings/document.lm2#L57174):**

  ```lm2
  document\hdf5\hdf5\H5Pget_filter1(input_plist_id input_filter input_flags input_cd_nelmts input_cd_values input_namelen input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  plist_id must be a dataset or group creation property list.

  filter is a value between zero and N-1, as described in
  H5Pget_nfilters(). The function will return a negative value
  if the filter number is out of range.

  The structure of the `flags` argument is discussed in
  H5Pset_filter().

  On input, `cd_nelmts` indicates the number of entries in the
  cd_values array, as allocated by the caller; on return,
  cd_nelmts contains the number of values defined by the filter.

  If `name` is a pointer to an array of at least `namelen`
  bytes, the filter name will be copied into that array. The name
  will be null terminated if `namelen` is large enough. The
  filter name returned will be the name appearing in the file, the
  name registered for the filter, or an empty string.

  1.8.5 Function extended to work with group creation property
  lists.
  1.8.0 N-bit and scale-offset filters added.
  1.8.0 Function H5Pget_filter() renamed to H5Pget_filter1() and
  deprecated in this release.
  1.6.4 `filter` parameter type changed to unsigned.

  deprecated: When was this function deprecated?

  since: 1.0.0

  </details>

  **C implementation:** [H5Pocpl.c:1643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=en#line-1643)

  Source: [H5Ppublic.h:10420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-10420) · [LMX adapter: document.lm2:57153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57153) · [H5Ppublic.h:10475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-10475) · [LMX adapter: document.lm2:57153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57153)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4fc4faf838eab19e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_filter2`](../../docs/core_catalog/bindings/document.lm2#L57148)

  H5Pget_filter2() returns information about a filter specified by its filter number, in a filter pipeline specified by the property list with which it is associated.

  **Result:** Returns a negative value on failure, and the filter identifier
  if successful (see #H5Z_filter_t):
  - #H5Z_FILTER_DEFLATE     Data compression filter,
  employing the gzip algorithm
  - #H5Z_FILTER_SHUFFLE     Data shuffling filter
  - #H5Z_FILTER_FLETCHER32  Error detection filter, employing the
  Fletcher32 checksum algorithm
  - #H5Z_FILTER_SZIP        Data compression filter, employing the
  SZIP algorithm
  - #H5Z_FILTER_NBIT        Data compression filter, employing the
  N-bit algorithm
  - #H5Z_FILTER_SCALEOFFSET Data compression filter, employing the
  scale-offset algorithm

  **Call shape [`H5Pget_filter2`](../../docs/core_catalog/bindings/document.lm2#L57148):**

  ```lm2
  document\hdf5\hdf5\H5Pget_filter2(input_plist_id input_idx input_flags input_cd_nelmts input_cd_values input_namelen input_name input_filter_config)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  plist_id must be a dataset or group creation property list.

  idx is a value between zero and N-1, as described in
  H5Pget_nfilters(). The function will return a negative value if
  the filter number is out of range.

  The structure of the `flags` argument is discussed in
  H5Pset_filter().

  On input, `cd_nelmts` indicates the number of entries in the
  cd_values array, as allocated by the caller; on return,
  cd_nelmts contains the number of values defined by the filter.

  If `name` is a pointer to an array of at least `namelen` bytes,
  the filter name will be copied into that array. The name will be
  null terminated if `namelen` is large enough. The filter name
  returned will be the name appearing in the file, the name
  registered for the filter, or an empty string.

  filter_config is the bit field described in
  H5Zget_filter_info().

  1.8.5 Function extended to work with group creation property
  lists.

  since: 1.8.0

  </details>

  **C implementation:** [H5Pocpl.c:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=en#line-748)

  Source: [H5Ppublic.h:2075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-2075) · [LMX adapter: document.lm2:57121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57121) · [H5Ppublic.h:2136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-2136) · [LMX adapter: document.lm2:57121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57121)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_db838ca24061b40b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_filter_by_id1`](../../docs/core_catalog/bindings/document.lm2#L47746)

  H5Pget_filter_by_id1() returns information about a filter, specified in `id`, a filter identifier.

  **Result:** Returns a non-negative value if successful;  Otherwise returns
  a negative value.

  **Call shape [`H5Pget_filter_by_id1`](../../docs/core_catalog/bindings/document.lm2#L47746):**

  ```lm2
  document\hdf5\hdf5\H5Pget_filter_by_id1(input_plist_id input_id input_flags input_cd_nelmts input_cd_values input_namelen input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  plist_id must be a dataset or group creation property list and
  id must be in the associated filter pipeline.

  The `id` and `flags` parameters are used in the same
  manner as described in the discussion of H5Pset_filter().

  Aside from the fact that they are used for output, the parameters
  cd_nelmts and `cd_values`[] are used in the same manner as
  described in the discussion of H5Pset_filter().
  On input, the `cd_nelmts` parameter indicates the number of entries
  in the `cd_values`[] array allocated by the calling program;
  on exit it contains the number of values defined by the filter.

  On input, the `namelen` parameter indicates the number of
  characters allocated for the filter name by the calling program
  in the array `name`[]. On exit `name`[] contains the name of the
  filter with one character of the name in each element of the array.

  If the filter specified in `id` is not set for the property
  list, an error will be returned and this function will fail.

  1.8.5 Function extended to work with group creation property
  lists.
  1.8.0 Function H5Pget_filter_by_id() renamed to
  H5Pget_filter_by_id1() and deprecated in this release.

  deprecated: As of HDF5-1.8 this function was deprecated in favor of
  H5Pget_filter_by_id2() or the macro H5Pget_filter_by_id().

  since: 1.6.0

  </details>

  **C implementation:** [H5Pocpl.c:1720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=en#line-1720)

  Source: [H5Ppublic.h:10478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-10478) · [LMX adapter: document.lm2:47727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47727) · [H5Ppublic.h:10532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-10532) · [LMX adapter: document.lm2:47727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47727)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_294fa83d295d95bf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_filter_by_id2`](../../docs/core_catalog/bindings/document.lm2#L47722)

  H5Pget_filter_by_id2() returns information about the filter specified in `filter_id`, a filter identifier.

  **Result:** \herr_t

  **Call shape [`H5Pget_filter_by_id2`](../../docs/core_catalog/bindings/document.lm2#L47722):**

  ```lm2
  document\hdf5\hdf5\H5Pget_filter_by_id2(input_plist_id input_filter_id input_flags input_cd_nelmts input_cd_values input_namelen input_name input_filter_config)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  plist_id must be a dataset or group creation property list
  and `filter_id` must be in the associated filter pipeline.

  The `filter_id` and `flags` parameters are used in the same
  manner as described in the discussion of H5Pset_filter().

  Aside from the fact that they are used for output, the
  parameters `cd_nelmts` and `cd_values`[] are used in the same
  manner as described in the discussion of H5Pset_filter(). On
  input, the `cd_nelmts` parameter indicates the number of
  entries in the `cd_values`[] array allocated by the calling
  program; on exit it contains the number of values defined by
  the filter.

  On input, the `namelen` parameter indicates the number of
  characters allocated for the filter name by the calling program
  in the array `name`[]. On exit `name`[] contains the name of the
  filter with one character of the name in each element of the
  array.

  filter_config is the bit field described in
  H5Zget_filter_info().

  If the filter specified in `filter_id` is not set for the
  property list, an error will be returned and
  H5Pget_filter_by_id2() will fail.

  1.8.5 Function extended to work with group creation property
  lists.

  since: 1.8.0

  </details>

  **C implementation:** [H5Pocpl.c:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=en#line-873)

  Source: [H5Ppublic.h:2139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-2139) · [LMX adapter: document.lm2:47701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47701) · [H5Ppublic.h:2194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-2194) · [LMX adapter: document.lm2:47701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47701)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a3607476dd3a0206).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_layout`](../../docs/core_catalog/bindings/document.lm2#L43586)

  1.10.0 #H5D_VIRTUAL added in this release.

  **Result:** Success:	The layout type

  Failure:	H5D_LAYOUT_ERROR (negative)

  -------------------------------------------------------------------------

  **Call shape [`H5Pget_layout`](../../docs/core_catalog/bindings/document.lm2#L43586):**

  ```lm2
  document\hdf5\hdf5\H5Pget_layout(input_plist_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:	H5Pget_layout

  Purpose:	Retrieves layout type of a dataset creation property list.

  since: 1.0.0

  </details>

  **C implementation:** [H5Pdcpl.c:1968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-1968)

  Source: [H5Pdcpl.c:1956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-1956) · [H5Ppublic.h:6210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-6210) · [LMX adapter: document.lm2:43578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43578)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_560f15d0e02a24bd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_nfilters`](../../docs/core_catalog/bindings/document.lm2#L43702)

  ------------------------------------------------------------------------- Function: H5Pget_nfilters

  **Result:** Success:    Number of filters or zero if there are none.

  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Pget_nfilters`](../../docs/core_catalog/bindings/document.lm2#L43702):**

  ```lm2
  document\hdf5\hdf5\H5Pget_nfilters(input_plist_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:    Returns the number of filters in the data or link
  pipeline depending on whether PLIST_ID is a dataset creation
  or group creation property list.  In each pipeline the
  filters are numbered from zero through N-1 where N is the
  value returned by this function.  During output to the file
  the filters of a pipeline are applied in increasing order
  (the inverse is true for input).

  </details>

  **C implementation:** [H5Pocpl.c:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=en#line-703)

  Source: [H5Pocpl.c:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=en#line-685) · [H5Ppublic.h:2197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-2197) · [LMX adapter: document.lm2:43686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43686)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_79220331d46095d3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_virtual_count`](../../docs/core_catalog/bindings/document.lm2#L55284)

  H5Pget_virtual_count() gets the number of mappings for a virtual dataset that has the creation property list specified by `dcpl_id.`

  **Result:** \herr_t

  **Call shape [`H5Pget_virtual_count`](../../docs/core_catalog/bindings/document.lm2#L55284):**

  ```lm2
  document\hdf5\hdf5\H5Pget_virtual_count(input_dcpl_id input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  \see_virtual

  since: 1.10.0

  </details>

  **C implementation:** [H5Pdcpl.c:2322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-2322)

  Source: [H5Ppublic.h:6245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-6245) · [LMX adapter: document.lm2:55274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55274) · [H5Ppublic.h:6264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-6264) · [LMX adapter: document.lm2:55274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55274)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9f1eb96f0da15501).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_virtual_dsetname`](../../docs/core_catalog/bindings/document.lm2#L56358)

  H5Pget_virtual_dsetname() takes the dataset creation property list for the virtual dataset, `dcpl_id`, the mapping index, index, the size of the dataset name for a source dataset, size, and retrieves the name of the source dataset used in the mapping.

  **Result:** Returns the length of the dataset name if successful;
  otherwise returns a negative value.

  **Call shape [`H5Pget_virtual_dsetname`](../../docs/core_catalog/bindings/document.lm2#L56358):**

  ```lm2
  document\hdf5\hdf5\H5Pget_virtual_dsetname(input_dcpl_id input_index input_name input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Up to `size` characters of the dataset name are returned in
  name; additional characters, if any, are not returned to
  the user application.

  \details_namelen{dataset,H5Pget_virtual_dsetname}

  \see_virtual

  since: 1.10.0

  </details>

  **C implementation:** [H5Pdcpl.c:2573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-2573)

  Source: [H5Ppublic.h:6265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-6265) · [LMX adapter: document.lm2:56341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56341) · [H5Ppublic.h:6300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-6300) · [LMX adapter: document.lm2:56341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56341)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4fcce685634f382a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_virtual_filename`](../../docs/core_catalog/bindings/document.lm2#L56372)

  H5Pget_virtual_filename() takes the dataset creation property list for the virtual dataset, `dcpl_id`, the mapping index, index, the size of the filename for a source dataset, size, and retrieves the name of the file for a source dataset used in the mapping.

  **Result:** Returns the length of the filename if successful; otherwise
  returns a negative value.

  **Call shape [`H5Pget_virtual_filename`](../../docs/core_catalog/bindings/document.lm2#L56372):**

  ```lm2
  document\hdf5\hdf5\H5Pget_virtual_filename(input_dcpl_id input_index input_name input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Up to `size` characters of the filename are returned in
  name; additional characters, if any, are not returned to
  the user application.

  \details_namelen{file,H5Pget_virtual_filename}

  \see_virtual

  since: 1.10.0

  </details>

  **C implementation:** [H5Pdcpl.c:2516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-2516)

  Source: [H5Ppublic.h:6301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-6301) · [LMX adapter: document.lm2:56341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56341) · [H5Ppublic.h:6337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-6337) · [LMX adapter: document.lm2:56341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56341)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_dbd4476ee1273b55).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_virtual_prefix`](../../docs/core_catalog/bindings/document.lm2#L54168)

  H5Pget_virtual_prefix() retrieves the prefix applied to the path of any VDS source files traversed.

  **Result:** If successful, returns a non-negative value specifying the size
  in bytes of the prefix without the NULL terminator; otherwise
  returns a negative value.

  **Call shape [`H5Pget_virtual_prefix`](../../docs/core_catalog/bindings/document.lm2#L54168):**

  ```lm2
  document\hdf5\hdf5\H5Pget_virtual_prefix(input_dapl_id input_prefix input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  When an VDS source file is traversed, the prefix is retrieved
  from the dataset access property list `dapl_id`, returned
  in the user-allocated buffer pointed to by `prefix`, and
  prepended to the filename stored in the VDS virtual file, set
  with H5Pset_virtual().

  The size in bytes of the prefix, including the NULL terminator,
  is specified in `size.` If `size` is unknown, a preliminary
  H5Pget_virtual_prefix() call with the pointer `prefix` set to
  NULL will return the size of the prefix without the NULL
  terminator.

  \see_virtual

  since: 1.10.2

  </details>

  **C implementation:** [H5Pdapl.c:1522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=en#line-1522)

  Source: [H5Ppublic.h:7415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-7415) · [LMX adapter: document.lm2:54143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54143) · [H5Ppublic.h:7448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-7448) · [LMX adapter: document.lm2:54143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54143)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2226dcec307636c1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_virtual_printf_gap`](../../docs/core_catalog/bindings/document.lm2#L54628)

  H5Pget_virtual_printf_gap() returns the maximum number of missing printf-style files and/or datasets for determining the extent of an unlimited virtual dataaset, `gap_size`, using the access property list for the virtual dataset, `dapl_id.`

  **Result:** \herr_t

  **Call shape [`H5Pget_virtual_printf_gap`](../../docs/core_catalog/bindings/document.lm2#L54628):**

  ```lm2
  document\hdf5\hdf5\H5Pget_virtual_printf_gap(input_dapl_id input_gap_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The default library value for `gap_size` is 0 (zero).

  since: 1.10.0

  </details>

  **C implementation:** [H5Pdapl.c:1255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=en#line-1255)

  Source: [H5Ppublic.h:7449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-7449) · [LMX adapter: document.lm2:54616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54616) · [H5Ppublic.h:7474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-7474) · [LMX adapter: document.lm2:54616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54616)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8840ee1a0ac095c1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_virtual_spatial_tree`](../../docs/core_catalog/bindings/document.lm2#L54914)

  H5Pget_virtual_spatial_tree() retrieves the <i>use spatial tree</i> flag setting for the dataset creation property list `dcpl_id.` This setting determines whether a dataset created with the dataset creation property list `dcpl_id` will construct a spatial tree and use it in an attempt to optimize certain operations. The setting value is returned in the boolean pointer use_tree.

  **Result:** \herr_t

  Failure: Negative value (FAIL)
  Success: Non-negative value (SUCCEED)

  -----------------------------------------------------------------------------

  **Call shape [`H5Pget_virtual_spatial_tree`](../../docs/core_catalog/bindings/document.lm2#L54914):**

  ```lm2
  document\hdf5\hdf5\H5Pget_virtual_spatial_tree(input_dcpl_id input_use_tree)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Use of a spatial tree will accelerate the process of searching through mappings
  to determine which contain intersections with the user's selection region.
  With the tree disabled, all mappings will simply be iterated through and
  checked directly.

  Certain workflows may find that tree creation overhead outweighs the time saved
  on reads. In this case, disabling this property will lead to a performance improvement,
  though it is expected that almost all cases will benefit from the tree on net.

  -----------------------------------------------------------------------------
  Function: H5Pget_virtual_spatial_tree

  Purpose:

  Access the flag for whether or not datasets created by the given dcpl
  construct a spatial tree and use it when searching over VDS mappings

  Use of a spatial tree will accelerate the process of searching through mappings
  to determine which contain intersections with the user's selection region.
  With the tree disabled, all mappings will simply be iterated through and
  checked directly.

  Certain workflows may find that tree creation overhead outweighs the time saved
  on reads. In this case, disabling this property will lead to a performance improvement,
  though it is expected that almost all cases will benefit from the tree on net.

  since: 2.0.0

  </details>

  **C implementation:** [H5Pdapl.c:1584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=en#line-1584)

  Source: [H5Pdapl.c:1559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=en#line-1559) · [H5Ppublic.h:6039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-6039) · [LMX adapter: document.lm2:54901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54901)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4832d7e065e065f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_virtual_srcspace`](../../docs/core_catalog/bindings/document.lm2#L56024)

  H5Pget_virtual_srcspace() takes the dataset creation property list for the virtual dataset, `dcpl_id`, and the mapping index, `index`, and returns a dataspace identifier for the selection within the source dataset used in the mapping.

  **Result:** \hid_t{valid dataspace identifier}

  Returns a dataspace identifier if successful; otherwise
  returns a negative value.

  -------------------------------------------------------------------------

  **Call shape [`H5Pget_virtual_srcspace`](../../docs/core_catalog/bindings/document.lm2#L56024):**

  ```lm2
  document\hdf5\hdf5\H5Pget_virtual_srcspace(input_dcpl_id input_index)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  \see_virtual

  -------------------------------------------------------------------------
  Function:    H5Pget_virtual_srcspace

  Purpose:     Takes the dataset creation property list for the virtual
  dataset, dcpl_id, and the mapping index, index, and
  returns a dataspace identifier for the selection within
  the source dataset used in the mapping.

  since: 1.10.0

  </details>

  **C implementation:** [H5Pdcpl.c:2416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-2416)

  Source: [H5Pdcpl.c:2402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-2402) · [H5Ppublic.h:6338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-6338) · [LMX adapter: document.lm2:56011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56011)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d4b4032130a1b330).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_virtual_view`](../../docs/core_catalog/bindings/document.lm2#L53330)

  dapl_id

  **Result:** \herr_t

  **Call shape [`H5Pget_virtual_view`](../../docs/core_catalog/bindings/document.lm2#L53330):**

  ```lm2
  document\hdf5\hdf5\H5Pget_virtual_view(input_dapl_id input_view)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  \dapl_id
  H5Pget_virtual_view() takes the virtual dataset access property
  list, `dapl_id`, and retrieves the flag, `view`, set by the
  H5Pset_virtual_view() call.

  \see_virtual

  since: 1.10.0

  </details>

  **C implementation:** [H5Pdapl.c:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=en#line-1114)

  Source: [H5Ppublic.h:7475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-7475) · [LMX adapter: document.lm2:53321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53321) · [H5Ppublic.h:7495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-7495) · [LMX adapter: document.lm2:53321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53321)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8dd681922ce78915).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_virtual_vspace`](../../docs/core_catalog/bindings/document.lm2#L56036)

  H5Pget_virtual_vspace() takes the dataset creation property list for the virtual dataset, `dcpl_id`, and the mapping index, `index`, and returns a dataspace identifier for the selection within the virtual dataset used in the mapping.

  **Result:** \hid_t{valid dataspace identifier}

  Returns a dataspace identifier if successful; otherwise
  returns a negative value.

  -------------------------------------------------------------------------

  **Call shape [`H5Pget_virtual_vspace`](../../docs/core_catalog/bindings/document.lm2#L56036):**

  ```lm2
  document\hdf5\hdf5\H5Pget_virtual_vspace(input_dcpl_id input_index)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  \see_virtual

  -------------------------------------------------------------------------
  Function:    H5Pget_virtual_vspace

  Purpose:     Takes the dataset creation property list for the virtual
  dataset, dcpl_id, and the mapping index, index, and
  returns a dataspace identifier for the selection within
  the virtual dataset used in the mapping.

  since: 1.10.0

  </details>

  **C implementation:** [H5Pdcpl.c:2363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-2363)

  Source: [H5Pdcpl.c:2349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-2349) · [H5Ppublic.h:6363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-6363) · [LMX adapter: document.lm2:56011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56011)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_96e268233d36a46a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pmodify_filter`](../../docs/core_catalog/bindings/document.lm2#L47767)

  H5Pmodify_filter() modifies the specified `filter` in the filter pipeline. `plist_id` must be a dataset or group creation property list.

  **Result:** \herr_t

  **Call shape [`H5Pmodify_filter`](../../docs/core_catalog/bindings/document.lm2#L47767):**

  ```lm2
  document\hdf5\hdf5\H5Pmodify_filter(input_plist_id input_filter input_flags input_cd_nelmts input_cd_values)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The `filter`, `flags` `cd_nelmts`[], and `cd_values`
  parameters are used in the same manner and accept the same
  values as described in the discussion of H5Pset_filter().

  1.8.5 Function extended to work with group creation property
  lists.

  since: 1.6.0

  </details>

  **C implementation:** [H5Pocpl.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=en#line-537)

  Source: [H5Ppublic.h:2254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-2254) · [LMX adapter: document.lm2:47751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47751) · [H5Ppublic.h:2281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-2281) · [LMX adapter: document.lm2:47751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47751)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1701c90f80f656d0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Premove_filter`](../../docs/core_catalog/bindings/document.lm2#L47696)

  H5Premove_filter() removes the specified `filter` from the filter pipeline in the dataset or group creation property list `plist_id.`

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Premove_filter`](../../docs/core_catalog/bindings/document.lm2#L47696):**

  ```lm2
  document\hdf5\hdf5\H5Premove_filter(input_plist_id input_filter)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The `filter` parameter specifies the filter to be removed.
  Valid values for use in `filter` are as follows:

  <table>
  <tr>
  <td>#H5Z_FILTER_ALL</td>
  <td>Removes all filters from the filter pipeline</td>
  </tr>
  <tr>
  <td>#H5Z_FILTER_DEFLATE</td>
  <td>Data compression filter, employing the gzip
  algorithm</td>
  </tr>
  <tr>
  <td>#H5Z_FILTER_SHUFFLE</td>
  <td>Data shuffling filter</td>
  </tr>
  <tr>
  <td>#H5Z_FILTER_FLETCHER32</td>
  <td>Error detection filter, employing the Fletcher32
  checksum algorithm</td>
  </tr>
  <tr>
  <td>#H5Z_FILTER_SZIP</td>
  <td>Data compression filter, employing the SZIP
  algorithm</td>
  </tr>
  <tr>
  <td>#H5Z_FILTER_NBIT</td>
  <td>Data compression filter, employing the N-Bit
  algorithm</td>
  </tr>
  <tr>
  <td>#H5Z_FILTER_SCALEOFFSET</td>
  <td>Data compression filter, employing the scale-offset
  algorithm</td>
  </tr>
  </table>

  Additionally, user-defined filters can be removed with this
  routine by passing the filter identifier with which they were
  registered with the HDF5 library.

  Attempting to remove a filter that is not in the filter
  pipeline is an error.

  1.8.5 Function extended to work with group creation property
  lists.

  -------------------------------------------------------------------------
  Function: H5Premove_filter

  Purpose: Deletes a filter from the dataset creation property list;
  deletes all filters if FILTER is H5Z_FILTER_ALL

  since: 1.6.3

  </details>

  **C implementation:** [H5Pocpl.c:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=en#line-997)

  Source: [H5Pocpl.c:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=en#line-986) · [H5Ppublic.h:2283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-2283) · [LMX adapter: document.lm2:47685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47685)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_dfc9f9ddf8bb5cab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_alloc_time`](../../docs/core_catalog/bindings/document.lm2#L46713)

  H5Pset_alloc_time() sets up the timing for the allocation of storage space for a dataset's raw data. This property is set in the dataset creation property list `plist_id.` Timing is specified in `alloc_time` with one of the following values:

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_alloc_time`](../../docs/core_catalog/bindings/document.lm2#L46713):**

  ```lm2
  document\hdf5\hdf5\H5Pset_alloc_time(input_plist_id input_alloc_time)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  <table>
  <tr>
  <td>#H5D_ALLOC_TIME_DEFAULT</td>
  <td>Allocate dataset storage space at the default time
  (Defaults differ by storage method.)</td>
  </tr>
  <tr>
  <td>#H5D_ALLOC_TIME_EARLY</td>
  <td>Allocate all space when the dataset is created
  (Default for compact datasets.)</td>
  </tr>
  <tr>
  <td>#H5D_ALLOC_TIME_INCR</td>
  <td>Allocate space incrementally, as data is written to
  the dataset (Default for chunked storage datasets.)

  Chunked datasets: Storage space allocation for each
  chunk is deferred until data is written to the chunk.
  Contiguous datasets: Incremental storage space
  allocation for contiguous data is treated as late
  allocation.
  Compact datasets: Incremental allocation is not
  allowed with compact datasets; H5Pset_alloc_time()
  will return an error.</td>
  </tr>
  <tr>
  <td>#H5D_ALLOC_TIME_LATE</td>
  <td>Allocate all space when data is first written to the
  dataset
  (Default for contiguous datasets.)</td>
  </tr>
  </table>

  -------------------------------------------------------------------------
  Function:    H5Pset_alloc_time

  Purpose:     Set space allocation time for dataset during creation.
  Valid values are H5D_ALLOC_TIME_DEFAULT, H5D_ALLOC_TIME_EARLY,
  H5D_ALLOC_TIME_LATE, H5D_ALLOC_TIME_INCR

  note: H5Pset_alloc_time() is designed to work in concert with the
  dataset fill value and fill value write time properties, set
  with the functions H5Pset_fill_value() and H5Pset_fill_time().

  note: See H5Dcreate() for further cross-references.

  since: 1.6.0

  </details>

  **C implementation:** [H5Pdcpl.c:3417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-3417)

  Source: [H5Pdcpl.c:3405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-3405) · [H5Ppublic.h:6388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-6388) · [LMX adapter: document.lm2:46701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46701)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ccefdad4d7b8937e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_chunk`](../../docs/core_catalog/bindings/document.lm2#L52746)

  H5Pset_chunk() sets the size of the chunks used to store a chunked layout dataset. This function is only valid for dataset creation property lists.

  **Result:** \herr_t

  **Call shape [`H5Pset_chunk`](../../docs/core_catalog/bindings/document.lm2#L52746):**

  ```lm2
  document\hdf5\hdf5\H5Pset_chunk(input_plist_id input_ndims input_dim)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The `ndims` parameter currently must be the same size as the
  rank of the dataset.

  The values of the `dim` array define the size of the chunks
  to store the dataset's raw data. The unit of measure for `dim`
  values is dataset elements.

  As a side-effect of this function, the layout of the dataset is
  changed to #H5D_CHUNKED, if it is not already so set.

  note: Chunk size cannot exceed the size of a fixed-size dataset. For
  example, a dataset consisting of a 5x4 fixed-size array cannot be
  defined with 10x10 chunks.

  note: With HDF5 version 2.0.0, creation of datasets with chunks larger than
  4 GiB is now supported. However, doing so will upgrade the file format
  and prevent earlier versions of the library from being able to open the
  dataset. Users must also be aware that some operations will require the
  entire chunk be brought into memory, such as when there is a fill value
  or data filter set.

  These operations will not work on 32 bit systems
  when using chunks with size >= 4 GiB. The file format will be upgraded
  when the size of an unfiltered chunk is greater than 2<sup>32</sup>-1
  which is equal to 4,294,967,295. If a filter grows a chunk from below
  this value to above it, the write may fail since the file format was
  not automatically upgraded.

  To fix this, users can call
  H5Pset_libver_bounds() with #H5F_LIBVER_V200 as the low bound. With the
  new file format, chunk sizes are now limited to 2<sup>64</sup>-1.

  see: H5Pset_layout(), H5Dwrite()

  since: 1.0.0

  </details>

  **C implementation:** [H5Pdcpl.c:2006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-2006)

  Source: [H5Ppublic.h:6446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-6446) · [LMX adapter: document.lm2:52734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52734) · [H5Ppublic.h:6495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-6495) · [LMX adapter: document.lm2:52734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52734)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_445236f296ebe132).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L56445)

  H5Pset_chunk_cache() sets the number of elements, the total number of bytes, and the preemption policy value in the raw data chunk cache on a dataset access property list. After calling this function, the values set in the property list will override the values in the file's file access property list.

  **Result:** \herr_t

  Non-negative on success/Negative on failure
  -------------------------------------------------------------------------

  **Call shape [`H5Pset_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L56445):**

  ```lm2
  document\hdf5\hdf5\H5Pset_chunk_cache(input_dapl_id input_rdcc_nslots input_rdcc_nbytes input_rdcc_w0)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The raw data chunk cache inserts chunks into the cache
  by first computing a hash value using the address of a chunk,
  then using that hash value as the chunk's index into the table
  of cached chunks. The size of this hash table, i.e., and the
  number of possible hash values, is determined by the
  rdcc_nslots parameter. If a different chunk in the cache
  has the same hash value, this causes a collision, which
  reduces efficiency. If inserting the chunk into cache would
  cause the cache to be too big, then the cache is pruned
  according to the `rdcc_w0` parameter.

  Motivation: H5Pset_chunk_cache() is used to adjust the chunk
  cache parameters on a per-dataset basis, as opposed to a global
  setting for the file using H5Pset_cache(). The optimum chunk
  cache parameters may vary widely with different data layout and
  access patterns, so for optimal performance they must be set
  individually for each dataset. It may also be beneficial to
  reduce the size of the chunk cache for datasets whose
  performance is not important in order to save memory space.

  Example `Usage`: The following code sets the chunk cache to
  use a hash table with 12421 elements and a maximum size of
  16 MiB, while using the preemption policy specified for the
  entire file:
  {
  H5Pset_chunk_cache(dapl_id, 12421, 16*1024*1024,
  H5D_CHUNK_CACHE_W0_DEFAULT);}

  Usage `Notes`: The chunk cache size is a property for
  accessing a dataset and is not stored with a dataset or a
  file. To guarantee the same chunk cache settings each time
  the dataset is opened, call H5Dopen() with a dataset access
  property list where the chunk cache size is set by calling
  H5Pset_chunk_cache() for that property list. The property
  list can be used for multiple accesses in the same
  application.

  For files where the same chunk cache size will be
  appropriate for all or most datasets, H5Pset_cache() can
  be called with a file access property list to set the
  chunk cache size for accessing all datasets in the file.

  Both methods can be used in combination, in which case
  the chunk cache size set by H5Pset_cache() will apply
  except for specific datasets where H5Dopen() is called
  with dataset property list with the chunk cache size
  set by H5Pset_chunk_cache().

  In the absence of any cache settings, H5Dopen() will
  by default create an 8 MiB chunk cache for the opened
  dataset. If this size happens to be appropriate, no
  call will be needed to either function to set the
  chunk cache size.

  It is also possible that a change in access pattern
  for later access to a dataset will change the
  appropriate chunk cache size.

  -------------------------------------------------------------------------
  Function:    H5Pset_chunk_cache

  Purpose:    Set the number of objects in the meta data cache and the
  maximum number of chunks and bytes in the raw data chunk cache.
  Once set, these values will override the values in the file access
  property list.  Each of these values can be individually unset
  (or not set at all) by passing the macros:
  H5D_CHUNK_CACHE_NCHUNKS_DEFAULT,
  H5D_CHUNK_CACHE_NSLOTS_DEFAULT, and/or
  H5D_CHUNK_CACHE_W0_DEFAULT
  as appropriate.

  The RDCC_W0 value should be between 0 and 1 inclusive and
  indicates how much chunks that have been fully read or fully
  written are favored for preemption.  A value of zero means
  fully read or written chunks are treated no differently than
  other chunks (the preemption is strictly LRU) while a value
  of one means fully read chunks are always preempted before
  other chunks.

  since: 1.8.3

  </details>

  **C implementation:** [H5Pdapl.c:771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=en#line-771)

  Source: [H5Pdapl.c:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=en#line-746) · [H5Ppublic.h:7572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-7572) · [LMX adapter: document.lm2:56414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56414)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fc08e2e98a73a54c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_chunk_opts`](../../docs/core_catalog/bindings/document.lm2#L56830)

  #H5D_CHUNK_DONT_FILTER_PARTIAL_CHUNKS When enabled, filters are not applied to partial edge chunks. When disabled, partial edge chunks are filtered. Enabling this option will improve performance when appending to the dataset and, when compression filters are used, prevent reallocation of these chunks. Datasets created with this option enabled will be inaccessible with HDF5 library versions before Release 1.10. Default: `Disabled` 0 (zero) Disables option; partial edge chunks will be compressed.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_chunk_opts`](../../docs/core_catalog/bindings/document.lm2#L56830):**

  ```lm2
  document\hdf5\hdf5\H5Pset_chunk_opts(input_plist_id input_opts)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Pset_chunk_opts() sets the edge chunk option in the
  dataset creation property list `dcpl_id.`

  The available option is detailed in the parameters section.
  Only chunks that are not completely filled by the dataset's
  dataspace are affected by this option. Such chunks are
  referred to as partial edge chunks.

  Motivation: H5Pset_chunk_opts() is used to specify storage
  options for chunks on the edge of a dataset's dataspace. This
  capability allows the user to tune performance in cases where
  the dataset size may not be a multiple of the chunk size and
  the handling of partial edge chunks can impact performance.

  -------------------------------------------------------------------------
  Function:    H5Pset_chunk_opts

  Purpose:     Sets the options related to chunked storage for a dataset.
  The storage must already be set to chunked.

  since: 1.10.0

  </details>

  **C implementation:** [H5Pdcpl.c:2615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-2615)

  Source: [H5Pdcpl.c:2604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-2604) · [H5Ppublic.h:6496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-6496) · [LMX adapter: document.lm2:56817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56817)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_72049c3208f9d210).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_deflate`](../../docs/core_catalog/bindings/document.lm2#L56797)

  H5Pset_deflate() sets the deflate compression method and the compression level, `level`, for a dataset or group creation property list, `plist_id.`

  **Result:** \herr_t

  \par_compr_note

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_deflate`](../../docs/core_catalog/bindings/document.lm2#L56797):**

  ```lm2
  document\hdf5\hdf5\H5Pset_deflate(input_plist_id input_level)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The filter identifier set in the property list is
  #H5Z_FILTER_DEFLATE.

  The compression level, `level`, is a value from zero to nine,
  inclusive. A compression level of 0 (zero) indicates no
  compression; compression improves but speed slows progressively
  from levels 1 through 9:

  <table>
  <tr>
  <th>Compression Level</th>
  <th>Gzip Action</th>
  </tr>
  <tr>
  <td>0</td>
  <td>No compression</td>
  </tr>
  <tr>
  <td>1</td>
  <td>Best compression speed; least compression</td>
  </tr>
  <tr>
  <td>2 through 8</td>
  <td>Compression improves; speed degrades</td>
  </tr>
  <tr>
  <td>9</td>
  <td>Best compression ratio; slowest speed</td>
  </tr>
  </table>

  Note that setting the compression level to 0 (zero) does not turn
  off use of the gzip filter; it simply sets the filter to perform
  no compression as it processes the data.

  HDF5 relies on GNU gzip for this compression.

  1.8.5 Function extended to work with group creation property lists.

  -------------------------------------------------------------------------
  Function:    H5Pset_deflate

  Purpose:     Sets the compression method for a dataset or group link
  filter pipeline (depending on whether PLIST_ID is a dataset
  creation or group creation property list) to H5Z_FILTER_DEFLATE
  and the compression level to LEVEL which should be a value
  between zero and nine, inclusive.  Lower compression levels
  are faster but result in less compression.  This is the same
  algorithm as used by the GNU gzip program.

  since: 1.0.0

  </details>

  **C implementation:** [H5Pocpl.c:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=en#line-1044)

  Source: [H5Pocpl.c:1028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=en#line-1028) · [H5Ppublic.h:2437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-2437) · [LMX adapter: document.lm2:56786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56786)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bf5fd97f5dea898c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_external`](../../docs/core_catalog/bindings/document.lm2#L49158)

  The first call to H5Pset_external() sets the external storage property in the property list, thus designating that the dataset will be stored in one or more non-HDF5 file(s) external to the HDF5 file. This call also adds the file name as the first file in the list of external files. Subsequent calls to the function add the named file as the next file in the list.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_external`](../../docs/core_catalog/bindings/document.lm2#L49158):**

  ```lm2
  document\hdf5\hdf5\H5Pset_external(input_plist_id input_name input_offset input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If a dataset is split across multiple files, then the files
  should be defined in order. The total size of the dataset is
  the sum of the `size` arguments for all the external files.
  If the total size is larger than the size of a dataset then
  the dataset can be extended (provided the data space also
  allows the extending).

  The `size` argument specifies the number of bytes reserved
  for data in the external file. If `size` is set to
  #H5F_UNLIMITED, the external file can be of unlimited size
  and no more files can be added to the external files list.
  If `size` is set to 0 (zero), no external file will actually
  be created.

  All of the external files for a given dataset must be specified
  with H5Pset_external() before H5Dcreate() is called to create
  the dataset. If one these files does not exist on the system
  when H5Dwrite() is called to write data to it, the library
  will create the file.

  2.0.0 `offset` parameter type changed to HDoff_t from off_t.

  -------------------------------------------------------------------------
  Function:	H5Pset_external

  Purpose:	Adds an external file to the list of external files. PLIST_ID
  should be an object ID for a dataset creation property list.
  NAME is the name of an external file, OFFSET is the location
  where the data starts in that file, and SIZE is the number of
  bytes reserved in the file for the data.

  If a dataset is split across multiple files then the files
  should be defined in order. The total size of the dataset is
  the sum of the SIZE arguments for all the external files.  If
  the total size is larger than the size of a dataset then the
  dataset can be extended (provided the dataspace also allows
  the extending).

  note: In 1.14.x and earlier, the offset parameter was of type off_t,
  which is a 32-bit signed long value on Windows, which limited
  the valid offset that can be set to 2 GiB.

  since: 1.0.0

  </details>

  **C implementation:** [H5Pdcpl.c:2718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-2718)

  Source: [H5Pdcpl.c:2697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-2697) · [H5Ppublic.h:6594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-6594) · [LMX adapter: document.lm2:49140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-49140)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_069fa8b347fc57c1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fill_time`](../../docs/core_catalog/bindings/document.lm2#L46729)

  H5Pset_fill_time() sets up the timing for writing fill values to a dataset. This property is set in the dataset creation property list `plist_id.` Timing is specified in `fill_time` with one of the following values:

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_fill_time`](../../docs/core_catalog/bindings/document.lm2#L46729):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fill_time(input_plist_id input_fill_time)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  <table>
  <tr>
  <td>#H5D_FILL_TIME_IFSET</td>
  <td>Write fill values to the dataset when storage space is
  allocated only if there is a user-defined fill value,
  i.e.,one set with H5Pset_fill_value(). (Default)</td>
  </tr>
  <tr>
  <td>#H5D_FILL_TIME_ALLOC</td>
  <td>Write fill values to the dataset when storage space is
  allocated.</td>
  </tr>
  <tr>
  <td>#H5D_FILL_TIME_NEVER</td>
  <td>Never write fill values to the dataset.</td>
  </tr>
  </table>

  -------------------------------------------------------------------------
  Function:    H5Pset_fill_time

  Purpose:	Set fill value writing time for dataset.  Valid values are
  H5D_FILL_TIME_ALLOC and H5D_FILL_TIME_NEVER.

  note: H5Pset_fill_time() is designed for coordination with the dataset
  fill value and dataset storage allocation time properties, set
  with the functions H5Pset_fill_value() and H5Pset_alloc_time().
  See H5Dcreate() for further cross-references.

  since: 1.6.0

  </details>

  **C implementation:** [H5Pdcpl.c:3540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-3540)

  Source: [H5Pdcpl.c:3529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-3529) · [H5Ppublic.h:6645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-6645) · [LMX adapter: document.lm2:46718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46718)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b4e3a64e27d555c1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fill_value`](../../docs/core_catalog/bindings/document.lm2#L51856)

  H5Pset_fill_value() sets the fill value for a dataset in the dataset creation property list. `value` is interpreted as being of datatype `type_id.` This datatype may differ from that of the dataset, but the HDF5 library must be able to convert `value` to the dataset datatype when the dataset is created.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_fill_value`](../../docs/core_catalog/bindings/document.lm2#L51856):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fill_value(input_plist_id input_type_id input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The default fill value is 0 (zero), which is interpreted
  according to the actual dataset datatype.

  Setting `value` to NULL indicates that the fill value is to
  be undefined.

  -------------------------------------------------------------------------
  Function:	H5Pset_fill_value

  Purpose:	Set the fill value for a dataset creation property list. The
  VALUE is interpreted as being of type TYPE, which need not
  be the same type as the dataset but the library must be able
  to convert VALUE to the dataset type when the dataset is
  created.  If VALUE is NULL, it will be interpreted as
  undefining fill value.

  note: Applications sometimes write data only to portions of an allocated
  dataset. It is often useful in such cases to fill the unused space
  with a known fill value. This function allows the user application
  to set that fill value; the functions H5Dfill() and
  H5Pset_fill_time(), respectively, provide the ability to apply the
  fill value on demand or to set up its automatic application.

  note: A fill value should be defined so that it is appropriate for the
  application. While the HDF5 default fill value is 0 (zero), it is
  often appropriate to use another value. It might be useful, for
  example, to use a value that is known to be impossible for the
  application to legitimately generate.

  note: H5Pset_fill_value() is designed to work in concert with
  H5Pset_alloc_time() and H5Pset_fill_time(). H5Pset_alloc_time()
  and H5Pset_fill_time() govern the timing of dataset storage
  allocation and fill value write operations and can be important in
  tuning application performance.

  note: See H5Dcreate() for further cross-references.

  since: 1.0.0

  </details>

  **C implementation:** [H5Pdcpl.c:3096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-3096)

  Source: [H5Pdcpl.c:3081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-3081) · [H5Ppublic.h:6687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-6687) · [LMX adapter: document.lm2:51843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51843)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ec0ec699f864c6a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_filter`](../../docs/core_catalog/bindings/document.lm2#L47779)

  H5Pset_filter() adds the specified `filter` identifier and corresponding properties to the end of an output filter pipeline.

  **Result:** \herr_t

  **Call shape [`H5Pset_filter`](../../docs/core_catalog/bindings/document.lm2#L47779):**

  ```lm2
  document\hdf5\hdf5\H5Pset_filter(input_plist_id input_filter input_flags input_cd_nelmts input_cd_values)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  plist_id must be either a dataset creation property list or
  group creation property list identifier. If `plist_id` is a
  dataset creation property list identifier, the filter is added
  to the raw data filter pipeline.

  If `plist_id` is a group creation property list identifier,
  the filter is added to the link filter pipeline, which filters
  the fractal heap used to store most of the link metadata in
  certain types of groups. The only predefined filters that can
  be set in a group creation property list are the gzip filter
  (#H5Z_FILTER_DEFLATE) and the Fletcher32 error detection filter
  (#H5Z_FILTER_FLETCHER32).

  The array `cd_values` contains `cd_nelmts` unsigned integers
  which are auxiliary data for the filter. The values are typically
  used as parameters to control the filter. In a filter's
  set_local method (called from `H5Dcreate`), the values are
  interpreted and possibly modified before they are used to control
  the filter. These, possibly modified values, are then stored in
  the dataset object header as auxiliary data for the filter.

  The `flags` argument is a bit vector with the following
  fields specifying certain general properties of the filter:

  <table>
  <tr>
  <td>#H5Z_FLAG_OPTIONAL</td>
  <td>If this bit is set then the filter is optional. If the
  filter fails (see below) during an H5Dwrite() operation
  then the filter is just excluded from the pipeline for
  the chunk for which it failed; the filter will not
  participate in the pipeline during an H5Dread() of the
  chunk. This is commonly used for compression filters:
  if the filter result would be larger than the input,
  then the compression filter returns failure and the
  uncompressed data is stored in the file.
  This flag should not be set for the Fletcher32 checksum
  filter as it will bypass the checksum filter without
  reporting checksum errors to an application.</td>
  </tr>
  <tr>
  <td>#H5Z_FLAG_MANDATORY</td>
  <td>If the filter is required, that is, set to mandatory,
  and the filter fails, the library's behavior depends
  on whether the chunk cache is in use:
  If the chunk cache is enabled, data chunks will
  be flushed to the file during H5Dclose() and the
  library will return the failure in H5Dclose().
  When the chunk cache is disabled or not big enough,
  or the chunk is being evicted from the cache, the
  failure will happen during H5Dwrite().

  In each case, the library will still write to the file
  all data chunks that were processed by the filter
  before the failure occurred.
  For example, assume that an application creates a
  dataset of four chunks, the chunk cache is enabled and
  is big enough to hold all four chunks, and the filter
  fails when it tries to write the fourth chunk. The
  actual flush of the chunks will happen during
  H5Dclose(), not H5Dwrite(). By the time H5Dclose()
  fails, the first three chunks will have been written
  to the file. Even though H5Dclose() fails, all the
  resources will be released and the file can be closed
  properly.
  If, however, the filter fails on the second chunk, only
  the first chunk will be written to the file as nothing
  further can be written once the filter fails.</td>
  </tr>
  </table>
  The `filter` parameter specifies the filter to be set. Valid
  pre-defined filter identifiers are as follows:

  <table>
  <tr>
  <td>#H5Z_FILTER_DEFLATE</td>
  <td>Data compression filter, employing the gzip
  algorithm</td>
  </tr>
  <tr>
  <td>#H5Z_FILTER_SHUFFLE</td>
  <td>Data shuffling filter</td>
  </tr>
  <tr>
  <td>#H5Z_FILTER_FLETCHER32</td>
  <td>Error detection filter, employing the Fletcher32
  checksum algorithm</td>
  </tr>
  <tr>
  <td>#H5Z_FILTER_SZIP</td>
  <td>Data compression filter, employing the SZIP
  algorithm</td>
  </tr>
  <tr>
  <td>#H5Z_FILTER_NBIT</td>
  <td>Data compression filter, employing the N-Bit
  algorithm</td>
  </tr>
  <tr>
  <td>#H5Z_FILTER_SCALEOFFSET</td>
  <td>Data compression filter, employing the scale-offset
  algorithm</td>
  </tr>
  </table>
  Also see H5Pset_edc_check() and H5Pset_filter_callback().

  1.8.5 Function applied to group creation property lists.

  note: When a non-empty filter pipeline is used with a group creation
  property list, the group will be created with the new group file
  format. The filters will come into play only when dense storage
  is used (see H5Pset_link_phase_change()) and will be applied to
  the group's fractal heap. The fractal heap will contain most of
  the group's link metadata, including link names.

  note: When working with group creation property lists, if you are
  adding a filter that is not in HDF5's set of predefined filters,
  i.e., a user-defined or third-party filter, you must first
  determine that the filter will work for a group. See the
  discussion of the set local and can apply callback functions
  in H5Zregister().

  note: If multiple filters are set for a property list, they will be
  applied to each chunk of raw data for datasets or each block
  of the fractal heap for groups in the order in which they were
  set.

  note: Filters can be applied only to chunked datasets; they cannot be
  used with other dataset storage methods, such as contiguous,
  compact, or external datasets.

  note: Dataset elements of variable-length and dataset region
  reference datatypes are stored in separate structures in the
  file called heaps. Filters cannot currently be applied to
  these heaps.

  note:  Filter Behavior in HDF5:
  Filters can be inserted into the HDF5 pipeline to perform
  functions such as compression and conversion. As such, they are
  a very flexible aspect of HDF5; for example, a user-defined
  filter could provide encryption for an HDF5 dataset.

  note: A filter can be declared as either required or optional.
  Required is the default status; optional status must be
  explicitly declared.

  note: A required filter that fails or is not defined causes an
  entire output operation to fail; if it was applied when the
  data was written, such a filter will cause an input operation
  to fail.

  note: The following table summarizes required filter behavior.
  <table>
  <tr>
  <th></th>
  <th>Required FILTER_X not available</th>
  <th>FILTER_X available</th>
  </tr>
  <tr>
  <td>H5Pset_<FILTER_X></td>
  <td>Will fail.</td>
  <td>Will succeed.</td>
  </tr>
  <tr>
  <td>H5Dwrite with FILTER_X set</td>
  <td>Will fail.</td>
  <td>Will succeed; FILTER_X will be applied to
  the data.</td>
  </tr>
  <tr>
  <td>H5Dread with FILTER_X set</td>
  <td>Will fail.</td>
  <td>Will succeed.</td>
  </tr>
  </table>
  note: An optional filter can be set for an HDF5 dataset even when
  the filter is not available. Such a filter can then be
  applied to the dataset when it becomes available on the
  original system or when the file containing the dataset is
  processed on a system on which it is available.

  note: A filter can be declared as optional through the use of the
  #H5Z_FLAG_OPTIONAL flag with H5Pset_filter().

  note: Consider a situation where one is creating files that will
  normally be used only on systems where the optional (and
  fictional) filter FILTER_Z is routinely available. One can
  create those files on system A, which lacks FILTER_Z, create
  chunked datasets in the files with FILTER_Z defined in the
  dataset creation property list, and even write data to those
  datasets. The dataset object header will indicate that FILTER_Z
  has been associated with this dataset. But since system A does
  not have FILTER_Z, dataset chunks will be written without it
  being applied.

  note: HDF5 has a mechanism for determining whether chunks are
  actually written with the filters specified in the object
  header, so while the filter remains unavailable, system A will
  be able to read the data. Once the file is moved to system B,
  where FILTER_Z is available, HDF5 will apply FILTER_Z to any
  data rewritten or new data written in these datasets. Dataset
  chunks that have been written on system B will then be
  unreadable on system A; chunks that have not been re-written
  since being written on system A will remain readable on system
  A. All chunks will be readable on system B.

  note: The following table summarizes optional filter behavior.
  <table>
  <tr>
  <th></th>
  <th>FILTER_Z not available</th>
  <th>FILTER_Z available  with encode and decode</th>
  <th>FILTER_Z available decode only</th>
  </tr>
  <tr>
  <td>H5Pset_<FILTER_Z></td>
  <td>Will succeed.</td>
  <td>Will succeed.</td>
  <td>Will succeed.</td>
  </tr>
  <tr>
  <td>H5Dread with FILTER_Z set</td>
  <td>Will succeed if FILTER_Z has not actually
  been applied to data.</td>
  <td>Will succeed.</td>
  <td>Will succeed.</td>
  </tr>
  <tr>
  <td>H5Dwrite with FILTER_Z set</td>
  <td>Will succeed;
  FILTER_Z will not be applied to the data.</td>
  <td>Will succeed;
  FILTER_Z will be applied to the data.</td>
  <td>Will succeed;
  FILTER_Z will not be applied to the data.</td>
  </tr>
  </table>
  note: The above principles apply generally in the use of HDF5
  optional filters insofar as HDF5 does as much as possible to
  complete an operation when an optional filter is unavailable.
  (The SZIP filter is an exception to this rule; see H5Pset_szip()
  for details.)

  see: \ref_filter_pipe, `H5G`

  since: 1.6.0

  </details>

  **C implementation:** [H5Pocpl.c:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=en#line-595)

  Source: [H5Ppublic.h:2495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-2495) · [LMX adapter: document.lm2:47751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47751) · [H5Ppublic.h:2761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-2761) · [LMX adapter: document.lm2:47751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47751)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4ad62bb2b585eb8c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_filter_callback`](../../docs/core_catalog/bindings/document.lm2#L47680)

  H5Pset_filter_callback() sets the user-defined filter callback function `func` in the dataset transfer property list `plist_id.`

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_filter_callback`](../../docs/core_catalog/bindings/document.lm2#L47680):**

  ```lm2
  document\hdf5\hdf5\H5Pset_filter_callback(input_plist_id input_func input_op_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The parameter `op_data` is a pointer to user-defined input data for
  the callback function and will be passed through to the callback
  function.

  The callback function `func` defines the actions an application is
  to take when a filter fails. The function prototype is as follows:
  H5Zpublic.h H5Z_filter_func_t_snip
  where `filter` indicates which filter has failed, `buf` and `buf_size`
  are used to pass in the failed data, and op_data is the required
  input data for this callback function.

  Valid callback function return values are #H5Z_CB_FAIL and #H5Z_CB_CONT.

  -------------------------------------------------------------------------
  Function:	H5Pset_filter_callback

  Purpose:     Sets user's callback function for dataset transfer property
  list.  This callback function defines what user wants to do
  if certain filter fails.

  since: 1.6.0

  </details>

  **C implementation:** [H5Pdxpl.c:1319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-1319)

  Source: [H5Pdxpl.c:1307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-1307) · [H5Ppublic.h:8228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-8228) · [LMX adapter: document.lm2:47667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47667)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ecb2af2043b683ee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fletcher32`](../../docs/core_catalog/bindings/document.lm2#L43654)

  1.8.5 Function extended to work with group creation property lists. 1.6.3 Error in checksum calculation on little-endian systems corrected in this release.

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_fletcher32`](../../docs/core_catalog/bindings/document.lm2#L43654):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fletcher32(input_plist_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Pset_fletcher32

  Purpose:     Sets Fletcher32 checksum of EDC for a dataset creation
  property list or group creation property list.

  since: 1.6.0

  </details>

  **C implementation:** [H5Pocpl.c:1087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=en#line-1087)

  Source: [H5Pocpl.c:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=en#line-1076) · [H5Ppublic.h:2763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-2763) · [LMX adapter: document.lm2:43620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43620)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_34c4cf1ba8885dbb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_layout`](../../docs/core_catalog/bindings/document.lm2#L46745)

  H5Pset_layout() sets the type of storage used to store the raw data for a dataset. This function is only valid for dataset creation property lists.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_layout`](../../docs/core_catalog/bindings/document.lm2#L46745):**

  ```lm2
  document\hdf5\hdf5\H5Pset_layout(input_plist_id input_layout)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Valid values for `layout` are:
  - #H5D_COMPACT: Store raw data in the dataset object header
  in file. This should only be used for datasets
  with small amounts of raw data. The raw data
  size limit is 64K (65520 bytes). Attempting
  to create a dataset with raw data larger than
  this limit will cause the H5Dcreate() call to
  fail.
  - #H5D_CONTIGUOUS: Store raw data separately from the object
  header in one large chunk in the file.
  - #H5D_CHUNKED: Store raw data separately from the object header
  as chunks of data in separate locations in
  the file.
  - #H5D_VIRTUAL: Draw raw data from multiple datasets in
  different files.

  Note that a compact storage layout may affect writing data to
  the dataset with parallel applications. See the note in
  H5Dwrite() documentation for details.
  1.10.0 #H5D_VIRTUAL added in this release.

  -------------------------------------------------------------------------
  Function:	H5Pset_layout

  Purpose:	Sets the layout of raw data in the file.

  since: 1.0.0

  </details>

  **C implementation:** [H5Pdcpl.c:1908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-1908)

  Source: [H5Pdcpl.c:1898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-1898) · [H5Ppublic.h:6773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-6773) · [LMX adapter: document.lm2:46734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46734)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7164b772c71a6eb9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_scaleoffset`](../../docs/core_catalog/bindings/document.lm2#L47662)

  H5Pset_scaleoffset() sets the scale-offset filter, #H5Z_FILTER_SCALEOFFSET, for a dataset.

  **Result:** \herr_t

  \par_compr_note

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_scaleoffset`](../../docs/core_catalog/bindings/document.lm2#L47662):**

  ```lm2
  document\hdf5\hdf5\H5Pset_scaleoffset(input_plist_id input_scale_type input_scale_factor)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Generally speaking, scale-offset compression performs a scale and/or
  offset operation on each data value and truncates the resulting
  value to a minimum number of bits (MinBits) before storing it. The
  current scale-offset filter supports integer and floating-point
  datatypes.

  For an integer datatype, the parameter `scale_type` should be set
  to #H5Z_SO_INT (2). The parameter `scale_factor` denotes MinBits.
  If the user sets it to H5Z_SO_INT_MINBITS_DEFAULT (0), the filter
  will calculate MinBits. If `scale_factor` is set to a positive
  integer, the filter does not do any calculation and just uses the
  number as MinBits. However, if the user gives a MinBits that is less
  than what would be generated by the filter, the compression will be
  lossy. Also, the MinBits supplied by the user cannot exceed the
  number of bits to store one value of the dataset datatype.

  For a floating-point datatype, the filter adopts the GRiB data
  packing mechanism, which offers two alternate methods: E-scaling and
  D-scaling. Both methods are lossy compression. If the parameter
  scale_type is set to #H5Z_SO_FLOAT_DSCALE (0), the filter will
  use the D-scaling method; if it is set to #H5Z_SO_FLOAT_ESCALE (1),
  the filter will use the E-scaling method. Since only the D-scaling
  method is implemented, `scale_type` should be set to
  #H5Z_SO_FLOAT_DSCALE or 0.

  When the D-scaling method is used, the original data is "D" scaled
  — multiplied by 10 to the power of `scale_factor`, and the
  "significant" part of the value is moved to the left of the decimal
  point. Care should be taken in setting the decimal `scale_factor`
  so that the integer part will have enough precision to contain the
  appropriate information of the data value. For example, if
  scale_factor is set to 2, the number 104.561 will be 10456.1
  after "D" scaling.

  The last digit 1 is not "significant" and is
  thrown off in the process of rounding. The user should make sure that
  after "D" scaling and rounding, the data values are within the range
  that can be represented by the integer (same size as the
  floating-point type).

  Valid values for scale_type are as follows:

  <table>
  <tr>
  <td>#H5Z_SO_FLOAT_DSCALE (0)</td>
  <td>Floating-point type, using variable MinBits method</td>
  </tr>
  <tr>
  <td>#H5Z_SO_FLOAT_ESCALE (1)</td>
  <td>Floating-point type, using fixed MinBits method</td>
  </tr>
  <tr>
  <td>#H5Z_SO_INT (2)</td>
  <td>Integer type</td>
  </tr>
  </table>

  The meaning of `scale_factor` varies according to the value
  assigned to `scale_type`:

  <table>
  <tr>
  <th>`scale_type` value</th>
  <th>`scale_factor` description</th>
  </tr>
  <tr>
  <td>#H5Z_SO_FLOAT_DSCALE</td>
  <td>Denotes the decimal scale factor for D-scaling and can be
  positive, negative or zero. This is the current
  implementation of the library.</td>
  </tr>
  <tr>
  <td>#H5Z_SO_FLOAT_ESCALE</td>
  <td>Denotes MinBits for E-scaling and must be a positive integer.
  This is not currently implemented by the library.</td>
  </tr>
  <tr>
  <td>#H5Z_SO_INT</td>
  <td>Denotes MinBits and it should be a positive integer or
  #H5Z_SO_INT_MINBITS_DEFAULT (0). If it is less than 0, the
  library will reset it to 0 since it is not implemented.
  </td>
  </tr>
  </table>
  Like other I/O filters supported by the HDF5 library, an
  application using the scale-offset filter must store data with
  chunked storage.

  1.8.8 Fortran90 subroutine introduced in this release.

  -------------------------------------------------------------------------
  Function:    H5Pset_scaleoffset

  Purpose:     Sets scaleoffset filter for a dataset creation property list
  and user-supplied parameters

  Parameters:  scale_factor:
  for integer datatype,
  this parameter will be
  minimum-bits, if this value is set to 0,
  scaleoffset filter will calculate the minimum-bits.

  For floating-point datatype,
  For variable-minimum-bits method, this will be
  the decimal precision of the filter,
  For fixed-minimum-bits method, this will be
  the minimum-bit of the filter.
  1 for floating-point fixed-minimum-bits,
  other values, for integer datatype

  since: 1.8.0

  </details>

  **C implementation:** [H5Pdcpl.c:3036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-3036)

  Source: [H5Pdcpl.c:3010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-3010) · [H5Ppublic.h:6902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-6902) · [LMX adapter: document.lm2:47650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47650)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_695a1cda07a3356d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_shuffle`](../../docs/core_catalog/bindings/document.lm2#L43670)

  ------------------------------------------------------------------------- Function: H5Pset_shuffle

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_shuffle`](../../docs/core_catalog/bindings/document.lm2#L43670):**

  ```lm2
  document\hdf5\hdf5\H5Pset_shuffle(input_plist_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:	Sets the shuffling method for a permanent
  filter to H5Z_FILTER_SHUFFLE
  and bytes of the datatype of the array to be shuffled

  </details>

  **C implementation:** [H5Pdcpl.c:2944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-2944)

  Source: [H5Pdcpl.c:2932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-2932) · [H5Ppublic.h:6737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-6737) · [LMX adapter: document.lm2:43620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43620)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ddd97151353fae5a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_szip`](../../docs/core_catalog/bindings/document.lm2#L57335)

  ------------------------------------------------------------------------- Function: H5Pset_szip

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_szip`](../../docs/core_catalog/bindings/document.lm2#L57335):**

  ```lm2
  document\hdf5\hdf5\H5Pset_szip(input_plist_id input_options_mask input_pixels_per_block)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:	Sets the compression method for a permanent or transient
  filter pipeline (depending on whether PLIST_ID is a dataset
  creation or transfer property list) to H5Z_FILTER_SZIP
  Szip is a special compression package that is said to be good
  for scientific data.

  </details>

  **C implementation:** [H5Pdcpl.c:2879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-2879)

  Source: [H5Pdcpl.c:2865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-2865) · [H5Ppublic.h:7168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-7168) · [LMX adapter: document.lm2:57322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57322)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_12f7bb9990a1241d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_virtual`](../../docs/core_catalog/bindings/document.lm2#L51769)

  src_file_name. The dataset might not exist yet. The dataset name can be specified using a C-style `printf` statement as described below. H5Pset_virtual() maps elements of the virtual dataset (VDS) described by the virtual dataspace identifier `vspace_id` to the elements of the source dataset described by the source dataset dataspace identifier `src_space_id.` The source dataset is identified by the name of the file where it is located, src_file_name, and the name of the dataset, `src_dset_name.`

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_virtual`](../../docs/core_catalog/bindings/document.lm2#L51769):**

  ```lm2
  document\hdf5\hdf5\H5Pset_virtual(input_dcpl_id input_vspace_id input_src_file_name input_src_dset_name input_src_space_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  C-style `printf` Formatting Statements:
  C-style `printf` formatting allows a pattern to be specified in the name
  of a source file or dataset. Strings for the file and dataset names are
  treated as literals except for the following substitutions:
  <table>
  <tr>
  <td>\TText{%%}</td>
  <td>Replaced with a single \TText{%} (percent) character.</td>
  </tr>
  <tr>
  <td> %\<d\>b </td>
  <td>Where  \<d\>  is the virtual dataset dimension axis (0-based)
  and \TText{b} indicates that the block count of the selection in that
  dimension should be used. The full expression (for example, \TText{%0b})
  is replaced with a single numeric value when the mapping is evaluated at
  VDS access time. Example code for many source and virtual dataset mappings
  is available in the "Examples of Source to Virtual Dataset Mapping"
  chapter in the
  <a href="https://\RFCURL/HDF5-VDS-requirements-use-cases-2014-12-10.pdf">
  RFC: HDF5 Virtual Dataset</a>.
  </td>
  </tr>
  </table>
  If the printf form is used for the source file or dataset names, the
  selection in the source dataset's dataspace must be fixed-size.

  If the family driver is used for the source files of a `printf`
  mapping, special care must be taken. In this case the VDS code expands
  the file name with `snprintf` first, then the family driver second. This
  means that, while the format specifier for the VDS block number is
  inserted normally, the format specifier for the family file driver
  member number must be escaped such that it is only recognized as a
  format specifier the second time it is run through `snprintf.` As an
  example one may use \TText{%%06d} as the member file number format
  specifier in the source file name.

  Source File Resolutions:
  When a source dataset residing in a different file is accessed, the
  library will search for the source file `src_file_name` as described
  below:
  If `src_file_name` is a \TText{.} (period) then it refers to the
  file containing the virtual dataset.
  If `src_file_name` is a relative pathname, the following steps are
  performed:
  - The library will get the prefix(es) set in the environment
  variable `HDF5_VDS_PREFIX` and will try to prepend each prefix
  to `src_file_name` to form a new `src_file_name.` If the new
  src_file_name does not exist or if `HDF5_VDS_PREFIX` is not
  set, the library will get the prefix set via H5Pset_virtual_prefix()
  and prepend it to `src_file_name` to form a new `src_file_name.`
  If the new `src_file_name` does not exist or no prefix is being
  set by H5Pset_virtual_prefix() then the path of the file containing
  the virtual dataset is obtained. This path can be the absolute path
  or the current working directory plus the relative path of that
  file when it is created/opened. The library will prepend this path
  to `src_file_name` to form a new `src_file_name.`
  - If the new `src_file_name` does not exist, then the library will
  look for `src_file_name` and will return failure/success accordingly.
  If `src_file_name` is an absolute pathname, the library will first
  try to find `src_file_name.` If `src_file_name` does not exist,
  src_file_name is stripped of directory paths to form a new
  src_file_name. The search for the new `src_file_name` then follows
  the same steps as described above for a relative pathname. See
  examples below illustrating how `src_file_name` is stripped to form
  a new `src_file_name.`

  Note that `src_file_name` is considered to be an absolute pathname when
  the following condition is true:
  For Unix, the first character of `src_file_name` is a slash
  (\TText{/}).\n For example, consider a `src_file_name` of
  {/tmp/A.h5}. If that source file does not exist, the new
  src_file_name after stripping will be \TText{A.h5}.
  For Windows, there are 6 cases:
  1. `src_file_name` is an absolute drive with absolute pathname.\n
  For example, consider a `src_file_name` of \TText{/tmp/A.h5}.
  If that source file does not exist, the new `src_file_name`
  after stripping will be \TText{A.h5}.
  2. `src_file_name` is an absolute pathname without specifying
  drive name.\n For example, consider a `src_file_name` of
  {/tmp/A.h5}. If that source file does not exist, the new
  src_file_name after stripping will be \TText{A.h5}.
  3. `src_file_name` is an absolute drive with relative pathname.\n
  For example, consider a `src_file_name` of \TText{/tmp/A.h5}.
  If that source file does not exist, the new `src_file_name`
  after stripping will be \TText{tmp/A.h5}.
  4. `src_file_name` is in UNC (Uniform Naming Convention) format
  with server name, share name, and pathname.\n
  For example, consider a `src_file_name` of \TText{/tmp/A.h5}.
  If that source file does not exist, the new `src_file_name`
  after stripping will be \TText{A.h5}.
  5. `src_file_name` is in Long UNC (Uniform Naming Convention)
  format with server name, share name, and pathname.\n
  For example, consider a `src_file_name` of \TText{/tmp/A.h5}.
  If that source file does not exist, the new `src_file_name`
  after stripping will be \TText{A.h5}.
  6. `src_file_name` is in Long UNC (Uniform Naming Convention)
  format with an absolute drive and an absolute pathname.\n
  For example, consider a `src_file_name` of \TText{/tmp/A.h5}.
  If that source file does not exist, the new `src_file_name`
  after stripping will be \TText{A.h5}

  1.10.2 A change was made to the method of searching for VDS source files.

  -------------------------------------------------------------------------
  Function:    H5Pset_virtual

  Purpose:     Maps elements of the virtual dataset described by the
  virtual dataspace identifier vspace_id to the elements of
  the source dataset described by the source dataset
  dataspace identifier src_space_id.  The source dataset is
  identified by the name of the file where it is located,
  src_file_name, and the name of the dataset, src_dset_name.

  As a side effect, the layout method is changed to
  H5D_VIRTUAL.

  see: <a href="https://\RFCURL/HDF5-VDS-requirements-use-cases-2014-12-10.pdf">
  Virtual Dataset Overview</a>

  \see_virtual

  since: 1.10.0

  </details>

  **C implementation:** [H5Pdcpl.c:2111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-2111)

  Source: [H5Pdcpl.c:2093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-2093) · [H5Ppublic.h:7170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-7170) · [LMX adapter: document.lm2:51748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51748)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b85f80eea091d7bb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_virtual_prefix`](../../docs/core_catalog/bindings/document.lm2#L48076)

  H5Pset_virtual_prefix() sets the prefix to be applied to the path of any VDS source files traversed. The prefix is prepended to the filename stored in the VDS virtual file, set with H5Pset_virtual().

  **Result:** \herr_t

  Non-negative on success/Negative on failure
  -------------------------------------------------------------------------

  **Call shape [`H5Pset_virtual_prefix`](../../docs/core_catalog/bindings/document.lm2#L48076):**

  ```lm2
  document\hdf5\hdf5\H5Pset_virtual_prefix(input_dapl_id input_prefix)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The prefix is specified in the user-allocated buffer `prefix`
  and set in the dataset access property list `dapl_id.` The
  buffer should not be freed until the property list has been
  closed.

  \see_virtual

  -------------------------------------------------------------------------
  Function:    H5Pset_virtual_prefix

  Purpose:     Set a prefix to be applied to the path of any vds files
  traversed.

  If the prefix starts with ${ORIGIN}, this will be replaced by
  the absolute path of the directory of the HDF5 file containing
  the dataset.

  If the prefix is ".", no prefix will be applied.

  This property can be overwritten by the environment variable
  HDF5_VDS_PREFIX.

  since: 1.10.2

  </details>

  **C implementation:** [H5Pdapl.c:1490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=en#line-1490)

  Source: [H5Pdapl.c:1471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=en#line-1471) · [H5Ppublic.h:7760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-7760) · [LMX adapter: document.lm2:48054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48054)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7a3f67c135f8cb93).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_virtual_printf_gap`](../../docs/core_catalog/bindings/document.lm2#L52411)

  H5Pset_virtual_printf_gap() sets the access property list for the virtual dataset, `dapl_id`, to instruct the library to stop looking for the mapped data stored in the files and/or datasets with the printf-style names after not finding gap_size files and/or datasets. The found source files and datasets will determine the extent of the unlimited virtual dataset with the printf-style mappings.

  **Result:** \herr_t

  Non-negative on success/Negative on failure
  -------------------------------------------------------------------------

  **Call shape [`H5Pset_virtual_printf_gap`](../../docs/core_catalog/bindings/document.lm2#L52411):**

  ```lm2
  document\hdf5\hdf5\H5Pset_virtual_printf_gap(input_dapl_id input_gap_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Consider the following examples where the regularly spaced
  blocks of a virtual dataset are mapped to datasets with the
  names d-1, d-2, d-3, ..., d-N, ... :

  If the dataset d-2 is missing and `gap_size` is set to 0,
  then the virtual dataset will contain only data found
  in d-1.
  If d-2 and d-3 are missing and `gap_size` is set to 2,
  then the virtual dataset will contain the data from
  d-1, d-3, ..., d-N, ... .  The blocks that are mapped to
  d-2 and d-3 will be filled according to the virtual
  dataset's fill value setting.

  \see_virtual

  -------------------------------------------------------------------------
  Function:    H5Pset_virtual_printf_gap

  Purpose:     Sets the access property list for the virtual dataset,
  dapl_id, to instruct the library to stop looking for the
  mapped data stored in the files and/or datasets with the
  printf-style names after not finding gap_size files and/or
  datasets.  The found source files and datasets will
  determine the extent of the unlimited VDS with the printf
  -style mappings.

  For example, if regularly spaced blocks of VDS are mapped
  to datasets with the names d-1, d-2, d-3, ..., d-N, ...,
  and d-2 dataset is missing and gap_size is set to 0, then
  VDS will contain only data found in d-1.  If d-2 and d-3
  are missing and gap_size is set to 2, then VDS will
  contain the data from d-1, d-3, ..., d-N, ....  The blocks
  that are mapped to d-2 and d-3 will be filled according to
  the VDS fill value setting.

  since: 1.10.0

  </details>

  **C implementation:** [H5Pdapl.c:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=en#line-1219)

  Source: [H5Pdapl.c:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=en#line-1195) · [H5Ppublic.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-7786) · [LMX adapter: document.lm2:52397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52397)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_07974b37e92f6369).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_virtual_spatial_tree`](../../docs/core_catalog/bindings/document.lm2#L52866)

  H5Pset_virtual_spatial_tree() sets the use-tree flag for the dataset creation property list `dcpl_id.` Datasets created with the dataset creation property list `dcpl_id` will construct a spatial tree and use it in an attempt to optimize intersection-check operations on mappings when `use_tree` is set to true.

  **Result:** \herr_t

  Failure: Negative value (FAIL)
  Success: Non-negative value (SUCCEED)

  -----------------------------------------------------------------------------

  **Call shape [`H5Pset_virtual_spatial_tree`](../../docs/core_catalog/bindings/document.lm2#L52866):**

  ```lm2
  document\hdf5\hdf5\H5Pset_virtual_spatial_tree(input_dcpl_id input_use_tree)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Use of a spatial tree will accelerate the process of searching through mappings
  to determine which contain intersections with the user's selection region.
  With the tree disabled, all mappings will simply be iterated through and
  checked directly.

  Certain workflows may find that tree creation overhead outweighs the time saved
  on reads. In this case, disabling this property will lead to a performance improvement,
  though it is expected that almost all cases will benefit from the tree on net.

  -----------------------------------------------------------------------------
  Function: H5Pset_virtual_spatial_tree

  Purpose:

  Set the DAPL to construct a spatial tree and use it when searching over
  VDS mappings

  Use of a spatial tree will accelerate the process of searching through mappings
  to determine which contain intersections with the user's selection region.
  With the tree disabled, all mappings will simply be iterated through and
  checked directly.

  Certain workflows may find that tree creation overhead outweighs the time saved
  on reads. In this case, disabling this property will lead to a performance improvement,
  though it is expected that almost all cases will benefit from the tree on net.

  since: 2.0.0

  </details>

  **C implementation:** [H5Pdapl.c:1633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=en#line-1633)

  Source: [H5Pdapl.c:1608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=en#line-1608) · [H5Ppublic.h:6563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-6563) · [LMX adapter: document.lm2:52854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52854)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_88c150cdd15b5f83).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_virtual_view`](../../docs/core_catalog/bindings/document.lm2#L46777)

  H5Pset_virtual_view() takes the access property list for the virtual dataset, `dapl_id`, and the flag, `view`, and sets the VDS view according to the flag value.

  **Result:** \herr_t

  Non-negative on success/Negative on failure
  -------------------------------------------------------------------------

  **Call shape [`H5Pset_virtual_view`](../../docs/core_catalog/bindings/document.lm2#L46777):**

  ```lm2
  document\hdf5\hdf5\H5Pset_virtual_view(input_dapl_id input_view)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `view` is set to #H5D_VDS_FIRST_MISSING, the view includes
  all data before the first missing mapped data. This setting
  provides a view containing only the continuous data starting
  with the dataset's first data element. Any break in
  continuity terminates the view.

  If `view` is set to #H5D_VDS_LAST_AVAILABLE, the view
  includes all available mapped data.

  Missing mapped data is filled with the fill value set in the
  VDS creation property list.

  \see_virtual

  -------------------------------------------------------------------------
  Function:    H5Pset_virtual_view

  Purpose:     Takes the access property list for the virtual dataset,
  dapl_id, and the flag, view, and sets the VDS view
  according to the flag value.  The view will include all
  data before the first missing mapped data found if the
  flag is set to H5D_VDS_FIRST_MISSING or to include all
  available mapped data if the flag is set to
  H5D_VDS_LAST_AVAIALBLE.  Missing mapped data will be
  filled with the fill value according to the VDS creation
  property settings.  For VDS with unlimited mappings, the
  view defines the extent.

  since: 1.10.0

  </details>

  **C implementation:** [H5Pdapl.c:1079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=en#line-1079)

  Source: [H5Pdapl.c:1061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=en#line-1061) · [H5Ppublic.h:7828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-7828) · [LMX adapter: document.lm2:46766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46766)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6865cd34bcebcca2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Caches and buffering

| Arguments | Meaning and use |
| --- | --- |
| `plist_id`, `fapl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `size`, `rdcc_nslots`, `rdcc_nbytes`, `rdcc_w0`, `threshold`, `alignment`, `tconv`, `bkg` | Cache/buffer capacity, hash-slot count and eviction policy; threshold/alignment controls alignment, while tconv/bkg supplies datatype-conversion workspace. |

- [`document\hdf5\H5Pget_alignment`](../../docs/core_catalog/bindings/document.lm2#L54840)

  H5Pget_alignment() retrieves the current settings for alignment properties from a file access property list. The threshold and/or `alignment` pointers may be null pointers (NULL).

  **Result:** \herr_t

  **Call shape [`H5Pget_alignment`](../../docs/core_catalog/bindings/document.lm2#L54840):**

  ```lm2
  document\hdf5\hdf5\H5Pget_alignment(input_fapl_id input_threshold input_alignment)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.0.0

  </details>

  **C implementation:** [H5Pfapl.c:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-1117)

  Source: [H5Ppublic.h:3390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3390) · [LMX adapter: document.lm2:54829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54829) · [H5Ppublic.h:3410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3410) · [LMX adapter: document.lm2:54829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54829)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8501c5765d22aec1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_all_coll_metadata_ops`](../../docs/core_catalog/bindings/document.lm2#L55050)

  H5Pget_all_coll_metadata_ops() retrieves the collective metadata read setting from the access property list `plist_id` into `is_collective.`

  **Result:** \herr_t

  **Call shape [`H5Pget_all_coll_metadata_ops`](../../docs/core_catalog/bindings/document.lm2#L55050):**

  ```lm2
  document\hdf5\hdf5\H5Pget_all_coll_metadata_ops(input_plist_id input_is_collective)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  \sa_metadata_ops

  since: 1.10.0

  </details>

  **C implementation:** [H5Pfapl.c:5210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-5210)

  Source: [H5Ppublic.h:5589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-5589) · [LMX adapter: document.lm2:55039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55039) · [H5Ppublic.h:5608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-5608) · [LMX adapter: document.lm2:55039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55039)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5abb73e13b9bb8e2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_buffer`](../../docs/core_catalog/bindings/document.lm2#L55225)

  H5Pget_buffer() reads values previously set with H5Pset_buffer().

  **Result:** Returns buffer size, in bytes, if successful; otherwise 0 on failure.

  **Call shape [`H5Pget_buffer`](../../docs/core_catalog/bindings/document.lm2#L55225):**

  ```lm2
  document\hdf5\hdf5\H5Pget_buffer(input_plist_id input_tconv input_bkg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  1.6.0 The return type changed from `hsize_t` to `size_t.`
  1.4.0 The return type changed to `hsize_t.`

  since: 1.0.0

  </details>

  **C implementation:** [H5Pdxpl.c:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-1138)

  Source: [H5Ppublic.h:7888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-7888) · [LMX adapter: document.lm2:55215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55215) · [H5Ppublic.h:7910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-7910) · [LMX adapter: document.lm2:55215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55215)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e693514357af6e12).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_cache`](../../docs/core_catalog/bindings/document.lm2#L54880)

  H5Pget_cache() retrieves the maximum possible number of elements in the raw data chunk cache, the maximum possible number of bytes in the raw data chunk cache, and the preemption policy value.

  **Result:** \herr_t

  **Call shape [`H5Pget_cache`](../../docs/core_catalog/bindings/document.lm2#L54880):**

  ```lm2
  document\hdf5\hdf5\H5Pget_cache(input_plist_id input_mdc_nelmts input_rdcc_nslots input_rdcc_nbytes input_rdcc_w0)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Any (or all) arguments may be null pointers, in which case
  the corresponding datum is not returned.

  Note that the `mdc_nelmts` parameter is no longer used.

  1.8.0 Use of the `mdc_nelmts` parameter discontinued.
  Metadata cache configuration is managed with
  H5Pset_mdc_config() and H5Pget_mdc_config()
  1.6.0 The `rdcc_nbytes` and `rdcc_nslots` parameters changed
  from type int to size_t.

  since: 1.0.0

  </details>

  **C implementation:** [H5Pfapl.c:2199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-2199)

  Source: [H5Ppublic.h:3411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3411) · [LMX adapter: document.lm2:54865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54865) · [H5Ppublic.h:3445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3445) · [LMX adapter: document.lm2:54865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54865)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9e46fe4a7350f973).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_coll_metadata_write`](../../docs/core_catalog/bindings/document.lm2#L55060)

  {Default mode:} Independent (\TText{0}) H5Pget_coll_metadata_write() retrieves the collective metadata write setting from the file access property into `is_collective.`

  **Result:** \herr_t

  **Call shape [`H5Pget_coll_metadata_write`](../../docs/core_catalog/bindings/document.lm2#L55060):**

  ```lm2
  document\hdf5\hdf5\H5Pget_coll_metadata_write(input_plist_id input_is_collective)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  \sa_metadata_ops

  since: 1.10.0

  </details>

  **C implementation:** [H5Pfapl.c:5732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-5732)

  Source: [H5Ppublic.h:5638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-5638) · [LMX adapter: document.lm2:55039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55039) · [H5Ppublic.h:5656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-5656) · [LMX adapter: document.lm2:55039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55039)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b1098cf0f63cb096).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_elink_file_cache_size`](../../docs/core_catalog/bindings/document.lm2#L55706)

  H5Pget_elink_file_cache_size() retrieves the number of files that can be held open in an external link open file cache.

  **Result:** \herr_t

  **Call shape [`H5Pget_elink_file_cache_size`](../../docs/core_catalog/bindings/document.lm2#L55706):**

  ```lm2
  document\hdf5\hdf5\H5Pget_elink_file_cache_size(input_plist_id input_efc_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.8.7

  </details>

  **C implementation:** [H5Pfapl.c:2958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-2958)

  Source: [H5Ppublic.h:3584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3584) · [LMX adapter: document.lm2:55696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55696) · [H5Ppublic.h:3600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3600) · [LMX adapter: document.lm2:55696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55696)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f7a2c0659df534fa).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_file_space_page_size`](../../docs/core_catalog/bindings/document.lm2#L54723)

  H5Pget_file_space_page_size() retrieves the file space page size for paged aggregation in the parameter `fsp_size.`

  **Result:** \herr_t

  **Call shape [`H5Pget_file_space_page_size`](../../docs/core_catalog/bindings/document.lm2#L54723):**

  ```lm2
  document\hdf5\hdf5\H5Pget_file_space_page_size(input_plist_id input_fsp_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The library default is 4KB (4096) if `fsp_size` is not
  previously set via a call to H5Pset_file_space_page_size().

  since: 1.10.1

  </details>

  **C implementation:** [H5Pfcpl.c:1414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=en#line-1414)

  Source: [H5Ppublic.h:2837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-2837) · [LMX adapter: document.lm2:54713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54713) · [H5Ppublic.h:2857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-2857) · [LMX adapter: document.lm2:54713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54713)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_00d293aa7993d048).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_meta_block_size`](../../docs/core_catalog/bindings/document.lm2#L54673)

  Returns the current minimum size, in bytes, of new metadata block allocations. This setting is retrieved from the file access property list `fapl_id.`

  **Result:** \herr_t

  **Call shape [`H5Pget_meta_block_size`](../../docs/core_catalog/bindings/document.lm2#L54673):**

  ```lm2
  document\hdf5\hdf5\H5Pget_meta_block_size(input_fapl_id input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This value is set by H5Pset_meta_block_size() and is
  retrieved from the file access property list `fapl_id.`

  since: 1.4.0

  </details>

  **C implementation:** [H5Pfapl.c:2578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-2578)

  Source: [H5Ppublic.h:3933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3933) · [LMX adapter: document.lm2:54663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54663) · [H5Ppublic.h:3952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3952) · [LMX adapter: document.lm2:54663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54663)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f46374cc55dcbad5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_metadata_read_attempts`](../../docs/core_catalog/bindings/document.lm2#L55640)

  H5Pget_metadata_read_attempts() retrieves the number of read attempts that is set in the file access property list `plist_id.`

  **Result:** \herr_t

  **Call shape [`H5Pget_metadata_read_attempts`](../../docs/core_catalog/bindings/document.lm2#L55640):**

  ```lm2
  document\hdf5\hdf5\H5Pget_metadata_read_attempts(input_plist_id input_attempts)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  For a default file access property list, the value retrieved
  will depend on whether the user sets the number of attempts via
  H5Pset_metadata_read_attempts():

  <ul>

  <li>If the number of attempts is set to N, the value
  returned will be N.
  <li>If the number of attempts is not set, the value returned
  will be the default for non-SWMR access (1). SWMR is short
  for single-writer/multiple-reader.
  </ul>

  For the file access property list of a specified HDF5 file,
  the value retrieved will depend on how the file is opened
  and whether the user sets the number of read attempts via
  H5Pset_metadata_read_attempts():

  <ul>
  <li>For a file opened with SWMR access:

  <ul>
  <li> If the number of attempts is set to N, the value
  returned will be N.
  <li> If the number of attempts is not set, the value
  returned will be the default for SWMR access (100).
  </ul>
  <li>For a file opened without SWMR access, the value
  retrieved will always be the default for non-SWMR access
  (1). The value set via H5Pset_metadata_read_attempts() does
  not have any effect on non-SWMR access.
  </ul>

  Failure Modes

  When the input property list is not a file access property list.

  When the library is unable to retrieve the number of read attempts from
  the file access property list.

  Examples

  The first example illustrates the two cases for retrieving the number
  of read attempts from a default file access property list.

  H5Pget_metadata_read_attempts.1.c

  The second example illustrates the two cases for retrieving the
  number of read attempts from the file access property list of a file
  opened with SWMR access.

  H5Pget_metadata_read_attempts.2.c

  The third example illustrates the two cases for retrieving the number
  of read attempts from the file access property list of a file opened
  with non-SWMR access.

  H5Pget_metadata_read_attempts.3.c

  since: 1.10.0

  </details>

  **C implementation:** [H5Pfapl.c:4512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-4512)

  Source: [H5Ppublic.h:3953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3953) · [LMX adapter: document.lm2:55630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55630) · [H5Ppublic.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-4034) · [LMX adapter: document.lm2:55630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55630)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_76c0fb75168c905c).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_page_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L55564)

  H5Pget_page_buffer_size() retrieves `buf_size`, the maximum size in bytes of the page buffer, `min_meta_perc`, the minimum metadata percentage, and `min_raw_perc`, the minimum raw data percentage.

  **Result:** \herr_t

  **Call shape [`H5Pget_page_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L55564):**

  ```lm2
  document\hdf5\hdf5\H5Pget_page_buffer_size(input_plist_id input_buf_size input_min_meta_perc input_min_raw_perc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.10.1

  </details>

  **C implementation:** [H5Pfapl.c:5811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-5811)

  Source: [H5Ppublic.h:4098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-4098) · [LMX adapter: document.lm2:55549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55549) · [H5Ppublic.h:4123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-4123) · [LMX adapter: document.lm2:55549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55549)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_382cd67fd9d28192).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_sieve_buf_size`](../../docs/core_catalog/bindings/document.lm2#L55332)

  H5Pget_sieve_buf_size() retrieves, size, the current maximum size of the data sieve buffer.

  **Result:** \herr_t

  **Call shape [`H5Pget_sieve_buf_size`](../../docs/core_catalog/bindings/document.lm2#L55332):**

  ```lm2
  document\hdf5\hdf5\H5Pget_sieve_buf_size(input_fapl_id input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This value is set by H5Pset_sieve_buf_size() and is retrieved
  from the file access property list fapl_id.

  1.6.0 The `size` parameter has changed from type `hsize_t`
  to `size_t`

  since: 1.4.0

  </details>

  **C implementation:** [H5Pfapl.c:2649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-2649)

  Source: [H5Ppublic.h:4125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-4125) · [LMX adapter: document.lm2:55314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55314) · [H5Ppublic.h:4145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-4145) · [LMX adapter: document.lm2:55314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55314)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a308f143458dd077).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_alignment`](../../docs/core_catalog/bindings/document.lm2#L52650)

  H5Pset_alignment() sets the alignment properties of a file access property list so that any file object greater than or equal in size to `threshold` bytes will be aligned on an address that is a multiple of `alignment.` The addresses are relative to the end of the user block; the alignment is calculated by subtracting the user block size from the absolute file address and then adjusting the address to be a multiple of `alignment.`

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_alignment`](../../docs/core_catalog/bindings/document.lm2#L52650):**

  ```lm2
  document\hdf5\hdf5\H5Pset_alignment(input_fapl_id input_threshold input_alignment)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Default values for `threshold` and `alignment` are one,
  implying no alignment. Generally the default values will
  result in the best performance for single-process access to
  the file. For MPI IO and other parallel systems, choose an
  alignment that is a multiple of the disk block size.

  If the file space handling strategy is set to
  #H5F_FSPACE_STRATEGY_PAGE, then the alignment set via this
  routine is ignored. The file space handling strategy is set
  by H5Pset_file_space_strategy().

  -------------------------------------------------------------------------
  Function:    H5Pset_alignment

  Purpose:    Sets the alignment properties of a file access property list
  so that any file object >= THRESHOLD bytes will be aligned on
  an address which is a multiple of ALIGNMENT.  The addresses
  are relative to the end of the user block; the alignment is
  calculated by subtracting the user block size from the
  absolute file address and then adjusting the address to be a
  multiple of ALIGNMENT.

  Default values for THRESHOLD and ALIGNMENT are one, implying
  no alignment.  Generally the default values will result in
  the best performance for single-process access to the file.
  For MPI-IO and other parallel systems, choose an alignment
  which is a multiple of the disk block size.

  since: 1.0.0

  </details>

  **C implementation:** [H5Pfapl.c:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-1080)

  Source: [H5Pfapl.c:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-1058) · [H5Ppublic.h:4201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-4201) · [LMX adapter: document.lm2:52635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52635)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fcd005d9a9f3ec4f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_all_coll_metadata_ops`](../../docs/core_catalog/bindings/document.lm2#L52964)

  H5Pset_all_coll_metadata_ops() sets the metadata I/O mode for read operations in the access property list `plist_id.`

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_all_coll_metadata_ops`](../../docs/core_catalog/bindings/document.lm2#L52964):**

  ```lm2
  document\hdf5\hdf5\H5Pset_all_coll_metadata_ops(input_plist_id input_is_collective)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  When engaging in parallel I/O, all metadata write operations must be
  collective. If `is_collective` is \TText{1}, this property specifies
  that the HDF5 library will perform all metadata read operations
  collectively; if `is_collective` is \TText{0}, such operations may
  be performed independently.

  Users must be aware that several HDF5 operations can potentially
  issue metadata reads. These include opening a dataset, datatype, or
  group; reading an attribute; or issuing a \Emph{get info} call such
  as getting information for a group with H5Fget_info(). Collective
  I/O requirements must be kept in mind when issuing such calls in the
  context of parallel I/O.

  If this property is collective on a file access property list that
  is used in creating or opening a file, then the HDF5 library will
  assume that all metadata read operations issued on that file
  identifier will be issued collectively from all ranks irrespective
  of the individual setting of a particular operation. If this
  assumption is not adhered to, corruption will be introduced in the
  metadata cache and HDF5's behavior will be undefined.

  Alternatively, a user may wish to avoid setting this property
  globally on the file access property list, and individually set it
  on particular object access property lists (dataset, group, link,
  datatype, attribute access property lists) for certain operations. This will indicate that only the operations issued with such an
  access property list will be called collectively and other
  operations may potentially be called independently.

  There are,
  however, several HDF5 operations that can issue metadata reads but
  have no property list in their function signatures to allow passing
  the collective requirement property. For those operations, the only
  option is to set the global collective requirement property on the
  file access property list; otherwise the metadata reads that can be
  triggered from those operations will be done independently by each
  process.

  Functions that do not accommodate an access property list but that
  might issue metadata reads are listed in `maybe_metadata_reads`.

  -------------------------------------------------------------------------
  Function:    H5Pset_all_coll_metadata_ops

  Purpose:    Tell the library whether the metadata read operations will
  be done collectively (1) or not (0). Default is independent.
  With collective mode, the library will optimize access to
  metadata operations on the file.

  Note:    This routine accepts file access property lists, link
  access property lists, attribute access property lists,
  dataset access property lists, group access property lists
  and named datatype access property lists.

  attention: As noted above, corruption will be introduced into the metadata
  cache and HDF5 library behavior will be undefined when both of the following
  conditions exist:
  - A file is created or opened with a file access property list in which the
  collective metadata I/O property is set to \TText{1}.
  - Any function is called that triggers an independent metadata read while the
  file remains open with that file access property list.

  attention: An approach that avoids this corruption risk is described above.

  \sa_metadata_ops

  since: 1.10.0

  </details>

  **C implementation:** [H5Pfapl.c:5162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-5162)

  Source: [H5Pfapl.c:5144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-5144) · [H5Ppublic.h:5520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-5520) · [LMX adapter: document.lm2:52952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52952)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0049f74eb042f499).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_buffer`](../../docs/core_catalog/bindings/document.lm2#L56291)

  Given a dataset transfer property list, H5Pset_buffer() sets the maximum size for the type conversion buffer and background buffer and optionally supplies pointers to application-allocated buffers. If the buffer size is smaller than the entire amount of data being transferred between the application and the file, and a type conversion buffer or background buffer is required, then strip mining will be used.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_buffer`](../../docs/core_catalog/bindings/document.lm2#L56291):**

  ```lm2
  document\hdf5\hdf5\H5Pset_buffer(input_plist_id input_size input_tconv input_bkg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that there are minimum size requirements for the buffer. Strip
  mining can only break the data up along the first dimension, so the
  buffer must be large enough to accommodate a complete slice that
  encompasses all of the remaining dimensions. For example, when strip
  mining a \TText{100x200x300} hyperslab of a simple data space, the
  buffer must be large enough to hold \TText{1x200x300} data
  elements. When strip mining a \TText{100x200x300x150} hyperslab of a
  simple data space, the buffer must be large enough to hold
  {1x200x300x150} data elements.

  If `tconv` and/or `bkg` are null pointers, then buffers will be
  allocated and freed during the data transfer.

  The default value for the maximum buffer is 1 MiB.

  1.6.0 The `size` parameter has changed from type hsize_t to `size_t.`
  1.4.0 The `size` parameter has changed to type hsize_t.

  -------------------------------------------------------------------------
  Function:	H5Pset_buffer

  Purpose:	Given a dataset transfer property list, set the maximum size
  for the type conversion buffer and background buffer and
  optionally supply pointers to application-allocated buffers.
  If the buffer size is smaller than the entire amount of data
  being transferred between application and file, and a type
  conversion buffer or background buffer is required then
  strip mining will be used.

  If TCONV and/or BKG are null pointers then buffers will be
  allocated and freed during the data transfer.

  since: 1.0.0

  </details>

  **C implementation:** [H5Pdxpl.c:1099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-1099)

  Source: [H5Pdxpl.c:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-1080) · [H5Ppublic.h:8104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-8104) · [LMX adapter: document.lm2:56275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56275)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7ef6e5ada1485523).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_cache`](../../docs/core_catalog/bindings/document.lm2#L52832)

  H5Pset_cache() sets the number of elements, the total number of bytes, and the preemption policy value for all datasets in a file on the file's file access property list.

  **Result:** \herr_t

  **Call shape [`H5Pset_cache`](../../docs/core_catalog/bindings/document.lm2#L52832):**

  ```lm2
  document\hdf5\hdf5\H5Pset_cache(input_plist_id input_mdc_nelmts input_rdcc_nslots input_rdcc_nbytes input_rdcc_w0)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The raw data chunk cache inserts chunks into the cache by first
  computing a hash value using the address of a chunk and then by
  using that hash value as the chunk's index into the table of
  cached chunks. In other words, the size of this hash table and the
  number of possible hash values are determined by the `rdcc_nslots`
  parameter. If a different chunk in the cache has the same hash value,
  a collision will occur, which will reduce efficiency. If inserting
  the chunk into the cache would cause the cache to be too big, then
  the cache will be pruned according to the `rdcc_w0` parameter.

  The `mdc_nelmts` parameter is no longer used; any value passed
  in that parameter will be ignored.

  Motivation: Setting raw data chunk cache parameters
  can be done with H5Pset_cache(), H5Pset_chunk_cache(),
  or a combination of both. H5Pset_cache() is used to
  adjust the chunk cache parameters for all datasets via
  a global setting for the file, and H5Pset_chunk_cache()
  is used to adjust the chunk cache parameters for
  individual datasets. When both are used, parameters
  set with H5Pset_chunk_cache() will override any parameters
  set with H5Pset_cache().

  1.8.0 The use of the `mdc_nelmts` parameter was discontinued.
  Metadata cache configuration is managed with
  H5Pset_mdc_config() and H5Pget_mdc_config().
  1.6.0 The `rdcc_nbytes` and `rdcc_nelmts` parameters
  changed from type int to size_t.

  note: Optimum chunk cache parameters may vary widely depending
  on different data layout and access patterns. For datasets
  with low performance requirements for example, changing
  the cache settings can save memory.

  note:

  Note: Raw dataset chunk caching is not currently
  supported when using the MPI I/O and MPI POSIX file drivers
  in read/write mode; see H5Pset_fapl_mpio(). When using this
  file driver, all calls to H5Dread() and H5Dwrite() will access
  the disk directly, and H5Pset_cache() will have no effect on
  performance.

  note: Raw dataset chunk caching is supported when these drivers are
  used in read-only mode.

  since: 1.0.0

  </details>

  **C implementation:** [H5Pfapl.c:2156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-2156)

  Source: [H5Ppublic.h:4238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-4238) · [LMX adapter: document.lm2:52804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52804) · [H5Ppublic.h:4329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-4329) · [LMX adapter: document.lm2:52804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52804)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f50acf84cfb5fa73).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_coll_metadata_write`](../../docs/core_catalog/bindings/document.lm2#L52975)

  {Default mode:} Independent (\TText{0}) H5Pset_coll_metadata_write() tells the HDF5 library whether to perform metadata writes collectively (1) or independently (0).

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_coll_metadata_write`](../../docs/core_catalog/bindings/document.lm2#L52975):**

  ```lm2
  document\hdf5\hdf5\H5Pset_coll_metadata_write(input_plist_id input_is_collective)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If collective access is selected, then on a flush of the metadata
  cache, all processes will divide the metadata cache entries to be
  flushed evenly among themselves and issue a single MPI-IO collective
  write operation. This is the preferred method when the size of the
  metadata created by the application is large.

  If independent access is selected, the library uses the default
  method for doing metadata I/O either from process zero or
  independently from each process.

  \sa_metadata_ops

  -------------------------------------------------------------------------
  Function:    H5Pset_coll_metadata_write

  Purpose:    Tell the library whether the metadata write operations will
  be done collectively (1) or not (0). Default is independent.

  since: 1.10.0

  </details>

  **C implementation:** [H5Pfapl.c:5257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-5257)

  Source: [H5Pfapl.c:5246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-5246) · [H5Ppublic.h:5609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-5609) · [LMX adapter: document.lm2:52952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52952)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_56270e849418b325).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_elink_file_cache_size`](../../docs/core_catalog/bindings/document.lm2#L56767)

  Motivation

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Upstream example:**

  ```c
  status = H5Pset_elink_file_cache_size(fapl_id, 8);
  ```

  **Call shape [`H5Pset_elink_file_cache_size`](../../docs/core_catalog/bindings/document.lm2#L56767):**

  ```lm2
  document\hdf5\hdf5\H5Pset_elink_file_cache_size(input_plist_id input_efc_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The  external link open file cache  holds files open after
  they have been accessed via an external link. This cache reduces
  the number of times such files are opened when external links are
  accessed repeatedly and can significantly improves performance in
  certain heavy-use situations and when low-level file opens or closes
  are expensive.

  H5Pset_elink_file_cache_size() sets the number of files
  that will be held open in an external link open file
  cache. H5Pget_elink_file_cache_size() retrieves the size of an existing
  cache; and H5Fclear_elink_file_cache() clears an existing cache without
  closing it.

  \fapl_id{plist_id}
  H5Pset_elink_file_cache_size() specifies the number of files
  that will be held open in an external link open file cache.

  The default external link open file cache size is 0 (zero),
  meaning that files accessed via an external link are not
  held open. Setting the cache size to a positive integer
  turns on the cache; setting the size back to zero turns it
  off.

  With this property set, files are placed in the external
  link open file cache cache when they are opened via an
  external link. Files are then held open until either
  they are evicted from the cache or the parent file is
  closed. This property setting can improve performance when
  external links are repeatedly accessed.

  When the cache is full, files will be evicted using a least
  recently used (LRU) scheme; the file which has gone the
  longest time without being accessed through the parent file
  will be evicted and closed if nothing else is holding that
  file open.

  Files opened through external links inherit the parent
  file's file access property list by default, and therefore
  inherit the parent file's external link open file cache
  setting.

  When child files contain external links of their own, the
  caches can form a graph of cached external files. Closing
  the last external reference to such a graph will recursively
  close all files in the graph, even if cycles are present.
  Example

  The following code sets up an external link open file cache that will
  hold open up to 8 files reached through external links:

  -------------------------------------------------------------------------
  Function:    H5Pset_elink_file_cache_size

  Purpose:     Sets the number of files opened through external links
  from the file associated with this fapl to be held open
  in that file's external file cache.  When the maximum
  number of files is reached, the least recently used file
  is closed (unless it is opened from somewhere else).

  since: 1.8.7

  </details>

  **C implementation:** [H5Pfapl.c:2925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-2925)

  Source: [H5Pfapl.c:2911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-2911) · [H5Ppublic.h:4470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-4470) · [LMX adapter: document.lm2:56757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56757)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c31a965b1df644b0).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_file_space_page_size`](../../docs/core_catalog/bindings/document.lm2#L52499)

  H5Pset_file_space_page_size() sets the file space page size fsp_size used in paged aggregation and paged buffering.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_file_space_page_size`](../../docs/core_catalog/bindings/document.lm2#L52499):**

  ```lm2
  document\hdf5\hdf5\H5Pset_file_space_page_size(input_plist_id input_fsp_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  fsp_size has a minimum size of 512. Setting a value less
  than 512 will return an error. The library default size for
  the file space page size when not set is 4096.

  The size set via this routine may not be changed for the life
  of the file.

  -------------------------------------------------------------------------
  Function:    H5Pset_file_space_page_size

  Purpose:     Sets the file space page size for paged aggregation.

  since: 1.10.1

  </details>

  **C implementation:** [H5Pfcpl.c:1378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=en#line-1378)

  Source: [H5Pfcpl.c:1368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=en#line-1368) · [H5Ppublic.h:3076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3076) · [LMX adapter: document.lm2:52488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52488)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f46081bef942e166).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_meta_block_size`](../../docs/core_catalog/bindings/document.lm2#L52442)

  H5Pset_meta_block_size() sets the minimum size, in bytes, of metadata block allocations when #H5FD_FEAT_AGGREGATE_METADATA is set by a VFL driver.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_meta_block_size`](../../docs/core_catalog/bindings/document.lm2#L52442):**

  ```lm2
  document\hdf5\hdf5\H5Pset_meta_block_size(input_fapl_id input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Each raw metadata block is initially allocated to be of the given size.
  Specific metadata objects (e.g., object headers, local heaps, B-trees) are then
  sub-allocated from this block.

  The default setting is 2048 bytes, meaning that the library will
  attempt to aggregate metadata in at least 2K blocks in the file.
  Setting the value to zero (\TText{0}) with this function will turn
  off metadata aggregation, even if the VFL driver attempts to use the
  metadata aggregation strategy.

  Metadata aggregation reduces the number of small data objects in the file that
  would otherwise be required for metadata. The aggregated block of metadata is
  usually written in a single write action and always in a contiguous block,
  potentially significantly improving library and application performance.

  -------------------------------------------------------------------------
  Function:    H5Pset_meta_block_size

  Purpose:    Sets the minimum size of metadata block allocations when
  the H5FD_FEAT_AGGREGATE_METADATA is set by a VFL driver.
  Each "raw" metadata block is allocated to be this size and then
  specific pieces of metadata (object headers, local heaps, B-trees, etc)
  are sub-allocated from this block.

  The default value is set to 2048 (bytes), indicating that metadata
  will be attempted to be bunched together in (at least) 2K blocks in
  the file.  Setting the value to 0 with this API function will
  turn off the metadata aggregation, even if the VFL driver attempts to
  use that strategy.

  since: 1.4.0

  </details>

  **C implementation:** [H5Pfapl.c:2548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-2548)

  Source: [H5Pfapl.c:2528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-2528) · [H5Ppublic.h:5227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-5227) · [LMX adapter: document.lm2:52431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52431)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d8f4b7ecc07da8c5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_metadata_read_attempts`](../../docs/core_catalog/bindings/document.lm2#L56698)

  H5Pset_metadata_read_attempts() sets the number of reads that the library will try when reading checksummed metadata in an HDF5 file opened with SWMR access.

  **Result:** \herr_t

  Failure Modes:
  - When the user sets the number of read attempts to \TText{0}.
  - When the input property list is not a file access property list.
  - When the library is unable to set the number of read attempts in the file access property list.

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_metadata_read_attempts`](../../docs/core_catalog/bindings/document.lm2#L56698):**

  ```lm2
  document\hdf5\hdf5\H5Pset_metadata_read_attempts(input_plist_id input_attempts)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Pset_metadata_read_attempts() sets the number of reads that the library will try when reading checksummed metadata in an HDF5 file opened with SWMR access. When reading such metadata, the library will compare the checksum computed for the metadata just read with the checksum stored within the piece of checksum. When performing SWMR operations on a file, the checksum check might fail when the library reads data on a system that is not atomic. To remedy such situations, the library will repeatedly read the piece of metadata until the check passes or finally fails the read when the allowed number of attempts is reached.

  The number of read attempts used by the library will depend on how the file is
  opened and whether the user sets the number of read attempts via this routine:

  - For a file opened with SWMR access:
  - If the user sets the number of attempts to \TText{N}, the library will use \TText{N}.
  - If the user does not set the number of attempts, the library will use the
  default for SWMR access (\TText{100}).
  - For a file opened with non-SWMR access, the library will always use the default
  for non-SWMR access (\TText{1}). The value set via this routine does not have any effect
  during non-SWMR access.

  Example: The first example illustrates the case in setting the number of read attempts for a file
  opened with SWMR access.

  H5Pset_metadata_read_attempts.c SWMR Access

  Example: The second example illustrates the case in setting the number of
  read attempts for a file opened with non-SWMR access. The value
  set in the file access property list does not have any effect.

  H5Pset_metadata_read_attempts.c non-SWMR Access

  -------------------------------------------------------------------------
  Function:    H5Pset_metadata_read_attempts

  Purpose:    Sets the # of read attempts in the file access property list
  when reading metadata with checksum.
  The # of read attempts set via this routine will only apply
  when opening a file with SWMR access.
  The # of read attempts set via this routine does not have
  any effect when opening a file with non-SWMR access; for this
  case, the # of read attempts will be always be 1.

  note: `Motivation`: On a system that is not atomic, the library might
  possibly read inconsistent metadata with checksum when performing
  single-writer/multiple-reader (SWMR) operations for an HDF5 file. Upon
  encountering such situations, the library will try reading the metadata
  again to obtain consistent data. This routine provides the means to set
  the number of read attempts other than the library default.

  since: 1.10.0

  </details>

  **C implementation:** [H5Pfapl.c:4478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-4478)

  Source: [H5Pfapl.c:4462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-4462) · [H5Ppublic.h:5259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-5259) · [LMX adapter: document.lm2:56683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56683)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2fd311d8a0c0fc72).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_page_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L56571)

  H5Pset_page_buffer_size() sets buf_size, the maximum size in bytes of the page buffer. The default value is zero, meaning that page buffering is disabled. When a non-zero page buffer size is set, the library will enable page buffering if that size is larger or equal than a single page size if a paged file space strategy is enabled using the functions H5Pset_file_space_strategy() and H5Pset_file_space_page_size().

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_page_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L56571):**

  ```lm2
  document\hdf5\hdf5\H5Pset_page_buffer_size(input_plist_id input_buf_size input_min_meta_per input_min_raw_per)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The page buffer layer captures all I/O requests before they are
  issued to the VFD and "caches" them in fixed sized pages. Once the
  total number of pages exceeds the page buffer size, the library
  evicts pages from the page buffer by writing them to the VFD. At
  file close, the page buffer is flushed writing all the pages to the
  file.

  If a non-zero page buffer size is set, and the file space strategy
  is not set to paged or the page size for the file space strategy is
  larger than the page buffer size, the subsequent call to H5Fcreate()
  using the `plist_id` will fail.

  The arguments min_meta_perc and min_raw_perc are to prevent one type
  of data from evicting hot pages of the other type, that is, pushing
  them out of the buffer.  Setting a minimum percentage for each type
  reserves a portion of the page buffer for that type, ensuring both
  metadata and raw data can maintain a presence in the buffer.

  The following constraints apply to min_meta_perc and min_raw_perc:
  - Each must be between 0 and 100 inclusive
  - Their sum must not exceed 100, that is, together they can't reserve
  more than the entire page buffer.

  -------------------------------------------------------------------------
  Function:    H5Pset_page_buffer_size

  Purpose:     Set the maximum page buffering size. This has to be a
  multiple of the page allocation size which must be enabled;
  otherwise file create/open will fail.

  note: As of HDF5 1.14.4, this property will be ignored when an existing
  file is being opened and the file space strategy stored in the
  file isn't paged. This was previously a failure.

  note: As of HDF5 1.14.4, if a file with a paged file space strategy is
  opened with a page size that is smaller than the file's page size,
  the page cache size will be rounded up to the file's page size.
  This was previously a failure.

  The function also allows setting the minimum percentage of pages for
  metadata and raw data to prevent a certain type of data to evict hot
  data of the other type.

  note: As of HDF5 2.0.0, the default page buffer size (0) may be overridden
  in some circumstances, such as when using the ROS3 file driver. To
  forcibly disable the page buffer, call this function with
  buf_size set to 0. To return this setting to the overridable
  default, call this function with buf_size set to
  H5F_PAGE_BUFFER_SIZE_DEFAULT. This macro is only available in HDF5
  2.0.0 and later.

  since: 1.10.1

  </details>

  **C implementation:** [H5Pfapl.c:5767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-5767)

  Source: [H5Pfapl.c:5755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-5755) · [H5Ppublic.h:5741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-5741) · [LMX adapter: document.lm2:56553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56553)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d852bc3692c1f601).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_sieve_buf_size`](../../docs/core_catalog/bindings/document.lm2#L56067)

  H5Pset_sieve_buf_size() sets `size`, the maximum size in bytes of the data sieve buffer, which is used by file drivers that are capable of using data sieving.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_sieve_buf_size`](../../docs/core_catalog/bindings/document.lm2#L56067):**

  ```lm2
  document\hdf5\hdf5\H5Pset_sieve_buf_size(input_fapl_id input_size)
  ```

  <a id="worked-capi_52d495e1e8af5945"></a>
  **LMX example · `H5Pset_sieve_buf_size`**

  Check the HDF5 status after `H5Pset_sieve_buf_size`.

  ```lm2
  document\hdf5\hdf5\herr_t: status := document\hdf5\hdf5\H5Pset_sieve_buf_size(fapl_id size)
  int: failed := status < 0
  ```

  Negative values indicate an error. Zero and positive values pass this check.

  <details>
  <summary>Details from the library documentation</summary>

  The data sieve buffer is used when performing I/O on datasets in the
  file. Using a buffer which is large enough to hold several pieces of
  the dataset being read in for hyperslab selections boosts
  performance by quite a bit.

  The default value is set to 64KiB, indicating that file I/O for raw
  data reads and writes will occur in at least 64KiB blocks. Setting
  the value to zero (\TText{0}) with this API function will turn off
  the data sieving, even if the VFL driver attempts to use that
  strategy.

  Internally, the library checks the storage sizes of the datasets in
  the file. It picks the smaller one between the size from the file
  access property and the size of the dataset to allocate the sieve
  buffer for the dataset in order to save memory usage.

  1.6.0 The `size` parameter has changed from type \TText{hsize_t} to \TText{size_t}.

  -------------------------------------------------------------------------
  Function:    H5Pset_sieve_buf_size

  Purpose:    Sets the maximum size of the data sieve buffer used for file
  drivers which are capable of using data sieving.  The data sieve
  buffer is used when performing I/O on datasets in the file.  Using a
  buffer which is large enough to hold several pieces of the dataset
  being read in for hyperslab selections boosts performance by quite a
  bit.

  The default value is set to 64KB, indicating that file I/O for raw data
  reads and writes will occur in at least 64KB blocks.
  Setting the value to 0 with this API function will turn off the
  data sieving, even if the VFL driver attempts to use that strategy.

  since: 1.4.0

  </details>

  **C implementation:** [H5Pfapl.c:2619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-2619)

  Source: [H5Pfapl.c:2599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-2599) · [H5Ppublic.h:5398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-5398) · [LMX adapter: document.lm2:56056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56056)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_52d495e1e8af5945).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Object creation and name resolution

| Arguments | Meaning and use |
| --- | --- |
| `plist_id`, `lapl_id`, `dcpl_id`, `dapl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `func`, `op_data`, `udata` | An iteration/conversion callback and its user state. The callback receives current-object information according to its contract. |
| `crt_order_flags`, `max_compact`, `min_dense`, `prefix`, `encoding`, `copy_options`, `crt_intmd`, `nlinks` | Creation order, compact/dense storage thresholds, name encoding and link-resolution/copying rules. |

- [`document\hdf5\H5Pget_attr_creation_order`](../../docs/core_catalog/bindings/document.lm2#L55683)

  H5Pget_attr_creation_order() retrieves the settings for tracking and indexing attribute creation order on an object.

  **Result:** \herr_t

  **Call shape [`H5Pget_attr_creation_order`](../../docs/core_catalog/bindings/document.lm2#L55683):**

  ```lm2
  document\hdf5\hdf5\H5Pget_attr_creation_order(input_plist_id input_crt_order_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  plist_id is an object creation property list (`ocpl`),
  as it can be a dataset or group creation property list
  identifier. The term `ocpl` is used when different types
  of objects may be involved.

  crt_order_flags returns flags with the following meanings:

  <table>
  <tr>
  <td>#H5P_CRT_ORDER_TRACKED</td>
  <td>Attribute creation order is tracked but not necessarily
  indexed.</td>
  </tr>
  <tr>
  <td>#H5P_CRT_ORDER_INDEXED </td>
  <td>Attribute creation order is indexed (requires
  #H5P_CRT_ORDER_TRACKED).</td>
  </tr>
  </table>

  If `crt_order_flags` is returned with a value of 0 (zero),
  attribute creation order is neither tracked nor indexed.

  since: 1.8.0

  </details>

  **C implementation:** [H5Pocpl.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=en#line-323)

  Source: [H5Ppublic.h:1997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-1997) · [LMX adapter: document.lm2:55673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55673) · [H5Ppublic.h:2038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-2038) · [LMX adapter: document.lm2:55673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55673)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_cad4aabc935e783c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_attr_phase_change`](../../docs/core_catalog/bindings/document.lm2#L55931)

  H5Pget_attr_phase_change() retrieves threshold values for attribute storage on an object. These thresholds determine the point at which attribute storage changes from compact storage (i.e., storage in the object header) to dense storage (i.e., storage in a heap and indexed with a B-tree).

  **Result:** \herr_t

  **Call shape [`H5Pget_attr_phase_change`](../../docs/core_catalog/bindings/document.lm2#L55931):**

  ```lm2
  document\hdf5\hdf5\H5Pget_attr_phase_change(input_plist_id input_max_compact input_min_dense)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  In the general case, attributes are initially kept in compact
  storage. When the number of attributes exceeds `max_compact`,
  attribute storage switches to dense storage. If the number of
  attributes subsequently falls below `min_dense`, the
  attributes are returned to compact storage.

  If `max_compact` is set to 0 (zero), dense storage always used.

  plist_id is an object creation property list (`ocpl`), as it
  can be a dataset or group creation property list identifier.
  The term `ocpl` is used when different types of objects may be
  involved.

  since: 1.8.0

  </details>

  **C implementation:** [H5Pocpl.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=en#line-240)

  Source: [H5Ppublic.h:2039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-2039) · [LMX adapter: document.lm2:55919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55919) · [H5Ppublic.h:2074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-2074) · [LMX adapter: document.lm2:55919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55919)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_35900957fe045240).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_char_encoding`](../../docs/core_catalog/bindings/document.lm2#L53917)

  H5Pget_char_encoding() retrieves the character encoding used to encode link or attribute names that are created with the property list `plist_id.`

  **Result:** \herr_t

  **Call shape [`H5Pget_char_encoding`](../../docs/core_catalog/bindings/document.lm2#L53917):**

  ```lm2
  document\hdf5\hdf5\H5Pget_char_encoding(input_plist_id input_encoding)
  ```

  <a id="worked-capi_4479170c81290d30"></a>
  **LMX example · `H5Pget_char_encoding`**

  Check the HDF5 status after `H5Pget_char_encoding`.

  ```lm2
  document\hdf5\hdf5\herr_t: status := document\hdf5\hdf5\H5Pget_char_encoding(plist_id encoding)
  int: failed := status < 0
  ```

  Negative values indicate an error. Zero and positive values pass this check.

  <details>
  <summary>Details from the library documentation</summary>

  Valid values for `encoding` are defined in H5Tpublic.h and
  include the following:

  note: H5Pget_char_encoding() retrieves the character set used for an
  HDF5 link or attribute name while H5Tget_cset() retrieves the
  character set used in a character or string datatype.

  since: 1.8.0

  </details>

  **C implementation:** [H5Pstrcpl.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pstrcpl.c&lang=en#line-170)

  Source: [H5Ppublic.h:9282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-9282) · [LMX adapter: document.lm2:53907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53907) · [H5Ppublic.h:9310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-9310) · [LMX adapter: document.lm2:53907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53907)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4479170c81290d30).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_copy_object`](../../docs/core_catalog/bindings/document.lm2#L55654)

  H5Pget_copy_object() retrieves the properties currently specified in the object copy property list `plist_id`, which will be invoked when a new copy is made of an existing object.

  **Result:** \herr_t

  **Call shape [`H5Pget_copy_object`](../../docs/core_catalog/bindings/document.lm2#L55654):**

  ```lm2
  document\hdf5\hdf5\H5Pget_copy_object(input_plist_id input_copy_options)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  copy_options is a bit map indicating the flags, or
  properties, governing object copying that are set in the
  property list `plist_id.`

  The available flags are described in H5Pset_copy_object().

  since: 1.8.0

  </details>

  **C implementation:** [H5Pocpypl.c:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpypl.c&lang=en#line-641)

  Source: [H5Ppublic.h:9876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-9876) · [LMX adapter: document.lm2:55644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55644) · [H5Ppublic.h:9900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-9900) · [LMX adapter: document.lm2:55644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55644)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_32680744179f8e68).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_create_intermediate_group`](../../docs/core_catalog/bindings/document.lm2#L55669)

  H5Pget_create_intermediate_group() determines whether the link creation property list `plist_id` is set to allow functions that create objects in groups different from the current working group to create intermediate groups that may be missing in the path of a new or moved object.

  **Result:** \herr_t

  **Call shape [`H5Pget_create_intermediate_group`](../../docs/core_catalog/bindings/document.lm2#L55669):**

  ```lm2
  document\hdf5\hdf5\H5Pget_create_intermediate_group(input_plist_id input_crt_intmd)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Functions that create objects in or move objects to a group
  other than the current working group make use of this
  property. H5Gcreate_anon() and H5Lmove() are examples of such
  functions.

  If `crt_intmd` is positive, missing intermediate groups will
  be created; if `crt_intmd` is non-positive, missing intermediate
  groups will not be created.

  since: 1.8.0

  </details>

  **C implementation:** [H5Plcpl.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plcpl.c&lang=en#line-167)

  Source: [H5Ppublic.h:8868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-8868) · [LMX adapter: document.lm2:55658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55658) · [H5Ppublic.h:8898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-8898) · [LMX adapter: document.lm2:55658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55658)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_69db0afe4261b570).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_dset_no_attrs_hint`](../../docs/core_catalog/bindings/document.lm2#L54897)

  H5Pget_dset_no_attrs_hint() retrieves the <i>no dataset attributes</i> hint setting for the dataset creation property list `dcpl_id.` This setting is used to inform the library to create minimized dataset object headers when true. The setting value is returned in the boolean pointer minimize.

  **Result:** \herr_t

  **Call shape [`H5Pget_dset_no_attrs_hint`](../../docs/core_catalog/bindings/document.lm2#L54897):**

  ```lm2
  document\hdf5\hdf5\H5Pget_dset_no_attrs_hint(input_dcpl_id input_minimize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.10.5

  </details>

  **C implementation:** [H5Pdcpl.c:3625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-3625)

  Source: [H5Ppublic.h:6016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-6016) · [LMX adapter: document.lm2:54885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54885) · [H5Ppublic.h:6038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-6038) · [LMX adapter: document.lm2:54885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54885)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_17446faf8bde9e76).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_efile_prefix`](../../docs/core_catalog/bindings/document.lm2#L54158)

  H5Pget_efile_prefix() retrieves the file system path prefix for locating external files associated with a dataset that uses external storage. This will be the value set with H5Pset_efile_prefix() or the HDF5 library's default.

  **Result:** Returns the size of `prefix` and the prefix string will be
  stored in `prefix` if successful.
  Otherwise returns a negative value and the contents of `prefix`
  will be undefined.

  **Call shape [`H5Pget_efile_prefix`](../../docs/core_catalog/bindings/document.lm2#L54158):**

  ```lm2
  document\hdf5\hdf5\H5Pget_efile_prefix(input_dapl_id input_prefix input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The value of `size` is the size in bytes of the prefix,
  including the NULL terminator. If the size is unknown, a
  preliminary H5Pget_elink_prefix() call with the pointer
  prefix set to NULL will return the size of the prefix
  without the NULL terminator.

  The `prefix` buffer must be allocated by the caller. In a
  call that retrieves the actual prefix, that buffer must be
  of the size specified in `size.`

  note: See H5Pset_efile_prefix() for a more complete description of
  file location behavior and for notes on the use of the
  HDF5_EXTFILE_PREFIX environment variable.

  since: 1.8.17

  </details>

  **C implementation:** [H5Pdapl.c:1434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=en#line-1434)

  Source: [H5Ppublic.h:7375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-7375) · [LMX adapter: document.lm2:54143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54143) · [H5Ppublic.h:7414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-7414) · [LMX adapter: document.lm2:54143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54143)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e800c65401e263f7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_elink_acc_flags`](../../docs/core_catalog/bindings/document.lm2#L55626)

  H5Pget_elink_acc_flags() retrieves the file access flag used to open an external link target file from the specified link access property list.

  **Result:** \herr_t

  **Call shape [`H5Pget_elink_acc_flags`](../../docs/core_catalog/bindings/document.lm2#L55626):**

  ```lm2
  document\hdf5\hdf5\H5Pget_elink_acc_flags(input_lapl_id input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Valid values for `flags` include:
  #H5F_ACC_RDWR - Files opened through external links will
  be opened with write access
  #H5F_ACC_RDONLY - Files opened through external links will
  be opened with read-only access
  #H5F_ACC_DEFAULT - Files opened through external links will
  be opened with the same access flag as
  the parent file

  The value returned, if it is not #H5F_ACC_DEFAULT, will
  override the default access flag, which is the access flag
  used to open the parent file.

  Example Usage:
  The following code retrieves the external link access flag
  settings on the link access property list `lapl_id` into a
  local variable:

  unsigned acc_flags;
  status = H5Pget_elink_acc_flags(lapl_id, &acc_flags);

  since: 1.8.3

  </details>

  **C implementation:** [H5Plapl.c:1099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plapl.c&lang=en#line-1099)

  Source: [H5Ppublic.h:9353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-9353) · [LMX adapter: document.lm2:55616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55616) · [H5Ppublic.h:9393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-9393) · [LMX adapter: document.lm2:55616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55616)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_eb4f449090c3b624).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_elink_cb`](../../docs/core_catalog/bindings/document.lm2#L53774)

  H5Pget_elink_cb() retrieves the user-defined external link traversal callback function defined in the specified link access property list.

  **Result:** \herr_t

  **Call shape [`H5Pget_elink_cb`](../../docs/core_catalog/bindings/document.lm2#L53774):**

  ```lm2
  document\hdf5\hdf5\H5Pget_elink_cb(input_lapl_id input_func input_op_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The callback function may adjust the file access property
  list and file access flag to use when opening a file through
  an external link. The callback will be executed by the HDF5
  library immediately before opening the target file.

  Failure Modes:  H5Pget_elink_cb() will fail if the link
  access property list identifier, `lapl_id`, is invalid.

  An invalid function pointer or data pointer, `func` or
  op_data respectively, may cause a segmentation fault or an
  invalid memory access.

  Example Usage:  The following code retrieves the external
  link callback settings on the link access property list
  lapl_id into local variables:

  H5L_elink_traverse_t elink_callback_func;
  void *elink_callback_udata;
  status = H5Pget_elink_cb (lapl_id, &elink_callback_func,
  &elink_callback_udata);

  since: 1.8.3

  </details>

  **C implementation:** [H5Plapl.c:1171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plapl.c&lang=en#line-1171)

  Source: [H5Ppublic.h:9394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-9394) · [LMX adapter: document.lm2:53762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53762) · [H5Ppublic.h:9436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-9436) · [LMX adapter: document.lm2:53762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53762)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fd05ed523443128c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_elink_prefix`](../../docs/core_catalog/bindings/document.lm2#L54298)

  H5Pget_elink_prefix() retrieves the prefix applied to the path of any external links traversed.

  **Result:** If successful, returns a non-negative value specifying the size
  in bytes of the prefix without the NULL terminator; otherwise
  returns a negative value.

  **Call shape [`H5Pget_elink_prefix`](../../docs/core_catalog/bindings/document.lm2#L54298):**

  ```lm2
  document\hdf5\hdf5\H5Pget_elink_prefix(input_plist_id input_prefix input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  When an external link is traversed, the prefix is retrieved
  from the link access property list `plist_id`, returned in
  the user-allocated buffer pointed to by `prefix`, and
  prepended to the filename stored in the external link.

  The size in bytes of the prefix, including the NULL terminator,
  is specified in `size.` If size is unknown, a preliminary
  H5Pget_elink_prefix() call with the pointer `prefix` set to
  NULL will return the size of the prefix without the NULL
  terminator.

  since: 1.8.0

  </details>

  **C implementation:** [H5Plapl.c:956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plapl.c&lang=en#line-956)

  Source: [H5Ppublic.h:9460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-9460) · [LMX adapter: document.lm2:54286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54286) · [H5Ppublic.h:9490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-9490) · [LMX adapter: document.lm2:54286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54286)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e0c6fa1856b0eeab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_est_link_info`](../../docs/core_catalog/bindings/document.lm2#L55899)

  H5Pget_est_link_info() retrieves two settings from the group creation property list `plist_id`: the estimated number of links that are expected to be inserted into a group created with the property list and the estimated average length of those link names.

  **Result:** \herr_t

  **Call shape [`H5Pget_est_link_info`](../../docs/core_catalog/bindings/document.lm2#L55899):**

  ```lm2
  document\hdf5\hdf5\H5Pget_est_link_info(input_plist_id input_est_num_entries input_est_name_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The estimated number of links is returned in `est_num_entries.` The
  limit for `est_num_entries` is 64 K.

  The estimated average length of the anticipated link names is returned
  in `est_name_len.` The limit for `est_name_len` is 64 K.

  See `H5G` for a discussion of the available types of HDF5
  group structures.

  since: 1.8.0

  </details>

  **C implementation:** [H5Pgcpl.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pgcpl.c&lang=en#line-372)

  Source: [H5Ppublic.h:8920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-8920) · [LMX adapter: document.lm2:55886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55886) · [H5Ppublic.h:8949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-8949) · [LMX adapter: document.lm2:55886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55886)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ca03412fda38390a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_link_creation_order`](../../docs/core_catalog/bindings/document.lm2#L55692)

  H5Pget_link_creation_order() queries the group or file creation property list, `plist_id`, and returns a flag indicating whether link creation order is tracked and/or indexed in a group.

  **Result:** \herr_t

  **Call shape [`H5Pget_link_creation_order`](../../docs/core_catalog/bindings/document.lm2#L55692):**

  ```lm2
  document\hdf5\hdf5\H5Pget_link_creation_order(input_plist_id input_crt_order_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  See H5Pset_link_creation_order() for a list of valid creation
  order flags, as passed in `crt_order_flags`, and their
  meanings.

  since: 1.8.0

  </details>

  **C implementation:** [H5Pgcpl.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pgcpl.c&lang=en#line-454)

  Source: [H5Ppublic.h:8951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-8951) · [LMX adapter: document.lm2:55673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55673) · [H5Ppublic.h:8974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-8974) · [LMX adapter: document.lm2:55673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55673)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_29c07613c78c3194).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_link_phase_change`](../../docs/core_catalog/bindings/document.lm2#L55941)

  H5Pget_link_phase_change() queries the maximum number of entries for a compact group and the minimum number of links to require before converting a group to a dense form.

  **Result:** \herr_t

  **Call shape [`H5Pget_link_phase_change`](../../docs/core_catalog/bindings/document.lm2#L55941):**

  ```lm2
  document\hdf5\hdf5\H5Pget_link_phase_change(input_plist_id input_max_compact input_min_dense)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  In the compact format, links are stored as messages in the
  group's header. In the dense format, links are stored in a
  fractal heap and indexed with a version 2 B-tree.

  max_compact is the maximum number of links to store as
  header messages in the group header before converting the
  group to the dense format. Groups that are in the compact
  format and exceed this number of links are automatically
  converted to the dense format.

  min_dense is the minimum number of links to store in the
  dense format. Groups which are in dense format and in which
  the number of links falls below this number are automatically
  converted back to the compact format.

  In the compact format, links are stored as messages in the
  group's header. In the dense format, links are stored in a
  fractal heap and indexed with a version 2 B-tree.

  See H5Pset_link_phase_change() for a discussion of
  traditional, compact, and dense group storage.

  since: 1.8.0

  </details>

  **C implementation:** [H5Pgcpl.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pgcpl.c&lang=en#line-276)

  Source: [H5Ppublic.h:8975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-8975) · [LMX adapter: document.lm2:55919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55919) · [H5Ppublic.h:9016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-9016) · [LMX adapter: document.lm2:55919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55919)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f7f5d92168856da3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_nlinks`](../../docs/core_catalog/bindings/document.lm2#L55360)

  H5Pget_nlinks() retrieves the maximum number of soft or user-defined link traversals allowed, `nlinks`, before the library assumes it has found a cycle and aborts the traversal. This value is retrieved from the link access property list plist_id.

  **Result:** \herr_t

  **Call shape [`H5Pget_nlinks`](../../docs/core_catalog/bindings/document.lm2#L55360):**

  ```lm2
  document\hdf5\hdf5\H5Pget_nlinks(input_plist_id input_nlinks)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The limit on the number of soft or user-defined link traversals
  is designed to terminate link traversal if one or more links
  form a cycle. User control is provided because some files may
  have legitimate paths formed of large numbers of soft or
  user-defined links. This property can be used to allow
  traversal of as many links as desired.

  since: 1.8.0

  </details>

  **C implementation:** [H5Plapl.c:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plapl.c&lang=en#line-889)

  Source: [H5Ppublic.h:9491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-9491) · [LMX adapter: document.lm2:55349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55349) · [H5Ppublic.h:9517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-9517) · [LMX adapter: document.lm2:55349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55349)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_56cead3c54be6533).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_object_flush_cb`](../../docs/core_catalog/bindings/document.lm2#L53658)

  H5Pget_object_flush_cb() gets the user-defined callback function that is set in the file access property list fapl_id and stored in the parameter `func.` The callback is invoked whenever an object flush occurs in the file. This routine also obtains the user-defined input data that is passed along to the callback function in the parameter udata.

  **Result:** \herr_t

  **Call shape [`H5Pget_object_flush_cb`](../../docs/core_catalog/bindings/document.lm2#L53658):**

  ```lm2
  document\hdf5\hdf5\H5Pget_object_flush_cb(input_plist_id input_func input_udata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Example

  The example below illustrates the usage of this routine to obtain the
  object flush property values.

  H5Pget_object_flush_cb.c

  since: 1.10.0

  </details>

  **C implementation:** [H5Pfapl.c:4590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-4590)

  Source: [H5Ppublic.h:4068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-4068) · [LMX adapter: document.lm2:53645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53645) · [H5Ppublic.h:4097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-4097) · [LMX adapter: document.lm2:53645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53645)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9aebb393ab673dec).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_attr_creation_order`](../../docs/core_catalog/bindings/document.lm2#L56743)

  H5Pset_attr_creation_order() sets flags for tracking and indexing attribute creation order on an object.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_attr_creation_order`](../../docs/core_catalog/bindings/document.lm2#L56743):**

  ```lm2
  document\hdf5\hdf5\H5Pset_attr_creation_order(input_plist_id input_crt_order_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  plist_id is a dataset or group creation property list
  identifier.

  crt_order_flags contains flags with the following meanings:

  <table>
  <tr>
  <td>#H5P_CRT_ORDER_TRACKED</td>
  <td>Attribute creation order is tracked but not necessarily
  indexed.</td>
  </tr>
  <tr>
  <td>#H5P_CRT_ORDER_INDEXED </td>
  <td>Attribute creation order is indexed (requires
  #H5P_CRT_ORDER_TRACKED).</td>
  </tr>
  </table>

  Default behavior is that attribute creation order is neither
  tracked nor indexed.

  H5Pset_attr_creation_order() can be used to set attribute
  creation order tracking, or to set attribute creation order
  tracking and indexing.

  -------------------------------------------------------------------------
  Function:    H5Pset_attr_creation_order

  Purpose:     Set the flags for creation order of attributes on an object

  note: If a creation order index is to be built, it must be specified in
  the object creation property list. HDF5 currently provides no
  mechanism to turn on attribute creation order tracking at object
  creation time and to build the index later.

  since: 1.8.0

  </details>

  **C implementation:** [H5Pocpl.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=en#line-275)

  Source: [H5Pocpl.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=en#line-265) · [H5Ppublic.h:2349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-2349) · [LMX adapter: document.lm2:56732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56732)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_826f98536e523e06).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_attr_phase_change`](../../docs/core_catalog/bindings/document.lm2#L57288)

  H5Pset_attr_phase_change() sets threshold values for attribute storage on an object. These thresholds determine the point at which attribute storage changes from compact storage (i.e., storage in the object header) to dense storage (i.e., storage in a heap and indexed with a B-tree).

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_attr_phase_change`](../../docs/core_catalog/bindings/document.lm2#L57288):**

  ```lm2
  document\hdf5\hdf5\H5Pset_attr_phase_change(input_plist_id input_max_compact input_min_dense)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  In the general case, attributes are initially kept in compact
  storage. When the number of attributes exceeds `max_compact`,
  attribute storage switches to dense storage. If the number of
  attributes subsequently falls below `min_dense`, the attributes
  are returned to compact storage.

  If `max_compact` is set to 0 (zero), dense storage is always
  used.  `min_dense` must be set to 0 (zero) when `max_compact`
  is 0 (zero).

  plist_id is a dataset or group creation property list
  identifier.

  -------------------------------------------------------------------------
  Function:    H5Pset_attr_phase_change

  Purpose:    Sets the cutoff values for indexes storing attributes
  in object headers for this file.  If more than max_compact
  attributes are in an object header, the attributes will be
  moved to a heap and indexed with a B-tree.
  Likewise, an object header containing fewer than min_dense
  attributes will be converted back to storing the attributes
  directly in the object header.

  If the max_compact is zero then attributes for this object will
  never be stored in the object header but will be always be
  stored in a heap.

  since: 1.8.0

  </details>

  **C implementation:** [H5Pocpl.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=en#line-201)

  Source: [H5Pocpl.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=en#line-181) · [H5Ppublic.h:2399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-2399) · [LMX adapter: document.lm2:57274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57274)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c757ac765130168b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_char_encoding`](../../docs/core_catalog/bindings/document.lm2#L47487)

  H5Pset_char_encoding() sets the character encoding used for the names of links (which provide the names by which objects are referenced) or attributes created with the property list plist_id.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_char_encoding`](../../docs/core_catalog/bindings/document.lm2#L47487):**

  ```lm2
  document\hdf5\hdf5\H5Pset_char_encoding(input_plist_id input_encoding)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Valid values for encoding include the following:

  For example, if the character set for the property list
  plist_id is set to #H5T_CSET_UTF8, link names pointing to
  objects created with the link creation property list
  plist_id will be encoded using the UTF-8 character set.
  Similarly, names of attributes created with the attribute
  creation property list `plist_id` will be encoded as UTF-8.

  ASCII and UTF-8 Unicode are the only currently supported
  character encodings. Extended ASCII encodings (for example,
  ISO 8859) are not supported. This encoding policy is not
  enforced by the HDF5 library. Using encodings other than
  ASCII and UTF-8 can lead to compatibility and usability
  problems.

  -------------------------------------------------------------------------
  Function:    H5Pset_char_encoding

  Purpose:     Sets the character encoding of the string.

  note: H5Pset_char_encoding() sets the character set used for an
  HDF5 link or attribute name while H5Tset_cset() sets the
  character set used in a character or string datatype.

  since: 1.8.0

  </details>

  **C implementation:** [H5Pstrcpl.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pstrcpl.c&lang=en#line-137)

  Source: [H5Pstrcpl.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pstrcpl.c&lang=en#line-127) · [H5Ppublic.h:9311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-9311) · [LMX adapter: document.lm2:47476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47476)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1e9cca01ad5b3eba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_copy_object`](../../docs/core_catalog/bindings/document.lm2#L56713)

  H5Pset_copy_object() sets properties in the object copy property list `plist_id.` When an existing object is copied, that property list will determine how the new copy is created.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_copy_object`](../../docs/core_catalog/bindings/document.lm2#L56713):**

  ```lm2
  document\hdf5\hdf5\H5Pset_copy_object(input_plist_id input_copy_options)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The following flags are available for use in an object copy
  property list:

  <table>
  <tr>
  <td>#H5O_COPY_SHALLOW_HIERARCHY_FLAG</td>
  <td>Copy only immediate members of a group
  Default behavior, without flag:  Recursively
  copy all objects in and below the group.</td>
  </tr>
  <tr>
  <td>#H5O_COPY_EXPAND_SOFT_LINK_FLAG</td>
  <td>Expand soft links into new objects
  Default behavior, without flag:  Copy soft
  links as they are.</td>
  </tr>
  <tr>
  <td>#H5O_COPY_EXPAND_EXT_LINK_FLAG</td>
  <td>Expand external link into new objects
  Default behavior, without flag:  Copy external
  links as they are.</td>
  </tr>
  <tr>
  <td>#H5O_COPY_EXPAND_REFERENCE_FLAG</td>
  <td>Copy objects that are pointed to by references and
  update reference values in destination file
  Default behavior, without flag:  Set reference
  values in destination file to zero (0)</td>
  </tr>
  <tr>
  <td>#H5O_COPY_WITHOUT_ATTR_FLAG</td>
  <td>Copy object without copying attributes
  Default behavior, without flag:  Copy object
  with all its attributes</td>
  </tr>
  <tr>
  <td>#H5O_COPY_MERGE_COMMITTED_DTYPE_FLAG</td>
  <td>Use a matching committed datatype in the destination
  file when copying a committed datatype, a dataset with
  a committed datatype, or an object with an attribute
  of committed datatype
  Default behavior without flag:

  A committed datatype in the source will be copied to
  the destination as a committed datatype.
  If a dataset in the source uses a committed
  datatype or an object in the source has an attribute
  of a committed datatype, that committed datatype will
  be written to the destination as an anonymous
  committed datatype.
  If copied in a single H5Ocopy() operation, objects
  that share a committed datatype in the source will
  share an anonymous committed datatype in the
  destination copy. Subsequent H5Ocopy() operations,
  however, will be unaware of prior anonymous committed
  datatypes and will create new ones.

  See the “See Also” section immediately below for
  functions related to the use of this flag.</td>
  </tr>
  </table>

  #H5O_mcdt_search_cb_t
  H5Padd_merge_committed_dtype_path()
  H5Pfree_merge_committed_dtype_paths()
  H5Pget_mcdt_search_cb()
  H5Pset_copy_object()
  H5Pset_mcdt_search_cb()
  `copying_committed`

  1.8.9 #H5O_COPY_MERGE_COMMITTED_DTYPE_FLAG added in this release.

  -------------------------------------------------------------------------
  Function:    H5Pset_copy_object

  Purpose:     Set properties when copying an object (group, dataset, and datatype)
  from one location to another

  Usage:       H5Pset_copy_group(plist_id, cpy_option)
  hid_t plist_id;			IN: Property list to copy object
  unsigned cpy_option; 		IN: Options to copy object such as
  H5O_COPY_SHALLOW_HIERARCHY_FLAG    -- Copy only immediate members
  H5O_COPY_EXPAND_SOFT_LINK_FLAG     -- Expand soft links into new objects/
  H5O_COPY_EXPAND_EXT_LINK_FLAG      -- Expand external links into new objects
  H5O_COPY_EXPAND_REFERENCE_FLAG -- Copy objects that are pointed by references
  H5O_COPY_WITHOUT_ATTR_FLAG         -- Copy object without copying attributes

  see:
  Functions and a callback function used to tune committed datatype
  copying behavior:
  since: 1.8.0

  </details>

  **C implementation:** [H5Pocpypl.c:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpypl.c&lang=en#line-607)

  Source: [H5Pocpypl.c:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpypl.c&lang=en#line-587) · [H5Ppublic.h:9939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-9939) · [LMX adapter: document.lm2:56702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56702)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_24936e715718d598).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_create_intermediate_group`](../../docs/core_catalog/bindings/document.lm2#L56728)

  H5Pset_create_intermediate_group()

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_create_intermediate_group`](../../docs/core_catalog/bindings/document.lm2#L56728):**

  ```lm2
  document\hdf5\hdf5\H5Pset_create_intermediate_group(input_plist_id input_crt_intmd)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Pset_create_intermediate_group

  Purpose:     set crt_intmd_group so that H5Lcreate_*, H5Olink, etc.
  will create missing groups along the given path "name"

  Note:        XXX: This property should really be an access property. -QAK

  since: 1.8.0

  </details>

  **C implementation:** [H5Plcpl.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plcpl.c&lang=en#line-136)

  Source: [H5Plcpl.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plcpl.c&lang=en#line-123) · [H5Ppublic.h:8899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-8899) · [LMX adapter: document.lm2:56717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56717)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c6ed654b45ae8bd2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_dset_no_attrs_hint`](../../docs/core_catalog/bindings/document.lm2#L52850)

  H5Pset_dset_no_attrs_hint() sets the no dataset attributes hint setting for the dataset creation property list `dcpl_id.` Datasets created with the dataset creation property list dcpl_id will have their object headers minimized if the boolean flag `minimize` is set to true. By setting `minimize` to true, the library expects that no attributes will be added to the dataset. Attributes can be added, but they are appended with a continuation message, which can reduce performance.

  **Result:** \herr_t

  Failure: Negative value (FAIL)
  Success: Non-negative value (SUCCEED)

  -----------------------------------------------------------------------------

  **Call shape [`H5Pset_dset_no_attrs_hint`](../../docs/core_catalog/bindings/document.lm2#L52850):**

  ```lm2
  document\hdf5\hdf5\H5Pset_dset_no_attrs_hint(input_dcpl_id input_minimize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This setting interacts with H5Fset_dset_no_attrs_hint(): if
  either is set to true, then the created dataset's object header
  will be minimized.

  -----------------------------------------------------------------------------
  Function: H5Pset_dset_no_attrs_hint

  Purpose:

  Set the dcpl to minimize (or explicitly to not minimized) dataset object
  headers upon creation.

  since: 1.10.5

  </details>

  **C implementation:** [H5Pdcpl.c:3665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-3665)

  Source: [H5Pdcpl.c:3649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-3649) · [H5Ppublic.h:6535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-6535) · [LMX adapter: document.lm2:52837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52837)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0375ce4d97f2c832).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_efile_prefix`](../../docs/core_catalog/bindings/document.lm2#L48066)

  H5Pset_efile_prefix() sets the prefix used to locate raw data files for a dataset that uses external storage. This prefix can provide either an absolute path or a relative path to the external files.

  **Result:** \herr_t

  Non-negative on success/Negative on failure
  -------------------------------------------------------------------------

  **Call shape [`H5Pset_efile_prefix`](../../docs/core_catalog/bindings/document.lm2#L48066):**

  ```lm2
  document\hdf5\hdf5\H5Pset_efile_prefix(input_dapl_id input_prefix)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Pset_efile_prefix() is used in conjunction with
  H5Pset_external() to control the behavior of the HDF5 library
  when searching for the raw data files associated with a dataset
  that uses external storage:

  The default behavior of the library is to search for the
  dataset's external storage raw data files in the current
  working directory of the program.
  If the prefix is set to an absolute path, the target
  directory will be searched for the dataset's external
  storage raw data files.
  If the prefix is set to a relative path, the target
  directory, relative to the current working directory, will
  be searched for the dataset's external storage raw data
  files.
  If the prefix is set to a relative path that begins with
  the special token ${ORIGIN}, that directory, relative to
  the HDF5 file containing the dataset, will be searched for
  the dataset's external storage raw data files.

  The HDF5_EXTFILE_PREFIX environment variable can be used to
  override the above behavior (the environment variable
  supersedes the API call). Setting the variable to a path
  string and calling H5Dcreate() or H5Dopen() is the equivalent
  of calling H5Pset_efile_prefix() and calling the same create
  or open function. The environment variable is checked at the
  time of the create or open action and copied so it can be
  safely changed after the H5Dcreate() or H5Dopen() call.

  Calling H5Pset_efile_prefix() with `prefix` set to NULL or
  the empty string returns the search path to the default. The
  result would be the same as if H5Pset_efile_prefix() had never
  been called.

  -------------------------------------------------------------------------
  Function:    H5Pset_efile_prefix

  Purpose:     Set a prefix to be used for any external files.

  If the prefix starts with ${ORIGIN}, this will be replaced by
  the absolute path of the directory of the HDF5 file containing
  the dataset.

  If the prefix is ".", no prefix will be applied.

  This property can be overwritten by the environment variable
  HDF5_EXTFILE_PREFIX.

  note: If the external file prefix is not an absolute path and the HDF5
  file is moved, the external storage files will also need to be
  moved so they can be accessed at the new location.

  note: As stated above, the use of the HDF5_EXTFILE_PREFIX environment
  variable overrides any property list setting.
  H5Pset_efile_prefix() and H5Pget_efile_prefix(), being property
  functions, set and retrieve only the property list setting; they
  are unaware of the environment variable.

  note: On Windows, the prefix must be an ASCII string since the Windows
  standard C library's I/O functions cannot handle UTF-8 file names.

  since: 1.8.17

  </details>

  **C implementation:** [H5Pdapl.c:1404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=en#line-1404)

  Source: [H5Pdapl.c:1386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=en#line-1386) · [H5Ppublic.h:7692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-7692) · [LMX adapter: document.lm2:48054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48054)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_70f7dedc6ba6e676).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_elink_acc_flags`](../../docs/core_catalog/bindings/document.lm2#L56664)

  H5Pset_elink_acc_flags() specifies the file access flag to use to open the target file of an external link. This allows read-only access of files reached through an external link in a file opened with write access, or vice-versa.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_elink_acc_flags`](../../docs/core_catalog/bindings/document.lm2#L56664):**

  ```lm2
  document\hdf5\hdf5\H5Pset_elink_acc_flags(input_lapl_id input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Valid values for `flags` include:
  #H5F_ACC_RDWR - Causes files opened through external links
  to be opened with write access
  #H5F_ACC_RDONLY - Causes files opened through external
  links to be opened with read-only access
  #H5F_ACC_DEFAULT - Removes any external link file access
  flag setting from `lapl_id`, causing the file access flag
  setting to be taken from the parent file

  The library will normally use the file access flag used to
  open the parent file as the file access flag for the target
  file. This function provides a way to override that behavior.
  The external link traversal callback function set by
  H5Pset_elink_cb() can override the setting from
  H5Pset_elink_acc_flags().

  Motivation:  H5Pset_elink_acc_flags() is used to adjust the
  file access flag used to open files reached through external links.
  This may be useful to, for example, prevent modifying files
  accessed through an external link. Otherwise, the target file is
  opened with whatever flag was used to open the parent.

  Example Usage:  The following code sets the link access
  property list `lapl_id` to open external link target files with
  read-only access:

  status = H5Pset_elink_acc_flags(lapl_id, H5F_ACC_RDONLY);

  -------------------------------------------------------------------------
  Function:    H5Pset_elink_acc_flags

  Purpose:     Sets the file access flags to be used when traversing an
  external link.  This should be either H5F_ACC_RDONLY or
  H5F_ACC_RDWR, or H5F_ACC_DEFAULT to unset the value.

  since: 1.8.3

  </details>

  **C implementation:** [H5Plapl.c:1063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plapl.c&lang=en#line-1063)

  Source: [H5Plapl.c:1051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plapl.c&lang=en#line-1051) · [H5Ppublic.h:9518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-9518) · [LMX adapter: document.lm2:56652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56652)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c6fb2b132569d5c2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_elink_cb`](../../docs/core_catalog/bindings/document.lm2#L47165)

  H5Pset_elink_cb() sets a user-defined external link traversal callback function in the link access property list `lapl_id.` The callback function `func` must conform to the prototype specified in #H5L_elink_traverse_t.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_elink_cb`](../../docs/core_catalog/bindings/document.lm2#L47165):**

  ```lm2
  document\hdf5\hdf5\H5Pset_elink_cb(input_lapl_id input_func input_op_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The callback function may adjust the file access property
  list and file access flags to use when opening a file through
  an external link. The callback will be executed by the HDF5
  library immediately before opening the target file.

  The callback will be made after the file access property list
  set by H5Pset_elink_fapl() and the file access flag set by
  H5Pset_elink_acc_flags() are applied, so changes made by this
  callback function will take precedence.

  -------------------------------------------------------------------------
  Function:    H5Pset_elink_cb

  Purpose:     Sets the file access flags to be used when traversing an
  external link.  This should be either H5F_ACC_RDONLY or
  H5F_ACC_RDWR.

  attention: A file close degree property setting (H5Pset_fclose_degree())
  in this callback function or an associated property list will
  be ignored. A file opened by means of traversing an external
  link is always opened with the weak file close degree
  property setting, #H5F_CLOSE_WEAK.

  Motivation:  H5Pset_elink_cb() is used to specify a
  callback function that is executed by the HDF5 library when
  traversing an external link. This provides a mechanism to set
  specific access permissions, modify the file access property
  list, modify the parent or target file, or take any other
  user-defined action. This callback function is used in
  situations where the HDF5 library's default behavior is not
  suitable.

  Failure Modes:  H5Pset_elink_cb() will fail if the link
  access property list identifier, `lapl_id`, is invalid or if
  the function pointer, `func`, is NULL.

  An invalid function pointer, `func`, will cause a segmentation
  fault or other failure when an attempt is subsequently made to
  traverse an external link.

  Example Usage:
  This example defines a callback function that prints the name
  of the target file every time an external link is followed, and
  sets this callback function on `lapl_id.`

  herr_t elink_callback(const char *parent_file_name, const char
  *parent_group_name, const char *child_file_name, const char
  *child_object_name, unsigned *acc_flags, hid_t fapl_id, void *op_data) {
  puts(child_file_name);
  return 0;
  }
  int main(void) {
  hid_t lapl_id = H5Pcreate(H5P_LINK_ACCESS);
  H5Pset_elink_cb(lapl_id, elink_callback, NULL);
  ...
  }

  since: 1.8.3

  </details>

  **C implementation:** [H5Plapl.c:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plapl.c&lang=en#line-1131)

  Source: [H5Plapl.c:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plapl.c&lang=en#line-1119) · [H5Ppublic.h:9567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-9567) · [LMX adapter: document.lm2:47152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47152)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1c992818349b2d73).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_elink_prefix`](../../docs/core_catalog/bindings/document.lm2#L48392)

  H5Pset_elink_prefix() sets the prefix to be applied to the path of any external links traversed. The prefix is prepended to the filename stored in the external link.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_elink_prefix`](../../docs/core_catalog/bindings/document.lm2#L48392):**

  ```lm2
  document\hdf5\hdf5\H5Pset_elink_prefix(input_plist_id input_prefix)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The prefix is specified in the user-allocated buffer `prefix`
  and set in the link access property list `plist_id.` The buffer
  should not be freed until the property list has been closed.

  -------------------------------------------------------------------------
  Function:    H5Pset_elink_prefix

  Purpose:     Set a prefix to be applied to the path of any external links
  traversed.  The prefix is appended to the filename stored
  in the external link.

  since: 1.8.0

  </details>

  **C implementation:** [H5Plapl.c:923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plapl.c&lang=en#line-923)

  Source: [H5Plapl.c:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plapl.c&lang=en#line-911) · [H5Ppublic.h:9660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-9660) · [LMX adapter: document.lm2:48381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48381)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_dbf4256a70f0ab19).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_est_link_info`](../../docs/core_catalog/bindings/document.lm2#L57255)

  H5Pset_est_link_info() inserts two settings into the group creation property list plist_id: the estimated number of links that are expected to be inserted into a group created with the property list and the estimated average length of those link names.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_est_link_info`](../../docs/core_catalog/bindings/document.lm2#L57255):**

  ```lm2
  document\hdf5\hdf5\H5Pset_est_link_info(input_plist_id input_est_num_entries input_est_name_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The estimated number of links is passed in `est_num_entries.` The
  limit for `est_num_entries` is 64 K.

  The estimated average length of the anticipated link names is passed
  in `est_name_len.` The limit for `est_name_len` is 64 K.

  The values for these two settings are multiplied to compute the
  initial local heap size (for old-style groups, if the local heap
  size hint is not set) or the initial object header size for
  (new-style compact groups; see `H5G`). Accurately setting
  these parameters will help reduce wasted file space.

  If a group is expected to have many links and to be stored in dense
  format, set `est_num_entries` to 0 (zero) for maximum
  efficiency. This will prevent the group from being created in the
  compact format.

  See `H5G` for a discussion of the available types of HDF5
  group structures.

  -------------------------------------------------------------------------
  Function:    H5Pset_est_link_info

  Purpose:     Set the estimates for the number of entries and length of each
  entry name in a group.

  Note:        Currently both of these must be updated at the same time.

  Note:        EST_NUM_ENTRIES applies only when the number of entries is less
  than the MAX_COMPACT # of entries (from H5Pset_link_phase_change).

  Note:        Come up with better name & description? -QAK

  since: 1.8.0

  </details>

  **C implementation:** [H5Pgcpl.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pgcpl.c&lang=en#line-323)

  Source: [H5Pgcpl.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pgcpl.c&lang=en#line-305) · [H5Ppublic.h:9038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-9038) · [LMX adapter: document.lm2:57242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57242)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_86f657801139e82b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_link_creation_order`](../../docs/core_catalog/bindings/document.lm2#L56753)

  H5Pset_link_creation_order() sets flags for tracking and indexing links on creation order in groups created with the group (or file) creation property list `plist_id.`

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_link_creation_order`](../../docs/core_catalog/bindings/document.lm2#L56753):**

  ```lm2
  document\hdf5\hdf5\H5Pset_link_creation_order(input_plist_id input_crt_order_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  crt_order_flags contains flags with the following meanings:

  <table>
  <tr>
  <td>#H5P_CRT_ORDER_TRACKED</td>
  <td>Link creation order is tracked but not necessarily
  indexed</td>
  </tr>
  <tr>
  <td>#H5P_CRT_ORDER_INDEXED</td>
  <td>Link creation order is indexed (requires
  #H5P_CRT_ORDER_TRACKED)</td>
  </tr>
  </table>

  The default behavior is that links are tracked and indexed by
  name, and link creation order is neither tracked nor indexed.
  The name is always the primary index for links in a group.

  H5Pset_link_creation_order() can be used to set link creation
  order tracking, or to set link creation order tracking and
  indexing.

  If (#H5P_CRT_ORDER_TRACKED | #H5P_CRT_ORDER_INDEXED) is
  specified for `crt_order_flags`, then links will be tracked
  and indexed by creation order. The creation order is added as
  a secondary index and enables faster queries and iterations
  by creation order.

  If just #H5P_CRT_ORDER_TRACKED is specified for
  crt_order_flags, then links will be tracked by creation
  order, but not indexed by creation order. Queries and iterations
  by creation order will work but will be much slower for large
  groups than if #H5P_CRT_ORDER_INDEXED had been included.

  -------------------------------------------------------------------------
  Function:    H5Pset_link_creation_order

  Purpose:     Set the flags for creation order of links in a group

  note: If a creation order index is to be built, it must be specified in
  the group creation property list. HDF5 currently provides no
  mechanism to turn on link creation order tracking at group
  creation time and to build the index later.

  since: 1.8.0

  </details>

  **C implementation:** [H5Pgcpl.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pgcpl.c&lang=en#line-411)

  Source: [H5Pgcpl.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pgcpl.c&lang=en#line-401) · [H5Ppublic.h:9077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-9077) · [LMX adapter: document.lm2:56732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56732)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f41265b744e3efd5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_link_phase_change`](../../docs/core_catalog/bindings/document.lm2#L57299)

  H5Pset_link_phase_change() sets the maximum number of entries for a compact group and the minimum number of links to allow before converting a dense group back to the compact format.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_link_phase_change`](../../docs/core_catalog/bindings/document.lm2#L57299):**

  ```lm2
  document\hdf5\hdf5\H5Pset_link_phase_change(input_plist_id input_max_compact input_min_dense)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  max_compact is the maximum number of links to store as
  header messages in the group header before converting the
  group to the dense format. Groups that are in compact format
  and which exceed this number of links are automatically
  converted to dense format.

  min_dense is the minimum number of links to store in the
  dense format. Groups which are in dense format and in which
  the number of links falls below this threshold are
  automatically converted to compact format.

  -------------------------------------------------------------------------
  Function:    H5Pset_link_phase_change

  Purpose:     Set the maximum # of links to store "compactly" and the
  minimum # of links to store "densely".  (These should
  overlap).

  Note:        Currently both of these must be updated at the same time.

  Note:        Come up with better name & description! -QAK

  since: 1.8.0

  </details>

  **C implementation:** [H5Pgcpl.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pgcpl.c&lang=en#line-225)

  Source: [H5Pgcpl.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pgcpl.c&lang=en#line-209) · [H5Ppublic.h:9136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-9136) · [LMX adapter: document.lm2:57274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57274)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e51fdea0ffb51acd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_nlinks`](../../docs/core_catalog/bindings/document.lm2#L56083)

  H5Pset_nlinks() sets the maximum number of soft or user-defined link traversals allowed, `nlinks`, before the library assumes it has found a cycle and aborts the traversal. This value is set in the link access property list `plist_id.`

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_nlinks`](../../docs/core_catalog/bindings/document.lm2#L56083):**

  ```lm2
  document\hdf5\hdf5\H5Pset_nlinks(input_plist_id input_nlinks)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The limit on the number of soft or user-defined link traversals
  is designed to terminate link traversal if one or more links
  form a cycle. User control is provided because some files may
  have legitimate paths formed of large numbers of soft or
  user-defined links. This property can be used to allow
  traversal of as many links as desired.

  -------------------------------------------------------------------------
  Function:    H5Pset_nlinks

  Purpose:     Set the number of soft or UD link traversals allowed before
  the library assumes it has found a cycle and aborts the
  traversal.

  The limit on soft or UD link traversals is designed to
  terminate link traversal if one or more links form a cycle.
  However, users may have a file with a legitimate path
  formed of a large number of soft or user-defined links.
  This property can be used to allow traversal of as many
  links as desired.

  since: 1.8.0

  </details>

  **C implementation:** [H5Plapl.c:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plapl.c&lang=en#line-853)

  Source: [H5Plapl.c:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plapl.c&lang=en#line-834) · [H5Ppublic.h:9682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-9682) · [LMX adapter: document.lm2:56071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56071)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_213ddcf2100a0f5c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_object_flush_cb`](../../docs/core_catalog/bindings/document.lm2#L47008)

  {func} \op_data_in{udata}

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Upstream example:**

  ```c
           typedef herr_t (*H5F_flush_cb_t)(hid_t object_id, void *user_data)
  ```

  **Call shape [`H5Pset_object_flush_cb`](../../docs/core_catalog/bindings/document.lm2#L47008):**

  ```lm2
  document\hdf5\hdf5\H5Pset_object_flush_cb(input_plist_id input_func input_udata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Pset_object_flush_cb() sets the callback function to invoke in the
  file access property list `plist_id` whenever an object flush occurs in
  the file. Library objects are group, dataset, and committed
  datatype.

  The callback function `func` must conform to the prototype defined below:

  The parameters of the callback function, per the above prototypes, are defined as follows:
  - \TText{object_id} is the identifier of the object which has just been flushed.
  - \TText{user_data} is the user-defined input data for the callback function.

  Example: The example below illustrates the usage of this routine to set
  the callback function to invoke when an object flush occurs.

  H5Pset_object_flush_cb.c

  -------------------------------------------------------------------------
  Function:    H5Pset_obj_flush_cb

  Purpose:    Sets the callback function to invoke and the user data when an
  object flush occurs in the file.

  since: 1.10.0

  </details>

  **C implementation:** [H5Pfapl.c:4550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-4550)

  Source: [H5Pfapl.c:4539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-4539) · [H5Ppublic.h:5365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-5365) · [LMX adapter: document.lm2:46996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46996)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e34c9baf36bf234b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### File and metadata-structure settings

| Arguments | Meaning and use |
| --- | --- |
| `plist_id`, `fapl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `strategy`, `threshold`, `page_size`, `persist`, `offset`, `degree`, `low`, `high` | Free-space strategy, page/address sizes and file-format version bounds; file-locking flags control file lock behavior. |

- [`document\hdf5\H5Pget_btree_ratios`](../../docs/core_catalog/bindings/document.lm2#L54566)

  H5Pget_btree_ratios() returns the B-tree split ratios for a dataset transfer property list.

  **Result:** \herr_t

  **Call shape [`H5Pget_btree_ratios`](../../docs/core_catalog/bindings/document.lm2#L54566):**

  ```lm2
  document\hdf5\hdf5\H5Pget_btree_ratios(input_plist_id input_left input_middle input_right)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The B-tree split ratios are returned through the non-NULL arguments
  left, `middle`, and `right`, as set by the H5Pset_btree_ratios()
  function.

  since: 1.0.0

  </details>

  **C implementation:** [H5Pdxpl.c:1426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-1426)

  Source: [H5Ppublic.h:7864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-7864) · [LMX adapter: document.lm2:54555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54555) · [H5Ppublic.h:7886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-7886) · [LMX adapter: document.lm2:54555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54555)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f58c7231eb35978c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_core_write_tracking`](../../docs/core_catalog/bindings/document.lm2#L55178)

  H5Pget_core_write_tracking() retrieves information about the write tracking feature used by the core VFD.

  **Result:** \herr_t

  **Call shape [`H5Pget_core_write_tracking`](../../docs/core_catalog/bindings/document.lm2#L55178):**

  ```lm2
  document\hdf5\hdf5\H5Pget_core_write_tracking(input_fapl_id input_is_enabled input_page_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  When a file is created or opened for writing using the core
  virtual file driver (VFD) with the backing store option turned
  on, the VFD can be configured to track changes to the file
  and only write out the modified bytes. To avoid a large number
  of small writes, the changes can be aggregated into pages of
  a user-specified size. The core VFD is also known as the
  memory VFD. The driver identifier is #H5FD_CORE.

  note: This function is only for use with the core VFD and must be used
  after the call to H5Pset_fapl_core(). It is an error to use this
  function with any other VFD.

  note: This function only applies to the backing store write operation,
  which typically occurs when the file is flushed or closed. This
  function has no relationship to the increment parameter passed
  to H5Pset_fapl_core().

  note: For optimum performance, the `page_size` parameter should be
  a power of two.

  since: 1.8.13

  </details>

  **C implementation:** [H5FDcore.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDcore.c&lang=en#line-545)

  Source: [H5Ppublic.h:3447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3447) · [LMX adapter: document.lm2:55167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55167) · [H5Ppublic.h:3485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3485) · [LMX adapter: document.lm2:55167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55167)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_75b343dd9f8a63bc).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_family_offset`](../../docs/core_catalog/bindings/document.lm2#L54659)

  H5Pget_family_offset() retrieves the value of offset from the file access property list `fapl_id` so that the user application can retrieve a file handle for low-level access to a particular member of a family of files. The file handle is retrieved with a separate call to H5Fget_vfd_handle() (or, in special circumstances, to H5FDget_vfd_handle(), see `VFLTN`).

  **Result:** \herr_t

  **Call shape [`H5Pget_family_offset`](../../docs/core_catalog/bindings/document.lm2#L54659):**

  ```lm2
  document\hdf5\hdf5\H5Pget_family_offset(input_fapl_id input_offset)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.6.0

  </details>

  **C implementation:** [H5Pfapl.c:2043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-2043)

  Source: [H5Ppublic.h:3628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3628) · [LMX adapter: document.lm2:54648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54648) · [H5Ppublic.h:3648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3648) · [LMX adapter: document.lm2:54648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54648)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9f3ab950d649881c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fclose_degree`](../../docs/core_catalog/bindings/document.lm2#L53624)

  H5Pget_fclose_degree() returns the current setting of the file close degree property `degree` in the file access property list `fapl_id.` The value of `degree` determines how aggressively H5Fclose() deals with objects within a file that remain open when H5Fclose() is called to close that file.

  **Result:** \herr_t

  **Call shape [`H5Pget_fclose_degree`](../../docs/core_catalog/bindings/document.lm2#L53624):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fclose_degree(input_fapl_id input_degree)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.6.0

  </details>

  **C implementation:** [H5Pfapl.c:2510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-2510)

  Source: [H5Ppublic.h:3649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3649) · [LMX adapter: document.lm2:53612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53612) · [H5Ppublic.h:3669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3669) · [LMX adapter: document.lm2:53612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53612)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_89e9680aa4e9ff11).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_file_image`](../../docs/core_catalog/bindings/document.lm2#L55249)

  NULL, \TText{*buf_ptr_ptr} will contain a pointer to a copy of the initial image provided in the last call to H5Pset_file_image() for the supplied `fapl_id.` If no initial image has been set, \TText{*buf_ptr_ptr} will be `NULL.` H5Pget_file_image() allows an application to retrieve a copy of the file image designated for a VFD to use as the initial contents of a file.

  **Result:** \herr_t

  **Call shape [`H5Pget_file_image`](../../docs/core_catalog/bindings/document.lm2#L55249):**

  ```lm2
  document\hdf5\hdf5\H5Pget_file_image(input_fapl_id input_buf_ptr_ptr input_buf_len_ptr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If file image callbacks are defined, H5Pget_file_image() will use
  them when allocating and loading the buffer to return to the
  application (see H5Pset_file_image_callbacks()). If file image
  callbacks are not defined, the function will use `malloc` and \c
  memcpy. When `malloc` and `memcpy` are used, it is the caller's
  responsibility to discard the returned buffer with a call to \c
  free.

  It is the responsibility of the calling application to free the
  buffer whose address is returned in `buf_ptr_ptr.` This can be
  accomplished with `free` if file image callbacks have not been set
  (see H5Pset_file_image_callbacks()) or with the appropriate method
  if file image callbacks have been set.

  H5FD_file_image_callbacks_t, `H5FD_file_image_op_t`,
  H5FIM_UG.

  see: H5LTopen_file_image(), H5Fget_file_image(), H5Pset_file_image(),
  H5Pset_file_image_callbacks(), H5Pget_file_image_callbacks(),
  since: 1.8.9

  </details>

  **C implementation:** [H5Pfapl.c:3101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-3101)

  Source: [H5Ppublic.h:3670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3670) · [LMX adapter: document.lm2:55230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55230) · [H5Ppublic.h:3720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3720) · [LMX adapter: document.lm2:55230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55230)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a074e753b3cbbc0c).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_file_image_callbacks`](../../docs/core_catalog/bindings/document.lm2#L53387)

  H5Pget_file_image_callbacks() retrieves the callback routines set for working with file images opened with the file access property list fapl_id.

  **Result:** \herr_t

  **Call shape [`H5Pget_file_image_callbacks`](../../docs/core_catalog/bindings/document.lm2#L53387):**

  ```lm2
  document\hdf5\hdf5\H5Pget_file_image_callbacks(input_fapl_id input_callbacks_ptr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The callbacks must have been previously set with
  H5Pset_file_image_callbacks() in the file access property list.

  Upon the successful return of H5Pget_file_image_callbacks(), the
  fields in the instance of the #H5FD_file_image_callbacks_t struct
  pointed to by `callbacks_ptr` will contain the same values as were
  passed in the most recent H5Pset_file_image_callbacks() call for the
  file access property list `fapl_id.`

  H5FD_file_image_callbacks_t, `H5FD_file_image_op_t`,
  H5FIM_UG.

  see: H5LTopen_file_image(), H5Fget_file_image(), H5Pset_file_image(),
  H5Pset_file_image_callbacks(), H5Pget_file_image_callbacks(),
  since: 1.8.9

  </details>

  **C implementation:** [H5Pfapl.c:3288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-3288)

  Source: [H5Ppublic.h:3721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3721) · [LMX adapter: document.lm2:53374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53374) · [H5Ppublic.h:3758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3758) · [LMX adapter: document.lm2:53374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53374)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_287c58657d9d6b37).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_file_locking`](../../docs/core_catalog/bindings/document.lm2#L55145)

  H5Pget_file_locking() retrieves the file locking property values for the file access property list specified by `fapl_id.`

  **Result:** \herr_t

  **Call shape [`H5Pget_file_locking`](../../docs/core_catalog/bindings/document.lm2#L55145):**

  ```lm2
  document\hdf5\hdf5\H5Pget_file_locking(input_fapl_id input_use_file_locking input_ignore_when_disabled)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.10.7

  </details>

  **C implementation:** [H5Pfapl.c:5047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-5047)

  Source: [H5Ppublic.h:3759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3759) · [LMX adapter: document.lm2:55134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55134) · [H5Ppublic.h:3775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3775) · [LMX adapter: document.lm2:55134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55134)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_21210195f97935ac).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_file_space`](../../docs/core_catalog/bindings/document.lm2#L53640)

  Maps to the function H5Pget_file_space_strategy()

  **Result:** \herr_t

  **Call shape [`H5Pget_file_space`](../../docs/core_catalog/bindings/document.lm2#L53640):**

  ```lm2
  document\hdf5\hdf5\H5Pget_file_space(input_plist_id input_strategy input_threshold)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: When was this function deprecated?

  since: 1.10.0

  </details>

  **C implementation:** [H5Pdeprec.c:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdeprec.c&lang=en#line-659)

  Source: [H5Ppublic.h:10586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-10586) · [LMX adapter: document.lm2:53629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53629) · [H5Ppublic.h:10605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-10605) · [LMX adapter: document.lm2:53629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53629)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5ffe53412dcb6b21).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_file_space_strategy`](../../docs/core_catalog/bindings/document.lm2#L53677)

  H5Pget_file_space_strategy() retrieves the file space handling strategy, the persisting free-space condition and the threshold value in the parameters `strategy`, `persist` and threshold respectively.

  **Result:** \herr_t

  **Call shape [`H5Pget_file_space_strategy`](../../docs/core_catalog/bindings/document.lm2#L53677):**

  ```lm2
  document\hdf5\hdf5\H5Pget_file_space_strategy(input_plist_id input_strategy input_persist input_threshold)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The library default values returned when
  H5Pset_file_space_strategy() has not been called are:

  `strategy`  - #H5F_FSPACE_STRATEGY_FSM_AGGR
  `persist`   - 0
  `threshold` - 1

  since: 1.10.1

  </details>

  **C implementation:** [H5Pfcpl.c:1282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=en#line-1282)

  Source: [H5Ppublic.h:2858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-2858) · [LMX adapter: document.lm2:53663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53663) · [H5Ppublic.h:2887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-2887) · [LMX adapter: document.lm2:53663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53663)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4f8e1758e068e562).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_istore_k`](../../docs/core_catalog/bindings/document.lm2#L55720)

  H5Pget_istore_k() queries the 1/2 rank of an indexed storage B-tree.

  **Result:** \herr_t

  **Call shape [`H5Pget_istore_k`](../../docs/core_catalog/bindings/document.lm2#L55720):**

  ```lm2
  document\hdf5\hdf5\H5Pget_istore_k(input_plist_id input_ik)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The argument `ik` may be the null pointer (NULL).
  This function is valid only for file creation property lists.

  1.6.4 `ik` parameter type changed to \em unsigned.

  see: H5Pset_istore_k()

  since: 1.0.0

  </details>

  **C implementation:** [H5Pfcpl.c:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=en#line-621)

  Source: [H5Ppublic.h:2889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-2889) · [LMX adapter: document.lm2:55710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55710) · [H5Ppublic.h:2912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-2912) · [LMX adapter: document.lm2:55710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55710)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f4685b696cb648e6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_libver_bounds`](../../docs/core_catalog/bindings/document.lm2#L53725)

  H5Pget_libver_bounds() retrieves the lower and upper bounds on the HDF5 library release versions that indirectly determine the object format versions used when creating objects in the file.

  **Result:** \herr_t

  **Call shape [`H5Pget_libver_bounds`](../../docs/core_catalog/bindings/document.lm2#L53725):**

  ```lm2
  document\hdf5\hdf5\H5Pget_libver_bounds(input_plist_id input_low input_high)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This property is retrieved from the file access property list
  specified by the parameter `fapl_id.`

  The value returned in the parameters `low` and `high` is one
  of the enumerated values in the #H5F_libver_t struct, which is
  defined in H5Fpublic.h.

  1.10.2 Add #H5F_LIBVER_V18 to the enumerated defines in
  #H5F_libver_t

  since: 1.8.0

  </details>

  **C implementation:** [H5Pfapl.c:2887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-2887)

  Source: [H5Ppublic.h:3798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3798) · [LMX adapter: document.lm2:53714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53714) · [H5Ppublic.h:3828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3828) · [LMX adapter: document.lm2:53714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53714)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c39c53deb33aea2e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_local_heap_size_hint`](../../docs/core_catalog/bindings/document.lm2#L55375)

  H5Pget_local_heap_size_hint() queries the group creation property list, `plist_id`, for the anticipated size of the local heap, \p size_hint, for original-style groups, i.e., for groups of the style used prior to HDF5 Release 1.8.0. See H5Pset_local_heap_size_hint() for further discussion.

  **Result:** \herr_t

  **Call shape [`H5Pget_local_heap_size_hint`](../../docs/core_catalog/bindings/document.lm2#L55375):**

  ```lm2
  document\hdf5\hdf5\H5Pget_local_heap_size_hint(input_plist_id input_size_hint)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.8.0

  </details>

  **C implementation:** [H5Pgcpl.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pgcpl.c&lang=en#line-183)

  Source: [H5Ppublic.h:9018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-9018) · [LMX adapter: document.lm2:55364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55364) · [H5Ppublic.h:9037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-9037) · [LMX adapter: document.lm2:55364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55364)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2af0cfec745332a0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_multi_type`](../../docs/core_catalog/bindings/document.lm2#L53474)

  H5Pget_multi_type() retrieves the type of data setting from the file access or data transfer property list `fapl_id.` This enables a user application to specify the type of data the application wishes to access so that the application can retrieve a file handle for low-level access to the particular member of a set of MULTI files in which that type of data is stored. The file handle is retrieved with a separate call to H5Fget_vfd_handle() (or, in special circumstances, to H5FDget_vfd_handle(); see the Virtual File Layer documentation for more information.

  **Result:** \herr_t

  **Call shape [`H5Pget_multi_type`](../../docs/core_catalog/bindings/document.lm2#L53474):**

  ```lm2
  document\hdf5\hdf5\H5Pget_multi_type(input_fapl_id input_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The type of data returned in `type` will be one of those
  listed in the discussion of the `type` parameter in the
  description of the function H5Pset_multi_type().

  Use of this function is only appropriate for an HDF5 file
  written as a set of files with the MULTI file driver.

  since: 1.6.0

  </details>

  **C implementation:** [H5Pfapl.c:2113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-2113)

  Source: [H5Ppublic.h:4035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-4035) · [LMX adapter: document.lm2:53462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53462) · [H5Ppublic.h:4067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-4067) · [LMX adapter: document.lm2:53462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53462)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f647fa0f13637ef7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_relax_file_integrity_checks`](../../docs/core_catalog/bindings/document.lm2#L55861)

  H5Pget_relax_file_integrity_checks() retrieves the relaxed file integrity check value into `flags` for the file access property list specified in `plist_id.`

  **Result:** \herr_t

  **Call shape [`H5Pget_relax_file_integrity_checks`](../../docs/core_catalog/bindings/document.lm2#L55861):**

  ```lm2
  document\hdf5\hdf5\H5Pget_relax_file_integrity_checks(input_plist_id input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.14.4

  </details>

  **C implementation:** [H5Pfapl.c:6481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-6481)

  Source: [H5Ppublic.h:5867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-5867) · [LMX adapter: document.lm2:55851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55851) · [H5Ppublic.h:5884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-5884) · [LMX adapter: document.lm2:55851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55851)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bac587d46e3a6406).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_shared_mesg_index`](../../docs/core_catalog/bindings/document.lm2#L57192)

  H5Pget_shared_mesg_index() retrieves the message type and minimum message size settings from the file creation property list `plist_id` for the shared object header message index specified by `index_num.`

  **Result:** \herr_t

  **Call shape [`H5Pget_shared_mesg_index`](../../docs/core_catalog/bindings/document.lm2#L57192):**

  ```lm2
  document\hdf5\hdf5\H5Pget_shared_mesg_index(input_plist_id input_index_num input_mesg_type_flags input_min_mesg_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  index_num specifies the index. `index_num` is zero-indexed,
  so in a file with three indexes, they will be numbered 0, 1,
  and 2.

  mesg_type_flags and `min_mesg_size` will contain,
  respectively, the types of messages and the minimum size, in
  bytes, of messages that can be stored in this index.

  Valid message types are described in H5Pset_shared_mesg_index().

  since: 1.8.0

  </details>

  **C implementation:** [H5Pfcpl.c:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=en#line-869)

  Source: [H5Ppublic.h:2913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-2913) · [LMX adapter: document.lm2:57179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57179) · [H5Ppublic.h:2944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-2944) · [LMX adapter: document.lm2:57179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57179)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_17c49682dc2541da).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_shared_mesg_nindexes`](../../docs/core_catalog/bindings/document.lm2#L55735)

  H5Pget_shared_mesg_nindexes() retrieves the number of shared object header message indexes in the specified file creation property list `plist_id.`

  **Result:** \herr_t

  **Call shape [`H5Pget_shared_mesg_nindexes`](../../docs/core_catalog/bindings/document.lm2#L55735):**

  ```lm2
  document\hdf5\hdf5\H5Pget_shared_mesg_nindexes(input_plist_id input_nindexes)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the value of `nindexes` is 0 (zero), shared object header
  messages are disabled in files created with this property list.

  since: 1.8.0

  </details>

  **C implementation:** [H5Pfcpl.c:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=en#line-778)

  Source: [H5Ppublic.h:2946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-2946) · [LMX adapter: document.lm2:55724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55724) · [H5Ppublic.h:2968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-2968) · [LMX adapter: document.lm2:55724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55724)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_53a49e4d3cebb185).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_shared_mesg_phase_change`](../../docs/core_catalog/bindings/document.lm2#L55959)

  H5Pget_shared_mesg_phase_change() retrieves the threshold values for storage of shared object header message indexes in a file. These phase change thresholds determine the point at which the index storage mechanism changes from a more compact list format to a more performance-oriented B-tree format, and vice-versa.

  **Result:** \herr_t

  **Call shape [`H5Pget_shared_mesg_phase_change`](../../docs/core_catalog/bindings/document.lm2#L55959):**

  ```lm2
  document\hdf5\hdf5\H5Pget_shared_mesg_phase_change(input_plist_id input_max_list input_min_btree)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  By default, a shared object header message index is initially
  stored as a compact list. When the number of messages in an
  index exceeds the specified `max_list` threshold, storage
  switches to a B-tree format for improved performance. If the
  number of messages subsequently falls below the `min_btree`
  threshold, the index will revert to the list format.

  If `max_list` is set to 0 (zero), shared object header message
  indexes in the file will always be stored as B-trees.

  plist_id specifies the file creation property list.

  since: 1.8.0

  </details>

  **C implementation:** [H5Pfcpl.c:1144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=en#line-1144)

  Source: [H5Ppublic.h:2969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-2969) · [LMX adapter: document.lm2:55945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55945) · [H5Ppublic.h:3003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3003) · [LMX adapter: document.lm2:55945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55945)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5b56f7c4d26632f7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_sizes`](../../docs/core_catalog/bindings/document.lm2#L55439)

  H5Pget_sizes() retrieves the size of the offsets and lengths used in an HDF5 file. This function is only valid for file creation property lists.

  **Result:** \herr_t

  **Call shape [`H5Pget_sizes`](../../docs/core_catalog/bindings/document.lm2#L55439):**

  ```lm2
  document\hdf5\hdf5\H5Pget_sizes(input_plist_id input_sizeof_addr input_sizeof_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.0.0

  </details>

  **C implementation:** [H5Pfcpl.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=en#line-441)

  Source: [H5Ppublic.h:3004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3004) · [LMX adapter: document.lm2:55428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55428) · [H5Ppublic.h:3025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3025) · [LMX adapter: document.lm2:55428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55428)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_438dacedbc17f2b9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_small_data_block_size`](../../docs/core_catalog/bindings/document.lm2#L54681)

  H5Pget_small_data_block_size() retrieves the current setting for the size of the small data block.

  **Result:** \herr_t

  **Call shape [`H5Pget_small_data_block_size`](../../docs/core_catalog/bindings/document.lm2#L54681):**

  ```lm2
  document\hdf5\hdf5\H5Pget_small_data_block_size(input_fapl_id input_size)
  ```

  <a id="worked-capi_7fe56921787dc521"></a>
  **LMX example · `H5Pget_small_data_block_size`**

  Check the HDF5 status after `H5Pget_small_data_block_size`.

  ```lm2
  document\hdf5\hdf5\herr_t: status := document\hdf5\hdf5\H5Pget_small_data_block_size(fapl_id size)
  int: failed := status < 0
  ```

  Negative values indicate an error. Zero and positive values pass this check.

  <details>
  <summary>Details from the library documentation</summary>

  If the returned value is zero (0), the small data block
  mechanism has been disabled for the file.

  since: 1.4.4

  </details>

  **C implementation:** [H5Pfapl.c:2719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-2719)

  Source: [H5Ppublic.h:4146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-4146) · [LMX adapter: document.lm2:54663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54663) · [H5Ppublic.h:4164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-4164) · [LMX adapter: document.lm2:54663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54663)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7fe56921787dc521).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_sym_k`](../../docs/core_catalog/bindings/document.lm2#L55915)

  H5Pget_sym_k() retrieves the size of the symbol table B-tree 1/2 rank and the symbol table leaf node 1/2 size.

  **Result:** \herr_t

  **Call shape [`H5Pget_sym_k`](../../docs/core_catalog/bindings/document.lm2#L55915):**

  ```lm2
  document\hdf5\hdf5\H5Pget_sym_k(input_plist_id input_ik input_lk)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function is valid only for file creation property lists.

  If a parameter value is set to NULL, that parameter is not
  retrieved.

  1.6.4 `ik` parameter type changed to \em unsigned
  1.6.0 The `ik` parameter has changed from type int to
  unsigned

  see: H5Pset_sym_k()

  since: 1.0.0

  </details>

  **C implementation:** [H5Pfcpl.c:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=en#line-539)

  Source: [H5Ppublic.h:3026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3026) · [LMX adapter: document.lm2:55903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55903) · [H5Ppublic.h:3058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3058) · [LMX adapter: document.lm2:55903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55903)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e0ea80df1f444e1f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_userblock`](../../docs/core_catalog/bindings/document.lm2#L54736)

  H5Pget_userblock() retrieves the size of a user block in a file creation property list.

  **Result:** \herr_t

  **Call shape [`H5Pget_userblock`](../../docs/core_catalog/bindings/document.lm2#L54736):**

  ```lm2
  document\hdf5\hdf5\H5Pget_userblock(input_plist_id input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.0.0

  </details>

  **C implementation:** [H5Pfcpl.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=en#line-357)

  Source: [H5Ppublic.h:3059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3059) · [LMX adapter: document.lm2:54727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54727) · [H5Ppublic.h:3075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3075) · [LMX adapter: document.lm2:54727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54727)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_416ded0b4a87d470).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_btree_ratios`](../../docs/core_catalog/bindings/document.lm2#L51653)

  H5Pset_btree_ratios() sets the B-tree split ratios for a dataset transfer property list. The split ratios determine what percent of children go in the first node when a node splits.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_btree_ratios`](../../docs/core_catalog/bindings/document.lm2#L51653):**

  ```lm2
  document\hdf5\hdf5\H5Pset_btree_ratios(input_plist_id input_left input_middle input_right)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The ratio `left` is used when the splitting node is the left-most
  node at its level in the tree;
  the ratio `right` is used when the splitting node is the right-most
  node at its level; and
  the ratio `middle` is used for all other cases.

  A node that is the only node at its level in the tree uses the
  ratio `right` when it splits.

  All ratios are real numbers between 0 and 1, inclusive.

  -------------------------------------------------------------------------
  Function:	H5Pset_btree_ratios

  Purpose:	Sets B-tree split ratios for a dataset transfer property
  list. The split ratios determine what percent of children go
  in the first node when a node splits.  The LEFT ratio is
  used when the splitting node is the left-most node at its
  level in the tree; the RIGHT ratio is when the splitting node
  is the right-most node at its level; and the MIDDLE ratio for
  all other cases.  A node which is the only node at its level
  in the tree uses the RIGHT ratio when it splits.  All ratios
  are real numbers between 0 and 1, inclusive.

  since: 1.0.0

  </details>

  **C implementation:** [H5Pdxpl.c:1472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-1472)

  Source: [H5Pdxpl.c:1454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-1454) · [H5Ppublic.h:8070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-8070) · [LMX adapter: document.lm2:51640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51640)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bb41d8c968fb3d57).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_core_write_tracking`](../../docs/core_catalog/bindings/document.lm2#L53078)

  When a file is created or opened for writing using the core virtual file driver (VFD) with the backing store option turned on, the core driver can be configured to track changes to the file and write out only the modified bytes.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_core_write_tracking`](../../docs/core_catalog/bindings/document.lm2#L53078):**

  ```lm2
  document\hdf5\hdf5\H5Pset_core_write_tracking(input_fapl_id input_is_enabled input_page_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This write tracking feature is enabled and disabled with \p
  is_enabled. The default setting is that write tracking is
  disabled, or off.

  To avoid a large number of small writes, changes can
  be aggregated into pages of a user-specified size, \p
  page_size.

  Setting `page_size` to 1 enables tracking with no page
  aggregation.

  The backing store option is set via the function
  H5Pset_fapl_core.

  This function is only for use with the core VFD and must
  be used after the call to H5Pset_fapl_core(). It is an error
  to use this function with any other VFD.

  It is an error to use this function when the backing store
  flag has not been set using H5Pset_fapl_core().

  This function only applies to the backing store write
  operation which typically occurs when the file is flushed
  or closed. This function has no relationship to the
  increment parameter passed to H5Pset_fapl_core().

  For optimum performance, the `page_size` parameter should be
  a power of two.

  It is an error to set the page size to 0.

  1.8.14 C function modified in this release to return error
  if `page_size` is set to 0 (zero).

  -------------------------------------------------------------------------
  Function:    H5Pset_core_write_tracking

  Purpose:    Enables/disables core VFD write tracking and page
  aggregation size.

  attention:
  since: 1.8.13

  </details>

  **C implementation:** [H5FDcore.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDcore.c&lang=en#line-498)

  Source: [H5FDcore.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDcore.c&lang=en#line-487) · [H5Ppublic.h:4331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-4331) · [LMX adapter: document.lm2:53063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53063)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1b9405339125ec92).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_family_offset`](../../docs/core_catalog/bindings/document.lm2#L52427)

  H5Pset_family_offset() sets the offset property in the file access property list `fapl_id` so that the user application can retrieve a file handle for low-level access to a particular member of a family of files. The file handle is retrieved with a separate call to H5Fget_vfd_handle() (or, in special circumstances, to H5FDget_vfd_handle(); see `VFLTN`).

  **Result:** \herr_t

  Success:        Non-negative value.
  Failure:        Negative value.

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_family_offset`](../../docs/core_catalog/bindings/document.lm2#L52427):**

  ```lm2
  document\hdf5\hdf5\H5Pset_family_offset(input_fapl_id input_offset)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The value of `offset` is an offset in bytes from the beginning of
  the HDF5 file, identifying a user-determined location within the
  HDF5 file.
  The file handle the user application is seeking is for the specific
  member-file in the associated family of files to which this offset
  is mapped.

  Use of this function is only appropriate for an HDF5 file written as
  a family of files with the `FAMILY` file driver.

  -------------------------------------------------------------------------
  Function:    H5Pset_family_offset

  Purpose:     Set offset for family driver.  This file access property
  list will be passed to H5Fget_vfd_handle or H5FDget_vfd_handle
  to retrieve VFD file handle.

  since: 1.6.0

  </details>

  **C implementation:** [H5Pfapl.c:2009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-2009)

  Source: [H5Pfapl.c:1996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-1996) · [H5Ppublic.h:4574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-4574) · [LMX adapter: document.lm2:52415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52415)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ad24e63be792eae9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fclose_degree`](../../docs/core_catalog/bindings/document.lm2#L46973)

  H5Pset_fclose_degree() sets the file close degree property degree in the file access property list `fapl_id.`

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_fclose_degree`](../../docs/core_catalog/bindings/document.lm2#L46973):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fclose_degree(input_fapl_id input_degree)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The value of `degree` determines how aggressively
  H5Fclose() deals with objects within a file that remain open
  when H5Fclose() is called to close that file. `degree` can
  have any one of four valid values:

  <table>
  <tr>
  <th>Degree name</th>
  <th>H5Fclose behavior with no open object in file</th>
  <th>H5Fclose behavior with open object(s) in file</th>
  </tr>
  <tr>
  <td>#H5F_CLOSE_WEAK</td>
  <td>Actual file is closed.</td>
  <td>Access to file identifier is terminated; actual file
  close is delayed until all objects in file are closed
  </td>
  </tr>
  <tr>
  <td>#H5F_CLOSE_SEMI</td>
  <td>Actual file is closed.</td>
  <td>Function returns FAILURE</td>
  </tr>
  <tr>
  <td>#H5F_CLOSE_STRONG</td>
  <td>Actual file is closed.</td>
  <td>All open objects remaining in the file are closed then
  file is closed</td>
  </tr>
  <tr>
  <td>#H5F_CLOSE_DEFAULT</td>
  <td>The VFL driver chooses the behavior. Currently, all VFL
  drivers set this value to #H5F_CLOSE_WEAK, except for the
  MPI-I/O driver, which sets it to #H5F_CLOSE_SEMI.</td>
  <td></td>
  </tr>

  </table>

  -------------------------------------------------------------------------
  Function:    H5Pset_fclose_degree

  Purpose:     Sets the degree for the file close behavior.

  warning: If a file is opened multiple times without being closed, each
  open operation must use the same file close degree setting.
  For example, if a file is already open with #H5F_CLOSE_WEAK,
  an H5Fopen() call with #H5F_CLOSE_STRONG will fail.

  since: 1.6.0

  </details>

  **C implementation:** [H5Pfapl.c:2481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-2481)

  Source: [H5Pfapl.c:2471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-2471) · [H5Ppublic.h:4606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-4606) · [LMX adapter: document.lm2:46962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46962)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_59fc5087e6e0437a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_file_image`](../../docs/core_catalog/bindings/document.lm2#L54078)

  H5Pset_file_image() allows an application to provide a file image to be used as the initial contents of a file. Calling H5Pset_file_image()makes a copy of the buffer specified in buf_ptr of size `buf_len.`

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_file_image`](../../docs/core_catalog/bindings/document.lm2#L54078):**

  ```lm2
  document\hdf5\hdf5\H5Pset_file_image(input_fapl_id input_buf_ptr input_buf_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Motivation:
  H5Pset_file_image() and other elements of HDF5 are
  used to load an image of an HDF5 file into system memory and open
  that image as a regular HDF5 file. An application can then use the
  file without the overhead of disk I/O.

  Recommended Reading:
  This function is part of the file image
  operations feature set. It is highly recommended to study the guide
  H5FIM_UG before using this feature set. See the “See Also” section below
  for links to other elements of HDF5 file image operations.

  H5LTopen_file_image()
  H5Fget_file_image()
  H5Pget_file_image()
  H5Pset_file_image_callbacks()
  H5Pget_file_image_callbacks()

  `H5FIM_UG`

  Within H5Pset_file_image_callbacks():
  Callback #H5FD_file_image_callbacks_t
  Callback #H5FD_file_image_op_t

  1.8.13 Fortran subroutine added in this release.

  -------------------------------------------------------------------------
  Function: H5Pset_file_image

  Purpose:     Sets the initial file image. Some file drivers can initialize
  the starting data in a file from a buffer.

  see:
  since: 1.8.9

  </details>

  **C implementation:** [H5Pfapl.c:2989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-2989)

  Source: [H5Pfapl.c:2978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-2978) · [H5Ppublic.h:4667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-4667) · [LMX adapter: document.lm2:54065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54065)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f70b8dabc76cf890).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_file_image_callbacks`](../../docs/core_catalog/bindings/document.lm2#L53399)

  H5Pset_file_image_callbacks() sets callback functions for working with file images in memory.

  **Result:** \herr_t \n
  **Failure Modes**: Due to interactions between this function and
  H5Pset_file_image() and H5Pget_file_image(),
  H5Pset_file_image_callbacks() will fail if a file image has
  already been set in the target file access property list, `fapl_id.`

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_file_image_callbacks`](../../docs/core_catalog/bindings/document.lm2#L53399):**

  ```lm2
  document\hdf5\hdf5\H5Pset_file_image_callbacks(input_fapl_id input_callbacks_ptr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Pset_file_image_callbacks() allows an application to control the
  management of file image buffers through user defined callbacks.
  These callbacks can be used in the management of file image buffers
  in property lists and with certain file drivers.

  H5Pset_file_image_callbacks() must be used before any file image has
  been set in the file access property list. Once a file image has
  been set, the function will fail.

  The callback routines set up by H5Pset_file_image_callbacks() are
  invoked when a new file image buffer is allocated, when an existing
  file image buffer is copied or resized, or when a file image buffer
  is released from use.

  Some file drivers allow the use of user-defined callback functions
  for allocating, freeing, and copying the driver's internal buffer,
  potentially allowing optimizations such as avoiding large `malloc`
  and `memcpy` operations, or to perform detailed logging.

  From the perspective of the HDF5 library, the operations of the
  H5FD_file_image_callbacks_t.image_malloc "image_malloc",
  H5FD_file_image_callbacks_t.image_memcpy "image_memcpy",
  H5FD_file_image_callbacks_t.image_realloc "image_realloc", and
  H5FD_file_image_callbacks_t.image_free "image_free" callbacks
  must be identical to those of the
  corresponding C standard library calls (`malloc`, `memcpy`,
  realloc, and `free`). While the operations must be identical,
  the file image callbacks have more parameters.

  The return values
  of `H5FD_file_image_callbacks_t`.image_malloc "image_malloc" and
  H5FD_file_image_callbacks_t.image_realloc "image_realloc" are identical to
  the return values of `malloc` and `realloc.` The return values of
  H5FD_file_image_callbacks_t.image_malloc "image_malloc" and
  H5FD_file_image_callbacks_t.image_free "image_free" differ from the return
  values of `memcpy` and `free` in that the return values of
  H5FD_file_image_callbacks_t.image_memcpy "image_memcpy" and
  H5FD_file_image_callbacks_t.image_free "image_free" can also indicate failure.

  The callbacks and their parameters, along with a struct and
  an `ENUM` required for their use, are described below.

  Callback struct and \TText{ENUM:}

  The callback functions set up by H5Pset_file_image_callbacks() use
  a struct and an `ENUM` that are defined as follows

  The struct #H5FD_file_image_callbacks_t serves as a container
  for the callback functions and a pointer to user-supplied data.
  The struct is defined as follows:
  H5FDpublic.h H5FD_file_image_callbacks_t_snip

  Elements of the #H5FD_file_image_op_t are used by the
  callbacks to invoke certain operations on file images. The ENUM is
  defined as follows:
  H5FDpublic.h H5FD_file_image_op_t_snip

  The elements of the #H5FD_file_image_op_t are used in the following
  callbacks:

  - The `H5FD_file_image_callbacks_t`.image_malloc "image_malloc" callback
  contains a pointer to a function that must appear to HDF5 to have
  functionality identical to that of the standard C library `malloc`() call.

  - Signature in #H5FD_file_image_callbacks_t:
  H5FDpublic.h image_malloc_snip

  - The `H5FD_file_image_callbacks_t`.image_memcpy "image_memcpy"
  callback contains a pointer to a function
  that must appear to HDF5 to have functionality identical to that
  of the standard C library `memcopy`() call, except that it returns
  a `NULL` on failure. (The `memcpy` C Library routine is defined
  to return the `dest` parameter in all cases.)

  - Setting `H5FD_file_image_callbacks_t`.image_memcpy "image_memcpy"
  to `NULL` indicates that HDF5 should invoke
  the standard C library `memcpy`() routine when copying buffers.

  - Signature in #H5FD_file_image_callbacks_t:
  H5FDpublic.h image_memcpy_snip

  - The `H5FD_file_image_callbacks_t`.image_realloc "image_realloc" callback
  contains a pointer to a function that must appear to HDF5 to have
  functionality identical to that of the standard C library `realloc`() call.

  - Setting `H5FD_file_image_callbacks_t`.image_realloc "image_realloc"
  to `NULL` indicates that HDF5 should
  invoke the standard C library `realloc`() routine when resizing
  file image buffers.

  - Signature in #H5FD_file_image_callbacks_t:
  H5FDpublic.h image_realloc_snip

  - The `H5FD_file_image_callbacks_t`.image_free "image_free" callback contains
  a pointer to a function that must appear to HDF5 to have functionality
  identical to that of the standard C library `free`() call, except
  that it will return `0` (`SUCCEED`) on success and \c -1 (`FAIL`) on failure.

  - Setting `H5FD_file_image_callbacks_t`.image_free "image_free"
  to `NULL` indicates that HDF5 should invoke
  the standard C library `free`() routine when releasing file image
  buffers.

  - Signature in #H5FD_file_image_callbacks_t:
  H5FDpublic.h image_free_snip

  - The  `H5FD_file_image_callbacks_t`.udata_copy "udata_copy"
  callback contains a pointer to a function
  that, from the perspective of HDF5, allocates a buffer of suitable
  size, copies the contents of the supplied `udata` into the new
  buffer, and returns the address of the new buffer. The function
  returns NULL on failure. This function is necessary if a non-NULL
  udata parameter is supplied, so that property lists containing
  the image callbacks can be copied. If the `udata` parameter below
  is `NULL`, then this parameter should be `NULL` as well.

  - Signature in #H5FD_file_image_callbacks_t:
  H5FDpublic.h udata_copy_snip

  - The `H5FD_file_image_callbacks_t`.udata_free "udata_free"
  callback contains a pointer to a function
  that, from the perspective of HDF5, frees a user data block. This
  function is necessary if a non-NULL udata parameter is supplied so
  that property lists containing image callbacks can be discarded
  without a memory leak. If the udata parameter below is `NULL`,
  this parameter should be `NULL` as well.

  - Signature in #H5FD_file_image_callbacks_t:
  H5FDpublic.h udata_free_snip

  - `**udata**`, the final field in the #H5FD_file_image_callbacks_t
  struct, provides a pointer to user-defined data. This pointer will
  be passed to the
  H5FD_file_image_callbacks_t.image_malloc "image_malloc",
  H5FD_file_image_callbacks_t.image_memcpy "image_memcpy",
  H5FD_file_image_callbacks_t.image_realloc "image_realloc", and
  H5FD_file_image_callbacks_t.image_free "image_free" callbacks.
  Define udata as `NULL` if no user-defined data is provided.

  -------------------------------------------------------------------------
  Function: H5Pset_file_image_callbacks

  Purpose:     Sets the callbacks for file images. Some file drivers allow
  the use of user-defined callbacks for allocating, freeing and
  copying the drivers internal buffer, potentially allowing a
  clever user to do optimizations such as avoiding large mallocs
  and memcpys or to perform detailed logging.

  since: 1.8.9

  </details>

  **C implementation:** [H5Pfapl.c:3186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-3186)

  Source: [H5Pfapl.c:3172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-3172) · [H5Ppublic.h:4715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-4715) · [LMX adapter: document.lm2:53374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53374)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_863d23647d694f79).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_file_locking`](../../docs/core_catalog/bindings/document.lm2#L53058)

  H5Pset_file_locking() overrides the default file locking flag setting that was set when the library was configured.

  **Result:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_file_locking`](../../docs/core_catalog/bindings/document.lm2#L53058):**

  ```lm2
  document\hdf5\hdf5\H5Pset_file_locking(input_fapl_id input_use_file_locking input_ignore_when_disabled)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This setting can be overridden by the `HDF5_USE_FILE_LOCKING`
  environment variable.

  File locking is used when creating/opening a file to prevent
  problematic file accesses.

  -------------------------------------------------------------------------
  Function:    H5Pset_file_locking

  Purpose:     Sets the file locking property values.

  Overrides the default file locking flag setting that was
  set when the library was configured.

  Can be overridden by the HDF5_USE_FILE_LOCKING environment
  variable.

  File locking is used when creating/opening a file to prevent
  problematic file accesses.

  since: 1.10.7

  </details>

  **C implementation:** [H5Pfapl.c:5009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-5009)

  Source: [H5Pfapl.c:4990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-4990) · [H5Ppublic.h:4883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-4883) · [LMX adapter: document.lm2:53047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53047)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3f26c1f44d2726f5).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_file_space`](../../docs/core_catalog/bindings/document.lm2#L46991)

  Maps to the function H5Pset_file_space_strategy().

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_file_space`](../../docs/core_catalog/bindings/document.lm2#L46991):**

  ```lm2
  document\hdf5\hdf5\H5Pset_file_space(input_plist_id input_strategy input_threshold)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:	H5Pset_file_space

  Purpose:	Mapped to H5Pset_file_space_strategy().

  deprecated: When was this function deprecated?

  since: 1.10.0

  </details>

  **C implementation:** [H5Pdeprec.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdeprec.c&lang=en#line-525)

  Source: [H5Pdeprec.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdeprec.c&lang=en#line-515) · [H5Ppublic.h:10564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-10564) · [LMX adapter: document.lm2:46978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46978)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_90c4169272d8a2f4).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_file_space_strategy`](../../docs/core_catalog/bindings/document.lm2#L47029)

  H5Pset_file_space_strategy() sets the file space handling strategy, specifies persisting free-space or not (`persist`), and sets the free-space section size `threshold` in the file creation property list `plist_id.`

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_file_space_strategy`](../../docs/core_catalog/bindings/document.lm2#L47029):**

  ```lm2
  document\hdf5\hdf5\H5Pset_file_space_strategy(input_plist_id input_strategy input_persist input_threshold)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  #H5F_fspace_strategy_t is a struct defined in H5Fpublic.h as
  follows:

  H5Fpublic.h H5F_fspace_strategy_t_snip

  This setting cannot be changed for the life of the file.

  As the #H5F_FSPACE_STRATEGY_AGGR and #H5F_FSPACE_STRATEGY_NONE
  strategies do not use the free-space managers, the `persist`
  and `threshold` settings will be ignored for those strategies.

  -------------------------------------------------------------------------
  Function:	H5Pset_file_space_strategy

  Purpose:	Sets the "strategy" that the library employs in managing file space
  Sets the "persist" value as to persist free-space or not
  Sets the "threshold" value that the free space manager(s) will
  use to track free space sections. Ignore "persist" and
  "threshold" for strategies that do not use free-space managers.

  since: 1.10.1

  </details>

  **C implementation:** [H5Pfcpl.c:1215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=en#line-1215)

  Source: [H5Pfcpl.c:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=en#line-1201) · [H5Ppublic.h:3100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3100) · [LMX adapter: document.lm2:47013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47013)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_353a0bfb61fec799).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_istore_k`](../../docs/core_catalog/bindings/document.lm2#L56782)

  H5Pset_istore_k() sets the size of the parameter used to control the B-trees for indexing chunked datasets. This function is valid only for file creation property lists.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_istore_k`](../../docs/core_catalog/bindings/document.lm2#L56782):**

  ```lm2
  document\hdf5\hdf5\H5Pset_istore_k(input_plist_id input_ik)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ik is one half the rank of a tree that stores chunked
  raw data. On average, such a tree will be 75% full, or have
  an average rank of 1.5 times the value of `ik.`

  The HDF5 library uses (`ik*2`) as the maximum # of entries
  before splitting a B-tree node. Since only 2 bytes are used
  in storing # of entries for a B-tree node in an HDF5 file,
  (`ik*2`) cannot exceed 65536. The default value for
  ik is 32.

  1.6.4 `ik` parameter type changed to `unsigned.`

  -------------------------------------------------------------------------
  Function:	H5Pset_istore_k

  Purpose:	IK is one half the rank of a tree that stores chunked raw
  data.  On average, such a tree will be 75% full, or have an
  average rank of 1.5 times the value of IK.

  since: 1.0.0

  </details>

  **C implementation:** [H5Pfcpl.c:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=en#line-577)

  Source: [H5Pfcpl.c:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=en#line-565) · [H5Ppublic.h:3137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3137) · [LMX adapter: document.lm2:56771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56771)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e2d04ba52557a77c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_libver_bounds`](../../docs/core_catalog/bindings/document.lm2#L47062)

  H5Pset_libver_bounds() controls the range of library release versions that will be used when creating objects in a file. The object format versions are determined indirectly from the library release versions specified in the call.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_libver_bounds`](../../docs/core_catalog/bindings/document.lm2#L47062):**

  ```lm2
  document\hdf5\hdf5\H5Pset_libver_bounds(input_plist_id input_low input_high)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This property is set in the file access property list
  specified by the parameter `fapl_id.`

  The parameter `low` sets the earliest possible format
  versions that the library will use when creating objects in
  the file.  Note that earliest possible is different from
  earliest, as some features introduced in library versions
  later than 1.0.0 resulted in updates to object formats.
  The parameter `high` sets the latest format versions that
  the library will be allowed to use when creating objects in
  the file.

  The parameters `low` and `high` must be one of the
  enumerated values in the #H5F_libver_t struct, which is
  defined in H5Fpublic.h.

  #H5F_LIBVER_LATEST is equivalent to the highest explicitly numbered
  API value in #H5F_libver_t, indicating that this is currently the
  latest format available.

  The library supports the following pairs of (`low`, `high`)
  combinations as derived from the values in #H5F_libver_t:

  <table>
  <tr>
  <th>Value of `low` and `high`</th>
  <th>Result</th>
  </tr>
  <tr>
  <td>`low`=#H5F_LIBVER_EARLIEST
  high=<any other version but not #H5F_LIBVER_LATEST></td>
  <td>
  The library will create objects with the earliest
  possible format versions.
  The library will allow objects to be created with the
  latest format versions available to library release
  specified in the `high` value.
  API calls that create objects or features that are
  available to versions of the library greater than the
  specified version in `high` will fail.</td>
  </tr>
  <tr>
  <td>`low`=#H5F_LIBVER_V18
  high=<any version higher than `low` but not #H5F_LIBVER_LATEST></td>
  <td>
  The library will create objects with the latest format
  versions available to library release 1.8.x.
  The library will allow objects to be created with the latest
  format versions available to library release specified
  in the `high` value.
  API calls that create objects or features that are
  available to versions of the library greater than the
  specified version in `high` will fail.
  Earlier versions of the library may not be able to access
  objects created with this setting.</td>
  </tr>
  <tr>
  <td>`low`=#H5F_LIBVER_V110
  high=<any version higher than `low` but not #H5F_LIBVER_LATEST></td>
  <td>
  The library will create objects with the latest format
  versions available to library release 1.10.x.
  The library will allow objects to be created with the latest
  format versions available to library release specified
  in the `high` value.
  API calls that create objects or features that are available
  to versions of the library greater than version specified in
  high will fail.
  Earlier versions of the library may not be able to access
  objects created with this setting.</td>
  </tr>
  <tr>
  <td>`low`=#H5F_LIBVER_V112
  high=<any version higher than `low` but not #H5F_LIBVER_LATEST></td>
  <td>
  The library will create objects with the latest format
  versions available to library release 1.12.x.
  The library will allow objects to be created with the latest
  format versions available to library release specified
  in the `high` value.
  API calls that create objects or features that are available
  to versions of the library greater than version specified in
  high will fail.
  Earlier versions of the library may not be able to access
  objects created with this setting.</td>
  </tr>
  <tr>
  <td>`low`=#H5F_LIBVER_V114
  high=<any version higher than `low` but not #H5F_LIBVER_LATEST></td>
  <td>
  The library will create objects with the latest format
  versions available to library release 1.14.x.
  The library will allow objects to be created with the latest
  format versions available to library release specified
  in the `high` value.
  API calls that create objects or features that are available
  to versions of the library greater than version specified in
  high will fail.
  Earlier versions of the library may not be able to access
  objects created with this setting.</td>
  </tr>
  <tr>
  <td>`low`=#H5F_LIBVER_V200
  high=<any version higher than `low` but not #H5F_LIBVER_LATEST></td>
  <td>
  The library will create objects with the latest format
  versions available to library release 2.0.x.
  The library will allow objects to be created with the latest
  format versions available to library release specified
  in the `high` value.
  API calls that create objects or features that are available
  to versions of the library greater than version specified in
  high will fail.
  Earlier versions of the library may not be able to access
  objects created with this setting.</td>
  </tr>
  <tr>
  <td>`low`=high </td>
  <td>
  The library will create objects with the latest format
  versions available to library release specified.
  The objects written with this setting may be
  accessible to a smaller range of library versions than
  would be the case if low is set to #H5F_LIBVER_EARLIEST.
  API calls that create objects or features that are available
  to versions of the library greater than the specified
  release will fail.
  Earlier versions of the library may not be able to access
  objects created with this setting.</td>
  </tr>
  <tr>
  <td>`low`=#H5F_LIBVER_EARLIEST
  high=#H5F_LIBVER_LATEST</td>
  <td>
  The library will create objects with the earliest possible
  format versions.
  The library will allow objects to be created with the latest
  format versions available to the latest release.  See
  note #H5F_LIBVER_LATEST below the table.
  This is the library default setting and provides the greatest
  format compatibility.</td>
  </tr>
  <tr>
  <td>`low`=<any version lower than `high`>
  high=#H5F_LIBVER_LATEST</td>
  <td>
  The library will create objects with the latest format
  versions available to library release `low.`
  The library will allow objects to be created with the latest
  format versions available to the latest release.  See
  note *H5F_LIBVER_LATEST* below the table.
  This setting allows users to take advantage of the latest
  features and performance enhancements in the library.
  Earlier versions of the library may not be able to access
  objects created with this setting.</td>
  </tr>
  <tr>
  <td>`low`=#H5F_LIBVER_LATEST
  high=#H5F_LIBVER_LATEST</td>
  <td>
  The library will create objects with the latest format
  versions available to the latest release.
  The library will allow objects to be created with the latest
  format versions available to the latest release.  See
  note *H5F_LIBVER_LATEST* below the table.
  This setting allows users to take advantage of the latest
  features and performance enhancements in the library.
  However, objects written with this setting may be
  accessible to a smaller range of library versions than
  would be the case if low is set to #H5F_LIBVER_EARLIEST.
  Earlier versions of the library may not be able to access
  objects created with this setting.</td>
  </tr>
  </table>

  The default settings are `low`=#H5F_LIBVER_V18, `high`=#H5F_LIBVER_LATEST.

  2.0.0  Default setting for `low` changed to #H5F_LIBVER_V18

  1.10.2 #H5F_LIBVER_V18 added to the enumerated defines in
  #H5F_libver_t.

  -------------------------------------------------------------------------
  Function:    H5Pset_libver_bounds

  Purpose:    Indicates which versions of the file format the library should
  use when creating objects.  LOW is the earliest version of the HDF5
  library that is guaranteed to be able to access the objects created
  (the format of some objects in an HDF5 file may not have changed between
  versions of the HDF5 library, possibly allowing earlier versions of the
  HDF5 library to access those objects) and HIGH is the latest version
  of the library required to access the objects created (later versions
  of the HDF5 library will also be able to access those objects).

  LOW is used to require that objects use a more modern format and HIGH
  is used to restrict objects from using a more modern format.

  The special values of H5F_FORMAT_EARLIEST and H5F_FORMAT_LATEST can be
  used in the following manner:  Setting LOW and HIGH to H5F_FORMAT_LATEST
  will produce files whose objects use the latest version of the file
  format available in the current HDF5 library for each object created.
  Setting LOW and HIGH to H5F_FORMAT_EARLIEST will produce files that that
  always require the use of the earliest version of the file format for
  each object created. [NOTE!  LOW=HIGH=H5F_FORMAT_EARLIEST is not
  implemented as of version 1.8.0 and setting LOW and HIGH to
  H5F_FORMAT_EARLIEST will produce an error currently].

  Currently, the only two valid combinations for this routine are:
  LOW = H5F_FORMAT_EARLIEST and HIGH = H5F_FORMAT_LATEST (the default
  setting, which creates objects with the earliest version possible for
  each object, but no upper limit on the version allowed to be created if
  a newer version of an object's format is required to support a feature
  requested with an HDF5 library API routine), and LOW = H5F_FORMAT_LATEST
  and HIGH = H5F_FORMAT_LATEST (which is described above).

  The LOW and HIGH values set with this routine at imposed with each
  HDF5 library API call that creates objects in the file.  API calls that
  would violate the LOW or HIGH format bound will fail.

  Setting the LOW and HIGH values will not affect reading/writing existing
  objects, only the creation of new objects.

  Note: Eventually we want to add more values to the H5F_libver_t
  enumerated type that indicate library release values where the file
  format was changed (like "H5F_FORMAT_1_2_0" for the file format changes
  in the 1.2.x release branch and possibly even "H5F_FORMAT_1_4_2" for
  a change mid-way through the 1.4.x release branch, etc).

  Adding more values will allow applications to make settings like the
  following:
  LOW = H5F_FORMAT_EARLIEST, HIGH = H5F_FORMAT_1_2_0 => Create objects
  with the earliest possible format and don't allow any objects
  to be created that require a library version greater than 1.2.x
  (This is the "make certain that <application> linked with v1.2.x
  of the library can read the file produced" use case)

  LOW = H5F_FORMAT_1_4_2, HIGH = H5F_FORMAT_LATEST => create objects
  with at least the version of their format that the 1.4.2 library
  uses and allow any later version of the object's format
  necessary to represent features used.
  (This is the "make certain to take advantage of <new feature>
  in the file format" use case (maybe <new feature> is smaller
  or scales better than an earlier version, which would otherwise
  be used))

  LOW = H5F_FORMAT_1_2_0, HIGH = H5F_FORMAT_1_6_0 => creates objects
  with at least the version of their format that the 1.2.x library
  uses and don't allow any objects to be created that require a
  library version greater than 1.6.x.
  (Not certain of a particular use case for these settings,
  although its probably just the logical combination of the
  previous two; it just falls out as possible/logical (if it turns
  out to be hard to implement in some way, we can always disallow
  it))

  Note #2:     We talked about whether to include enum values for only library
  versions where the format changed and decided it would be less confusing
  for application developers if we include enum values for _all_ library
  releases and then map down to the previous actual library release which
  had a format change.

  Note #3: The enumerated define for H5F_libver_t in 1.10 is:
  typedef enum H5F_libver_t {
  H5F_LIBVER_ERROR = -1,
  H5F_LIBVER_EARLIEST = 0,
  H5F_LIBVER_V18 = 1,
  H5F_LIBVER_V110 = 2,
  H5F_LIBVER_NBOUNDS
  } H5F_libver_t;
  #define H5F_LIBVER_LATEST       H5F_LIBVER_V110

  The library supports five pairs of (low, high) combinations via H5Pset_libver_bounds():
  1) H5F_LIBVER_EARLIEST, H5F_LIBVER_V18
  2) H5F_LIBVER_EARLIEST, H5F_LIBVER_LATEST
  4) H5F_LIBVER_V18, H5F_LIBVER_V18
  4) H5F_LIBVER_V18, H5F_LIBVER_LATEST
  5) H5F_LIBVER_LATEST, H5F_LIBVER_LATEST
  See detailed description in the RFC: Setting Bounds for Object Creation in HDF5 1.10.0.

  note: *H5F_LIBVER_LATEST*:
  Since 2.0.x is also #H5F_LIBVER_LATEST, there is no upper
  limit on the format versions to use.  That is, if a
  newer format version is required to support a feature
  in 2.0.x series, this setting will allow the object to be
  created.

  since: 1.8.0

  </details>

  **C implementation:** [H5Pfapl.c:2842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-2842)

  Source: [H5Pfapl.c:2740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-2740) · [H5Ppublic.h:4936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-4936) · [LMX adapter: document.lm2:47049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47049)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ffc647897216f222).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_local_heap_size_hint`](../../docs/core_catalog/bindings/document.lm2#L56100)

  H5Pset_local_heap_size_hint() is used with original-style HDF5 groups (see “Motivation” below) to specify the anticipated maximum local heap size, size_hint, for groups created with the group creation property list `plist_id.` The HDF5 library then uses \p size_hint to allocate contiguous local heap space in the file for each group created with `plist_id.`

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Upstream example:**

  ```c
           size_hint = max_number_of_group_members  *
                       (average_length_of_group_member_link_names + 2)
  ```

  **Call shape [`H5Pset_local_heap_size_hint`](../../docs/core_catalog/bindings/document.lm2#L56100):**

  ```lm2
  document\hdf5\hdf5\H5Pset_local_heap_size_hint(input_plist_id input_size_hint)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  For groups with many members or very few members, an appropriate
  initial value of `size_hint` would be the anticipated number of
  group members times the average length of group member names, plus a
  small margin:
  If it is known that there will be groups with zero members, the use
  of a group creation property list with `size_hint` set to to 1 (one)
  will guarantee the smallest possible local heap for each of those groups.

  Setting `size_hint` to zero (0) causes the library to make a
  reasonable estimate for the default local heap size.

  Motivation:
  In situations where backward-compatibility is required, specifically, when
  libraries prior to HDF5 Release 1.8.0 may be used to read the file, groups
  must be created and maintained in the original style. This is HDF5's default
  behavior. If backward compatibility with pre-1.8.0 libraries is not a concern,
  greater efficiencies can be obtained with the new-format compact and indexed
  groups.

  See the \Bold{Group implementations in HDF5:} in the
  H5G API introduction (at the bottom).\n
  H5Pset_local_heap_size_hint() is useful for tuning file size when files
  contain original-style groups with either zero members or very large
  numbers of members.\n
  The original style of HDF5 groups, the only style available prior to HDF5
  Release 1.8.0, was well-suited for moderate-sized groups but was not optimized
  for either very small or very large groups.

  This original style remains the
  default, but two new group implementations were introduced in HDF5 Release 1.8.0:
  compact groups to accommodate zero to small numbers of members and indexed groups
  for thousands or tens of thousands of members ... or millions, if that's what
  your application requires.\n
  The local heap size hint, `size_hint`, is a performance tuning parameter for
  original-style groups. As indicated above, an HDF5 group may have zero, a handful,
  or tens of thousands of members.

  Since the original style of HDF5 groups stores the
  metadata for all of these group members in a uniform format in a local heap, the size
  of that metadata (and hence, the size of the local heap) can vary wildly from group
  to group. To intelligently allocate space and to avoid unnecessary fragmentation of
  the local heap, it can be valuable to provide the library with a hint as to the local
  heap's likely eventual size. This can be particularly valuable when it is known that
  a group will eventually have a great many members.

  It can also be useful in conserving
  space in a file when it is known that certain groups will never have any members.

  -------------------------------------------------------------------------
  Function:    H5Pset_local_heap_size_hint

  Purpose:     Set the "size hint" for creating local heaps for a group.

  since: 1.8.0

  </details>

  **C implementation:** [H5Pgcpl.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pgcpl.c&lang=en#line-145)

  Source: [H5Pgcpl.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pgcpl.c&lang=en#line-135) · [H5Ppublic.h:9169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-9169) · [LMX adapter: document.lm2:56087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56087)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5c32dd2eb6d02c2e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_multi_type`](../../docs/core_catalog/bindings/document.lm2#L46907)

  H5Pset_multi_type() sets the \Emph{type of data} property in the file access property list `fapl_id.` This setting enables a user application to specify the type of data the application wishes to access so that the application can retrieve a file handle for low-level access to the particular member of a set of \TText{MULTI} files in which that type of data is stored. The file handle is retrieved with a separate call to H5Fget_vfd_handle() (or, in special circumstances, to H5FDget_vfd_handle(); see `VFLTN`.

  **Result:** \herr_t

  Success:        Non-negative value.
  Failure:        Negative value.

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_multi_type`](../../docs/core_catalog/bindings/document.lm2#L46907):**

  ```lm2
  document\hdf5\hdf5\H5Pset_multi_type(input_fapl_id input_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The type of data specified in `type` may be one of the following:

  <table>
  <tr>
  <td>#H5FD_MEM_SUPER</td>    <td>Super block data</td>
  </tr>
  <tr>
  <td>#H5FD_MEM_BTREE</td>    <td>B-tree data</td>
  </tr>
  <tr>
  <td>#H5FD_MEM_DRAW</td>    <td>Dataset raw data</td>
  </tr>
  <tr>
  <td>#H5FD_MEM_GHEAP</td>    <td>Global heap data</td>
  </tr>
  <tr>
  <td>#H5FD_MEM_LHEAP</td>    <td>Local Heap data</td>
  </tr>
  <tr>
  <td>#H5FD_MEM_OHDR</td>    <td>Object header data</td>
  </tr>
  </table>

  This function is for use only when accessing an HDF5 file written as a set of
  files with the \TText{MULTI} file driver.

  -------------------------------------------------------------------------
  Function:    H5Pset_multi_type

  Purpose:     Set data type for multi driver.  This file access property
  list will be passed to H5Fget_vfd_handle or H5FDget_vfd_handle
  to retrieve VFD file handle.

  since: 1.6.0

  </details>

  **C implementation:** [H5Pfapl.c:2079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-2079)

  Source: [H5Pfapl.c:2066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-2066) · [H5Ppublic.h:5316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-5316) · [LMX adapter: document.lm2:46894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46894)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d41e8fc8a8f3cbf0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_relax_file_integrity_checks`](../../docs/core_catalog/bindings/document.lm2#L56913)

  #H5F_RFIC_UNUSUAL_NUM_UNUSED_NUMERIC_BITS suppresses integrity checks for detecting unusually high values for the number of unused bits in numeric datatype classes (H5T_INTEGER, H5T_FLOAT, and H5T_BITFIELD).

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_relax_file_integrity_checks`](../../docs/core_catalog/bindings/document.lm2#L56913):**

  ```lm2
  document\hdf5\hdf5\H5Pset_relax_file_integrity_checks(input_plist_id input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  #H5F_RFIC_UNUSUAL_NUM_UNUSED_NUMERIC_BITS suppresses integrity checks for detecting unusually high values for the number of unused bits in numeric datatype classes (H5T_INTEGER, H5T_FLOAT, and H5T_BITFIELD). Integrity checks are triggered when the precision for a datatype (i.e. the number of bits containing actual data) is less than half of the datatype's size and the datatype is greater than 1 byte in size. For example, a datatype with a precision of 15 bits and a size of 4 bytes (i.e. 32 bits) will issue an error, but a datatype with 17 bits of precision and a size of 4 bytes will not issue an error, nor will a datatype with a precision of 1, 2, or 3 bits and a size of 1 byte issue an error. #H5F_RFIC_ALL relaxes all integrity checks above.

  Incorrectly encoded or corrupted metadata in a native HDF5
  format file can cause incorrect library behavior when the metadata
  has no checksum.  Integrity checks within the library detect these
  circumstances and issue errors when incorrect metadata is found.
  Unfortunately, some of the integrity checks for detecting these
  circumstances may incorrectly issue an error for a valid HDF5 file
  that was intentionally created with these configurations.
  Setting the appropriate flag(s) with this routine will relax the
  file integrity checks for these valid files and suppress errors
  when accessing objects with these configurations.

  The library will also issue errors when these configurations are
  used to create objects, preventing applications from unintentionally
  creating them.  Setting the appropriate flag with this routine will
  also suppress those errors on creation, although using this routine
  and the appropriate flag(s) will still be required when accessing
  files created with these configurations.

  A more complete solution that avoids errors on both object creation
  and access is to use the H5Pset_libver_bounds routine with a low
  bound of at least #H5F_LIBVER_V18 when creating objects with these
  configurations.  This will cause the library to checksum a file's
  metadata, allowing accidental data corruption to be correctly
  detected and errors correctly issued without ambiguity.

  -------------------------------------------------------------------------
  Function:    H5Pset_relax_file_integrity_checks

  Purpose:     Relax certain file integrity checks that may issue errors
  for valid files that have the potential for incorrect library
  behavior when data is incorrect or corrupted.

  since: 1.14.4

  </details>

  **C implementation:** [H5Pfapl.c:6446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-6446)

  Source: [H5Pfapl.c:6434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-6434) · [H5Ppublic.h:5813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-5813) · [LMX adapter: document.lm2:56900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c3960ce5564e2300).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_shared_mesg_index`](../../docs/core_catalog/bindings/document.lm2#L57353)

  H5Pset_shared_mesg_index() is used to configure the specified shared object header message index, setting the types of messages that may be stored in the index and the minimum size of each message.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_shared_mesg_index`](../../docs/core_catalog/bindings/document.lm2#L57353):**

  ```lm2
  document\hdf5\hdf5\H5Pset_shared_mesg_index(input_plist_id input_index_num input_mesg_type_flags input_min_mesg_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  plist_id specifies the file creation property list.

  index_num specifies the index to be configured.
  index_num is zero-indexed, so in a file with three indexes,
  they will be numbered 0, 1, and 2.

  mesg_type_flags and `min_mesg_size` specify, respectively,
  the types and minimum size of messages that can be stored in
  this index.

  Valid message types are as follows:

  <table>
  <tr>
  <td>#H5O_SHMESG_NONE_FLAG</td>
  <td>No shared messages</td>
  </tr>
  <tr>
  <td>#H5O_SHMESG_SDSPACE_FLAG</td>
  <td>Simple dataspace message</td>
  </tr>
  <tr>
  <td>#H5O_SHMESG_DTYPE_FLAG</td>
  <td>Datatype message</td>
  </tr>
  <tr>
  <td>#H5O_SHMESG_FILL_FLAG</td>
  <td>Fill value message</td>
  </tr>
  <tr>
  <td>#H5O_SHMESG_PLINE_FLAG</td>
  <td>Filter pipeline message</td>
  </tr>
  <tr>
  <td>#H5O_SHMESG_ATTR_FLAG</td>
  <td>Attribute message</td>
  </tr>
  <tr>
  <td>#H5O_SHMESG_ALL_FLAG</td>
  <td>All message types; i.e., equivalent to the following:
  (#H5O_SHMESG_SDSPACE_FLAG | #H5O_SHMESG_DTYPE_FLAG |
  #H5O_SHMESG_FILL_FLAG | #H5O_SHMESG_PLINE_FLAG |
  #H5O_SHMESG_ATTR_FLAG)</td>
  </tr>
  </table>

  -------------------------------------------------------------------------
  Function:	H5Pset_shared_mesg_index

  Purpose:	Configure a given shared message index.  Sets the types of
  message that should be stored in this index and the minimum
  size of a message in the index.

  INDEX_NUM is zero-indexed (in a file with three indexes,
  they are numbered 0, 1, and 2).

  since: 1.8.0

  </details>

  **C implementation:** [H5Pfcpl.c:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=en#line-811)

  Source: [H5Pfcpl.c:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=en#line-796) · [H5Ppublic.h:3167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3167) · [LMX adapter: document.lm2:57340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57340)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c03c7cf64b7224cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_shared_mesg_nindexes`](../../docs/core_catalog/bindings/document.lm2#L56813)

  H5Pset_shared_mesg_nindexes() sets the number of shared object header message indexes in the specified file creation property list.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_shared_mesg_nindexes`](../../docs/core_catalog/bindings/document.lm2#L56813):**

  ```lm2
  document\hdf5\hdf5\H5Pset_shared_mesg_nindexes(input_plist_id input_nindexes)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This setting determines the number of shared object header
  message indexes, `nindexes`, that will be available in files
  created with this property list. These indexes can then be
  configured with H5Pset_shared_mesg_index().

  If `nindexes` is set to 0 (zero), shared object header messages
  are disabled in files created with this property list.

  There is a limit of #H5O_SHMESG_MAX_NINDEXES (8) that can be set
  with H5Pset_shared_mesg_nindexes(). An error will occur if
  specifying a value of `nindexes` that is greater than this value.

  -------------------------------------------------------------------------
  Function:	H5Pset_shared_mesg_nindexes

  Purpose:	Set the number of Shared Object Header Message (SOHM)
  indexes specified in this property list.  If this is
  zero then shared object header messages are disabled
  for this file.

  These indexes can then be configured with
  H5Pset_shared_mesg_index.  H5Pset_shared_mesg_phase_chage
  also controls settings for all indexes.

  since: 1.8.0

  </details>

  **C implementation:** [H5Pfcpl.c:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=en#line-744)

  Source: [H5Pfcpl.c:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=en#line-727) · [H5Ppublic.h:3236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3236) · [LMX adapter: document.lm2:56801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56801)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3d33fad551214512).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_shared_mesg_phase_change`](../../docs/core_catalog/bindings/document.lm2#L57318)

  H5Pset_shared_mesg_phase_change() sets threshold values for storage of shared object header message indexes in a file. These phase change thresholds determine the point at which the index storage mechanism changes from a more compact list format to a more performance-oriented B-tree format, and vice-versa.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_shared_mesg_phase_change`](../../docs/core_catalog/bindings/document.lm2#L57318):**

  ```lm2
  document\hdf5\hdf5\H5Pset_shared_mesg_phase_change(input_plist_id input_max_list input_min_btree)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  By default, a shared object header message index is initially
  stored as a compact list. When the number of messages in an
  index exceeds the threshold value of `max_list`, storage
  switches to a B-tree for improved performance. If the number
  of messages subsequently falls below the `min_btree` threshold,
  the index will revert to the list format.

  If `max_list` is set to 0 (zero), shared object header message
  indexes in the file will be created as B-trees and will never
  revert to lists.

  plist_id specifies the file creation property list.

  -------------------------------------------------------------------------
  Function:	H5Pset_shared_mesg_phase_change

  Purpose:	Sets the cutoff values for indexes storing shared object
  header messages in this file.  If more than max_list
  messages are in an index, that index will become a B-tree.
  Likewise, a B-tree index containing fewer than min_btree
  messages will be converted to a list.

  If the max_list is zero then SOHM indexes in this file will
  never be lists but will be created as B-trees.

  since: 1.8.0

  </details>

  **C implementation:** [H5Pfcpl.c:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=en#line-1095)

  Source: [H5Pfcpl.c:1078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=en#line-1078) · [H5Ppublic.h:3268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3268) · [LMX adapter: document.lm2:57303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57303)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_66dad18b22368059).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_sizes`](../../docs/core_catalog/bindings/document.lm2#L56409)

  H5Pset_sizes() sets the byte size of the offsets and lengths used to address objects in an HDF5 file. This function is only valid for file creation property lists. Passing in a value of 0 for one of the parameters retains the current value. The default value for both values is the same as sizeof(hsize_t) in the library (normally 8 bytes). Valid values currently are 2, 4, 8 and 16.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_sizes`](../../docs/core_catalog/bindings/document.lm2#L56409):**

  ```lm2
  document\hdf5\hdf5\H5Pset_sizes(input_plist_id input_sizeof_addr input_sizeof_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:	H5Pset_sizes

  Purpose:	Sets file size-of addresses and sizes.	PLIST_ID should be a
  file creation property list.  A value of zero causes the
  property to not change.

  since: 1.0.0

  </details>

  **C implementation:** [H5Pfcpl.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=en#line-389)

  Source: [H5Pfcpl.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=en#line-377) · [H5Ppublic.h:3304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3304) · [LMX adapter: document.lm2:56395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56395)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ef022c151ac168c1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_small_data_block_size`](../../docs/core_catalog/bindings/document.lm2#L52453)

  H5Pset_small_data_block_size() reserves blocks of `size` bytes for the contiguous storage of the raw data portion of \Emph{small} datasets. The HDF5 library then writes the raw data from small datasets to this reserved space, thus reducing unnecessary discontinuities within blocks of meta data and improving I/O performance.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_small_data_block_size`](../../docs/core_catalog/bindings/document.lm2#L52453):**

  ```lm2
  document\hdf5\hdf5\H5Pset_small_data_block_size(input_fapl_id input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A small data block is actually allocated the first time a qualifying
  small dataset is written to the file. Space for the raw data portion
  of this small dataset is suballocated within the small data block.
  The raw data from each subsequent small dataset is also written to
  the small data block until it is filled; additional small data
  blocks are allocated as required.

  The HDF5 library employs an algorithm that determines whether I/O
  performance is likely to benefit from the use of this mechanism with
  each dataset as storage space is allocated in the file. A larger
  size will result in this mechanism being employed with larger
  datasets.

  The small data block size is set as an allocation property in the
  file access property list identified by `fapl_id.`

  Setting `size` to zero (\TText{0}) disables the small data block mechanism.

  -------------------------------------------------------------------------
  Function:    H5Pset_small_data_block_size

  Purpose:    Sets the minimum size of "small" raw data block allocations
  when the H5FD_FEAT_AGGREGATE_SMALLDATA is set by a VFL driver.
  Each "small" raw data block is allocated to be this size and then
  pieces of raw data which are small enough to fit are sub-allocated from
  this block.

  The default value is set to 2048 (bytes), indicating that raw data
  smaller than this value will be attempted to be bunched together in (at
  least) 2K blocks in the file.  Setting the value to 0 with this API
  function will turn off the "small" raw data aggregation, even if the
  VFL driver attempts to use that strategy.

  since: 1.4.4

  </details>

  **C implementation:** [H5Pfapl.c:2689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-2689)

  Source: [H5Pfapl.c:2669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-2669) · [H5Ppublic.h:5433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-5433) · [LMX adapter: document.lm2:52431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52431)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f650708bdb647574).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_sym_k`](../../docs/core_catalog/bindings/document.lm2#L57270)

  H5Pset_sym_k() sets the size of parameters used to control the symbol table nodes.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_sym_k`](../../docs/core_catalog/bindings/document.lm2#L57270):**

  ```lm2
  document\hdf5\hdf5\H5Pset_sym_k(input_plist_id input_ik input_lk)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function is valid only for file creation property lists.
  Passing in a value of zero (0) for one of the parameters retains
  the current value.

  ik is one half the rank of a B-tree that stores a symbol
  table for a group. Internal nodes of the symbol table are on
  average 75% full. That is, the average rank of the tree is
  1.5 times the value of `ik.` The HDF5 library uses (`ik*2`) as
  the maximum # of entries before splitting a B-tree node. Since
  only 2 bytes are used in storing # of entries for a B-tree node
  in an HDF5 file, (`ik*2`) cannot exceed 65536. The default value
  for `ik` is 16.

  lk is one half of the number of symbols that can be stored in
  a symbol table node. A symbol table node is the leaf of a symbol
  table tree which is used to store a group. When symbols are
  inserted randomly into a group, the group's symbol table nodes are
  75% full on average. That is, they contain 1.5 times the number of
  symbols specified by `lk.` The default value for `lk` is 4.

  1.6.4 `ik` parameter type changed to \em unsigned.
  1.6.0 The `ik` parameter has changed from type int to
  unsigned.

  -------------------------------------------------------------------------
  Function:	H5Pset_sym_k

  Purpose:	IK is one half the rank of a tree that stores a symbol
  table for a group.  Internal nodes of the symbol table are on
  average 75% full.  That is, the average rank of the tree is
  1.5 times the value of IK.

  LK is one half of the number of symbols that can be stored in
  a symbol table node.  A symbol table node is the leaf of a
  symbol table tree which is used to store a group.  When
  symbols are inserted randomly into a group, the group's
  symbol table nodes are 75% full on average.  That is, they
  contain 1.5 times the number of symbols specified by LK.

  Either (or even both) of IK and LK can be zero in which case
  that value is left unchanged.

  since: 1.0.0

  </details>

  **C implementation:** [H5Pfcpl.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=en#line-495)

  Source: [H5Pfcpl.c:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=en#line-472) · [H5Ppublic.h:3328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3328) · [LMX adapter: document.lm2:57259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57259)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_aecf46cf342dba29).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_userblock`](../../docs/core_catalog/bindings/document.lm2#L52514)

  H5Pset_userblock() sets the user block size of a file creation property list. The default user block size is 0; it may be set to any power of 2 equal to 512 or greater (512, 1024, 2048, etc.).

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_userblock`](../../docs/core_catalog/bindings/document.lm2#L52514):**

  ```lm2
  document\hdf5\hdf5\H5Pset_userblock(input_plist_id input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:	H5Pset_userblock

  Purpose:	Sets the userblock size field of a file creation property
  list.

  since: 1.0.0

  </details>

  **C implementation:** [H5Pfcpl.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=en#line-314)

  Source: [H5Pfcpl.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=en#line-303) · [H5Ppublic.h:3370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3370) · [LMX adapter: document.lm2:52503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52503)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e207fb04d5a4fd1a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Data conversion and transfer

| Arguments | Meaning and use |
| --- | --- |
| `dims` | A dataspace/selection: rank/dims describes shape, and start/stride/count/block defines a hyperslab. Mem_space_id and file_space_id map selected memory and file elements. |
| `plist_id`, `dxpl_id`, `dapl_id`, `fapl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `func`, `udata` | An iteration/conversion callback and its user state. The callback receives current-object information according to its contract. |
| `expression`, `boundary`, `alloc_func`, `alloc_info`, `free_func`, `free_info`, `selection_io_mode`, `dims` | A data-transform expression, append-callback boundary and variable-length-data allocators with their state; selection_io_mode selects selection I/O behavior. |

- [`document\hdf5\H5Pget_actual_selection_io_mode`](../../docs/core_catalog/bindings/document.lm2#L55769)

  Motivation: A user can request selection I/O to be performed via a data transfer property list (DXPL). This can be used to enable collective I/O with type conversion, or with custom VFDs that support vector or selection I/O. However, there are conditions that can cause HDF5 to forgo selection or vector I/O and perform legacy (scalar) I/O instead. This function allows the user to determine which type or types of I/O were actually performed.

  **Result:** \herr_t

  **Call shape [`H5Pget_actual_selection_io_mode`](../../docs/core_catalog/bindings/document.lm2#L55769):**

  ```lm2
  document\hdf5\hdf5\H5Pget_actual_selection_io_mode(input_plist_id input_actual_selection_io_mode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Pget_actual_selection_io_mode() allows the user to determine which
  type(s) of I/O were actually performed on raw data during the last
  I/O operation which used `plist_id.`  This property is set after
  all I/O is completed; if I/O fails, it will not be set.

  H5Pget_no_selection_io_cause() can be used to determine the reason
  why selection or vector I/O was not performed.

  Valid bitflags returned in `actual_selection_io_mode` are listed
  as follows.

  - #H5D_SCALAR_IO
  Scalar (or legacy MPIO) I/O was performed
  - #H5D_VECTOR_IO
  Vector I/O was performed
  - #H5D_SELECTION_IO
  Selection I/O was performed

  0 or more of these can be present in `actual_selection_io_mode` in
  a bitwise fashion, since a single operation can trigger multiple
  instances of I/O, possibly with different types.  A value of `0`
  indicates no raw data I/O was performed during the operation.

  Be aware that this function will only include raw data I/O performed
  to/from disk as part of the last I/O operation.  Any metadata
  I/O, including attribute and compact dataset I/O, is disregarded.
  It is also possible that data was cached in the dataset chunk cache
  or sieve buffer, which may prevent I/O from hitting the disk, and
  thereby prevent it from being counted by this function.

  since: 1.14.3

  </details>

  **C implementation:** [H5Pdxpl.c:2474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-2474)

  Source: [H5Ppublic.h:8706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-8706) · [LMX adapter: document.lm2:55757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55757) · [H5Ppublic.h:8759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-8759) · [LMX adapter: document.lm2:55757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55757)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_30d87e7967f1f1a7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_append_flush`](../../docs/core_catalog/bindings/document.lm2#L57055)

  H5Pget_append_flush() obtains the following information from the dataset access property list, `dapl_id.`

  **Result:** \herr_t

  **Call shape [`H5Pget_append_flush`](../../docs/core_catalog/bindings/document.lm2#L57055):**

  ```lm2
  document\hdf5\hdf5\H5Pget_append_flush(input_dapl_id input_dims input_boundary input_func input_udata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  boundary consists of the sizes set up in the access
  property list that are used to determine when a dataset
  dimension size hits the boundary. Only at most `dims`
  boundary sizes are retrieved, and `dims` will not exceed
  the corresponding value that is set in the property list.

  func is the user-defined callback function to invoke when
  a dataset's appended dimension size reaches a boundary and
  udata is the user-defined input data for the callback
  function.

  since: 1.10.0

  </details>

  **C implementation:** [H5Pdapl.c:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=en#line-1352)

  Source: [H5Ppublic.h:7310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-7310) · [LMX adapter: document.lm2:57040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57040) · [H5Ppublic.h:7341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-7341) · [LMX adapter: document.lm2:57040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57040)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_78bc168b870d169e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_data_transform`](../../docs/core_catalog/bindings/document.lm2#L54282)

  H5Pget_data_transform() retrieves the data transform expression previously set in the dataset transfer property list `plist_id` by H5Pset_data_transform().

  **Result:** Success: the size of the transform expression. Failure: a negative
  value.

  **Call shape [`H5Pget_data_transform`](../../docs/core_catalog/bindings/document.lm2#L54282):**

  ```lm2
  document\hdf5\hdf5\H5Pget_data_transform(input_plist_id input_expression input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Pget_data_transform() can be used to both retrieve the transform
  expression and query its size.

  If `expression` is non-NULL, up to `size` bytes of the data
  transform expression are written to the buffer. If `expression`
  is NULL, `size` is ignored, and the function does not write
  anything to the buffer. The function always returns the size of
  the data transform expression.

  If 0 is returned for the size of the expression, no data transform
  expression exists for the property list.

  If an error occurs, the buffer pointed to by `expression` is
  unchanged, and the function returns a negative value.

  since: 1.8.0

  </details>

  **C implementation:** [H5Pdxpl.c:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-1042)

  Source: [H5Ppublic.h:7911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-7911) · [LMX adapter: document.lm2:54270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54270) · [H5Ppublic.h:7948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-7948) · [LMX adapter: document.lm2:54270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54270)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_208e6134bdfdc7bf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_edc_check`](../../docs/core_catalog/bindings/document.lm2#L43600)

  H5Pget_edc_check() queries the dataset transfer property list `plist` to determine whether error detection is enabled for data read operations.

  **Result:** Returns `H5Z_ENABLE_EDC` or `H5Z_DISABLE_EDC` if successful;
  otherwise returns a negative value.

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pget_edc_check`](../../docs/core_catalog/bindings/document.lm2#L43600):**

  ```lm2
  document\hdf5\hdf5\H5Pget_edc_check(input_plist_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:	H5Pget_edc_check

  Purpose:     Enable or disable error-detecting for a dataset reading
  process.  This error-detecting algorithm is whichever
  user chooses earlier.  This function cannot control
  writing process.

  since: 1.6.0

  </details>

  **C implementation:** [H5Pdxpl.c:1288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-1288)

  Source: [H5Pdxpl.c:1275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-1275) · [H5Ppublic.h:7949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-7949) · [LMX adapter: document.lm2:43590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43590)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_56adafcf48f1dc97).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_hyper_vector_size`](../../docs/core_catalog/bindings/document.lm2#L55324)

  H5Pget_hyper_vector_size() retrieves the number of I/O vectors to be accumulated in memory before being issued to the lower levels of the HDF5 library for reading or writing the actual data.

  **Result:** \herr_t

  **Call shape [`H5Pget_hyper_vector_size`](../../docs/core_catalog/bindings/document.lm2#L55324):**

  ```lm2
  document\hdf5\hdf5\H5Pget_hyper_vector_size(input_fapl_id input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The number of I/O vectors set in the dataset transfer property list `fapl_id` is
  returned in `size.` Unless the default value is in use, `size` was
  previously set with a call to H5Pset_hyper_vector_size().

  since: 1.6.0

  </details>

  **C implementation:** [H5Pdxpl.c:1669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-1669)

  Source: [H5Ppublic.h:7968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-7968) · [LMX adapter: document.lm2:55314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55314) · [H5Ppublic.h:7990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-7990) · [LMX adapter: document.lm2:55314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55314)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_da7a3a271905f1d1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_io_threads`](../../docs/core_catalog/bindings/document.lm2#L55035)

  H5Pget_io_threads() gets the "I/O threads enabled" property from the dataset transfer property list `plist_id.` This property determines whether the library is allowed to use internal multithreading to accelerate I/O. The default value for io_threads_enabled is true. However, internal threading must be enabled using H5TSset_internal_threads() before the library can use threads to accelerate I/O.

  **Result:** \herr_t

  **Call shape [`H5Pget_io_threads`](../../docs/core_catalog/bindings/document.lm2#L55035):**

  ```lm2
  document\hdf5\hdf5\H5Pget_io_threads(input_plist_id input_io_threads_enabled)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This function is only present when the library is built with
  thread support, i.e. when `H5_HAVE_THREADS` is defined.  This is
  the usual case; the exceptions are builds without a threading
  package and static libraries on Windows.

  since: 2.3.0

  </details>

  **C implementation:** [H5Pdxpl.c:2672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-2672)

  Source: [H5Ppublic.h:8840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-8840) · [LMX adapter: document.lm2:55024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55024) · [H5Ppublic.h:8865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-8865) · [LMX adapter: document.lm2:55024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55024)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c0b4370b58ca3421).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_modify_write_buf`](../../docs/core_catalog/bindings/document.lm2#L55075)

  H5Pget_modify_write_buf() gets the "modify write buffer" property from the dataset transfer property list `plist_id.` This property determines whether the library is allowed to modify the contents of write buffers passed to HDF5 API routines that are passed plist_id. The default value for modify_write_buf is false.

  **Result:** \herr_t

  **Call shape [`H5Pget_modify_write_buf`](../../docs/core_catalog/bindings/document.lm2#L55075):**

  ```lm2
  document\hdf5\hdf5\H5Pget_modify_write_buf(input_plist_id input_modify_write_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.14.1

  </details>

  **C implementation:** [H5Pdxpl.c:2604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-2604)

  Source: [H5Ppublic.h:8790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-8790) · [LMX adapter: document.lm2:55064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55064) · [H5Ppublic.h:8810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-8810) · [LMX adapter: document.lm2:55064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55064)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d6fb1133debf9b2a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_no_selection_io_cause`](../../docs/core_catalog/bindings/document.lm2#L55786)

  Motivation: A user can request selection I/O to be performed via a data transfer property list (DXPL). This can be used to enable collective I/O with type conversion, or with custom VFDs that support vector or selection I/O. However, there are conditions that can cause HDF5 to forgo selection or vector I/O and perform legacy (scalar) I/O instead.

  **Result:** \herr_t

  **Call shape [`H5Pget_no_selection_io_cause`](../../docs/core_catalog/bindings/document.lm2#L55786):**

  ```lm2
  document\hdf5\hdf5\H5Pget_no_selection_io_cause(input_plist_id input_no_selection_io_cause)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Pget_no_selection_io_cause() can be used to determine whether
  selection or vector I/O was applied for the last preceding I/O call.
  If selection or vector I/O was not used, this function retrieves the
  cause(s) that prevent selection or vector I/O to be performed on
  that I/O call.  The properties retrieved by this function are set
  before I/O takes place and are retained even when I/O fails.

  If a selection I/O request falls back to vector I/O, that is not
  considered "breaking" selection I/O by this function, since vector
  I/O still passes all information to the file driver in a single
  callback.

  Valid values returned in `no_selection_io_cause` are listed
  as follows. If there are multiple causes, it is a bitwise OR of
  the relevant causes.

  - #H5D_SEL_IO_DISABLE_BY_API
  Selection I/O was not performed because the feature was disabled by the API
  - #H5D_SEL_IO_NOT_CONTIGUOUS_OR_CHUNKED_DATASET
  Selection I/O was not performed because the dataset was neither contiguous nor chunked
  - #H5D_SEL_IO_CONTIGUOUS_SIEVE_BUFFER
  Selection I/O was not performed because of sieve buffer for contiguous dataset
  - #H5D_SEL_IO_NO_VECTOR_OR_SELECTION_IO_CB
  Selection I/O was not performed because the VFD does not have vector or selection I/O callback
  - #H5D_SEL_IO_PAGE_BUFFER
  Selection I/O was not performed because of page buffer
  - #H5D_SEL_IO_DATASET_FILTER
  Selection I/O was not performed because of dataset filters
  - #H5D_SEL_IO_CHUNK_CACHE
  Selection I/O was not performed because of chunk cache
  - #H5D_SEL_IO_TCONV_BUF_TOO_SMALL
  Selection I/O was not performed because the type conversion buffer is too small
  - #H5D_SEL_IO_BKG_BUF_TOO_SMALL
  Selection I/O was not performed because the type conversion background buffer is too small
  - #H5D_SEL_IO_DEFAULT_OFF
  Selection I/O was not performed because the selection I/O mode is DEFAULT and the library chose it
  to be off for this case

  since: 1.14.1

  </details>

  **C implementation:** [H5Pdxpl.c:2442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-2442)

  Source: [H5Ppublic.h:8644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-8644) · [LMX adapter: document.lm2:55773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55773) · [H5Ppublic.h:8704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-8704) · [LMX adapter: document.lm2:55773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55773)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d6b151632f7ce192).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_preserve`](../../docs/core_catalog/bindings/document.lm2#L43710)

  H5Pget_preserve() checks the status of the dataset transfer property list.

  **Result:** Returns 1 or 0 if successful; otherwise returns a negative value.

  Success:	true or false

  Failure:	Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Pget_preserve`](../../docs/core_catalog/bindings/document.lm2#L43710):**

  ```lm2
  document\hdf5\hdf5\H5Pget_preserve(input_plist_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  1.6.0 The flag parameter was changed from INTEGER to LOGICAL to
  better match the C API. (Fortran 90)
  1.8.2 Deprecated.

  -------------------------------------------------------------------------
  Function:	H5Pget_preserve

  Purpose:	The inverse of H5Pset_preserve()

  since: 1.0.0

  </details>

  **C implementation:** [H5Pdxpl.c:1216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-1216)

  Source: [H5Pdxpl.c:1204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-1204) · [H5Ppublic.h:7991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-7991) · [LMX adapter: document.lm2:43686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43686)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_aef44ab37d6c0e60).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_selection_io`](../../docs/core_catalog/bindings/document.lm2#L53301)

  H5Pget_selection_io() queries the selection I/O mode set in in the dataset transfer property list `plist_id.`

  **Result:** \herr_t

  **Call shape [`H5Pget_selection_io`](../../docs/core_catalog/bindings/document.lm2#L53301):**

  ```lm2
  document\hdf5\hdf5\H5Pget_selection_io(input_plist_id input_selection_io_mode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Values returned in `selection_io_mode`:
  this H5D_selection_io_mode_t_snip
  \click4more

  note: The library may not perform selection I/O as it asks for if the
  layout callback determines that it is not feasible to do so.  Please
  refer to H5Pget_no_selection_io_cause() for details.

  since: 1.14.1

  </details>

  **C implementation:** [H5Pdxpl.c:2412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-2412)

  Source: [H5Ppublic.h:8617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-8617) · [LMX adapter: document.lm2:53292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53292) · [H5Ppublic.h:8642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-8642) · [LMX adapter: document.lm2:53292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53292)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9562cfdc570161f3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_type_conv_cb`](../../docs/core_catalog/bindings/document.lm2#L53902)

  H5Pget_type_conv_cb() gets the user-defined datatype conversion callback function `op` in the dataset transfer property list dxpl_id.

  **Result:** \herr_t

  **Call shape [`H5Pget_type_conv_cb`](../../docs/core_catalog/bindings/document.lm2#L53902):**

  ```lm2
  document\hdf5\hdf5\H5Pget_type_conv_cb(input_dxpl_id input_op input_operate_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The parameter `operate_data` is a pointer to user-defined input
  data for the callback function.

  The callback function `op` defines the actions an application is
  to take when there is an exception during datatype conversion.

  Please refer to the function H5Pset_type_conv_cb() for more details.

  since: 1.8.0

  </details>

  **C implementation:** [H5Pdxpl.c:1389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-1389)

  Source: [H5Ppublic.h:8016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-8016) · [LMX adapter: document.lm2:53890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53890) · [H5Ppublic.h:8043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-8043) · [LMX adapter: document.lm2:53890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53890)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b5bc4c8f1acfa77b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_vlen_mem_manager`](../../docs/core_catalog/bindings/document.lm2#L53797)

  H5Pget_vlen_mem_manager() is the companion function to H5Pset_vlen_mem_manager(), returning the parameters set by that function.

  **Result:** \herr_t

  **Call shape [`H5Pget_vlen_mem_manager`](../../docs/core_catalog/bindings/document.lm2#L53797):**

  ```lm2
  document\hdf5\hdf5\H5Pget_vlen_mem_manager(input_plist_id input_alloc_func input_alloc_info input_free_func input_free_info)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.0.0

  </details>

  **C implementation:** [H5Pdxpl.c:1588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-1588)

  Source: [H5Ppublic.h:8044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-8044) · [LMX adapter: document.lm2:53779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53779) · [H5Ppublic.h:8068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-8068) · [LMX adapter: document.lm2:53779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53779)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f4dd76efb5a2cfdc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_append_flush`](../../docs/core_catalog/bindings/document.lm2#L57035)

  H5Pset_append_flush() sets the following two actions to perform for a dataset associated with the dataset access property list `dapl_id`:

  **Result:** \herr_t

  **Call shape [`H5Pset_append_flush`](../../docs/core_catalog/bindings/document.lm2#L57035):**

  ```lm2
  document\hdf5\hdf5\H5Pset_append_flush(input_dapl_id input_ndims input_boundary input_func input_udata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Call the callback function `func` set in the property
  list
  Flush the dataset associated with the dataset access
  property list

  When a user is appending data to a dataset via H5DOappend()
  and the dataset's newly extended dimension size hits a
  specified boundary, the library will perform the first action
  listed above. Upon return from the callback function, the
  library will then perform the second action listed above and
  return to the user. If no boundary is hit or set, the two
  actions above are not invoked.

  The specified boundary is indicated by the parameter
  boundary. It is a 1-dimensional array with `ndims`
  elements, which should be the same as the rank of the
  dataset's dataspace. While appending to a dataset along a
  particular dimension index via H5Dappend(), the library
  determines a boundary is reached when the resulting dimension
  size is divisible by `boundary`[index]. A zero value for
  boundary[index] indicates no boundary is set for that
  dimension index.

  The setting of this property will apply only for a chunked
  dataset with an extendible dataspace. A dataspace is extendible
  when it is defined with either one of the following:

  A dataspace with fixed current and maximum dimension sizes
  A dataspace with at least one unlimited dimension for its
  maximum dimension size

  When creating or opening a chunked dataset, the library will
  check whether the boundary as specified in the access property
  list is set up properly. The library will fail the dataset
  create or open if the following conditions are true:

  `ndims`, the number of elements for boundary, is not the
  same as the rank of the dataset's dataspace.
  A non-zero boundary value is specified for a non-extendible
  dimension.

  The callback function `func` must conform to the following
  prototype:
  H5Dpublic.h H5D_append_cb_t_snip

  The parameters of the callback function, per the above
  prototype, are defined as follows:

  `dataset_id` is the dataset identifier.
  `cur_dims` is the dataset's current dimension sizes when
  a boundary is hit.
  `user_data` is the user-defined input data.

  since: 1.10.0

  </details>

  **C implementation:** [H5Pdapl.c:1291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=en#line-1291)

  Source: [H5Ppublic.h:7496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-7496) · [LMX adapter: document.lm2:57019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57019) · [H5Ppublic.h:7570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-7570) · [LMX adapter: document.lm2:57019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57019)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ec50b40c654f475b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_data_transform`](../../docs/core_catalog/bindings/document.lm2#L48331)

  H5Pset_data_transform() sets the data transform to be used for reading and writing data. This function operates on the dataset transfer property list `plist_id.`

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_data_transform`](../../docs/core_catalog/bindings/document.lm2#L48331):**

  ```lm2
  document\hdf5\hdf5\H5Pset_data_transform(input_plist_id input_expression)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The `expression` parameter is a string containing an algebraic
  expression, such as \TText{(5/9.0)*(x-32)} or \TText{x*(x-5)}. When a
  dataset is read or written with this property list, the transform
  expression is applied with the `x` being replaced by the values in
  the dataset. When reading data, the values in the file are not
  changed and the transformed data is returned to the user.

  Data transforms can only be applied to integer or
  floating-point datasets. Order of operations is obeyed and
  the only supported operations are +, -, *, and /. Parentheses
  can be nested arbitrarily and can be used to change precedence.
  When writing data back to the dataset, the transformed data is
  written to the file and there is no way to recover the original
  values to which the transform was applied.

  -------------------------------------------------------------------------
  Function:	H5Pset_data_transform

  Purpose:	Sets data transform expression.

  since: 1.8.0

  </details>

  **C implementation:** [H5Pdxpl.c:982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-982)

  Source: [H5Pdxpl.c:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-972) · [H5Ppublic.h:8147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-8147) · [LMX adapter: document.lm2:48320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48320)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3b03adc77640e8b1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_edc_check`](../../docs/core_catalog/bindings/document.lm2#L47645)

  H5Pset_edc_check() sets the dataset transfer property list `plist` to enable or disable error detection when reading data.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_edc_check`](../../docs/core_catalog/bindings/document.lm2#L47645):**

  ```lm2
  document\hdf5\hdf5\H5Pset_edc_check(input_plist_id input_check)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Whether error detection is enabled or disabled is specified in the
  check parameter. Valid values are #H5Z_ENABLE_EDC (default) and
  #H5Z_DISABLE_EDC.

  {Work-around:} An HDF5 library of Release 1.6.2 or earlier
  will be able to read a dataset created or written with the
  checksum filter by an HDF5 library of Release 1.6.3 or later if
  the checksum filter is disabled for the read operation. This can
  be accomplished via an H5Pset_edc_check() call with the value
  #H5Z_DISABLE_EDC in the second parameter. This has the obvious
  drawback that the application will be unable to verify the
  checksum, but the data does remain accessible.

  1.6.3 Error in checksum calculation on little-endian systems
  corrected in this release.

  -------------------------------------------------------------------------
  Function:	H5Pset_edc_check

  Purpose:     Enable or disable error-detecting for a dataset reading
  process.  This error-detecting algorithm is whichever
  user chooses earlier.  This function cannot control
  writing process.

  note: The initial error detection implementation, Fletcher32 checksum,
  supports error detection for chunked datasets only.

  attention: The Fletcher32 EDC checksum filter, set with H5Pset_fletcher32(),
  was added in HDF5 Release 1.6.0. In the original implementation,
  however, the checksum value was calculated incorrectly on
  little-endian systems. The error was fixed in HDF5 Release 1.6.3.\n
  As a result of this fix, an HDF5 library of Release 1.6.0 through
  Release 1.6.2 cannot read a dataset created or written with
  Release 1.6.3 or later if the dataset was created with the
  checksum filter and the filter is enabled in the reading
  library. (Libraries of Release 1.6.3 and later understand the
  earlier error and compensate appropriately.)\n
  since: 1.6.0

  </details>

  **C implementation:** [H5Pdxpl.c:1252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-1252)

  Source: [H5Pdxpl.c:1239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-1239) · [H5Ppublic.h:8181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-8181) · [LMX adapter: document.lm2:47634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47634)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b00e2c73e3459964).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_hyper_vector_size`](../../docs/core_catalog/bindings/document.lm2#L56116)

  H5Pset_hyper_vector_size() sets the number of I/O vectors to be accumulated in memory before being issued to the lower levels of the HDF5 library for reading or writing the actual data.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_hyper_vector_size`](../../docs/core_catalog/bindings/document.lm2#L56116):**

  ```lm2
  document\hdf5\hdf5\H5Pset_hyper_vector_size(input_plist_id input_size)
  ```

  <a id="worked-capi_cef8a020540d0c95"></a>
  **LMX example · `H5Pset_hyper_vector_size`**

  Check the HDF5 status after `H5Pset_hyper_vector_size`.

  ```lm2
  document\hdf5\hdf5\herr_t: status := document\hdf5\hdf5\H5Pset_hyper_vector_size(plist_id size)
  int: failed := status < 0
  ```

  Negative values indicate an error. Zero and positive values pass this check.

  <details>
  <summary>Details from the library documentation</summary>

  The I/O vectors are hyperslab offset and length pairs and are
  generated during hyperslab I/O.

  The number of I/O vectors is passed in `size` to be set in the
  dataset transfer property list `plist_id.` `size` must be
  greater than 1 (one).

  H5Pset_hyper_vector_size() is an I/O optimization function;
  increasing vector_size should provide better performance, but the
  library will use more memory during hyperslab I/O. The default value
  of `size` is 1024.

  -------------------------------------------------------------------------
  Function:	H5Pset_hyper_vector_size

  Purpose:	Given a dataset transfer property list, set the number of
  "I/O vectors" (offset and length pairs) which are to be
  accumulated in memory before being issued to the lower levels
  of the library for reading or writing the actual data.
  Increasing the number should give better performance, but use
  more memory during hyperslab I/O.  The vector size must be
  greater than 1.

  The default is to use 1024 vectors for I/O during hyperslab
  reading/writing.

  since: 1.6.0

  </details>

  **C implementation:** [H5Pdxpl.c:1636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-1636)

  Source: [H5Pdxpl.c:1617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-1617) · [H5Ppublic.h:8259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-8259) · [LMX adapter: document.lm2:56104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56104)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_cef8a020540d0c95).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_io_threads`](../../docs/core_catalog/bindings/document.lm2#L52948)

  H5Pset_io_threads() sets whether the library is allowed to use internal multithreading to accelerate I/O. By default this is set to true. However, internal threading must be enabled using H5TSset_internal_threads() before the library can use threads to accelerate I/O. H5Pset_io_threads() can be used to disable this acceleration for a specific operation even if internal threading is enabled globally.

  **Result:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_io_threads`](../../docs/core_catalog/bindings/document.lm2#L52948):**

  ```lm2
  document\hdf5\hdf5\H5Pset_io_threads(input_plist_id input_io_threads_enabled)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Pset_io_threads

  Purpose:     Sets whether the library can use the global thread pool to
  accelerate I/O using concurrent execution.

  note: This function is only present when the library is built with
  thread support, i.e. when `H5_HAVE_THREADS` is defined.  This is
  the usual case; the exceptions are builds without a threading
  package and static libraries on Windows.

  since: 2.3.0

  </details>

  **C implementation:** [H5Pdxpl.c:2637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-2637)

  Source: [H5Pdxpl.c:2625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-2625) · [H5Ppublic.h:8813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-8813) · [LMX adapter: document.lm2:52935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52935)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_64e71f9f59f500e4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_modify_write_buf`](../../docs/core_catalog/bindings/document.lm2#L52991)

  H5Pset_modify_write_buf() sets whether the library is allowed to modify the contents of write buffers passed to HDF5 API routines that are passed the dataset transfer property list `plist_id.` The default value for modify_write_buf is false.

  **Result:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_modify_write_buf`](../../docs/core_catalog/bindings/document.lm2#L52991):**

  ```lm2
  document\hdf5\hdf5\H5Pset_modify_write_buf(input_plist_id input_modify_write_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function can be used to allow the library to perform in-place
  type conversion on write operations to save memory space.  After making an
  API call with this parameter set to true, the contents of the write buffer
  are undefined.

  -------------------------------------------------------------------------
  Function:    H5Pset_modify_write_buf

  Purpose:     Allows the library to modify the contents of the write
  buffer

  note: When modify_write_buf is set to true the library may violate the
  const qualifier on the API parameter for the write buffer.

  since: 1.14.1

  </details>

  **C implementation:** [H5Pdxpl.c:2571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-2571)

  Source: [H5Pdxpl.c:2559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-2559) · [H5Ppublic.h:8761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-8761) · [LMX adapter: document.lm2:52979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52979)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_64a0928f498b7909).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_preserve`](../../docs/core_catalog/bindings/document.lm2#L53005)

  H5Pset_preserve() sets the dataset transfer property list status to 1 or `0.`

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_preserve`](../../docs/core_catalog/bindings/document.lm2#L53005):**

  ```lm2
  document\hdf5\hdf5\H5Pset_preserve(input_plist_id input_status)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  When reading or writing compound datatypes and the destination is
  partially initialized and the read/write is intended to initialize
  the other members, one must set this property to `1.` Otherwise the
  I/O pipeline treats the destination datapoints as completely
  uninitialized.

  1.8.2 Deprecated.

  -------------------------------------------------------------------------
  Function:	H5Pset_preserve

  Purpose:	When reading or writing compound data types and the
  destination is partially initialized and the read/write is
  intended to initialize the other members, one must set this
  property to true.  Otherwise the I/O pipeline treats the
  destination datapoints as completely uninitialized.

  deprecated: This function is deprecated as it no longer has any effect;
  compound datatype field preservation is now core functionality in
  the HDF5 library.

  since: 1.0.0

  </details>

  **C implementation:** [H5Pdxpl.c:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-1183)

  Source: [H5Pdxpl.c:1169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-1169) · [H5Ppublic.h:8292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-8292) · [LMX adapter: document.lm2:52995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52995)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3e9a48fb1c37fc6b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_selection_io`](../../docs/core_catalog/bindings/document.lm2#L46761)

  H5Pset_selection_io() sets the selection I/O mode selection_io_mode in the dataset transfer property list `plist_id.`

  **Result:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_selection_io`](../../docs/core_catalog/bindings/document.lm2#L46761):**

  ```lm2
  document\hdf5\hdf5\H5Pset_selection_io(input_plist_id input_selection_io_mode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This can be used to enable collective I/O with type conversion, or
  with custom VFDs that support vector or selection I/O.

  Values that can be set in `selection_io_mode`:
  this H5D_selection_io_mode_t_snip
  \click4more

  -------------------------------------------------------------------------
  Function:    H5Pset_selection_io

  Purpose:     To set the selection I/O mode in the dataset
  transfer property list.

  Note:        The library may not perform selection I/O as it asks for if
  the layout callback determines that it is not feasible to do so.

  note: The library may not perform selection I/O as it asks for if the
  layout callback determines that it is not feasible to do so.  Please
  refer to H5Pget_no_selection_io_cause() for details.

  When used with type conversion, selection I/O requires the type
  conversion buffer (and the background buffer if applicable) be large
  enough to hold the entirety of the data involved in the I/O.  For
  read operations, the library will use the application's read buffer
  as the type conversion buffer if the memory type is not smaller than
  the file type, eliminating the need for a separate type conversion
  buffer (a background buffer may still be required).  For write
  operations, the library will similarly use the write buffer as a
  type conversion buffer, but only if H5Pset_modify_write_buf() is
  used to allow the library to modify the contents of the write
  buffer.

  since: 1.14.1

  </details>

  **C implementation:** [H5Pdxpl.c:2375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-2375)

  Source: [H5Pdxpl.c:2360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-2360) · [H5Ppublic.h:8574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-8574) · [LMX adapter: document.lm2:46750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46750)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f4e0ee7270c47c0d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_type_conv_cb`](../../docs/core_catalog/bindings/document.lm2#L47471)

  H5Pset_type_conv_cb() sets the user-defined datatype conversion callback function `op` in the dataset transfer property list \p dxpl_id

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_type_conv_cb`](../../docs/core_catalog/bindings/document.lm2#L47471):**

  ```lm2
  document\hdf5\hdf5\H5Pset_type_conv_cb(input_dxpl_id input_op input_operate_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The parameter operate_data is a pointer to user-defined input data
  for the callback function and will be passed through to the callback
  function.

  The callback function `op` defines the actions an application is to
  take when there is an exception during datatype conversion. The
  function prototype is as follows:
  H5Tpublic.h H5T_conv_except_func_t_snip

  \callback_note

  -------------------------------------------------------------------------
  Function:	H5Pset_type_conv_cb

  Purpose:     Sets user's callback function for dataset transfer property
  list.  This callback function defines what user wants to do
  if there's exception during datatype conversion.

  since: 1.8.0

  </details>

  **C implementation:** [H5Pdxpl.c:1354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-1354)

  Source: [H5Pdxpl.c:1342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-1342) · [H5Ppublic.h:8321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-8321) · [LMX adapter: document.lm2:47458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47458)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4c3ca7201f92b1ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_vlen_mem_manager`](../../docs/core_catalog/bindings/document.lm2#L47189)

  H5Pset_vlen_mem_manager() sets the memory manager for variable-length datatype allocation in H5Dread() and free in H5Dvlen_reclaim().

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_vlen_mem_manager`](../../docs/core_catalog/bindings/document.lm2#L47189):**

  ```lm2
  document\hdf5\hdf5\H5Pset_vlen_mem_manager(input_plist_id input_alloc_func input_alloc_info input_free_func input_free_info)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The `alloc_func` and `free_func` parameters identify the memory
  management routines to be used. If the user has defined custom
  memory management routines, `alloc_func` and/or free_func should be
  set to make those routine calls (i.e., the name of the routine is
  used as the value of the parameter); if the user prefers to use the
  system's `malloc` and/or `free`, the `alloc_func` and \p
  free_func parameters, respectively, should be set to `NULL`

  The prototypes for these user-defined functions are as follows:
  H5MMpublic.h H5MM_allocate_t_snip

  H5MMpublic.h H5MM_free_t_snip

  The `alloc_info` and `free_info` parameters can be used to pass
  along any required information to the user's memory management
  routines.

  In summary, if the user has defined custom memory management
  routines, the name(s) of the routines are passed in the \p
  alloc_func and `free_func` parameters and the custom routines'
  parameters are passed in the `alloc_info` and `free_info`
  parameters. If the user wishes to use the system `malloc` and \c
  free functions, the `alloc_func` and/or `free_func` parameters are
  set to `NULL` and the `alloc_info` and `free_info` parameters are
  ignored.

  -------------------------------------------------------------------------
  Function:	H5Pset_vlen_mem_manager

  Purpose:	Sets the memory allocate/free pair for VL datatypes.  The
  allocation routine is called when data is read into a new
  array and the free routine is called when H5Treclaim is
  called.  The alloc_info and free_info are user parameters
  which are passed to the allocation and freeing functions
  respectively.  To reset the allocate/free functions to the
  default setting of using the system's malloc/free functions,
  call this routine with alloc_func and free_func set to NULL.

  since: 1.0.0

  </details>

  **C implementation:** [H5Pdxpl.c:1558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-1558)

  Source: [H5Pdxpl.c:1541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-1541) · [H5Ppublic.h:8351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-8351) · [LMX adapter: document.lm2:47170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47170)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_04499cd5f28d9be4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Connector and type-lookup settings

| Arguments | Meaning and use |
| --- | --- |
| `path` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `plist_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `op_data`, `func` | An iteration/conversion callback and its user state. The callback receives current-object information according to its contract. |
| `vol_id`, `vol_info`, `new_vol_id`, `new_vol_info`, `cap_flags`, `path` | A VOL connector and its settings; path supplies a named-datatype search path, and cap_flags receives available capabilities. |

- [`document\hdf5\H5Padd_merge_committed_dtype_path`](../../docs/core_catalog/bindings/document.lm2#L48377)

  H5Padd_merge_committed_dtype_path() adds a path, `path`, which points to a committed datatype, to the current list of suggested paths stored in the object copy property list plist_id. The search as described in the next paragraph is effective only if the #H5O_COPY_MERGE_COMMITTED_DTYPE_FLAG is enabled in the object copy property list via H5Pset_copy_object().

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Padd_merge_committed_dtype_path`](../../docs/core_catalog/bindings/document.lm2#L48377):**

  ```lm2
  document\hdf5\hdf5\H5Padd_merge_committed_dtype_path(input_plist_id input_path)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  When copying a committed datatype, a dataset with a committed
  datatype, or an object with an attribute of a committed
  datatype, the default behavior of H5Ocopy() is to search for
  a matching committed datatype:
  <ol>
  <li> First search the list of suggested paths in the object
  copy property list.</li>
  <li> Then, if no match has been found, search all the committed
  datatypes in the destination file.
  </ol>
  The default Step 2 in this search process can be changed by
  setting a callback function (see H5Pset_mcdt_search_cb()).

  Two datatypes are determined equal if their descriptions are
  identical, in a manner similar to H5Tequal(). If either
  committed datatype has one or more attributes, then all
  attributes must be present in both committed datatypes and they
  must be identical. Two attributes are considered identical if
  their datatype description, dataspace, and raw data values are
  the same. However, if an attribute uses a committed datatype,
  that committed datatype's attributes will not be compared.

  If a match is found, H5Ocopy() will perform the following in
  the destination file:
  For a committed datatype, the library will create a hard
  link to the found datatype.
  For a dataset that uses a committed datatype, the library
  will modify the copied dataset to use the found committed
  datatype as its datatype.
  For an object with an attribute of a committed datatype,
  the library will modify the copied object's attribute to
  use the found committed datatype as its datatype.

  If no match is found, H5Ocopy() will perform the following in
  the destination file:
  For a committed datatype, the library will copy it as it
  would any other object, creating a named committed
  datatype at the destination. That is, the library will
  create a committed datatype that is accessible in the
  file by a unique path.
  For a dataset that uses a committed datatype, the
  library will copy the datatype as an anonymous
  committed datatype and use that as the dataset's
  datatype.
  For an object with an attribute of a committed datatype,
  the library will copy the datatype as an anonymous
  committed datatype and use that as the attribute's
  datatype.

  Motivation: H5Padd_merge_committed_dtype_path() provides a
  means to override the default behavior of H5Ocopy() when
  #H5O_COPY_MERGE_COMMITTED_DTYPE_FLAG is set in an object
  copy property list.
  H5Padd_merge_committed_dtype_path() is the mechanism for
  suggesting search paths where H5Ocopy() will look for a
  matching committed datatype. This can be substantially
  faster than the default approach of searching the entire
  destination file for a match.

  Example `Usage`: This example adds two paths to the object
  copy property list. H5Ocopy() will search the two suggested
  paths for a match before searching all the committed datatypes
  in the destination file.

  int main(void) {
  hid_t ocpypl_id = H5Pcreate(H5P_OBJECT_COPY);

  H5Pset_copy_object(ocpypl_id, H5O_COPY_MERGE_COMMITTED_DTYPE_FLAG);
  H5Padd_merge_committed_dtype_path(ocpypl_id, "/group/committed_dtypeA");
  H5Padd_merge_committed_dtype_path(ocpypl_id, "/group2/committed_dset");
  H5Ocopy(...ocpypl_id...);
  ...
  ...
  }

  H5Ocopy()
  #H5O_mcdt_search_cb_t
  H5Padd_merge_committed_dtype_path()
  H5Pfree_merge_committed_dtype_paths()
  H5Pget_mcdt_search_cb()
  H5Pset_copy_object()
  H5Pset_mcdt_search_cb()
  `copying_committed`

  -------------------------------------------------------------------------
  Function:    H5Padd_merge_committed_dtype_path

  Purpose:     Adds path to the list of paths to search first in the
  target file when merging committed datatypes during H5Ocopy
  (i.e. when using the H5O_COPY_MERGE_COMMITTED_DTYPE_FLAG flag
  as set by H5Pset_copy_object).  If the source named
  datatype is not found in the list of paths created by this
  function, the entire file will be searched.

  Usage:       H5Padd_merge_committed_dtype_path(plist_id, path)
  hid_t plist_id;                 IN: Property list to copy object
  const char *path;               IN: Path to add to list

  note: H5Padd_merge_committed_dtype_path() will fail if the object
  copy property list is invalid.
  It will also fail if there is insufficient memory when
  duplicating `path.`

  see:
  since: 1.8.9

  </details>

  **C implementation:** [H5Pocpypl.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpypl.c&lang=en#line-680)

  Source: [H5Pocpypl.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpypl.c&lang=en#line-661) · [H5Ppublic.h:9710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-9710) · [LMX adapter: document.lm2:48364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48364)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_90e7be70fc7a9cf3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pfree_merge_committed_dtype_paths`](../../docs/core_catalog/bindings/document.lm2#L43645)

  H5Pfree_merge_committed_dtype_paths() clears the suggested paths stored in the object copy property list `plist_id.` These are the suggested paths previously set with H5Padd_merge_committed_dtype_path().

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pfree_merge_committed_dtype_paths`](../../docs/core_catalog/bindings/document.lm2#L43645):**

  ```lm2
  document\hdf5\hdf5\H5Pfree_merge_committed_dtype_paths(input_plist_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Example `Usage`: This example adds a suggested path to the
  object copy property list, does the copy, clears the list, and
  then adds a new suggested path to the list for another copy.

  int main(void) {
  hid_t ocpypl_id = H5Pcreate(H5P_OBJECT_COPY);

  H5Pset_copy_object(ocpypl_id, H5O_COPY_MERGE_COMMITTED_DTYPE_FLAG);
  H5Padd_merge_committed_dtype_path(ocpypl_id, "/group/committed_dtypeA");
  H5Ocopy(...ocpypl_id...);
  ...
  ...
  H5Pfree_merge_committed_dtype_paths(ocpypl_id);
  H5Padd_merge_committed_dtype_path(ocpypl_id, "/group2/committed_dtypeB");
  H5Ocopy(...ocpypl_id...);
  ...
  ...
  }

  H5Ocopy()
  #H5O_mcdt_search_cb_t
  H5Padd_merge_committed_dtype_path()
  H5Pfree_merge_committed_dtype_paths()
  H5Pget_mcdt_search_cb()
  H5Pset_copy_object()
  H5Pset_mcdt_search_cb()

  -------------------------------------------------------------------------
  Function:    H5Pfree_merge_committed_dtype_paths

  Purpose:     Frees and clears the list of paths created by
  H5Padd_merge_committed_dtype_path.  A new list may then be
  created by calling H5Padd_merge_committed_dtype_path again.

  Usage:       H5Pfree_merge_committed_dtype_paths(plist_id)
  hid_t plist_id;                 IN: Property list to copy object

  note: H5Pfree_merge_committed_dtype_paths() will fail if the
  object copy property list is invalid.

  see:
  since: 1.8.9

  </details>

  **C implementation:** [H5Pocpypl.c:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpypl.c&lang=en#line-739)

  Source: [H5Pocpypl.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpypl.c&lang=en#line-724) · [H5Ppublic.h:9825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-9825) · [LMX adapter: document.lm2:43620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43620)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_258ab2f880f6f733).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_mcdt_search_cb`](../../docs/core_catalog/bindings/document.lm2#L53867)

  H5Pget_mcdt_search_cb() retrieves the user-defined callback function and the user data that are set via H5Pset_mcdt_search_cb() in the object copy property list plist_id.

  **Result:** \herr_t

  **Call shape [`H5Pget_mcdt_search_cb`](../../docs/core_catalog/bindings/document.lm2#L53867):**

  ```lm2
  document\hdf5\hdf5\H5Pget_mcdt_search_cb(input_plist_id input_func input_op_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The callback function will be returned in the parameter `func`
  and the user data will be returned in the parameter `op_data.`

  H5Ocopy()
  #H5O_mcdt_search_cb_t
  H5Padd_merge_committed_dtype_path()
  H5Pfree_merge_committed_dtype_paths()
  H5Pget_mcdt_search_cb()
  H5Pset_copy_object()
  H5Pset_mcdt_search_cb()
  `copying_committed`

  note: H5Pget_mcdt_search_cb() will fail if the object copy property
  list is invalid.

  see:
  since: 1.8.9

  </details>

  **C implementation:** [H5Pocpypl.c:829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpypl.c&lang=en#line-829)

  Source: [H5Ppublic.h:9901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-9901) · [LMX adapter: document.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53855) · [H5Ppublic.h:9938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-9938) · [LMX adapter: document.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53855)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_564b0df34feea6b3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_vol_cap_flags`](../../docs/core_catalog/bindings/document.lm2#L55847)

  H5Pget_vol_cap_flags() queries the current VOL connector information for a FAPL to retrieve the capability flags for the VOL connector stack, as will be used by a file open or create operation that uses this FAPL.

  **Result:** \herr_t

  Success:        Non-negative
  Failure:        Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Pget_vol_cap_flags`](../../docs/core_catalog/bindings/document.lm2#L55847):**

  ```lm2
  document\hdf5\hdf5\H5Pget_vol_cap_flags(input_plist_id input_cap_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Pget_vol_cap_flags

  Purpose:     Queries the current VOL connector information for a FAPL to
  retrieve the capability flags for the VOL connector stack, as will
  be used by a file open or create operation that uses this FAPL.

  Current capability flags are:
  H5VL_CAP_FLAG_THREADSAFE   - Connector is threadsafe
  H5VL_CAP_FLAG_ASYNC        - Connector performs operations asynchronously
  H5VL_CAP_FLAG_NATIVE_FILES - Connector produces native file format

  Note:        This routine supports the use of the HDF5_VOL_CONNECTOR environment
  environment variable to override the VOL connector set programmatically
  for the FAPL (with H5Pset_vol).

  Note:        The H5VL_CAP_FLAG_ASYNC flag can be checked to see if asynchronous
  operations are supported by the VOL connector stack.

  note: This routine supports the use of the HDF5_VOL_CONNECTOR environment
  variable to override the VOL connector set programmatically for the
  FAPL (with H5Pset_vol).

  note: The H5VL_CAP_FLAG_ASYNC flag can be checked to see if asynchronous
  operations are supported by the VOL connector stack.

  since: 1.14.0

  </details>

  **C implementation:** [H5Pfapl.c:6204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-6204)

  Source: [H5Pfapl.c:6179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-6179) · [H5Ppublic.h:5491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-5491) · [LMX adapter: document.lm2:55836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55836)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d85fd4d326c85785).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_vol_id`](../../docs/core_catalog/bindings/document.lm2#L54611)

  H5Pget_vol_id() returns the VOL connector identifier `vol_id` for the file access property list `plist_id.` This identifier should be closed with H5VLclose().

  **Result:** \herr_t

  **Call shape [`H5Pget_vol_id`](../../docs/core_catalog/bindings/document.lm2#L54611):**

  ```lm2
  document\hdf5\hdf5\H5Pget_vol_id(input_plist_id input_vol_id)
  ```

  <a id="worked-capi_ca5e3244b7a679da"></a>
  **LMX example · `H5Pget_vol_id`**

  Check the HDF5 status after `H5Pget_vol_id`.

  ```lm2
  document\hdf5\hdf5\herr_t: status := document\hdf5\hdf5\H5Pget_vol_id(plist_id vol_id)
  int: failed := status < 0
  ```

  Negative values indicate an error. Zero and positive values pass this check.

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.12.0

  </details>

  **C implementation:** [H5Pfapl.c:6097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-6097)

  Source: [H5Ppublic.h:4165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-4165) · [LMX adapter: document.lm2:54601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54601) · [H5Ppublic.h:4182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-4182) · [LMX adapter: document.lm2:54601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54601)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ca5e3244b7a679da).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_vol_info`](../../docs/core_catalog/bindings/document.lm2#L55193)

  H5Pget_vol_info() returns a copy of the VOL information `vol_info` for a connector specified by the file access property list plist_id.

  **Result:** \herr_t

  **Call shape [`H5Pget_vol_info`](../../docs/core_catalog/bindings/document.lm2#L55193):**

  ```lm2
  document\hdf5\hdf5\H5Pget_vol_info(input_plist_id input_vol_info)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.12.0

  </details>

  **C implementation:** [H5Pfapl.c:6142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-6142)

  Source: [H5Ppublic.h:4183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-4183) · [LMX adapter: document.lm2:55183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55183) · [H5Ppublic.h:4200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-4200) · [LMX adapter: document.lm2:55183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55183)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ef04b151d356ba27).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_mcdt_search_cb`](../../docs/core_catalog/bindings/document.lm2#L47208)

  H5Pset_mcdt_search_cb() allows an application to set a callback function, `func`, that will be invoked before searching the destination file for a matching committed datatype. The default, global search process is described in H5Padd_merge_committed_dtype_path().

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_mcdt_search_cb`](../../docs/core_catalog/bindings/document.lm2#L47208):**

  ```lm2
  document\hdf5\hdf5\H5Pset_mcdt_search_cb(input_plist_id input_func input_op_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The callback function must conform to the #H5O_mcdt_search_cb_t
  prototype and will return an instruction for one of the
  following actions:

  Continue the search for a matching committed datatype in
  the destination file.
  Discontinue the search for a matching committed datatype.
  H5Ocopy() will then apply the default behavior of creating
  an anonymous committed datatype.
  Abort the copy operation and exit H5Ocopy().

  Motivation: H5Pset_mcdt_search_cb() provides the means to
  define a callback function. An application can then use that
  callback to take an additional action before the default search
  of all committed datatypes in the destination file or to take an
  action that replaces the default search. This mechanism is
  intended to improve performance when the global search might
  take a long time.

  Example `Usage`: This example defines a callback function in
  the object copy property list.

  static H5O_mcdt_search_ret_t
  mcdt_search_cb(void *_udata)
  {
  H5O_mcdt_search_ret_t action = *((H5O_mcdt_search_ret_t *)_udata);

  return(action);
  }

  int main(void) {
  hid_t ocpypl_id = H5Pcreate(H5P_OBJECT_COPY);

  H5Pset_copy_object(ocpypl_id, H5O_COPY_MERGE_COMMITTED_DTYPE_FLAG);
  H5Padd_merge_committed_dtype_path(ocpypl_id, "/group/committed_dtypeA");

  action = H5O_MCDT_SEARCH_STOP;
  H5Pset_mcdt_search_cb(ocpypl_id, mcdt_search_cb, &action);
  H5Ocopy(...ocpypl_id...);
  ...
  ...
  }

  H5Ocopy()
  #H5O_mcdt_search_cb_t
  H5Padd_merge_committed_dtype_path()
  H5Pfree_merge_committed_dtype_paths()
  H5Pget_mcdt_search_cb()
  H5Pset_copy_object()
  H5Pset_mcdt_search_cb()
  `copying_committed`

  -------------------------------------------------------------------------
  Function:    H5Pset_mcdt_search_cb

  Purpose:     Set the callback function when a matching committed datatype is not found
  from the list of paths stored in the object copy property list.
  H5Ocopy will invoke this callback before searching all committed datatypes
  at destination.

  Usage:       H5Pset_mcdt_search_cb(plist_id, H5O_mcdt_search_cb_t func, void *op_data)
  hid_t plist_id;                 IN: Property list to copy object
  H5O_mcdt_search_cb_t func;      IN: The callback function
  void *op_data;      		IN: The user data

  note: H5Pset_mcdt_search_cb() will fail if the
  object copy property list is invalid.

  warning: If the callback function return value causes H5Ocopy() to
  abort, the destination file may be left in an inconsistent or
  corrupted state.

  see:
  since: 1.8.9

  </details>

  **C implementation:** [H5Pocpypl.c:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpypl.c&lang=en#line-784)

  Source: [H5Pocpypl.c:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpypl.c&lang=en#line-766) · [H5Ppublic.h:10032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-10032) · [LMX adapter: document.lm2:47194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47194)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ffd6160550b5b392).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_vol`](../../docs/core_catalog/bindings/document.lm2#L51839)

  H5Pset_vol() sets the VOL connector `new_vol_id` for a file access property list `plist_id` using the (optional) VOL information in new_vol_info.

  **Result:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_vol`](../../docs/core_catalog/bindings/document.lm2#L51839):**

  ```lm2
  document\hdf5\hdf5\H5Pset_vol(input_plist_id input_new_vol_id input_new_vol_info)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Pset_vol

  Purpose:     Set the file VOL connector (VOL_ID) for a file access
  property list (PLIST_ID)

  since: 1.12.0

  </details>

  **C implementation:** [H5Pfapl.c:6063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-6063)

  Source: [H5Pfapl.c:6051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-6051) · [H5Ppublic.h:5471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-5471) · [LMX adapter: document.lm2:51827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51827)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_49df97fd8599ac14).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Classes, lists and other settings

| Arguments | Meaning and use |
| --- | --- |
| `name` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `rank` | A dataspace/selection: rank/dims describes shape, and start/stride/count/block defines a hyperslab. Mem_space_id and file_space_id map selected memory and file elements. |
| `plist_id`, `fapl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `name`, `size`, `pclass_id`, `value`, `cls_id`, `copy`, `close`, `prp_del` | A property-list class, property name/size/value and lifecycle callbacks. The default value is used when creating a property. |

- [`document\hdf5\H5Pclose`](../../docs/core_catalog/bindings/document.lm2#L43629)

  -------------------------------------------------------------------------- NAME H5Pclose PURPOSE Routine to close a property list. USAGE herr_t H5Pclose(plist_id) hid_t plist_id; IN: Property list to close RETURNS Returns non-negative on success, negative on failure. DESCRIPTION Closes a property list. If a 'close' callback exists for the property list class, it is called before the property list is destroyed. If 'close' callbacks exist for any individual properties in the property list, they are called after the class 'close' callback.

  **Call shape [`H5Pclose`](../../docs/core_catalog/bindings/document.lm2#L43629):**

  ```lm2
  document\hdf5\hdf5\H5Pclose(input_plist_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  GLOBAL VARIABLES
  COMMENTS, BUGS, ASSUMPTIONS
  EXAMPLES
  REVISION LOG
  --------------------------------------------------------------------------

  </details>

  **C implementation:** [H5P.c:1457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=en#line-1457)

  Source: [H5P.c:1435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=en#line-1435) · [H5Ppublic.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-625) · [LMX adapter: document.lm2:43620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43620)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_648d2bc8c02e13c6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pclose_class`](../../docs/core_catalog/bindings/document.lm2#L43636)

  -------------------------------------------------------------------------- NAME H5Pclose_class PURPOSE Close a property list class. USAGE herr_t H5Pclose_class(cls_id) hid_t cls_id; IN: Property list class ID to class

  **Call shape [`H5Pclose_class`](../../docs/core_catalog/bindings/document.lm2#L43636):**

  ```lm2
  document\hdf5\hdf5\H5Pclose_class(input_plist_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  RETURNS
  Returns non-negative on success, negative on failure.
  DESCRIPTION
  Releases memory and de-attach a class from the property list class hierarchy.
  GLOBAL VARIABLES
  COMMENTS, BUGS, ASSUMPTIONS
  EXAMPLES
  REVISION LOG
  --------------------------------------------------------------------------

  </details>

  **C implementation:** [H5P.c:1588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=en#line-1588)

  Source: [H5P.c:1569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=en#line-1569) · [H5Ppublic.h:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-643) · [LMX adapter: document.lm2:43620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43620)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e1113bfb39ed298b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pcopy`](../../docs/core_catalog/bindings/document.lm2#L43548)

  -------------------------------------------------------------------------- NAME H5Pcopy PURPOSE Routine to copy a property list or class USAGE hid_t H5Pcopy(id) hid_t id; IN: Property list or class ID to copy RETURNS Success: valid property list ID on success (non-negative) Failure: H5I_INVALID_HID (negative) DESCRIPTION Copy a property list or class and return the ID. This routine calls the class 'copy' callback after any property 'copy' callbacks are called (assuming all property 'copy' callbacks return successfully).

  **Call shape [`H5Pcopy`](../../docs/core_catalog/bindings/document.lm2#L43548):**

  ```lm2
  document\hdf5\hdf5\H5Pcopy(input_plist_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  GLOBAL VARIABLES
  COMMENTS, BUGS, ASSUMPTIONS
  EXAMPLES
  REVISION LOG
  --------------------------------------------------------------------------

  </details>

  **C implementation:** [H5P.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=en#line-88)

  Source: [H5P.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=en#line-66) · [H5Ppublic.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-660) · [LMX adapter: document.lm2:43539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43539)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3105c0ef8aae735b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pcopy_prop`](../../docs/core_catalog/bindings/document.lm2#L51743)

  H5Pcopy_prop() copies a property from one property list or class to another.

  **Result:** \herr_t

  **Call shape [`H5Pcopy_prop`](../../docs/core_catalog/bindings/document.lm2#L51743):**

  ```lm2
  document\hdf5\hdf5\H5Pcopy_prop(input_dst_id input_src_id input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If a property is copied from one class to another, all the
  property information will be first deleted from the destination
  class and then the property information will be copied from the
  source class into the destination class.

  If a property is copied from one list to another, the property
  will be first deleted from the destination list (generating a
  call to the close callback for the property, if one exists)
  and then the property is copied from the source list to the
  destination list (generating a call to the copy callback for
  the property, if one exists).

  If the property does not exist in the class or list, this
  call is equivalent to calling H5Pregister() or H5Pinsert() (for
  a class or list, as appropriate) and the create callback will
  be called in the case of the property being copied into a list
  (if such a callback exists for the property).

  --------------------------------------------------------------------------
  NAME
  H5Pcopy_prop
  PURPOSE
  Routine to copy a property from one list or class to another
  USAGE
  herr_t H5Pcopy_prop(dst_id, src_id, name)
  hid_t dst_id;               IN: ID of destination property list or class
  hid_t src_id;               IN: ID of source property list or class
  const char *name;           IN: Name of property to copy
  RETURNS
  Success: non-negative value.
  Failure: negative value.
  DESCRIPTION
  Copies a property from one property list or class to another.

  If a property is copied from one class to another, all the property
  information will be first deleted from the destination class and then the
  property information will be copied from the source class into the
  destination class.

  If a property is copied from one list to another list that already contains the property,
  the property will be first deleted from the destination list (generating a call to the 'del'
  callback for the property, if one exists) and then the property is copied
  from the source list to the destination list (generating a call to the
  'copy' callback for the property, if one exists).

  If the property does not exist in the destination class or list, this call
  is equivalent to calling H5Pregister2 or H5Pinsert2 (for a class or list, as
  appropriate) and the 'create' callback will be called in the case of the
  property being copied into a list (if such a callback exists for the
  property).

  GLOBAL VARIABLES
  COMMENTS, BUGS, ASSUMPTIONS
  EXAMPLES
  REVISION LOG
  --------------------------------------------------------------------------

  since: 1.6.0

  </details>

  **C implementation:** [H5P.c:1355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=en#line-1355)

  Source: [H5P.c:1316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=en#line-1316) · [H5Ppublic.h:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-677) · [LMX adapter: document.lm2:51733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51733)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2d826394c0d4a9ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pcreate`](../../docs/core_catalog/bindings/document.lm2#L42730)

  1.12.0 The #H5P_VOL_INITIALIZE property list class was added 1.8.15 For each class, the class name returned by H5Pget_class_name() was added. The list of possible Fortran values was updated. 1.8.0 The following property list classes were added at this release: #H5P_DATASET_ACCESS, #H5P_GROUP_CREATE, #H5P_GROUP_ACCESS, #H5P_DATATYPE_CREATE, #H5P_DATATYPE_ACCESS, #H5P_ATTRIBUTE_CREATE

  **Call shape [`H5Pcreate`](../../docs/core_catalog/bindings/document.lm2#L42730):**

  ```lm2
  document\hdf5\hdf5\H5Pcreate(input_cls_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  --------------------------------------------------------------------------
  NAME
  H5Pcreate
  PURPOSE
  Routine to create a new property list of a property list class.
  USAGE
  hid_t H5Pcreate(cls_id)
  hid_t cls_id;       IN: Property list class create list from
  RETURNS
  Returns a valid property list ID on success, H5I_INVALID_HID  on failure.
  DESCRIPTION
  Creates a property list of a given class.  If a 'create' callback
  exists for the property list class, it is called before the
  property list is passed back to the user.  If 'create' callbacks exist for
  any individual properties in the property list, they are called before the
  class 'create' callback.

  GLOBAL VARIABLES
  COMMENTS, BUGS, ASSUMPTIONS
  EXAMPLES
  REVISION LOG
  --------------------------------------------------------------------------

  since: 1.0.0

  </details>

  **C implementation:** [H5P.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=en#line-228)

  Source: [H5P.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=en#line-205) · [H5Ppublic.h:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-713) · [LMX adapter: document.lm2:42722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42722)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c00e08f4144aae1d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pcreate_class`](../../docs/core_catalog/bindings/document.lm2#L48497)

  H5Pcreate_class() registers a new property list class with the library.

  **Result:** \hid_t{property list class}

  **Call shape [`H5Pcreate_class`](../../docs/core_catalog/bindings/document.lm2#L48497):**

  ```lm2
  document\hdf5\hdf5\H5Pcreate_class(input_parent input_name input_create input_create_data input_copy input_copy_data input_close input_close_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Pcreate_class() registers a new property list class with the library. The new property list class can inherit from an existing property list class, `parent`, or may be derived from the default “empty” class, NULL. New classes with inherited properties from existing classes may not remove those existing properties, only add or remove their own class properties. Property list classes defined and supported in the HDF5 library distribution are listed and briefly described in H5Pcreate(). The `create`, `copy`, `close` functions are called when a property list of the new class is created, copied, or closed, respectively.

  H5Pclose_class() must be used to release the property list class
  identifier returned by this function.

  --------------------------------------------------------------------------
  NAME
  H5Pcreate_class
  PURPOSE
  Create a new property list class. USAGE
  hid_t H5Pcreate_class(parent, name, cls_create, create_data,
  cls_close, close_data)
  hid_t parent;       IN: Property list class ID of parent class
  const char *name;   IN: Name of class we are creating
  H5P_cls_create_func_t cls_create;   IN: The callback function to call
  when each property list in this class is
  created.
  void *create_data;  IN: Pointer to user data to pass along to class
  creation callback.

  H5P_cls_copy_func_t cls_copy;   IN: The callback function to call
  when each property list in this class is
  copied.
  void *copy_data;  IN: Pointer to user data to pass along to class
  copy callback. H5P_cls_close_func_t cls_close;     IN: The callback function to call
  when each property list in this class is
  closed.
  void *close_data;   IN: Pointer to user data to pass along to class
  close callback. RETURNS
  Returns a valid property list class ID on success, H5I_INVALID_HID on failure.

  DESCRIPTION
  Allocates memory and attaches a class to the property list class hierarchy. GLOBAL VARIABLES
  COMMENTS, BUGS, ASSUMPTIONS
  EXAMPLES
  REVISION LOG
  --------------------------------------------------------------------------

  since: 1.4.0

  </details>

  **C implementation:** [H5P.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=en#line-164)

  Source: [H5P.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=en#line-129) · [H5Ppublic.h:837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-837) · [LMX adapter: document.lm2:48472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48472)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_22b3aa43a6a13bcf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pdecode`](../../docs/core_catalog/bindings/document.lm2#L42538)

  Given a binary property list description in a buffer, H5Pdecode() reconstructs the HDF5 property list and returns an identifier for the new property list. The binary description of the property list is encoded by H5Pencode().

  **Result:** \hid_ti{object}

  **Call shape [`H5Pdecode`](../../docs/core_catalog/bindings/document.lm2#L42538):**

  ```lm2
  document\hdf5\hdf5\H5Pdecode(input_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The user is responsible for passing in the correct buffer.

  The property list identifier returned by this function should be
  released with H5Pclose() when the identifier is no longer needed
  so that resource leaks will not develop.

  --------------------------------------------------------------------------
  NAME
  H5Pdecode
  PURPOSE
  API routine to decode a property list from a binary buffer. USAGE
  hid_t H5Pdecode(buf)
  void *buf;    IN: buffer that holds the encoded plist
  RETURNS
  Success: ID of new property list object
  Failure: H5I_INVALID_HID (negative)
  DESCRIPTION
  Decodes a property list from a binary buffer. The contents of the buffer
  contain the values for the corresponding properties of the plist.

  The decode
  callback of a certain property decodes its value from the buffer and sets it
  in the property list. GLOBAL VARIABLES
  COMMENTS, BUGS, ASSUMPTIONS
  Properties in the property list that are not encoded in the serialized
  form retain their default value. EXAMPLES
  REVISION LOG
  --------------------------------------------------------------------------

  note: Some properties cannot be encoded and therefore will not be available
  in the decoded property list. These properties are discussed in
  H5Pencode().

  since: 1.10.0

  </details>

  **C implementation:** [H5P.c:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=en#line-858)

  Source: [H5P.c:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=en#line-834) · [H5Ppublic.h:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-880) · [LMX adapter: document.lm2:42529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42529)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3bb03368c0905dea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pencode1`](../../docs/core_catalog/bindings/document.lm2#L54019)

  H5Pencode1() encodes the property list `plist_id` into the binary buffer `buf.`

  **Result:** \herr_t

  **Call shape [`H5Pencode1`](../../docs/core_catalog/bindings/document.lm2#L54019):**

  ```lm2
  document\hdf5\hdf5\H5Pencode1(input_plist_id input_buf input_nalloc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the required buffer size is unknown, `buf` can be passed
  in as NULL and the function will set the required buffer size
  in `nalloc.` The buffer can then be created and the property
  list encoded with a subsequent H5Pencode1() call.

  If the buffer passed in is not big enough to hold the encoded
  properties, the H5Pencode1() call can be expected to fail with
  a segmentation fault.

  Properties that do not have encode callbacks will be skipped.
  There is currently no mechanism to register an encode callback for
  a user-defined property, so user-defined properties cannot currently
  be encoded.

  Some properties cannot be encoded, particularly properties that are
  reliant on local context.

  --------------------------------------------------------------------------
  NAME
  H5Pencode1
  PURPOSE
  Routine to convert the property values in a property list into a binary buffer
  USAGE
  herr_t H5Pencode1(plist_id, buf, nalloc)
  hid_t plist_id;         IN: Identifier to property list to encode
  void *buf:              OUT: buffer to gold the encoded plist
  size_t *nalloc;         IN/OUT: size of buffer needed to encode plist
  RETURNS
  Returns non-negative on success, negative on failure. DESCRIPTION
  Encodes a property list into a binary buffer.

  If the buffer is NULL, then
  the call will set the size needed to encode the plist in nalloc. Otherwise
  the routine will encode the plist in buf. GLOBAL VARIABLES
  COMMENTS, BUGS, ASSUMPTIONS
  EXAMPLES
  REVISION LOG
  --------------------------------------------------------------------------

  deprecated: As of HDF5-1.12 this function has been deprecated in favor of
  H5Pencode2() or the macro H5Pencode().

  since: 1.10.0

  </details>

  **C implementation:** [H5Pdeprec.c:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdeprec.c&lang=en#line-491)

  Source: [H5Pdeprec.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdeprec.c&lang=en#line-469) · [H5Ppublic.h:10378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-10378) · [LMX adapter: document.lm2:54007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54007)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e7d0bbf501b7a161).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pencode2`](../../docs/core_catalog/bindings/document.lm2#L54060)

  H5Pencode2() encodes the property list `plist_id` into the binary buffer `buf`, according to the file format setting specified by the file access property list `fapl_id.`

  **Result:** \herr_t

  **Call shape [`H5Pencode2`](../../docs/core_catalog/bindings/document.lm2#L54060):**

  ```lm2
  document\hdf5\hdf5\H5Pencode2(input_plist_id input_buf input_nalloc input_fapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the required buffer size is unknown, `buf` can be passed
  in as NULL and the function will set the required buffer size
  in `nalloc.` The buffer can then be created and the property
  list encoded with a subsequent H5Pencode2() call.

  If the buffer passed in is not big enough to hold the encoded
  properties, the H5Pencode2() call can be expected to fail with
  a segmentation fault.

  The file access property list `fapl_id` is used to
  control the encoding via the `libver_bounds` property
  (see H5Pset_libver_bounds()). If the `libver_bounds`
  property is missing, H5Pencode2() proceeds as if the \a
  libver_bounds property were set to (#H5F_LIBVER_V18,
  #H5F_LIBVER_LATEST). (Functionally, H5Pencode1() is identical to
  H5Pencode2() with `libver_bounds` set to (#H5F_LIBVER_V18,
  #H5F_LIBVER_LATEST).)
  Properties that do not have encode callbacks will be skipped.
  There is currently no mechanism to register an encode callback for
  a user-defined property, so user-defined properties cannot currently
  be encoded.

  Some properties cannot be encoded, particularly properties that are
  reliant on local context.

  Motivation:
  This function was introduced in HDF5-1.12 as part of the `H5Sencode`
  format change to enable 64-bit selection encodings and a dataspace
  selection that is tied to a file.

  --------------------------------------------------------------------------
  NAME
  H5Pencode2
  PURPOSE
  Routine to convert the property values in a property list into a binary buffer. The encoding of property values will be done according to the file format
  setting in fapl_id.

  USAGE
  herr_t H5Pencode2(plist_id, buf, nalloc, fapl_id)
  hid_t plist_id;         IN: Identifier to property list to encode
  void *buf:              OUT: buffer to gold the encoded plist
  size_t *nalloc;         IN/OUT: size of buffer needed to encode plist
  hid_t fapl_id;          IN: File access property list ID
  RETURNS
  Returns non-negative on success, negative on failure. DESCRIPTION
  Encodes a property list into a binary buffer. If the buffer is NULL, then
  the call will set the size needed to encode the plist in nalloc.

  Otherwise
  the routine will encode the plist in buf. GLOBAL VARIABLES
  COMMENTS, BUGS, ASSUMPTIONS
  EXAMPLES
  REVISION LOG
  --------------------------------------------------------------------------

  since: 1.12.0

  </details>

  **C implementation:** [H5P.c:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=en#line-811)

  Source: [H5P.c:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=en#line-786) · [H5Ppublic.h:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-909) · [LMX adapter: document.lm2:54045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54045)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6c848cdd7d35a39b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pequal`](../../docs/core_catalog/bindings/document.lm2#L43196)

  H5Pequal() compares two property lists or classes to determine whether they are equal to one another.

  **Result:** \htri_t

  **Call shape [`H5Pequal`](../../docs/core_catalog/bindings/document.lm2#L43196):**

  ```lm2
  document\hdf5\hdf5\H5Pequal(input_id1 input_id2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Either both `id1` and `id2` must be property lists or both
  must be classes; comparing a list to a class is an error.

  --------------------------------------------------------------------------
  NAME
  H5Pequal
  PURPOSE
  Routine to query whether two property lists or two property classes are equal
  USAGE
  htri_t H5Pequal(id1, id2)
  hid_t id1;         IN: Property list or class ID to compare
  hid_t id2;         IN: Property list or class ID to compare
  RETURNS
  Success: true if equal, false if unequal
  Failure: negative
  DESCRIPTION
  Determines whether two property lists or two property classes are equal.

  GLOBAL VARIABLES
  COMMENTS, BUGS, ASSUMPTIONS
  EXAMPLES
  REVISION LOG
  --------------------------------------------------------------------------

  since: 1.4.0

  </details>

  **C implementation:** [H5P.c:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=en#line-1002)

  Source: [H5P.c:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=en#line-981) · [H5Ppublic.h:963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-963) · [LMX adapter: document.lm2:43188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43188)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_14ff1ef5a7afaecc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pexist`](../../docs/core_catalog/bindings/document.lm2#L48360)

  H5Pexist() determines whether a property exists within a property list or class.

  **Result:** \htri_t

  **Call shape [`H5Pexist`](../../docs/core_catalog/bindings/document.lm2#L48360):**

  ```lm2
  document\hdf5\hdf5\H5Pexist(input_plist_id input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  --------------------------------------------------------------------------
  NAME
  H5Pexist
  PURPOSE
  Routine to query the existence of a property in a property object.
  USAGE
  htri_t H5P_exist(id, name)
  hid_t id;           IN: Property object ID to check
  const char *name;   IN: Name of property to check for
  RETURNS
  Success: Positive if the property exists in the property object, zero
  if the property does not exist.
  Failure: negative value
  DESCRIPTION
  This routine checks if a property exists within a property list or
  class.

  GLOBAL VARIABLES
  COMMENTS, BUGS, ASSUMPTIONS
  EXAMPLES
  REVISION LOG
  --------------------------------------------------------------------------

  since: 1.4.0

  </details>

  **C implementation:** [H5P.c:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=en#line-689)

  Source: [H5P.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=en#line-666) · [H5Ppublic.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-983) · [LMX adapter: document.lm2:48351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48351)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4eb7059e5eba4337).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget`](../../docs/core_catalog/bindings/document.lm2#L50853)

  H5Pget() retrieves a copy of the value for a property in a property list. If there is a `get` callback routine registered for this property, the copy of the value of the property will first be passed to that routine and any changes to the copy of the value will be used when returning the property value from this routine.

  **Result:** \herr_t

  **Call shape [`H5Pget`](../../docs/core_catalog/bindings/document.lm2#L50853):**

  ```lm2
  document\hdf5\hdf5\H5Pget(input_plist_id input_name input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This routine may be called for zero-sized properties with the
  value set to NULL. The `get` routine will be called with
  a NULL value if the callback exists.

  The property name must exist or this routine will fail.

  If the `get` callback routine returns an error, `value` will
  not be modified.

  since: 1.4.0

  </details>

  **C implementation:** [H5P.c:1245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=en#line-1245)

  Source: [H5Ppublic.h:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-1001) · [LMX adapter: document.lm2:50840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50840) · [H5Ppublic.h:1032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-1032) · [LMX adapter: document.lm2:50840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50840)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_713ed1b627359a10).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_class`](../../docs/core_catalog/bindings/document.lm2#L43554)

  1.6.0 Return type changed in this release.

  **Upstream example:**

  ```c
           plist_class_id = H5Pget_class (dsetA_plist);

           if H5Pequal (plist_class_id, H5P_OBJECT_CREATE) = true;
               [ H5P_OBJECT_CREATE is the property list class    ]
               [ returned by H5Pget_class.                        ]

           else if H5Pequal (plist_class_id, H5P_DATASET_CREATE) = true;
               [ H5P_DATASET_CREATE is the property list class.  ]

           else if H5Pequal (plist_class_id, H5P_DATASET_XFER) = true;
               [ H5P_DATASET_XFER is the property list class.    ]

           .
           .   [ Continuing the iteration until a match is found. ]
           .
  ```

  **Call shape [`H5Pget_class`](../../docs/core_catalog/bindings/document.lm2#L43554):**

  ```lm2
  document\hdf5\hdf5\H5Pget_class(input_plist_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  --------------------------------------------------------------------------
  NAME
  H5Pget_class
  PURPOSE
  Routine to query the class of a generic property list
  USAGE
  hid_t H5Pget_class(plist_id)
  hid_t plist_id;         IN: Property list to query
  RETURNS
  Success: ID of class object
  Failure: H5I_INVALID_HID (negative)
  DESCRIPTION
  This routine retrieves the class of a property list.

  GLOBAL VARIABLES
  COMMENTS, BUGS, ASSUMPTIONS
  Change the name of this function to H5Pget_class (and remove old H5Pget_class)
  EXAMPLES
  REVISION LOG
  --------------------------------------------------------------------------

  since: 1.0.0

  </details>

  **C implementation:** [H5P.c:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=en#line-893)

  Source: [H5P.c:872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=en#line-872) · [H5Ppublic.h:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-1033) · [LMX adapter: document.lm2:43539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43539)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_00d70399d9c5af5c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_class_name`](../../docs/core_catalog/bindings/document.lm2#L43535)

  -------------------------------------------------------------------------- NAME H5Pget_class_name PURPOSE Routine to query the name of a generic property list class USAGE char *H5Pget_class_name(pclass_id) hid_t pclass_id; IN: Property class to query RETURNS Success: Pointer to a malloc'ed string containing the class name Failure: NULL DESCRIPTION This routine retrieves the name of a generic property list class. The pointer to the name must be free'd by the user for successful calls.

  **Call shape [`H5Pget_class_name`](../../docs/core_catalog/bindings/document.lm2#L43535):**

  ```lm2
  document\hdf5\hdf5\H5Pget_class_name(input_pclass_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  GLOBAL VARIABLES
  COMMENTS, BUGS, ASSUMPTIONS
  EXAMPLES
  REVISION LOG
  --------------------------------------------------------------------------

  </details>

  **C implementation:** [H5P.c:1499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=en#line-1499)

  Source: [H5P.c:1478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=en#line-1478) · [H5Ppublic.h:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-1096) · [LMX adapter: document.lm2:43526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43526)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2edbbc46d1dc2f9e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_class_parent`](../../docs/core_catalog/bindings/document.lm2#L43522)

  -------------------------------------------------------------------------- NAME H5Pget_class_parent PURPOSE routine to query the parent class of a generic property class USAGE hid_t H5Pget_class_parent(pclass_id) hid_t pclass_id; IN: Property class to query RETURNS Success: ID of parent class object Failure: H5I_INVALID_HID (negative) DESCRIPTION This routine retrieves an ID for the parent class of a property class.

  **Call shape [`H5Pget_class_parent`](../../docs/core_catalog/bindings/document.lm2#L43522):**

  ```lm2
  document\hdf5\hdf5\H5Pget_class_parent(input_pclass_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  GLOBAL VARIABLES
  COMMENTS, BUGS, ASSUMPTIONS
  EXAMPLES
  REVISION LOG
  --------------------------------------------------------------------------

  </details>

  **C implementation:** [H5P.c:1538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=en#line-1538)

  Source: [H5P.c:1518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=en#line-1518) · [H5Ppublic.h:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-1240) · [LMX adapter: document.lm2:43513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43513)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_eb571e30a8640091).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_evict_on_close`](../../docs/core_catalog/bindings/document.lm2#L54943)

  The library's metadata cache is fairly conservative about holding on to HDF5 object metadata (object headers, chunk index structures, etc.), which can cause the cache size to grow, resulting in memory pressure on an application or system. When enabled, the "evict on close" property will cause all metadata for an object to be immediately evicted from the cache as long as it is not referenced by any other open object.

  **Result:** \herr_t

  **Call shape [`H5Pget_evict_on_close`](../../docs/core_catalog/bindings/document.lm2#L54943):**

  ```lm2
  document\hdf5\hdf5\H5Pget_evict_on_close(input_fapl_id input_evict_on_close)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  See H5Pset_evict_on_close() for additional notes on behavior.

  since: 1.10.1

  </details>

  **C implementation:** [H5Pfapl.c:4968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-4968)

  Source: [H5Ppublic.h:3601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3601) · [LMX adapter: document.lm2:54931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54931) · [H5Ppublic.h:3627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3627) · [LMX adapter: document.lm2:54931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54931)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9aa4dc8c74086344).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_gc_references`](../../docs/core_catalog/bindings/document.lm2#L55598)

  H5Pget_gc_references() returns the current setting for the garbage collection references property from the specified file access property list. The garbage collection references property is set by H5Pset_gc_references().

  **Result:** \herr_t

  **Call shape [`H5Pget_gc_references`](../../docs/core_catalog/bindings/document.lm2#L55598):**

  ```lm2
  document\hdf5\hdf5\H5Pget_gc_references(input_fapl_id input_gc_ref)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.2.0

  </details>

  **C implementation:** [H5Pfapl.c:2451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-2451)

  Source: [H5Ppublic.h:3776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3776) · [LMX adapter: document.lm2:55586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55586) · [H5Ppublic.h:3797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3797) · [LMX adapter: document.lm2:55586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55586)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_48e741a67295ff8b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_map_iterate_hints`](../../docs/core_catalog/bindings/document.lm2#L55424)

  H5Pget_map_iterate() returns the map iterate hints, `key_prefetch_size` and `key_alloc_size`, as set by H5Pset_map_iterate_hints().

  **Result:** \herr_t

  **Call shape [`H5Pget_map_iterate_hints`](../../docs/core_catalog/bindings/document.lm2#L55424):**

  ```lm2
  document\hdf5\hdf5\H5Pget_map_iterate_hints(input_mapl_id input_key_prefetch_size input_key_alloc_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.12.0

  </details>

  **C implementation:** [H5Pmapl.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pmapl.c&lang=en#line-182)

  Source: [H5Ppublic.h:9260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-9260) · [LMX adapter: document.lm2:55413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55413) · [H5Ppublic.h:9278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-9278) · [LMX adapter: document.lm2:55413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55413)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6ebba2436f9c4161).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_mdc_config`](../../docs/core_catalog/bindings/document.lm2#L53142)

  The fields of the #H5AC_cache_config_t structure are shown below: H5ACpublic.h H5AC_cache_config_t_snip \click4more

  **Result:** \herr_t

  **Call shape [`H5Pget_mdc_config`](../../docs/core_catalog/bindings/document.lm2#L53142):**

  ```lm2
  document\hdf5\hdf5\H5Pget_mdc_config(input_plist_id input_config_ptr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Pget_mdc_config() gets the initial metadata cache configuration
  contained in a file access property list and loads it into the
  instance of #H5AC_cache_config_t pointed to by the `config_ptr`
  parameter. This configuration is used when the file is opened.

  Note that the version field of \TText{*config_ptr} must be
  initialized; this allows the library to support earlier versions of
  the #H5AC_cache_config_t structure.

  See the overview of the metadata cache in the special topics section
  of the user guide for details on the configuration data returned. If
  you haven't read and understood that documentation, the results of
  this call will not make much sense.

  note: The `in` direction applies only to the `H5AC_cache_config_t`.version
  field. All other fields are `out` parameters.

  since: 1.8.0

  </details>

  **C implementation:** [H5Pfapl.c:2369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-2369)

  Source: [H5Ppublic.h:3829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3829) · [LMX adapter: document.lm2:53131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53131) · [H5Ppublic.h:3866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3866) · [LMX adapter: document.lm2:53131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53131)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f67dd3749cf6ea3d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_mdc_image_config`](../../docs/core_catalog/bindings/document.lm2#L53168)

  H5Pget_mdc_image_config() retrieves the metadata cache image values into `config_ptr` for the file access property list specified in \p plist_id.

  **Result:** \herr_t

  **Call shape [`H5Pget_mdc_image_config`](../../docs/core_catalog/bindings/document.lm2#L53168):**

  ```lm2
  document\hdf5\hdf5\H5Pget_mdc_image_config(input_plist_id input_config_ptr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  #H5AC_cache_image_config_t is defined as follows:
  H5ACpublic.h H5AC_cache_image_config_t_snip
  \click4more

  since: 1.10.1

  </details>

  **C implementation:** [H5Pfapl.c:2285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-2285)

  Source: [H5Ppublic.h:3867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3867) · [LMX adapter: document.lm2:53158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53158) · [H5Ppublic.h:3887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3887) · [LMX adapter: document.lm2:53158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53158)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7ac5f3e548e60a28).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_mdc_log_options`](../../docs/core_catalog/bindings/document.lm2#L55129)

  The metadata cache is a central part of the HDF5 library through which all file metadata reads and writes take place. File metadata is normally invisible to the user and is used by the library for purposes such as locating and indexing data. File metadata should not be confused with user metadata, which consists of attributes created by users and attached to HDF5 objects such as datasets via H5A API calls.

  **Result:** \herr_t

  **Call shape [`H5Pget_mdc_log_options`](../../docs/core_catalog/bindings/document.lm2#L55129):**

  ```lm2
  document\hdf5\hdf5\H5Pget_mdc_log_options(input_plist_id input_is_enabled input_location input_location_size input_start_on_access)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Due to the complexity of the cache, a trace/logging feature has been
  created that can be used by HDF5 developers for debugging and
  performance analysis. The functions that control this functionality
  will normally be of use to a very limited number of developers
  outside of The HDF Group. The functions have been documented to help
  users create logs that can be sent with bug reports.

  Control of the log functionality is straightforward. Logging is
  enabled via the H5Pset_mdc_log_options() function, which will modify
  the file access property list used to open or create a file. This
  function has a flag that determines whether logging begins at file
  open or starts in a paused state. Log messages can then be
  controlled via the H5Fstart_mdc_logging() / H5Fstop_mdc_logging()
  functions. H5Pget_mdc_log_options() can be used to examine a file
  access property list, and H5Fget_mdc_logging_status() will return
  the current state of the logging flags.

  The log format is described in the \ref_rfc20140224 document.

  since: 1.10.0

  </details>

  **C implementation:** [H5Pfapl.c:4670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-4670)

  Source: [H5Ppublic.h:3888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3888) · [LMX adapter: document.lm2:55111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55111) · [H5Ppublic.h:3931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-3931) · [LMX adapter: document.lm2:55111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55111)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a7a4b4909785621e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_mpi_params`](../../docs/core_catalog/bindings/document.lm2#L53971)

  H5Pget_mpi_params() gets the MPI communicator and info stored in the file access property list `fapl_id.`

  **Result:** \herr_t

  **Call shape [`H5Pget_mpi_params`](../../docs/core_catalog/bindings/document.lm2#L53971):**

  ```lm2
  document\hdf5\hdf5\H5Pget_mpi_params(input_fapl_id input_comm input_info)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.12.0

  </details>

  **C implementation:** [H5Pfapl.c:5290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-5290)

  Source: [H5Ppublic.h:5658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-5658) · [LMX adapter: document.lm2:53950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53950) · [H5Ppublic.h:5673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-5673) · [LMX adapter: document.lm2:53950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53950)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_913b6d730899f946).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_nprops`](../../docs/core_catalog/bindings/document.lm2#L55345)

  H5Pget_nprops() retrieves the number of properties in a property list or property list class.

  **Result:** \herr_t

  **Call shape [`H5Pget_nprops`](../../docs/core_catalog/bindings/document.lm2#L55345):**

  ```lm2
  document\hdf5\hdf5\H5Pget_nprops(input_id input_nprops)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `id` is a property list identifier, the current number of
  properties in the list is returned in `nprops.`

  If `id` is a property list class identifier, the number of
  registered properties in the class is returned in `nprops.`

  since: 1.4.0

  </details>

  **C implementation:** [H5P.c:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=en#line-948)

  Source: [H5Ppublic.h:1256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-1256) · [LMX adapter: document.lm2:55336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55336) · [H5Ppublic.h:1278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-1278) · [LMX adapter: document.lm2:55336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55336)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3ac8eaa182438d72).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_obj_track_times`](../../docs/core_catalog/bindings/document.lm2#L55090)

  H5Pget_obj_track_times() queries the object creation property list, `plist_id`, to determine whether object times are being recorded.

  **Result:** \herr_t

  **Call shape [`H5Pget_obj_track_times`](../../docs/core_catalog/bindings/document.lm2#L55090):**

  ```lm2
  document\hdf5\hdf5\H5Pget_obj_track_times(input_plist_id input_track_times)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `track_times` is returned as 1, times are being recorded;
  if `track_times` is returned as 0, times are not being
  recorded.

  Time data can be retrieved with H5Oget_info(), which will return
  it in the #H5O_info_t struct.

  If times are not tracked, they will be reported as follows
  when queried: 12:00 AM UDT, Jan. 1, 1970

  See H5Pset_obj_track_times() for further discussion.

  since: 1.8.0

  </details>

  **C implementation:** [H5Pocpl.c:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=en#line-418)

  Source: [H5Ppublic.h:2222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-2222) · [LMX adapter: document.lm2:55079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55079) · [H5Ppublic.h:2253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-2253) · [LMX adapter: document.lm2:55079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55079)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c8e38660327e8a10).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_size`](../../docs/core_catalog/bindings/document.lm2#L51326)

  H5Pget_size() retrieves the size of a property's value in bytes. This function operates on both property lists and property classes.

  **Result:** \herr_t

  **Call shape [`H5Pget_size`](../../docs/core_catalog/bindings/document.lm2#L51326):**

  ```lm2
  document\hdf5\hdf5\H5Pget_size(input_id input_name input_size)
  ```

  <a id="worked-capi_5ef8c4fc68de0889"></a>
  **LMX example · `H5Pget_size`**

  Check the HDF5 status after `H5Pget_size`.

  ```lm2
  document\hdf5\hdf5\herr_t: status := document\hdf5\hdf5\H5Pget_size(id name size)
  int: failed := status < 0
  ```

  Negative values indicate an error. Zero and positive values pass this check.

  <details>
  <summary>Details from the library documentation</summary>

  Zero-sized properties are allowed and return 0.

  since: 1.4.0

  </details>

  **C implementation:** [H5P.c:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=en#line-747)

  Source: [H5Ppublic.h:1279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-1279) · [LMX adapter: document.lm2:51314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51314) · [H5Ppublic.h:1299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-1299) · [LMX adapter: document.lm2:51314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51314)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5ef8c4fc68de0889).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_version`](../../docs/core_catalog/bindings/document.lm2#L55977)

  H5Pget_version() retrieves the version information of various objects for a file creation property list. Any pointer parameters which are passed as NULL are not queried.

  **Result:** \herr_t

  **Call shape [`H5Pget_version`](../../docs/core_catalog/bindings/document.lm2#L55977):**

  ```lm2
  document\hdf5\hdf5\H5Pget_version(input_plist_id input_boot input_freelist input_stab input_shhdr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  1.6.4 `boot`, `freelist`, `stab`, `shhdr` parameter types
  changed to unsigned.

  deprecated: Deprecated in favor of the function H5Fget_info()

  since: 1.0.0

  </details>

  **C implementation:** [H5Pdeprec.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdeprec.c&lang=en#line-442)

  Source: [H5Ppublic.h:10535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-10535) · [LMX adapter: document.lm2:55964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55964) · [H5Ppublic.h:10562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-10562) · [LMX adapter: document.lm2:55964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55964)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ec7825f4521bfa1d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pinsert1`](../../docs/core_catalog/bindings/document.lm2#L51503)

  H5Pinsert1() creates a new property in a property list. The property will exist only in this property list and copies made from it.

  **Result:** \herr_t

  **Call shape [`H5Pinsert1`](../../docs/core_catalog/bindings/document.lm2#L51503):**

  ```lm2
  document\hdf5\hdf5\H5Pinsert1(input_plist_id input_name input_size input_value input_prp_set input_prp_get input_prp_delete input_prp_copy input_prp_close)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The initial property value must be provided in `value` and
  the property value will be set accordingly.

  The name of the property must not already exist in this list,
  or this routine will fail.

  The `prp_set` and `prp_get` callback routines may be set to NULL
  if they are not needed.

  Zero-sized properties are allowed and do not store any data
  in the property list. The default value of a zero-size
  property may be set to NULL. They may be used to indicate the
  presence or absence of a particular piece of information.

  The `prp_set` routine is called before a new value is copied
  into the property. The #H5P_prp_set_func_t callback function
  is defined as #H5P_prp_cb2_t.
  The `prp_set` routine may modify the value pointer to be set and
  those changes will be used when setting the property's value.
  If the `prp_set` routine returns a negative value, the new property
  value is not copied into the property and the `set` routine
  returns an error value. The `prp_set` routine will be called for
  the initial value.

  Note: The `prp_set` callback function may be useful to range
  check the value being set for the property or may perform some
  transformation or translation of the value set. The `prp_get`
  callback would then reverse the transformation or translation.
  A single `prp_get` or `prp_set` callback could handle multiple
  properties by performing different actions based on the
  property name or other properties in the property list.

  The `prp_get` routine is called when a value is retrieved from
  a property value. The #H5P_prp_get_func_t callback function
  is defined as #H5P_prp_cb2_t.

  The `prp_get` routine may modify the value to be returned from
  the query and those changes will be preserved. If the `prp_get`
  routine returns a negative value, the query routine returns
  an error value.

  The `prp_delete` routine is called when a property is being
  deleted from a property list. The #H5P_prp_delete_func_t
  callback function is defined as #H5P_prp_cb2_t.

  The `prp_copy` routine is called when a new property list with
  this property is being created through a `prp_copy` operation.
  The #H5P_prp_copy_func_t callback function is defined as
  #H5P_prp_cb1_t.

  The `prp_copy` routine may modify the value to be set and those
  changes will be stored as the new value of the property. If the
  prp_copy routine returns a negative value, the new property value
  is not copied into the property and the prp_copy routine returns an
  error value.

  The `prp_close` routine is called when a property list with this
  property is being closed.
  The #H5P_prp_close_func_t callback function is defined as
  #H5P_prp_cb1_t.

  The `prp_close` routine may modify the value passed in, the
  value is not used by the library when the close routine
  returns. If the `prp_close` routine returns a negative value,
  the property list `prp_close` routine returns an error value
  but the property list is still closed.

  Note: There is no `prp_create` callback routine for temporary
  property list objects; the initial value is assumed to
  have any necessary setup already performed on it.

  The #H5P_prp_cb1_t is as follows:
  this H5P_prp_cb1_t_snip

  The #H5P_prp_cb2_t is as follows:
  this H5P_prp_cb2_t_snip

  --------------------------------------------------------------------------
  NAME
  H5Pinsert1
  PURPOSE
  Routine to insert a new property in a property list.

  USAGE
  herr_t H5Pinsert1(plist, name, size, value, prp_set, prp_get, prp_close)
  hid_t plist;            IN: Property list to add property to
  const char *name;       IN: Name of property to add
  size_t size;            IN: Size of property in bytes
  void *value;            IN: Pointer to the value for the property
  H5P_prp_set_func_t prp_set; IN: Function pointer to property set callback
  H5P_prp_get_func_t prp_get; IN: Function pointer to property get callback
  H5P_prp_delete_func_t prp_delete; IN: Function pointer to property delete callback
  H5P_prp_copy_func_t prp_copy; IN: Function pointer to property copy callback
  H5P_prp_compare_func_t prp_cmp; IN: Function pointer to property compare callback
  H5P_prp_close_func_t prp_close; IN: Function pointer to property close
  callback
  RETURNS
  Returns non-negative on success, negative on failure.

  DESCRIPTION
  Inserts a temporary property into a property list. The property will
  exist only in this property list object. The name of the property must not
  already exist.

  The value must be provided unless the property is zero-
  sized. Any of the callback routines may be set to NULL if they are not
  needed.

  Zero-sized properties are allowed and do not store any data in the
  property list.  These may be used as flags to indicate the presence or
  absence of a particular piece of information.  The 'value' pointer for a
  zero-sized property may be set to NULL.  The property 'close' callback is
  called for zero-sized properties, but the 'set' and 'get' callbacks are
  never called.

  The 'set' callback is called before a new value is copied into the
  property. H5P_prp_set_func_t is defined as:
  typedef herr_t (*H5P_prp_set_func_t)(hid_t prop_id, const char *name,
  size_t size, void *value);
  where the parameters to the callback function are:
  hid_t prop_id;      IN: The ID of the property list being modified.
  const char *name;   IN: The name of the property being modified.
  size_t size;        IN: The size of the property value
  void *new_value;    IN/OUT: The value being set for the property.

  The 'set' routine may modify the value to be set and those changes will be
  stored as the value of the property. If the 'set' routine returns a
  negative value, the new property value is not copied into the property and
  the property list set routine returns an error value.

  The 'get' callback is called before a value is retrieved from the
  property. H5P_prp_get_func_t is defined as:
  typedef herr_t (*H5P_prp_get_func_t)(hid_t prop_id, const char *name,
  size_t size, void *value);
  where the parameters to the callback function are:
  hid_t prop_id;      IN: The ID of the property list being queried.
  const char *name;   IN: The name of the property being queried.
  size_t size;        IN: The size of the property value
  void *value;        IN/OUT: The value being retrieved for the property.

  The 'get' routine may modify the value to be retrieved and those changes
  will be returned to the calling function. If the 'get' routine returns a
  negative value, the property value is returned and the property list get
  routine returns an error value.

  The 'delete' callback is called when a property is deleted from a
  property list. H5P_prp_delete_func_t is defined as:
  typedef herr_t (*H5P_prp_delete_func_t)(hid_t prop_id, const char *name,
  size_t size, void *value);
  where the parameters to the callback function are:
  hid_t prop_id;      IN: The ID of the property list the property is deleted from.
  const char *name;   IN: The name of the property being deleted.
  size_t size;        IN: The size of the property value
  void *value;        IN/OUT: The value of the property being deleted.

  The 'delete' routine may modify the value passed in, but the value is not
  used by the library when the 'delete' routine returns. If the
  'delete' routine returns a negative value, the property list deletion
  routine returns an error value but the property is still deleted.

  The 'copy' callback is called when a property list with this
  property is copied. H5P_prp_copy_func_t is defined as:
  typedef herr_t (*H5P_prp_copy_func_t)(const char *name, size_t size,
  void *value);
  where the parameters to the callback function are:
  const char *name;   IN: The name of the property being copied.
  size_t size;        IN: The size of the property value
  void *value;        IN: The value of the property being copied. The 'copy' routine may modify the value to be copied and those changes will be
  stored as the value of the property.

  If the 'copy' routine returns a
  negative value, the new property value is not copied into the property and
  the property list copy routine returns an error value.

  The 'compare' callback is called when a property list with this
  property is compared to another property list. H5P_prp_compare_func_t is
  defined as:
  typedef int (*H5P_prp_compare_func_t)( void *value1, void *value2,
  size_t size);
  where the parameters to the callback function are:
  const void *value1; IN: The value of the first property being compared.
  const void *value2; IN: The value of the second property being compared.
  size_t size;        IN: The size of the property value
  The 'compare' routine may not modify the values to be compared.

  The
  'compare' routine should return a positive value if VALUE1 is greater than
  VALUE2, a negative value if VALUE2 is greater than VALUE1 and zero if VALUE1
  and VALUE2 are equal.

  The 'close' callback is called when a property list with this
  property is being destroyed. H5P_prp_close_func_t is defined as:
  typedef herr_t (*H5P_prp_close_func_t)(const char *name, size_t size,
  void *value);
  where the parameters to the callback function are:
  const char *name;   IN: The name of the property being closed.
  size_t size;        IN: The size of the property value
  void *value;        IN: The value of the property being closed. The 'close' routine may modify the value passed in, but the value is not
  used by the library when the 'close' routine returns.

  If the
  'close' routine returns a negative value, the property list close
  routine returns an error value but the property list is still closed.

  GLOBAL VARIABLES
  COMMENTS, BUGS, ASSUMPTIONS
  The 'set' callback function may be useful to range check the value being
  set for the property or may perform some transformation/translation of the
  value set.  The 'get' callback would then [probably] reverse the
  transformation, etc.  A single 'get' or 'set' callback could handle
  multiple properties by performing different actions based on the property
  name or other properties in the property list.

  There is no 'create' callback routine for temporary property list
  objects, the initial value is assumed to have any necessary setup already
  performed on it.

  I would like to say "the property list is not closed" when a 'close'
  routine fails, but I don't think that's possible due to other properties in
  the list being successfully closed & removed from the property list.  I
  suppose that it would be possible to just remove the properties which have
  successful 'close' callbacks, but I'm not happy with the ramifications
  of a mangled, un-closable property list hanging around...  Any comments? -QAK

  EXAMPLES
  REVISION LOG
  --------------------------------------------------------------------------

  deprecated: As of HDF5-1.8 this function was deprecated in favor of
  H5Pinsert2() or the macro H5Pinsert().

  since: 1.4.0

  </details>

  **C implementation:** [H5Pdeprec.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdeprec.c&lang=en#line-395)

  Source: [H5Pdeprec.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdeprec.c&lang=en#line-255) · [H5Ppublic.h:10264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-10264) · [LMX adapter: document.lm2:51474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51474)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a0c50e7c11ff669b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pinsert2`](../../docs/core_catalog/bindings/document.lm2#L51469)

  H5Pinsert2() creates a new property in a property list. The property will exist only in this property list and copies made from it.

  **Result:** \herr_t

  **Call shape [`H5Pinsert2`](../../docs/core_catalog/bindings/document.lm2#L51469):**

  ```lm2
  document\hdf5\hdf5\H5Pinsert2(input_plist_id input_name input_size input_value input_set input_get input_prp_del input_copy input_compare input_close)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The initial property value must be provided in `value` and
  the property value will be set accordingly.

  The name of the property must not already exist in this list,
  or this routine will fail.

  The `set` and `get` callback routines may be set to NULL
  if they are not needed.

  Zero-sized properties are allowed and do not store any data
  in the property list. The default value of a zero-size
  property may be set to NULL. They may be used to indicate the
  presence or absence of a particular piece of information.

  The `set` routine is called before a new value is copied
  into the property. The #H5P_prp_set_func_t callback function
  is defined as follows:
  this H5P_prp_cb2_t_snip

  The parameters to the callback function are defined as follows:
  <table>
  <tr>
  <td>`hid_t` `prop_id`</td>
  <td>IN: The identifier of the property list being
  modified</td>
  </tr>
  <tr>
  <td>\TText{const char * name}</td>
  <td>IN: The name of the property being modified</td>
  </tr>
  <tr>
  <td>\TText{size_t size}</td>
  <td>IN: The size of the property in bytes</td>
  </tr>
  <tr>
  <td>\TText{void * value}</td>
  <td>IN: Pointer to new value pointer for the property
  being modified</td>
  </tr>
  </table>

  The `set` routine may modify the value pointer to be set and
  those changes will be used when setting the property's value.
  If the `set` routine returns a negative value, the new property
  value is not copied into the property and the `set` routine
  returns an error value. The `set` routine will be called for
  the initial value.

  Note: The `set` callback function may be useful to range
  check the value being set for the property or may perform some
  transformation or translation of the value set. The `get`
  callback would then reverse the transformation or translation.
  A single `get` or `set` callback could handle multiple
  properties by performing different actions based on the
  property name or other properties in the property list.

  The `get` routine is called when a value is retrieved from
  a property value. The #H5P_prp_get_func_t callback function
  is defined as follows:

  this H5P_prp_cb2_t_snip

  The parameters to the above callback function are:

  <table>
  <tr>
  <td>`hid_t` `prop_id`</td>
  <td>IN: The identifier of the property list being queried</td>
  </tr>
  <tr>
  <td>\TText{const char * name}</td>
  <td>IN: The name of the property being queried</td>
  </tr>
  <tr>
  <td>\TText{size_t  size}</td>
  <td>IN: The size of the property in bytes</td>
  </tr>
  <tr>
  <td>\TText{void *  value}</td>
  <td>IN: The value of the property being returned</td>
  </tr>
  </table>

  The `get` routine may modify the value to be returned from
  the query and those changes will be preserved. If the `get`
  routine returns a negative value, the query routine returns
  an error value.

  The `prp_del` routine is called when a property is being
  deleted from a property list. The #H5P_prp_delete_func_t
  callback function is defined as follows:

  this H5P_prp_cb2_t_snip

  The parameters to the above callback function are:

  <table>
  <tr>
  <td>`hid_t` `prop_id`</td>
  <td>IN: The identifier of the property list the property is
  being deleted from</td>
  </tr>
  <tr>
  <td>\TText{const char * name}</td>
  <td>IN: The name of the property in the list</td>
  </tr>
  <tr>
  <td>\TText{size_t size}</td>
  <td>IN: The size of the property in bytes</td>
  </tr>
  <tr>
  <td>\TText{void * value}</td>
  <td>IN: The value for the property being deleted</td>
  </tr>
  </table>

  The `prp_del` routine may modify the value passed in, but the
  value is not used by the library when the `prp_del` routine
  returns. If the `prp_del` routine returns a negative value,
  the property list `prp_del` routine returns an error value but
  the property is still deleted.

  The `copy` routine is called when a new property list with
  this property is being created through a `copy` operation.

  The #H5P_prp_copy_func_t callback function is defined as follows:

  this H5P_prp_cb1_t_snip

  The parameters to the above callback function are:
  <table>
  <tr>
  <td>\TText{const char * name}</td>
  <td>IN: The name of the property being copied</td>
  </tr>
  <tr>
  <td>\TText{size_t size}</td>
  <td>IN: The size of the property in bytes</td>
  </tr>
  <tr>
  <td>\TText{void * value}</td>
  <td>IN/OUT: The value for the property being copied</td>
  </tr>
  </table>

  The `copy` routine may modify the value to be set and those
  changes will be stored as the new value of the property. If the
  copy routine returns a negative value, the new property value
  is not copied into the property and the copy routine returns an
  error value.

  The `compare` routine is called when a property list with this
  property is compared to another property list with the same
  property.

  The #H5P_prp_compare_func_t callback function is defined as
  follows:

  this H5P_prp_compare_func_t_snip

  The parameters to the callback function are defined as follows:

  <table>
  <tr>
  <td>\TText{const void * value1}</td>
  <td>IN: The value of the first property to compare</td>
  </tr>
  <tr>
  <td>\TText{const void * value2}</td>
  <td>IN: The value of the second property to compare</td>
  </tr>
  <tr>
  <td>\TText{size_t size}</td>
  <td>IN: The size of the property in bytes</td>
  </tr>
  </table>

  The `compare` routine may not modify the values. The `compare`
  routine should return a positive value if `value1` is greater
  than `value2`, a negative value if `value2` is greater than
  value1 and zero if `value1` and `value2` are equal.

  The `close` routine is called when a property list with this
  property is being closed.

  The #H5P_prp_close_func_t callback function is defined as follows:
  this H5P_prp_cb1_t_snip

  The parameters to the callback function are defined as follows:

  <table>
  <tr>
  <td>\TText{const char * name}</td>
  <td>IN: The name of the property in the list</td>
  </tr>
  <tr>
  <td>\TText{size_t size}</td>
  <td>IN: The size of the property in bytes</td>
  </tr>
  <tr>
  <td>\TText{void * value}</td>
  <td>IN: The value for the property being closed</td>
  </tr>
  </table>

  The `close` routine may modify the value passed in, the
  value is not used by the library when the close routine
  returns. If the `close` routine returns a negative value,
  the property list `close` routine returns an error value
  but the property list is still closed.

  Note: There is no `create` callback routine for temporary
  property list objects; the initial value is assumed to
  have any necessary setup already performed on it.

  --------------------------------------------------------------------------
  NAME
  H5Pinsert2
  PURPOSE
  Routine to insert a new property in a property list.

  USAGE
  herr_t H5Pinsert2(plist, name, size, value, prp_set, prp_get, prp_close)
  hid_t plist;            IN: Property list to add property to
  const char *name;       IN: Name of property to add
  size_t size;            IN: Size of property in bytes
  void *value;            IN: Pointer to the value for the property
  H5P_prp_set_func_t prp_set; IN: Function pointer to property set callback
  H5P_prp_get_func_t prp_get; IN: Function pointer to property get callback
  H5P_prp_delete_func_t prp_delete; IN: Function pointer to property delete callback
  H5P_prp_copy_func_t prp_copy; IN: Function pointer to property copy callback
  H5P_prp_compare_func_t prp_cmp; IN: Function pointer to property compare callback
  H5P_prp_close_func_t prp_close; IN: Function pointer to property close
  callback
  RETURNS
  Returns non-negative on success, negative on failure.

  DESCRIPTION
  Inserts a temporary property into a property list. The property will
  exist only in this property list object. The name of the property must not
  already exist.

  The value must be provided unless the property is zero-
  sized. Any of the callback routines may be set to NULL if they are not
  needed.

  Zero-sized properties are allowed and do not store any data in the
  property list.  These may be used as flags to indicate the presence or
  absence of a particular piece of information.  The 'value' pointer for a
  zero-sized property may be set to NULL.  The property 'close' callback is
  called for zero-sized properties, but the 'set' and 'get' callbacks are
  never called.

  The 'set' callback is called before a new value is copied into the
  property. H5P_prp_set_func_t is defined as:
  typedef herr_t (*H5P_prp_set_func_t)(hid_t prop_id, const char *name,
  size_t size, void *value);
  where the parameters to the callback function are:
  hid_t prop_id;      IN: The ID of the property list being modified.
  const char *name;   IN: The name of the property being modified.
  size_t size;        IN: The size of the property value
  void *new_value;    IN/OUT: The value being set for the property.

  The 'set' routine may modify the value to be set and those changes will be
  stored as the value of the property. If the 'set' routine returns a
  negative value, the new property value is not copied into the property and
  the property list set routine returns an error value.

  The 'get' callback is called before a value is retrieved from the
  property. H5P_prp_get_func_t is defined as:
  typedef herr_t (*H5P_prp_get_func_t)(hid_t prop_id, const char *name,
  size_t size, void *value);
  where the parameters to the callback function are:
  hid_t prop_id;      IN: The ID of the property list being queried.
  const char *name;   IN: The name of the property being queried.
  size_t size;        IN: The size of the property value
  void *value;        IN/OUT: The value being retrieved for the property.

  The 'get' routine may modify the value to be retrieved and those changes
  will be returned to the calling function. If the 'get' routine returns a
  negative value, the property value is returned and the property list get
  routine returns an error value.

  The 'delete' callback is called when a property is deleted from a
  property list. H5P_prp_delete_func_t is defined as:
  typedef herr_t (*H5P_prp_delete_func_t)(hid_t prop_id, const char *name,
  size_t size, void *value);
  where the parameters to the callback function are:
  hid_t prop_id;      IN: The ID of the property list the property is deleted from.
  const char *name;   IN: The name of the property being deleted.
  size_t size;        IN: The size of the property value
  void *value;        IN/OUT: The value of the property being deleted.

  The 'delete' routine may modify the value passed in, but the value is not
  used by the library when the 'delete' routine returns. If the
  'delete' routine returns a negative value, the property list deletion
  routine returns an error value but the property is still deleted.

  The 'copy' callback is called when a property list with this
  property is copied. H5P_prp_copy_func_t is defined as:
  typedef herr_t (*H5P_prp_copy_func_t)(const char *name, size_t size,
  void *value);
  where the parameters to the callback function are:
  const char *name;   IN: The name of the property being copied.
  size_t size;        IN: The size of the property value
  void *value;        IN: The value of the property being copied. The 'copy' routine may modify the value to be copied and those changes will be
  stored as the value of the property.

  If the 'copy' routine returns a
  negative value, the new property value is not copied into the property and
  the property list copy routine returns an error value.

  The 'compare' callback is called when a property list with this
  property is compared to another property list. H5P_prp_compare_func_t is
  defined as:
  typedef int (*H5P_prp_compare_func_t)( void *value1, void *value2,
  size_t size);
  where the parameters to the callback function are:
  const void *value1; IN: The value of the first property being compared.
  const void *value2; IN: The value of the second property being compared.
  size_t size;        IN: The size of the property value
  The 'compare' routine may not modify the values to be compared.

  The
  'compare' routine should return a positive value if VALUE1 is greater than
  VALUE2, a negative value if VALUE2 is greater than VALUE1 and zero if VALUE1
  and VALUE2 are equal.

  The 'close' callback is called when a property list with this
  property is being destroyed. H5P_prp_close_func_t is defined as:
  typedef herr_t (*H5P_prp_close_func_t)(const char *name, size_t size,
  void *value);
  where the parameters to the callback function are:
  const char *name;   IN: The name of the property being closed.
  size_t size;        IN: The size of the property value
  void *value;        IN: The value of the property being closed. The 'close' routine may modify the value passed in, but the value is not
  used by the library when the 'close' routine returns.

  If the
  'close' routine returns a negative value, the property list close
  routine returns an error value but the property list is still closed.

  GLOBAL VARIABLES
  COMMENTS, BUGS, ASSUMPTIONS
  The 'set' callback function may be useful to range check the value being
  set for the property or may perform some transformation/translation of the
  value set.  The 'get' callback would then [probably] reverse the
  transformation, etc.  A single 'get' or 'set' callback could handle
  multiple properties by performing different actions based on the property
  name or other properties in the property list.

  There is no 'create' callback routine for temporary property list
  objects, the initial value is assumed to have any necessary setup already
  performed on it.

  I would like to say "the property list is not closed" when a 'close'
  routine fails, but I don't think that's possible due to other properties in
  the list being successfully closed & removed from the property list.  I
  suppose that it would be possible to just remove the properties which have
  successful 'close' callbacks, but I'm not happy with the ramifications
  of a mangled, un-closable property list hanging around...  Any comments? -QAK

  EXAMPLES
  REVISION LOG
  --------------------------------------------------------------------------

  since: 1.8.0

  </details>

  **C implementation:** [H5P.c:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=en#line-585)

  Source: [H5P.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=en#line-445) · [H5Ppublic.h:1300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-1300) · [LMX adapter: document.lm2:51440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51440)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a55eb56463967b6d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pisa_class`](../../docs/core_catalog/bindings/document.lm2#L43574)

  plist_id is a member of the property list class pclass_id.

  **Call shape [`H5Pisa_class`](../../docs/core_catalog/bindings/document.lm2#L43574):**

  ```lm2
  document\hdf5\hdf5\H5Pisa_class(input_plist_id input_pclass_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  --------------------------------------------------------------------------
  NAME
  H5Pisa_class
  PURPOSE
  Routine to query whether a property list is a certain class
  USAGE
  hid_t H5Pisa_class(plist_id, pclass_id)
  hid_t plist_id;         IN: Property list to query
  hid_t pclass_id;        IN: Property class to query
  RETURNS
  Success: true (1) or false (0)
  Failure: negative
  DESCRIPTION
  This routine queries whether a property list is a member of the property
  list class.

  GLOBAL VARIABLES
  COMMENTS, BUGS, ASSUMPTIONS
  What about returning a value indicating that the property class is further
  up the class hierarchy?
  EXAMPLES
  REVISION LOG
  --------------------------------------------------------------------------

  see: H5Pcreate()

  since: 1.6.0

  </details>

  **C implementation:** [H5P.c:1062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=en#line-1062)

  Source: [H5P.c:1038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=en#line-1038) · [H5Ppublic.h:1550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-1550) · [LMX adapter: document.lm2:43567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43567)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6b933bb69fb85e3e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Piterate`](../../docs/core_catalog/bindings/document.lm2#L54860)

  H5Piterate() iterates over the properties in the property object specified in `id`, which may be either a property list or a property class, performing a specified operation on each property in turn.

  **Result:** On success: the return value of the last call to `iter_func` if
  it was non-zero; zero if all properties have been processed.
  On Failure, a negative value

  **Call shape [`H5Piterate`](../../docs/core_catalog/bindings/document.lm2#L54860):**

  ```lm2
  document\hdf5\hdf5\H5Piterate(input_id input_idx input_iter_func input_iter_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  For each property in the object, `iter_func` and the
  additional information specified below are passed to the
  #H5P_iterate_t operator function.

  The iteration begins with the `idx`-th property in the
  object; the next element to be processed by the operator
  is returned in `idx.` If `idx` is NULL, the iterator
  starts at the first property; since no stopping point is
  returned in this case, the iterator cannot be restarted if
  one of the calls to its operator returns non-zero.

  The operation `iter_func` receives the property list or class
  identifier for the object being iterated over, `id`, the
  name of the current property within the object, `name`,
  and the pointer to the operator data passed in to H5Piterate(),
  iter_data.

  --------------------------------------------------------------------------
  NAME
  H5Piterate
  PURPOSE
  Routine to iterate over the properties in a property list or class
  USAGE
  int H5Piterate(pclass_id, idx, iter_func, iter_data)
  hid_t id;                   IN: ID of property object to iterate over
  int *idx;                   IN/OUT: Index of the property to begin with
  H5P_iterate_t iter_func;    IN: Function pointer to function to be
  called with each property iterated over.
  void *iter_data;            IN/OUT: Pointer to iteration data from user
  RETURNS
  Success: Returns the return value of the last call to ITER_FUNC if it was
  non-zero, or zero if all properties have been processed.

  Failure: negative value
  DESCRIPTION
  This routine iterates over the properties in the property object specified
  with ID. The properties in both property lists and classes may be iterated
  over with this function. For each property in the object, the ITER_DATA and
  some additional information, specified below, are passed to the ITER_FUNC
  function.

  The iteration begins with the IDX property in the object and the
  next element to be processed by the operator is returned in IDX. If IDX is
  NULL, then the iterator starts at the first property; since no stopping point
  is returned in this case, the iterator cannot be restarted if one of the calls
  to its operator returns non-zero. The IDX value is 0-based (ie. to start at
  the "first" property, the IDX value should be 0).

  The prototype for H5P_iterate_t is:
  typedef herr_t (*H5P_iterate_t)(hid_t id, const char *name, void *iter_data);
  The operation receives the property list or class identifier for the object
  being iterated over, ID, the name of the current property within the object,
  NAME, and the pointer to the operator data passed in to H5Piterate, ITER_DATA.

  The return values from an operator are:
  Zero causes the iterator to continue, returning zero when all properties
  have been processed.
  Positive causes the iterator to immediately return that positive value,
  indicating short-circuit success. The iterator can be restarted at the
  index of the next property.
  Negative causes the iterator to immediately return that value, indicating
  failure. The iterator can be restarted at the index of the next
  property.

  H5Piterate assumes that the properties in the object identified by ID remains
  unchanged through the iteration.  If the membership changes during the
  iteration, the function's behavior is undefined.

  GLOBAL VARIABLES
  COMMENTS, BUGS, ASSUMPTIONS
  EXAMPLES
  REVISION LOG
  --------------------------------------------------------------------------

  warning: H5Piterate() assumes that the properties in the object
  identified by `id` remain unchanged through the iteration.
  If the membership changes during the iteration, the function's
  behavior is undefined.

  since: 1.4.0

  </details>

  **C implementation:** [H5P.c:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=en#line-1175)

  Source: [H5P.c:1121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=en#line-1121) · [H5Ppublic.h:1570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-1570) · [LMX adapter: document.lm2:54845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54845)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c2cc27f121e395c3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pregister1`](../../docs/core_catalog/bindings/document.lm2#L51397)

  Function prototypes

  **Call shape [`H5Pregister1`](../../docs/core_catalog/bindings/document.lm2#L51397):**

  ```lm2
  document\hdf5\hdf5\H5Pregister1(input_cls_id input_name input_size input_def_value input_prp_create input_prp_set input_prp_get input_prp_del input_prp_copy input_prp_close)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  --------------------------------------------------------------------------
  NAME
  H5Pregister1
  PURPOSE
  Routine to register a new property in a property list class.

  USAGE
  herr_t H5Pregister1(class, name, size, default, prp_create, prp_set, prp_get, prp_close)
  hid_t class;            IN: Property list class to close
  const char *name;       IN: Name of property to register
  size_t size;            IN: Size of property in bytes
  void *def_value;        IN: Pointer to buffer containing default value
  for property in newly created property lists
  H5P_prp_create_func_t prp_create;   IN: Function pointer to property
  creation callback
  H5P_prp_set_func_t prp_set; IN: Function pointer to property set callback
  H5P_prp_get_func_t prp_get; IN: Function pointer to property get callback
  H5P_prp_delete_func_t prp_delete; IN: Function pointer to property delete callback
  H5P_prp_copy_func_t prp_copy; IN: Function pointer to property copy callback
  H5P_prp_close_func_t prp_close; IN: Function pointer to property close
  callback
  RETURNS
  Returns non-negative on success, negative on failure.

  DESCRIPTION
  Registers a new property with a property list class. The property will
  exist in all property list objects of that class after this routine is
  finished. The name of the property must not already exist.

  The default
  property value must be provided and all new property lists created with this
  property will have the property value set to the default provided. Any of
  the callback routines may be set to NULL if they are not needed.

  Zero-sized properties are allowed and do not store any data in the
  property list.  These may be used as flags to indicate the presence or
  absence of a particular piece of information.  The 'default' pointer for a
  zero-sized property may be set to NULL.  The property 'create' & 'close'
  callbacks are called for zero-sized properties, but the 'set' and 'get'
  callbacks are never called.

  The 'create' callback is called when a new property list with this
  property is being created.

  H5P_prp_create_func_t is defined as:
  typedef herr_t (*H5P_prp_create_func_t)(hid_t prop_id, const char *name,
  size_t size, void *initial_value);
  where the parameters to the callback function are:
  hid_t prop_id;      IN: The ID of the property list being created.
  const char *name;   IN: The name of the property being modified.
  size_t size;        IN: The size of the property value
  void *initial_value; IN/OUT: The initial value for the property being created.
  (The 'default' value passed to H5Pregister1)
  The 'create' routine may modify the value to be set and those changes will
  be stored as the initial value of the property.

  If the 'create' routine
  returns a negative value, the new property value is not copied into the
  property and the property list creation routine returns an error value.

  The 'set' callback is called before a new value is copied into the
  property. H5P_prp_set_func_t is defined as:
  typedef herr_t (*H5P_prp_set_func_t)(hid_t prop_id, const char *name,
  size_t size, void *value);
  where the parameters to the callback function are:
  hid_t prop_id;      IN: The ID of the property list being modified.
  const char *name;   IN: The name of the property being modified.
  size_t size;        IN: The size of the property value
  void *new_value;    IN/OUT: The value being set for the property.

  The 'set' routine may modify the value to be set and those changes will be
  stored as the value of the property. If the 'set' routine returns a
  negative value, the new property value is not copied into the property and
  the property list set routine returns an error value.

  The 'get' callback is called before a value is retrieved from the
  property. H5P_prp_get_func_t is defined as:
  typedef herr_t (*H5P_prp_get_func_t)(hid_t prop_id, const char *name,
  size_t size, void *value);
  where the parameters to the callback function are:
  hid_t prop_id;      IN: The ID of the property list being queried.
  const char *name;   IN: The name of the property being queried.
  size_t size;        IN: The size of the property value
  void *value;        IN/OUT: The value being retrieved for the property.

  The 'get' routine may modify the value to be retrieved and those changes
  will be returned to the calling function. If the 'get' routine returns a
  negative value, the property value is returned and the property list get
  routine returns an error value.

  The 'delete' callback is called when a property is deleted from a
  property list. H5P_prp_delete_func_t is defined as:
  typedef herr_t (*H5P_prp_delete_func_t)(hid_t prop_id, const char *name,
  size_t size, void *value);
  where the parameters to the callback function are:
  hid_t prop_id;      IN: The ID of the property list the property is deleted from.
  const char *name;   IN: The name of the property being deleted.
  size_t size;        IN: The size of the property value
  void *value;        IN/OUT: The value of the property being deleted.

  The 'delete' routine may modify the value passed in, but the value is not
  used by the library when the 'delete' routine returns. If the
  'delete' routine returns a negative value, the property list deletion
  routine returns an error value but the property is still deleted.

  The 'copy' callback is called when a property list with this
  property is copied. H5P_prp_copy_func_t is defined as:
  typedef herr_t (*H5P_prp_copy_func_t)(const char *name, size_t size,
  void *value);
  where the parameters to the callback function are:
  const char *name;   IN: The name of the property being copied.
  size_t size;        IN: The size of the property value
  void *value;        IN: The value of the property being copied. The 'copy' routine may modify the value to be copied and those changes will be
  stored as the value of the property.

  If the 'copy' routine returns a
  negative value, the new property value is not copied into the property and
  the property list copy routine returns an error value.

  The 'close' callback is called when a property list with this
  property is being destroyed. H5P_prp_close_func_t is defined as:
  typedef herr_t (*H5P_prp_close_func_t)(const char *name, size_t size,
  void *value);
  where the parameters to the callback function are:
  const char *name;   IN: The name of the property being closed.
  size_t size;        IN: The size of the property value
  void *value;        IN: The value of the property being closed. The 'close' routine may modify the value passed in, but the value is not
  used by the library when the 'close' routine returns.

  If the
  'close' routine returns a negative value, the property list close
  routine returns an error value but the property list is still closed.

  GLOBAL VARIABLES
  COMMENTS, BUGS, ASSUMPTIONS
  The 'set' callback function may be useful to range check the value being
  set for the property or may perform some transformation/translation of the
  value set.  The 'get' callback would then [probably] reverse the
  transformation, etc.  A single 'get' or 'set' callback could handle
  multiple properties by performing different actions based on the property
  name or other properties in the property list.

  I would like to say "the property list is not closed" when a 'close'
  routine fails, but I don't think that's possible due to other properties in
  the list being successfully closed & removed from the property list.  I
  suppose that it would be possible to just remove the properties which have
  successful 'close' callbacks, but I'm not happy with the ramifications
  of a mangled, un-closable property list hanging around...  Any comments? -QAK

  EXAMPLES
  REVISION LOG
  --------------------------------------------------------------------------

  </details>

  **C implementation:** [H5Pdeprec.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdeprec.c&lang=en#line-212)

  Source: [H5Pdeprec.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdeprec.c&lang=en#line-72) · [H5Ppublic.h:10259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-10259) · [LMX adapter: document.lm2:51372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51372)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4f521d758ef12f2e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pregister2`](../../docs/core_catalog/bindings/document.lm2#L51435)

  H5Pregister2() registers a new property with a property list class. The `cls_id` identifier can be obtained by calling H5Pcreate_class(). The property will exist in all property list objects of `cl_id` created after this routine finishes. The name of the property must not already exist, or this routine will fail. The default property value must be provided and all new property lists created with this property will have the property value set to the default value. Any of the callback routines may be set to NULL if they are not needed.

  **Result:** \herr_t

  **Call shape [`H5Pregister2`](../../docs/core_catalog/bindings/document.lm2#L51435):**

  ```lm2
  document\hdf5\hdf5\H5Pregister2(input_cls_id input_name input_size input_def_value input_create input_set input_get input_prp_del input_copy input_compare input_close)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Zero-sized properties are allowed and do not store any data in
  the property list. These may be used as flags to indicate the
  presence or absence of a particular piece of information. The
  default pointer for a zero-sized property may be set to NULL.
  The property `create` and `close` callbacks are called for
  zero-sized properties, but the `set` and `get` callbacks are
  never called.

  The `create` routine is called when a new property list with
  this property is being created. The #H5P_prp_create_func_t
  callback function is defined as follows:

  this H5P_prp_cb1_t_snip

  The parameters to this callback function are defined as follows:

  <table>
  <tr>
  <td>\TText{const char * name}</td>
  <td>IN: The name of the property being modified</td>
  </tr>
  <tr>
  <td>\TText{size_t size}</td>
  <td>IN: The size of the property in bytes</td>
  </tr>
  <tr>
  <td>\TText{void * value}</td>
  <td>IN/OUT: The default value for the property being created,
  which will be passed to H5Pregister2()</td>
  </tr>
  </table>

  The `create` routine may modify the value to be set and those
  changes will be stored as the initial value of the property.
  If the `create` routine returns a negative value, the new
  property value is not copied into the property and the
  create routine returns an error value.

  The `set` routine is called before a new value is copied into
  the property. The #H5P_prp_set_func_t callback function is defined
  as follows:

  this H5P_prp_cb2_t_snip

  The parameters to this callback function are defined as follows:

  <table>
  <tr>
  <td>`hid_t` `prop_id`</td>
  <td>IN: The identifier of the property list being modified</td>
  </tr>
  <tr>
  <td>\TText{const char * name}</td>
  <td>IN: The name of the property being modified</td>
  </tr>
  <tr>
  <td>\TText{size_t size}</td>
  <td>IN: The size of the property in bytes</td>
  </tr>
  <tr>
  <td>\TText{void *value}</td>
  <td>IN/OUT: Pointer to new value pointer for the property
  being modified</td>
  </tr>
  </table>

  The `set` routine may modify the value pointer to be set and
  those changes will be used when setting the property's value.
  If the `set` routine returns a negative value, the new property
  value is not copied into the property and the `set` routine
  returns an error value. The `set` routine will not be called
  for the initial value; only the `create` routine will be called.

  Note: The `set` callback function may be useful to range
  check the value being set for the property or may perform some
  transformation or translation of the value set. The `get`
  callback would then reverse the transformation or translation.
  A single `get` or `set` callback could handle multiple
  properties by performing different actions based on the property
  name or other properties in the property list.

  The `get` routine is called when a value is retrieved from a
  property value. The #H5P_prp_get_func_t callback function is
  defined as follows:

  this H5P_prp_cb2_t_snip

  The parameters to the callback function are defined as follows:

  <table>
  <tr>
  <td>`hid_t` `prop_id`</td>
  <td>IN: The identifier of the property list being
  queried</td>
  </tr>
  <tr>
  <td>\TText{const char * name}</td>
  <td>IN: The name of the property being queried</td>
  </tr>
  <tr>
  <td>\TText{size_t size}</td>
  <td>IN: The size of the property in bytes</td>
  </tr>
  <tr>
  <td>\TText{void * value}</td>
  <td>IN/OUT: The value of the property being returned</td>
  </tr>
  </table>

  The `get` routine may modify the value to be returned from the
  query and those changes will be returned to the calling routine.
  If the `set` routine returns a negative value, the query
  routine returns an error value.

  The `prp_del` routine is called when a property is being
  deleted from a property list. The #H5P_prp_delete_func_t
  callback function is defined as follows:

  this H5P_prp_cb2_t_snip

  The parameters to the callback function are defined as follows:

  <table>
  <tr>
  <td>`hid_t` `prop_id`</td>
  <td>IN: The identifier of the property list the property is
  being deleted from</td>
  </tr>
  <tr>
  <td>\TText{const char * name}</td>
  <td>IN: The name of the property in the list</td>
  </tr>
  <tr>
  <td>\TText{size_t size}</td>
  <td>IN: The size of the property in bytes</td>
  </tr>
  <tr>
  <td>\TText{void * value}</td>
  <td>IN: The value for the property being deleted</td>
  </tr>
  </table>

  The `prp_del` routine may modify the value passed in, but the
  value is not used by the library when the `prp_del` routine
  returns. If the `prp_del` routine returns a negative value,
  the property list  delete routine returns an error value but
  the property is still deleted.

  The `copy` routine is called when a new property list with
  this property is being created through a `copy` operation.
  The #H5P_prp_copy_func_t callback function is defined as follows:

  this H5P_prp_cb1_t_snip

  The parameters to the callback function are defined as follows:

  <table>
  <tr>
  <td>\TText{const char * name}</td>
  <td>IN: The name of the property being copied</td>
  </tr>
  <tr>
  <td>\TText{size_t size}</td>
  <td>IN: The size of the property in bytes</td>
  </tr>
  <tr>
  <td>\TText{void * value}</td>
  <td>IN/OUT: The value for the property being copied</td>
  </tr>
  </table>

  The `copy` routine may modify the value to be set and those
  changes will be stored as the new value of the property. If
  the `copy` routine returns a negative value, the new
  property value is not copied into the property and the `copy`
  routine returns an error value.

  The `compare` routine is called when a property list with this
  property is compared to another property list with the same
  property. The #H5P_prp_compare_func_t callback function is
  defined as follows:

  this H5P_prp_compare_func_t_snip

  The parameters to the callback function are defined as follows:

  <table>
  <tr>
  <td>\TText{const void * value1}</td>
  <td>IN: The value of the first property to compare</td>
  </tr>
  <tr>
  <td>\TText{const void * value2}</td>
  <td>IN: The value of the second property to compare</td>
  </tr>
  <tr>
  <td>\TText{size_t size}</td>
  <td>IN: The size of the property in bytes</td>
  </tr>
  </table>

  The `compare` routine may not modify the values. The `compare`
  routine should return a positive value if `value1` is greater
  than `value2`, a negative value if `value2` is greater than
  value1 and zero if `value1` and `value2` are equal.

  The `close` routine is called when a property list with this
  property is being closed. The #H5P_prp_close_func_t callback
  function is defined as follows:

  this H5P_prp_cb1_t_snip

  The parameters to the callback function are defined as follows:

  <table>
  <tr>
  <td>\TText{const char * name}</td>
  <td>IN: The name of the property in the list</td>
  </tr>
  <tr>
  <td>\TText{size_t size}</td>
  <td>IN: The size of the property in bytes</td>
  </tr>
  <tr>
  <td>\TText{void * value}</td>
  <td>IN: The value for the property being closed</td>
  </tr>
  </table>

  The `close` routine may modify the value passed in, but the
  value is not used by the library when the `close` routine returns.
  If the `close` routine returns a negative value, the property
  list close routine returns an error value but the property list is
  still closed.

  --------------------------------------------------------------------------
  NAME
  H5Pregister2
  PURPOSE
  Routine to register a new property in a property list class.

  USAGE
  herr_t H5Pregister2(class, name, size, default, prp_create, prp_set, prp_get, prp_close)
  hid_t class;            IN: Property list class to close
  const char *name;       IN: Name of property to register
  size_t size;            IN: Size of property in bytes
  void *def_value;        IN: Pointer to buffer containing default value
  for property in newly created property lists
  H5P_prp_create_func_t prp_create;   IN: Function pointer to property
  creation callback
  H5P_prp_set_func_t prp_set; IN: Function pointer to property set callback
  H5P_prp_get_func_t prp_get; IN: Function pointer to property get callback
  H5P_prp_delete_func_t prp_delete; IN: Function pointer to property delete callback
  H5P_prp_copy_func_t prp_copy; IN: Function pointer to property copy callback
  H5P_prp_compare_func_t prp_cmp; IN: Function pointer to property compare callback
  H5P_prp_close_func_t prp_close; IN: Function pointer to property close
  callback
  RETURNS
  Returns non-negative on success, negative on failure.

  DESCRIPTION
  Registers a new property with a property list class. The property will
  exist in all property list objects of that class after this routine is
  finished. The name of the property must not already exist.

  The default
  property value must be provided and all new property lists created with this
  property will have the property value set to the default provided. Any of
  the callback routines may be set to NULL if they are not needed.

  Zero-sized properties are allowed and do not store any data in the
  property list.  These may be used as flags to indicate the presence or
  absence of a particular piece of information.  The 'default' pointer for a
  zero-sized property may be set to NULL.  The property 'create' & 'close'
  callbacks are called for zero-sized properties, but the 'set' and 'get'
  callbacks are never called.

  The 'create' callback is called when a new property list with this
  property is being created.

  H5P_prp_create_func_t is defined as:
  typedef herr_t (*H5P_prp_create_func_t)(hid_t prop_id, const char *name,
  size_t size, void *initial_value);
  where the parameters to the callback function are:
  hid_t prop_id;      IN: The ID of the property list being created.
  const char *name;   IN: The name of the property being modified.
  size_t size;        IN: The size of the property value
  void *initial_value; IN/OUT: The initial value for the property being created.
  (The 'default' value passed to H5Pregister2)
  The 'create' routine may modify the value to be set and those changes will
  be stored as the initial value of the property.

  If the 'create' routine
  returns a negative value, the new property value is not copied into the
  property and the property list creation routine returns an error value.

  The 'set' callback is called before a new value is copied into the
  property. H5P_prp_set_func_t is defined as:
  typedef herr_t (*H5P_prp_set_func_t)(hid_t prop_id, const char *name,
  size_t size, void *value);
  where the parameters to the callback function are:
  hid_t prop_id;      IN: The ID of the property list being modified.
  const char *name;   IN: The name of the property being modified.
  size_t size;        IN: The size of the property value
  void *new_value;    IN/OUT: The value being set for the property.

  The 'set' routine may modify the value to be set and those changes will be
  stored as the value of the property. If the 'set' routine returns a
  negative value, the new property value is not copied into the property and
  the property list set routine returns an error value.

  The 'get' callback is called before a value is retrieved from the
  property. H5P_prp_get_func_t is defined as:
  typedef herr_t (*H5P_prp_get_func_t)(hid_t prop_id, const char *name,
  size_t size, void *value);
  where the parameters to the callback function are:
  hid_t prop_id;      IN: The ID of the property list being queried.
  const char *name;   IN: The name of the property being queried.
  size_t size;        IN: The size of the property value
  void *value;        IN/OUT: The value being retrieved for the property.

  The 'get' routine may modify the value to be retrieved and those changes
  will be returned to the calling function. If the 'get' routine returns a
  negative value, the property value is returned and the property list get
  routine returns an error value.

  The 'delete' callback is called when a property is deleted from a
  property list. H5P_prp_delete_func_t is defined as:
  typedef herr_t (*H5P_prp_delete_func_t)(hid_t prop_id, const char *name,
  size_t size, void *value);
  where the parameters to the callback function are:
  hid_t prop_id;      IN: The ID of the property list the property is deleted from.
  const char *name;   IN: The name of the property being deleted.
  size_t size;        IN: The size of the property value
  void *value;        IN/OUT: The value of the property being deleted.

  The 'delete' routine may modify the value passed in, but the value is not
  used by the library when the 'delete' routine returns. If the
  'delete' routine returns a negative value, the property list deletion
  routine returns an error value but the property is still deleted.

  The 'copy' callback is called when a property list with this
  property is copied. H5P_prp_copy_func_t is defined as:
  typedef herr_t (*H5P_prp_copy_func_t)(const char *name, size_t size,
  void *value);
  where the parameters to the callback function are:
  const char *name;   IN: The name of the property being copied.
  size_t size;        IN: The size of the property value
  void *value;        IN: The value of the property being copied. The 'copy' routine may modify the value to be copied and those changes will be
  stored as the value of the property.

  If the 'copy' routine returns a
  negative value, the new property value is not copied into the property and
  the property list copy routine returns an error value.

  The 'compare' callback is called when a property list with this
  property is compared to another property list. H5P_prp_compare_func_t is
  defined as:
  typedef int (*H5P_prp_compare_func_t)( void *value1, void *value2,
  size_t size);
  where the parameters to the callback function are:
  const void *value1; IN: The value of the first property being compared.
  const void *value2; IN: The value of the second property being compared.
  size_t size;        IN: The size of the property value
  The 'compare' routine may not modify the values to be compared.

  The
  'compare' routine should return a positive value if VALUE1 is greater than
  VALUE2, a negative value if VALUE2 is greater than VALUE1 and zero if VALUE1
  and VALUE2 are equal.

  The 'close' callback is called when a property list with this
  property is being destroyed. H5P_prp_close_func_t is defined as:
  typedef herr_t (*H5P_prp_close_func_t)(const char *name, size_t size,
  void *value);
  where the parameters to the callback function are:
  const char *name;   IN: The name of the property being closed.
  size_t size;        IN: The size of the property value
  void *value;        IN: The value of the property being closed. The 'close' routine may modify the value passed in, but the value is not
  used by the library when the 'close' routine returns.

  If the
  'close' routine returns a negative value, the property list close
  routine returns an error value but the property list is still closed.

  GLOBAL VARIABLES
  COMMENTS, BUGS, ASSUMPTIONS
  The 'set' callback function may be useful to range check the value being
  set for the property or may perform some transformation/translation of the
  value set.  The 'get' callback would then [probably] reverse the
  transformation, etc.  A single 'get' or 'set' callback could handle
  multiple properties by performing different actions based on the property
  name or other properties in the property list.

  I would like to say "the property list is not closed" when a 'close'
  routine fails, but I don't think that's possible due to other properties in
  the list being successfully closed & removed from the property list.  I
  suppose that it would be possible to just remove the properties which have
  successful 'close' callbacks, but I'm not happy with the ramifications
  of a mangled, un-closable property list hanging around...  Any comments? -QAK

  EXAMPLES
  REVISION LOG
  --------------------------------------------------------------------------

  since: 1.8.0

  </details>

  **C implementation:** [H5P.c:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=en#line-402)

  Source: [H5P.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=en#line-247) · [H5Ppublic.h:1616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-1616) · [LMX adapter: document.lm2:51402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51402)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a855fb73e8b651c5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Premove`](../../docs/core_catalog/bindings/document.lm2#L48347)

  H5Premove() removes a property from a property list. Both properties which were in existence when the property list was created (i.e. properties registered with H5Pregister()) and properties added to the list after it was created (i.e. added with H5Pinsert1() may be removed from a property list. Properties do not need to be removed from a property list before the list itself is closed; they will be released automatically when H5Pclose() is called.

  **Result:** \herr_t

  **Call shape [`H5Premove`](../../docs/core_catalog/bindings/document.lm2#L48347):**

  ```lm2
  document\hdf5\hdf5\H5Premove(input_plist_id input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If a `close` callback exists for the removed property, it
  will be called before the property is released.

  --------------------------------------------------------------------------
  NAME
  H5Premove
  PURPOSE
  Routine to remove a property from a property list. USAGE
  herr_t H5Premove(plist_id, name)
  hid_t plist_id;         IN: Property list to modify
  const char *name;       IN: Name of property to remove
  RETURNS
  Returns non-negative on success, negative on failure. DESCRIPTION
  Removes a property from a property list.

  Both properties which were
  in existence when the property list was created (i.e. properties registered
  with H5Pregister2) and properties added to the list after it was created
  (i.e. added with H5Pinsert2) may be removed from a property list. Properties do not need to be removed a property list before the list itself
  is closed, they will be released automatically when H5Pclose is called. The 'close' callback for this property is called before the property is
  release, if the callback exists.

  GLOBAL VARIABLES
  COMMENTS, BUGS, ASSUMPTIONS
  EXAMPLES
  REVISION LOG
  --------------------------------------------------------------------------

  since: 1.4.0

  </details>

  **C implementation:** [H5P.c:1295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=en#line-1295)

  Source: [H5P.c:1268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=en#line-1268) · [H5Ppublic.h:1897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-1897) · [LMX adapter: document.lm2:48335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48335)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c638a7bb91872e43).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset`](../../docs/core_catalog/bindings/document.lm2#L50031)

  H5Pset() sets a new value for a property in a property list. If there is a `set` callback routine registered for this property, the `value` will be passed to that routine and any changes to the `value` will be used when setting the property value. The information pointed to by the `value` pointer (possibly modified by the `set` callback) is copied into the property list value and may be changed by the application making the H5Pset() call without affecting the property value.

  **Result:** \herr_t

  **Call shape [`H5Pset`](../../docs/core_catalog/bindings/document.lm2#L50031):**

  ```lm2
  document\hdf5\hdf5\H5Pset(input_plist_id input_name input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The property name must exist or this routine will fail.

  If the `set` callback routine returns an error, the property
  value will not be modified.

  This routine may not be called for zero-sized properties and
  will return an error in that case.

  --------------------------------------------------------------------------
  NAME
  H5Pset
  PURPOSE
  Routine to set a property's value in a property list. USAGE
  herr_t H5Pset(plist_id, name, value)
  hid_t plist_id;         IN: Property list to find property in
  const char *name;       IN: Name of property to set
  void *value;            IN: Pointer to the value for the property
  RETURNS
  Returns non-negative on success, negative on failure. DESCRIPTION
  Sets a new value for a property in a property list.

  The property name
  must exist or this routine will fail. If there is a 'set' callback routine
  registered for this property, the 'value' will be passed to that routine and
  any changes to the 'value' will be used when setting the property value. The information pointed at by the 'value' pointer (possibly modified by the
  'set' callback) is copied into the property list value and may be changed
  by the application making the H5Pset call without affecting the property
  value.

  If the 'set' callback routine returns an error, the property value will
  not be modified.  This routine may not be called for zero-sized properties
  and will return an error in that case.

  GLOBAL VARIABLES
  COMMENTS, BUGS, ASSUMPTIONS
  EXAMPLES
  REVISION LOG
  --------------------------------------------------------------------------

  since: 1.4.0

  </details>

  **C implementation:** [H5P.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=en#line-643)

  Source: [H5P.c:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=en#line-611) · [H5Ppublic.h:1923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-1923) · [LMX adapter: document.lm2:50018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50018)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0f4e2a8a24e54ba9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_dataset_io_hyperslab_selection`](../../docs/core_catalog/bindings/document.lm2#L56955)

  H5Pset_dataset_io_hyperslab_selection() is designed to be used in conjunction with using #H5S_PLIST for the file dataspace ID when making a call to H5Dread() or H5Dwrite(). When used with #H5S_PLIST, the selection created by one or more calls to this routine is used for determining which dataset elements to access.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_dataset_io_hyperslab_selection`](../../docs/core_catalog/bindings/document.lm2#L56955):**

  ```lm2
  document\hdf5\hdf5\H5Pset_dataset_io_hyperslab_selection(input_plist_id input_rank input_op input_start input_stride input_count input_block)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  rank is the dimensionality of the selection and determines
  the size of the `start`, `stride`, `count`, and `block` arrays.
  rank must be between 1 and #H5S_MAX_RANK, inclusive.

  The `op`, `start`, `stride`, `count`, and `block` parameters
  behave identically to their behavior for H5Sselect_hyperslab(),
  please see the documentation for that routine for details about
  their use.

  -------------------------------------------------------------------------
  Function:	H5Pset_dataset_io_hyperslab_selection

  Purpose:	H5Pset_dataset_io_hyperslab_selection() is designed to be used
  in conjunction with using H5S_PLIST for the file dataspace
  ID when making a call to H5Dread() or H5Dwrite().  When used
  with H5S_PLIST, the selection created by one or more calls to
  this routine is used for determining which dataset elements to
  access.

  'rank' is the dimensionality of the selection and determines
  the size of the 'start', 'stride', 'count', and 'block' arrays.
  'rank' must be between 1 and H5S_MAX_RANK, inclusive.

  The 'op', 'start', 'stride', 'count', and 'block' parameters
  behave identically to their behavior for H5Sselect_hyperslab(),
  please see the documentation for that routine for details about
  their use.

  since: 1.14.0

  </details>

  **C implementation:** [H5Pdxpl.c:2259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-2259)

  Source: [H5Pdxpl.c:2235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=en#line-2235) · [H5Ppublic.h:8535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-8535) · [LMX adapter: document.lm2:56936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56936)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1f3c06a85b8768a1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_evict_on_close`](../../docs/core_catalog/bindings/document.lm2#L52882)

  The library's metadata cache is fairly conservative about holding on to HDF5 object metadata(object headers, chunk index structures, etc.), which can cause the cache size to grow, resulting in memory pressure on an application or system. When enabled, the "evict on close" property will cause all metadata for an object to be evicted from the cache as long as metadata is not referenced by any other open object.

  **Result:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_evict_on_close`](../../docs/core_catalog/bindings/document.lm2#L52882):**

  ```lm2
  document\hdf5\hdf5\H5Pset_evict_on_close(input_fapl_id input_evict_on_close)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function only applies to file access property lists.

  The default library behavior is to not evict on object or file
  close.

  When applied to a file access property list, any subsequently opened
  object will inherit the "evict on close" property and will have
  its metadata evicted when the object is closed.

  -------------------------------------------------------------------------
  Function:    H5Pset_evict_on_close

  Purpose:     Sets the evict_on_close property value.

  When this property is set, closing an HDF5 object will
  cause the object's metadata cache entries to be flushed
  and evicted from the cache.

  Currently only implemented for datasets.

  since: 1.10.1

  </details>

  **C implementation:** [H5Pfapl.c:4929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-4929)

  Source: [H5Pfapl.c:4913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-4913) · [H5Ppublic.h:4542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-4542) · [LMX adapter: document.lm2:52870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52870)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_54e2d287a91b835f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_gc_references`](../../docs/core_catalog/bindings/document.lm2#L56632)

  H5Pset_gc_references() sets the flag for garbage collecting references for the file.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_gc_references`](../../docs/core_catalog/bindings/document.lm2#L56632):**

  ```lm2
  document\hdf5\hdf5\H5Pset_gc_references(input_fapl_id input_gc_ref)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Dataset region references and other reference types use space in an
  HDF5 file's global heap. If garbage collection is on and the user
  passes in an uninitialized value in a reference structure, the heap
  might get corrupted. When garbage collection is off, however, and
  the user reuses a reference, the previous heap block will be
  orphaned and not returned to the free heap space.

  When garbage collection is on, the user must initialize the
  reference structures to 0 or risk heap corruption.

  The default value for garbage collecting references is off.

  -------------------------------------------------------------------------
  Function:    H5Pset_gc_references

  Purpose:    Sets the flag for garbage collecting references for the file.
  Dataset region references (and other reference types
  probably) use space in the file heap.  If garbage collection
  is on and the user passes in an uninitialized value in a
  reference structure, the heap might get corrupted.  When
  garbage collection is off however and the user reuses a
  reference, the previous heap block will be orphaned and not
  returned to the free heap space.  When garbage collection is
  on, the user must initialize the reference structures to 0 or
  risk heap corruption.

  Default value for garbage collecting references is off, just
  to be on the safe side.

  since: 1.2.0

  </details>

  **C implementation:** [H5Pfapl.c:2421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-2421)

  Source: [H5Pfapl.c:2399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-2399) · [H5Ppublic.h:4907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-4907) · [LMX adapter: document.lm2:56622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56622)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3c1a5c86437aa535).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_map_iterate_hints`](../../docs/core_catalog/bindings/document.lm2#L56391)

  H5Pset_map_iterate_hints() adjusts the behavior of H5Miterate() when prefetching keys for iteration. The `key_prefetch_size` parameter specifies the number of keys to prefetch at a time during iteration. The `key_alloc_size` parameter specifies the initial size of the buffer allocated to hold these prefetched keys. If this buffer is too small it will be reallocated to a larger size, though this may result in an additional I/O.

  **Result:** \herr_t

  Non-negative on success/Negative on failure
  -------------------------------------------------------------------------

  **Call shape [`H5Pset_map_iterate_hints`](../../docs/core_catalog/bindings/document.lm2#L56391):**

  ```lm2
  document\hdf5\hdf5\H5Pset_map_iterate_hints(input_mapl_id input_key_prefetch_size input_key_alloc_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Pset_map_iterate_hints

  Purpose:     H5Pset_map_iterate_hints adjusts the behavior of
  H5Miterate when prefetching keys for iteration. The
  KEY_PREFETCH_SIZE parameter specifies the number of keys
  to prefetch at a time during iteration. The KEY_ALLOC_SIZE
  parameter specifies the initial size of the buffer
  allocated to hold these prefetched keys. If this buffer is
  too small it will be reallocated to a larger size, though
  this may result in an additional I/O.

  Move to DAOS VOL code? DSINC

  since: 1.12.0

  </details>

  **C implementation:** [H5Pmapl.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pmapl.c&lang=en#line-151)

  Source: [H5Pmapl.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pmapl.c&lang=en#line-133) · [H5Ppublic.h:9236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-9236) · [LMX adapter: document.lm2:56377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56377)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d7e9ec61045a2dda).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_mdc_config`](../../docs/core_catalog/bindings/document.lm2#L53153)

  The fields of the #H5AC_cache_config_t structure are shown below: H5ACpublic.h H5AC_cache_config_t_snip \click4more

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_mdc_config`](../../docs/core_catalog/bindings/document.lm2#L53153):**

  ```lm2
  document\hdf5\hdf5\H5Pset_mdc_config(input_plist_id input_config_ptr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Pset_mdc_config() attempts to set the initial metadata cache
  configuration to the supplied value.  It will fail if an invalid
  configuration is detected.  This configuration is used when the file
  is opened.

  See the overview of the metadata cache in the special topics section
  of the user manual for details on what is being configured. If you
  have not read and understood that documentation, you really should
  not be using this API call.

  -------------------------------------------------------------------------
  Function:    H5Pset_mdc_config

  Purpose:    Set the initial metadata cache resize configuration in the
  target FAPL.

  since: 1.8.0

  </details>

  **C implementation:** [H5Pfapl.c:2326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-2326)

  Source: [H5Pfapl.c:2315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-2315) · [H5Ppublic.h:5148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-5148) · [LMX adapter: document.lm2:53131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53131)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e4de44b047b2c53c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_mdc_image_config`](../../docs/core_catalog/bindings/document.lm2#L53178)

  H5Pset_mdc_image_config() sets the metadata cache image option with configuration values specified by `config_ptr` for the file access property list specified in `plist_id.`

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_mdc_image_config`](../../docs/core_catalog/bindings/document.lm2#L53178):**

  ```lm2
  document\hdf5\hdf5\H5Pset_mdc_image_config(input_plist_id input_config_ptr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  #H5AC_cache_image_config_t is defined as follows:
  H5ACpublic.h H5AC_cache_image_config_t_snip
  \click4more

  Limitations: While it is an obvious error to request a cache image when
  opening the file read only, it is not in general possible to test for
  this error in the H5Pset_mdc_image_config() call. Rather than fail the
  subsequent file open, the library silently ignores the file image
  request in this case.\n It is also an error to request a cache image on
  a file that does not support superblock extension messages (i.e. a
  superblock version less than 2). As above, it is not always possible to
  detect this error in the H5Pset_mdc_image_config() call, and thus the
  request for a cache image will fail silently in this case as well.\n
  Creation of cache images is currently disabled in parallel -- as above,
  any request for a cache image in this context will fail silently.\n
  Files with cache images may be read in parallel applications, but note
  that the load of the cache image is a collective operation triggered by
  the first operation that accesses metadata after file open (or, if
  persistent free space managers are enabled, on the first allocation or
  deallocation of file space, or read of file space manager status,
  whichever comes first). Thus the parallel process may deadlock if any
  process does not participate in this access.\n
  In long sequences of file  closes and opens, infrequently accessed
  metadata can accumulate in the cache image to the point where the cost
  of storing and restoring this metadata exceeds the benefit of retaining
  frequently used metadata in the cache image. When implemented, the
  #H5AC_cache_image_config_t::entry_ageout should address this problem. In
  the interim, not requesting a cache image every n file close/open cycles
  may be an acceptable work around. The choice of `n` will be driven by
  application behavior, but \TText{n = 10} seems a good starting point.

  -------------------------------------------------------------------------
  Function:    H5Pset_mdc_image_config

  Purpose:    Set the initial metadata cache image configuration in the
  target FAPL.

  since: 1.10.1

  </details>

  **C implementation:** [H5Pfapl.c:2242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-2242)

  Source: [H5Pfapl.c:2231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-2231) · [H5Ppublic.h:5694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-5694) · [LMX adapter: document.lm2:53158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53158)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5ec7d8faea5c1417).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_mdc_log_options`](../../docs/core_catalog/bindings/document.lm2#L53042)

  The metadata cache is a central part of the HDF5 library through which all file metadata reads and writes take place. File metadata is normally invisible to the user and is used by the library for purposes such as locating and indexing data. File metadata should not be confused with user metadata, which consists of attributes created by users and attached to HDF5 objects such as datasets via H5A API calls.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_mdc_log_options`](../../docs/core_catalog/bindings/document.lm2#L53042):**

  ```lm2
  document\hdf5\hdf5\H5Pset_mdc_log_options(input_plist_id input_is_enabled input_location input_start_on_access)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Due to the complexity of the cache, a trace/logging feature has
  been created that can be used by HDF5 developers for debugging and
  performance analysis. The functions that control this functionality
  will normally be of use to a very limited number of developers
  outside of The HDF Group. The functions have been documented to
  help users create logs that can be sent with bug reports.

  Control of the log functionality is straightforward. Logging is
  enabled via the H5Pset_mdc_log_options() function,
  which will modify the file access property list used to open or
  create a file. This function has a flag that determines whether
  logging begins at file open or starts in a paused state. Log
  messages can then be controlled via the H5Fstart_mdc_logging()
  and H5Fstop_mdc_logging() function.

  H5Pget_mdc_log_options() can be used to examine a file access
  property list, and H5Fget_mdc_logging_status() will return the
  current state of the logging flags.

  The log format is described in [ Metadata Cache Logging ]
  (https://\DOCURL/advanced_topics/FineTuningMetadataCache.md).

  -------------------------------------------------------------------------
  Function:    H5Pset_mdc_log_options

  Purpose:    Set metadata cache log options.

  since: 1.10.0

  </details>

  **C implementation:** [H5Pfapl.c:4626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-4626)

  Source: [H5Pfapl.c:4616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-4616) · [H5Ppublic.h:5178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-5178) · [LMX adapter: document.lm2:53025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53025)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3c40b6c7b08087df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_mpi_params`](../../docs/core_catalog/bindings/document.lm2#L48049)

  H5Pset_mpi_params() sets the MPI communicator and info stored in the file access property list `fapl_id.`

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_mpi_params`](../../docs/core_catalog/bindings/document.lm2#L48049):**

  ```lm2
  document\hdf5\hdf5\H5Pset_mpi_params(input_fapl_id input_comm input_info)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Pset_mpi_params

  Purpose:     Set the MPI communicator and info

  since: 1.12.0

  </details>

  **C implementation:** [H5Pfapl.c:5325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-5325)

  Source: [H5Pfapl.c:5315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=en#line-5315) · [H5Ppublic.h:5675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-5675) · [LMX adapter: document.lm2:48025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48025)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f25e5294fc33ae8c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_nbit`](../../docs/core_catalog/bindings/document.lm2#L43662)

  1.8.8 Fortran subroutine introduced in this release.

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_nbit`](../../docs/core_catalog/bindings/document.lm2#L43662):**

  ```lm2
  document\hdf5\hdf5\H5Pset_nbit(input_plist_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Pset_nbit

  Purpose:     Sets nbit filter for a dataset creation property list

  since: 1.8.0

  </details>

  **C implementation:** [H5Pdcpl.c:2982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-2982)

  Source: [H5Pdcpl.c:2972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=en#line-2972) · [H5Ppublic.h:6810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-6810) · [LMX adapter: document.lm2:43620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43620)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_670a4e9e9dbdf158).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_obj_track_times`](../../docs/core_catalog/bindings/document.lm2#L53020)

  H5Pset_obj_track_times() sets a property in the object creation property list, `plist_id`, that governs the recording of times associated with an object.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Pset_obj_track_times`](../../docs/core_catalog/bindings/document.lm2#L53020):**

  ```lm2
  document\hdf5\hdf5\H5Pset_obj_track_times(input_plist_id input_track_times)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `track_times` is set to 1, time data will be recorded. If
  track_times is set to 0, time data will not be recorded.

  Time data can be retrieved with H5Oget_info(), which will
  return it in the #H5O_info_t struct.

  If times are not tracked, they will be reported as follows when queried:
  { 12:00 AM UDT, Jan. 1, 1970}

  That date and time are commonly used to represent the beginning of the UNIX epoch.

  -------------------------------------------------------------------------
  Function:    H5Pset_obj_track_times

  Purpose:     Set whether the birth, access, modification & change times for
  an object are stored.

  Birth time is the time the object was created.  Access time is
  the last time that metadata or raw data was read from this
  object.  Modification time is the last time the data for
  this object was changed (either writing raw data to a dataset
  or inserting/modifying/deleting a link in a group).  Change
  time is the last time the metadata for this object was written
  (adding/modifying/deleting an attribute on an object, extending
  the size of a dataset, etc).

  If these times are not tracked, they will be reported as
  12:00 AM UDT, Jan. 1, 1970 (i.e. 0 seconds past the UNIX
  epoch) when queried.

  since: 1.8.0

  </details>

  **C implementation:** [H5Pocpl.c:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=en#line-378)

  Source: [H5Pocpl.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=en#line-354) · [H5Ppublic.h:2805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-2805) · [LMX adapter: document.lm2:53009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53009)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b98e2440f807418d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Punregister`](../../docs/core_catalog/bindings/document.lm2#L48316)

  H5Punregister() removes a property from a property list class. Future property lists created of that class will not contain this property; existing property lists containing this property are not affected.

  **Result:** \herr_t

  **Call shape [`H5Punregister`](../../docs/core_catalog/bindings/document.lm2#L48316):**

  ```lm2
  document\hdf5\hdf5\H5Punregister(input_pclass_id input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  --------------------------------------------------------------------------
  NAME
  H5Punregister
  PURPOSE
  Routine to remove a property from a property list class. USAGE
  herr_t H5Punregister(pclass_id, name)
  hid_t pclass_id;         IN: Property list class to modify
  const char *name;       IN: Name of property to remove
  RETURNS
  Returns non-negative on success, negative on failure. DESCRIPTION
  Removes a property from a property list class.

  Future property lists
  created of that class will not contain this property. Existing property lists
  which still use the default value for this property will have this property removed. Existing property lists which have modified this property will not be affected.

  GLOBAL VARIABLES
  COMMENTS, BUGS, ASSUMPTIONS
  EXAMPLES
  REVISION LOG
  --------------------------------------------------------------------------

  since: 1.4.0

  </details>

  **C implementation:** [H5P.c:1414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=en#line-1414)

  Source: [H5P.c:1390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=en#line-1390) · [H5Ppublic.h:1955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=en#line-1955) · [LMX adapter: document.lm2:48306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48306)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_211a53ecf2b6fa72).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)
