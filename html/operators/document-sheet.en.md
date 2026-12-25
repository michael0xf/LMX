# Spreadsheets

Spreadsheets — the libxls and XLSX I/O libraries.

[All operator groups](../operators.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document.sheet`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libxls | [Help](../../docs/core_catalog/bindings/knowledge_extra_libxls.help.lm2) · [Example](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L102750) | Read legacy XLS workbooks and interpret their formatting and cell data. |
| XLSX I/O | [Help](../../docs/core_catalog/bindings/xlsxio_xlsxio.help.lm2) · [Example](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L103336) | Reading and writing XLSX worksheets, rows and cells. |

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

- [`document.sheet\xls_cell`](../../docs/core_catalog/bindings/document.lm2#L102974)

  **Call shape [`xls_cell`](../../docs/core_catalog/bindings/document.lm2#L102974):**

  ```lm2
  document.sheet\libxls\xls_cell(input_pWS input_cellRow input_cellCol)
  ```

  **C implementation:** [xls.c:1616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1616)

  Source: [xls.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-94) · [LMX adapter: document.lm2:102966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102966)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_1f58092a9bb2c740).

  <a id="reading-method-capi_1f58092a9bb2c740"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xls_getColor`](../../docs/core_catalog/bindings/document.lm2#L102833)

  **Call shape [`xls_getColor`](../../docs/core_catalog/bindings/document.lm2#L102833):**

  ```lm2
  document.sheet\libxls\xls_getColor(input_color input_def)
  ```

  **C implementation:** [xlstool.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-465)

  Source: [xlstool.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-46) · [LMX adapter: document.lm2:102826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102826)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_ae34785fdcd44863).

  <a id="reading-method-capi_ae34785fdcd44863"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xls_getfcell`](../../docs/core_catalog/bindings/document.lm2#L102948)

  **Call shape [`xls_getfcell`](../../docs/core_catalog/bindings/document.lm2#L102948):**

  ```lm2
  document.sheet\libxls\xls_getfcell(input_pWB input_cell input_label)
  ```

  **C implementation:** [xlstool.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-650)

  Source: [xlstool.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-55) · [LMX adapter: document.lm2:102938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102938)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_6cfd47a35de98340).

  <a id="reading-method-capi_6cfd47a35de98340"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xls_row`](../../docs/core_catalog/bindings/document.lm2#L102961)

  utility function

  **Call shape [`xls_row`](../../docs/core_catalog/bindings/document.lm2#L102961):**

  ```lm2
  document.sheet\libxls\xls_row(input_pWS input_cellRow)
  ```

  **C implementation:** [xls.c:1605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1605)

  Source: [xls.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-92) · [LMX adapter: document.lm2:102953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102953) · [xls.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-93) · [LMX adapter: document.lm2:102953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102953)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_57b635c37b2d674b).

  <a id="reading-method-capi_57b635c37b2d674b"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xls_showCell`](../../docs/core_catalog/bindings/document.lm2#L103020)

  **Call shape [`xls_showCell`](../../docs/core_catalog/bindings/document.lm2#L103020):**

  ```lm2
  document.sheet\libxls\xls_showCell(input_cell)
  ```

  **C implementation:** [xlstool.c:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-581)

  Source: [xlstool.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-51) · [LMX adapter: document.lm2:103016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103016)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_c7c4829f272a522e).

  <a id="reading-method-capi_c7c4829f272a522e"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xls_showColinfo`](../../docs/core_catalog/bindings/document.lm2#L103029)

  **Call shape [`xls_showColinfo`](../../docs/core_catalog/bindings/document.lm2#L103029):**

  ```lm2
  document.sheet\libxls\xls_showColinfo(input_col)
  ```

  **C implementation:** [xlstool.c:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-563)

  Source: [xlstool.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-50) · [LMX adapter: document.lm2:103025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103025)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_51680f100faddefa).

  <a id="reading-method-capi_51680f100faddefa"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xls_showROW`](../../docs/core_catalog/bindings/document.lm2#L103056)

  **Call shape [`xls_showROW`](../../docs/core_catalog/bindings/document.lm2#L103056):**

  ```lm2
  document.sheet\libxls\xls_showROW(input_row)
  ```

  **C implementation:** [xlstool.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-551)

  Source: [xlstool.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-49) · [LMX adapter: document.lm2:103052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103052)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_b1c61a26b91b3cbd).

  <a id="reading-method-capi_b1c61a26b91b3cbd"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xlsxioread_sheet_last_column_index`](../../docs/core_catalog/bindings/document.lm2#L103789)

  get index of last column read from current row in worksheet (returns 0 if no column was read yet)

  **Call shape [`xlsxioread_sheet_last_column_index`](../../docs/core_catalog/bindings/document.lm2#L103789):**

  ```lm2
  document.sheet\xlsxio\xlsxioread_sheet_last_column_index(input_sheethandle)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxioread_sheet_open()

  </details>

  **C implementation:** [xlsxio_read.c:1311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1311)

  Source: [xlsxio_read.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-235) · [LMX adapter: document.lm2:103783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103783) · [xlsxio_read.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-239) · [LMX adapter: document.lm2:103783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103783)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_85ce5360743d7f46).

  <a id="reading-method-capi_85ce5360743d7f46"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xlsxioread_sheet_last_row_index`](../../docs/core_catalog/bindings/document.lm2#L103795)

  get index of last row read from worksheet (returns 0 if no row was read yet)

  **Call shape [`xlsxioread_sheet_last_row_index`](../../docs/core_catalog/bindings/document.lm2#L103795):**

  ```lm2
  document.sheet\xlsxio\xlsxioread_sheet_last_row_index(input_sheethandle)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxioread_sheet_open()

  </details>

  **C implementation:** [xlsxio_read.c:1306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1306)

  Source: [xlsxio_read.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-229) · [LMX adapter: document.lm2:103783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103783) · [xlsxio_read.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-233) · [LMX adapter: document.lm2:103783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103783)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_cf1e0de7a69dedbd).

  <a id="reading-method-capi_cf1e0de7a69dedbd"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xlsxioread_sheet_next_cell`](../../docs/core_catalog/bindings/document.lm2#L103827)

  get next cell from worksheet

  **Result:** value (caller must free the result using xlsxioread_free()) or NULL if no more cells are available in the current row

  **Call shape [`xlsxioread_sheet_next_cell`](../../docs/core_catalog/bindings/document.lm2#L103827):**

  ```lm2
  document.sheet\xlsxio\xlsxioread_sheet_next_cell(input_sheethandle)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxioread_sheet_open()
  sa: xlsxioread_free()

  </details>

  **C implementation:** [xlsxio_read.c:1525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1525)

  Source: [xlsxio_read.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-270) · [LMX adapter: document.lm2:103819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103819) · [xlsxio_read.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-276) · [LMX adapter: document.lm2:103819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103819)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_c33f072b8320031d).

  <a id="reading-method-capi_c33f072b8320031d"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xlsxioread_sheet_next_cell_datetime`](../../docs/core_catalog/bindings/document.lm2#L103618)

  get next cell from worksheet as date and time data

  **Result:** non-zero if a new cell was available in the current row

  **Call shape [`xlsxioread_sheet_next_cell_datetime`](../../docs/core_catalog/bindings/document.lm2#L103618):**

  ```lm2
  document.sheet\xlsxio\xlsxioread_sheet_next_cell_datetime(input_sheethandle input_pvalue)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxioread_sheet_open()
  sa: xlsxioread_sheet_next_cell()

  </details>

  **C implementation:** [xlsxio_read.c:1634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1634)

  Source: [xlsxio_read.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-306) · [LMX adapter: document.lm2:103609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103609) · [xlsxio_read.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-313) · [LMX adapter: document.lm2:103609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103609)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_78083f17b8e27f2e).

  <a id="reading-method-capi_78083f17b8e27f2e"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xlsxioread_sheet_next_cell_float`](../../docs/core_catalog/bindings/document.lm2#L103575)

  get next cell from worksheet as a floating point value

  **Result:** non-zero if a new cell was available in the current row

  **Call shape [`xlsxioread_sheet_next_cell_float`](../../docs/core_catalog/bindings/document.lm2#L103575):**

  ```lm2
  document.sheet\xlsxio\xlsxioread_sheet_next_cell_float(input_sheethandle input_pvalue)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxioread_sheet_open()
  sa: xlsxioread_sheet_next_cell()

  </details>

  **C implementation:** [xlsxio_read.c:1623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1623)

  Source: [xlsxio_read.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-297) · [LMX adapter: document.lm2:103566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103566) · [xlsxio_read.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-304) · [LMX adapter: document.lm2:103566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103566)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_f6720120dacee81d).

  <a id="reading-method-capi_f6720120dacee81d"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xlsxioread_sheet_next_cell_int`](../../docs/core_catalog/bindings/document.lm2#L103589)

  get next cell from worksheet as an integer

  **Result:** non-zero if a new cell was available in the current row

  **Call shape [`xlsxioread_sheet_next_cell_int`](../../docs/core_catalog/bindings/document.lm2#L103589):**

  ```lm2
  document.sheet\xlsxio\xlsxioread_sheet_next_cell_int(input_sheethandle input_pvalue)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxioread_sheet_open()
  sa: xlsxioread_sheet_next_cell()

  </details>

  **C implementation:** [xlsxio_read.c:1607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1607)

  Source: [xlsxio_read.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-288) · [LMX adapter: document.lm2:103580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103580) · [xlsxio_read.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-295) · [LMX adapter: document.lm2:103580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103580)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_c91a313c73523c8a).

  <a id="reading-method-capi_c91a313c73523c8a"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xlsxioread_sheet_next_cell_string`](../../docs/core_catalog/bindings/document.lm2#L103604)

  get next cell from worksheet as a string

  **Result:** non-zero if a new cell was available in the current row

  **Call shape [`xlsxioread_sheet_next_cell_string`](../../docs/core_catalog/bindings/document.lm2#L103604):**

  ```lm2
  document.sheet\xlsxio\xlsxioread_sheet_next_cell_string(input_sheethandle input_pvalue)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxioread_sheet_open()
  sa: xlsxioread_sheet_next_cell()
  sa: xlsxioread_free()

  </details>

  **C implementation:** [xlsxio_read.c:1595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1595)

  Source: [xlsxio_read.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-278) · [LMX adapter: document.lm2:103594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103594) · [xlsxio_read.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-286) · [LMX adapter: document.lm2:103594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103594)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_47be77d0787c74b8).

  <a id="reading-method-capi_47be77d0787c74b8"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xlsxioread_sheet_next_row`](../../docs/core_catalog/bindings/document.lm2#L103779)

  get next row from worksheet (to be called before each row)

  **Result:** non-zero if a new row is available

  **Call shape [`xlsxioread_sheet_next_row`](../../docs/core_catalog/bindings/document.lm2#L103779):**

  ```lm2
  document.sheet\xlsxio\xlsxioread_sheet_next_row(input_sheethandle)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxioread_sheet_open()

  </details>

  **C implementation:** [xlsxio_read.c:1502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1502)

  Source: [xlsxio_read.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-263) · [LMX adapter: document.lm2:103772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103772) · [xlsxio_read.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-268) · [LMX adapter: document.lm2:103772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103772)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_93109e54cdf2bc27).

  <a id="reading-method-capi_93109e54cdf2bc27"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xlsxiowrite_add_cell_datetime`](../../docs/core_catalog/bindings/document.lm2#L103714)

  add a cell with date and time data

  **Call shape [`xlsxiowrite_add_cell_datetime`](../../docs/core_catalog/bindings/document.lm2#L103714):**

  ```lm2
  document.sheet\xlsxio\xlsxiowrite_add_cell_datetime(input_handle input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxiowrite_next_row()

  </details>

  **C implementation:** [xlsxio_write.c:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-1054)

  Source: [xlsxio_write.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-147) · [LMX adapter: document.lm2:103706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103706) · [xlsxio_write.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-152) · [LMX adapter: document.lm2:103706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103706)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_a4b155b0a97fc12b).

  <a id="reading-method-capi_a4b155b0a97fc12b"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xlsxiowrite_add_cell_float`](../../docs/core_catalog/bindings/document.lm2#L103661)

  add a cell with floating point data

  **Call shape [`xlsxiowrite_add_cell_float`](../../docs/core_catalog/bindings/document.lm2#L103661):**

  ```lm2
  document.sheet\xlsxio\xlsxiowrite_add_cell_float(input_handle input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxiowrite_next_row()

  </details>

  **C implementation:** [xlsxio_write.c:1049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-1049)

  Source: [xlsxio_write.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-140) · [LMX adapter: document.lm2:103653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103653) · [xlsxio_write.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-145) · [LMX adapter: document.lm2:103653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103653)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_a01ed746aff697cb).

  <a id="reading-method-capi_a01ed746aff697cb"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xlsxiowrite_add_cell_int`](../../docs/core_catalog/bindings/document.lm2#L103674)

  add a cell with integer data

  **Call shape [`xlsxiowrite_add_cell_int`](../../docs/core_catalog/bindings/document.lm2#L103674):**

  ```lm2
  document.sheet\xlsxio\xlsxiowrite_add_cell_int(input_handle input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxiowrite_next_row()

  </details>

  **C implementation:** [xlsxio_write.c:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-1044)

  Source: [xlsxio_write.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-133) · [LMX adapter: document.lm2:103666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103666) · [xlsxio_write.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-138) · [LMX adapter: document.lm2:103666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103666)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_941cc99e6c74759c).

  <a id="reading-method-capi_941cc99e6c74759c"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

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
          writer :document.sheet\xlsxio\xlsxiowriter document.sheet\xlsxiowrite_open("values.xlsx", "Measures")
          int64_t: first second
          standard.assert(writer != 0)
          document.sheet\xlsxiowrite_add_cell_int(writer, 12)
          document.sheet\xlsxiowrite_add_cell_int(writer, 30)
          document.sheet\xlsxiowrite_next_row(writer)
          standard.assert(document.sheet\xlsxiowrite_close(writer) = 0)
          reader :document.sheet\xlsxio\xlsxioreader document.sheet\xlsxioread_open("values.xlsx")
          standard.assert(reader != 0)
          worksheet :document.sheet\xlsxio\xlsxioreadersheet document.sheet\xlsxioread_sheet_open(reader, "Measures", xlsxio_xlsxio.XLSXIOREAD_SKIP_EMPTY_ROWS())
          standard.assert(worksheet != 0 && document.sheet\xlsxioread_sheet_next_row(worksheet))
          standard.assert(document.sheet\xlsxioread_sheet_next_cell_int(worksheet, @first) && first = 12)
          standard.assert(document.sheet\xlsxioread_sheet_next_cell_int(worksheet, @second) && second = 30)
          standard.assert(first + second = 42)
          document.sheet\xlsxioread_sheet_close(worksheet)
          document.sheet\xlsxioread_close(reader)
          standard.assert(standard.remove("values.xlsx") = 0)
          standard.puts("XLSX Measures: 12 + 30 = 42")
          return: 0
  ```

  The sequential reader returns 12 and 30, summing to 42. Close the worksheet and workbook and remove the temporary XLSX.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_xlsxio_cells.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_xlsxio_cells.lm3&lang=en&ref=main#line-1)

- [`document.sheet\xlsxiowrite_add_cell_string`](../../docs/core_catalog/bindings/document.lm2#L103631)

  add a cell with string data

  **Call shape [`xlsxiowrite_add_cell_string`](../../docs/core_catalog/bindings/document.lm2#L103631):**

  ```lm2
  document.sheet\xlsxio\xlsxiowrite_add_cell_string(input_handle input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxiowrite_next_row()

  </details>

  **C implementation:** [xlsxio_write.c:1032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-1032)

  Source: [xlsxio_write.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-126) · [LMX adapter: document.lm2:103623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103623) · [xlsxio_write.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-131) · [LMX adapter: document.lm2:103623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103623)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_b8cc93078719cbc4).

  <a id="reading-method-capi_b8cc93078719cbc4"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xlsxiowrite_add_column`](../../docs/core_catalog/bindings/document.lm2#L103648)

  add a column cell

  **Call shape [`xlsxiowrite_add_column`](../../docs/core_catalog/bindings/document.lm2#L103648):**

  ```lm2
  document.sheet\xlsxio\xlsxiowrite_add_column(input_handle input_name input_width)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxiowrite_next_row()
  sa: xlsxiowrite_set_detection_rows()

  </details>

  **C implementation:** [xlsxio_write.c:1015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-1015)

  Source: [xlsxio_write.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-114) · [LMX adapter: document.lm2:103636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103636) · [xlsxio_write.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-124) · [LMX adapter: document.lm2:103636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103636)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_ab90d0aeee5f2d07).

  <a id="reading-method-capi_ab90d0aeee5f2d07"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xlsxiowrite_next_row`](../../docs/core_catalog/bindings/document.lm2#L103871)

  mark the end of a row (next cell will start on a new row)

  **Call shape [`xlsxiowrite_next_row`](../../docs/core_catalog/bindings/document.lm2#L103871):**

  ```lm2
  document.sheet\xlsxio\xlsxiowrite_next_row(input_handle)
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

  Source: [xlsxio_write.c:1059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-1059) · [xlsxio_write.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-154) · [LMX adapter: document.lm2:103865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103865)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_08dda6b982f5c8e4).

  <a id="reading-method-capi_08dda6b982f5c8e4"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xlsxiowrite_set_detection_rows`](../../docs/core_catalog/bindings/document.lm2#L103701)

  specify how many initial rows will be buffered in memory to determine column widths

  **Call shape [`xlsxiowrite_set_detection_rows`](../../docs/core_catalog/bindings/document.lm2#L103701):**

  ```lm2
  document.sheet\xlsxio\xlsxiowrite_set_detection_rows(input_handle input_rows)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxiowrite_add_column()
  sa: xlsxiowrite_next_row()

  </details>

  **C implementation:** [xlsxio_write.c:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-998)

  Source: [xlsxio_write.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-97) · [LMX adapter: document.lm2:103692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103692) · [xlsxio_write.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-104) · [LMX adapter: document.lm2:103692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103692)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_9607109599d02be9).

  <a id="reading-method-capi_9607109599d02be9"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xlsxiowrite_set_row_height`](../../docs/core_catalog/bindings/document.lm2#L103688)

  specify the row height to use for the current and next rows

  **Call shape [`xlsxiowrite_set_row_height`](../../docs/core_catalog/bindings/document.lm2#L103688):**

  ```lm2
  document.sheet\xlsxio\xlsxiowrite_set_row_height(input_handle input_height)
  ```

  <a id="worked-capi_4157a6593ace0f67"></a>
  **LMX example · `xlsxiowrite_set_row_height`**

  Call `xlsxiowrite_set_row_height` only after a settings change.

  ```lm2
  if: settingsChanged
      document.sheet\xlsxio\xlsxiowrite_set_row_height(handle height)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxiowrite_next_row()

  </details>

  **C implementation:** [xlsxio_write.c:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-1010)

  Source: [xlsxio_write.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-106) · [LMX adapter: document.lm2:103679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103679) · [xlsxio_write.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-112) · [LMX adapter: document.lm2:103679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103679)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_4157a6593ace0f67).

  <a id="reading-method-capi_4157a6593ace0f67"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

<a id="example-capi_ae34785fdcd44863"></a>
### LMX example · `xls_getColor`

Read an XLS cell colour at palette index 8, using 0 as the fallback.

```lm2
PaletteColour:
    return: document.sheet\libxls\DWORD
    run:
        const: index :document.sheet\libxls\WORD 8
        fallback :document.sheet\libxls\WORD 0
        return: document.sheet\libxls\xls_getColor(index fallback)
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
    sheet :document.sheet\xlsxio\xlsxioreadersheet
    return: document.sheet\xlsxio\DLL_EXPORT_XLSXIO_size_t
    run:
        return: document.sheet\xlsxio\xlsxioread_sheet_last_column_index(sheet)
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

- [`document.sheet\xls_getWorkSheet`](../../docs/core_catalog/bindings/document.lm2#L102933)

  **Call shape [`xls_getWorkSheet`](../../docs/core_catalog/bindings/document.lm2#L102933):**

  ```lm2
  document.sheet\libxls\xls_getWorkSheet(input_pWB input_num)
  ```

  **C implementation:** [xls.c:1445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1445)

  Source: [xls.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-86) · [LMX adapter: document.lm2:102925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102925)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_ebc55cf8cb3dc39b).

  <a id="reading-method-capi_ebc55cf8cb3dc39b"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xls_parseWorkSheet`](../../docs/core_catalog/bindings/document.lm2#L103132)

  **Call shape [`xls_parseWorkSheet`](../../docs/core_catalog/bindings/document.lm2#L103132):**

  ```lm2
  document.sheet\libxls\xls_parseWorkSheet(input_pWS)
  ```

  **C implementation:** [xls.c:1268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1268)

  Source: [xls.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-73) · [LMX adapter: document.lm2:103127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103127)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_3dc46c6009dda7cf).

  <a id="reading-method-capi_3dc46c6009dda7cf"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xlsxioread_list_sheets`](../../docs/core_catalog/bindings/document.lm2#L103561)

  list worksheets in .xlsx file

  **Call shape [`xlsxioread_list_sheets`](../../docs/core_catalog/bindings/document.lm2#L103561):**

  ```lm2
  document.sheet\xlsxio\xlsxioread_list_sheets(input_handle input_callback input_callbackdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  list all worksheets

  sa: xlsxioread_list_sheets_callback_fn

  </details>

  **C implementation:** [xlsxio_read.c:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-804)

  Source: [xlsxio_read.c:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-803) · [xlsxio_read.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-136) · [LMX adapter: document.lm2:103551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103551)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_e87ef7dcf5091c48).

  <a id="reading-method-capi_e87ef7dcf5091c48"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xlsxioread_sheet_close`](../../docs/core_catalog/bindings/document.lm2#L103815)

  close worksheet

  **Call shape [`xlsxioread_sheet_close`](../../docs/core_catalog/bindings/document.lm2#L103815):**

  ```lm2
  document.sheet\xlsxio\xlsxioread_sheet_close(input_sheethandle)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxioread_sheet_open()

  </details>

  **C implementation:** [xlsxio_read.c:1486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1486)

  Source: [xlsxio_read.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-257) · [LMX adapter: document.lm2:103809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103809) · [xlsxio_read.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-261) · [LMX adapter: document.lm2:103809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103809)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_d8589d412f9b74a6).

  <a id="reading-method-capi_d8589d412f9b74a6"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xlsxioread_sheet_flags`](../../docs/core_catalog/bindings/document.lm2#L103805)

  get flags used to open worksheet

  **Call shape [`xlsxioread_sheet_flags`](../../docs/core_catalog/bindings/document.lm2#L103805):**

  ```lm2
  document.sheet\xlsxio\xlsxioread_sheet_flags(input_sheethandle)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxioread_sheet_open()

  </details>

  **C implementation:** [xlsxio_read.c:1316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1316)

  Source: [xlsxio_read.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-241) · [LMX adapter: document.lm2:103799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103799) · [xlsxio_read.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-245) · [LMX adapter: document.lm2:103799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103799)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_df3a4842457b8333).

  <a id="reading-method-capi_df3a4842457b8333"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xlsxioread_sheet_open`](../../docs/core_catalog/bindings/document.lm2#L103524)

  open worksheet

  **Result:** read handle for worksheet object or NULL in case of error

  **Call shape [`xlsxioread_sheet_open`](../../docs/core_catalog/bindings/document.lm2#L103524):**

  ```lm2
  document.sheet\xlsxio\xlsxioread_sheet_open(input_handle input_sheetname input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxioread_sheet_close()
  sa: xlsxioread_open()

  </details>

  **C implementation:** [xlsxio_read.c:1471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1471)

  Source: [xlsxio_read.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-247) · [LMX adapter: document.lm2:103513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103513) · [xlsxio_read.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-255) · [LMX adapter: document.lm2:103513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103513)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_dba8273eb57c1e31).

  <a id="reading-method-capi_dba8273eb57c1e31"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xlsxioread_sheetlist_close`](../../docs/core_catalog/bindings/document.lm2#L103838)

  close worksheet

  **Call shape [`xlsxioread_sheetlist_close`](../../docs/core_catalog/bindings/document.lm2#L103838):**

  ```lm2
  document.sheet\xlsxio\xlsxioread_sheetlist_close(input_sheetlisthandle)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxioread_sheetlist_open()

  </details>

  **C implementation:** [xlsxio_read.c:1439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1439)

  Source: [xlsxio_read.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-211) · [LMX adapter: document.lm2:103832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103832) · [xlsxio_read.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-215) · [LMX adapter: document.lm2:103832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103832)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_9d6dda828b04ad51).

  <a id="reading-method-capi_9d6dda828b04ad51"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xlsxioread_sheetlist_next`](../../docs/core_catalog/bindings/document.lm2#L103849)

  get next worksheet name

  **Result:** name of worksheet or NULL if no more worksheets are available

  **Call shape [`xlsxioread_sheetlist_next`](../../docs/core_catalog/bindings/document.lm2#L103849):**

  ```lm2
  document.sheet\xlsxio\xlsxioread_sheetlist_next(input_sheetlisthandle)
  ```

  <a id="worked-capi_a10b1e417d45444b"></a>
  **LMX example · `xlsxioread_sheetlist_next`**

  Save the address returned by `xlsxioread_sheetlist_next` and check it before accessing the data.

  ```lm2
  address :@document.sheet\xlsxio\DLL_EXPORT_XLSXIO_const_XLSXIOCHAR document.sheet\xlsxio\xlsxioread_sheetlist_next(sheetlisthandle)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxioread_sheetlist_open()

  </details>

  **C implementation:** [xlsxio_read.c:1456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1456)

  Source: [xlsxio_read.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-217) · [LMX adapter: document.lm2:103842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103842) · [xlsxio_read.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-222) · [LMX adapter: document.lm2:103842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103842)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_a10b1e417d45444b).

  <a id="reading-method-capi_a10b1e417d45444b"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xlsxioread_sheetlist_open`](../../docs/core_catalog/bindings/document.lm2#L103767)

  open list of worksheet names

  **Call shape [`xlsxioread_sheetlist_open`](../../docs/core_catalog/bindings/document.lm2#L103767):**

  ```lm2
  document.sheet\xlsxio\xlsxioread_sheetlist_open(input_handle)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxioread_sheetlist_close()
  sa: xlsxioread_open()

  </details>

  **C implementation:** [xlsxio_read.c:1408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1408)

  Source: [xlsxio_read.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-204) · [LMX adapter: document.lm2:103761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103761) · [xlsxio_read.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-209) · [LMX adapter: document.lm2:103761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103761)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_18754a1dc848a110).

  <a id="reading-method-capi_18754a1dc848a110"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

<a id="purpose-files"></a>
## Reading, writing and options

Opening a workbook creates a reader or writer context. XLS and XLSX use different libraries; text helpers convert cell text and names to the required encoding.

| Arguments | Meaning and use |
| --- | --- |
| `pWB`, `handle`, `sheetname`, `filename`, `pWS`, `filehandle` | An open workbook, worksheet or sheet list; a name selects a sheet/file. Each handle is used with its own library’s operations. |
| `len`, `data`, `charset`, `outError`, `callbackdata`, `cell_callback`, `row_callback`, `handler` | Row/cell callbacks with user state, an in-memory source and its length/encoding. OutError receives open/parse errors; freedata controls buffer ownership. |

- [`document.sheet\codepage_decode`](../../docs/core_catalog/bindings/document.lm2#L102895)

  Convert BIFF5 string or compressed BIFF8 string to the encoding desired by the workbook. Returns a NUL-terminated string

  **Call shape [`codepage_decode`](../../docs/core_catalog/bindings/document.lm2#L102895):**

  ```lm2
  document.sheet\libxls\codepage_decode(input_s input_len input_pWB)
  ```

  **C implementation:** [xlstool.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-327)

  Source: [xlstool.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-325) · [xlstool.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-42) · [LMX adapter: document.lm2:102883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102883)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_f91225f3e3679465).

  <a id="reading-method-capi_f91225f3e3679465"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\get_string`](../../docs/core_catalog/bindings/document.lm2#L102878)

  Read and decode string

  **Call shape [`get_string`](../../docs/core_catalog/bindings/document.lm2#L102878):**

  ```lm2
  document.sheet\libxls\get_string(input_s input_len input_is2 input_pWB)
  ```

  **C implementation:** [xlstool.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-392)

  Source: [xlstool.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-391) · [xlstool.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-45) · [LMX adapter: document.lm2:102865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102865)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_4d6e3214891075f1).

  <a id="reading-method-capi_4d6e3214891075f1"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\transcode_utf16_to_utf8`](../../docs/core_catalog/bindings/document.lm2#L102860)

  Convert unicode string to UTF-8

  **Call shape [`transcode_utf16_to_utf8`](../../docs/core_catalog/bindings/document.lm2#L102860):**

  ```lm2
  document.sheet\libxls\transcode_utf16_to_utf8(input_s input_len)
  ```

  **C implementation:** [xlstool.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-353)

  Source: [xlstool.c:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-352) · [xlstool.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-44) · [LMX adapter: document.lm2:102852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102852)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_01b131cd2962fa7a).

  <a id="reading-method-capi_01b131cd2962fa7a"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\unicode_decode`](../../docs/core_catalog/bindings/document.lm2#L102904)

  Convert unicode string to the encoding desired by the workbook

  **Call shape [`unicode_decode`](../../docs/core_catalog/bindings/document.lm2#L102904):**

  ```lm2
  document.sheet\libxls\unicode_decode(input_s input_len input_pWB)
  ```

  **C implementation:** [xlstool.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-361)

  Source: [xlstool.c:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-360) · [xlstool.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-43) · [LMX adapter: document.lm2:102883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102883)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_be2c6a85a71d6ef9).

  <a id="reading-method-capi_be2c6a85a71d6ef9"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\verbose`](../../docs/core_catalog/bindings/document.lm2#L103011)

  Display string if in debug mode

  **Call shape [`verbose`](../../docs/core_catalog/bindings/document.lm2#L103011):**

  ```lm2
  document.sheet\libxls\verbose(input_str)
  ```

  **C implementation:** [xlstool.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-141)

  Source: [xlstool.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-140) · [xlstool.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-40) · [LMX adapter: document.lm2:103006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103006)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_7c4fafdf5f185b00).

  <a id="reading-method-capi_7c4fafdf5f185b00"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xls`](../../docs/core_catalog/bindings/document.lm2#L102821)

  **Call shape [`xls`](../../docs/core_catalog/bindings/document.lm2#L102821):**

  ```lm2
  document.sheet\libxls\xls(input_debug)
  ```

  **C implementation:** [xls.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-121)

  Source: [xls.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-69) · [LMX adapter: document.lm2:102816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102816)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_98e5bc973eafaddd).

  <a id="reading-method-capi_98e5bc973eafaddd"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xls_close_WB`](../../docs/core_catalog/bindings/document.lm2#L103098)

  **Call shape [`xls_close_WB`](../../docs/core_catalog/bindings/document.lm2#L103098):**

  ```lm2
  document.sheet\libxls\xls_close_WB(input_pWB)
  ```

  **C implementation:** [xls.c:1629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1629)

  Source: [xls.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-80) · [LMX adapter: document.lm2:103093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103093)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_d67d553341954d94).

  <a id="reading-method-capi_d67d553341954d94"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xls_close_WS`](../../docs/core_catalog/bindings/document.lm2#L103123)

  **Call shape [`xls_close_WS`](../../docs/core_catalog/bindings/document.lm2#L103123):**

  ```lm2
  document.sheet\libxls\xls_close_WS(input_pWS)
  ```

  **C implementation:** [xls.c:1708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1708)

  Source: [xls.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-87) · [LMX adapter: document.lm2:103119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103119)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_1821ddb66162cc4a).

  <a id="reading-method-capi_1821ddb66162cc4a"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xls_close_summaryInfo`](../../docs/core_catalog/bindings/document.lm2#L103066)

  **Call shape [`xls_close_summaryInfo`](../../docs/core_catalog/bindings/document.lm2#L103066):**

  ```lm2
  document.sheet\libxls\xls_close_summaryInfo(input_pSI)
  ```

  **C implementation:** [xls.c:1775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1775)

  Source: [xls.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-90) · [LMX adapter: document.lm2:103061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103061)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_bea9aa3ea4ae67f0).

  <a id="reading-method-capi_bea9aa3ea4ae67f0"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xls_getCSS`](../../docs/core_catalog/bindings/document.lm2#L103077)

  **Call shape [`xls_getCSS`](../../docs/core_catalog/bindings/document.lm2#L103077):**

  ```lm2
  document.sheet\libxls\xls_getCSS(input_pWB)
  ```

  **C implementation:** [xlstool.c:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-737)

  Source: [xlstool.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-56) · [LMX adapter: document.lm2:103071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103071)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_d84bf9d1ce5965e3).

  <a id="reading-method-capi_d84bf9d1ce5965e3"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xls_getError`](../../docs/core_catalog/bindings/document.lm2#L103142)

  **Call shape [`xls_getError`](../../docs/core_catalog/bindings/document.lm2#L103142):**

  ```lm2
  document.sheet\libxls\xls_getError(input_code)
  ```

  **C implementation:** [xls.c:1738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1738)

  Source: [xls.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-67) · [LMX adapter: document.lm2:103137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103137)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_2cacd2a0f64e557d).

  <a id="reading-method-capi_2cacd2a0f64e557d"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xls_getVersion`](../../docs/core_catalog/bindings/document.lm2#L102983)

  **Call shape [`xls_getVersion`](../../docs/core_catalog/bindings/document.lm2#L102983):**

  ```lm2
  document.sheet\libxls\xls_getVersion()
  ```

  <a id="worked-capi_30011475b41714eb"></a>
  **LMX example · `xls_getVersion`**

  Save the address returned by `xls_getVersion` and check it before accessing the data.

  ```lm2
  const: address :@char document.sheet\libxls\xls_getVersion()
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [xls.c:1733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1733)

  Source: [xls.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-66) · [LMX adapter: document.lm2:102978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102978)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_30011475b41714eb).

  <a id="reading-method-capi_30011475b41714eb"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xls_open`](../../docs/core_catalog/bindings/document.lm2#L102811)

  Historical API

  **Call shape [`xls_open`](../../docs/core_catalog/bindings/document.lm2#L102811):**

  ```lm2
  document.sheet\libxls\xls_open(input_file input_charset)
  ```

  **C implementation:** [xls.c:1574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1574)

  Source: [xls.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-82) · [LMX adapter: document.lm2:102804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102804) · [xls.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-83) · [LMX adapter: document.lm2:102804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102804)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_522df0bb30c79432).

  <a id="reading-method-capi_522df0bb30c79432"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xls_open_buffer`](../../docs/core_catalog/bindings/document.lm2#L102920)

  **Call shape [`xls_open_buffer`](../../docs/core_catalog/bindings/document.lm2#L102920):**

  ```lm2
  document.sheet\libxls\xls_open_buffer(input_data input_data_len input_charset input_outError)
  ```

  **C implementation:** [xls.c:1592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1592)

  Source: [xls.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-78) · [LMX adapter: document.lm2:102909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102909)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_fd9de24b3fa4b246).

  <a id="reading-method-capi_fd9de24b3fa4b246"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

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
          error :document.sheet\libxls\xls_error_t knowledge_extra_libxls.LIBXLS_OK()
          book :@document.sheet\libxls\xlsWorkBook document.sheet\xls_open_buffer(@(more_data_xls_cells.XlsCellsFixture\bytes[0]), 35840, "UTF-8", @error)
          standard.assert(book != 0 && error = knowledge_extra_libxls.LIBXLS_OK() && book\sheets\count > 0)
          worksheet :@document.sheet\libxls\xlsWorkSheet document.sheet\xls_getWorkSheet(book, 0)
          standard.assert(worksheet != 0 && document.sheet\xls_parseWorkSheet(worksheet) = knowledge_extra_libxls.LIBXLS_OK())
          @document.sheet\libxls\xlsCell:
              first := document.sheet\xls_cell(worksheet, 0, 0)
              eighth := document.sheet\xls_cell(worksheet, 0, 7)
          standard.assert(first != 0 && first\str != 0 && standard.strcmp(first\str, "a") = 0)
          standard.assert(eighth != 0 && eighth\str != 0 && standard.strcmp(eighth\str, "h") = 0)
          document.sheet\xls_close_WS(worksheet)
          document.sheet\xls_close_WB(book)
          standard.puts("XLS cells: A1=a, H1=h")
          return: 0
  ```

  Check a in A1 and h in H1. Cell pointers belong to the worksheet: finish reading them before closing the worksheet and workbook.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_xls_cells.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_xls_cells.lm3&lang=en&ref=main#line-1)

- [`document.sheet\xls_open_file`](../../docs/core_catalog/bindings/document.lm2#L102847)

  Preferred API charset - convert 16bit strings within the spread sheet to this 8-bit encoding (UTF-8 default)

  **Call shape [`xls_open_file`](../../docs/core_catalog/bindings/document.lm2#L102847):**

  ```lm2
  document.sheet\libxls\xls_open_file(input_file input_charset input_outError)
  ```

  **C implementation:** [xls.c:1579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1579)

  Source: [xls.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-75) · [LMX adapter: document.lm2:102838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102838) · [xls.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-77) · [LMX adapter: document.lm2:102838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102838)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_c3173d4f986fb965).

  <a id="reading-method-capi_c3173d4f986fb965"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xls_parseWorkBook`](../../docs/core_catalog/bindings/document.lm2#L103114)

  **Call shape [`xls_parseWorkBook`](../../docs/core_catalog/bindings/document.lm2#L103114):**

  ```lm2
  document.sheet\libxls\xls_parseWorkBook(input_pWB)
  ```

  **C implementation:** [xls.c:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-863)

  Source: [xls.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-72) · [LMX adapter: document.lm2:103108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103108)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_cb8934b986ec8584).

  <a id="reading-method-capi_cb8934b986ec8584"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xls_set_formula_hander`](../../docs/core_catalog/bindings/document.lm2#L103151)

  **Call shape [`xls_set_formula_hander`](../../docs/core_catalog/bindings/document.lm2#L103151):**

  ```lm2
  document.sheet\libxls\xls_set_formula_hander(input_handler)
  ```

  **C implementation:** [xls.c:1912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1912)

  Source: [xls.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-70) · [LMX adapter: document.lm2:103147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103147)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_4a03f59f5356a653).

  <a id="reading-method-capi_4a03f59f5356a653"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xls_showBOF`](../../docs/core_catalog/bindings/document.lm2#L102992)

  **Call shape [`xls_showBOF`](../../docs/core_catalog/bindings/document.lm2#L102992):**

  ```lm2
  document.sheet\libxls\xls_showBOF(input_bof)
  ```

  **C implementation:** [xlstool.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-513)

  Source: [xlstool.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-57) · [LMX adapter: document.lm2:102988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102988)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_8a0df3afbdacee4a).

  <a id="reading-method-capi_8a0df3afbdacee4a"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xls_showBookInfo`](../../docs/core_catalog/bindings/document.lm2#L103104)

  **Call shape [`xls_showBookInfo`](../../docs/core_catalog/bindings/document.lm2#L103104):**

  ```lm2
  document.sheet\libxls\xls_showBookInfo(input_pWB)
  ```

  **C implementation:** [xlstool.c:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-482)

  Source: [xlstool.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-48) · [LMX adapter: document.lm2:103093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103093)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_b918a3a435f86934).

  <a id="reading-method-capi_b918a3a435f86934"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xls_showFont`](../../docs/core_catalog/bindings/document.lm2#L103038)

  **Call shape [`xls_showFont`](../../docs/core_catalog/bindings/document.lm2#L103038):**

  ```lm2
  document.sheet\libxls\xls_showFont(input_font)
  ```

  **C implementation:** [xlstool.c:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-599)

  Source: [xlstool.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-52) · [LMX adapter: document.lm2:103034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103034)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_350c63804c7d8663).

  <a id="reading-method-capi_350c63804c7d8663"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xls_showFormat`](../../docs/core_catalog/bindings/document.lm2#L103047)

  **Call shape [`xls_showFormat`](../../docs/core_catalog/bindings/document.lm2#L103047):**

  ```lm2
  document.sheet\libxls\xls_showFormat(input_format)
  ```

  **C implementation:** [xlstool.c:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-627)

  Source: [xlstool.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-54) · [LMX adapter: document.lm2:103043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103043)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_61d28ee1b1af92fa).

  <a id="reading-method-capi_61d28ee1b1af92fa"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xls_showXF`](../../docs/core_catalog/bindings/document.lm2#L103001)

  **Call shape [`xls_showXF`](../../docs/core_catalog/bindings/document.lm2#L103001):**

  ```lm2
  document.sheet\libxls\xls_showXF(input_xf)
  ```

  **C implementation:** [xlstool.c:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-633)

  Source: [xlstool.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-53) · [LMX adapter: document.lm2:102997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102997)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_dedeebe76c3fb80a).

  <a id="reading-method-capi_dedeebe76c3fb80a"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xls_summaryInfo`](../../docs/core_catalog/bindings/document.lm2#L103089)

  http://poi.apache.org/hpsf/internals.html or google "DocumentSummaryInformation and UserDefined Property Sets" and look for MSDN hits

  **Call shape [`xls_summaryInfo`](../../docs/core_catalog/bindings/document.lm2#L103089):**

  ```lm2
  document.sheet\libxls\xls_summaryInfo(input_pWB)
  ```

  **C implementation:** [xls.c:1762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1762)

  Source: [xls.c:1757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1757) · [xls.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-89) · [LMX adapter: document.lm2:103081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103081)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_530214781561285b).

  <a id="reading-method-capi_530214781561285b"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xlsxioread_close`](../../docs/core_catalog/bindings/document.lm2#L103757)

  close .xlsx file

  **Call shape [`xlsxioread_close`](../../docs/core_catalog/bindings/document.lm2#L103757):**

  ```lm2
  document.sheet\xlsxio\xlsxioread_close(input_handle)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxioread_open()

  </details>

  **C implementation:** [xlsxio_read.c:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-646)

  Source: [xlsxio_read.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-120) · [LMX adapter: document.lm2:103751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103751) · [xlsxio_read.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-124) · [LMX adapter: document.lm2:103751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103751)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_11a525c6caed3e82).

  <a id="reading-method-capi_11a525c6caed3e82"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xlsxioread_free`](../../docs/core_catalog/bindings/document.lm2#L103725)

  free memory allocated by the library

  **Call shape [`xlsxioread_free`](../../docs/core_catalog/bindings/document.lm2#L103725):**

  ```lm2
  document.sheet\xlsxio\xlsxioread_free(input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxioread_sheet_next_cell()
  sa: xlsxioread_sheet_next_cell_string()

  </details>

  **C implementation:** [xlsxio_read.c:1650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1650)

  Source: [xlsxio_read.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-315) · [LMX adapter: document.lm2:103719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103719) · [xlsxio_read.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-320) · [LMX adapter: document.lm2:103719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103719)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_2eb5cd088f181547).

  <a id="reading-method-capi_2eb5cd088f181547"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xlsxioread_get_version`](../../docs/core_catalog/bindings/document.lm2#L103738)

  get xlsxio_write version

  **Call shape [`xlsxioread_get_version`](../../docs/core_catalog/bindings/document.lm2#L103738):**

  ```lm2
  document.sheet\xlsxio\xlsxioread_get_version(input_pmajor input_pminor input_pmicro)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxiowrite_get_version_string()

  </details>

  **C implementation:** [xlsxio_read.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-140)

  Source: [xlsxio_read.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-80) · [LMX adapter: document.lm2:103730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103730) · [xlsxio_read.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-86) · [LMX adapter: document.lm2:103730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103730)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_0e69d1224d59f5f8).

  <a id="reading-method-capi_0e69d1224d59f5f8"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xlsxioread_get_version_string`](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_1c4ef32bf739d583)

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

  <a id="reading-method-capi_1c4ef32bf739d583"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xlsxioread_open`](../../docs/core_catalog/bindings/document.lm2#L103479)

  open .xlsx file

  **Result:** read handle for .xlsx object or NULL on error

  **Call shape [`xlsxioread_open`](../../docs/core_catalog/bindings/document.lm2#L103479):**

  ```lm2
  document.sheet\xlsxio\xlsxioread_open(input_filename)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxioread_close()

  </details>

  **C implementation:** [xlsxio_read.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-379)

  Source: [xlsxio_read.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-97) · [LMX adapter: document.lm2:103472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103472) · [xlsxio_read.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-102) · [LMX adapter: document.lm2:103472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103472)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_210bdec5f25235a8).

  <a id="reading-method-capi_210bdec5f25235a8"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xlsxioread_open_filehandle`](../../docs/core_catalog/bindings/document.lm2#L103491)

  open .xlsx file

  **Result:** read handle for .xlsx object or NULL on error

  **Call shape [`xlsxioread_open_filehandle`](../../docs/core_catalog/bindings/document.lm2#L103491):**

  ```lm2
  document.sheet\xlsxio\xlsxioread_open_filehandle(input_filehandle)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxioread_close()

  </details>

  **C implementation:** [xlsxio_read.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-464)

  Source: [xlsxio_read.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-104) · [LMX adapter: document.lm2:103484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103484) · [xlsxio_read.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-109) · [LMX adapter: document.lm2:103484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103484)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_c8d6d5641837eaad).

  <a id="reading-method-capi_c8d6d5641837eaad"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xlsxioread_open_memory`](../../docs/core_catalog/bindings/document.lm2#L103508)

  open .xlsx from memory buffer

  **Result:** read handle for .xlsx object or NULL on error

  **Call shape [`xlsxioread_open_memory`](../../docs/core_catalog/bindings/document.lm2#L103508):**

  ```lm2
  document.sheet\xlsxio\xlsxioread_open_memory(input_data input_datalen input_freedata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxioread_close()

  </details>

  **C implementation:** [xlsxio_read.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-605)

  Source: [xlsxio_read.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-111) · [LMX adapter: document.lm2:103496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103496) · [xlsxio_read.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-118) · [LMX adapter: document.lm2:103496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103496)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_107dec41e596c56e).

  <a id="reading-method-capi_107dec41e596c56e"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xlsxioread_process`](../../docs/core_catalog/bindings/document.lm2#L103546)

  process all rows and columns of a worksheet in an .xlsx file

  **Result:** zero on success, non-zero on error

  **Call shape [`xlsxioread_process`](../../docs/core_catalog/bindings/document.lm2#L103546):**

  ```lm2
  document.sheet\xlsxio\xlsxioread_process(input_handle input_sheetname input_flags input_cell_callback input_row_callback input_callbackdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxioread_process_row_callback_fn
  sa: xlsxioread_process_cell_callback_fn

  </details>

  **C implementation:** [xlsxio_read.c:1321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1321)

  Source: [xlsxio_read.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-186) · [LMX adapter: document.lm2:103529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103529) · [xlsxio_read.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-197) · [LMX adapter: document.lm2:103529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103529)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_849fdb384d78db55).

  <a id="reading-method-capi_849fdb384d78db55"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xlsxiowrite_close`](../../docs/core_catalog/bindings/document.lm2#L103861)

  close .xlsx file

  **Result:** zero on success, non-zero on error

  **Call shape [`xlsxiowrite_close`](../../docs/core_catalog/bindings/document.lm2#L103861):**

  ```lm2
  document.sheet\xlsxio\xlsxiowrite_close(input_handle)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxiowrite_open()

  </details>

  **C implementation:** [xlsxio_write.c:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-790)

  Source: [xlsxio_write.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-90) · [LMX adapter: document.lm2:103854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103854) · [xlsxio_write.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-95) · [LMX adapter: document.lm2:103854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103854)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_c7dab37e1f0e013c).

  <a id="reading-method-capi_c7dab37e1f0e013c"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xlsxiowrite_get_version`](../../docs/core_catalog/bindings/document.lm2#L103746)

  get xlsxio_write version

  **Call shape [`xlsxiowrite_get_version`](../../docs/core_catalog/bindings/document.lm2#L103746):**

  ```lm2
  document.sheet\xlsxio\xlsxiowrite_get_version(input_pmajor input_pminor input_pmicro)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  #define CALCULATE_COLUMN_WIDTH(characters) ((double)characters + .75)

  sa: xlsxiowrite_get_version_string()

  </details>

  **C implementation:** [xlsxio_write.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-74)

  Source: [xlsxio_write.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-70) · [xlsxio_write.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-65) · [LMX adapter: document.lm2:103730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103730)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_7532dd7e7737976d).

  <a id="reading-method-capi_7532dd7e7737976d"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xlsxiowrite_get_version_string`](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_17dde5691e77b755)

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

  <a id="reading-method-capi_17dde5691e77b755"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

- [`document.sheet\xlsxiowrite_open`](../../docs/core_catalog/bindings/document.lm2#L103468)

  create and open .xlsx file

  **Result:** write handle for .xlsx object or NULL on error

  **Call shape [`xlsxiowrite_open`](../../docs/core_catalog/bindings/document.lm2#L103468):**

  ```lm2
  document.sheet\xlsxio\xlsxiowrite_open(input_filename input_sheetname)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: xlsxiowrite_close()

  </details>

  **C implementation:** [xlsxio_write.c:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-713)

  Source: [xlsxio_write.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-82) · [LMX adapter: document.lm2:103460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103460) · [xlsxio_write.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-88) · [LMX adapter: document.lm2:103460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103460)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_1dadf87a7cf6a4cc).

  <a id="reading-method-capi_1dadf87a7cf6a4cc"></a>

  [Explore: How spreadsheet files store cells, sheets and their relationships](../read.html?doc=html/reading/spreadsheets.en.md&lang=en)

[All operator groups](../operators.en.md)
