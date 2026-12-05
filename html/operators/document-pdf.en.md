# PDF documents

PDF documents — the PDFGen and PDFio libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\pdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| PDFGen | [Help](../../docs/core_catalog/bindings/documents_pdfgen.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L98920) | Create PDF documents, pages, text and vector graphics. |
| PDFio | [Help](../../docs/core_catalog/bindings/pdf_extra_pdfio.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L99579) | PDF reading and writing with file-owned dictionaries, arrays, objects and streams. |

## Contents

- [Documents, metadata and saving](#purpose-document)
- [Pages and sizes](#purpose-pages)
- [Text and fonts](#purpose-text)
- [Graphics and colors](#purpose-drawing)
- [Images](#purpose-images)
- [Links, annotations and navigation](#purpose-links)

<a id="purpose-document"></a>
## Documents, metadata and saving

A PDF document owns pages, objects and resources. Dictionaries and arrays describe its structure; streams hold bytes. Saving and releasing the document are separate operations.

### Documents, files and objects

| Arguments | Meaning and use |
| --- | --- |
| `pdf`, `obj`, `dict` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `filename`, `error_cb`, `error_data`, `fp`, `data`, `datalen`, `buffer`, `bufsize` | A file/byte contents and I/O, error/password callbacks. User state accompanies each callback. |
| `version`, `media_box`, `crop_box`, `encryption`, `permissions`, `owner_password`, `user_password` | PDF version, page/crop boxes and encryption settings. Permissions defines permitted actions; passwords belong to document owner and reader. |

- [`document\pdf\pdf_clear_err`](../../docs/core_catalog/bindings/document.lm2#L99255) — Acknowledge an outstanding pdf error
- [`document\pdf\pdf_create`](../../docs/core_catalog/bindings/document.lm2#L98928) — Create a new PDF object, with the given page width/height
- [`document\pdf\pdf_destroy`](../../docs/core_catalog/bindings/document.lm2#L99260) — Destroy the pdf object, and all of its associated memory
- [`document\pdf\pdf_get_err`](../../docs/core_catalog/bindings/document.lm2#L99281) — Retrieve the error message if any operation fails
- [`document\pdf\pdf_save`](../../docs/core_catalog/bindings/document.lm2#L99292) — Save the given pdf document to the supplied filename.
- [`document\pdf\pdf_save_file`](../../docs/core_catalog/bindings/document.lm2#L99314) — Save the given pdf document to the given FILE output
- [`document\pdf\pdfioFileAddOutputIntent`](../../docs/core_catalog/bindings/document.lm2#L101328)
- [`document\pdf\pdfioFileClose`](../../docs/core_catalog/bindings/document.lm2#L101118)
- [`document\pdf\pdfioFileCreate`](../../docs/core_catalog/bindings/document.lm2#L100322)
- [`document\pdf\pdfioFileCreateArrayObj`](../../docs/core_catalog/bindings/document.lm2#L101215)
- [`document\pdf\pdfioFileCreateICCObjFromData`](../../docs/core_catalog/bindings/document.lm2#L100441)
- [`document\pdf\pdfioFileCreateICCObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L100361)
- [`document\pdf\pdfioFileCreateNameObj`](../../docs/core_catalog/bindings/document.lm2#L101274)
- [`document\pdf\pdfioFileCreateNumberObj`](../../docs/core_catalog/bindings/document.lm2#L99700)
- [`document\pdf\pdfioFileCreateObj`](../../docs/core_catalog/bindings/document.lm2#L101231)
- [`document\pdf\pdfioFileCreateOutput`](../../docs/core_catalog/bindings/document.lm2#L99591)
- [`document\pdf\pdfioFileCreateTemporary`](../../docs/core_catalog/bindings/document.lm2#L100693)
- [`document\pdf\pdfioFileFindObj`](../../docs/core_catalog/bindings/document.lm2#L100564)
- [`document\pdf\pdfioFileGetAuthor`](../../docs/core_catalog/bindings/document.lm2#L101123)
- [`document\pdf\pdfioFileGetCatalog`](../../docs/core_catalog/bindings/document.lm2#L101128)
- [`document\pdf\pdfioFileGetCreationDate`](../../docs/core_catalog/bindings/document.lm2#L101133)
- [`document\pdf\pdfioFileGetCreator`](../../docs/core_catalog/bindings/document.lm2#L101138)
- [`document\pdf\pdfioFileGetID`](../../docs/core_catalog/bindings/document.lm2#L101143)
- [`document\pdf\pdfioFileGetKeywords`](../../docs/core_catalog/bindings/document.lm2#L101148)
- [`document\pdf\pdfioFileGetLanguage`](../../docs/core_catalog/bindings/document.lm2#L101153)
- [`document\pdf\pdfioFileGetModificationDate`](../../docs/core_catalog/bindings/document.lm2#L101158)
- [`document\pdf\pdfioFileGetName`](../../docs/core_catalog/bindings/document.lm2#L101163)
- [`document\pdf\pdfioFileGetNumObjs`](../../docs/core_catalog/bindings/document.lm2#L101168)
- [`document\pdf\pdfioFileGetObj`](../../docs/core_catalog/bindings/document.lm2#L100548)
- [`document\pdf\pdfioFileGetPermissions`](../../docs/core_catalog/bindings/document.lm2#L101247)
- [`document\pdf\pdfioFileGetProducer`](../../docs/core_catalog/bindings/document.lm2#L101178)
- [`document\pdf\pdfioFileGetSubject`](../../docs/core_catalog/bindings/document.lm2#L101183)
- [`document\pdf\pdfioFileGetTitle`](../../docs/core_catalog/bindings/document.lm2#L101188)
- [`document\pdf\pdfioFileGetVersion`](../../docs/core_catalog/bindings/document.lm2#L101193)
- [`document\pdf\pdfioFileOpen`](../../docs/core_catalog/bindings/document.lm2#L100090)
- [`document\pdf\pdfioFileSetAuthor`](../../docs/core_catalog/bindings/document.lm2#L101339)
- [`document\pdf\pdfioFileSetCreationDate`](../../docs/core_catalog/bindings/document.lm2#L100464)
- [`document\pdf\pdfioFileSetCreator`](../../docs/core_catalog/bindings/document.lm2#L101344)
- [`document\pdf\pdfioFileSetKeywords`](../../docs/core_catalog/bindings/document.lm2#L101349)
- [`document\pdf\pdfioFileSetLanguage`](../../docs/core_catalog/bindings/document.lm2#L101354)
- [`document\pdf\pdfioFileSetModificationDate`](../../docs/core_catalog/bindings/document.lm2#L100469)
- [`document\pdf\pdfioFileSetPermissions`](../../docs/core_catalog/bindings/document.lm2#L100075)
- [`document\pdf\pdfioFileSetSubject`](../../docs/core_catalog/bindings/document.lm2#L101359)
- [`document\pdf\pdfioFileSetTitle`](../../docs/core_catalog/bindings/document.lm2#L101364)
- [`document\pdf\pdfioObjClose`](../../docs/core_catalog/bindings/document.lm2#L101048)
- [`document\pdf\pdfioObjCopy`](../../docs/core_catalog/bindings/document.lm2#L101301)
- [`document\pdf\pdfioObjCreateStream`](../../docs/core_catalog/bindings/document.lm2#L100115)
- [`document\pdf\pdfioObjGetArray`](../../docs/core_catalog/bindings/document.lm2#L101053)
- [`document\pdf\pdfioObjGetDict`](../../docs/core_catalog/bindings/document.lm2#L101058)
- [`document\pdf\pdfioObjGetGeneration`](../../docs/core_catalog/bindings/document.lm2#L101063)
- [`document\pdf\pdfioObjGetLength`](../../docs/core_catalog/bindings/document.lm2#L101068)
- [`document\pdf\pdfioObjGetName`](../../docs/core_catalog/bindings/document.lm2#L101073)
- [`document\pdf\pdfioObjGetNumber`](../../docs/core_catalog/bindings/document.lm2#L101078)
- [`document\pdf\pdfioObjGetSubtype`](../../docs/core_catalog/bindings/document.lm2#L101083)
- [`document\pdf\pdfioObjGetType`](../../docs/core_catalog/bindings/document.lm2#L101088)
- [`document\pdf\pdfioObjOpenStream`](../../docs/core_catalog/bindings/document.lm2#L99614)

### PDF dictionaries and arrays

| Arguments | Meaning and use |
| --- | --- |
| `dict`, `a`, `pdf` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `key`, `value`, `n`, `valuelen`, `length`, `cb`, `cb_data` | A dictionary key or array index, assigned value and its length. During dictionary iteration, a callback receives keys along with cb_data. |

- [`document\pdf\pdfioArrayAppendArray`](../../docs/core_catalog/bindings/document.lm2#L100730)
- [`document\pdf\pdfioArrayAppendBinary`](../../docs/core_catalog/bindings/document.lm2#L100349)
- [`document\pdf\pdfioArrayAppendBoolean`](../../docs/core_catalog/bindings/document.lm2#L99603)
- [`document\pdf\pdfioArrayAppendDate`](../../docs/core_catalog/bindings/document.lm2#L100453)
- [`document\pdf\pdfioArrayAppendDict`](../../docs/core_catalog/bindings/document.lm2#L100735)
- [`document\pdf\pdfioArrayAppendName`](../../docs/core_catalog/bindings/document.lm2#L100740)
- [`document\pdf\pdfioArrayAppendNumber`](../../docs/core_catalog/bindings/document.lm2#L99689)
- [`document\pdf\pdfioArrayAppendObj`](../../docs/core_catalog/bindings/document.lm2#L100745)
- [`document\pdf\pdfioArrayCopy`](../../docs/core_catalog/bindings/document.lm2#L101204)
- [`document\pdf\pdfioArrayCreate`](../../docs/core_catalog/bindings/document.lm2#L101108)
- [`document\pdf\pdfioArrayGetArray`](../../docs/core_catalog/bindings/document.lm2#L100481)
- [`document\pdf\pdfioArrayGetBinary`](../../docs/core_catalog/bindings/document.lm2#L100664)
- [`document\pdf\pdfioArrayGetBoolean`](../../docs/core_catalog/bindings/document.lm2#L100486)
- [`document\pdf\pdfioArrayGetDate`](../../docs/core_catalog/bindings/document.lm2#L100491)
- [`document\pdf\pdfioArrayGetDict`](../../docs/core_catalog/bindings/document.lm2#L100496)
- [`document\pdf\pdfioArrayGetName`](../../docs/core_catalog/bindings/document.lm2#L100501)
- [`document\pdf\pdfioArrayGetNumber`](../../docs/core_catalog/bindings/document.lm2#L100506)
- [`document\pdf\pdfioArrayGetObj`](../../docs/core_catalog/bindings/document.lm2#L100511)
- [`document\pdf\pdfioArrayGetType`](../../docs/core_catalog/bindings/document.lm2#L100521)
- [`document\pdf\pdfioArrayRemove`](../../docs/core_catalog/bindings/document.lm2#L100526)
- [`document\pdf\pdfioDictClear`](../../docs/core_catalog/bindings/document.lm2#L100771)
- [`document\pdf\pdfioDictCopy`](../../docs/core_catalog/bindings/document.lm2#L101226)
- [`document\pdf\pdfioDictCreate`](../../docs/core_catalog/bindings/document.lm2#L101113)
- [`document\pdf\pdfioDictGetArray`](../../docs/core_catalog/bindings/document.lm2#L100776)
- [`document\pdf\pdfioDictGetBinary`](../../docs/core_catalog/bindings/document.lm2#L100833)
- [`document\pdf\pdfioDictGetBoolean`](../../docs/core_catalog/bindings/document.lm2#L100781)
- [`document\pdf\pdfioDictGetDate`](../../docs/core_catalog/bindings/document.lm2#L100786)
- [`document\pdf\pdfioDictGetDict`](../../docs/core_catalog/bindings/document.lm2#L100791)
- [`document\pdf\pdfioDictGetKey`](../../docs/core_catalog/bindings/document.lm2#L100537)
- [`document\pdf\pdfioDictGetName`](../../docs/core_catalog/bindings/document.lm2#L100796)
- [`document\pdf\pdfioDictGetNumPairs`](../../docs/core_catalog/bindings/document.lm2#L100760)
- [`document\pdf\pdfioDictGetNumber`](../../docs/core_catalog/bindings/document.lm2#L100801)
- [`document\pdf\pdfioDictGetObj`](../../docs/core_catalog/bindings/document.lm2#L100806)
- [`document\pdf\pdfioDictGetType`](../../docs/core_catalog/bindings/document.lm2#L100816)
- [`document\pdf\pdfioDictIterateKeys`](../../docs/core_catalog/bindings/document.lm2#L100103)
- [`document\pdf\pdfioDictSetArray`](../../docs/core_catalog/bindings/document.lm2#L100857)
- [`document\pdf\pdfioDictSetBinary`](../../docs/core_catalog/bindings/document.lm2#L100293)
- [`document\pdf\pdfioDictSetBoolean`](../../docs/core_catalog/bindings/document.lm2#L100177)
- [`document\pdf\pdfioDictSetDate`](../../docs/core_catalog/bindings/document.lm2#L100306)
- [`document\pdf\pdfioDictSetDict`](../../docs/core_catalog/bindings/document.lm2#L100862)
- [`document\pdf\pdfioDictSetName`](../../docs/core_catalog/bindings/document.lm2#L100867)
- [`document\pdf\pdfioDictSetNull`](../../docs/core_catalog/bindings/document.lm2#L100821)
- [`document\pdf\pdfioDictSetNumber`](../../docs/core_catalog/bindings/document.lm2#L100239)
- [`document\pdf\pdfioDictSetObj`](../../docs/core_catalog/bindings/document.lm2#L100872)

### Content streams

| Arguments | Meaning and use |
| --- | --- |
| `st` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `buffer`, `bytes`, `bufsize`, `s`, `format`, `varargs` | Read/write bytes and length, or an output string/format. The stream retains its position between successive calls. |

- [`document\pdf\pdfioStreamClose`](../../docs/core_catalog/bindings/document.lm2#L101424)
- [`document\pdf\pdfioStreamConsume`](../../docs/core_catalog/bindings/document.lm2#L100575)
- [`document\pdf\pdfioStreamGetToken`](../../docs/core_catalog/bindings/document.lm2#L100373)
- [`document\pdf\pdfioStreamPeek`](../../docs/core_catalog/bindings/document.lm2#L100385)
- [`document\pdf\pdfioStreamPrintf`](../../docs/core_catalog/bindings/document.lm2#L100226)
- [`document\pdf\pdfioStreamPuts`](../../docs/core_catalog/bindings/document.lm2#L101451)
- [`document\pdf\pdfioStreamRead`](../../docs/core_catalog/bindings/document.lm2#L100390)
- [`document\pdf\pdfioStreamWrite`](../../docs/core_catalog/bindings/document.lm2#L100395)

### Geometry and content state

| Arguments | Meaning and use |
| --- | --- |
| `st`, `pdf`, `page`, `dict` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `width`, `x`, `y`, `x1`, `y1`, `x2`, `y2`, `tx` | Coordinates and dimensions in PDF page space. Display_width/display_height specifies image placement size separately from its pixel dimensions. |
| `colour`, `fill_colour`, `border_width`, `xradius`, `yradius`, `m`, `sx`, `sy` | Stroke/fill colors, width and path geometry. A matrix/scales transforms coordinates, and even_odd selects the fill rule. |

- [`document\pdf\pdf_add_cubic_bezier`](../../docs/core_catalog/bindings/document.lm2#L98969) — Add a cubic bezier curve to the document
- [`document\pdf\pdf_add_ellipse`](../../docs/core_catalog/bindings/document.lm2#L98947) — Add an ellipse to the document
- [`document\pdf\pdf_add_polygon`](../../docs/core_catalog/bindings/document.lm2#L99219) — Add an outline polygon to the document
- [`document\pdf\pdf_add_quadratic_bezier`](../../docs/core_catalog/bindings/document.lm2#L98989) — Add a quadratic bezier curve to the document
- [`document\pdf\pdfioContentBeginMarked`](../../docs/core_catalog/bindings/document.lm2#L101463)
- [`document\pdf\pdfioContentEndMarked`](../../docs/core_catalog/bindings/document.lm2#L101374)
- [`document\pdf\pdfioContentMatrixConcat`](../../docs/core_catalog/bindings/document.lm2#L100148)
- [`document\pdf\pdfioContentMatrixScale`](../../docs/core_catalog/bindings/document.lm2#L99832)
- [`document\pdf\pdfioContentMatrixTranslate`](../../docs/core_catalog/bindings/document.lm2#L99844)
- [`document\pdf\pdfioContentRestore`](../../docs/core_catalog/bindings/document.lm2#L101389)
- [`document\pdf\pdfioContentSave`](../../docs/core_catalog/bindings/document.lm2#L101394)
- [`document\pdf\pdfioContentSetFlatness`](../../docs/core_catalog/bindings/document.lm2#L99722)
- [`document\pdf\pdfioContentSetMiterLimit`](../../docs/core_catalog/bindings/document.lm2#L99770)

### Fonts and supporting data

| Arguments | Meaning and use |
| --- | --- |
| `font` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `err_cb`, `err_data`, `filename`, `data`, `data_size` | A file/byte contents and I/O, error/password callbacks. User state accompanies each callback. |
| `font`, `s`, `size` | Font, text, size and layout settings. Wrap_width bounds line wrapping, align selects alignment, and text_width receives measured width. |

- [`document\pdf\ttfCreate`](../../docs/core_catalog/bindings/document.lm2#L100638)
- [`document\pdf\ttfCreateData`](../../docs/core_catalog/bindings/document.lm2#L100708)
- [`document\pdf\ttfDelete`](../../docs/core_catalog/bindings/document.lm2#L100921)
- [`document\pdf\ttfGetAscent`](../../docs/core_catalog/bindings/document.lm2#L100926)
- [`document\pdf\ttfGetBounds`](../../docs/core_catalog/bindings/document.lm2#L101012)
- [`document\pdf\ttfGetCMap`](../../docs/core_catalog/bindings/document.lm2#L101023)
- [`document\pdf\ttfGetCopyright`](../../docs/core_catalog/bindings/document.lm2#L100936)
- [`document\pdf\ttfGetDescent`](../../docs/core_catalog/bindings/document.lm2#L100941)
- [`document\pdf\ttfGetExtents`](../../docs/core_catalog/bindings/document.lm2#L100037)
- [`document\pdf\ttfGetFamily`](../../docs/core_catalog/bindings/document.lm2#L100946)
- [`document\pdf\ttfGetItalicAngle`](../../docs/core_catalog/bindings/document.lm2#L100951)
- [`document\pdf\ttfGetPostScriptName`](../../docs/core_catalog/bindings/document.lm2#L100971)
- [`document\pdf\ttfGetStretch`](../../docs/core_catalog/bindings/document.lm2#L100976)
- [`document\pdf\ttfGetStyle`](../../docs/core_catalog/bindings/document.lm2#L100981)
- [`document\pdf\ttfGetVersion`](../../docs/core_catalog/bindings/document.lm2#L100986)
- [`document\pdf\ttfGetWeight`](../../docs/core_catalog/bindings/document.lm2#L100991)
- [`document\pdf\ttfIsFixedPitch`](../../docs/core_catalog/bindings/document.lm2#L101001)

<a id="purpose-pages"></a>
## Pages and sizes

Create a page with dimensions and content, then add it to the document. Page number, width and height describe the page; PDF-array size counts elements in a separate object.

| Arguments | Meaning and use |
| --- | --- |
| `pdf`, `page`, `font`, `dict`, `a`, `st` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `width`, `height` | Coordinates and dimensions in PDF page space. Display_width/display_height specifies image placement size separately from its pixel dimensions. |
| `n`, `srcpage`, `dict`, `degrees`, `decode`, `ch` | Page number/source page, parameter dictionary and rotation angle. Decode selects decoding of an opened page stream; ch is used for character width. |

- [`document\pdf\pdf_append_page`](../../docs/core_catalog/bindings/document.lm2#L99250) — Add a new page to the given pdf
- [`document\pdf\pdf_height`](../../docs/core_catalog/bindings/document.lm2#L99265) — Retrieves a PDF document height
- [`document\pdf\pdf_page_set_size`](../../docs/core_catalog/bindings/document.lm2#L99115) — Adjust the width/height of a specific page
- [`document\pdf\pdf_width`](../../docs/core_catalog/bindings/document.lm2#L99270) — Retrieves a PDF document width
- [`document\pdf\pdfioArrayGetSize`](../../docs/core_catalog/bindings/document.lm2#L100719)
- [`document\pdf\pdfioContentMatrixRotate`](../../docs/core_catalog/bindings/document.lm2#L99711)
- [`document\pdf\pdfioFileCreatePage`](../../docs/core_catalog/bindings/document.lm2#L101236)
- [`document\pdf\pdfioFileGetNumPages`](../../docs/core_catalog/bindings/document.lm2#L101173)
- [`document\pdf\pdfioFileGetPage`](../../docs/core_catalog/bindings/document.lm2#L100553)
- [`document\pdf\pdfioPageCopy`](../../docs/core_catalog/bindings/document.lm2#L101312)
- [`document\pdf\pdfioPageGetNumStreams`](../../docs/core_catalog/bindings/document.lm2#L101098)
- [`document\pdf\pdfioPageOpenStream`](../../docs/core_catalog/bindings/document.lm2#L100588)
- [`document\pdf\ttfGetCapHeight`](../../docs/core_catalog/bindings/document.lm2#L100931)
- [`document\pdf\ttfGetWidth`](../../docs/core_catalog/bindings/document.lm2#L100049)
- [`document\pdf\ttfGetXHeight`](../../docs/core_catalog/bindings/document.lm2#L100996)

<a id="example-capi_69504dbf1022ce9e"></a>
### Example: `document\pdf\pdf_width`

Read the configured width of an unsaved 300-by-200-point document.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\pdf\pdfgen\prepared\pdf_width(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `pdf` | A live pdf_doc successfully created with width 300.0 and height 200.0 points; no output file is opened. |

Conditions of this example:

- Keep the document alive through the query and release it with pdf_destroy afterward.

The example check expects: `300.0`.

[LMX example](../../docs/core_catalog/bindings/documents_pdfgen.help.lmx#L46) · [LMX test](../../docs/core_catalog/bindings/documents_pdfgen.help.lmx#L62)

<a id="example-capi_98004f45defe6c26"></a>
### Example: `document\pdf\pdfioArrayGetSize`

Count two numeric values in a PDF array.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\pdf\pdfio\prepared\pdfioArrayGetSize(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_a` | A pdfio_array_t created in a live fixture-owned pdfio_file_t, with two successful pdfioArrayAppendNumber operations for 1 and 2. |

Conditions of this example:

- Use an isolated in-memory or disposable output fixture and verify both append operations before admitting the accessor request.
- The array belongs to its PDFio file; keep that file open through the call and release the file through PDFio after the test.

The example check expects: `2`.

[LMX example](../../docs/core_catalog/bindings/pdf_extra_pdfio.help.lmx#L47) · [LMX test](../../docs/core_catalog/bindings/pdf_extra_pdfio.help.lmx#L63)

<a id="purpose-text"></a>
## Text and fonts

Select a font, size and placement settings before writing text. Width measurement supports alignment and wrapping; the selected text interface determines string encoding.

| Arguments | Meaning and use |
| --- | --- |
| `st`, `pdf`, `font`, `dict`, `page`, `a`, `obj` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `tx`, `ty`, `xoff`, `yoff`, `height` | Coordinates and dimensions in PDF page space. Display_width/display_height specifies image placement size separately from its pixel dimensions. |
| `unicode`, `font`, `s`, `size`, `name`, `text`, `spacing`, `font_name` | Font, text, size and layout settings. Wrap_width bounds line wrapping, align selects alignment, and text_width receives measured width. |

- [`document\pdf\pdf_add_text`](../../docs/core_catalog/bindings/document.lm2#L99182) — Add a text string to the document
- [`document\pdf\pdf_add_text_wrap`](../../docs/core_catalog/bindings/document.lm2#L99239) — Add a text string to the document, making it wrap if it is too long
- [`document\pdf\pdf_get_font_text_width`](../../docs/core_catalog/bindings/document.lm2#L99197) — Calculate the width of a given string in the current font
- [`document\pdf\pdf_set_font`](../../docs/core_catalog/bindings/document.lm2#L99303) — Sets the font to use for text objects.
- [`document\pdf\pdfioArrayAppendString`](../../docs/core_catalog/bindings/document.lm2#L100750)
- [`document\pdf\pdfioArrayGetString`](../../docs/core_catalog/bindings/document.lm2#L100516)
- [`document\pdf\pdfioContentSetTextCharacterSpacing`](../../docs/core_catalog/bindings/document.lm2#L99803)
- [`document\pdf\pdfioContentSetTextFont`](../../docs/core_catalog/bindings/document.lm2#L100263)
- [`document\pdf\pdfioContentSetTextLeading`](../../docs/core_catalog/bindings/document.lm2#L99759)
- [`document\pdf\pdfioContentSetTextMatrix`](../../docs/core_catalog/bindings/document.lm2#L100153)
- [`document\pdf\pdfioContentSetTextRenderingMode`](../../docs/core_catalog/bindings/document.lm2#L100164)
- [`document\pdf\pdfioContentSetTextRise`](../../docs/core_catalog/bindings/document.lm2#L99792)
- [`document\pdf\pdfioContentSetTextWordSpacing`](../../docs/core_catalog/bindings/document.lm2#L99808)
- [`document\pdf\pdfioContentSetTextXScaling`](../../docs/core_catalog/bindings/document.lm2#L99781)
- [`document\pdf\pdfioContentTextBegin`](../../docs/core_catalog/bindings/document.lm2#L101404)
- [`document\pdf\pdfioContentTextEnd`](../../docs/core_catalog/bindings/document.lm2#L101409)
- [`document\pdf\pdfioContentTextMeasure`](../../docs/core_catalog/bindings/document.lm2#L100251)
- [`document\pdf\pdfioContentTextMoveLine`](../../docs/core_catalog/bindings/document.lm2#L99849)
- [`document\pdf\pdfioContentTextMoveTo`](../../docs/core_catalog/bindings/document.lm2#L99854)
- [`document\pdf\pdfioContentTextNewLine`](../../docs/core_catalog/bindings/document.lm2#L101414)
- [`document\pdf\pdfioContentTextNewLineShow`](../../docs/core_catalog/bindings/document.lm2#L99886)
- [`document\pdf\pdfioContentTextNewLineShowf`](../../docs/core_catalog/bindings/document.lm2#L99902)
- [`document\pdf\pdfioContentTextNextLine`](../../docs/core_catalog/bindings/document.lm2#L101419)
- [`document\pdf\pdfioContentTextShow`](../../docs/core_catalog/bindings/document.lm2#L99648)
- [`document\pdf\pdfioContentTextShowJustified`](../../docs/core_catalog/bindings/document.lm2#L99677)
- [`document\pdf\pdfioContentTextShowf`](../../docs/core_catalog/bindings/document.lm2#L99662)
- [`document\pdf\pdfioDictGetString`](../../docs/core_catalog/bindings/document.lm2#L100811)
- [`document\pdf\pdfioDictSetString`](../../docs/core_catalog/bindings/document.lm2#L100882)
- [`document\pdf\pdfioDictSetStringf`](../../docs/core_catalog/bindings/document.lm2#L100336)
- [`document\pdf\pdfioFileCreateFontObjFromBase`](../../docs/core_catalog/bindings/document.lm2#L101269)
- [`document\pdf\pdfioFileCreateFontObjFromData`](../../docs/core_catalog/bindings/document.lm2#L100409)
- [`document\pdf\pdfioFileCreateFontObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L100201)
- [`document\pdf\pdfioFileCreateStringObj`](../../docs/core_catalog/bindings/document.lm2#L101285)
- [`document\pdf\pdfioPageDictAddFont`](../../docs/core_catalog/bindings/document.lm2#L100906)
- [`document\pdf\pdfioStreamPutChar`](../../docs/core_catalog/bindings/document.lm2#L100060)
- [`document\pdf\pdfioStringCreate`](../../docs/core_catalog/bindings/document.lm2#L101290)
- [`document\pdf\pdfioStringCreatef`](../../docs/core_catalog/bindings/document.lm2#L100214)
- [`document\pdf\ttfGetMaxChar`](../../docs/core_catalog/bindings/document.lm2#L100956)
- [`document\pdf\ttfGetMinChar`](../../docs/core_catalog/bindings/document.lm2#L100961)
- [`document\pdf\ttfGetNumFonts`](../../docs/core_catalog/bindings/document.lm2#L100966)

<a id="purpose-drawing"></a>
## Graphics and colors

Build a path from lines and curves, then stroke or fill it. Color, line width, coordinate transforms and clipping define drawing state.

| Arguments | Meaning and use |
| --- | --- |
| `st`, `pdf`, `page`, `dict` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `y`, `x`, `width`, `height`, `x1`, `y1`, `x2`, `y2` | Coordinates and dimensions in PDF page space. Display_width/display_height specifies image placement size separately from its pixel dimensions. |
| `colour`, `border_width`, `even_odd`, `fill_colour`, `m`, `stroke_colour`, `stroke_width`, `radius` | Stroke/fill colors, width and path geometry. A matrix/scales transforms coordinates, and even_odd selects the fill rule. |
| `g`, `r`, `b`, `num_colors`, `name`, `c`, `m`, `k` | RGB/CMYK components, color-space settings or an array of drawing commands with its operation count. |

- [`document\pdf\pdf_add_barcode`](../../docs/core_catalog/bindings/document.lm2#L99134) — Add a barcode to the document
- [`document\pdf\pdf_add_circle`](../../docs/core_catalog/bindings/document.lm2#L99024) — Add a circle to the document
- [`document\pdf\pdf_add_custom_path`](../../docs/core_catalog/bindings/document.lm2#L99165) — Add a custom path to the document
- [`document\pdf\pdf_add_filled_polygon`](../../docs/core_catalog/bindings/document.lm2#L99214) — Add a filled polygon to the document
- [`document\pdf\pdf_add_filled_rectangle`](../../docs/core_catalog/bindings/document.lm2#L99078) — Add a filled rectangle to the document
- [`document\pdf\pdf_add_line`](../../docs/core_catalog/bindings/document.lm2#L99061) — Add a line to the document
- [`document\pdf\pdf_add_rectangle`](../../docs/core_catalog/bindings/document.lm2#L99083) — Add an outline rectangle to the document
- [`document\pdf\pdf_add_rgb24`](../../docs/core_catalog/bindings/document.lm2#L99043) — Add a raw 24 bit per pixel RGB buffer as an image to the document
- [`document\pdf\pdfioArrayCreateColorFromICCObj`](../../docs/core_catalog/bindings/document.lm2#L101258)
- [`document\pdf\pdfioArrayCreateColorFromMatrix`](../../docs/core_catalog/bindings/document.lm2#L100624)
- [`document\pdf\pdfioArrayCreateColorFromPalette`](../../docs/core_catalog/bindings/document.lm2#L100676)
- [`document\pdf\pdfioArrayCreateColorFromPrimaries`](../../docs/core_catalog/bindings/document.lm2#L100609)
- [`document\pdf\pdfioArrayCreateColorFromStandard`](../../docs/core_catalog/bindings/document.lm2#L100651)
- [`document\pdf\pdfioContentClip`](../../docs/core_catalog/bindings/document.lm2#L99625)
- [`document\pdf\pdfioContentFill`](../../docs/core_catalog/bindings/document.lm2#L99630)
- [`document\pdf\pdfioContentFillAndStroke`](../../docs/core_catalog/bindings/document.lm2#L99635)
- [`document\pdf\pdfioContentPathClose`](../../docs/core_catalog/bindings/document.lm2#L101379)
- [`document\pdf\pdfioContentPathCurve`](../../docs/core_catalog/bindings/document.lm2#L100023)
- [`document\pdf\pdfioContentPathCurve13`](../../docs/core_catalog/bindings/document.lm2#L99978)
- [`document\pdf\pdfioContentPathCurve23`](../../docs/core_catalog/bindings/document.lm2#L99992)
- [`document\pdf\pdfioContentPathEnd`](../../docs/core_catalog/bindings/document.lm2#L101384)
- [`document\pdf\pdfioContentPathLineTo`](../../docs/core_catalog/bindings/document.lm2#L99866)
- [`document\pdf\pdfioContentPathMoveTo`](../../docs/core_catalog/bindings/document.lm2#L99871)
- [`document\pdf\pdfioContentPathRect`](../../docs/core_catalog/bindings/document.lm2#L100006)
- [`document\pdf\pdfioContentSetDashPattern`](../../docs/core_catalog/bindings/document.lm2#L99916)
- [`document\pdf\pdfioContentSetFillColorDeviceCMYK`](../../docs/core_catalog/bindings/document.lm2#L99959)
- [`document\pdf\pdfioContentSetFillColorDeviceGray`](../../docs/core_catalog/bindings/document.lm2#L99733)
- [`document\pdf\pdfioContentSetFillColorDeviceRGB`](../../docs/core_catalog/bindings/document.lm2#L99929)
- [`document\pdf\pdfioContentSetFillColorGray`](../../docs/core_catalog/bindings/document.lm2#L99738)
- [`document\pdf\pdfioContentSetFillColorRGB`](../../docs/core_catalog/bindings/document.lm2#L99934)
- [`document\pdf\pdfioContentSetFillColorSpace`](../../docs/core_catalog/bindings/document.lm2#L101435)
- [`document\pdf\pdfioContentSetLineCap`](../../docs/core_catalog/bindings/document.lm2#L100126)
- [`document\pdf\pdfioContentSetLineJoin`](../../docs/core_catalog/bindings/document.lm2#L100137)
- [`document\pdf\pdfioContentSetLineWidth`](../../docs/core_catalog/bindings/document.lm2#L99819)
- [`document\pdf\pdfioContentSetStrokeColorDeviceCMYK`](../../docs/core_catalog/bindings/document.lm2#L99964)
- [`document\pdf\pdfioContentSetStrokeColorDeviceGray`](../../docs/core_catalog/bindings/document.lm2#L99743)
- [`document\pdf\pdfioContentSetStrokeColorDeviceRGB`](../../docs/core_catalog/bindings/document.lm2#L99939)
- [`document\pdf\pdfioContentSetStrokeColorGray`](../../docs/core_catalog/bindings/document.lm2#L99748)
- [`document\pdf\pdfioContentSetStrokeColorRGB`](../../docs/core_catalog/bindings/document.lm2#L99944)
- [`document\pdf\pdfioContentSetStrokeColorSpace`](../../docs/core_catalog/bindings/document.lm2#L101440)
- [`document\pdf\pdfioContentStroke`](../../docs/core_catalog/bindings/document.lm2#L101399)
- [`document\pdf\pdfioDictGetRect`](../../docs/core_catalog/bindings/document.lm2#L100845)
- [`document\pdf\pdfioDictSetRect`](../../docs/core_catalog/bindings/document.lm2#L100877)
- [`document\pdf\pdfioPageDictAddColorSpace`](../../docs/core_catalog/bindings/document.lm2#L100894)

<a id="purpose-images"></a>
## Images

Create an image from a file or pixel array, attach it to page resources and place it in page coordinates. Image dimensions and displayed page dimensions are separate.

| Arguments | Meaning and use |
| --- | --- |
| `pdf`, `obj`, `page`, `dict`, `st` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `x`, `y`, `display_width`, `display_height`, `width`, `height` | Coordinates and dimensions in PDF page space. Display_width/display_height specifies image placement size separately from its pixel dimensions. |
| `data`, `interpolate`, `len`, `color_data`, `w`, `h`, `width`, `height` | Source pixels with dimensions/channel count or an image file. Alpha describes transparency; interpolate selects interpolation when scaling. |

- [`document\pdf\pdf_add_image_data`](../../docs/core_catalog/bindings/document.lm2#L99101) — Add image data as an image to the document.
- [`document\pdf\pdf_add_image_file`](../../docs/core_catalog/bindings/document.lm2#L99006) — Add an image file as an image to the document.
- [`document\pdf\pdfioContentDrawImage`](../../docs/core_catalog/bindings/document.lm2#L100279)
- [`document\pdf\pdfioFileCreateImageObjFromData`](../../docs/core_catalog/bindings/document.lm2#L100427)
- [`document\pdf\pdfioFileCreateImageObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L100189)
- [`document\pdf\pdfioImageGetBytesPerLine`](../../docs/core_catalog/bindings/document.lm2#L101033)
- [`document\pdf\pdfioImageGetHeight`](../../docs/core_catalog/bindings/document.lm2#L101038)
- [`document\pdf\pdfioImageGetWidth`](../../docs/core_catalog/bindings/document.lm2#L101043)
- [`document\pdf\pdfioPageDictAddImage`](../../docs/core_catalog/bindings/document.lm2#L100911)

<a id="purpose-links"></a>
## Links, annotations and navigation

A bookmark connects a label to a document location and can belong to a bookmark hierarchy. It defines navigation independently of page graphics.

| Arguments | Meaning and use |
| --- | --- |
| `pdf`, `page` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `parent`, `name`, `page` | Parent bookmark, caption and target page. Parent determines the new entry’s place in the navigation tree. |

- [`document\pdf\pdf_add_bookmark`](../../docs/core_catalog/bindings/document.lm2#L99148) — Add a bookmark to the document

[All operator groups](../operators.en.md)
