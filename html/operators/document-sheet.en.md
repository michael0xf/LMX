# Spreadsheets

[All operator groups](../operators.en.md)

Group: `document\sheet`.

## Libraries

- [libxls](#library-knowledge-extra-libxls)
- [xlsxio](#library-xlsxio-xlsxio)

<a id="library-knowledge-extra-libxls"></a>
## libxls

Read legacy XLS workbooks and interpret their formatting and cell data.

[Library help](../../docs/core_catalog/bindings/knowledge_extra_libxls.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3) · [Operation catalog](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx)

### Example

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

[Example, result check and source references](../../docs/core_catalog/bindings/knowledge_extra_libxls.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

#### `libxls/xlstool.h`

| Operation | Reference and C signature |
| --- | --- |
| [`document\sheet\codepage_decode`](../../third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L42) | `char * codepage_decode ( const char * s , size_t len , xlsWorkBook * pWB )` |
| [`document\sheet\get_string`](../../third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L45) | `char * get_string ( const char * s , size_t len , BYTE is2 , xlsWorkBook * pWB )` |
| [`document\sheet\transcode_utf16_to_utf8`](../../third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L44) | `char * transcode_utf16_to_utf8 ( const char * s , size_t len )` |
| [`document\sheet\unicode_decode`](../../third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L43) | `char * unicode_decode ( const char * s , size_t len , xlsWorkBook * pWB )` |
| [`document\sheet\verbose`](../../third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L40) | `void verbose ( char * str )` |
| [`document\sheet\xls_getCSS`](../../third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L56) | `char * xls_getCSS ( xlsWorkBook * pWB )` |
| [`document\sheet\xls_getColor`](../../third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L46) | `DWORD xls_getColor ( const WORD color , WORD def )` |
| [`document\sheet\xls_getfcell`](../../third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L55) | `char * xls_getfcell ( xlsWorkBook * pWB , struct st_cell_data * cell , BYTE * label )` |
| [`document\sheet\xls_showBOF`](../../third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L57) | `void xls_showBOF ( BOF * bof )` |
| [`document\sheet\xls_showBookInfo`](../../third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L48) | `void xls_showBookInfo ( xlsWorkBook * pWB )` |
| [`document\sheet\xls_showCell`](../../third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L51) | `void xls_showCell ( struct st_cell_data * cell )` |
| [`document\sheet\xls_showColinfo`](../../third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L50) | `void xls_showColinfo ( struct st_colinfo_data * col )` |
| [`document\sheet\xls_showFont`](../../third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L52) | `void xls_showFont ( struct st_font_data * font )` |
| [`document\sheet\xls_showFormat`](../../third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L54) | `void xls_showFormat ( struct st_format_data * format )` |
| [`document\sheet\xls_showROW`](../../third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L49) | `void xls_showROW ( struct st_row_data * row )` |
| [`document\sheet\xls_showXF`](../../third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L53) | `void xls_showXF ( XF8 * xf )` |

#### `xls.h`

| Operation | Reference and C signature |
| --- | --- |
| [`document\sheet\xls`](../../third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L69) | `int xls ( int debug )` |
| [`document\sheet\xls_cell`](../../third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L94) | `xlsCell * xls_cell ( xlsWorkSheet * pWS , WORD cellRow , WORD cellCol )` |
| [`document\sheet\xls_close_WB`](../../third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L80) | `void xls_close_WB ( xlsWorkBook * pWB )` |
| [`document\sheet\xls_close_WS`](../../third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L87) | `void xls_close_WS ( xlsWorkSheet * pWS )` |
| [`document\sheet\xls_close_summaryInfo`](../../third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L90) | `void xls_close_summaryInfo ( xlsSummaryInfo * pSI )` |
| [`document\sheet\xls_getError`](../../third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L67) | `const char * xls_getError ( xls_error_t code )` |
| [`document\sheet\xls_getVersion`](../../third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L66) | `const char * xls_getVersion ( void )` |
| [`document\sheet\xls_getWorkSheet`](../../third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L86) | `xlsWorkSheet * xls_getWorkSheet ( xlsWorkBook * pWB , int num )` |
| [`document\sheet\xls_open`](../../third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L83) | `xlsWorkBook * xls_open ( const char * file , const char * charset )` |
| [`document\sheet\xls_open_buffer`](../../third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L78) | `xlsWorkBook * xls_open_buffer ( const unsigned char * data , size_t data_len , const char * charset , xls_error_t * outError )` |
| [`document\sheet\xls_open_file`](../../third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L77) | `xlsWorkBook * xls_open_file ( const char * file , const char * charset , xls_error_t * outError )` |
| [`document\sheet\xls_parseWorkBook`](../../third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L72) | `xls_error_t xls_parseWorkBook ( xlsWorkBook * pWB )` |
| [`document\sheet\xls_parseWorkSheet`](../../third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L73) | `xls_error_t xls_parseWorkSheet ( xlsWorkSheet * pWS )` |
| [`document\sheet\xls_row`](../../third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L93) | `xlsRow * xls_row ( xlsWorkSheet * pWS , WORD cellRow )` |
| [`document\sheet\xls_set_formula_hander`](../../third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L70) | `void xls_set_formula_hander ( xls_formula_handler handler )` |
| [`document\sheet\xls_summaryInfo`](../../third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L89) | `xlsSummaryInfo * xls_summaryInfo ( xlsWorkBook * pWB )` |

<a id="library-xlsxio-xlsxio"></a>
## xlsxio

Streaming spreadsheet readers traverse sheets, rows and cells while exposing one-based cell positions.

[Library help](../../docs/core_catalog/bindings/xlsxio_xlsxio.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3) · [Operation catalog](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx)

### Example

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
- The fixture frees returned cell strings with xlsxioread\_free, keeps the sheet and reader open through the query, then closes the sheet before its reader.

The example check expects: `2`.

[Example, result check and source references](../../docs/core_catalog/bindings/xlsxio_xlsxio.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

#### `xlsxio_read.h`

| Operation | Reference and C signature |
| --- | --- |
| [`document\sheet\xlsxioread_close`](../../third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L124) | `DLL_EXPORT_XLSXIO void xlsxioread_close ( xlsxioreader handle )` |
| [`document\sheet\xlsxioread_free`](../../third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L320) | free memory allocated by the library `DLL_EXPORT_XLSXIO void xlsxioread_free ( XLSXIOCHAR * data )` |
| [`document\sheet\xlsxioread_get_version`](../../third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L86) | `DLL_EXPORT_XLSXIO void xlsxioread_get_version ( int * pmajor , int * pminor , int * pmicro )` |
| [`document\sheet\xlsxioread_get_version_string`](../../third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L92) | get xlsxio\_write version string `DLL_EXPORT_XLSXIO const XLSXIOCHAR * xlsxioread_get_version_string ( )` |
| [`document\sheet\xlsxioread_list_sheets`](../../third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L142) | list worksheets in .xlsx file `DLL_EXPORT_XLSXIO void xlsxioread_list_sheets ( xlsxioreader handle , xlsxioread_list_sheets_callback_fn callback , void * callbackdata )` |
| [`document\sheet\xlsxioread_open`](../../third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L102) | `DLL_EXPORT_XLSXIO xlsxioreader xlsxioread_open ( const char * filename )` |
| [`document\sheet\xlsxioread_open_filehandle`](../../third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L109) | `DLL_EXPORT_XLSXIO xlsxioreader xlsxioread_open_filehandle ( int filehandle )` |
| [`document\sheet\xlsxioread_open_memory`](../../third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L118) | open .xlsx from memory buffer `DLL_EXPORT_XLSXIO xlsxioreader xlsxioread_open_memory ( void * data , uint64_t datalen , int freedata )` |
| [`document\sheet\xlsxioread_process`](../../third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L197) | process all rows and columns of a worksheet in an .xlsx file `DLL_EXPORT_XLSXIO int xlsxioread_process ( xlsxioreader handle , const XLSXIOCHAR * sheetname , unsigned int flags , xlsxioread_process_cell_callback_fn cell_callback , xlsxioread_process_row_callback_fn row_callback , void * callbackdata )` |
| [`document\sheet\xlsxioread_sheet_close`](../../third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L261) | `DLL_EXPORT_XLSXIO void xlsxioread_sheet_close ( xlsxioreadersheet sheethandle )` |
| [`document\sheet\xlsxioread_sheet_flags`](../../third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L245) | get flags used to open worksheet `DLL_EXPORT_XLSXIO unsigned int xlsxioread_sheet_flags ( xlsxioreadersheet sheethandle )` |
| [`document\sheet\xlsxioread_sheet_last_column_index`](../../third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L239) | get index of last column read from current row in worksheet (returns 0 if no column was read yet) `DLL_EXPORT_XLSXIO size_t xlsxioread_sheet_last_column_index ( xlsxioreadersheet sheethandle )` |
| [`document\sheet\xlsxioread_sheet_last_row_index`](../../third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L233) | get index of last row read from worksheet (returns 0 if no row was read yet) `DLL_EXPORT_XLSXIO size_t xlsxioread_sheet_last_row_index ( xlsxioreadersheet sheethandle )` |
| [`document\sheet\xlsxioread_sheet_next_cell`](../../third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L276) | get next cell from worksheet `DLL_EXPORT_XLSXIO XLSXIOCHAR * xlsxioread_sheet_next_cell ( xlsxioreadersheet sheethandle )` |
| [`document\sheet\xlsxioread_sheet_next_cell_datetime`](../../third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L313) | get next cell from worksheet as date and time data `DLL_EXPORT_XLSXIO int xlsxioread_sheet_next_cell_datetime ( xlsxioreadersheet sheethandle , time_t * pvalue )` |
| [`document\sheet\xlsxioread_sheet_next_cell_float`](../../third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L304) | get next cell from worksheet as a floating point value `DLL_EXPORT_XLSXIO int xlsxioread_sheet_next_cell_float ( xlsxioreadersheet sheethandle , double * pvalue )` |
| [`document\sheet\xlsxioread_sheet_next_cell_int`](../../third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L295) | get next cell from worksheet as an integer `DLL_EXPORT_XLSXIO int xlsxioread_sheet_next_cell_int ( xlsxioreadersheet sheethandle , int64_t * pvalue )` |
| [`document\sheet\xlsxioread_sheet_next_cell_string`](../../third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L286) | get next cell from worksheet as a string `DLL_EXPORT_XLSXIO int xlsxioread_sheet_next_cell_string ( xlsxioreadersheet sheethandle , XLSXIOCHAR * * pvalue )` |
| [`document\sheet\xlsxioread_sheet_next_row`](../../third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L268) | get next row from worksheet (to be called before each row) `DLL_EXPORT_XLSXIO int xlsxioread_sheet_next_row ( xlsxioreadersheet sheethandle )` |
| [`document\sheet\xlsxioread_sheet_open`](../../third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L255) | `DLL_EXPORT_XLSXIO xlsxioreadersheet xlsxioread_sheet_open ( xlsxioreader handle , const XLSXIOCHAR * sheetname , unsigned int flags )` |
| [`document\sheet\xlsxioread_sheetlist_close`](../../third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L215) | `DLL_EXPORT_XLSXIO void xlsxioread_sheetlist_close ( xlsxioreadersheetlist sheetlisthandle )` |
| [`document\sheet\xlsxioread_sheetlist_next`](../../third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L222) | get next worksheet name `DLL_EXPORT_XLSXIO const XLSXIOCHAR * xlsxioread_sheetlist_next ( xlsxioreadersheetlist sheetlisthandle )` |
| [`document\sheet\xlsxioread_sheetlist_open`](../../third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L209) | open list of worksheet names `DLL_EXPORT_XLSXIO xlsxioreadersheetlist xlsxioread_sheetlist_open ( xlsxioreader handle )` |

#### `xlsxio_write.h`

| Operation | Reference and C signature |
| --- | --- |
| [`document\sheet\xlsxiowrite_add_cell_datetime`](../../third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L152) | add a cell with date and time data `DLL_EXPORT_XLSXIO void xlsxiowrite_add_cell_datetime ( xlsxiowriter handle , time_t value )` |
| [`document\sheet\xlsxiowrite_add_cell_float`](../../third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L145) | add a cell with floating point data `DLL_EXPORT_XLSXIO void xlsxiowrite_add_cell_float ( xlsxiowriter handle , double value )` |
| [`document\sheet\xlsxiowrite_add_cell_int`](../../third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L138) | add a cell with integer data `DLL_EXPORT_XLSXIO void xlsxiowrite_add_cell_int ( xlsxiowriter handle , int64_t value )` |
| [`document\sheet\xlsxiowrite_add_cell_string`](../../third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L131) | add a cell with string data `DLL_EXPORT_XLSXIO void xlsxiowrite_add_cell_string ( xlsxiowriter handle , const char * value )` |
| [`document\sheet\xlsxiowrite_add_column`](../../third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L124) | add a column cell `DLL_EXPORT_XLSXIO void xlsxiowrite_add_column ( xlsxiowriter handle , const char * name , int width )` |
| [`document\sheet\xlsxiowrite_close`](../../third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L95) | `DLL_EXPORT_XLSXIO int xlsxiowrite_close ( xlsxiowriter handle )` |
| [`document\sheet\xlsxiowrite_get_version`](../../third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L71) | `DLL_EXPORT_XLSXIO void xlsxiowrite_get_version ( int * pmajor , int * pminor , int * pmicro )` |
| [`document\sheet\xlsxiowrite_get_version_string`](../../third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L77) | get xlsxio\_write version string `DLL_EXPORT_XLSXIO const char * xlsxiowrite_get_version_string ( )` |
| [`document\sheet\xlsxiowrite_next_row`](../../third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L158) | mark the end of a row (next cell will start on a new row) `DLL_EXPORT_XLSXIO void xlsxiowrite_next_row ( xlsxiowriter handle )` |
| [`document\sheet\xlsxiowrite_open`](../../third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L88) | create and open .xlsx file `DLL_EXPORT_XLSXIO xlsxiowriter xlsxiowrite_open ( const char * filename , const char * sheetname )` |
| [`document\sheet\xlsxiowrite_set_detection_rows`](../../third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L104) | specify how many initial rows will be buffered in memory to determine column widths `DLL_EXPORT_XLSXIO void xlsxiowrite_set_detection_rows ( xlsxiowriter handle , size_t rows )` |
| [`document\sheet\xlsxiowrite_set_row_height`](../../third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L112) | specify the row height to use for the current and next rows `DLL_EXPORT_XLSXIO void xlsxiowrite_set_row_height ( xlsxiowriter handle , size_t height )` |

[All operator groups](../operators.en.md)
