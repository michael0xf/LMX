# PDF documents

PDF documents — the PDFGen and PDFio libraries.

[All operator groups](../operators.en.md)

Group: `document\pdf`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| PDFGen | [Help](../../docs/core_catalog/bindings/documents_pdfgen.help.lmx) | [Adapters](../../docs/core_catalog/bindings/documents_pdfgen.lm3) | [Catalog](../../docs/core_catalog/catalog/documents_pdfgen.lmx) |
| PDFio | [Help](../../docs/core_catalog/bindings/pdf_extra_pdfio.help.lmx) | [Adapters](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3) | [Catalog](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx) |

## Contents

- [Documents, metadata and saving](#purpose-document)
- [Pages and sizes](#purpose-pages)
- [Text and fonts](#purpose-text)
- [Graphics and colors](#purpose-drawing)
- [Images](#purpose-images)
- [Links, annotations and navigation](#purpose-links)

<a id="purpose-document"></a>
## Documents, metadata and saving

- [`document\pdf\pdf_add_cubic_bezier`](../../docs/core_catalog/catalog/documents_pdfgen.lmx#L50) — Add a cubic bezier curve to the document
- [`document\pdf\pdf_add_ellipse`](../../docs/core_catalog/catalog/documents_pdfgen.lmx#L52) — Add an ellipse to the document
- [`document\pdf\pdf_add_polygon`](../../docs/core_catalog/catalog/documents_pdfgen.lmx#L58) — Add an outline polygon to the document
- [`document\pdf\pdf_add_quadratic_bezier`](../../docs/core_catalog/catalog/documents_pdfgen.lmx#L59) — Add a quadratic bezier curve to the document
- [`document\pdf\pdf_clear_err`](../../docs/core_catalog/catalog/documents_pdfgen.lmx#L65) — Acknowledge an outstanding pdf error
- [`document\pdf\pdf_create`](../../docs/core_catalog/catalog/documents_pdfgen.lmx#L66) — Create a new PDF object, with the given page width/height
- [`document\pdf\pdf_destroy`](../../docs/core_catalog/catalog/documents_pdfgen.lmx#L67) — Destroy the pdf object, and all of its associated memory
- [`document\pdf\pdf_get_err`](../../docs/core_catalog/catalog/documents_pdfgen.lmx#L68) — Retrieve the error message if any operation fails
- [`document\pdf\pdf_save`](../../docs/core_catalog/catalog/documents_pdfgen.lmx#L72) — Save the given pdf document to the supplied filename.
- [`document\pdf\pdf_save_file`](../../docs/core_catalog/catalog/documents_pdfgen.lmx#L73) — Save the given pdf document to the given FILE output
- [`document\pdf\pdfioArrayAppendArray`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L54)
- [`document\pdf\pdfioArrayAppendBinary`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L55)
- [`document\pdf\pdfioArrayAppendBoolean`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L56)
- [`document\pdf\pdfioArrayAppendDate`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L57)
- [`document\pdf\pdfioArrayAppendDict`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L58)
- [`document\pdf\pdfioArrayAppendName`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L59)
- [`document\pdf\pdfioArrayAppendNumber`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L60)
- [`document\pdf\pdfioArrayAppendObj`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L61)
- [`document\pdf\pdfioArrayCopy`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L63)
- [`document\pdf\pdfioArrayCreate`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L64)
- [`document\pdf\pdfioArrayGetArray`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L70)
- [`document\pdf\pdfioArrayGetBinary`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L71)
- [`document\pdf\pdfioArrayGetBoolean`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L72)
- [`document\pdf\pdfioArrayGetDate`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L73)
- [`document\pdf\pdfioArrayGetDict`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L74)
- [`document\pdf\pdfioArrayGetName`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L75)
- [`document\pdf\pdfioArrayGetNumber`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L76)
- [`document\pdf\pdfioArrayGetObj`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L77)
- [`document\pdf\pdfioArrayGetType`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L80)
- [`document\pdf\pdfioArrayRemove`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L81)
- [`document\pdf\pdfioContentBeginMarked`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L82)
- [`document\pdf\pdfioContentEndMarked`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L85)
- [`document\pdf\pdfioContentMatrixConcat`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L88)
- [`document\pdf\pdfioContentMatrixScale`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L90)
- [`document\pdf\pdfioContentMatrixTranslate`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L91)
- [`document\pdf\pdfioContentRestore`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L100)
- [`document\pdf\pdfioContentSave`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L101)
- [`document\pdf\pdfioContentSetFlatness`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L109)
- [`document\pdf\pdfioContentSetMiterLimit`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L113)
- [`document\pdf\pdfioDictClear`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L141)
- [`document\pdf\pdfioDictCopy`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L142)
- [`document\pdf\pdfioDictCreate`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L143)
- [`document\pdf\pdfioDictGetArray`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L144)
- [`document\pdf\pdfioDictGetBinary`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L145)
- [`document\pdf\pdfioDictGetBoolean`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L146)
- [`document\pdf\pdfioDictGetDate`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L147)
- [`document\pdf\pdfioDictGetDict`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L148)
- [`document\pdf\pdfioDictGetKey`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L149)
- [`document\pdf\pdfioDictGetName`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L150)
- [`document\pdf\pdfioDictGetNumPairs`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L151)
- [`document\pdf\pdfioDictGetNumber`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L152)
- [`document\pdf\pdfioDictGetObj`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L153)
- [`document\pdf\pdfioDictGetType`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L156)
- [`document\pdf\pdfioDictIterateKeys`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L157)
- [`document\pdf\pdfioDictSetArray`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L158)
- [`document\pdf\pdfioDictSetBinary`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L159)
- [`document\pdf\pdfioDictSetBoolean`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L160)
- [`document\pdf\pdfioDictSetDate`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L161)
- [`document\pdf\pdfioDictSetDict`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L162)
- [`document\pdf\pdfioDictSetName`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L163)
- [`document\pdf\pdfioDictSetNull`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L164)
- [`document\pdf\pdfioDictSetNumber`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L165)
- [`document\pdf\pdfioDictSetObj`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L166)
- [`document\pdf\pdfioFileAddOutputIntent`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L170)
- [`document\pdf\pdfioFileClose`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L171)
- [`document\pdf\pdfioFileCreate`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L172)
- [`document\pdf\pdfioFileCreateArrayObj`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L173)
- [`document\pdf\pdfioFileCreateICCObjFromData`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L177)
- [`document\pdf\pdfioFileCreateICCObjFromFile`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L178)
- [`document\pdf\pdfioFileCreateNameObj`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L181)
- [`document\pdf\pdfioFileCreateNumberObj`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L182)
- [`document\pdf\pdfioFileCreateObj`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L183)
- [`document\pdf\pdfioFileCreateOutput`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L184)
- [`document\pdf\pdfioFileCreateTemporary`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L187)
- [`document\pdf\pdfioFileFindObj`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L188)
- [`document\pdf\pdfioFileGetAuthor`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L189)
- [`document\pdf\pdfioFileGetCatalog`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L190)
- [`document\pdf\pdfioFileGetCreationDate`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L191)
- [`document\pdf\pdfioFileGetCreator`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L192)
- [`document\pdf\pdfioFileGetID`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L193)
- [`document\pdf\pdfioFileGetKeywords`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L194)
- [`document\pdf\pdfioFileGetLanguage`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L195)
- [`document\pdf\pdfioFileGetModificationDate`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L196)
- [`document\pdf\pdfioFileGetName`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L197)
- [`document\pdf\pdfioFileGetNumObjs`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L198)
- [`document\pdf\pdfioFileGetObj`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L200)
- [`document\pdf\pdfioFileGetPermissions`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L202)
- [`document\pdf\pdfioFileGetProducer`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L203)
- [`document\pdf\pdfioFileGetSubject`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L204)
- [`document\pdf\pdfioFileGetTitle`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L205)
- [`document\pdf\pdfioFileGetVersion`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L206)
- [`document\pdf\pdfioFileOpen`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L207)
- [`document\pdf\pdfioFileSetAuthor`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L208)
- [`document\pdf\pdfioFileSetCreationDate`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L209)
- [`document\pdf\pdfioFileSetCreator`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L210)
- [`document\pdf\pdfioFileSetKeywords`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L211)
- [`document\pdf\pdfioFileSetLanguage`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L212)
- [`document\pdf\pdfioFileSetModificationDate`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L213)
- [`document\pdf\pdfioFileSetPermissions`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L214)
- [`document\pdf\pdfioFileSetSubject`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L215)
- [`document\pdf\pdfioFileSetTitle`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L216)
- [`document\pdf\pdfioObjClose`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L220)
- [`document\pdf\pdfioObjCopy`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L221)
- [`document\pdf\pdfioObjCreateStream`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L222)
- [`document\pdf\pdfioObjGetArray`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L223)
- [`document\pdf\pdfioObjGetDict`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L224)
- [`document\pdf\pdfioObjGetGeneration`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L225)
- [`document\pdf\pdfioObjGetLength`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L226)
- [`document\pdf\pdfioObjGetName`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L227)
- [`document\pdf\pdfioObjGetNumber`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L228)
- [`document\pdf\pdfioObjGetSubtype`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L229)
- [`document\pdf\pdfioObjGetType`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L230)
- [`document\pdf\pdfioObjOpenStream`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L231)
- [`document\pdf\pdfioStreamClose`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L238)
- [`document\pdf\pdfioStreamConsume`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L239)
- [`document\pdf\pdfioStreamGetToken`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L240)
- [`document\pdf\pdfioStreamPeek`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L241)
- [`document\pdf\pdfioStreamPrintf`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L242)
- [`document\pdf\pdfioStreamPuts`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L244)
- [`document\pdf\pdfioStreamRead`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L245)
- [`document\pdf\pdfioStreamWrite`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L246)
- [`document\pdf\ttfCreate`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L253)
- [`document\pdf\ttfCreateData`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L254)
- [`document\pdf\ttfDelete`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L255)
- [`document\pdf\ttfGetAscent`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L256)
- [`document\pdf\ttfGetBounds`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L257)
- [`document\pdf\ttfGetCMap`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L258)
- [`document\pdf\ttfGetCopyright`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L260)
- [`document\pdf\ttfGetDescent`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L261)
- [`document\pdf\ttfGetExtents`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L262)
- [`document\pdf\ttfGetFamily`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L263)
- [`document\pdf\ttfGetItalicAngle`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L264)
- [`document\pdf\ttfGetPostScriptName`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L268)
- [`document\pdf\ttfGetStretch`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L269)
- [`document\pdf\ttfGetStyle`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L270)
- [`document\pdf\ttfGetVersion`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L271)
- [`document\pdf\ttfGetWeight`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L272)
- [`document\pdf\ttfIsFixedPitch`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L275)

<a id="purpose-pages"></a>
## Pages and sizes

- [`document\pdf\pdf_append_page`](../../docs/core_catalog/catalog/documents_pdfgen.lmx#L64) — Add a new page to the given pdf
- [`document\pdf\pdf_height`](../../docs/core_catalog/catalog/documents_pdfgen.lmx#L70) — Retrieves a PDF document height
- [`document\pdf\pdf_page_set_size`](../../docs/core_catalog/catalog/documents_pdfgen.lmx#L71) — Adjust the width/height of a specific page
- [`document\pdf\pdf_width`](../../docs/core_catalog/catalog/documents_pdfgen.lmx#L75) — Retrieves a PDF document width
- [`document\pdf\pdfioArrayGetSize`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L78)
- [`document\pdf\pdfioContentMatrixRotate`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L89)
- [`document\pdf\pdfioFileCreatePage`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L185)
- [`document\pdf\pdfioFileGetNumPages`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L199)
- [`document\pdf\pdfioFileGetPage`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L201)
- [`document\pdf\pdfioPageCopy`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L232)
- [`document\pdf\pdfioPageGetNumStreams`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L236)
- [`document\pdf\pdfioPageOpenStream`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L237)
- [`document\pdf\ttfGetCapHeight`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L259)
- [`document\pdf\ttfGetWidth`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L273)
- [`document\pdf\ttfGetXHeight`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L274)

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

[Example and result check](../../docs/core_catalog/bindings/documents_pdfgen.help.lmx)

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

[Example and result check](../../docs/core_catalog/bindings/pdf_extra_pdfio.help.lmx)

<a id="purpose-text"></a>
## Text and fonts

- [`document\pdf\pdf_add_text`](../../docs/core_catalog/catalog/documents_pdfgen.lmx#L62) — Add a text string to the document
- [`document\pdf\pdf_add_text_wrap`](../../docs/core_catalog/catalog/documents_pdfgen.lmx#L63) — Add a text string to the document, making it wrap if it is too long
- [`document\pdf\pdf_get_font_text_width`](../../docs/core_catalog/catalog/documents_pdfgen.lmx#L69) — Calculate the width of a given string in the current font
- [`document\pdf\pdf_set_font`](../../docs/core_catalog/catalog/documents_pdfgen.lmx#L74) — Sets the font to use for text objects.
- [`document\pdf\pdfioArrayAppendString`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L62)
- [`document\pdf\pdfioArrayGetString`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L79)
- [`document\pdf\pdfioContentSetTextCharacterSpacing`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L120)
- [`document\pdf\pdfioContentSetTextFont`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L121)
- [`document\pdf\pdfioContentSetTextLeading`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L122)
- [`document\pdf\pdfioContentSetTextMatrix`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L123)
- [`document\pdf\pdfioContentSetTextRenderingMode`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L124)
- [`document\pdf\pdfioContentSetTextRise`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L125)
- [`document\pdf\pdfioContentSetTextWordSpacing`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L126)
- [`document\pdf\pdfioContentSetTextXScaling`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L127)
- [`document\pdf\pdfioContentTextBegin`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L129)
- [`document\pdf\pdfioContentTextEnd`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L130)
- [`document\pdf\pdfioContentTextMeasure`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L131)
- [`document\pdf\pdfioContentTextMoveLine`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L132)
- [`document\pdf\pdfioContentTextMoveTo`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L133)
- [`document\pdf\pdfioContentTextNewLine`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L134)
- [`document\pdf\pdfioContentTextNewLineShow`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L135)
- [`document\pdf\pdfioContentTextNewLineShowf`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L136)
- [`document\pdf\pdfioContentTextNextLine`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L137)
- [`document\pdf\pdfioContentTextShow`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L138)
- [`document\pdf\pdfioContentTextShowJustified`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L139)
- [`document\pdf\pdfioContentTextShowf`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L140)
- [`document\pdf\pdfioDictGetString`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L155)
- [`document\pdf\pdfioDictSetString`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L168)
- [`document\pdf\pdfioDictSetStringf`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L169)
- [`document\pdf\pdfioFileCreateFontObjFromBase`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L174)
- [`document\pdf\pdfioFileCreateFontObjFromData`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L175)
- [`document\pdf\pdfioFileCreateFontObjFromFile`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L176)
- [`document\pdf\pdfioFileCreateStringObj`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L186)
- [`document\pdf\pdfioPageDictAddFont`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L234)
- [`document\pdf\pdfioStreamPutChar`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L243)
- [`document\pdf\pdfioStringCreate`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L247)
- [`document\pdf\pdfioStringCreatef`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L248)
- [`document\pdf\ttfGetMaxChar`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L265)
- [`document\pdf\ttfGetMinChar`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L266)
- [`document\pdf\ttfGetNumFonts`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L267)

<a id="purpose-drawing"></a>
## Graphics and colors

- [`document\pdf\pdf_add_barcode`](../../docs/core_catalog/catalog/documents_pdfgen.lmx#L47) — Add a barcode to the document
- [`document\pdf\pdf_add_circle`](../../docs/core_catalog/catalog/documents_pdfgen.lmx#L49) — Add a circle to the document
- [`document\pdf\pdf_add_custom_path`](../../docs/core_catalog/catalog/documents_pdfgen.lmx#L51) — Add a custom path to the document
- [`document\pdf\pdf_add_filled_polygon`](../../docs/core_catalog/catalog/documents_pdfgen.lmx#L53) — Add a filled polygon to the document
- [`document\pdf\pdf_add_filled_rectangle`](../../docs/core_catalog/catalog/documents_pdfgen.lmx#L54) — Add a filled rectangle to the document
- [`document\pdf\pdf_add_line`](../../docs/core_catalog/catalog/documents_pdfgen.lmx#L57) — Add a line to the document
- [`document\pdf\pdf_add_rectangle`](../../docs/core_catalog/catalog/documents_pdfgen.lmx#L60) — Add an outline rectangle to the document
- [`document\pdf\pdf_add_rgb24`](../../docs/core_catalog/catalog/documents_pdfgen.lmx#L61) — Add a raw 24 bit per pixel RGB buffer as an image to the document
- [`document\pdf\pdfioArrayCreateColorFromICCObj`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L65)
- [`document\pdf\pdfioArrayCreateColorFromMatrix`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L66)
- [`document\pdf\pdfioArrayCreateColorFromPalette`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L67)
- [`document\pdf\pdfioArrayCreateColorFromPrimaries`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L68)
- [`document\pdf\pdfioArrayCreateColorFromStandard`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L69)
- [`document\pdf\pdfioContentClip`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L83)
- [`document\pdf\pdfioContentFill`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L86)
- [`document\pdf\pdfioContentFillAndStroke`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L87)
- [`document\pdf\pdfioContentPathClose`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L92)
- [`document\pdf\pdfioContentPathCurve`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L93)
- [`document\pdf\pdfioContentPathCurve13`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L94)
- [`document\pdf\pdfioContentPathCurve23`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L95)
- [`document\pdf\pdfioContentPathEnd`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L96)
- [`document\pdf\pdfioContentPathLineTo`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L97)
- [`document\pdf\pdfioContentPathMoveTo`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L98)
- [`document\pdf\pdfioContentPathRect`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L99)
- [`document\pdf\pdfioContentSetDashPattern`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L102)
- [`document\pdf\pdfioContentSetFillColorDeviceCMYK`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L103)
- [`document\pdf\pdfioContentSetFillColorDeviceGray`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L104)
- [`document\pdf\pdfioContentSetFillColorDeviceRGB`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L105)
- [`document\pdf\pdfioContentSetFillColorGray`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L106)
- [`document\pdf\pdfioContentSetFillColorRGB`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L107)
- [`document\pdf\pdfioContentSetFillColorSpace`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L108)
- [`document\pdf\pdfioContentSetLineCap`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L110)
- [`document\pdf\pdfioContentSetLineJoin`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L111)
- [`document\pdf\pdfioContentSetLineWidth`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L112)
- [`document\pdf\pdfioContentSetStrokeColorDeviceCMYK`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L114)
- [`document\pdf\pdfioContentSetStrokeColorDeviceGray`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L115)
- [`document\pdf\pdfioContentSetStrokeColorDeviceRGB`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L116)
- [`document\pdf\pdfioContentSetStrokeColorGray`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L117)
- [`document\pdf\pdfioContentSetStrokeColorRGB`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L118)
- [`document\pdf\pdfioContentSetStrokeColorSpace`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L119)
- [`document\pdf\pdfioContentStroke`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L128)
- [`document\pdf\pdfioDictGetRect`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L154)
- [`document\pdf\pdfioDictSetRect`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L167)
- [`document\pdf\pdfioPageDictAddColorSpace`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L233)

<a id="purpose-images"></a>
## Images

- [`document\pdf\pdf_add_image_data`](../../docs/core_catalog/catalog/documents_pdfgen.lmx#L55) — Add image data as an image to the document.
- [`document\pdf\pdf_add_image_file`](../../docs/core_catalog/catalog/documents_pdfgen.lmx#L56) — Add an image file as an image to the document.
- [`document\pdf\pdfioContentDrawImage`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L84)
- [`document\pdf\pdfioFileCreateImageObjFromData`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L179)
- [`document\pdf\pdfioFileCreateImageObjFromFile`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L180)
- [`document\pdf\pdfioImageGetBytesPerLine`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L217)
- [`document\pdf\pdfioImageGetHeight`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L218)
- [`document\pdf\pdfioImageGetWidth`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L219)
- [`document\pdf\pdfioPageDictAddImage`](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx#L235)

<a id="purpose-links"></a>
## Links, annotations and navigation

- [`document\pdf\pdf_add_bookmark`](../../docs/core_catalog/catalog/documents_pdfgen.lmx#L48) — Add a bookmark to the document

[All operator groups](../operators.en.md)
