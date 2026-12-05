# Spreadsheets

Spreadsheets — the libxls and XLSX I/O libraries.

[All operator groups](../operators.en.md)

Group: `document\sheet`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| libxls | [Help](../../docs/core_catalog/bindings/knowledge_extra_libxls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3) | [Catalog](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx) |
| XLSX I/O | [Help](../../docs/core_catalog/bindings/xlsxio_xlsxio.help.lmx) | [Adapters](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3) | [Catalog](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx) |

## Contents

- [Cells and rows](#purpose-cells)
- [Worksheets and workbooks](#purpose-sheets)
- [Reading, writing and options](#purpose-files)

<a id="purpose-cells"></a>
## Cells and rows

- [`document\sheet\xls_cell`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L49)
- [`document\sheet\xls_getColor`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L55)
- [`document\sheet\xls_getfcell`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L59)
- [`document\sheet\xls_row`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L65)
- [`document\sheet\xls_showCell`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L69)
- [`document\sheet\xls_showColinfo`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L70)
- [`document\sheet\xls_showROW`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L73)
- [`document\sheet\xlsxioread_sheet_last_column_index`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L61) — get index of last column read from current row in worksheet (returns 0 if no column was read yet)
- [`document\sheet\xlsxioread_sheet_last_row_index`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L62) — get index of last row read from worksheet (returns 0 if no row was read yet)
- [`document\sheet\xlsxioread_sheet_next_cell`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L63) — get next cell from worksheet
- [`document\sheet\xlsxioread_sheet_next_cell_datetime`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L64) — get next cell from worksheet as date and time data
- [`document\sheet\xlsxioread_sheet_next_cell_float`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L65) — get next cell from worksheet as a floating point value
- [`document\sheet\xlsxioread_sheet_next_cell_int`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L66) — get next cell from worksheet as an integer
- [`document\sheet\xlsxioread_sheet_next_cell_string`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L67) — get next cell from worksheet as a string
- [`document\sheet\xlsxioread_sheet_next_row`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L68) — get next row from worksheet (to be called before each row)
- [`document\sheet\xlsxiowrite_add_cell_datetime`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L73) — add a cell with date and time data
- [`document\sheet\xlsxiowrite_add_cell_float`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L74) — add a cell with floating point data
- [`document\sheet\xlsxiowrite_add_cell_int`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L75) — add a cell with integer data
- [`document\sheet\xlsxiowrite_add_cell_string`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L76) — add a cell with string data
- [`document\sheet\xlsxiowrite_add_column`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L77) — add a column cell
- [`document\sheet\xlsxiowrite_next_row`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L81) — mark the end of a row (next cell will start on a new row)
- [`document\sheet\xlsxiowrite_set_detection_rows`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L83) — specify how many initial rows will be buffered in memory to determine column widths
- [`document\sheet\xlsxiowrite_set_row_height`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L84) — specify the row height to use for the current and next rows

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

[Example and result check](../../docs/core_catalog/bindings/knowledge_extra_libxls.help.lmx)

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

[Example and result check](../../docs/core_catalog/bindings/xlsxio_xlsxio.help.lmx)

<a id="purpose-sheets"></a>
## Worksheets and workbooks

- [`document\sheet\xls_getWorkSheet`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L58)
- [`document\sheet\xls_parseWorkSheet`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L64)
- [`document\sheet\xlsxioread_list_sheets`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L51) — list worksheets in .xlsx file
- [`document\sheet\xlsxioread_sheet_close`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L59)
- [`document\sheet\xlsxioread_sheet_flags`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L60) — get flags used to open worksheet
- [`document\sheet\xlsxioread_sheet_open`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L69)
- [`document\sheet\xlsxioread_sheetlist_close`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L70)
- [`document\sheet\xlsxioread_sheetlist_next`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L71) — get next worksheet name
- [`document\sheet\xlsxioread_sheetlist_open`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L72) — open list of worksheet names

<a id="purpose-files"></a>
## Reading, writing and options

- [`document\sheet\codepage_decode`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L42)
- [`document\sheet\get_string`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L43)
- [`document\sheet\transcode_utf16_to_utf8`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L44)
- [`document\sheet\unicode_decode`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L45)
- [`document\sheet\verbose`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L46)
- [`document\sheet\xls`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L47)
- [`document\sheet\xls_close_WB`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L50)
- [`document\sheet\xls_close_WS`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L51)
- [`document\sheet\xls_close_summaryInfo`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L52)
- [`document\sheet\xls_getCSS`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L54)
- [`document\sheet\xls_getError`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L56)
- [`document\sheet\xls_getVersion`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L57)
- [`document\sheet\xls_open`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L60)
- [`document\sheet\xls_open_buffer`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L61)
- [`document\sheet\xls_open_file`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L62)
- [`document\sheet\xls_parseWorkBook`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L63)
- [`document\sheet\xls_set_formula_hander`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L66)
- [`document\sheet\xls_showBOF`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L67)
- [`document\sheet\xls_showBookInfo`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L68)
- [`document\sheet\xls_showFont`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L71)
- [`document\sheet\xls_showFormat`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L72)
- [`document\sheet\xls_showXF`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L74)
- [`document\sheet\xls_summaryInfo`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L75)
- [`document\sheet\xlsxioread_close`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L47)
- [`document\sheet\xlsxioread_free`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L48) — free memory allocated by the library
- [`document\sheet\xlsxioread_get_version`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L49)
- [`document\sheet\xlsxioread_get_version_string`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L50) — get xlsxio_write version string
- [`document\sheet\xlsxioread_open`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L53)
- [`document\sheet\xlsxioread_open_filehandle`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L54)
- [`document\sheet\xlsxioread_open_memory`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L55) — open .xlsx from memory buffer
- [`document\sheet\xlsxioread_process`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L56) — process all rows and columns of a worksheet in an .xlsx file
- [`document\sheet\xlsxiowrite_close`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L78)
- [`document\sheet\xlsxiowrite_get_version`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L79)
- [`document\sheet\xlsxiowrite_get_version_string`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L80) — get xlsxio_write version string
- [`document\sheet\xlsxiowrite_open`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L82) — create and open .xlsx file

[All operator groups](../operators.en.md)
