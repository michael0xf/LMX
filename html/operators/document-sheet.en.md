# Spreadsheets

Spreadsheets — the libxls and XLSX I/O libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\sheet`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libxls | [Help](../../docs/core_catalog/bindings/knowledge_extra_libxls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L116884) | Read legacy XLS workbooks and interpret their formatting and cell data. |
| XLSX I/O | [Help](../../docs/core_catalog/bindings/xlsxio_xlsxio.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L117544) | Reading and writing XLSX worksheets, rows and cells. |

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

- [`document\sheet\xls_cell`](../../docs/core_catalog/bindings/document.lm2#L118241)
- [`document\sheet\xls_getColor`](../../docs/core_catalog/bindings/document.lm2#L118246)
- [`document\sheet\xls_getfcell`](../../docs/core_catalog/bindings/document.lm2#L118250)
- [`document\sheet\xls_row`](../../docs/core_catalog/bindings/document.lm2#L118256)
- [`document\sheet\xls_showCell`](../../docs/core_catalog/bindings/document.lm2#L118260)
- [`document\sheet\xls_showColinfo`](../../docs/core_catalog/bindings/document.lm2#L118261)
- [`document\sheet\xls_showROW`](../../docs/core_catalog/bindings/document.lm2#L118264)
- [`document\sheet\xlsxioread_sheet_last_column_index`](../../docs/core_catalog/bindings/document.lm2#L118278) — get index of last column read from current row in worksheet (returns 0 if no column was read yet)
- [`document\sheet\xlsxioread_sheet_last_row_index`](../../docs/core_catalog/bindings/document.lm2#L118279) — get index of last row read from worksheet (returns 0 if no row was read yet)
- [`document\sheet\xlsxioread_sheet_next_cell`](../../docs/core_catalog/bindings/document.lm2#L118280) — get next cell from worksheet
- [`document\sheet\xlsxioread_sheet_next_cell_datetime`](../../docs/core_catalog/bindings/document.lm2#L118281) — get next cell from worksheet as date and time data
- [`document\sheet\xlsxioread_sheet_next_cell_float`](../../docs/core_catalog/bindings/document.lm2#L118282) — get next cell from worksheet as a floating point value
- [`document\sheet\xlsxioread_sheet_next_cell_int`](../../docs/core_catalog/bindings/document.lm2#L118283) — get next cell from worksheet as an integer
- [`document\sheet\xlsxioread_sheet_next_cell_string`](../../docs/core_catalog/bindings/document.lm2#L118284) — get next cell from worksheet as a string
- [`document\sheet\xlsxioread_sheet_next_row`](../../docs/core_catalog/bindings/document.lm2#L118285) — get next row from worksheet (to be called before each row)
- [`document\sheet\xlsxiowrite_add_cell_datetime`](../../docs/core_catalog/bindings/document.lm2#L118290) — add a cell with date and time data
- [`document\sheet\xlsxiowrite_add_cell_float`](../../docs/core_catalog/bindings/document.lm2#L118291) — add a cell with floating point data
- [`document\sheet\xlsxiowrite_add_cell_int`](../../docs/core_catalog/bindings/document.lm2#L118292) — add a cell with integer data
- [`document\sheet\xlsxiowrite_add_cell_string`](../../docs/core_catalog/bindings/document.lm2#L118293) — add a cell with string data
- [`document\sheet\xlsxiowrite_add_column`](../../docs/core_catalog/bindings/document.lm2#L118294) — add a column cell
- [`document\sheet\xlsxiowrite_next_row`](../../docs/core_catalog/bindings/document.lm2#L118298) — mark the end of a row (next cell will start on a new row)
- [`document\sheet\xlsxiowrite_set_detection_rows`](../../docs/core_catalog/bindings/document.lm2#L118300) — specify how many initial rows will be buffered in memory to determine column widths
- [`document\sheet\xlsxiowrite_set_row_height`](../../docs/core_catalog/bindings/document.lm2#L118301) — specify the row height to use for the current and next rows

<a id="example-capi_ae34785fdcd44863"></a>
### Example: `document\sheet\xls_getColor`

Map palette index 8 to black RGB value 0.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\sheet\libxls\prepared\xls_getColor(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `color` | `8` — BIFF palette index of black in this retained default table. |
| `def` | `0` — Valid fallback table slot, unused for this index. |

The example check expects: `0`.

[LMX example](../../docs/core_catalog/bindings/knowledge_extra_libxls.help.lmx#L50) · [LMX test](../../docs/core_catalog/bindings/knowledge_extra_libxls.help.lmx#L66)

<a id="example-capi_85ce5360743d7f46"></a>
### Example: `document\sheet\xlsxioread_sheet_last_column_index`

Read two present cells A1 and B1 from the first row of a small workbook, then report current column 2.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\sheet\xlsxio\prepared\xlsxioread_sheet_last_column_index(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_sheethandle` | A live xlsxioreadersheet opened with flags=0 on a fixture workbook whose first row contains A1=7 and B1=LMX, after a successful next-row operation and two successful next-cell reads. |

Conditions of this example:

- The fixture checks the reader, sheet and cell-read results before this accessor. Both cells are present, so no padding or skip-extra-cell behavior is involved.
- Use the retained MiniZip/Expat stack and matching XLSXIO character profile.
- The fixture frees returned cell strings with xlsxioread_free, keeps the sheet and reader open through the query, then closes the sheet before its reader.

The example check expects: `2`.

[LMX example](../../docs/core_catalog/bindings/xlsxio_xlsxio.help.lmx#L53) · [LMX test](../../docs/core_catalog/bindings/xlsxio_xlsxio.help.lmx#L74)

<a id="purpose-sheets"></a>
## Worksheets and workbooks

A workbook contains sheets that can be listed and opened by name. Streaming reading advances through rows and cells; close a sheet before releasing its workbook.

| Arguments | Meaning and use |
| --- | --- |
| `handle`, `sheethandle`, `sheetlisthandle`, `pWB`, `pWS`, `sheetname` | An open workbook, worksheet or sheet list; a name selects a sheet/file. Each handle is used with its own library’s operations. |
| `callback`, `callbackdata`, `flags` | Row/cell callbacks with user state, an in-memory source and its length/encoding. OutError receives open/parse errors; freedata controls buffer ownership. |

- [`document\sheet\xls_getWorkSheet`](../../docs/core_catalog/bindings/document.lm2#L118249)
- [`document\sheet\xls_parseWorkSheet`](../../docs/core_catalog/bindings/document.lm2#L118255)
- [`document\sheet\xlsxioread_list_sheets`](../../docs/core_catalog/bindings/document.lm2#L118271) — list worksheets in .xlsx file
- [`document\sheet\xlsxioread_sheet_close`](../../docs/core_catalog/bindings/document.lm2#L118276)
- [`document\sheet\xlsxioread_sheet_flags`](../../docs/core_catalog/bindings/document.lm2#L118277) — get flags used to open worksheet
- [`document\sheet\xlsxioread_sheet_open`](../../docs/core_catalog/bindings/document.lm2#L118286)
- [`document\sheet\xlsxioread_sheetlist_close`](../../docs/core_catalog/bindings/document.lm2#L118287)
- [`document\sheet\xlsxioread_sheetlist_next`](../../docs/core_catalog/bindings/document.lm2#L118288) — get next worksheet name
- [`document\sheet\xlsxioread_sheetlist_open`](../../docs/core_catalog/bindings/document.lm2#L118289) — open list of worksheet names

<a id="purpose-files"></a>
## Reading, writing and options

Opening a workbook creates a reader or writer context. XLS and XLSX use different libraries; text helpers convert cell text and names to the required encoding.

| Arguments | Meaning and use |
| --- | --- |
| `pWB`, `handle`, `sheetname`, `filename`, `pWS`, `filehandle` | An open workbook, worksheet or sheet list; a name selects a sheet/file. Each handle is used with its own library’s operations. |
| `len`, `data`, `charset`, `outError`, `callbackdata`, `cell_callback`, `row_callback`, `handler` | Row/cell callbacks with user state, an in-memory source and its length/encoding. OutError receives open/parse errors; freedata controls buffer ownership. |

- [`document\sheet\codepage_decode`](../../docs/core_catalog/bindings/document.lm2#L118235)
- [`document\sheet\get_string`](../../docs/core_catalog/bindings/document.lm2#L118236)
- [`document\sheet\transcode_utf16_to_utf8`](../../docs/core_catalog/bindings/document.lm2#L118237)
- [`document\sheet\unicode_decode`](../../docs/core_catalog/bindings/document.lm2#L118238)
- [`document\sheet\verbose`](../../docs/core_catalog/bindings/document.lm2#L118239)
- [`document\sheet\xls`](../../docs/core_catalog/bindings/document.lm2#L118240)
- [`document\sheet\xls_close_WB`](../../docs/core_catalog/bindings/document.lm2#L118242)
- [`document\sheet\xls_close_WS`](../../docs/core_catalog/bindings/document.lm2#L118243)
- [`document\sheet\xls_close_summaryInfo`](../../docs/core_catalog/bindings/document.lm2#L118244)
- [`document\sheet\xls_getCSS`](../../docs/core_catalog/bindings/document.lm2#L118245)
- [`document\sheet\xls_getError`](../../docs/core_catalog/bindings/document.lm2#L118247)
- [`document\sheet\xls_getVersion`](../../docs/core_catalog/bindings/document.lm2#L118248)
- [`document\sheet\xls_open`](../../docs/core_catalog/bindings/document.lm2#L118251)
- [`document\sheet\xls_open_buffer`](../../docs/core_catalog/bindings/document.lm2#L118252)
- [`document\sheet\xls_open_file`](../../docs/core_catalog/bindings/document.lm2#L118253)
- [`document\sheet\xls_parseWorkBook`](../../docs/core_catalog/bindings/document.lm2#L118254)
- [`document\sheet\xls_set_formula_hander`](../../docs/core_catalog/bindings/document.lm2#L118257)
- [`document\sheet\xls_showBOF`](../../docs/core_catalog/bindings/document.lm2#L118258)
- [`document\sheet\xls_showBookInfo`](../../docs/core_catalog/bindings/document.lm2#L118259)
- [`document\sheet\xls_showFont`](../../docs/core_catalog/bindings/document.lm2#L118262)
- [`document\sheet\xls_showFormat`](../../docs/core_catalog/bindings/document.lm2#L118263)
- [`document\sheet\xls_showXF`](../../docs/core_catalog/bindings/document.lm2#L118265)
- [`document\sheet\xls_summaryInfo`](../../docs/core_catalog/bindings/document.lm2#L118266)
- [`document\sheet\xlsxioread_close`](../../docs/core_catalog/bindings/document.lm2#L118267)
- [`document\sheet\xlsxioread_free`](../../docs/core_catalog/bindings/document.lm2#L118268) — free memory allocated by the library
- [`document\sheet\xlsxioread_get_version`](../../docs/core_catalog/bindings/document.lm2#L118269)
- [`document\sheet\xlsxioread_get_version_string`](../../docs/core_catalog/bindings/document.lm2#L118270) — get xlsxio_write version string
- [`document\sheet\xlsxioread_open`](../../docs/core_catalog/bindings/document.lm2#L118272)
- [`document\sheet\xlsxioread_open_filehandle`](../../docs/core_catalog/bindings/document.lm2#L118273)
- [`document\sheet\xlsxioread_open_memory`](../../docs/core_catalog/bindings/document.lm2#L118274) — open .xlsx from memory buffer
- [`document\sheet\xlsxioread_process`](../../docs/core_catalog/bindings/document.lm2#L118275) — process all rows and columns of a worksheet in an .xlsx file
- [`document\sheet\xlsxiowrite_close`](../../docs/core_catalog/bindings/document.lm2#L118295)
- [`document\sheet\xlsxiowrite_get_version`](../../docs/core_catalog/bindings/document.lm2#L118296)
- [`document\sheet\xlsxiowrite_get_version_string`](../../docs/core_catalog/bindings/document.lm2#L118297) — get xlsxio_write version string
- [`document\sheet\xlsxiowrite_open`](../../docs/core_catalog/bindings/document.lm2#L118299) — create and open .xlsx file

[All operator groups](../operators.en.md)
