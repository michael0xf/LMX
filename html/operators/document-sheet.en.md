# Spreadsheets

Spreadsheets — the libxls and XLSX I/O libraries.

[All operator groups](../operators.en.md)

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

- `document\sheet\xls_cell`
- `document\sheet\xls_getColor`
- `document\sheet\xls_getfcell`
- `document\sheet\xls_row`
- `document\sheet\xls_showCell`
- `document\sheet\xls_showColinfo`
- `document\sheet\xls_showROW`
- `document\sheet\xlsxioread_sheet_last_column_index` — get index of last column read from current row in worksheet (returns 0 if no column was read yet)
- `document\sheet\xlsxioread_sheet_last_row_index` — get index of last row read from worksheet (returns 0 if no row was read yet)
- `document\sheet\xlsxioread_sheet_next_cell` — get next cell from worksheet
- `document\sheet\xlsxioread_sheet_next_cell_datetime` — get next cell from worksheet as date and time data
- `document\sheet\xlsxioread_sheet_next_cell_float` — get next cell from worksheet as a floating point value
- `document\sheet\xlsxioread_sheet_next_cell_int` — get next cell from worksheet as an integer
- `document\sheet\xlsxioread_sheet_next_cell_string` — get next cell from worksheet as a string
- `document\sheet\xlsxioread_sheet_next_row` — get next row from worksheet (to be called before each row)
- `document\sheet\xlsxiowrite_add_cell_datetime` — add a cell with date and time data
- `document\sheet\xlsxiowrite_add_cell_float` — add a cell with floating point data
- `document\sheet\xlsxiowrite_add_cell_int` — add a cell with integer data
- `document\sheet\xlsxiowrite_add_cell_string` — add a cell with string data
- `document\sheet\xlsxiowrite_add_column` — add a column cell
- `document\sheet\xlsxiowrite_next_row` — mark the end of a row (next cell will start on a new row)
- `document\sheet\xlsxiowrite_set_detection_rows` — specify how many initial rows will be buffered in memory to determine column widths
- `document\sheet\xlsxiowrite_set_row_height` — specify the row height to use for the current and next rows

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

- `document\sheet\xls_getWorkSheet`
- `document\sheet\xls_parseWorkSheet`
- `document\sheet\xlsxioread_list_sheets` — list worksheets in .xlsx file
- `document\sheet\xlsxioread_sheet_close`
- `document\sheet\xlsxioread_sheet_flags` — get flags used to open worksheet
- `document\sheet\xlsxioread_sheet_open`
- `document\sheet\xlsxioread_sheetlist_close`
- `document\sheet\xlsxioread_sheetlist_next` — get next worksheet name
- `document\sheet\xlsxioread_sheetlist_open` — open list of worksheet names

<a id="purpose-files"></a>
## Reading, writing and options

Opening a workbook creates a reader or writer context. XLS and XLSX use different libraries; text helpers convert cell text and names to the required encoding.

- `document\sheet\codepage_decode`
- `document\sheet\get_string`
- `document\sheet\transcode_utf16_to_utf8`
- `document\sheet\unicode_decode`
- `document\sheet\verbose`
- `document\sheet\xls`
- `document\sheet\xls_close_WB`
- `document\sheet\xls_close_WS`
- `document\sheet\xls_close_summaryInfo`
- `document\sheet\xls_getCSS`
- `document\sheet\xls_getError`
- `document\sheet\xls_getVersion`
- `document\sheet\xls_open`
- `document\sheet\xls_open_buffer`
- `document\sheet\xls_open_file`
- `document\sheet\xls_parseWorkBook`
- `document\sheet\xls_set_formula_hander`
- `document\sheet\xls_showBOF`
- `document\sheet\xls_showBookInfo`
- `document\sheet\xls_showFont`
- `document\sheet\xls_showFormat`
- `document\sheet\xls_showXF`
- `document\sheet\xls_summaryInfo`
- `document\sheet\xlsxioread_close`
- `document\sheet\xlsxioread_free` — free memory allocated by the library
- `document\sheet\xlsxioread_get_version`
- `document\sheet\xlsxioread_get_version_string` — get xlsxio_write version string
- `document\sheet\xlsxioread_open`
- `document\sheet\xlsxioread_open_filehandle`
- `document\sheet\xlsxioread_open_memory` — open .xlsx from memory buffer
- `document\sheet\xlsxioread_process` — process all rows and columns of a worksheet in an .xlsx file
- `document\sheet\xlsxiowrite_close`
- `document\sheet\xlsxiowrite_get_version`
- `document\sheet\xlsxiowrite_get_version_string` — get xlsxio_write version string
- `document\sheet\xlsxiowrite_open` — create and open .xlsx file

[All operator groups](../operators.en.md)
