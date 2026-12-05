# PDF documents

PDF documents — the PDFGen and PDFio libraries.

[All operator groups](../operators.en.md)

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

- `document\pdf\pdf_clear_err` — Acknowledge an outstanding pdf error
- `document\pdf\pdf_create` — Create a new PDF object, with the given page width/height
- `document\pdf\pdf_destroy` — Destroy the pdf object, and all of its associated memory
- `document\pdf\pdf_get_err` — Retrieve the error message if any operation fails
- `document\pdf\pdf_save` — Save the given pdf document to the supplied filename.
- `document\pdf\pdf_save_file` — Save the given pdf document to the given FILE output
- `document\pdf\pdfioFileAddOutputIntent`
- `document\pdf\pdfioFileClose`
- `document\pdf\pdfioFileCreate`
- `document\pdf\pdfioFileCreateArrayObj`
- `document\pdf\pdfioFileCreateICCObjFromData`
- `document\pdf\pdfioFileCreateICCObjFromFile`
- `document\pdf\pdfioFileCreateNameObj`
- `document\pdf\pdfioFileCreateNumberObj`
- `document\pdf\pdfioFileCreateObj`
- `document\pdf\pdfioFileCreateOutput`
- `document\pdf\pdfioFileCreateTemporary`
- `document\pdf\pdfioFileFindObj`
- `document\pdf\pdfioFileGetAuthor`
- `document\pdf\pdfioFileGetCatalog`
- `document\pdf\pdfioFileGetCreationDate`
- `document\pdf\pdfioFileGetCreator`
- `document\pdf\pdfioFileGetID`
- `document\pdf\pdfioFileGetKeywords`
- `document\pdf\pdfioFileGetLanguage`
- `document\pdf\pdfioFileGetModificationDate`
- `document\pdf\pdfioFileGetName`
- `document\pdf\pdfioFileGetNumObjs`
- `document\pdf\pdfioFileGetObj`
- `document\pdf\pdfioFileGetPermissions`
- `document\pdf\pdfioFileGetProducer`
- `document\pdf\pdfioFileGetSubject`
- `document\pdf\pdfioFileGetTitle`
- `document\pdf\pdfioFileGetVersion`
- `document\pdf\pdfioFileOpen`
- `document\pdf\pdfioFileSetAuthor`
- `document\pdf\pdfioFileSetCreationDate`
- `document\pdf\pdfioFileSetCreator`
- `document\pdf\pdfioFileSetKeywords`
- `document\pdf\pdfioFileSetLanguage`
- `document\pdf\pdfioFileSetModificationDate`
- `document\pdf\pdfioFileSetPermissions`
- `document\pdf\pdfioFileSetSubject`
- `document\pdf\pdfioFileSetTitle`
- `document\pdf\pdfioObjClose`
- `document\pdf\pdfioObjCopy`
- `document\pdf\pdfioObjCreateStream`
- `document\pdf\pdfioObjGetArray`
- `document\pdf\pdfioObjGetDict`
- `document\pdf\pdfioObjGetGeneration`
- `document\pdf\pdfioObjGetLength`
- `document\pdf\pdfioObjGetName`
- `document\pdf\pdfioObjGetNumber`
- `document\pdf\pdfioObjGetSubtype`
- `document\pdf\pdfioObjGetType`
- `document\pdf\pdfioObjOpenStream`

### PDF dictionaries and arrays

- `document\pdf\pdfioArrayAppendArray`
- `document\pdf\pdfioArrayAppendBinary`
- `document\pdf\pdfioArrayAppendBoolean`
- `document\pdf\pdfioArrayAppendDate`
- `document\pdf\pdfioArrayAppendDict`
- `document\pdf\pdfioArrayAppendName`
- `document\pdf\pdfioArrayAppendNumber`
- `document\pdf\pdfioArrayAppendObj`
- `document\pdf\pdfioArrayCopy`
- `document\pdf\pdfioArrayCreate`
- `document\pdf\pdfioArrayGetArray`
- `document\pdf\pdfioArrayGetBinary`
- `document\pdf\pdfioArrayGetBoolean`
- `document\pdf\pdfioArrayGetDate`
- `document\pdf\pdfioArrayGetDict`
- `document\pdf\pdfioArrayGetName`
- `document\pdf\pdfioArrayGetNumber`
- `document\pdf\pdfioArrayGetObj`
- `document\pdf\pdfioArrayGetType`
- `document\pdf\pdfioArrayRemove`
- `document\pdf\pdfioDictClear`
- `document\pdf\pdfioDictCopy`
- `document\pdf\pdfioDictCreate`
- `document\pdf\pdfioDictGetArray`
- `document\pdf\pdfioDictGetBinary`
- `document\pdf\pdfioDictGetBoolean`
- `document\pdf\pdfioDictGetDate`
- `document\pdf\pdfioDictGetDict`
- `document\pdf\pdfioDictGetKey`
- `document\pdf\pdfioDictGetName`
- `document\pdf\pdfioDictGetNumPairs`
- `document\pdf\pdfioDictGetNumber`
- `document\pdf\pdfioDictGetObj`
- `document\pdf\pdfioDictGetType`
- `document\pdf\pdfioDictIterateKeys`
- `document\pdf\pdfioDictSetArray`
- `document\pdf\pdfioDictSetBinary`
- `document\pdf\pdfioDictSetBoolean`
- `document\pdf\pdfioDictSetDate`
- `document\pdf\pdfioDictSetDict`
- `document\pdf\pdfioDictSetName`
- `document\pdf\pdfioDictSetNull`
- `document\pdf\pdfioDictSetNumber`
- `document\pdf\pdfioDictSetObj`

### Content streams

- `document\pdf\pdfioStreamClose`
- `document\pdf\pdfioStreamConsume`
- `document\pdf\pdfioStreamGetToken`
- `document\pdf\pdfioStreamPeek`
- `document\pdf\pdfioStreamPrintf`
- `document\pdf\pdfioStreamPuts`
- `document\pdf\pdfioStreamRead`
- `document\pdf\pdfioStreamWrite`

### Geometry and content state

- `document\pdf\pdf_add_cubic_bezier` — Add a cubic bezier curve to the document
- `document\pdf\pdf_add_ellipse` — Add an ellipse to the document
- `document\pdf\pdf_add_polygon` — Add an outline polygon to the document
- `document\pdf\pdf_add_quadratic_bezier` — Add a quadratic bezier curve to the document
- `document\pdf\pdfioContentBeginMarked`
- `document\pdf\pdfioContentEndMarked`
- `document\pdf\pdfioContentMatrixConcat`
- `document\pdf\pdfioContentMatrixScale`
- `document\pdf\pdfioContentMatrixTranslate`
- `document\pdf\pdfioContentRestore`
- `document\pdf\pdfioContentSave`
- `document\pdf\pdfioContentSetFlatness`
- `document\pdf\pdfioContentSetMiterLimit`

### Fonts and supporting data

- `document\pdf\ttfCreate`
- `document\pdf\ttfCreateData`
- `document\pdf\ttfDelete`
- `document\pdf\ttfGetAscent`
- `document\pdf\ttfGetBounds`
- `document\pdf\ttfGetCMap`
- `document\pdf\ttfGetCopyright`
- `document\pdf\ttfGetDescent`
- `document\pdf\ttfGetExtents`
- `document\pdf\ttfGetFamily`
- `document\pdf\ttfGetItalicAngle`
- `document\pdf\ttfGetPostScriptName`
- `document\pdf\ttfGetStretch`
- `document\pdf\ttfGetStyle`
- `document\pdf\ttfGetVersion`
- `document\pdf\ttfGetWeight`
- `document\pdf\ttfIsFixedPitch`

<a id="purpose-pages"></a>
## Pages and sizes

Create a page with dimensions and content, then add it to the document. Page number, width and height describe the page; PDF-array size counts elements in a separate object.

- `document\pdf\pdf_append_page` — Add a new page to the given pdf
- `document\pdf\pdf_height` — Retrieves a PDF document height
- `document\pdf\pdf_page_set_size` — Adjust the width/height of a specific page
- `document\pdf\pdf_width` — Retrieves a PDF document width
- `document\pdf\pdfioArrayGetSize`
- `document\pdf\pdfioContentMatrixRotate`
- `document\pdf\pdfioFileCreatePage`
- `document\pdf\pdfioFileGetNumPages`
- `document\pdf\pdfioFileGetPage`
- `document\pdf\pdfioPageCopy`
- `document\pdf\pdfioPageGetNumStreams`
- `document\pdf\pdfioPageOpenStream`
- `document\pdf\ttfGetCapHeight`
- `document\pdf\ttfGetWidth`
- `document\pdf\ttfGetXHeight`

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

- `document\pdf\pdf_add_text` — Add a text string to the document
- `document\pdf\pdf_add_text_wrap` — Add a text string to the document, making it wrap if it is too long
- `document\pdf\pdf_get_font_text_width` — Calculate the width of a given string in the current font
- `document\pdf\pdf_set_font` — Sets the font to use for text objects.
- `document\pdf\pdfioArrayAppendString`
- `document\pdf\pdfioArrayGetString`
- `document\pdf\pdfioContentSetTextCharacterSpacing`
- `document\pdf\pdfioContentSetTextFont`
- `document\pdf\pdfioContentSetTextLeading`
- `document\pdf\pdfioContentSetTextMatrix`
- `document\pdf\pdfioContentSetTextRenderingMode`
- `document\pdf\pdfioContentSetTextRise`
- `document\pdf\pdfioContentSetTextWordSpacing`
- `document\pdf\pdfioContentSetTextXScaling`
- `document\pdf\pdfioContentTextBegin`
- `document\pdf\pdfioContentTextEnd`
- `document\pdf\pdfioContentTextMeasure`
- `document\pdf\pdfioContentTextMoveLine`
- `document\pdf\pdfioContentTextMoveTo`
- `document\pdf\pdfioContentTextNewLine`
- `document\pdf\pdfioContentTextNewLineShow`
- `document\pdf\pdfioContentTextNewLineShowf`
- `document\pdf\pdfioContentTextNextLine`
- `document\pdf\pdfioContentTextShow`
- `document\pdf\pdfioContentTextShowJustified`
- `document\pdf\pdfioContentTextShowf`
- `document\pdf\pdfioDictGetString`
- `document\pdf\pdfioDictSetString`
- `document\pdf\pdfioDictSetStringf`
- `document\pdf\pdfioFileCreateFontObjFromBase`
- `document\pdf\pdfioFileCreateFontObjFromData`
- `document\pdf\pdfioFileCreateFontObjFromFile`
- `document\pdf\pdfioFileCreateStringObj`
- `document\pdf\pdfioPageDictAddFont`
- `document\pdf\pdfioStreamPutChar`
- `document\pdf\pdfioStringCreate`
- `document\pdf\pdfioStringCreatef`
- `document\pdf\ttfGetMaxChar`
- `document\pdf\ttfGetMinChar`
- `document\pdf\ttfGetNumFonts`

<a id="purpose-drawing"></a>
## Graphics and colors

Build a path from lines and curves, then stroke or fill it. Color, line width, coordinate transforms and clipping define drawing state.

- `document\pdf\pdf_add_barcode` — Add a barcode to the document
- `document\pdf\pdf_add_circle` — Add a circle to the document
- `document\pdf\pdf_add_custom_path` — Add a custom path to the document
- `document\pdf\pdf_add_filled_polygon` — Add a filled polygon to the document
- `document\pdf\pdf_add_filled_rectangle` — Add a filled rectangle to the document
- `document\pdf\pdf_add_line` — Add a line to the document
- `document\pdf\pdf_add_rectangle` — Add an outline rectangle to the document
- `document\pdf\pdf_add_rgb24` — Add a raw 24 bit per pixel RGB buffer as an image to the document
- `document\pdf\pdfioArrayCreateColorFromICCObj`
- `document\pdf\pdfioArrayCreateColorFromMatrix`
- `document\pdf\pdfioArrayCreateColorFromPalette`
- `document\pdf\pdfioArrayCreateColorFromPrimaries`
- `document\pdf\pdfioArrayCreateColorFromStandard`
- `document\pdf\pdfioContentClip`
- `document\pdf\pdfioContentFill`
- `document\pdf\pdfioContentFillAndStroke`
- `document\pdf\pdfioContentPathClose`
- `document\pdf\pdfioContentPathCurve`
- `document\pdf\pdfioContentPathCurve13`
- `document\pdf\pdfioContentPathCurve23`
- `document\pdf\pdfioContentPathEnd`
- `document\pdf\pdfioContentPathLineTo`
- `document\pdf\pdfioContentPathMoveTo`
- `document\pdf\pdfioContentPathRect`
- `document\pdf\pdfioContentSetDashPattern`
- `document\pdf\pdfioContentSetFillColorDeviceCMYK`
- `document\pdf\pdfioContentSetFillColorDeviceGray`
- `document\pdf\pdfioContentSetFillColorDeviceRGB`
- `document\pdf\pdfioContentSetFillColorGray`
- `document\pdf\pdfioContentSetFillColorRGB`
- `document\pdf\pdfioContentSetFillColorSpace`
- `document\pdf\pdfioContentSetLineCap`
- `document\pdf\pdfioContentSetLineJoin`
- `document\pdf\pdfioContentSetLineWidth`
- `document\pdf\pdfioContentSetStrokeColorDeviceCMYK`
- `document\pdf\pdfioContentSetStrokeColorDeviceGray`
- `document\pdf\pdfioContentSetStrokeColorDeviceRGB`
- `document\pdf\pdfioContentSetStrokeColorGray`
- `document\pdf\pdfioContentSetStrokeColorRGB`
- `document\pdf\pdfioContentSetStrokeColorSpace`
- `document\pdf\pdfioContentStroke`
- `document\pdf\pdfioDictGetRect`
- `document\pdf\pdfioDictSetRect`
- `document\pdf\pdfioPageDictAddColorSpace`

<a id="purpose-images"></a>
## Images

Create an image from a file or pixel array, attach it to page resources and place it in page coordinates. Image dimensions and displayed page dimensions are separate.

- `document\pdf\pdf_add_image_data` — Add image data as an image to the document.
- `document\pdf\pdf_add_image_file` — Add an image file as an image to the document.
- `document\pdf\pdfioContentDrawImage`
- `document\pdf\pdfioFileCreateImageObjFromData`
- `document\pdf\pdfioFileCreateImageObjFromFile`
- `document\pdf\pdfioImageGetBytesPerLine`
- `document\pdf\pdfioImageGetHeight`
- `document\pdf\pdfioImageGetWidth`
- `document\pdf\pdfioPageDictAddImage`

<a id="purpose-links"></a>
## Links, annotations and navigation

A bookmark connects a label to a document location and can belong to a bookmark hierarchy. It defines navigation independently of page graphics.

- `document\pdf\pdf_add_bookmark` — Add a bookmark to the document

[All operator groups](../operators.en.md)
