# Spreadsheets

Spreadsheets — the libxls and XLSX I/O libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\sheet`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libxls | [Help](../../docs/core_catalog/bindings/knowledge_extra_libxls.help.lm2) · [Example](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L105073) | Read legacy XLS workbooks and interpret their formatting and cell data. |
| XLSX I/O | [Help](../../docs/core_catalog/bindings/xlsxio_xlsxio.help.lm2) · [Example](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L105661) | Reading and writing XLSX worksheets, rows and cells. |

## Contents

- [Cells and rows](#purpose-cells)
- [Worksheets and workbooks](#purpose-sheets)
- [Reading, writing and options](#purpose-files)

<a id="purpose-cells"></a>
## Cells and rows

A cell holds a value and format; a row contains cells. XLSX I/O reports one-based positions; XLS color and formatting information use separate helpers.

| Arguments | Meaning and use |
| --- | --- |
| `handle`, `sheethandle`, `pWS`, `pWB` | An open workbook, worksheet or sheet list; a name selects a sheet/file. Each handle is used with its own library’s operations. |
| `value`, `pvalue`, `cellRow`, `cell`, `row`, `col`, `cellCol`, `label` | Cell coordinates, value or label; pvalue receives read data. Width/height sets column/row dimensions in writing APIs. |

- [`document\sheet\xls_cell`](../../docs/core_catalog/bindings/document.lm2#L105299)

  **Call shape [`xls_cell`](../../docs/core_catalog/bindings/document.lm2#L105299):**

  ```lm2
  document\sheet\libxls\xls_cell(input_pWS input_cellRow input_cellCol)
  ```

  **C implementation:** [xls.c:1616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1616)

  Source: [xls.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-94) · [LMX adapter: document.lm2:105290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105290)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_1f58092a9bb2c740).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_getColor`](../../docs/core_catalog/bindings/document.lm2#L105156)

  **Call shape [`xls_getColor`](../../docs/core_catalog/bindings/document.lm2#L105156):**

  ```lm2
  document\sheet\libxls\xls_getColor(input_color input_def)
  ```

  **C implementation:** [xlstool.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-465)

  Source: [xlstool.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-46) · [LMX adapter: document.lm2:105149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105149)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_ae34785fdcd44863).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_getfcell`](../../docs/core_catalog/bindings/document.lm2#L105272)

  **Call shape [`xls_getfcell`](../../docs/core_catalog/bindings/document.lm2#L105272):**

  ```lm2
  document\sheet\libxls\xls_getfcell(input_pWB input_cell input_label)
  ```

  **C implementation:** [xlstool.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-650)

  Source: [xlstool.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-55) · [LMX adapter: document.lm2:105262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105262)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_6cfd47a35de98340).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_row`](../../docs/core_catalog/bindings/document.lm2#L105285)

  utility function

  **Call shape [`xls_row`](../../docs/core_catalog/bindings/document.lm2#L105285):**

  ```lm2
  document\sheet\libxls\xls_row(input_pWS input_cellRow)
  ```

  **C implementation:** [xls.c:1605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1605)

  Source: [xls.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-92) · [LMX adapter: document.lm2:105277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105277) · [xls.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-93) · [LMX adapter: document.lm2:105277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105277)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_57b635c37b2d674b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_showCell`](../../docs/core_catalog/bindings/document.lm2#L105345)

  **Call shape [`xls_showCell`](../../docs/core_catalog/bindings/document.lm2#L105345):**

  ```lm2
  document\sheet\libxls\xls_showCell(input_cell)
  ```

  **C implementation:** [xlstool.c:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-581)

  Source: [xlstool.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-51) · [LMX adapter: document.lm2:105341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105341)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_c7c4829f272a522e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_showColinfo`](../../docs/core_catalog/bindings/document.lm2#L105354)

  **Call shape [`xls_showColinfo`](../../docs/core_catalog/bindings/document.lm2#L105354):**

  ```lm2
  document\sheet\libxls\xls_showColinfo(input_col)
  ```

  **C implementation:** [xlstool.c:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-563)

  Source: [xlstool.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-50) · [LMX adapter: document.lm2:105350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105350)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_51680f100faddefa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_showROW`](../../docs/core_catalog/bindings/document.lm2#L105381)

  **Call shape [`xls_showROW`](../../docs/core_catalog/bindings/document.lm2#L105381):**

  ```lm2
  document\sheet\libxls\xls_showROW(input_row)
  ```

  **C implementation:** [xlstool.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-551)

  Source: [xlstool.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-49) · [LMX adapter: document.lm2:105377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105377)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_b1c61a26b91b3cbd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xlsxioread_sheet_last_column_index`](../../docs/core_catalog/bindings/document.lm2#L106166)

  get index of last column read from current row in worksheet (returns 0 if no column was read yet)

  **Call shape [`xlsxioread_sheet_last_column_index`](../../docs/core_catalog/bindings/document.lm2#L106166):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_last_column_index(input_sheethandle)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxioread_sheet_open()

  </details>

  **C implementation:** [xlsxio_read.c:1311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1311)

  Source: [xlsxio_read.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-235) · [LMX adapter: document.lm2:106160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106160) · [xlsxio_read.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-239) · [LMX adapter: document.lm2:106160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106160)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_85ce5360743d7f46).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheet_last_row_index`](../../docs/core_catalog/bindings/document.lm2#L106172)

  get index of last row read from worksheet (returns 0 if no row was read yet)

  **Call shape [`xlsxioread_sheet_last_row_index`](../../docs/core_catalog/bindings/document.lm2#L106172):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_last_row_index(input_sheethandle)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxioread_sheet_open()

  </details>

  **C implementation:** [xlsxio_read.c:1306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1306)

  Source: [xlsxio_read.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-229) · [LMX adapter: document.lm2:106160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106160) · [xlsxio_read.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-233) · [LMX adapter: document.lm2:106160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106160)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_cf1e0de7a69dedbd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheet_next_cell`](../../docs/core_catalog/bindings/document.lm2#L106204)

  get next cell from worksheet

  **Result:** value (caller must free the result using xlsxioread_free()) or NULL if no more cells are available in the current row

  **Call shape [`xlsxioread_sheet_next_cell`](../../docs/core_catalog/bindings/document.lm2#L106204):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_next_cell(input_sheethandle)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxioread_sheet_open()
  sa: xlsxioread_free()

  </details>

  **C implementation:** [xlsxio_read.c:1525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1525)

  Source: [xlsxio_read.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-270) · [LMX adapter: document.lm2:106196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106196) · [xlsxio_read.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-276) · [LMX adapter: document.lm2:106196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106196)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_c33f072b8320031d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheet_next_cell_datetime`](../../docs/core_catalog/bindings/document.lm2#L105943)

  get next cell from worksheet as date and time data

  **Result:** non-zero if a new cell was available in the current row

  **Call shape [`xlsxioread_sheet_next_cell_datetime`](../../docs/core_catalog/bindings/document.lm2#L105943):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_next_cell_datetime(input_sheethandle input_pvalue)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxioread_sheet_open()
  sa: xlsxioread_sheet_next_cell()

  </details>

  **C implementation:** [xlsxio_read.c:1634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1634)

  Source: [xlsxio_read.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-306) · [LMX adapter: document.lm2:105934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105934) · [xlsxio_read.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-313) · [LMX adapter: document.lm2:105934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105934)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_78083f17b8e27f2e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheet_next_cell_float`](../../docs/core_catalog/bindings/document.lm2#L105900)

  get next cell from worksheet as a floating point value

  **Result:** non-zero if a new cell was available in the current row

  **Call shape [`xlsxioread_sheet_next_cell_float`](../../docs/core_catalog/bindings/document.lm2#L105900):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_next_cell_float(input_sheethandle input_pvalue)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxioread_sheet_open()
  sa: xlsxioread_sheet_next_cell()

  </details>

  **C implementation:** [xlsxio_read.c:1623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1623)

  Source: [xlsxio_read.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-297) · [LMX adapter: document.lm2:105891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105891) · [xlsxio_read.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-304) · [LMX adapter: document.lm2:105891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105891)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_f6720120dacee81d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheet_next_cell_int`](../../docs/core_catalog/bindings/document.lm2#L105914)

  get next cell from worksheet as an integer

  **Result:** non-zero if a new cell was available in the current row

  **Call shape [`xlsxioread_sheet_next_cell_int`](../../docs/core_catalog/bindings/document.lm2#L105914):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_next_cell_int(input_sheethandle input_pvalue)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxioread_sheet_open()
  sa: xlsxioread_sheet_next_cell()

  </details>

  **C implementation:** [xlsxio_read.c:1607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1607)

  Source: [xlsxio_read.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-288) · [LMX adapter: document.lm2:105905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105905) · [xlsxio_read.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-295) · [LMX adapter: document.lm2:105905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105905)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_c91a313c73523c8a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheet_next_cell_string`](../../docs/core_catalog/bindings/document.lm2#L105929)

  get next cell from worksheet as a string

  **Result:** non-zero if a new cell was available in the current row

  **Call shape [`xlsxioread_sheet_next_cell_string`](../../docs/core_catalog/bindings/document.lm2#L105929):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_next_cell_string(input_sheethandle input_pvalue)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxioread_sheet_open()
  sa: xlsxioread_sheet_next_cell()
  sa: xlsxioread_free()

  </details>

  **C implementation:** [xlsxio_read.c:1595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1595)

  Source: [xlsxio_read.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-278) · [LMX adapter: document.lm2:105919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105919) · [xlsxio_read.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-286) · [LMX adapter: document.lm2:105919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105919)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_47be77d0787c74b8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheet_next_row`](../../docs/core_catalog/bindings/document.lm2#L106156)

  get next row from worksheet (to be called before each row)

  **Result:** non-zero if a new row is available

  **Call shape [`xlsxioread_sheet_next_row`](../../docs/core_catalog/bindings/document.lm2#L106156):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_next_row(input_sheethandle)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxioread_sheet_open()

  </details>

  **C implementation:** [xlsxio_read.c:1502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1502)

  Source: [xlsxio_read.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-263) · [LMX adapter: document.lm2:106149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106149) · [xlsxio_read.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-268) · [LMX adapter: document.lm2:106149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106149)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_93109e54cdf2bc27).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_add_cell_datetime`](../../docs/core_catalog/bindings/document.lm2#L106039)

  add a cell with date and time data

  **Call shape [`xlsxiowrite_add_cell_datetime`](../../docs/core_catalog/bindings/document.lm2#L106039):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_add_cell_datetime(input_handle input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxiowrite_next_row()

  </details>

  **C implementation:** [xlsxio_write.c:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-1054)

  Source: [xlsxio_write.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-147) · [LMX adapter: document.lm2:106031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106031) · [xlsxio_write.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-152) · [LMX adapter: document.lm2:106031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106031)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_a4b155b0a97fc12b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_add_cell_float`](../../docs/core_catalog/bindings/document.lm2#L105986)

  add a cell with floating point data

  **Call shape [`xlsxiowrite_add_cell_float`](../../docs/core_catalog/bindings/document.lm2#L105986):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_add_cell_float(input_handle input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxiowrite_next_row()

  </details>

  **C implementation:** [xlsxio_write.c:1049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-1049)

  Source: [xlsxio_write.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-140) · [LMX adapter: document.lm2:105978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105978) · [xlsxio_write.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-145) · [LMX adapter: document.lm2:105978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105978)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_a01ed746aff697cb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_add_cell_int`](../../docs/core_catalog/bindings/document.lm2#L105999)

  add a cell with integer data

  **Call shape [`xlsxiowrite_add_cell_int`](../../docs/core_catalog/bindings/document.lm2#L105999):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_add_cell_int(input_handle input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxiowrite_next_row()

  </details>

  **C implementation:** [xlsxio_write.c:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-1044)

  Source: [xlsxio_write.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-133) · [LMX adapter: document.lm2:105991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105991) · [xlsxio_write.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-138) · [LMX adapter: document.lm2:105991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105991)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_941cc99e6c74759c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

  <a id="scenario-more_data_xlsxio_cells"></a>
  **Write and read a numeric XLSX row**

  Create a Measures worksheet with two integers in its first row. Ending the row and closing the writer finishes the workbook before it is read.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/xlsxio_xlsxio.lm2"

  XlsxioCells:
      return: int
      run:
          document\sheet\xlsxio\xlsxiowriter: writer := document\sheet\xlsxiowrite_open("values.xlsx", "Measures")
          int64_t: first
          int64_t: second
          Standard\assert(writer != 0)
          document\sheet\xlsxiowrite_add_cell_int(writer, 12)
          document\sheet\xlsxiowrite_add_cell_int(writer, 30)
          document\sheet\xlsxiowrite_next_row(writer)
          Standard\assert(document\sheet\xlsxiowrite_close(writer) = 0)
          document\sheet\xlsxio\xlsxioreader: reader := document\sheet\xlsxioread_open("values.xlsx")
          Standard\assert(reader != 0)
          document\sheet\xlsxio\xlsxioreadersheet: worksheet := document\sheet\xlsxioread_sheet_open(reader, "Measures", XlsxioNative\XLSXIOREAD_SKIP_EMPTY_ROWS())
          Standard\assert(worksheet != 0 && document\sheet\xlsxioread_sheet_next_row(worksheet))
          Standard\assert(document\sheet\xlsxioread_sheet_next_cell_int(worksheet, @first) && first = 12)
          Standard\assert(document\sheet\xlsxioread_sheet_next_cell_int(worksheet, @second) && second = 30)
          Standard\assert(first + second = 42)
          document\sheet\xlsxioread_sheet_close(worksheet)
          document\sheet\xlsxioread_close(reader)
          Standard\assert(Standard\remove("values.xlsx") = 0)
          Standard\puts("XLSX Measures: 12 + 30 = 42")
          return: 0
  ```

  The sequential reader returns 12 and 30, summing to 42. Close the worksheet and workbook and remove the temporary XLSX.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_xlsxio_cells.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_xlsxio_cells.lm3&lang=en&ref=main#line-1)

- [`document\sheet\xlsxiowrite_add_cell_string`](../../docs/core_catalog/bindings/document.lm2#L105956)

  add a cell with string data

  **Call shape [`xlsxiowrite_add_cell_string`](../../docs/core_catalog/bindings/document.lm2#L105956):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_add_cell_string(input_handle input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxiowrite_next_row()

  </details>

  **C implementation:** [xlsxio_write.c:1032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-1032)

  Source: [xlsxio_write.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-126) · [LMX adapter: document.lm2:105948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105948) · [xlsxio_write.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-131) · [LMX adapter: document.lm2:105948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105948)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_b8cc93078719cbc4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_add_column`](../../docs/core_catalog/bindings/document.lm2#L105973)

  add a column cell

  **Call shape [`xlsxiowrite_add_column`](../../docs/core_catalog/bindings/document.lm2#L105973):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_add_column(input_handle input_name input_width)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxiowrite_next_row()
  sa: xlsxiowrite_set_detection_rows()

  </details>

  **C implementation:** [xlsxio_write.c:1015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-1015)

  Source: [xlsxio_write.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-114) · [LMX adapter: document.lm2:105961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105961) · [xlsxio_write.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-124) · [LMX adapter: document.lm2:105961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105961)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_ab90d0aeee5f2d07).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_next_row`](../../docs/core_catalog/bindings/document.lm2#L106268)

  mark the end of a row (next cell will start on a new row)

  **Call shape [`xlsxiowrite_next_row`](../../docs/core_catalog/bindings/document.lm2#L106268):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_next_row(input_handle)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Windows (And Mac Office 2011+):

  Unix Timestamp = (Excel Timestamp - 25569) * 86400
  Excel Timestamp = (Unix Timestamp / 86400) + 25569

  MAC OS X (pre Office 2011):

  Unix Timestamp = (Excel Timestamp - 24107) * 86400
  Excel Timestamp = (Unix Timestamp / 86400) + 24107

  sa: xlsxiowrite_add_cell_string()

  </details>

  **C implementation:** [xlsxio_write.c:1071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-1071)

  Source: [xlsxio_write.c:1059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-1059) · [xlsxio_write.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-154) · [LMX adapter: document.lm2:106262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106262)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_08dda6b982f5c8e4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_set_detection_rows`](../../docs/core_catalog/bindings/document.lm2#L106026)

  specify how many initial rows will be buffered in memory to determine column widths

  **Call shape [`xlsxiowrite_set_detection_rows`](../../docs/core_catalog/bindings/document.lm2#L106026):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_set_detection_rows(input_handle input_rows)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxiowrite_add_column()
  sa: xlsxiowrite_next_row()

  </details>

  **C implementation:** [xlsxio_write.c:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-998)

  Source: [xlsxio_write.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-97) · [LMX adapter: document.lm2:106017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106017) · [xlsxio_write.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-104) · [LMX adapter: document.lm2:106017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106017)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_9607109599d02be9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_set_row_height`](../../docs/core_catalog/bindings/document.lm2#L106013)

  specify the row height to use for the current and next rows

  **Call shape [`xlsxiowrite_set_row_height`](../../docs/core_catalog/bindings/document.lm2#L106013):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_set_row_height(input_handle input_height)
  ```

  <a id="worked-capi_4157a6593ace0f67"></a>
  **LMX example · `xlsxiowrite_set_row_height`**

  Call `xlsxiowrite_set_row_height` only after a settings change.

  ```lm2
  if: settingsChanged
      document\sheet\xlsxio\xlsxiowrite_set_row_height(handle height)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxiowrite_next_row()

  </details>

  **C implementation:** [xlsxio_write.c:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-1010)

  Source: [xlsxio_write.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-106) · [LMX adapter: document.lm2:106004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106004) · [xlsxio_write.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-112) · [LMX adapter: document.lm2:106004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106004)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_4157a6593ace0f67).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

<a id="example-capi_ae34785fdcd44863"></a>
### LMX example · `xls_getColor`

Read an XLS cell colour at palette index 8, using 0 as the fallback.

```lm2
PaletteColour:
    return: document\sheet\libxls\DWORD
    run:
        const: document\sheet\libxls\WORD: index := 8
        document\sheet\libxls\WORD: fallback := 0
        return: document\sheet\libxls\xls_getColor(index fallback)
```

In the standard palette index 8 denotes black, with red, green and blue all zero.

[`xls_getColor`](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_ae34785fdcd44863) · [Reference inputs](../../docs/core_catalog/bindings/knowledge_extra_libxls.help.lm2#L52) · [Call check](../../docs/core_catalog/bindings/knowledge_extra_libxls.help.lm2#L66)

**Practical examples**

- [Read cells from a legacy XLS workbook](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#scenario-more_data_xls_cells)

<a id="example-capi_85ce5360743d7f46"></a>
### LMX example · `xlsxioread_sheet_last_column_index`

Open an XLSX worksheet and read the first two populated cells, A1 and B1. Query the position before moving to the next row.

```lm2
CurrentColumn:
    document\sheet\xlsxio\xlsxioreadersheet: sheet
    return: document\sheet\xlsxio\DLL_EXPORT_XLSXIO_size_t
    run:
        return: document\sheet\xlsxio\xlsxioread_sheet_last_column_index(sheet)
```

Columns start at one. For B1 the function returns 2.

[`xlsxioread_sheet_last_column_index`](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_85ce5360743d7f46) · [Reference inputs](../../docs/core_catalog/bindings/xlsxio_xlsxio.help.lm2#L49) · [Call check](../../docs/core_catalog/bindings/xlsxio_xlsxio.help.lm2#L62)

**Practical examples**

- [Write and read a numeric XLSX row](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#scenario-more_data_xlsxio_cells)

<a id="purpose-sheets"></a>
## Worksheets and workbooks

A workbook contains sheets that can be listed and opened by name. Streaming reading advances through rows and cells; close a sheet before releasing its workbook.

| Arguments | Meaning and use |
| --- | --- |
| `handle`, `sheethandle`, `sheetlisthandle`, `pWB`, `pWS`, `sheetname` | An open workbook, worksheet or sheet list; a name selects a sheet/file. Each handle is used with its own library’s operations. |
| `callback`, `callbackdata`, `flags` | Row/cell callbacks with user state, an in-memory source and its length/encoding. OutError receives open/parse errors; freedata controls buffer ownership. |

- [`document\sheet\xls_getWorkSheet`](../../docs/core_catalog/bindings/document.lm2#L105257)

  **Call shape [`xls_getWorkSheet`](../../docs/core_catalog/bindings/document.lm2#L105257):**

  ```lm2
  document\sheet\libxls\xls_getWorkSheet(input_pWB input_num)
  ```

  **C implementation:** [xls.c:1445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1445)

  Source: [xls.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-86) · [LMX adapter: document.lm2:105249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105249)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_ebc55cf8cb3dc39b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_parseWorkSheet`](../../docs/core_catalog/bindings/document.lm2#L105457)

  **Call shape [`xls_parseWorkSheet`](../../docs/core_catalog/bindings/document.lm2#L105457):**

  ```lm2
  document\sheet\libxls\xls_parseWorkSheet(input_pWS)
  ```

  **C implementation:** [xls.c:1268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1268)

  Source: [xls.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-73) · [LMX adapter: document.lm2:105452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105452)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_3dc46c6009dda7cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xlsxioread_list_sheets`](../../docs/core_catalog/bindings/document.lm2#L105886)

  list worksheets in .xlsx file

  **Call shape [`xlsxioread_list_sheets`](../../docs/core_catalog/bindings/document.lm2#L105886):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_list_sheets(input_handle input_callback input_callbackdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  list all worksheets

  sa: xlsxioread_list_sheets_callback_fn

  </details>

  **C implementation:** [xlsxio_read.c:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-804)

  Source: [xlsxio_read.c:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-803) · [xlsxio_read.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-136) · [LMX adapter: document.lm2:105876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105876)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_e87ef7dcf5091c48).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheet_close`](../../docs/core_catalog/bindings/document.lm2#L106192)

  close worksheet

  **Call shape [`xlsxioread_sheet_close`](../../docs/core_catalog/bindings/document.lm2#L106192):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_close(input_sheethandle)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxioread_sheet_open()

  </details>

  **C implementation:** [xlsxio_read.c:1486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1486)

  Source: [xlsxio_read.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-257) · [LMX adapter: document.lm2:106186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106186) · [xlsxio_read.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-261) · [LMX adapter: document.lm2:106186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106186)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_d8589d412f9b74a6).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheet_flags`](../../docs/core_catalog/bindings/document.lm2#L106182)

  get flags used to open worksheet

  **Call shape [`xlsxioread_sheet_flags`](../../docs/core_catalog/bindings/document.lm2#L106182):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_flags(input_sheethandle)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxioread_sheet_open()

  </details>

  **C implementation:** [xlsxio_read.c:1316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1316)

  Source: [xlsxio_read.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-241) · [LMX adapter: document.lm2:106176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106176) · [xlsxio_read.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-245) · [LMX adapter: document.lm2:106176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106176)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_df3a4842457b8333).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheet_open`](../../docs/core_catalog/bindings/document.lm2#L105849)

  open worksheet

  **Result:** read handle for worksheet object or NULL in case of error

  **Call shape [`xlsxioread_sheet_open`](../../docs/core_catalog/bindings/document.lm2#L105849):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_open(input_handle input_sheetname input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxioread_sheet_close()
  sa: xlsxioread_open()

  </details>

  **C implementation:** [xlsxio_read.c:1471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1471)

  Source: [xlsxio_read.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-247) · [LMX adapter: document.lm2:105838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105838) · [xlsxio_read.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-255) · [LMX adapter: document.lm2:105838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105838)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_dba8273eb57c1e31).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheetlist_close`](../../docs/core_catalog/bindings/document.lm2#L106225)

  close worksheet

  **Call shape [`xlsxioread_sheetlist_close`](../../docs/core_catalog/bindings/document.lm2#L106225):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheetlist_close(input_sheetlisthandle)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxioread_sheetlist_open()

  </details>

  **C implementation:** [xlsxio_read.c:1439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1439)

  Source: [xlsxio_read.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-211) · [LMX adapter: document.lm2:106219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106219) · [xlsxio_read.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-215) · [LMX adapter: document.lm2:106219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106219)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_9d6dda828b04ad51).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheetlist_next`](../../docs/core_catalog/bindings/document.lm2#L106236)

  get next worksheet name

  **Result:** name of worksheet or NULL if no more worksheets are available

  **Call shape [`xlsxioread_sheetlist_next`](../../docs/core_catalog/bindings/document.lm2#L106236):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheetlist_next(input_sheetlisthandle)
  ```

  <a id="worked-capi_a10b1e417d45444b"></a>
  **LMX example · `xlsxioread_sheetlist_next`**

  Save the address returned by `xlsxioread_sheetlist_next` and check it before accessing the data.

  ```lm2
  @document\sheet\xlsxio\DLL_EXPORT_XLSXIO_const_XLSXIOCHAR: address := document\sheet\xlsxio\xlsxioread_sheetlist_next(sheetlisthandle)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxioread_sheetlist_open()

  </details>

  **C implementation:** [xlsxio_read.c:1456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1456)

  Source: [xlsxio_read.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-217) · [LMX adapter: document.lm2:106229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106229) · [xlsxio_read.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-222) · [LMX adapter: document.lm2:106229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106229)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_a10b1e417d45444b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheetlist_open`](../../docs/core_catalog/bindings/document.lm2#L106134)

  open list of worksheet names

  **Call shape [`xlsxioread_sheetlist_open`](../../docs/core_catalog/bindings/document.lm2#L106134):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheetlist_open(input_handle)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxioread_sheetlist_close()
  sa: xlsxioread_open()

  </details>

  **C implementation:** [xlsxio_read.c:1408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1408)

  Source: [xlsxio_read.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-204) · [LMX adapter: document.lm2:106128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106128) · [xlsxio_read.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-209) · [LMX adapter: document.lm2:106128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106128)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_18754a1dc848a110).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

<a id="purpose-files"></a>
## Reading, writing and options

Opening a workbook creates a reader or writer context. XLS and XLSX use different libraries; text helpers convert cell text and names to the required encoding.

| Arguments | Meaning and use |
| --- | --- |
| `pWB`, `handle`, `sheetname`, `filename`, `pWS`, `filehandle` | An open workbook, worksheet or sheet list; a name selects a sheet/file. Each handle is used with its own library’s operations. |
| `len`, `data`, `charset`, `outError`, `callbackdata`, `cell_callback`, `row_callback`, `handler` | Row/cell callbacks with user state, an in-memory source and its length/encoding. OutError receives open/parse errors; freedata controls buffer ownership. |

- [`document\sheet\codepage_decode`](../../docs/core_catalog/bindings/document.lm2#L105219)

  Convert BIFF5 string or compressed BIFF8 string to the encoding desired by the workbook. Returns a NUL-terminated string

  **Call shape [`codepage_decode`](../../docs/core_catalog/bindings/document.lm2#L105219):**

  ```lm2
  document\sheet\libxls\codepage_decode(input_s input_len input_pWB)
  ```

  **C implementation:** [xlstool.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-327)

  Source: [xlstool.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-325) · [xlstool.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-42) · [LMX adapter: document.lm2:105207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105207)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_f91225f3e3679465).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\get_string`](../../docs/core_catalog/bindings/document.lm2#L105202)

  Read and decode string

  **Call shape [`get_string`](../../docs/core_catalog/bindings/document.lm2#L105202):**

  ```lm2
  document\sheet\libxls\get_string(input_s input_len input_is2 input_pWB)
  ```

  **C implementation:** [xlstool.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-392)

  Source: [xlstool.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-391) · [xlstool.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-45) · [LMX adapter: document.lm2:105189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105189)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_4d6e3214891075f1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\transcode_utf16_to_utf8`](../../docs/core_catalog/bindings/document.lm2#L105184)

  Convert unicode string to UTF-8

  **Call shape [`transcode_utf16_to_utf8`](../../docs/core_catalog/bindings/document.lm2#L105184):**

  ```lm2
  document\sheet\libxls\transcode_utf16_to_utf8(input_s input_len)
  ```

  **C implementation:** [xlstool.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-353)

  Source: [xlstool.c:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-352) · [xlstool.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-44) · [LMX adapter: document.lm2:105176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105176)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_01b131cd2962fa7a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\unicode_decode`](../../docs/core_catalog/bindings/document.lm2#L105228)

  Convert unicode string to the encoding desired by the workbook

  **Call shape [`unicode_decode`](../../docs/core_catalog/bindings/document.lm2#L105228):**

  ```lm2
  document\sheet\libxls\unicode_decode(input_s input_len input_pWB)
  ```

  **C implementation:** [xlstool.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-361)

  Source: [xlstool.c:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-360) · [xlstool.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-43) · [LMX adapter: document.lm2:105207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105207)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_be2c6a85a71d6ef9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\verbose`](../../docs/core_catalog/bindings/document.lm2#L105336)

  Display string if in debug mode

  **Call shape [`verbose`](../../docs/core_catalog/bindings/document.lm2#L105336):**

  ```lm2
  document\sheet\libxls\verbose(input_str)
  ```

  **C implementation:** [xlstool.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-141)

  Source: [xlstool.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-140) · [xlstool.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-40) · [LMX adapter: document.lm2:105331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105331)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_7c4fafdf5f185b00).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls`](../../docs/core_catalog/bindings/document.lm2#L105144)

  **Call shape [`xls`](../../docs/core_catalog/bindings/document.lm2#L105144):**

  ```lm2
  document\sheet\libxls\xls(input_debug)
  ```

  **C implementation:** [xls.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-121)

  Source: [xls.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-69) · [LMX adapter: document.lm2:105139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105139)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_98e5bc973eafaddd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_close_WB`](../../docs/core_catalog/bindings/document.lm2#L105423)

  **Call shape [`xls_close_WB`](../../docs/core_catalog/bindings/document.lm2#L105423):**

  ```lm2
  document\sheet\libxls\xls_close_WB(input_pWB)
  ```

  **C implementation:** [xls.c:1629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1629)

  Source: [xls.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-80) · [LMX adapter: document.lm2:105418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105418)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_d67d553341954d94).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_close_WS`](../../docs/core_catalog/bindings/document.lm2#L105448)

  **Call shape [`xls_close_WS`](../../docs/core_catalog/bindings/document.lm2#L105448):**

  ```lm2
  document\sheet\libxls\xls_close_WS(input_pWS)
  ```

  **C implementation:** [xls.c:1708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1708)

  Source: [xls.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-87) · [LMX adapter: document.lm2:105444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105444)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_1821ddb66162cc4a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_close_summaryInfo`](../../docs/core_catalog/bindings/document.lm2#L105391)

  **Call shape [`xls_close_summaryInfo`](../../docs/core_catalog/bindings/document.lm2#L105391):**

  ```lm2
  document\sheet\libxls\xls_close_summaryInfo(input_pSI)
  ```

  **C implementation:** [xls.c:1775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1775)

  Source: [xls.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-90) · [LMX adapter: document.lm2:105386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105386)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_bea9aa3ea4ae67f0).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_getCSS`](../../docs/core_catalog/bindings/document.lm2#L105402)

  **Call shape [`xls_getCSS`](../../docs/core_catalog/bindings/document.lm2#L105402):**

  ```lm2
  document\sheet\libxls\xls_getCSS(input_pWB)
  ```

  **C implementation:** [xlstool.c:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-737)

  Source: [xlstool.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-56) · [LMX adapter: document.lm2:105396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105396)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_d84bf9d1ce5965e3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_getError`](../../docs/core_catalog/bindings/document.lm2#L105577)

  **Call shape [`xls_getError`](../../docs/core_catalog/bindings/document.lm2#L105577):**

  ```lm2
  document\sheet\libxls\xls_getError(input_code)
  ```

  **C implementation:** [xls.c:1738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1738)

  Source: [xls.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-67) · [LMX adapter: document.lm2:105572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105572)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_2cacd2a0f64e557d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_getVersion`](../../docs/core_catalog/bindings/document.lm2#L105308)

  **Call shape [`xls_getVersion`](../../docs/core_catalog/bindings/document.lm2#L105308):**

  ```lm2
  document\sheet\libxls\xls_getVersion()
  ```

  <a id="worked-capi_30011475b41714eb"></a>
  **LMX example · `xls_getVersion`**

  Save the address returned by `xls_getVersion` and check it before accessing the data.

  ```lm2
  const: @char: address := document\sheet\libxls\xls_getVersion()
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [xls.c:1733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1733)

  Source: [xls.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-66) · [LMX adapter: document.lm2:105303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105303)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_30011475b41714eb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_open`](../../docs/core_catalog/bindings/document.lm2#L105134)

  Historical API

  **Call shape [`xls_open`](../../docs/core_catalog/bindings/document.lm2#L105134):**

  ```lm2
  document\sheet\libxls\xls_open(input_file input_charset)
  ```

  **C implementation:** [xls.c:1574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1574)

  Source: [xls.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-82) · [LMX adapter: document.lm2:105126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105126) · [xls.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-83) · [LMX adapter: document.lm2:105126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105126)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_522df0bb30c79432).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_open_buffer`](../../docs/core_catalog/bindings/document.lm2#L105244)

  **Call shape [`xls_open_buffer`](../../docs/core_catalog/bindings/document.lm2#L105244):**

  ```lm2
  document\sheet\libxls\xls_open_buffer(input_data input_data_len input_charset input_outError)
  ```

  **C implementation:** [xls.c:1592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1592)

  Source: [xls.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-78) · [LMX adapter: document.lm2:105233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105233)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_fd9de24b3fa4b246).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

  <a id="scenario-more_data_xls_cells"></a>
  **Read cells from a legacy XLS workbook**

  Open a small embedded XLS from the library’s retained test fixtures and parse its first worksheet. Row and column numbers passed to xls_cell start at zero.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/knowledge_extra_libxls.lm2"
  include: "fixtures/more_data_xls_cells.lm3"

  XlsCells:
      return: int
      run:
          document\sheet\libxls\xls_error_t: error := XlsNative\LIBXLS_OK()
          @document\sheet\libxls\xlsWorkBook: book := document\sheet\xls_open_buffer(@XlsCellsFixture\bytes[0], 35840, "UTF-8", @error)
          Standard\assert(book != 0 && error = XlsNative\LIBXLS_OK() && book\sheets\count > 0)
          @document\sheet\libxls\xlsWorkSheet: worksheet := document\sheet\xls_getWorkSheet(book, 0)
          Standard\assert(worksheet != 0 && document\sheet\xls_parseWorkSheet(worksheet) = XlsNative\LIBXLS_OK())
          @document\sheet\libxls\xlsCell: first := document\sheet\xls_cell(worksheet, 0, 0)
          @document\sheet\libxls\xlsCell: eighth := document\sheet\xls_cell(worksheet, 0, 7)
          Standard\assert(first != 0 && first\str != 0 && Standard\strcmp(first\str, "a") = 0)
          Standard\assert(eighth != 0 && eighth\str != 0 && Standard\strcmp(eighth\str, "h") = 0)
          document\sheet\xls_close_WS(worksheet)
          document\sheet\xls_close_WB(book)
          Standard\puts("XLS cells: A1=a, H1=h")
          return: 0
  ```

  Check a in A1 and h in H1. Cell pointers belong to the worksheet: finish reading them before closing the worksheet and workbook.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_xls_cells.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_xls_cells.lm3&lang=en&ref=main#line-1)

- [`document\sheet\xls_open_file`](../../docs/core_catalog/bindings/document.lm2#L105171)

  Preferred API charset - convert 16bit strings within the spread sheet to this 8-bit encoding (UTF-8 default)

  **Call shape [`xls_open_file`](../../docs/core_catalog/bindings/document.lm2#L105171):**

  ```lm2
  document\sheet\libxls\xls_open_file(input_file input_charset input_outError)
  ```

  **C implementation:** [xls.c:1579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1579)

  Source: [xls.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-75) · [LMX adapter: document.lm2:105161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105161) · [xls.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-77) · [LMX adapter: document.lm2:105161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105161)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_c3173d4f986fb965).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_parseWorkBook`](../../docs/core_catalog/bindings/document.lm2#L105439)

  **Call shape [`xls_parseWorkBook`](../../docs/core_catalog/bindings/document.lm2#L105439):**

  ```lm2
  document\sheet\libxls\xls_parseWorkBook(input_pWB)
  ```

  **C implementation:** [xls.c:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-863)

  Source: [xls.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-72) · [LMX adapter: document.lm2:105433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105433)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_cb8934b986ec8584).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_set_formula_hander`](../../docs/core_catalog/bindings/document.lm2#L105596)

  **Call shape [`xls_set_formula_hander`](../../docs/core_catalog/bindings/document.lm2#L105596):**

  ```lm2
  document\sheet\libxls\xls_set_formula_hander(input_handler)
  ```

  **C implementation:** [xls.c:1912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1912)

  Source: [xls.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-70) · [LMX adapter: document.lm2:105592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105592)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_4a03f59f5356a653).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_showBOF`](../../docs/core_catalog/bindings/document.lm2#L105317)

  **Call shape [`xls_showBOF`](../../docs/core_catalog/bindings/document.lm2#L105317):**

  ```lm2
  document\sheet\libxls\xls_showBOF(input_bof)
  ```

  **C implementation:** [xlstool.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-513)

  Source: [xlstool.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-57) · [LMX adapter: document.lm2:105313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105313)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_8a0df3afbdacee4a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_showBookInfo`](../../docs/core_catalog/bindings/document.lm2#L105429)

  **Call shape [`xls_showBookInfo`](../../docs/core_catalog/bindings/document.lm2#L105429):**

  ```lm2
  document\sheet\libxls\xls_showBookInfo(input_pWB)
  ```

  **C implementation:** [xlstool.c:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-482)

  Source: [xlstool.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-48) · [LMX adapter: document.lm2:105418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105418)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_b918a3a435f86934).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_showFont`](../../docs/core_catalog/bindings/document.lm2#L105363)

  **Call shape [`xls_showFont`](../../docs/core_catalog/bindings/document.lm2#L105363):**

  ```lm2
  document\sheet\libxls\xls_showFont(input_font)
  ```

  **C implementation:** [xlstool.c:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-599)

  Source: [xlstool.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-52) · [LMX adapter: document.lm2:105359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105359)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_350c63804c7d8663).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_showFormat`](../../docs/core_catalog/bindings/document.lm2#L105372)

  **Call shape [`xls_showFormat`](../../docs/core_catalog/bindings/document.lm2#L105372):**

  ```lm2
  document\sheet\libxls\xls_showFormat(input_format)
  ```

  **C implementation:** [xlstool.c:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-627)

  Source: [xlstool.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-54) · [LMX adapter: document.lm2:105368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105368)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_61d28ee1b1af92fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_showXF`](../../docs/core_catalog/bindings/document.lm2#L105326)

  **Call shape [`xls_showXF`](../../docs/core_catalog/bindings/document.lm2#L105326):**

  ```lm2
  document\sheet\libxls\xls_showXF(input_xf)
  ```

  **C implementation:** [xlstool.c:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-633)

  Source: [xlstool.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-53) · [LMX adapter: document.lm2:105322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105322)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_dedeebe76c3fb80a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_summaryInfo`](../../docs/core_catalog/bindings/document.lm2#L105414)

  http://poi.apache.org/hpsf/internals.html or google "DocumentSummaryInformation and UserDefined Property Sets" and look for MSDN hits

  **Call shape [`xls_summaryInfo`](../../docs/core_catalog/bindings/document.lm2#L105414):**

  ```lm2
  document\sheet\libxls\xls_summaryInfo(input_pWB)
  ```

  **C implementation:** [xls.c:1762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1762)

  Source: [xls.c:1757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1757) · [xls.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-89) · [LMX adapter: document.lm2:105406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105406)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_530214781561285b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xlsxioread_close`](../../docs/core_catalog/bindings/document.lm2#L106124)

  close .xlsx file

  **Call shape [`xlsxioread_close`](../../docs/core_catalog/bindings/document.lm2#L106124):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_close(input_handle)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxioread_open()

  </details>

  **C implementation:** [xlsxio_read.c:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-646)

  Source: [xlsxio_read.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-120) · [LMX adapter: document.lm2:106118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106118) · [xlsxio_read.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-124) · [LMX adapter: document.lm2:106118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106118)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_11a525c6caed3e82).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_free`](../../docs/core_catalog/bindings/document.lm2#L106050)

  free memory allocated by the library

  **Call shape [`xlsxioread_free`](../../docs/core_catalog/bindings/document.lm2#L106050):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_free(input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxioread_sheet_next_cell()
  sa: xlsxioread_sheet_next_cell_string()

  </details>

  **C implementation:** [xlsxio_read.c:1650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1650)

  Source: [xlsxio_read.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-315) · [LMX adapter: document.lm2:106044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106044) · [xlsxio_read.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-320) · [LMX adapter: document.lm2:106044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106044)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_2eb5cd088f181547).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_get_version`](../../docs/core_catalog/bindings/document.lm2#L106065)

  get xlsxio_write version

  **Call shape [`xlsxioread_get_version`](../../docs/core_catalog/bindings/document.lm2#L106065):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_get_version(input_pmajor input_pminor input_pmicro)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxiowrite_get_version_string()

  </details>

  **C implementation:** [xlsxio_read.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-140)

  Source: [xlsxio_read.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-80) · [LMX adapter: document.lm2:106055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106055) · [xlsxio_read.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-86) · [LMX adapter: document.lm2:106055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106055)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_0e69d1224d59f5f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_get_version_string`](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_1c4ef32bf739d583)

  get xlsxio_write version string

  **Result:** version string

  **Call form `xlsxioread_get_version_string`:** C99 f() does not establish the argument contract

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxiowrite_get_version()

  </details>

  **C implementation:** [xlsxio_read.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-150)

  Source: [xlsxio_read.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-88) · [LMX description: xlsxio_xlsxio.lmx:50](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_xlsxio.lmx&lang=en#line-50) · [xlsxio_read.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-92) · [LMX description: xlsxio_xlsxio.lmx:50](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_xlsxio.lmx&lang=en#line-50)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_1c4ef32bf739d583).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_open`](../../docs/core_catalog/bindings/document.lm2#L105804)

  open .xlsx file

  **Result:** read handle for .xlsx object or NULL on error

  **Call shape [`xlsxioread_open`](../../docs/core_catalog/bindings/document.lm2#L105804):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_open(input_filename)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxioread_close()

  </details>

  **C implementation:** [xlsxio_read.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-379)

  Source: [xlsxio_read.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-97) · [LMX adapter: document.lm2:105797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105797) · [xlsxio_read.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-102) · [LMX adapter: document.lm2:105797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105797)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_210bdec5f25235a8).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_open_filehandle`](../../docs/core_catalog/bindings/document.lm2#L105816)

  open .xlsx file

  **Result:** read handle for .xlsx object or NULL on error

  **Call shape [`xlsxioread_open_filehandle`](../../docs/core_catalog/bindings/document.lm2#L105816):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_open_filehandle(input_filehandle)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxioread_close()

  </details>

  **C implementation:** [xlsxio_read.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-464)

  Source: [xlsxio_read.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-104) · [LMX adapter: document.lm2:105809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105809) · [xlsxio_read.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-109) · [LMX adapter: document.lm2:105809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105809)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_c8d6d5641837eaad).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_open_memory`](../../docs/core_catalog/bindings/document.lm2#L105833)

  open .xlsx from memory buffer

  **Result:** read handle for .xlsx object or NULL on error

  **Call shape [`xlsxioread_open_memory`](../../docs/core_catalog/bindings/document.lm2#L105833):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_open_memory(input_data input_datalen input_freedata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxioread_close()

  </details>

  **C implementation:** [xlsxio_read.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-605)

  Source: [xlsxio_read.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-111) · [LMX adapter: document.lm2:105821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105821) · [xlsxio_read.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-118) · [LMX adapter: document.lm2:105821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105821)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_107dec41e596c56e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_process`](../../docs/core_catalog/bindings/document.lm2#L105871)

  process all rows and columns of a worksheet in an .xlsx file

  **Result:** zero on success, non-zero on error

  **Call shape [`xlsxioread_process`](../../docs/core_catalog/bindings/document.lm2#L105871):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_process(input_handle input_sheetname input_flags input_cell_callback input_row_callback input_callbackdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxioread_process_row_callback_fn
  sa: xlsxioread_process_cell_callback_fn

  </details>

  **C implementation:** [xlsxio_read.c:1321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1321)

  Source: [xlsxio_read.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-186) · [LMX adapter: document.lm2:105854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105854) · [xlsxio_read.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-197) · [LMX adapter: document.lm2:105854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105854)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_849fdb384d78db55).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_close`](../../docs/core_catalog/bindings/document.lm2#L106258)

  close .xlsx file

  **Result:** zero on success, non-zero on error

  **Call shape [`xlsxiowrite_close`](../../docs/core_catalog/bindings/document.lm2#L106258):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_close(input_handle)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxiowrite_open()

  </details>

  **C implementation:** [xlsxio_write.c:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-790)

  Source: [xlsxio_write.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-90) · [LMX adapter: document.lm2:106251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106251) · [xlsxio_write.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-95) · [LMX adapter: document.lm2:106251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106251)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_c7dab37e1f0e013c).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_get_version`](../../docs/core_catalog/bindings/document.lm2#L106073)

  get xlsxio_write version

  **Call shape [`xlsxiowrite_get_version`](../../docs/core_catalog/bindings/document.lm2#L106073):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_get_version(input_pmajor input_pminor input_pmicro)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  #define CALCULATE_COLUMN_WIDTH(characters) ((double)characters + .75)

  sa: xlsxiowrite_get_version_string()

  </details>

  **C implementation:** [xlsxio_write.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-74)

  Source: [xlsxio_write.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-70) · [xlsxio_write.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-65) · [LMX adapter: document.lm2:106055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106055)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_7532dd7e7737976d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_get_version_string`](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_17dde5691e77b755)

  get xlsxio_write version string

  **Result:** version string

  **Call form `xlsxiowrite_get_version_string`:** C99 f() does not establish the argument contract

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxiowrite_get_version()

  </details>

  **C implementation:** [xlsxio_write.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-84)

  Source: [xlsxio_write.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-73) · [LMX description: xlsxio_xlsxio.lmx:80](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_xlsxio.lmx&lang=en#line-80) · [xlsxio_write.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-77) · [LMX description: xlsxio_xlsxio.lmx:80](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_xlsxio.lmx&lang=en#line-80)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_17dde5691e77b755).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_open`](../../docs/core_catalog/bindings/document.lm2#L105793)

  create and open .xlsx file

  **Result:** write handle for .xlsx object or NULL on error

  **Call shape [`xlsxiowrite_open`](../../docs/core_catalog/bindings/document.lm2#L105793):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_open(input_filename input_sheetname)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxiowrite_close()

  </details>

  **C implementation:** [xlsxio_write.c:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-713)

  Source: [xlsxio_write.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-82) · [LMX adapter: document.lm2:105784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105784) · [xlsxio_write.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-88) · [LMX adapter: document.lm2:105784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105784)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_1dadf87a7cf6a4cc).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

[All operator groups](../operators.en.md)
