# Spreadsheets

Spreadsheets — the libxls and XLSX I/O libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\sheet`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libxls | [Help](../../docs/core_catalog/bindings/knowledge_extra_libxls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3) | Read legacy XLS workbooks and interpret their formatting and cell data. |
| XLSX I/O | [Help](../../docs/core_catalog/bindings/xlsxio_xlsxio.help.lmx) | [Adapters](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3) | Reading and writing XLSX worksheets, rows and cells. |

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

- [`document\sheet\xls_cell`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L367)
- [`document\sheet\xls_getColor`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L429)
- [`document\sheet\xls_getfcell`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L478)
- [`document\sheet\xls_row`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L558)
- [`document\sheet\xls_showCell`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L607)
- [`document\sheet\xls_showColinfo`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L619)
- [`document\sheet\xls_showROW`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L655)
- [`document\sheet\xlsxioread_sheet_last_column_index`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L466) — get index of last column read from current row in worksheet (returns 0 if no column was read yet)
- [`document\sheet\xlsxioread_sheet_last_row_index`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L478) — get index of last row read from worksheet (returns 0 if no row was read yet)
- [`document\sheet\xlsxioread_sheet_next_cell`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L490) — get next cell from worksheet
- [`document\sheet\xlsxioread_sheet_next_cell_datetime`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L502) — get next cell from worksheet as date and time data
- [`document\sheet\xlsxioread_sheet_next_cell_float`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L515) — get next cell from worksheet as a floating point value
- [`document\sheet\xlsxioread_sheet_next_cell_int`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L528) — get next cell from worksheet as an integer
- [`document\sheet\xlsxioread_sheet_next_cell_string`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L541) — get next cell from worksheet as a string
- [`document\sheet\xlsxioread_sheet_next_row`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L554) — get next row from worksheet (to be called before each row)
- [`document\sheet\xlsxiowrite_add_cell_datetime`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L616) — add a cell with date and time data
- [`document\sheet\xlsxiowrite_add_cell_float`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L629) — add a cell with floating point data
- [`document\sheet\xlsxiowrite_add_cell_int`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L642) — add a cell with integer data
- [`document\sheet\xlsxiowrite_add_cell_string`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L655) — add a cell with string data
- [`document\sheet\xlsxiowrite_add_column`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L668) — add a column cell
- [`document\sheet\xlsxiowrite_next_row`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L719) — mark the end of a row (next cell will start on a new row)
- [`document\sheet\xlsxiowrite_set_detection_rows`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L744) — specify how many initial rows will be buffered in memory to determine column widths
- [`document\sheet\xlsxiowrite_set_row_height`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L757) — specify the row height to use for the current and next rows

<a id="example-capi_ae34785fdcd44863"></a>
### Example: `document\sheet\xls_getColor`

Map palette index 8 to black RGB value 0.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_knowledge_extra_libxls\capi_ae34785fdcd44863(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `color` | `8` — BIFF palette index of black in this retained default table. |
| `def` | `0` — Valid fallback table slot, unused for this index. |

The example check expects: `0`.

[LMX example](../../docs/core_catalog/bindings/knowledge_extra_libxls.help.lmx#L48) · [LMX test](../../docs/core_catalog/bindings/knowledge_extra_libxls.help.lmx#L65)

<a id="example-capi_85ce5360743d7f46"></a>
### Example: `document\sheet\xlsxioread_sheet_last_column_index`

Read two present cells A1 and B1 from the first row of a small workbook, then report current column 2.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_xlsxio_xlsxio\capi_85ce5360743d7f46(request := activeRequest)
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

[LMX example](../../docs/core_catalog/bindings/xlsxio_xlsxio.help.lmx#L51) · [LMX test](../../docs/core_catalog/bindings/xlsxio_xlsxio.help.lmx#L73)

<a id="purpose-sheets"></a>
## Worksheets and workbooks

A workbook contains sheets that can be listed and opened by name. Streaming reading advances through rows and cells; close a sheet before releasing its workbook.

| Arguments | Meaning and use |
| --- | --- |
| `handle`, `sheethandle`, `sheetlisthandle`, `pWB`, `pWS`, `sheetname` | An open workbook, worksheet or sheet list; a name selects a sheet/file. Each handle is used with its own library’s operations. |
| `callback`, `callbackdata`, `flags` | Row/cell callbacks with user state, an in-memory source and its length/encoding. OutError receives open/parse errors; freedata controls buffer ownership. |

- [`document\sheet\xls_getWorkSheet`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L465)
- [`document\sheet\xls_parseWorkSheet`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L546)
- [`document\sheet\xlsxioread_list_sheets`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L373) — list worksheets in .xlsx file
- [`document\sheet\xlsxioread_sheet_close`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L442)
- [`document\sheet\xlsxioread_sheet_flags`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L454) — get flags used to open worksheet
- [`document\sheet\xlsxioread_sheet_open`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L566)
- [`document\sheet\xlsxioread_sheetlist_close`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L580)
- [`document\sheet\xlsxioread_sheetlist_next`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L592) — get next worksheet name
- [`document\sheet\xlsxioread_sheetlist_open`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L604) — open list of worksheet names

<a id="purpose-files"></a>
## Reading, writing and options

Opening a workbook creates a reader or writer context. XLS and XLSX use different libraries; text helpers convert cell text and names to the required encoding.

| Arguments | Meaning and use |
| --- | --- |
| `pWB`, `handle`, `sheetname`, `filename`, `pWS`, `filehandle` | An open workbook, worksheet or sheet list; a name selects a sheet/file. Each handle is used with its own library’s operations. |
| `len`, `data`, `charset`, `outError`, `callbackdata`, `cell_callback`, `row_callback`, `handler` | Row/cell callbacks with user state, an in-memory source and its length/encoding. OutError receives open/parse errors; freedata controls buffer ownership. |

- [`document\sheet\codepage_decode`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L299)
- [`document\sheet\get_string`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L313)
- [`document\sheet\transcode_utf16_to_utf8`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L328)
- [`document\sheet\unicode_decode`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L341)
- [`document\sheet\verbose`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L355)
- [`document\sheet\xls`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L289)
- [`document\sheet\xls_close_WB`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L381)
- [`document\sheet\xls_close_WS`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L393)
- [`document\sheet\xls_close_summaryInfo`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L405)
- [`document\sheet\xls_getCSS`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L417)
- [`document\sheet\xls_getError`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L442)
- [`document\sheet\xls_getVersion`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L454)
- [`document\sheet\xls_open`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L492)
- [`document\sheet\xls_open_buffer`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L505)
- [`document\sheet\xls_open_file`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L520)
- [`document\sheet\xls_parseWorkBook`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L534)
- [`document\sheet\xls_set_formula_hander`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L571)
- [`document\sheet\xls_showBOF`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L583)
- [`document\sheet\xls_showBookInfo`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L595)
- [`document\sheet\xls_showFont`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L631)
- [`document\sheet\xls_showFormat`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L643)
- [`document\sheet\xls_showXF`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L667)
- [`document\sheet\xls_summaryInfo`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L679)
- [`document\sheet\xlsxioread_close`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L324)
- [`document\sheet\xlsxioread_free`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L336) — free memory allocated by the library
- [`document\sheet\xlsxioread_get_version`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L348)
- [`document\sheet\xlsxioread_get_version_string`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L362) — get xlsxio_write version string
- [`document\sheet\xlsxioread_open`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L387)
- [`document\sheet\xlsxioread_open_filehandle`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L399)
- [`document\sheet\xlsxioread_open_memory`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L411) — open .xlsx from memory buffer
- [`document\sheet\xlsxioread_process`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L425) — process all rows and columns of a worksheet in an .xlsx file
- [`document\sheet\xlsxiowrite_close`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L682)
- [`document\sheet\xlsxiowrite_get_version`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L694)
- [`document\sheet\xlsxiowrite_get_version_string`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L708) — get xlsxio_write version string
- [`document\sheet\xlsxiowrite_open`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L731) — create and open .xlsx file

[All operator groups](../operators.en.md)
