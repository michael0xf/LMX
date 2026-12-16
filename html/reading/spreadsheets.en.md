<details>
<summary>Related materials (7)</summary>

- [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io)
- [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer)
- [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free)
- [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel)
- [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML)
- [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)
- [Repository: libxls](https://github.com/libxls/libxls)

</details>

<a id="reading-navigation-top"></a>

**Back to Reading for the Curious:** [Text, documents and formats / Documents for people](../read.html?doc=html/reading/index.en.md&lang=en#reading-text-publishing) · [How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en#reading-connection-spreadsheets) · [How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en#reading-connection-spreadsheets)

<a id="reading-content"></a>

# How spreadsheet files store cells, sheets and their relationships

Changing a price in one cell recalculates an order total. A spreadsheet combines a grid of data with a network of computational dependencies. The document is a workbook and can contain several worksheets, each with its own grid.

## An address does not determine meaning

A cell is located by row and column, but headers and workbook conventions define its meaning. Formatting can display a number as a date, percentage or currency amount. Stored value and appearance are different. Imports should preserve types: an identifier with leading zeroes should not accidentally become a number.

<a id="reading-connection-scientific-arrays"></a>

For measurements, cell coordinates alone are insufficient: a [scientific array](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en#reading-content) associates values with axes and units.

<a id="reading-figure-1"></a>

![Position and value are different things](images/spreadsheets-1.en.svg)

Coordinates locate a cell; headers and value types explain what it means.

<a id="reading-quote-1"></a>

The cell grid supports calculation and visual summaries; appearance is another layer over the stored values.

> a grid of cells arranged in numbered rows

[a grid of cells arranged in numbered rows…](https://en.wikipedia.org/wiki/Microsoft_Excel#:~:text=Microsoft%20Excel%20has%20the%20basic%20features%20of%20all%20spreadsheets).


## Formulas create dependencies

A formula uses other cells, so changing one source can affect a chain of results. Relative references shift when copied; absolute references preserve selected coordinates. Dependency cycles require special treatment or an error. When a library writes a workbook, determine whether it evaluates formulas or only stores them for a spreadsheet application to evaluate later.

<a id="reading-figure-2"></a>

![Results depend on source cells](images/spreadsheets-2.en.svg)

Changing input cells requires recalculating formulas that depend on them.

<a id="reading-quote-2"></a>

A pivot table reorganises a dataset for comparison without making one fixed view the only interpretation.

> It allows sectioning of data to view its dependencies

[It allows sectioning of data to view its…](https://en.wikipedia.org/wiki/Microsoft_Excel#:~:text=It%20allows%20sectioning%20of%20data%20to%20view%20its%20dependencies).


## A workbook is more than one grid

Worksheets, styles, drawings and relationships form one document. XLSX packages many related parts, while CSV conveys a much simpler table of values. Choose what an exchange must preserve: data, formulas or presentation. Opening the resulting workbook can reveal problems that successful file creation alone does not establish, including missing relationships and unexpected number formatting.

<a id="reading-connection-sql"></a>

When queries and coordinated row changes matter, compare a worksheet with an [SQL table](../read.html?doc=html/reading/sql.en.md&lang=en#reading-content).

<a id="reading-figure-3"></a>

![A workbook stores more than cell values](images/spreadsheets-3.en.svg)

The large frame contains workbook parts and their relationships. CSV on the right conveys a much simpler value table; an exchange must decide in advance which formulas, presentation and related parts need preserving.

## An empty cell can preserve a column’s meaning

A worksheet is one sheet in a workbook, a collection of sheets and related data. A row can have empty cells between populated ones. If a parser skips them, the third returned value is not automatically column C. Empty-cell and coordinate handling need an explicit agreement. An importer can recognize headers first, then convert values using each column’s schema, including whether emptiness is permitted.

<a id="reading-quote-3"></a>

> This library does not require Microsoft(R) Excel(TM) to be installed.

[This library does not require Microsoft(R) Excel(TM) to…](https://brechtsanders.github.io/xlsxio/#:~:text=This%20library%20does%20not%20require%20Microsoft%28R%29%20Excel%28TM%29%20to%20be%20installed.).


<a id="reading-example-spreadsheets-next-row"></a>

### Advance to the next row

sheet is an open XLSXIO read handle; the application traverses a worksheet by rows.

```lmx
writer :document.sheet\xlsxio\xlsxiowriter document.sheet\xlsxiowrite_open("values.xlsx" "Measures")
document.sheet\xlsxiowrite_add_cell_int(writer 12)
document.sheet\xlsxiowrite_next_row(writer)
document.sheet\xlsxiowrite_close(writer)
reader :document.sheet\xlsxio\xlsxioreader document.sheet\xlsxioread_open("values.xlsx")
sheet :document.sheet\xlsxio\xlsxioreadersheet document.sheet\xlsxioread_sheet_open(reader "Measures" XlsxioNative.XLSXIOREAD_SKIP_EMPTY_ROWS())
document.sheet\xlsxio\xlsxioread_sheet_next_row(sheet)
```

A nonzero result means another row is available. Choose empty-cell skipping options beforehand; they affect preservation of column positions.

<a id="reading-figure-4"></a>

![An empty B does not turn C into B](images/spreadsheets-4.en.svg)

Skipping an empty cell changes the value stream, not the original sheet coordinates.

<a id="reading-example-spreadsheets-integer-cell"></a>

### Read an integer from the current row

The next cell contains 12; amount points to a writable int64_t.

```lmx
writer :document.sheet\xlsxio\xlsxiowriter document.sheet\xlsxiowrite_open("values.xlsx" "Measures")
document.sheet\xlsxiowrite_add_cell_int(writer 12)
document.sheet\xlsxiowrite_next_row(writer)
document.sheet\xlsxiowrite_close(writer)
reader :document.sheet\xlsxio\xlsxioreader document.sheet\xlsxioread_open("values.xlsx")
sheet :document.sheet\xlsxio\xlsxioreadersheet document.sheet\xlsxioread_sheet_open(reader "Measures" XlsxioNative.XLSXIOREAD_SKIP_EMPTY_ROWS())
document.sheet\xlsxio\xlsxioread_sheet_next_row(sheet)
amount :int64_t 0
document.sheet\xlsxio\xlsxioread_sheet_next_cell_int(sheet @amount)
```

After checking success, amount holds 12. Whether it means a quantity, identifier or part of a date comes from the table’s schema, not the integer type.

<a id="reading-figure-5"></a>

![One integer can have different meanings](images/spreadsheets-5.en.svg)

In this example the schema means an item count rather than a month or identifier.

## Reading XLSX is not formula recalculation

Office Open XML stores a workbook as a package of related XML parts. A cell may contain a formula and a result saved by an earlier recalculation. A reader such as XLSXIO extracts data without becoming Microsoft Excel’s calculation engine. If inputs changed without recalculation, a cached result can be stale. Agree whether an exchange requires formulas, computed values or both, and who performs recalculation. [XLSXIO](https://brechtsanders.github.io/xlsxio/).

<a id="reading-example-spreadsheets-text-cell"></a>

### Read text and release its storage

text_out points to the writable XLSXIOCHAR pointer variable text. This is the successful-read path: the application uses the returned text between read and free.

```lmx
reader :document.sheet\xlsxio\xlsxioreader document.sheet\xlsxioread_open("values.xlsx")
sheet :document.sheet\xlsxio\xlsxioreadersheet document.sheet\xlsxioread_sheet_open(reader "Measures" XlsxioNative.XLSXIOREAD_SKIP_EMPTY_ROWS())
document.sheet\xlsxio\xlsxioread_sheet_next_row(sheet)
text :@char 0
document.sheet\xlsxio\xlsxioread_sheet_next_cell_string(sheet @text)
document.sheet\xlsxio\xlsxioread_free(text)
```

Release the string after use. Do not free a failed read result, and do not retain borrowed character pointers beyond the string’s lifetime.

<a id="reading-figure-6"></a>

![A string lives between read and free](images/spreadsheets-6.en.svg)

Use the string only after a successful read and before release.

<a id="reading-navigation-bottom"></a>

**Back to Reading for the Curious:** [Text, documents and formats / Documents for people](../read.html?doc=html/reading/index.en.md&lang=en#reading-text-publishing) · [How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en#reading-connection-spreadsheets) · [How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en#reading-connection-spreadsheets)

<details>
<summary>Back to the full reference (134)</summary>

**knowledge\_extra:libxls — method reference**

- [codepage\_decode](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.md&lang=en#method-capi_f91225f3e3679465)
- [get\_string](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.md&lang=en#method-capi_4d6e3214891075f1)
- [transcode\_utf16\_to\_utf8](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.md&lang=en#method-capi_01b131cd2962fa7a)
- [unicode\_decode](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.md&lang=en#method-capi_be2c6a85a71d6ef9)
- [verbose](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.md&lang=en#method-capi_7c4fafdf5f185b00)
- [xls](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.md&lang=en#method-capi_98e5bc973eafaddd)
- [xls\_cell](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.md&lang=en#method-capi_1f58092a9bb2c740)
- [xls\_close\_WB](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.md&lang=en#method-capi_d67d553341954d94)
- [xls\_close\_WS](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.md&lang=en#method-capi_1821ddb66162cc4a)
- [xls\_close\_summaryInfo](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.md&lang=en#method-capi_bea9aa3ea4ae67f0)
- [xls\_getCSS](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.md&lang=en#method-capi_d84bf9d1ce5965e3)
- [xls\_getColor](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.md&lang=en#method-capi_ae34785fdcd44863)
- [xls\_getError](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.md&lang=en#method-capi_2cacd2a0f64e557d)
- [xls\_getVersion](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.md&lang=en#method-capi_30011475b41714eb)
- [xls\_getWorkSheet](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.md&lang=en#method-capi_ebc55cf8cb3dc39b)
- [xls\_getfcell](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.md&lang=en#method-capi_6cfd47a35de98340)
- [xls\_open](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.md&lang=en#method-capi_522df0bb30c79432)
- [xls\_open\_buffer](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.md&lang=en#method-capi_fd9de24b3fa4b246)
- [xls\_open\_file](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.md&lang=en#method-capi_c3173d4f986fb965)
- [xls\_parseWorkBook](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.md&lang=en#method-capi_cb8934b986ec8584)
- [xls\_parseWorkSheet](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.md&lang=en#method-capi_3dc46c6009dda7cf)
- [xls\_row](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.md&lang=en#method-capi_57b635c37b2d674b)
- [xls\_set\_formula\_hander](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.md&lang=en#method-capi_4a03f59f5356a653)
- [xls\_showBOF](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.md&lang=en#method-capi_8a0df3afbdacee4a)
- [xls\_showBookInfo](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.md&lang=en#method-capi_b918a3a435f86934)
- [xls\_showCell](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.md&lang=en#method-capi_c7c4829f272a522e)
- [xls\_showColinfo](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.md&lang=en#method-capi_51680f100faddefa)
- [xls\_showFont](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.md&lang=en#method-capi_350c63804c7d8663)
- [xls\_showFormat](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.md&lang=en#method-capi_61d28ee1b1af92fa)
- [xls\_showROW](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.md&lang=en#method-capi_b1c61a26b91b3cbd)
- [xls\_showXF](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.md&lang=en#method-capi_dedeebe76c3fb80a)
- [xls\_summaryInfo](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.md&lang=en#method-capi_530214781561285b)

**xlsxio:xlsxio — method reference**

- [xlsxioread\_close](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.md&lang=en#method-capi_11a525c6caed3e82)
- [xlsxioread\_free](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.md&lang=en#method-capi_2eb5cd088f181547)
- [xlsxioread\_get\_version](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.md&lang=en#method-capi_0e69d1224d59f5f8)
- [xlsxioread\_get\_version\_string](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.md&lang=en#method-capi_1c4ef32bf739d583)
- [xlsxioread\_list\_sheets](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.md&lang=en#method-capi_e87ef7dcf5091c48)
- [xlsxioread\_open](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.md&lang=en#method-capi_210bdec5f25235a8)
- [xlsxioread\_open\_filehandle](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.md&lang=en#method-capi_c8d6d5641837eaad)
- [xlsxioread\_open\_memory](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.md&lang=en#method-capi_107dec41e596c56e)
- [xlsxioread\_process](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.md&lang=en#method-capi_849fdb384d78db55)
- [xlsxioread\_sheet\_close](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.md&lang=en#method-capi_d8589d412f9b74a6)
- [xlsxioread\_sheet\_flags](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.md&lang=en#method-capi_df3a4842457b8333)
- [xlsxioread\_sheet\_last\_column\_index](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.md&lang=en#method-capi_85ce5360743d7f46)
- [xlsxioread\_sheet\_last\_row\_index](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.md&lang=en#method-capi_cf1e0de7a69dedbd)
- [xlsxioread\_sheet\_next\_cell](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.md&lang=en#method-capi_c33f072b8320031d)
- [xlsxioread\_sheet\_next\_cell\_datetime](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.md&lang=en#method-capi_78083f17b8e27f2e)
- [xlsxioread\_sheet\_next\_cell\_float](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.md&lang=en#method-capi_f6720120dacee81d)
- [xlsxioread\_sheet\_next\_cell\_int](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.md&lang=en#method-capi_c91a313c73523c8a)
- [xlsxioread\_sheet\_next\_cell\_string](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.md&lang=en#method-capi_47be77d0787c74b8)
- [xlsxioread\_sheet\_next\_row](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.md&lang=en#method-capi_93109e54cdf2bc27)
- [xlsxioread\_sheet\_open](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.md&lang=en#method-capi_dba8273eb57c1e31)
- [xlsxioread\_sheetlist\_close](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.md&lang=en#method-capi_9d6dda828b04ad51)
- [xlsxioread\_sheetlist\_next](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.md&lang=en#method-capi_a10b1e417d45444b)
- [xlsxioread\_sheetlist\_open](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.md&lang=en#method-capi_18754a1dc848a110)
- [xlsxiowrite\_add\_cell\_datetime](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.md&lang=en#method-capi_a4b155b0a97fc12b)
- [xlsxiowrite\_add\_cell\_float](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.md&lang=en#method-capi_a01ed746aff697cb)
- [xlsxiowrite\_add\_cell\_int](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.md&lang=en#method-capi_941cc99e6c74759c)
- [xlsxiowrite\_add\_cell\_string](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.md&lang=en#method-capi_b8cc93078719cbc4)
- [xlsxiowrite\_add\_column](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.md&lang=en#method-capi_ab90d0aeee5f2d07)
- [xlsxiowrite\_close](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.md&lang=en#method-capi_c7dab37e1f0e013c)
- [xlsxiowrite\_get\_version](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.md&lang=en#method-capi_7532dd7e7737976d)
- [xlsxiowrite\_get\_version\_string](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.md&lang=en#method-capi_17dde5691e77b755)
- [xlsxiowrite\_next\_row](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.md&lang=en#method-capi_08dda6b982f5c8e4)
- [xlsxiowrite\_open](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.md&lang=en#method-capi_1dadf87a7cf6a4cc)
- [xlsxiowrite\_set\_detection\_rows](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.md&lang=en#method-capi_9607109599d02be9)
- [xlsxiowrite\_set\_row\_height](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.md&lang=en#method-capi_4157a6593ace0f67)

**Spreadsheets**

- [xls\_cell](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_1f58092a9bb2c740)
- [xls\_getColor](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_ae34785fdcd44863)
- [xls\_getfcell](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_6cfd47a35de98340)
- [xls\_row](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_57b635c37b2d674b)
- [xls\_showCell](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_c7c4829f272a522e)
- [xls\_showColinfo](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_51680f100faddefa)
- [xls\_showROW](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_b1c61a26b91b3cbd)
- [xlsxioread\_sheet\_last\_column\_index](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_85ce5360743d7f46)
- [xlsxioread\_sheet\_last\_row\_index](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_cf1e0de7a69dedbd)
- [xlsxioread\_sheet\_next\_cell](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_c33f072b8320031d)
- [xlsxioread\_sheet\_next\_cell\_datetime](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_78083f17b8e27f2e)
- [xlsxioread\_sheet\_next\_cell\_float](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_f6720120dacee81d)
- [xlsxioread\_sheet\_next\_cell\_int](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_c91a313c73523c8a)
- [xlsxioread\_sheet\_next\_cell\_string](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_47be77d0787c74b8)
- [xlsxioread\_sheet\_next\_row](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_93109e54cdf2bc27)
- [xlsxiowrite\_add\_cell\_datetime](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_a4b155b0a97fc12b)
- [xlsxiowrite\_add\_cell\_float](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_a01ed746aff697cb)
- [xlsxiowrite\_add\_cell\_int](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_941cc99e6c74759c)
- [xlsxiowrite\_add\_cell\_string](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_b8cc93078719cbc4)
- [xlsxiowrite\_add\_column](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_ab90d0aeee5f2d07)
- [xlsxiowrite\_next\_row](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_08dda6b982f5c8e4)
- [xlsxiowrite\_set\_detection\_rows](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_9607109599d02be9)
- [xlsxiowrite\_set\_row\_height](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_4157a6593ace0f67)
- [xls\_getWorkSheet](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_ebc55cf8cb3dc39b)
- [xls\_parseWorkSheet](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_3dc46c6009dda7cf)
- [xlsxioread\_list\_sheets](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_e87ef7dcf5091c48)
- [xlsxioread\_sheet\_close](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_d8589d412f9b74a6)
- [xlsxioread\_sheet\_flags](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_df3a4842457b8333)
- [xlsxioread\_sheet\_open](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_dba8273eb57c1e31)
- [xlsxioread\_sheetlist\_close](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_9d6dda828b04ad51)
- [xlsxioread\_sheetlist\_next](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_a10b1e417d45444b)
- [xlsxioread\_sheetlist\_open](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_18754a1dc848a110)
- [codepage\_decode](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_f91225f3e3679465)
- [get\_string](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_4d6e3214891075f1)
- [transcode\_utf16\_to\_utf8](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_01b131cd2962fa7a)
- [unicode\_decode](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_be2c6a85a71d6ef9)
- [verbose](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_7c4fafdf5f185b00)
- [xls](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_98e5bc973eafaddd)
- [xls\_close\_WB](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_d67d553341954d94)
- [xls\_close\_WS](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_1821ddb66162cc4a)
- [xls\_close\_summaryInfo](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_bea9aa3ea4ae67f0)
- [xls\_getCSS](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_d84bf9d1ce5965e3)
- [xls\_getError](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_2cacd2a0f64e557d)
- [xls\_getVersion](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_30011475b41714eb)
- [xls\_open](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_522df0bb30c79432)
- [xls\_open\_buffer](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_fd9de24b3fa4b246)
- [xls\_open\_file](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_c3173d4f986fb965)
- [xls\_parseWorkBook](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_cb8934b986ec8584)
- [xls\_set\_formula\_hander](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_4a03f59f5356a653)
- [xls\_showBOF](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_8a0df3afbdacee4a)
- [xls\_showBookInfo](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_b918a3a435f86934)
- [xls\_showFont](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_350c63804c7d8663)
- [xls\_showFormat](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_61d28ee1b1af92fa)
- [xls\_showXF](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_dedeebe76c3fb80a)
- [xls\_summaryInfo](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_530214781561285b)
- [xlsxioread\_close](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_11a525c6caed3e82)
- [xlsxioread\_free](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_2eb5cd088f181547)
- [xlsxioread\_get\_version](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_0e69d1224d59f5f8)
- [xlsxioread\_get\_version\_string](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_1c4ef32bf739d583)
- [xlsxioread\_open](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_210bdec5f25235a8)
- [xlsxioread\_open\_filehandle](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_c8d6d5641837eaad)
- [xlsxioread\_open\_memory](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_107dec41e596c56e)
- [xlsxioread\_process](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_849fdb384d78db55)
- [xlsxiowrite\_close](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_c7dab37e1f0e013c)
- [xlsxiowrite\_get\_version](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_7532dd7e7737976d)
- [xlsxiowrite\_get\_version\_string](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_17dde5691e77b755)
- [xlsxiowrite\_open](../read.html?doc=html/operators/document-sheet.en.md&lang=en#reading-method-capi_1dadf87a7cf6a4cc)

</details>

<a id="reading-sources"></a>

Sources, translations and rights

<a id="reading-source-1"></a>

1. Microsoft Excel — [a grid of cells arranged in numbered rows…](https://en.wikipedia.org/wiki/Microsoft_Excel#:~:text=Microsoft%20Excel%20has%20the%20basic%20features%20of%20all%20spreadsheets).

<a id="reading-source-2"></a>

2. Microsoft Excel — [It allows sectioning of data to view its…](https://en.wikipedia.org/wiki/Microsoft_Excel#:~:text=It%20allows%20sectioning%20of%20data%20to%20view%20its%20dependencies).

<a id="reading-source-3"></a>

3. XLSX I/O — Documentation — [This library does not require Microsoft(R) Excel(TM) to…](https://brechtsanders.github.io/xlsxio/#:~:text=This%20library%20does%20not%20require%20Microsoft%28R%29%20Excel%28TM%29%20to%20be%20installed.).

<details>
<summary>Related materials (7)</summary>

- [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io)
- [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer)
- [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free)
- [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel)
- [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML)
- [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)
- [Repository: libxls](https://github.com/libxls/libxls)

</details>


Wikipedia contributors: [Microsoft Excel — contributors and revision history](https://en.wikipedia.org/wiki/Microsoft_Excel?action=history). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

Brecht Sanders and XLSXIO contributors: [XLSX I/O — Documentation](https://brechtsanders.github.io/xlsxio/). [Source terms](https://brechtsanders.github.io/xlsxio/).

This page's text, translations and illustrations were created for LMX and are available under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). When redistributing, credit this page, link the licence and identify your changes.
