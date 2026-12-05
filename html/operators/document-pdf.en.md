# PDF documents

PDF documents — the PDFGen and PDFio libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\pdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| PDFGen | [Help](../../docs/core_catalog/bindings/documents_pdfgen.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L109803) | Create PDF documents, pages, text and vector graphics. |
| PDFio | [Help](../../docs/core_catalog/bindings/pdf_extra_pdfio.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L110520) | PDF reading and writing with file-owned dictionaries, arrays, objects and streams. |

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

- [`document\pdf\pdf_clear_err`](../../docs/core_catalog/bindings/document.lm2#L114719) — Acknowledge an outstanding pdf error
- [`document\pdf\pdf_create`](../../docs/core_catalog/bindings/document.lm2#L114720) — Create a new PDF object, with the given page width/height
- [`document\pdf\pdf_destroy`](../../docs/core_catalog/bindings/document.lm2#L114721) — Destroy the pdf object, and all of its associated memory
- [`document\pdf\pdf_get_err`](../../docs/core_catalog/bindings/document.lm2#L114722) — Retrieve the error message if any operation fails
- [`document\pdf\pdf_save`](../../docs/core_catalog/bindings/document.lm2#L114726) — Save the given pdf document to the supplied filename.
- [`document\pdf\pdf_save_file`](../../docs/core_catalog/bindings/document.lm2#L114727) — Save the given pdf document to the given FILE output
- [`document\pdf\pdfioFileAddOutputIntent`](../../docs/core_catalog/bindings/document.lm2#L114846)
- [`document\pdf\pdfioFileClose`](../../docs/core_catalog/bindings/document.lm2#L114847)
- [`document\pdf\pdfioFileCreate`](../../docs/core_catalog/bindings/document.lm2#L114848)
- [`document\pdf\pdfioFileCreateArrayObj`](../../docs/core_catalog/bindings/document.lm2#L114849)
- [`document\pdf\pdfioFileCreateICCObjFromData`](../../docs/core_catalog/bindings/document.lm2#L114853)
- [`document\pdf\pdfioFileCreateICCObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L114854)
- [`document\pdf\pdfioFileCreateNameObj`](../../docs/core_catalog/bindings/document.lm2#L114857)
- [`document\pdf\pdfioFileCreateNumberObj`](../../docs/core_catalog/bindings/document.lm2#L114858)
- [`document\pdf\pdfioFileCreateObj`](../../docs/core_catalog/bindings/document.lm2#L114859)
- [`document\pdf\pdfioFileCreateOutput`](../../docs/core_catalog/bindings/document.lm2#L114860)
- [`document\pdf\pdfioFileCreateTemporary`](../../docs/core_catalog/bindings/document.lm2#L114863)
- [`document\pdf\pdfioFileFindObj`](../../docs/core_catalog/bindings/document.lm2#L114864)
- [`document\pdf\pdfioFileGetAuthor`](../../docs/core_catalog/bindings/document.lm2#L114865)
- [`document\pdf\pdfioFileGetCatalog`](../../docs/core_catalog/bindings/document.lm2#L114866)
- [`document\pdf\pdfioFileGetCreationDate`](../../docs/core_catalog/bindings/document.lm2#L114867)
- [`document\pdf\pdfioFileGetCreator`](../../docs/core_catalog/bindings/document.lm2#L114868)
- [`document\pdf\pdfioFileGetID`](../../docs/core_catalog/bindings/document.lm2#L114869)
- [`document\pdf\pdfioFileGetKeywords`](../../docs/core_catalog/bindings/document.lm2#L114870)
- [`document\pdf\pdfioFileGetLanguage`](../../docs/core_catalog/bindings/document.lm2#L114871)
- [`document\pdf\pdfioFileGetModificationDate`](../../docs/core_catalog/bindings/document.lm2#L114872)
- [`document\pdf\pdfioFileGetName`](../../docs/core_catalog/bindings/document.lm2#L114873)
- [`document\pdf\pdfioFileGetNumObjs`](../../docs/core_catalog/bindings/document.lm2#L114874)
- [`document\pdf\pdfioFileGetObj`](../../docs/core_catalog/bindings/document.lm2#L114876)
- [`document\pdf\pdfioFileGetPermissions`](../../docs/core_catalog/bindings/document.lm2#L114878)
- [`document\pdf\pdfioFileGetProducer`](../../docs/core_catalog/bindings/document.lm2#L114879)
- [`document\pdf\pdfioFileGetSubject`](../../docs/core_catalog/bindings/document.lm2#L114880)
- [`document\pdf\pdfioFileGetTitle`](../../docs/core_catalog/bindings/document.lm2#L114881)
- [`document\pdf\pdfioFileGetVersion`](../../docs/core_catalog/bindings/document.lm2#L114882)
- [`document\pdf\pdfioFileOpen`](../../docs/core_catalog/bindings/document.lm2#L114883)
- [`document\pdf\pdfioFileSetAuthor`](../../docs/core_catalog/bindings/document.lm2#L114884)
- [`document\pdf\pdfioFileSetCreationDate`](../../docs/core_catalog/bindings/document.lm2#L114885)
- [`document\pdf\pdfioFileSetCreator`](../../docs/core_catalog/bindings/document.lm2#L114886)
- [`document\pdf\pdfioFileSetKeywords`](../../docs/core_catalog/bindings/document.lm2#L114887)
- [`document\pdf\pdfioFileSetLanguage`](../../docs/core_catalog/bindings/document.lm2#L114888)
- [`document\pdf\pdfioFileSetModificationDate`](../../docs/core_catalog/bindings/document.lm2#L114889)
- [`document\pdf\pdfioFileSetPermissions`](../../docs/core_catalog/bindings/document.lm2#L114890)
- [`document\pdf\pdfioFileSetSubject`](../../docs/core_catalog/bindings/document.lm2#L114891)
- [`document\pdf\pdfioFileSetTitle`](../../docs/core_catalog/bindings/document.lm2#L114892)
- [`document\pdf\pdfioObjClose`](../../docs/core_catalog/bindings/document.lm2#L114896)
- [`document\pdf\pdfioObjCopy`](../../docs/core_catalog/bindings/document.lm2#L114897)
- [`document\pdf\pdfioObjCreateStream`](../../docs/core_catalog/bindings/document.lm2#L114898)
- [`document\pdf\pdfioObjGetArray`](../../docs/core_catalog/bindings/document.lm2#L114899)
- [`document\pdf\pdfioObjGetDict`](../../docs/core_catalog/bindings/document.lm2#L114900)
- [`document\pdf\pdfioObjGetGeneration`](../../docs/core_catalog/bindings/document.lm2#L114901)
- [`document\pdf\pdfioObjGetLength`](../../docs/core_catalog/bindings/document.lm2#L114902)
- [`document\pdf\pdfioObjGetName`](../../docs/core_catalog/bindings/document.lm2#L114903)
- [`document\pdf\pdfioObjGetNumber`](../../docs/core_catalog/bindings/document.lm2#L114904)
- [`document\pdf\pdfioObjGetSubtype`](../../docs/core_catalog/bindings/document.lm2#L114905)
- [`document\pdf\pdfioObjGetType`](../../docs/core_catalog/bindings/document.lm2#L114906)
- [`document\pdf\pdfioObjOpenStream`](../../docs/core_catalog/bindings/document.lm2#L114907)

### PDF dictionaries and arrays

| Arguments | Meaning and use |
| --- | --- |
| `dict`, `a`, `pdf` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `key`, `value`, `n`, `valuelen`, `length`, `cb`, `cb_data` | A dictionary key or array index, assigned value and its length. During dictionary iteration, a callback receives keys along with cb_data. |

- [`document\pdf\pdfioArrayAppendArray`](../../docs/core_catalog/bindings/document.lm2#L114730)
- [`document\pdf\pdfioArrayAppendBinary`](../../docs/core_catalog/bindings/document.lm2#L114731)
- [`document\pdf\pdfioArrayAppendBoolean`](../../docs/core_catalog/bindings/document.lm2#L114732)
- [`document\pdf\pdfioArrayAppendDate`](../../docs/core_catalog/bindings/document.lm2#L114733)
- [`document\pdf\pdfioArrayAppendDict`](../../docs/core_catalog/bindings/document.lm2#L114734)
- [`document\pdf\pdfioArrayAppendName`](../../docs/core_catalog/bindings/document.lm2#L114735)
- [`document\pdf\pdfioArrayAppendNumber`](../../docs/core_catalog/bindings/document.lm2#L114736)
- [`document\pdf\pdfioArrayAppendObj`](../../docs/core_catalog/bindings/document.lm2#L114737)
- [`document\pdf\pdfioArrayCopy`](../../docs/core_catalog/bindings/document.lm2#L114739)
- [`document\pdf\pdfioArrayCreate`](../../docs/core_catalog/bindings/document.lm2#L114740)
- [`document\pdf\pdfioArrayGetArray`](../../docs/core_catalog/bindings/document.lm2#L114746)
- [`document\pdf\pdfioArrayGetBinary`](../../docs/core_catalog/bindings/document.lm2#L114747)
- [`document\pdf\pdfioArrayGetBoolean`](../../docs/core_catalog/bindings/document.lm2#L114748)
- [`document\pdf\pdfioArrayGetDate`](../../docs/core_catalog/bindings/document.lm2#L114749)
- [`document\pdf\pdfioArrayGetDict`](../../docs/core_catalog/bindings/document.lm2#L114750)
- [`document\pdf\pdfioArrayGetName`](../../docs/core_catalog/bindings/document.lm2#L114751)
- [`document\pdf\pdfioArrayGetNumber`](../../docs/core_catalog/bindings/document.lm2#L114752)
- [`document\pdf\pdfioArrayGetObj`](../../docs/core_catalog/bindings/document.lm2#L114753)
- [`document\pdf\pdfioArrayGetType`](../../docs/core_catalog/bindings/document.lm2#L114756)
- [`document\pdf\pdfioArrayRemove`](../../docs/core_catalog/bindings/document.lm2#L114757)
- [`document\pdf\pdfioDictClear`](../../docs/core_catalog/bindings/document.lm2#L114817)
- [`document\pdf\pdfioDictCopy`](../../docs/core_catalog/bindings/document.lm2#L114818)
- [`document\pdf\pdfioDictCreate`](../../docs/core_catalog/bindings/document.lm2#L114819)
- [`document\pdf\pdfioDictGetArray`](../../docs/core_catalog/bindings/document.lm2#L114820)
- [`document\pdf\pdfioDictGetBinary`](../../docs/core_catalog/bindings/document.lm2#L114821)
- [`document\pdf\pdfioDictGetBoolean`](../../docs/core_catalog/bindings/document.lm2#L114822)
- [`document\pdf\pdfioDictGetDate`](../../docs/core_catalog/bindings/document.lm2#L114823)
- [`document\pdf\pdfioDictGetDict`](../../docs/core_catalog/bindings/document.lm2#L114824)
- [`document\pdf\pdfioDictGetKey`](../../docs/core_catalog/bindings/document.lm2#L114825)
- [`document\pdf\pdfioDictGetName`](../../docs/core_catalog/bindings/document.lm2#L114826)
- [`document\pdf\pdfioDictGetNumPairs`](../../docs/core_catalog/bindings/document.lm2#L114827)
- [`document\pdf\pdfioDictGetNumber`](../../docs/core_catalog/bindings/document.lm2#L114828)
- [`document\pdf\pdfioDictGetObj`](../../docs/core_catalog/bindings/document.lm2#L114829)
- [`document\pdf\pdfioDictGetType`](../../docs/core_catalog/bindings/document.lm2#L114832)
- [`document\pdf\pdfioDictIterateKeys`](../../docs/core_catalog/bindings/document.lm2#L114833)
- [`document\pdf\pdfioDictSetArray`](../../docs/core_catalog/bindings/document.lm2#L114834)
- [`document\pdf\pdfioDictSetBinary`](../../docs/core_catalog/bindings/document.lm2#L114835)
- [`document\pdf\pdfioDictSetBoolean`](../../docs/core_catalog/bindings/document.lm2#L114836)
- [`document\pdf\pdfioDictSetDate`](../../docs/core_catalog/bindings/document.lm2#L114837)
- [`document\pdf\pdfioDictSetDict`](../../docs/core_catalog/bindings/document.lm2#L114838)
- [`document\pdf\pdfioDictSetName`](../../docs/core_catalog/bindings/document.lm2#L114839)
- [`document\pdf\pdfioDictSetNull`](../../docs/core_catalog/bindings/document.lm2#L114840)
- [`document\pdf\pdfioDictSetNumber`](../../docs/core_catalog/bindings/document.lm2#L114841)
- [`document\pdf\pdfioDictSetObj`](../../docs/core_catalog/bindings/document.lm2#L114842)

### Content streams

| Arguments | Meaning and use |
| --- | --- |
| `st` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `buffer`, `bytes`, `bufsize`, `s`, `format`, `varargs` | Read/write bytes and length, or an output string/format. The stream retains its position between successive calls. |

- [`document\pdf\pdfioStreamClose`](../../docs/core_catalog/bindings/document.lm2#L114914)
- [`document\pdf\pdfioStreamConsume`](../../docs/core_catalog/bindings/document.lm2#L114915)
- [`document\pdf\pdfioStreamGetToken`](../../docs/core_catalog/bindings/document.lm2#L114916)
- [`document\pdf\pdfioStreamPeek`](../../docs/core_catalog/bindings/document.lm2#L114917)
- [`document\pdf\pdfioStreamPrintf`](../../docs/core_catalog/bindings/document.lm2#L114918)
- [`document\pdf\pdfioStreamPuts`](../../docs/core_catalog/bindings/document.lm2#L114920)
- [`document\pdf\pdfioStreamRead`](../../docs/core_catalog/bindings/document.lm2#L114921)
- [`document\pdf\pdfioStreamWrite`](../../docs/core_catalog/bindings/document.lm2#L114922)

### Geometry and content state

| Arguments | Meaning and use |
| --- | --- |
| `st`, `pdf`, `page`, `dict` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `width`, `x`, `y`, `x1`, `y1`, `x2`, `y2`, `tx` | Coordinates and dimensions in PDF page space. Display_width/display_height specifies image placement size separately from its pixel dimensions. |
| `colour`, `fill_colour`, `border_width`, `xradius`, `yradius`, `m`, `sx`, `sy` | Stroke/fill colors, width and path geometry. A matrix/scales transforms coordinates, and even_odd selects the fill rule. |

- [`document\pdf\pdf_add_cubic_bezier`](../../docs/core_catalog/bindings/document.lm2#L114704) — Add a cubic bezier curve to the document
- [`document\pdf\pdf_add_ellipse`](../../docs/core_catalog/bindings/document.lm2#L114706) — Add an ellipse to the document
- [`document\pdf\pdf_add_polygon`](../../docs/core_catalog/bindings/document.lm2#L114712) — Add an outline polygon to the document
- [`document\pdf\pdf_add_quadratic_bezier`](../../docs/core_catalog/bindings/document.lm2#L114713) — Add a quadratic bezier curve to the document
- [`document\pdf\pdfioContentBeginMarked`](../../docs/core_catalog/bindings/document.lm2#L114758)
- [`document\pdf\pdfioContentEndMarked`](../../docs/core_catalog/bindings/document.lm2#L114761)
- [`document\pdf\pdfioContentMatrixConcat`](../../docs/core_catalog/bindings/document.lm2#L114764)
- [`document\pdf\pdfioContentMatrixScale`](../../docs/core_catalog/bindings/document.lm2#L114766)
- [`document\pdf\pdfioContentMatrixTranslate`](../../docs/core_catalog/bindings/document.lm2#L114767)
- [`document\pdf\pdfioContentRestore`](../../docs/core_catalog/bindings/document.lm2#L114776)
- [`document\pdf\pdfioContentSave`](../../docs/core_catalog/bindings/document.lm2#L114777)
- [`document\pdf\pdfioContentSetFlatness`](../../docs/core_catalog/bindings/document.lm2#L114785)
- [`document\pdf\pdfioContentSetMiterLimit`](../../docs/core_catalog/bindings/document.lm2#L114789)

### Fonts and supporting data

| Arguments | Meaning and use |
| --- | --- |
| `font` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `err_cb`, `err_data`, `filename`, `data`, `data_size` | A file/byte contents and I/O, error/password callbacks. User state accompanies each callback. |
| `font`, `s`, `size` | Font, text, size and layout settings. Wrap_width bounds line wrapping, align selects alignment, and text_width receives measured width. |

- [`document\pdf\ttfCreate`](../../docs/core_catalog/bindings/document.lm2#L114925)
- [`document\pdf\ttfCreateData`](../../docs/core_catalog/bindings/document.lm2#L114926)
- [`document\pdf\ttfDelete`](../../docs/core_catalog/bindings/document.lm2#L114927)
- [`document\pdf\ttfGetAscent`](../../docs/core_catalog/bindings/document.lm2#L114928)
- [`document\pdf\ttfGetBounds`](../../docs/core_catalog/bindings/document.lm2#L114929)
- [`document\pdf\ttfGetCMap`](../../docs/core_catalog/bindings/document.lm2#L114930)
- [`document\pdf\ttfGetCopyright`](../../docs/core_catalog/bindings/document.lm2#L114932)
- [`document\pdf\ttfGetDescent`](../../docs/core_catalog/bindings/document.lm2#L114933)
- [`document\pdf\ttfGetExtents`](../../docs/core_catalog/bindings/document.lm2#L114934)
- [`document\pdf\ttfGetFamily`](../../docs/core_catalog/bindings/document.lm2#L114935)
- [`document\pdf\ttfGetItalicAngle`](../../docs/core_catalog/bindings/document.lm2#L114936)
- [`document\pdf\ttfGetPostScriptName`](../../docs/core_catalog/bindings/document.lm2#L114940)
- [`document\pdf\ttfGetStretch`](../../docs/core_catalog/bindings/document.lm2#L114941)
- [`document\pdf\ttfGetStyle`](../../docs/core_catalog/bindings/document.lm2#L114942)
- [`document\pdf\ttfGetVersion`](../../docs/core_catalog/bindings/document.lm2#L114943)
- [`document\pdf\ttfGetWeight`](../../docs/core_catalog/bindings/document.lm2#L114944)
- [`document\pdf\ttfIsFixedPitch`](../../docs/core_catalog/bindings/document.lm2#L114947)

<a id="purpose-pages"></a>
## Pages and sizes

Create a page with dimensions and content, then add it to the document. Page number, width and height describe the page; PDF-array size counts elements in a separate object.

| Arguments | Meaning and use |
| --- | --- |
| `pdf`, `page`, `font`, `dict`, `a`, `st` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `width`, `height` | Coordinates and dimensions in PDF page space. Display_width/display_height specifies image placement size separately from its pixel dimensions. |
| `n`, `srcpage`, `dict`, `degrees`, `decode`, `ch` | Page number/source page, parameter dictionary and rotation angle. Decode selects decoding of an opened page stream; ch is used for character width. |

- [`document\pdf\pdf_append_page`](../../docs/core_catalog/bindings/document.lm2#L114718) — Add a new page to the given pdf
- [`document\pdf\pdf_height`](../../docs/core_catalog/bindings/document.lm2#L114724) — Retrieves a PDF document height
- [`document\pdf\pdf_page_set_size`](../../docs/core_catalog/bindings/document.lm2#L114725) — Adjust the width/height of a specific page
- [`document\pdf\pdf_width`](../../docs/core_catalog/bindings/document.lm2#L114729) — Retrieves a PDF document width
- [`document\pdf\pdfioArrayGetSize`](../../docs/core_catalog/bindings/document.lm2#L114754)
- [`document\pdf\pdfioContentMatrixRotate`](../../docs/core_catalog/bindings/document.lm2#L114765)
- [`document\pdf\pdfioFileCreatePage`](../../docs/core_catalog/bindings/document.lm2#L114861)
- [`document\pdf\pdfioFileGetNumPages`](../../docs/core_catalog/bindings/document.lm2#L114875)
- [`document\pdf\pdfioFileGetPage`](../../docs/core_catalog/bindings/document.lm2#L114877)
- [`document\pdf\pdfioPageCopy`](../../docs/core_catalog/bindings/document.lm2#L114908)
- [`document\pdf\pdfioPageGetNumStreams`](../../docs/core_catalog/bindings/document.lm2#L114912)
- [`document\pdf\pdfioPageOpenStream`](../../docs/core_catalog/bindings/document.lm2#L114913)
- [`document\pdf\ttfGetCapHeight`](../../docs/core_catalog/bindings/document.lm2#L114931)
- [`document\pdf\ttfGetWidth`](../../docs/core_catalog/bindings/document.lm2#L114945)
- [`document\pdf\ttfGetXHeight`](../../docs/core_catalog/bindings/document.lm2#L114946)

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

- [`document\pdf\pdf_add_text`](../../docs/core_catalog/bindings/document.lm2#L114716) — Add a text string to the document
- [`document\pdf\pdf_add_text_wrap`](../../docs/core_catalog/bindings/document.lm2#L114717) — Add a text string to the document, making it wrap if it is too long
- [`document\pdf\pdf_get_font_text_width`](../../docs/core_catalog/bindings/document.lm2#L114723) — Calculate the width of a given string in the current font
- [`document\pdf\pdf_set_font`](../../docs/core_catalog/bindings/document.lm2#L114728) — Sets the font to use for text objects.
- [`document\pdf\pdfioArrayAppendString`](../../docs/core_catalog/bindings/document.lm2#L114738)
- [`document\pdf\pdfioArrayGetString`](../../docs/core_catalog/bindings/document.lm2#L114755)
- [`document\pdf\pdfioContentSetTextCharacterSpacing`](../../docs/core_catalog/bindings/document.lm2#L114796)
- [`document\pdf\pdfioContentSetTextFont`](../../docs/core_catalog/bindings/document.lm2#L114797)
- [`document\pdf\pdfioContentSetTextLeading`](../../docs/core_catalog/bindings/document.lm2#L114798)
- [`document\pdf\pdfioContentSetTextMatrix`](../../docs/core_catalog/bindings/document.lm2#L114799)
- [`document\pdf\pdfioContentSetTextRenderingMode`](../../docs/core_catalog/bindings/document.lm2#L114800)
- [`document\pdf\pdfioContentSetTextRise`](../../docs/core_catalog/bindings/document.lm2#L114801)
- [`document\pdf\pdfioContentSetTextWordSpacing`](../../docs/core_catalog/bindings/document.lm2#L114802)
- [`document\pdf\pdfioContentSetTextXScaling`](../../docs/core_catalog/bindings/document.lm2#L114803)
- [`document\pdf\pdfioContentTextBegin`](../../docs/core_catalog/bindings/document.lm2#L114805)
- [`document\pdf\pdfioContentTextEnd`](../../docs/core_catalog/bindings/document.lm2#L114806)
- [`document\pdf\pdfioContentTextMeasure`](../../docs/core_catalog/bindings/document.lm2#L114807)
- [`document\pdf\pdfioContentTextMoveLine`](../../docs/core_catalog/bindings/document.lm2#L114808)
- [`document\pdf\pdfioContentTextMoveTo`](../../docs/core_catalog/bindings/document.lm2#L114809)
- [`document\pdf\pdfioContentTextNewLine`](../../docs/core_catalog/bindings/document.lm2#L114810)
- [`document\pdf\pdfioContentTextNewLineShow`](../../docs/core_catalog/bindings/document.lm2#L114811)
- [`document\pdf\pdfioContentTextNewLineShowf`](../../docs/core_catalog/bindings/document.lm2#L114812)
- [`document\pdf\pdfioContentTextNextLine`](../../docs/core_catalog/bindings/document.lm2#L114813)
- [`document\pdf\pdfioContentTextShow`](../../docs/core_catalog/bindings/document.lm2#L114814)
- [`document\pdf\pdfioContentTextShowJustified`](../../docs/core_catalog/bindings/document.lm2#L114815)
- [`document\pdf\pdfioContentTextShowf`](../../docs/core_catalog/bindings/document.lm2#L114816)
- [`document\pdf\pdfioDictGetString`](../../docs/core_catalog/bindings/document.lm2#L114831)
- [`document\pdf\pdfioDictSetString`](../../docs/core_catalog/bindings/document.lm2#L114844)
- [`document\pdf\pdfioDictSetStringf`](../../docs/core_catalog/bindings/document.lm2#L114845)
- [`document\pdf\pdfioFileCreateFontObjFromBase`](../../docs/core_catalog/bindings/document.lm2#L114850)
- [`document\pdf\pdfioFileCreateFontObjFromData`](../../docs/core_catalog/bindings/document.lm2#L114851)
- [`document\pdf\pdfioFileCreateFontObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L114852)
- [`document\pdf\pdfioFileCreateStringObj`](../../docs/core_catalog/bindings/document.lm2#L114862)
- [`document\pdf\pdfioPageDictAddFont`](../../docs/core_catalog/bindings/document.lm2#L114910)
- [`document\pdf\pdfioStreamPutChar`](../../docs/core_catalog/bindings/document.lm2#L114919)
- [`document\pdf\pdfioStringCreate`](../../docs/core_catalog/bindings/document.lm2#L114923)
- [`document\pdf\pdfioStringCreatef`](../../docs/core_catalog/bindings/document.lm2#L114924)
- [`document\pdf\ttfGetMaxChar`](../../docs/core_catalog/bindings/document.lm2#L114937)
- [`document\pdf\ttfGetMinChar`](../../docs/core_catalog/bindings/document.lm2#L114938)
- [`document\pdf\ttfGetNumFonts`](../../docs/core_catalog/bindings/document.lm2#L114939)

<a id="purpose-drawing"></a>
## Graphics and colors

Build a path from lines and curves, then stroke or fill it. Color, line width, coordinate transforms and clipping define drawing state.

| Arguments | Meaning and use |
| --- | --- |
| `st`, `pdf`, `page`, `dict` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `y`, `x`, `width`, `height`, `x1`, `y1`, `x2`, `y2` | Coordinates and dimensions in PDF page space. Display_width/display_height specifies image placement size separately from its pixel dimensions. |
| `colour`, `border_width`, `even_odd`, `fill_colour`, `m`, `stroke_colour`, `stroke_width`, `radius` | Stroke/fill colors, width and path geometry. A matrix/scales transforms coordinates, and even_odd selects the fill rule. |
| `g`, `r`, `b`, `num_colors`, `name`, `c`, `m`, `k` | RGB/CMYK components, color-space settings or an array of drawing commands with its operation count. |

- [`document\pdf\pdf_add_barcode`](../../docs/core_catalog/bindings/document.lm2#L114701) — Add a barcode to the document
- [`document\pdf\pdf_add_circle`](../../docs/core_catalog/bindings/document.lm2#L114703) — Add a circle to the document
- [`document\pdf\pdf_add_custom_path`](../../docs/core_catalog/bindings/document.lm2#L114705) — Add a custom path to the document
- [`document\pdf\pdf_add_filled_polygon`](../../docs/core_catalog/bindings/document.lm2#L114707) — Add a filled polygon to the document
- [`document\pdf\pdf_add_filled_rectangle`](../../docs/core_catalog/bindings/document.lm2#L114708) — Add a filled rectangle to the document
- [`document\pdf\pdf_add_line`](../../docs/core_catalog/bindings/document.lm2#L114711) — Add a line to the document
- [`document\pdf\pdf_add_rectangle`](../../docs/core_catalog/bindings/document.lm2#L114714) — Add an outline rectangle to the document
- [`document\pdf\pdf_add_rgb24`](../../docs/core_catalog/bindings/document.lm2#L114715) — Add a raw 24 bit per pixel RGB buffer as an image to the document
- [`document\pdf\pdfioArrayCreateColorFromICCObj`](../../docs/core_catalog/bindings/document.lm2#L114741)
- [`document\pdf\pdfioArrayCreateColorFromMatrix`](../../docs/core_catalog/bindings/document.lm2#L114742)
- [`document\pdf\pdfioArrayCreateColorFromPalette`](../../docs/core_catalog/bindings/document.lm2#L114743)
- [`document\pdf\pdfioArrayCreateColorFromPrimaries`](../../docs/core_catalog/bindings/document.lm2#L114744)
- [`document\pdf\pdfioArrayCreateColorFromStandard`](../../docs/core_catalog/bindings/document.lm2#L114745)
- [`document\pdf\pdfioContentClip`](../../docs/core_catalog/bindings/document.lm2#L114759)
- [`document\pdf\pdfioContentFill`](../../docs/core_catalog/bindings/document.lm2#L114762)
- [`document\pdf\pdfioContentFillAndStroke`](../../docs/core_catalog/bindings/document.lm2#L114763)
- [`document\pdf\pdfioContentPathClose`](../../docs/core_catalog/bindings/document.lm2#L114768)
- [`document\pdf\pdfioContentPathCurve`](../../docs/core_catalog/bindings/document.lm2#L114769)
- [`document\pdf\pdfioContentPathCurve13`](../../docs/core_catalog/bindings/document.lm2#L114770)
- [`document\pdf\pdfioContentPathCurve23`](../../docs/core_catalog/bindings/document.lm2#L114771)
- [`document\pdf\pdfioContentPathEnd`](../../docs/core_catalog/bindings/document.lm2#L114772)
- [`document\pdf\pdfioContentPathLineTo`](../../docs/core_catalog/bindings/document.lm2#L114773)
- [`document\pdf\pdfioContentPathMoveTo`](../../docs/core_catalog/bindings/document.lm2#L114774)
- [`document\pdf\pdfioContentPathRect`](../../docs/core_catalog/bindings/document.lm2#L114775)
- [`document\pdf\pdfioContentSetDashPattern`](../../docs/core_catalog/bindings/document.lm2#L114778)
- [`document\pdf\pdfioContentSetFillColorDeviceCMYK`](../../docs/core_catalog/bindings/document.lm2#L114779)
- [`document\pdf\pdfioContentSetFillColorDeviceGray`](../../docs/core_catalog/bindings/document.lm2#L114780)
- [`document\pdf\pdfioContentSetFillColorDeviceRGB`](../../docs/core_catalog/bindings/document.lm2#L114781)
- [`document\pdf\pdfioContentSetFillColorGray`](../../docs/core_catalog/bindings/document.lm2#L114782)
- [`document\pdf\pdfioContentSetFillColorRGB`](../../docs/core_catalog/bindings/document.lm2#L114783)
- [`document\pdf\pdfioContentSetFillColorSpace`](../../docs/core_catalog/bindings/document.lm2#L114784)
- [`document\pdf\pdfioContentSetLineCap`](../../docs/core_catalog/bindings/document.lm2#L114786)
- [`document\pdf\pdfioContentSetLineJoin`](../../docs/core_catalog/bindings/document.lm2#L114787)
- [`document\pdf\pdfioContentSetLineWidth`](../../docs/core_catalog/bindings/document.lm2#L114788)
- [`document\pdf\pdfioContentSetStrokeColorDeviceCMYK`](../../docs/core_catalog/bindings/document.lm2#L114790)
- [`document\pdf\pdfioContentSetStrokeColorDeviceGray`](../../docs/core_catalog/bindings/document.lm2#L114791)
- [`document\pdf\pdfioContentSetStrokeColorDeviceRGB`](../../docs/core_catalog/bindings/document.lm2#L114792)
- [`document\pdf\pdfioContentSetStrokeColorGray`](../../docs/core_catalog/bindings/document.lm2#L114793)
- [`document\pdf\pdfioContentSetStrokeColorRGB`](../../docs/core_catalog/bindings/document.lm2#L114794)
- [`document\pdf\pdfioContentSetStrokeColorSpace`](../../docs/core_catalog/bindings/document.lm2#L114795)
- [`document\pdf\pdfioContentStroke`](../../docs/core_catalog/bindings/document.lm2#L114804)
- [`document\pdf\pdfioDictGetRect`](../../docs/core_catalog/bindings/document.lm2#L114830)
- [`document\pdf\pdfioDictSetRect`](../../docs/core_catalog/bindings/document.lm2#L114843)
- [`document\pdf\pdfioPageDictAddColorSpace`](../../docs/core_catalog/bindings/document.lm2#L114909)

<a id="purpose-images"></a>
## Images

Create an image from a file or pixel array, attach it to page resources and place it in page coordinates. Image dimensions and displayed page dimensions are separate.

| Arguments | Meaning and use |
| --- | --- |
| `pdf`, `obj`, `page`, `dict`, `st` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `x`, `y`, `display_width`, `display_height`, `width`, `height` | Coordinates and dimensions in PDF page space. Display_width/display_height specifies image placement size separately from its pixel dimensions. |
| `data`, `interpolate`, `len`, `color_data`, `w`, `h`, `width`, `height` | Source pixels with dimensions/channel count or an image file. Alpha describes transparency; interpolate selects interpolation when scaling. |

- [`document\pdf\pdf_add_image_data`](../../docs/core_catalog/bindings/document.lm2#L114709) — Add image data as an image to the document.
- [`document\pdf\pdf_add_image_file`](../../docs/core_catalog/bindings/document.lm2#L114710) — Add an image file as an image to the document.
- [`document\pdf\pdfioContentDrawImage`](../../docs/core_catalog/bindings/document.lm2#L114760)
- [`document\pdf\pdfioFileCreateImageObjFromData`](../../docs/core_catalog/bindings/document.lm2#L114855)
- [`document\pdf\pdfioFileCreateImageObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L114856)
- [`document\pdf\pdfioImageGetBytesPerLine`](../../docs/core_catalog/bindings/document.lm2#L114893)
- [`document\pdf\pdfioImageGetHeight`](../../docs/core_catalog/bindings/document.lm2#L114894)
- [`document\pdf\pdfioImageGetWidth`](../../docs/core_catalog/bindings/document.lm2#L114895)
- [`document\pdf\pdfioPageDictAddImage`](../../docs/core_catalog/bindings/document.lm2#L114911)

<a id="purpose-links"></a>
## Links, annotations and navigation

A bookmark connects a label to a document location and can belong to a bookmark hierarchy. It defines navigation independently of page graphics.

| Arguments | Meaning and use |
| --- | --- |
| `pdf`, `page` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `parent`, `name`, `page` | Parent bookmark, caption and target page. Parent determines the new entry’s place in the navigation tree. |

- [`document\pdf\pdf_add_bookmark`](../../docs/core_catalog/bindings/document.lm2#L114702) — Add a bookmark to the document

[All operator groups](../operators.en.md)
