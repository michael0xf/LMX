# Spreadsheets

Spreadsheets — the libxls and XLSX I/O libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\sheet`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libxls | [Help](../../docs/core_catalog/bindings/knowledge_extra_libxls.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L105108) | Read legacy XLS workbooks and interpret their formatting and cell data. |
| XLSX I/O | [Help](../../docs/core_catalog/bindings/xlsxio_xlsxio.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L105695) | Reading and writing XLSX worksheets, rows and cells. |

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

- [`document\sheet\xls_cell`](../../docs/core_catalog/bindings/document.lm2#L105339)

  **Call shape [`xls_cell`](../../docs/core_catalog/bindings/document.lm2#L105339):**

  ```lm2
  document\sheet\libxls\xls_cell(input_pWS input_cellRow input_cellCol)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xls.c:1616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1616)

  Source: [xls.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L94)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_1f58092a9bb2c740).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_getColor`](../../docs/core_catalog/bindings/document.lm2#L105201)

  **Call shape [`xls_getColor`](../../docs/core_catalog/bindings/document.lm2#L105201):**

  ```lm2
  document\sheet\libxls\xls_getColor(input_color input_def)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlstool.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-465)

  Source: [xlstool.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_ae34785fdcd44863).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_getfcell`](../../docs/core_catalog/bindings/document.lm2#L105312)

  **Call shape [`xls_getfcell`](../../docs/core_catalog/bindings/document.lm2#L105312):**

  ```lm2
  document\sheet\libxls\xls_getfcell(input_pWB input_cell input_label)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlstool.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-650)

  Source: [xlstool.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_6cfd47a35de98340).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_row`](../../docs/core_catalog/bindings/document.lm2#L105325)

  utility function

  **Call shape [`xls_row`](../../docs/core_catalog/bindings/document.lm2#L105325):**

  ```lm2
  document\sheet\libxls\xls_row(input_pWS input_cellRow)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xls.c:1605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1605)

  Source: [xls.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L92) · [xls.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L93)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_57b635c37b2d674b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_showCell`](../../docs/core_catalog/bindings/document.lm2#L105385)

  **Call shape [`xls_showCell`](../../docs/core_catalog/bindings/document.lm2#L105385):**

  ```lm2
  document\sheet\libxls\xls_showCell(input_cell)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlstool.c:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-581)

  Source: [xlstool.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_c7c4829f272a522e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_showColinfo`](../../docs/core_catalog/bindings/document.lm2#L105394)

  **Call shape [`xls_showColinfo`](../../docs/core_catalog/bindings/document.lm2#L105394):**

  ```lm2
  document\sheet\libxls\xls_showColinfo(input_col)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlstool.c:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-563)

  Source: [xlstool.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_51680f100faddefa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_showROW`](../../docs/core_catalog/bindings/document.lm2#L105421)

  **Call shape [`xls_showROW`](../../docs/core_catalog/bindings/document.lm2#L105421):**

  ```lm2
  document\sheet\libxls\xls_showROW(input_row)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlstool.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-551)

  Source: [xlstool.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_b1c61a26b91b3cbd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xlsxioread_sheet_last_column_index`](../../docs/core_catalog/bindings/document.lm2#L106210)

  get index of last column read from current row in worksheet (returns 0 if no column was read yet)

  **Call shape [`xlsxioread_sheet_last_column_index`](../../docs/core_catalog/bindings/document.lm2#L106210):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_last_column_index(input_sheethandle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlsxio_read.c:1311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1311)

  Source: [xlsxio_read.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L235) · [xlsxio_read.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L239)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_85ce5360743d7f46).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheet_last_row_index`](../../docs/core_catalog/bindings/document.lm2#L106216)

  get index of last row read from worksheet (returns 0 if no row was read yet)

  **Call shape [`xlsxioread_sheet_last_row_index`](../../docs/core_catalog/bindings/document.lm2#L106216):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_last_row_index(input_sheethandle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlsxio_read.c:1306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1306)

  Source: [xlsxio_read.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L229) · [xlsxio_read.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L233)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_cf1e0de7a69dedbd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheet_next_cell`](../../docs/core_catalog/bindings/document.lm2#L106248)

  get next cell from worksheet

  **Result:** value (caller must free the result using xlsxioread_free()) or NULL if no more cells are available in the current row

  **Call shape [`xlsxioread_sheet_next_cell`](../../docs/core_catalog/bindings/document.lm2#L106248):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_next_cell(input_sheethandle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlsxio_read.c:1525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1525)

  Source: [xlsxio_read.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L270) · [xlsxio_read.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L276)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_c33f072b8320031d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheet_next_cell_datetime`](../../docs/core_catalog/bindings/document.lm2#L105987)

  get next cell from worksheet as date and time data

  **Result:** non-zero if a new cell was available in the current row

  **Call shape [`xlsxioread_sheet_next_cell_datetime`](../../docs/core_catalog/bindings/document.lm2#L105987):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_next_cell_datetime(input_sheethandle input_pvalue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlsxio_read.c:1634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1634)

  Source: [xlsxio_read.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L306) · [xlsxio_read.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L313)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_78083f17b8e27f2e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheet_next_cell_float`](../../docs/core_catalog/bindings/document.lm2#L105944)

  get next cell from worksheet as a floating point value

  **Result:** non-zero if a new cell was available in the current row

  **Call shape [`xlsxioread_sheet_next_cell_float`](../../docs/core_catalog/bindings/document.lm2#L105944):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_next_cell_float(input_sheethandle input_pvalue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlsxio_read.c:1623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1623)

  Source: [xlsxio_read.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L297) · [xlsxio_read.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L304)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_f6720120dacee81d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheet_next_cell_int`](../../docs/core_catalog/bindings/document.lm2#L105958)

  get next cell from worksheet as an integer

  **Result:** non-zero if a new cell was available in the current row

  **Call shape [`xlsxioread_sheet_next_cell_int`](../../docs/core_catalog/bindings/document.lm2#L105958):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_next_cell_int(input_sheethandle input_pvalue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlsxio_read.c:1607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1607)

  Source: [xlsxio_read.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L288) · [xlsxio_read.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L295)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_c91a313c73523c8a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheet_next_cell_string`](../../docs/core_catalog/bindings/document.lm2#L105973)

  get next cell from worksheet as a string

  **Result:** non-zero if a new cell was available in the current row

  **Call shape [`xlsxioread_sheet_next_cell_string`](../../docs/core_catalog/bindings/document.lm2#L105973):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_next_cell_string(input_sheethandle input_pvalue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlsxio_read.c:1595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1595)

  Source: [xlsxio_read.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L278) · [xlsxio_read.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L286)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_47be77d0787c74b8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheet_next_row`](../../docs/core_catalog/bindings/document.lm2#L106200)

  get next row from worksheet (to be called before each row)

  **Result:** non-zero if a new row is available

  **Call shape [`xlsxioread_sheet_next_row`](../../docs/core_catalog/bindings/document.lm2#L106200):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_next_row(input_sheethandle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlsxio_read.c:1502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1502)

  Source: [xlsxio_read.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L263) · [xlsxio_read.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L268)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_93109e54cdf2bc27).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_add_cell_datetime`](../../docs/core_catalog/bindings/document.lm2#L106083)

  add a cell with date and time data

  **Call shape [`xlsxiowrite_add_cell_datetime`](../../docs/core_catalog/bindings/document.lm2#L106083):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_add_cell_datetime(input_handle input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlsxio_write.c:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-1054)

  Source: [xlsxio_write.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L147) · [xlsxio_write.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L152)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_a4b155b0a97fc12b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_add_cell_float`](../../docs/core_catalog/bindings/document.lm2#L106030)

  add a cell with floating point data

  **Call shape [`xlsxiowrite_add_cell_float`](../../docs/core_catalog/bindings/document.lm2#L106030):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_add_cell_float(input_handle input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlsxio_write.c:1049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-1049)

  Source: [xlsxio_write.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L140) · [xlsxio_write.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_a01ed746aff697cb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_add_cell_int`](../../docs/core_catalog/bindings/document.lm2#L106043)

  add a cell with integer data

  **Call shape [`xlsxiowrite_add_cell_int`](../../docs/core_catalog/bindings/document.lm2#L106043):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_add_cell_int(input_handle input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlsxio_write.c:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-1044)

  Source: [xlsxio_write.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L133) · [xlsxio_write.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_941cc99e6c74759c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_add_cell_string`](../../docs/core_catalog/bindings/document.lm2#L106000)

  add a cell with string data

  **Call shape [`xlsxiowrite_add_cell_string`](../../docs/core_catalog/bindings/document.lm2#L106000):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_add_cell_string(input_handle input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlsxio_write.c:1032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-1032)

  Source: [xlsxio_write.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L126) · [xlsxio_write.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_b8cc93078719cbc4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_add_column`](../../docs/core_catalog/bindings/document.lm2#L106017)

  add a column cell

  **Call shape [`xlsxiowrite_add_column`](../../docs/core_catalog/bindings/document.lm2#L106017):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_add_column(input_handle input_name input_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlsxio_write.c:1015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-1015)

  Source: [xlsxio_write.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L114) · [xlsxio_write.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L124)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_ab90d0aeee5f2d07).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_next_row`](../../docs/core_catalog/bindings/document.lm2#L106312)

  mark the end of a row (next cell will start on a new row)

  **Call shape [`xlsxiowrite_next_row`](../../docs/core_catalog/bindings/document.lm2#L106312):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_next_row(input_handle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlsxio_write.c:1071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-1071)

  Source: [xlsxio_write.c:1059](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/lib/xlsxio_write.c#L1059) · [xlsxio_write.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_08dda6b982f5c8e4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_set_detection_rows`](../../docs/core_catalog/bindings/document.lm2#L106070)

  specify how many initial rows will be buffered in memory to determine column widths

  **Call shape [`xlsxiowrite_set_detection_rows`](../../docs/core_catalog/bindings/document.lm2#L106070):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_set_detection_rows(input_handle input_rows)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlsxio_write.c:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-998)

  Source: [xlsxio_write.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L97) · [xlsxio_write.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_9607109599d02be9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_set_row_height`](../../docs/core_catalog/bindings/document.lm2#L106057)

  specify the row height to use for the current and next rows

  **Call shape [`xlsxiowrite_set_row_height`](../../docs/core_catalog/bindings/document.lm2#L106057):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_set_row_height(input_handle input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlsxio_write.c:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-1010)

  Source: [xlsxio_write.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L106) · [xlsxio_write.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_4157a6593ace0f67).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

<a id="example-capi_ae34785fdcd44863"></a>
### Call template: `document\sheet\xls_getColor`

Map palette index 8 to black RGB value 0.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        document\sheet\libxls\const_WORD: color
        document\sheet\libxls\WORD: def
        return: document\sheet\libxls\DWORD
        run:
            return: document\sheet\xls_getColor(color def)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `color` | `8` — BIFF palette index of black in this retained default table. |
| `def` | `0` — Valid fallback table slot, unused for this index. |

The check expects the native result: `0`.

[LMX example](../../docs/core_catalog/bindings/knowledge_extra_libxls.help.lm2#L52) · [LMX test](../../docs/core_catalog/bindings/knowledge_extra_libxls.help.lm2#L66)

Test execution status: `NOT_RUN`.

<a id="example-capi_85ce5360743d7f46"></a>
### Call template: `document\sheet\xlsxioread_sheet_last_column_index`

Read two present cells A1 and B1 from the first row of a small workbook, then report current column 2.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        document\sheet\xlsxio\xlsxioreadersheet: sheethandle
        return: document\sheet\xlsxio\DLL_EXPORT_XLSXIO_size_t
        run:
            return: document\sheet\xlsxioread_sheet_last_column_index(sheethandle)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `sheethandle` | A live xlsxioreadersheet opened with flags=0 on a fixture workbook whose first row contains A1=7 and B1=LMX, after a successful next-row operation and two successful next-cell reads. |

Conditions of this example:

- The fixture checks the reader, sheet and cell-read results before this accessor. Both cells are present, so no padding or skip-extra-cell behavior is involved.
- Use the retained MiniZip/Expat stack and matching XLSXIO character profile.
- The fixture frees returned cell strings with xlsxioread_free, keeps the sheet and reader open through the query, then closes the sheet before its reader.

The check expects the native result: `2`.

[LMX example](../../docs/core_catalog/bindings/xlsxio_xlsxio.help.lm2#L49) · [LMX test](../../docs/core_catalog/bindings/xlsxio_xlsxio.help.lm2#L62)

Test execution status: `NOT_RUN`.

<a id="purpose-sheets"></a>
## Worksheets and workbooks

A workbook contains sheets that can be listed and opened by name. Streaming reading advances through rows and cells; close a sheet before releasing its workbook.

| Arguments | Meaning and use |
| --- | --- |
| `handle`, `sheethandle`, `sheetlisthandle`, `pWB`, `pWS`, `sheetname` | An open workbook, worksheet or sheet list; a name selects a sheet/file. Each handle is used with its own library’s operations. |
| `callback`, `callbackdata`, `flags` | Row/cell callbacks with user state, an in-memory source and its length/encoding. OutError receives open/parse errors; freedata controls buffer ownership. |

- [`document\sheet\xls_getWorkSheet`](../../docs/core_catalog/bindings/document.lm2#L105298)

  **Call shape [`xls_getWorkSheet`](../../docs/core_catalog/bindings/document.lm2#L105298):**

  ```lm2
  document\sheet\libxls\xls_getWorkSheet(input_pWB input_num)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xls.c:1445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1445)

  Source: [xls.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_ebc55cf8cb3dc39b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_parseWorkSheet`](../../docs/core_catalog/bindings/document.lm2#L105491)

  **Call shape [`xls_parseWorkSheet`](../../docs/core_catalog/bindings/document.lm2#L105491):**

  ```lm2
  document\sheet\libxls\xls_parseWorkSheet(input_pWS)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xls.c:1268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1268)

  Source: [xls.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_3dc46c6009dda7cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xlsxioread_list_sheets`](../../docs/core_catalog/bindings/document.lm2#L105930)

  list worksheets in .xlsx file

  **Call shape [`xlsxioread_list_sheets`](../../docs/core_catalog/bindings/document.lm2#L105930):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_list_sheets(input_handle input_callback input_callbackdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlsxio_read.c:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-804)

  Source: [xlsxio_read.c:803](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/lib/xlsxio_read.c#L803) · [xlsxio_read.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L136)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_e87ef7dcf5091c48).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheet_close`](../../docs/core_catalog/bindings/document.lm2#L106236)

  close worksheet

  **Call shape [`xlsxioread_sheet_close`](../../docs/core_catalog/bindings/document.lm2#L106236):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_close(input_sheethandle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlsxio_read.c:1486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1486)

  Source: [xlsxio_read.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L257) · [xlsxio_read.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L261)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_d8589d412f9b74a6).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheet_flags`](../../docs/core_catalog/bindings/document.lm2#L106226)

  get flags used to open worksheet

  **Call shape [`xlsxioread_sheet_flags`](../../docs/core_catalog/bindings/document.lm2#L106226):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_flags(input_sheethandle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlsxio_read.c:1316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1316)

  Source: [xlsxio_read.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L241) · [xlsxio_read.h:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L245)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_df3a4842457b8333).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheet_open`](../../docs/core_catalog/bindings/document.lm2#L105893)

  open worksheet

  **Result:** read handle for worksheet object or NULL in case of error

  **Call shape [`xlsxioread_sheet_open`](../../docs/core_catalog/bindings/document.lm2#L105893):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_open(input_handle input_sheetname input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlsxio_read.c:1471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1471)

  Source: [xlsxio_read.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L247) · [xlsxio_read.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L255)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_dba8273eb57c1e31).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheetlist_close`](../../docs/core_catalog/bindings/document.lm2#L106269)

  close worksheet

  **Call shape [`xlsxioread_sheetlist_close`](../../docs/core_catalog/bindings/document.lm2#L106269):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheetlist_close(input_sheetlisthandle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlsxio_read.c:1439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1439)

  Source: [xlsxio_read.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L211) · [xlsxio_read.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L215)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_9d6dda828b04ad51).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheetlist_next`](../../docs/core_catalog/bindings/document.lm2#L106280)

  get next worksheet name

  **Result:** name of worksheet or NULL if no more worksheets are available

  **Call shape [`xlsxioread_sheetlist_next`](../../docs/core_catalog/bindings/document.lm2#L106280):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheetlist_next(input_sheetlisthandle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlsxio_read.c:1456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1456)

  Source: [xlsxio_read.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L217) · [xlsxio_read.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L222)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_a10b1e417d45444b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheetlist_open`](../../docs/core_catalog/bindings/document.lm2#L106178)

  open list of worksheet names

  **Call shape [`xlsxioread_sheetlist_open`](../../docs/core_catalog/bindings/document.lm2#L106178):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheetlist_open(input_handle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlsxio_read.c:1408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1408)

  Source: [xlsxio_read.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L204) · [xlsxio_read.h:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L209)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_18754a1dc848a110).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

<a id="purpose-files"></a>
## Reading, writing and options

Opening a workbook creates a reader or writer context. XLS and XLSX use different libraries; text helpers convert cell text and names to the required encoding.

| Arguments | Meaning and use |
| --- | --- |
| `pWB`, `handle`, `sheetname`, `filename`, `pWS`, `filehandle` | An open workbook, worksheet or sheet list; a name selects a sheet/file. Each handle is used with its own library’s operations. |
| `len`, `data`, `charset`, `outError`, `callbackdata`, `cell_callback`, `row_callback`, `handler` | Row/cell callbacks with user state, an in-memory source and its length/encoding. OutError receives open/parse errors; freedata controls buffer ownership. |

- [`document\sheet\codepage_decode`](../../docs/core_catalog/bindings/document.lm2#L105262)

  Convert BIFF5 string or compressed BIFF8 string to the encoding desired by the workbook. Returns a NUL-terminated string

  **Call shape [`codepage_decode`](../../docs/core_catalog/bindings/document.lm2#L105262):**

  ```lm2
  document\sheet\libxls\codepage_decode(input_s input_len input_pWB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlstool.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-327)

  Source: [xlstool.c:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/src/xlstool.c#L325) · [xlstool.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_f91225f3e3679465).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\get_string`](../../docs/core_catalog/bindings/document.lm2#L105246)

  Read and decode string

  **Call shape [`get_string`](../../docs/core_catalog/bindings/document.lm2#L105246):**

  ```lm2
  document\sheet\libxls\get_string(input_s input_len input_is2 input_pWB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlstool.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-392)

  Source: [xlstool.c:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/src/xlstool.c#L391) · [xlstool.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_4d6e3214891075f1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\transcode_utf16_to_utf8`](../../docs/core_catalog/bindings/document.lm2#L105229)

  Convert unicode string to UTF-8

  **Call shape [`transcode_utf16_to_utf8`](../../docs/core_catalog/bindings/document.lm2#L105229):**

  ```lm2
  document\sheet\libxls\transcode_utf16_to_utf8(input_s input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlstool.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-353)

  Source: [xlstool.c:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/src/xlstool.c#L352) · [xlstool.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_01b131cd2962fa7a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\unicode_decode`](../../docs/core_catalog/bindings/document.lm2#L105270)

  Convert unicode string to the encoding desired by the workbook

  **Call shape [`unicode_decode`](../../docs/core_catalog/bindings/document.lm2#L105270):**

  ```lm2
  document\sheet\libxls\unicode_decode(input_s input_len input_pWB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlstool.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-361)

  Source: [xlstool.c:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/src/xlstool.c#L360) · [xlstool.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_be2c6a85a71d6ef9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\verbose`](../../docs/core_catalog/bindings/document.lm2#L105376)

  Display string if in debug mode

  **Call shape [`verbose`](../../docs/core_catalog/bindings/document.lm2#L105376):**

  ```lm2
  document\sheet\libxls\verbose(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlstool.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-141)

  Source: [xlstool.c:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/src/xlstool.c#L140) · [xlstool.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_7c4fafdf5f185b00).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls`](../../docs/core_catalog/bindings/document.lm2#L105189)

  **Call shape [`xls`](../../docs/core_catalog/bindings/document.lm2#L105189):**

  ```lm2
  document\sheet\libxls\xls(input_debug)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xls.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-121)

  Source: [xls.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_98e5bc973eafaddd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_close_WB`](../../docs/core_catalog/bindings/document.lm2#L105459)

  **Call shape [`xls_close_WB`](../../docs/core_catalog/bindings/document.lm2#L105459):**

  ```lm2
  document\sheet\libxls\xls_close_WB(input_pWB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xls.c:1629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1629)

  Source: [xls.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_d67d553341954d94).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_close_WS`](../../docs/core_catalog/bindings/document.lm2#L105482)

  **Call shape [`xls_close_WS`](../../docs/core_catalog/bindings/document.lm2#L105482):**

  ```lm2
  document\sheet\libxls\xls_close_WS(input_pWS)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xls.c:1708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1708)

  Source: [xls.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_1821ddb66162cc4a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_close_summaryInfo`](../../docs/core_catalog/bindings/document.lm2#L105430)

  **Call shape [`xls_close_summaryInfo`](../../docs/core_catalog/bindings/document.lm2#L105430):**

  ```lm2
  document\sheet\libxls\xls_close_summaryInfo(input_pSI)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xls.c:1775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1775)

  Source: [xls.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_bea9aa3ea4ae67f0).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_getCSS`](../../docs/core_catalog/bindings/document.lm2#L105440)

  **Call shape [`xls_getCSS`](../../docs/core_catalog/bindings/document.lm2#L105440):**

  ```lm2
  document\sheet\libxls\xls_getCSS(input_pWB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlstool.c:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-737)

  Source: [xlstool.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_d84bf9d1ce5965e3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_getError`](../../docs/core_catalog/bindings/document.lm2#L105611)

  **Call shape [`xls_getError`](../../docs/core_catalog/bindings/document.lm2#L105611):**

  ```lm2
  document\sheet\libxls\xls_getError(input_code)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xls.c:1738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1738)

  Source: [xls.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_2cacd2a0f64e557d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_getVersion`](../../docs/core_catalog/bindings/document.lm2#L105348)

  **Call shape [`xls_getVersion`](../../docs/core_catalog/bindings/document.lm2#L105348):**

  ```lm2
  document\sheet\libxls\xls_getVersion()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [xls.c:1733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1733)

  Source: [xls.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_30011475b41714eb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_open`](../../docs/core_catalog/bindings/document.lm2#L105179)

  Historical API

  **Call shape [`xls_open`](../../docs/core_catalog/bindings/document.lm2#L105179):**

  ```lm2
  document\sheet\libxls\xls_open(input_file input_charset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xls.c:1574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1574)

  Source: [xls.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L82) · [xls.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_522df0bb30c79432).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_open_buffer`](../../docs/core_catalog/bindings/document.lm2#L105286)

  **Call shape [`xls_open_buffer`](../../docs/core_catalog/bindings/document.lm2#L105286):**

  ```lm2
  document\sheet\libxls\xls_open_buffer(input_data input_data_len input_charset input_outError)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xls.c:1592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1592)

  Source: [xls.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_fd9de24b3fa4b246).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_open_file`](../../docs/core_catalog/bindings/document.lm2#L105216)

  Preferred API charset - convert 16bit strings within the spread sheet to this 8-bit encoding (UTF-8 default)

  **Call shape [`xls_open_file`](../../docs/core_catalog/bindings/document.lm2#L105216):**

  ```lm2
  document\sheet\libxls\xls_open_file(input_file input_charset input_outError)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xls.c:1579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1579)

  Source: [xls.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L75) · [xls.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_c3173d4f986fb965).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_parseWorkBook`](../../docs/core_catalog/bindings/document.lm2#L105473)

  **Call shape [`xls_parseWorkBook`](../../docs/core_catalog/bindings/document.lm2#L105473):**

  ```lm2
  document\sheet\libxls\xls_parseWorkBook(input_pWB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xls.c:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-863)

  Source: [xls.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_cb8934b986ec8584).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_set_formula_hander`](../../docs/core_catalog/bindings/document.lm2#L105630)

  **Call shape [`xls_set_formula_hander`](../../docs/core_catalog/bindings/document.lm2#L105630):**

  ```lm2
  document\sheet\libxls\xls_set_formula_hander(input_handler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xls.c:1912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1912)

  Source: [xls.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_4a03f59f5356a653).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_showBOF`](../../docs/core_catalog/bindings/document.lm2#L105357)

  **Call shape [`xls_showBOF`](../../docs/core_catalog/bindings/document.lm2#L105357):**

  ```lm2
  document\sheet\libxls\xls_showBOF(input_bof)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlstool.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-513)

  Source: [xlstool.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_8a0df3afbdacee4a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_showBookInfo`](../../docs/core_catalog/bindings/document.lm2#L105464)

  **Call shape [`xls_showBookInfo`](../../docs/core_catalog/bindings/document.lm2#L105464):**

  ```lm2
  document\sheet\libxls\xls_showBookInfo(input_pWB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlstool.c:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-482)

  Source: [xlstool.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_b918a3a435f86934).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_showFont`](../../docs/core_catalog/bindings/document.lm2#L105403)

  **Call shape [`xls_showFont`](../../docs/core_catalog/bindings/document.lm2#L105403):**

  ```lm2
  document\sheet\libxls\xls_showFont(input_font)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlstool.c:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-599)

  Source: [xlstool.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_350c63804c7d8663).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_showFormat`](../../docs/core_catalog/bindings/document.lm2#L105412)

  **Call shape [`xls_showFormat`](../../docs/core_catalog/bindings/document.lm2#L105412):**

  ```lm2
  document\sheet\libxls\xls_showFormat(input_format)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlstool.c:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-627)

  Source: [xlstool.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_61d28ee1b1af92fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_showXF`](../../docs/core_catalog/bindings/document.lm2#L105366)

  **Call shape [`xls_showXF`](../../docs/core_catalog/bindings/document.lm2#L105366):**

  ```lm2
  document\sheet\libxls\xls_showXF(input_xf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlstool.c:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-633)

  Source: [xlstool.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_dedeebe76c3fb80a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_summaryInfo`](../../docs/core_catalog/bindings/document.lm2#L105451)

  http://poi.apache.org/hpsf/internals.html or google "DocumentSummaryInformation and UserDefined Property Sets" and look for MSDN hits

  **Call shape [`xls_summaryInfo`](../../docs/core_catalog/bindings/document.lm2#L105451):**

  ```lm2
  document\sheet\libxls\xls_summaryInfo(input_pWB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xls.c:1762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1762)

  Source: [xls.c:1757](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/src/xls.c#L1757) · [xls.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#method-capi_530214781561285b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xlsxioread_close`](../../docs/core_catalog/bindings/document.lm2#L106168)

  close .xlsx file

  **Call shape [`xlsxioread_close`](../../docs/core_catalog/bindings/document.lm2#L106168):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_close(input_handle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlsxio_read.c:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-646)

  Source: [xlsxio_read.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L120) · [xlsxio_read.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L124)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_11a525c6caed3e82).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_free`](../../docs/core_catalog/bindings/document.lm2#L106094)

  free memory allocated by the library

  **Call shape [`xlsxioread_free`](../../docs/core_catalog/bindings/document.lm2#L106094):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_free(input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlsxio_read.c:1650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1650)

  Source: [xlsxio_read.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L315) · [xlsxio_read.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L320)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_2eb5cd088f181547).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_get_version`](../../docs/core_catalog/bindings/document.lm2#L106109)

  get xlsxio_write version

  **Call shape [`xlsxioread_get_version`](../../docs/core_catalog/bindings/document.lm2#L106109):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_get_version(input_pmajor input_pminor input_pmicro)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlsxio_read.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-140)

  Source: [xlsxio_read.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L80) · [xlsxio_read.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_0e69d1224d59f5f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_get_version_string`](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_1c4ef32bf739d583)

  get xlsxio_write version string

  **Result:** version string

  **Call form `xlsxioread_get_version_string`:** C99 f() does not establish the argument contract

  **C implementation:** [xlsxio_read.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-150)

  Source: [xlsxio_read.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L88) · [xlsxio_read.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_1c4ef32bf739d583).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_open`](../../docs/core_catalog/bindings/document.lm2#L105848)

  open .xlsx file

  **Result:** read handle for .xlsx object or NULL on error

  **Call shape [`xlsxioread_open`](../../docs/core_catalog/bindings/document.lm2#L105848):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_open(input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlsxio_read.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-379)

  Source: [xlsxio_read.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L97) · [xlsxio_read.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_210bdec5f25235a8).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_open_filehandle`](../../docs/core_catalog/bindings/document.lm2#L105860)

  open .xlsx file

  **Result:** read handle for .xlsx object or NULL on error

  **Call shape [`xlsxioread_open_filehandle`](../../docs/core_catalog/bindings/document.lm2#L105860):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_open_filehandle(input_filehandle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlsxio_read.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-464)

  Source: [xlsxio_read.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L104) · [xlsxio_read.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L109)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_c8d6d5641837eaad).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_open_memory`](../../docs/core_catalog/bindings/document.lm2#L105877)

  open .xlsx from memory buffer

  **Result:** read handle for .xlsx object or NULL on error

  **Call shape [`xlsxioread_open_memory`](../../docs/core_catalog/bindings/document.lm2#L105877):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_open_memory(input_data input_datalen input_freedata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlsxio_read.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-605)

  Source: [xlsxio_read.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L111) · [xlsxio_read.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_107dec41e596c56e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_process`](../../docs/core_catalog/bindings/document.lm2#L105915)

  process all rows and columns of a worksheet in an .xlsx file

  **Result:** zero on success, non-zero on error

  **Call shape [`xlsxioread_process`](../../docs/core_catalog/bindings/document.lm2#L105915):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_process(input_handle input_sheetname input_flags input_cell_callback input_row_callback input_callbackdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlsxio_read.c:1321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1321)

  Source: [xlsxio_read.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L186) · [xlsxio_read.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L197)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_849fdb384d78db55).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_close`](../../docs/core_catalog/bindings/document.lm2#L106302)

  close .xlsx file

  **Result:** zero on success, non-zero on error

  **Call shape [`xlsxiowrite_close`](../../docs/core_catalog/bindings/document.lm2#L106302):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_close(input_handle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlsxio_write.c:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-790)

  Source: [xlsxio_write.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L90) · [xlsxio_write.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_c7dab37e1f0e013c).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_get_version`](../../docs/core_catalog/bindings/document.lm2#L106117)

  get xlsxio_write version

  **Call shape [`xlsxiowrite_get_version`](../../docs/core_catalog/bindings/document.lm2#L106117):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_get_version(input_pmajor input_pminor input_pmicro)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlsxio_write.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-74)

  Source: [xlsxio_write.c:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/lib/xlsxio_write.c#L70) · [xlsxio_write.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_7532dd7e7737976d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_get_version_string`](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_17dde5691e77b755)

  get xlsxio_write version string

  **Result:** version string

  **Call form `xlsxiowrite_get_version_string`:** C99 f() does not establish the argument contract

  **C implementation:** [xlsxio_write.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-84)

  Source: [xlsxio_write.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L73) · [xlsxio_write.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_17dde5691e77b755).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_open`](../../docs/core_catalog/bindings/document.lm2#L105837)

  create and open .xlsx file

  **Result:** write handle for .xlsx object or NULL on error

  **Call shape [`xlsxiowrite_open`](../../docs/core_catalog/bindings/document.lm2#L105837):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_open(input_filename input_sheetname)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlsxio_write.c:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-713)

  Source: [xlsxio_write.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L82) · [xlsxio_write.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_1dadf87a7cf6a4cc).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

[All operator groups](../operators.en.md)
