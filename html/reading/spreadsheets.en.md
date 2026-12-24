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

<details>
<summary>Back to Reading for the Curious (9)</summary>

**index.en.md**

- [Text, documents and formats / Documents for people](../read.html?doc=html/reading/index.en.md&lang=en#reading-text-publishing)

**sql.en.md**

- [How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en#reading-connection-spreadsheets)

**scientific-arrays.en.md**

- [How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en#reading-connection-spreadsheets)

**arrays-lists.en.md**

- [How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en#reading-connection-spreadsheets)

**xml.en.md**

- [How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en#reading-connection-spreadsheets)

**floating-point.en.md**

- [How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en#reading-connection-spreadsheets)

**maps-hashes.en.md**

- [How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en#reading-connection-spreadsheets)

**archives.en.md**

- [How archives package many files and recover them again](../read.html?doc=html/reading/archives.en.md&lang=en#reading-connection-spreadsheets)

**big-integers.en.md**

- [How large integers and modular arithmetic extend machine-word calculations](../read.html?doc=html/reading/big-integers.en.md&lang=en#reading-connection-spreadsheets)

</details>

<a id="reading-content"></a>

# How spreadsheet files store cells, sheets and their relationships

A price changes in one cell, a grid position, and the order total is recalculated. A spreadsheet joins a data grid to dependencies between calculations. The document is a workbook; its worksheets are separate sheets with their own grids.

## A coordinate locates a value without explaining it

Address C4 locates a cell at the intersection of column C and row 4. The row and column headings tell us what was measured and in which units.

Suppose the cell contains 0.25. Choosing a percentage number format displays 25%. Calculations still use 0.25.

Ticket number `0012` serves another purpose. It is an identifier. Storing it as a [text string](../read.html?doc=html/reading/unicode-text.en.md&lang=en#reading-content) preserves the leading zeros. Converting it to an integer, a whole number, loses them.

<a id="reading-connection-scientific-arrays"></a>

A [scientific array](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en#reading-content) connects measurements to axes and units. That meaning goes beyond a cell’s address.

<a id="reading-connection-floating-point"></a>

Number formatting can hide rounding. [Floating-point](../read.html?doc=html/reading/floating-point.en.md&lang=en#reading-content), a numeric representation with a limited number of significant digits, explains why two displayed decimal places do not make the stored value an exact decimal fraction.

<a id="reading-connection-big-integers"></a>

When every digit of a large integer matters, [big integers provide expandable exact storage](../read.html?doc=html/reading/big-integers.en.md&lang=en#reading-content). Converting to an ordinary numeric cell requires a separate precision check.

<a id="reading-figure-1"></a>

![Position and value are different things](images/spreadsheets-1.en.svg)

Coordinates locate a cell; headers and value types explain what it means.

<a id="reading-quote-1"></a>

How is an Excel worksheet organised?

> a grid of cells arranged in numbered rows

[a grid of cells arranged in numbered rows…](https://en.wikipedia.org/wiki/Microsoft_Excel#:~:text=Microsoft%20Excel%20has%20the%20basic%20features%20of%20all%20spreadsheets).

After sorting, row 17 may contain a different order. Keep the order number in a separate column and use it as a [lookup key](../read.html?doc=html/reading/key-value.en.md&lang=en#reading-content) to find that order again.


<a id="reading-quote-5"></a>

> zero based index for both row and column

[zero based…](https://xlsxwriter.readthedocs.io/working_with_cell_notation.html#:~:text=zero%20based%20index%20for%20both%20row%20and%20column).

In XlsxWriter, C4 means row 3 and column 2. The sheet and the program start counting at different numbers, so subtract one from both coordinates.


<a id="reading-example-offset-spreadsheets"></a>

### Cell C4 in a flat array

Copy range A1:C4 into an [array](../read.html?doc=html/reading/arrays-lists.en.md&lang=en#reading-content), row by row. Reserve an entry for every cell, including empty ones.

```lmx
rowNumber :int 4
columnNumber :int 3
columns :int 3
return: (rowNumber - 1) * columns + columnNumber - 1
```

Nine cells in the first three rows and two in row four precede C4. Its index is 11. Skipping blank cells would invalidate this calculation.

Full example: [reading\_offsets.lm2](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Freading_offsets.lm2&lang=en#line-24).

<a id="reading-figure-7"></a>

![Indices for cells A1 through C4](images/spreadsheets-7.en.svg)

Columns run from A to C. Moving down one row adds 3 to the index, just like [moving between tile rows](../read.html?doc=html/reading/tilemaps.en.md&lang=en#reading-content).

## A formula connects inputs to a result

A formula is an expression that computes a value from other cells. A relative reference changes its address when copied, while an absolute reference fixes a selected coordinate. Dependencies form chains; a cycle needs a special calculation mode or an error. To review a large dataset, a PivotTable groups records by selected fields and calculates summaries. A scenario manager retains input sets for comparing alternatives. These tools rely on what the data means as well as where it is placed.

<a id="reading-figure-2"></a>

![Results depend on source cells](images/spreadsheets-2.en.svg)

Changing input cells requires recalculating formulas that depend on them.

<a id="reading-quote-2"></a>

A pivot table reorganises a dataset for comparison without making one fixed view the only interpretation.

> It allows sectioning of data to view its dependencies

[It allows sectioning of data to view its…](https://en.wikipedia.org/wiki/Microsoft_Excel#:~:text=It%20allows%20sectioning%20of%20data%20to%20view%20its%20dependencies).

Each row in a sales log represents one purchase. Group the records by month to compare summer and winter revenue. Now group the same records by store to see whether the difference appears in every store.


## A workbook holds more than one grid

XLSX stores a workbook in an [archive](../read.html?doc=html/reading/archives.en.md&lang=en#reading-content). Inside, linked [XML](../read.html?doc=html/reading/xml.en.md&lang=en#reading-content) files use named elements to describe worksheets, styles and other parts of the book. This representation belongs to the Office Open XML family.

To send just the values of a single sheet, CSV (comma-separated values), a format of delimited text fields, is often enough. Try to work out what gets lost. Suppose a cell held the formula `=2*3`. Send just the result, `6`, and we can read it back but can no longer recover the original factors.

<a id="reading-connection-sql"></a>

For queries and coordinated updates across many rows, compare a worksheet with an [SQL table](../read.html?doc=html/reading/sql.en.md&lang=en#reading-content), a database table with explicit query and update rules.

<a id="reading-connection-xml"></a>

Workbook parts are easier to understand through [XML](../read.html?doc=html/reading/xml.en.md&lang=en#reading-content): tags supply structure, while the workbook format defines links between sheets, formulas and saved values.

<a id="reading-connection-archives"></a>

In XLSX, separate document parts are combined in an [archive](../read.html?doc=html/reading/archives.en.md&lang=en#reading-content), one file containing named entries.

<a id="reading-figure-3"></a>

![A workbook stores more than cell values](images/spreadsheets-3.en.svg)

The large frame contains workbook parts and their relationships. CSV on the right conveys a much simpler value table; an exchange must decide in advance which formulas, presentation and related parts need preserving.

<a id="reading-quote-4"></a>

> is returned as a list of strings

[is returned as…](https://docs.python.org/3/library/csv.html#:~:text=is%20returned%20as%20a%20list%20of%20strings).

That is how Python’s `csv.reader` [reads a table row](../read.html?doc=html/operators/document-table.en.md&lang=en#purpose-reading) with its default settings. Consider `007,6`. The first column holds a product code and we want its leading zeros. The second is a quantity that we can convert to a number for summation.


## An empty cell still has a coordinate

A reader may skip empty cells, so its third returned value need not belong to column C. The caller needs an agreement about coordinates and empty cells. A table schema describes expected columns, types and whether emptiness is allowed; it makes number 12 a quantity rather than part of a date. In the XLSXIO examples, a handle identifies an open worksheet and a pointer addresses result storage. Check whether a row or cell was read successfully before using its value.

<a id="reading-connection-arrays-lists"></a>

A stream of nonempty values and the original grid are different [collection representations](../read.html?doc=html/reading/arrays-lists.en.md&lang=en#reading-content). The next result’s position is not automatically its column number.

<a id="reading-connection-maps-hashes"></a>

After recognizing headings, columns can be located through a [map](../read.html?doc=html/reading/maps-hashes.en.md&lang=en#reading-content), an association from names to stored values. Reordering columns then need not force meanings to be guessed from positions.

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

## A saved result may await recalculation

A cached result is the saved output of an earlier calculation. XLSX may store both a formula and that value; changing its inputs does not make the old result current. A reader such as XLSXIO extracts data without becoming a complete recalculation engine. The parties therefore agree who recalculates the workbook and when. Reading a string also involves ownership, responsibility for releasing storage: use returned text before its matching free and retain no borrowed addresses beyond that lifetime. [Formulas and cached values in Open XML](https://learn.microsoft.com/en-us/office/open-xml/spreadsheet/working-with-formulas#formulas-in-spreadsheetml).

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

<details>
<summary>Back to Reading for the Curious (9)</summary>

**index.en.md**

- [Text, documents and formats / Documents for people](../read.html?doc=html/reading/index.en.md&lang=en#reading-text-publishing)

**sql.en.md**

- [How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en#reading-connection-spreadsheets)

**scientific-arrays.en.md**

- [How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en#reading-connection-spreadsheets)

**arrays-lists.en.md**

- [How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en#reading-connection-spreadsheets)

**xml.en.md**

- [How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en#reading-connection-spreadsheets)

**floating-point.en.md**

- [How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en#reading-connection-spreadsheets)

**maps-hashes.en.md**

- [How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en#reading-connection-spreadsheets)

**archives.en.md**

- [How archives package many files and recover them again](../read.html?doc=html/reading/archives.en.md&lang=en#reading-connection-spreadsheets)

**big-integers.en.md**

- [How large integers and modular arithmetic extend machine-word calculations](../read.html?doc=html/reading/big-integers.en.md&lang=en#reading-connection-spreadsheets)

</details>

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

<a id="reading-source-4"></a>

4. Python — csv.reader — [is returned as…](https://docs.python.org/3/library/csv.html#:~:text=is%20returned%20as%20a%20list%20of%20strings).

<a id="reading-source-5"></a>

5. XlsxWriter — Working with cell notation — [zero based…](https://xlsxwriter.readthedocs.io/working_with_cell_notation.html#:~:text=zero%20based%20index%20for%20both%20row%20and%20column).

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

Python Software Foundation: [Python — csv.reader](https://docs.python.org/3/library/csv.html). [Source terms](https://docs.python.org/3/license.html).

John McNamara: [XlsxWriter — Working with cell notation](https://xlsxwriter.readthedocs.io/working_with_cell_notation.html). [Source terms](https://xlsxwriter.readthedocs.io/license.html).

This page's text, translations and illustrations were created for LMX and are available under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). When redistributing, credit this page, link the licence and identify your changes.
