# PDF documents

PDF documents — the PDFGen and PDFio libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\pdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| PDFGen | [Help](../../docs/core_catalog/bindings/documents_pdfgen.help.lmx) | [Adapters](../../docs/core_catalog/bindings/documents_pdfgen.lm3) | Create PDF documents, pages, text and vector graphics. |
| PDFio | [Help](../../docs/core_catalog/bindings/pdf_extra_pdfio.help.lmx) | [Adapters](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3) | PDF reading and writing with file-owned dictionaries, arrays, objects and streams. |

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

- [`document\pdf\pdf_clear_err`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L607) — Acknowledge an outstanding pdf error
- [`document\pdf\pdf_create`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L619) — Create a new PDF object, with the given page width/height
- [`document\pdf\pdf_destroy`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L633) — Destroy the pdf object, and all of its associated memory
- [`document\pdf\pdf_get_err`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L645) — Retrieve the error message if any operation fails
- [`document\pdf\pdf_save`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L701) — Save the given pdf document to the supplied filename.
- [`document\pdf\pdf_save_file`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L714) — Save the given pdf document to the given FILE output
- [`document\pdf\pdfioFileAddOutputIntent`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3553)
- [`document\pdf\pdfioFileClose`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3571)
- [`document\pdf\pdfioFileCreate`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3583)
- [`document\pdf\pdfioFileCreateArrayObj`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3600)
- [`document\pdf\pdfioFileCreateICCObjFromData`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3655)
- [`document\pdf\pdfioFileCreateICCObjFromFile`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3670)
- [`document\pdf\pdfioFileCreateNameObj`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3717)
- [`document\pdf\pdfioFileCreateNumberObj`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3730)
- [`document\pdf\pdfioFileCreateObj`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3743)
- [`document\pdf\pdfioFileCreateOutput`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3756)
- [`document\pdf\pdfioFileCreateTemporary`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3800)
- [`document\pdf\pdfioFileFindObj`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3818)
- [`document\pdf\pdfioFileGetAuthor`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3831)
- [`document\pdf\pdfioFileGetCatalog`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3843)
- [`document\pdf\pdfioFileGetCreationDate`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3855)
- [`document\pdf\pdfioFileGetCreator`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3867)
- [`document\pdf\pdfioFileGetID`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3879)
- [`document\pdf\pdfioFileGetKeywords`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3891)
- [`document\pdf\pdfioFileGetLanguage`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3903)
- [`document\pdf\pdfioFileGetModificationDate`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3915)
- [`document\pdf\pdfioFileGetName`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3927)
- [`document\pdf\pdfioFileGetNumObjs`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3939)
- [`document\pdf\pdfioFileGetObj`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3963)
- [`document\pdf\pdfioFileGetPermissions`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3989)
- [`document\pdf\pdfioFileGetProducer`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4002)
- [`document\pdf\pdfioFileGetSubject`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4014)
- [`document\pdf\pdfioFileGetTitle`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4026)
- [`document\pdf\pdfioFileGetVersion`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4038)
- [`document\pdf\pdfioFileOpen`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4050)
- [`document\pdf\pdfioFileSetAuthor`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4066)
- [`document\pdf\pdfioFileSetCreationDate`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4079)
- [`document\pdf\pdfioFileSetCreator`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4092)
- [`document\pdf\pdfioFileSetKeywords`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4105)
- [`document\pdf\pdfioFileSetLanguage`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4118)
- [`document\pdf\pdfioFileSetModificationDate`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4131)
- [`document\pdf\pdfioFileSetPermissions`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4144)
- [`document\pdf\pdfioFileSetSubject`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4160)
- [`document\pdf\pdfioFileSetTitle`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4173)
- [`document\pdf\pdfioObjClose`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4222)
- [`document\pdf\pdfioObjCopy`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4234)
- [`document\pdf\pdfioObjCreateStream`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4247)
- [`document\pdf\pdfioObjGetArray`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4260)
- [`document\pdf\pdfioObjGetDict`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4272)
- [`document\pdf\pdfioObjGetGeneration`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4284)
- [`document\pdf\pdfioObjGetLength`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4296)
- [`document\pdf\pdfioObjGetName`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4308)
- [`document\pdf\pdfioObjGetNumber`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4320)
- [`document\pdf\pdfioObjGetSubtype`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4332)
- [`document\pdf\pdfioObjGetType`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4344)
- [`document\pdf\pdfioObjOpenStream`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4356)

### PDF dictionaries and arrays

| Arguments | Meaning and use |
| --- | --- |
| `dict`, `a`, `pdf` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `key`, `value`, `n`, `valuelen`, `length`, `cb`, `cb_data` | A dictionary key or array index, assigned value and its length. During dictionary iteration, a callback receives keys along with cb_data. |

- [`document\pdf\pdfioArrayAppendArray`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L1971)
- [`document\pdf\pdfioArrayAppendBinary`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L1984)
- [`document\pdf\pdfioArrayAppendBoolean`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L1998)
- [`document\pdf\pdfioArrayAppendDate`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2011)
- [`document\pdf\pdfioArrayAppendDict`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2024)
- [`document\pdf\pdfioArrayAppendName`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2037)
- [`document\pdf\pdfioArrayAppendNumber`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2050)
- [`document\pdf\pdfioArrayAppendObj`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2063)
- [`document\pdf\pdfioArrayCopy`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2089)
- [`document\pdf\pdfioArrayCreate`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2102)
- [`document\pdf\pdfioArrayGetArray`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2193)
- [`document\pdf\pdfioArrayGetBinary`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2206)
- [`document\pdf\pdfioArrayGetBoolean`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2220)
- [`document\pdf\pdfioArrayGetDate`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2233)
- [`document\pdf\pdfioArrayGetDict`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2246)
- [`document\pdf\pdfioArrayGetName`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2259)
- [`document\pdf\pdfioArrayGetNumber`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2272)
- [`document\pdf\pdfioArrayGetObj`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2285)
- [`document\pdf\pdfioArrayGetType`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2323)
- [`document\pdf\pdfioArrayRemove`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2336)
- [`document\pdf\pdfioDictClear`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3162)
- [`document\pdf\pdfioDictCopy`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3175)
- [`document\pdf\pdfioDictCreate`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3188)
- [`document\pdf\pdfioDictGetArray`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3200)
- [`document\pdf\pdfioDictGetBinary`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3213)
- [`document\pdf\pdfioDictGetBoolean`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3227)
- [`document\pdf\pdfioDictGetDate`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3240)
- [`document\pdf\pdfioDictGetDict`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3253)
- [`document\pdf\pdfioDictGetKey`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3266)
- [`document\pdf\pdfioDictGetName`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3279)
- [`document\pdf\pdfioDictGetNumPairs`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3292)
- [`document\pdf\pdfioDictGetNumber`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3304)
- [`document\pdf\pdfioDictGetObj`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3317)
- [`document\pdf\pdfioDictGetType`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3357)
- [`document\pdf\pdfioDictIterateKeys`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3370)
- [`document\pdf\pdfioDictSetArray`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3384)
- [`document\pdf\pdfioDictSetBinary`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3398)
- [`document\pdf\pdfioDictSetBoolean`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3413)
- [`document\pdf\pdfioDictSetDate`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3427)
- [`document\pdf\pdfioDictSetDict`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3441)
- [`document\pdf\pdfioDictSetName`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3455)
- [`document\pdf\pdfioDictSetNull`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3469)
- [`document\pdf\pdfioDictSetNumber`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3482)
- [`document\pdf\pdfioDictSetObj`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3496)

### Content streams

| Arguments | Meaning and use |
| --- | --- |
| `st` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `buffer`, `bytes`, `bufsize`, `s`, `format`, `varargs` | Read/write bytes and length, or an output string/format. The stream retains its position between successive calls. |

- [`document\pdf\pdfioStreamClose`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4450)
- [`document\pdf\pdfioStreamConsume`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4462)
- [`document\pdf\pdfioStreamGetToken`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4475)
- [`document\pdf\pdfioStreamPeek`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4489)
- [`document\pdf\pdfioStreamPrintf`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4503)
- [`document\pdf\pdfioStreamPuts`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4530)
- [`document\pdf\pdfioStreamRead`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4543)
- [`document\pdf\pdfioStreamWrite`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4557)

### Geometry and content state

| Arguments | Meaning and use |
| --- | --- |
| `st`, `pdf`, `page`, `dict` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `width`, `x`, `y`, `x1`, `y1`, `x2`, `y2`, `tx` | Coordinates and dimensions in PDF page space. Display_width/display_height specifies image placement size separately from its pixel dimensions. |
| `colour`, `fill_colour`, `border_width`, `xradius`, `yradius`, `m`, `sx`, `sy` | Stroke/fill colors, width and path geometry. A matrix/scales transforms coordinates, and even_odd selects the fill rule. |

- [`document\pdf\pdf_add_cubic_bezier`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L324) — Add a cubic bezier curve to the document
- [`document\pdf\pdf_add_ellipse`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L365) — Add an ellipse to the document
- [`document\pdf\pdf_add_polygon`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L478) — Add an outline polygon to the document
- [`document\pdf\pdf_add_quadratic_bezier`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L496) — Add a quadratic bezier curve to the document
- [`document\pdf\pdfioContentBeginMarked`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2349)
- [`document\pdf\pdfioContentEndMarked`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2393)
- [`document\pdf\pdfioContentMatrixConcat`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2431)
- [`document\pdf\pdfioContentMatrixScale`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2457)
- [`document\pdf\pdfioContentMatrixTranslate`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2471)
- [`document\pdf\pdfioContentRestore`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2603)
- [`document\pdf\pdfioContentSave`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2615)
- [`document\pdf\pdfioContentSetFlatness`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2727)
- [`document\pdf\pdfioContentSetMiterLimit`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2779)

### Fonts and supporting data

| Arguments | Meaning and use |
| --- | --- |
| `font` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `err_cb`, `err_data`, `filename`, `data`, `data_size` | A file/byte contents and I/O, error/password callbacks. User state accompanies each callback. |
| `font`, `s`, `size` | Font, text, size and layout settings. Wrap_width bounds line wrapping, align selects alignment, and text_width receives measured width. |

- [`document\pdf\ttfCreate`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4598)
- [`document\pdf\ttfCreateData`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4613)
- [`document\pdf\ttfDelete`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4629)
- [`document\pdf\ttfGetAscent`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4641)
- [`document\pdf\ttfGetBounds`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4653)
- [`document\pdf\ttfGetCMap`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4666)
- [`document\pdf\ttfGetCopyright`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4691)
- [`document\pdf\ttfGetDescent`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4703)
- [`document\pdf\ttfGetExtents`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4715)
- [`document\pdf\ttfGetFamily`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4730)
- [`document\pdf\ttfGetItalicAngle`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4742)
- [`document\pdf\ttfGetPostScriptName`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4790)
- [`document\pdf\ttfGetStretch`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4802)
- [`document\pdf\ttfGetStyle`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4814)
- [`document\pdf\ttfGetVersion`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4826)
- [`document\pdf\ttfGetWeight`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4838)
- [`document\pdf\ttfIsFixedPitch`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4875)

<a id="purpose-pages"></a>
## Pages and sizes

Create a page with dimensions and content, then add it to the document. Page number, width and height describe the page; PDF-array size counts elements in a separate object.

| Arguments | Meaning and use |
| --- | --- |
| `pdf`, `page`, `font`, `dict`, `a`, `st` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `width`, `height` | Coordinates and dimensions in PDF page space. Display_width/display_height specifies image placement size separately from its pixel dimensions. |
| `n`, `srcpage`, `dict`, `degrees`, `decode`, `ch` | Page number/source page, parameter dictionary and rotation angle. Decode selects decoding of an opened page stream; ch is used for character width. |

- [`document\pdf\pdf_append_page`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L595) — Add a new page to the given pdf
- [`document\pdf\pdf_height`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L674) — Retrieves a PDF document height
- [`document\pdf\pdf_page_set_size`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L686) — Adjust the width/height of a specific page
- [`document\pdf\pdf_width`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L740) — Retrieves a PDF document width
- [`document\pdf\pdfioArrayGetSize`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2298)
- [`document\pdf\pdfioContentMatrixRotate`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2444)
- [`document\pdf\pdfioFileCreatePage`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3774)
- [`document\pdf\pdfioFileGetNumPages`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3951)
- [`document\pdf\pdfioFileGetPage`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3976)
- [`document\pdf\pdfioPageCopy`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4369)
- [`document\pdf\pdfioPageGetNumStreams`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4424)
- [`document\pdf\pdfioPageOpenStream`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4436)
- [`document\pdf\ttfGetCapHeight`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4679)
- [`document\pdf\ttfGetWidth`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4850)
- [`document\pdf\ttfGetXHeight`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4863)

<a id="example-capi_69504dbf1022ce9e"></a>
### Example: `document\pdf\pdf_width`

Read the configured width of an unsaved 300-by-200-point document.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_documents_pdfgen\capi_69504dbf1022ce9e(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `pdf` | A live pdf_doc successfully created with width 300.0 and height 200.0 points; no output file is opened. |

Conditions of this example:

- Keep the document alive through the query and release it with pdf_destroy afterward.

The example check expects: `300.0`.

[LMX example](../../docs/core_catalog/bindings/documents_pdfgen.help.lmx#L44) · [LMX test](../../docs/core_catalog/bindings/documents_pdfgen.help.lmx#L61)

<a id="example-capi_98004f45defe6c26"></a>
### Example: `document\pdf\pdfioArrayGetSize`

Count two numeric values in a PDF array.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_pdf_extra_pdfio\capi_98004f45defe6c26(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_a` | A pdfio_array_t created in a live fixture-owned pdfio_file_t, with two successful pdfioArrayAppendNumber operations for 1 and 2. |

Conditions of this example:

- Use an isolated in-memory or disposable output fixture and verify both append operations before admitting the accessor request.
- The array belongs to its PDFio file; keep that file open through the call and release the file through PDFio after the test.

The example check expects: `2`.

[LMX example](../../docs/core_catalog/bindings/pdf_extra_pdfio.help.lmx#L45) · [LMX test](../../docs/core_catalog/bindings/pdf_extra_pdfio.help.lmx#L62)

<a id="purpose-text"></a>
## Text and fonts

Select a font, size and placement settings before writing text. Width measurement supports alignment and wrapping; the selected text interface determines string encoding.

| Arguments | Meaning and use |
| --- | --- |
| `st`, `pdf`, `font`, `dict`, `page`, `a`, `obj` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `tx`, `ty`, `xoff`, `yoff`, `height` | Coordinates and dimensions in PDF page space. Display_width/display_height specifies image placement size separately from its pixel dimensions. |
| `unicode`, `font`, `s`, `size`, `name`, `text`, `spacing`, `font_name` | Font, text, size and layout settings. Wrap_width bounds line wrapping, align selects alignment, and text_width receives measured width. |

- [`document\pdf\pdf_add_text`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L556) — Add a text string to the document
- [`document\pdf\pdf_add_text_wrap`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L574) — Add a text string to the document, making it wrap if it is too long
- [`document\pdf\pdf_get_font_text_width`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L658) — Calculate the width of a given string in the current font
- [`document\pdf\pdf_set_font`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L727) — Sets the font to use for text objects.
- [`document\pdf\pdfioArrayAppendString`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2076)
- [`document\pdf\pdfioArrayGetString`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2310)
- [`document\pdf\pdfioContentSetTextCharacterSpacing`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2877)
- [`document\pdf\pdfioContentSetTextFont`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2890)
- [`document\pdf\pdfioContentSetTextLeading`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2904)
- [`document\pdf\pdfioContentSetTextMatrix`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2917)
- [`document\pdf\pdfioContentSetTextRenderingMode`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2930)
- [`document\pdf\pdfioContentSetTextRise`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2943)
- [`document\pdf\pdfioContentSetTextWordSpacing`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2956)
- [`document\pdf\pdfioContentSetTextXScaling`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2969)
- [`document\pdf\pdfioContentTextBegin`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2994)
- [`document\pdf\pdfioContentTextEnd`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3006)
- [`document\pdf\pdfioContentTextMeasure`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3018)
- [`document\pdf\pdfioContentTextMoveLine`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3032)
- [`document\pdf\pdfioContentTextMoveTo`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3046)
- [`document\pdf\pdfioContentTextNewLine`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3060)
- [`document\pdf\pdfioContentTextNewLineShow`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3072)
- [`document\pdf\pdfioContentTextNewLineShowf`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3088)
- [`document\pdf\pdfioContentTextNextLine`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3105)
- [`document\pdf\pdfioContentTextShow`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3117)
- [`document\pdf\pdfioContentTextShowJustified`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3131)
- [`document\pdf\pdfioContentTextShowf`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3147)
- [`document\pdf\pdfioDictGetString`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3344)
- [`document\pdf\pdfioDictSetString`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3524)
- [`document\pdf\pdfioDictSetStringf`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3538)
- [`document\pdf\pdfioFileCreateFontObjFromBase`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3613)
- [`document\pdf\pdfioFileCreateFontObjFromData`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3626)
- [`document\pdf\pdfioFileCreateFontObjFromFile`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3641)
- [`document\pdf\pdfioFileCreateStringObj`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3787)
- [`document\pdf\pdfioPageDictAddFont`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4396)
- [`document\pdf\pdfioStreamPutChar`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4517)
- [`document\pdf\pdfioStringCreate`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4571)
- [`document\pdf\pdfioStringCreatef`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4584)
- [`document\pdf\ttfGetMaxChar`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4754)
- [`document\pdf\ttfGetMinChar`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4766)
- [`document\pdf\ttfGetNumFonts`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4778)

<a id="purpose-drawing"></a>
## Graphics and colors

Build a path from lines and curves, then stroke or fill it. Color, line width, coordinate transforms and clipping define drawing state.

| Arguments | Meaning and use |
| --- | --- |
| `st`, `pdf`, `page`, `dict` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `y`, `x`, `width`, `height`, `x1`, `y1`, `x2`, `y2` | Coordinates and dimensions in PDF page space. Display_width/display_height specifies image placement size separately from its pixel dimensions. |
| `colour`, `border_width`, `even_odd`, `fill_colour`, `m`, `stroke_colour`, `stroke_width`, `radius` | Stroke/fill colors, width and path geometry. A matrix/scales transforms coordinates, and even_odd selects the fill rule. |
| `g`, `r`, `b`, `num_colors`, `name`, `c`, `m`, `k` | RGB/CMYK components, color-space settings or an array of drawing commands with its operation count. |

- [`document\pdf\pdf_add_barcode`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L270) — Add a barcode to the document
- [`document\pdf\pdf_add_circle`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L305) — Add a circle to the document
- [`document\pdf\pdf_add_custom_path`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L347) — Add a custom path to the document
- [`document\pdf\pdf_add_filled_polygon`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L385) — Add a filled polygon to the document
- [`document\pdf\pdf_add_filled_rectangle`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L403) — Add a filled rectangle to the document
- [`document\pdf\pdf_add_line`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L459) — Add a line to the document
- [`document\pdf\pdf_add_rectangle`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L517) — Add an outline rectangle to the document
- [`document\pdf\pdf_add_rgb24`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L536) — Add a raw 24 bit per pixel RGB buffer as an image to the document
- [`document\pdf\pdfioArrayCreateColorFromICCObj`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2114)
- [`document\pdf\pdfioArrayCreateColorFromMatrix`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2127)
- [`document\pdf\pdfioArrayCreateColorFromPalette`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2143)
- [`document\pdf\pdfioArrayCreateColorFromPrimaries`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2157)
- [`document\pdf\pdfioArrayCreateColorFromStandard`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2179)
- [`document\pdf\pdfioContentClip`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2363)
- [`document\pdf\pdfioContentFill`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2405)
- [`document\pdf\pdfioContentFillAndStroke`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2418)
- [`document\pdf\pdfioContentPathClose`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2485)
- [`document\pdf\pdfioContentPathCurve`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2497)
- [`document\pdf\pdfioContentPathCurve13`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2515)
- [`document\pdf\pdfioContentPathCurve23`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2531)
- [`document\pdf\pdfioContentPathEnd`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2547)
- [`document\pdf\pdfioContentPathLineTo`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2559)
- [`document\pdf\pdfioContentPathMoveTo`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2573)
- [`document\pdf\pdfioContentPathRect`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2587)
- [`document\pdf\pdfioContentSetDashPattern`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2627)
- [`document\pdf\pdfioContentSetFillColorDeviceCMYK`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2642)
- [`document\pdf\pdfioContentSetFillColorDeviceGray`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2658)
- [`document\pdf\pdfioContentSetFillColorDeviceRGB`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2671)
- [`document\pdf\pdfioContentSetFillColorGray`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2686)
- [`document\pdf\pdfioContentSetFillColorRGB`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2699)
- [`document\pdf\pdfioContentSetFillColorSpace`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2714)
- [`document\pdf\pdfioContentSetLineCap`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2740)
- [`document\pdf\pdfioContentSetLineJoin`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2753)
- [`document\pdf\pdfioContentSetLineWidth`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2766)
- [`document\pdf\pdfioContentSetStrokeColorDeviceCMYK`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2792)
- [`document\pdf\pdfioContentSetStrokeColorDeviceGray`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2808)
- [`document\pdf\pdfioContentSetStrokeColorDeviceRGB`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2821)
- [`document\pdf\pdfioContentSetStrokeColorGray`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2836)
- [`document\pdf\pdfioContentSetStrokeColorRGB`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2849)
- [`document\pdf\pdfioContentSetStrokeColorSpace`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2864)
- [`document\pdf\pdfioContentStroke`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2982)
- [`document\pdf\pdfioDictGetRect`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3330)
- [`document\pdf\pdfioDictSetRect`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3510)
- [`document\pdf\pdfioPageDictAddColorSpace`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4382)

<a id="purpose-images"></a>
## Images

Create an image from a file or pixel array, attach it to page resources and place it in page coordinates. Image dimensions and displayed page dimensions are separate.

| Arguments | Meaning and use |
| --- | --- |
| `pdf`, `obj`, `page`, `dict`, `st` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `x`, `y`, `display_width`, `display_height`, `width`, `height` | Coordinates and dimensions in PDF page space. Display_width/display_height specifies image placement size separately from its pixel dimensions. |
| `data`, `interpolate`, `len`, `color_data`, `w`, `h`, `width`, `height` | Source pixels with dimensions/channel count or an image file. Alpha describes transparency; interpolate selects interpolation when scaling. |

- [`document\pdf\pdf_add_image_data`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L422) — Add image data as an image to the document.
- [`document\pdf\pdf_add_image_file`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L441) — Add an image file as an image to the document.
- [`document\pdf\pdfioContentDrawImage`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L2376)
- [`document\pdf\pdfioFileCreateImageObjFromData`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3684)
- [`document\pdf\pdfioFileCreateImageObjFromFile`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L3703)
- [`document\pdf\pdfioImageGetBytesPerLine`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4186)
- [`document\pdf\pdfioImageGetHeight`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4198)
- [`document\pdf\pdfioImageGetWidth`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4210)
- [`document\pdf\pdfioPageDictAddImage`](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3#L4410)

<a id="purpose-links"></a>
## Links, annotations and navigation

A bookmark connects a label to a document location and can belong to a bookmark hierarchy. It defines navigation independently of page graphics.

| Arguments | Meaning and use |
| --- | --- |
| `pdf`, `page` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `parent`, `name`, `page` | Parent bookmark, caption and target page. Parent determines the new entry’s place in the navigation tree. |

- [`document\pdf\pdf_add_bookmark`](../../docs/core_catalog/bindings/documents_pdfgen.lm3#L290) — Add a bookmark to the document

[All operator groups](../operators.en.md)
