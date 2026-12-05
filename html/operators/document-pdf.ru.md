# PDF

[Все группы операторов](../operators.ru.md)

Группа: `document\pdf`.

## Библиотеки

- [pdfgen](#library-documents-pdfgen)
- [pdfio](#library-pdf-extra-pdfio)

<a id="library-documents-pdfgen"></a>
## pdfgen

Создание PDF-документов, страниц, текста и векторной графики. Документ владеет страницами и ресурсами до pdf_destroy; сохранение выполняется отдельной операцией.

[Справка библиотеки](../../docs/core_catalog/bindings/documents_pdfgen.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/documents_pdfgen.lm3) · [Каталог операций](../../docs/core_catalog/catalog/documents_pdfgen.lmx)

### Пример

Чтение заданной ширины ещё не сохранённого документа размером 300 × 200 пунктов.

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

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `pdf` | A live pdf\_doc successfully created with width 300.0 and height 200.0 points; no output file is opened. |

Условия примера:

- Keep the document alive through the query and release it with pdf\_destroy afterward.

В проверке примера ожидается: `300.0`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/documents_pdfgen.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\pdf\pdf_add_barcode`](../../third_party/lmx_c99_compact/vendor/pdfgen/pdfgen.h#L520) | Add a barcode to the document `int pdf_add_barcode ( struct pdf_doc * pdf , struct pdf_object * page , int code , float x , float y , float width , float height , const char * string , uint32_t colour )` |
| [`document\pdf\pdf_add_bookmark`](../../third_party/lmx_c99_compact/vendor/pdfgen/pdfgen.h#L496) | Add a bookmark to the document `int pdf_add_bookmark ( struct pdf_doc * pdf , struct pdf_object * page , int parent , const char * name )` |
| [`document\pdf\pdf_add_circle`](../../third_party/lmx_c99_compact/vendor/pdfgen/pdfgen.h#L420) | Add a circle to the document `int pdf_add_circle ( struct pdf_doc * pdf , struct pdf_object * page , float x , float y , float radius , float width , uint32_t colour , uint32_t fill_colour )` |
| [`document\pdf\pdf_add_cubic_bezier`](../../third_party/lmx_c99_compact/vendor/pdfgen/pdfgen.h#L351) | Add a cubic bezier curve to the document `int pdf_add_cubic_bezier ( struct pdf_doc * pdf , struct pdf_object * page , float x1 , float y1 , float x2 , float y2 , float xq1 , float yq1 , float xq2 , float yq2 , float width , uint32_t colour )` |
| [`document\pdf\pdf_add_custom_path`](../../third_party/lmx_c99_compact/vendor/pdfgen/pdfgen.h#L386) | Add a custom path to the document `int pdf_add_custom_path ( struct pdf_doc * pdf , struct pdf_object * page , struct pdf_path_operation * operations , int operation_count , float stroke_width , uint32_t stroke_colour , uint32_t fill_colour )` |
| [`document\pdf\pdf_add_ellipse`](../../third_party/lmx_c99_compact/vendor/pdfgen/pdfgen.h#L404) | Add an ellipse to the document `int pdf_add_ellipse ( struct pdf_doc * pdf , struct pdf_object * page , float x , float y , float xradius , float yradius , float width , uint32_t colour , uint32_t fill_colour )` |
| [`document\pdf\pdf_add_filled_polygon`](../../third_party/lmx_c99_compact/vendor/pdfgen/pdfgen.h#L482) | Add a filled polygon to the document `int pdf_add_filled_polygon ( struct pdf_doc * pdf , struct pdf_object * page , float x [ ] , float y [ ] , int count , float border_width , uint32_t colour )` |
| [`document\pdf\pdf_add_filled_rectangle`](../../third_party/lmx_c99_compact/vendor/pdfgen/pdfgen.h#L452) | Add a filled rectangle to the document `int pdf_add_filled_rectangle ( struct pdf_doc * pdf , struct pdf_object * page , float x , float y , float width , float height , float border_width , uint32_t colour )` |
| [`document\pdf\pdf_add_image_data`](../../third_party/lmx_c99_compact/vendor/pdfgen/pdfgen.h#L537) | Add image data as an image to the document. `int pdf_add_image_data ( struct pdf_doc * pdf , struct pdf_object * page , float x , float y , float display_width , float display_height , const uint8_t * data , size_t len )` |
| [`document\pdf\pdf_add_image_file`](../../third_party/lmx_c99_compact/vendor/pdfgen/pdfgen.h#L570) | Add an image file as an image to the document. `int pdf_add_image_file ( struct pdf_doc * pdf , struct pdf_object * page , float x , float y , float display_width , float display_height , const char * image_filename )` |
| [`document\pdf\pdf_add_line`](../../third_party/lmx_c99_compact/vendor/pdfgen/pdfgen.h#L332) | Add a line to the document `int pdf_add_line ( struct pdf_doc * pdf , struct pdf_object * page , float x1 , float y1 , float x2 , float y2 , float width , uint32_t colour )` |
| [`document\pdf\pdf_add_polygon`](../../third_party/lmx_c99_compact/vendor/pdfgen/pdfgen.h#L467) | Add an outline polygon to the document `int pdf_add_polygon ( struct pdf_doc * pdf , struct pdf_object * page , float x [ ] , float y [ ] , int count , float border_width , uint32_t colour )` |
| [`document\pdf\pdf_add_quadratic_bezier`](../../third_party/lmx_c99_compact/vendor/pdfgen/pdfgen.h#L370) | Add a quadratic bezier curve to the document `int pdf_add_quadratic_bezier ( struct pdf_doc * pdf , struct pdf_object * page , float x1 , float y1 , float x2 , float y2 , float xq1 , float yq1 , float width , uint32_t colour )` |
| [`document\pdf\pdf_add_rectangle`](../../third_party/lmx_c99_compact/vendor/pdfgen/pdfgen.h#L436) | Add an outline rectangle to the document `int pdf_add_rectangle ( struct pdf_doc * pdf , struct pdf_object * page , float x , float y , float width , float height , float border_width , uint32_t colour )` |
| [`document\pdf\pdf_add_rgb24`](../../third_party/lmx_c99_compact/vendor/pdfgen/pdfgen.h#L554) | Add a raw 24 bit per pixel RGB buffer as an image to the document `int pdf_add_rgb24 ( struct pdf_doc * pdf , struct pdf_object * page , float x , float y , float display_width , float display_height , const uint8_t * data , unsigned width , unsigned height )` |
| [`document\pdf\pdf_add_text`](../../third_party/lmx_c99_compact/vendor/pdfgen/pdfgen.h#L296) | Add a text string to the document `int pdf_add_text ( struct pdf_doc * pdf , struct pdf_object * page , const char * text , float size , float xoff , float yoff , uint32_t colour )` |
| [`document\pdf\pdf_add_text_wrap`](../../third_party/lmx_c99_compact/vendor/pdfgen/pdfgen.h#L315) | Add a text string to the document, making it wrap if it is too long `int pdf_add_text_wrap ( struct pdf_doc * pdf , struct pdf_object * page , const char * text , float size , float xoff , float yoff , uint32_t colour , float wrap_width , int align , float * height )` |
| [`document\pdf\pdf_append_page`](../../third_party/lmx_c99_compact/vendor/pdfgen/pdfgen.h#L256) | Add a new page to the given pdf `struct pdf_object * pdf_append_page ( struct pdf_doc * pdf )` |
| [`document\pdf\pdf_clear_err`](../../third_party/lmx_c99_compact/vendor/pdfgen/pdfgen.h#L203) | Acknowledge an outstanding pdf error `void pdf_clear_err ( struct pdf_doc * pdf )` |
| [`document\pdf\pdf_create`](../../third_party/lmx_c99_compact/vendor/pdfgen/pdfgen.h#L182) | Create a new PDF object, with the given page width/height `struct pdf_doc * pdf_create ( float width , float height , const struct pdf_info * info )` |
| [`document\pdf\pdf_destroy`](../../third_party/lmx_c99_compact/vendor/pdfgen/pdfgen.h#L189) | Destroy the pdf object, and all of its associated memory `void pdf_destroy ( struct pdf_doc * pdf )` |
| [`document\pdf\pdf_get_err`](../../third_party/lmx_c99_compact/vendor/pdfgen/pdfgen.h#L197) | Retrieve the error message if any operation fails `const char * pdf_get_err ( const struct pdf_doc * pdf , int * errval )` |
| [`document\pdf\pdf_get_font_text_width`](../../third_party/lmx_c99_compact/vendor/pdfgen/pdfgen.h#L234) | Calculate the width of a given string in the current font `int pdf_get_font_text_width ( struct pdf_doc * pdf , const char * font_name , const char * text , float size , float * text_width )` |
| [`document\pdf\pdf_height`](../../third_party/lmx_c99_compact/vendor/pdfgen/pdfgen.h#L242) | Retrieves a PDF document height `float pdf_height ( const struct pdf_doc * pdf )` |
| [`document\pdf\pdf_page_set_size`](../../third_party/lmx_c99_compact/vendor/pdfgen/pdfgen.h#L266) | Adjust the width/height of a specific page `int pdf_page_set_size ( struct pdf_doc * pdf , struct pdf_object * page , float width , float height )` |
| [`document\pdf\pdf_save`](../../third_party/lmx_c99_compact/vendor/pdfgen/pdfgen.h#L275) | Save the given pdf document to the supplied filename. `int pdf_save ( struct pdf_doc * pdf , const char * filename )` |
| [`document\pdf\pdf_save_file`](../../third_party/lmx_c99_compact/vendor/pdfgen/pdfgen.h#L283) | Save the given pdf document to the given FILE output `int pdf_save_file ( struct pdf_doc * pdf , FILE * fp )` |
| [`document\pdf\pdf_set_font`](../../third_party/lmx_c99_compact/vendor/pdfgen/pdfgen.h#L218) | Sets the font to use for text objects. `int pdf_set_font ( struct pdf_doc * pdf , const char * font )` |
| [`document\pdf\pdf_width`](../../third_party/lmx_c99_compact/vendor/pdfgen/pdfgen.h#L249) | Retrieves a PDF document width `float pdf_width ( const struct pdf_doc * pdf )` |

<a id="library-pdf-extra-pdfio"></a>
## pdfio

Чтение и запись PDF. Словари, массивы, объекты и потоки принадлежат файлу.

[Справка библиотеки](../../docs/core_catalog/bindings/pdf_extra_pdfio.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/pdf_extra_pdfio.lm3) · [Каталог операций](../../docs/core_catalog/catalog/pdf_extra_pdfio.lmx)

### Пример

Подсчёт двух числовых значений в PDF-массиве.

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

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_a` | A pdfio\_array\_t created in a live fixture-owned pdfio\_file\_t, with two successful pdfioArrayAppendNumber operations for 1 and 2. |

Условия примера:

- Use an isolated in-memory or disposable output fixture and verify both append operations before admitting the accessor request.
- The array belongs to its PDFio file; keep that file open through the call and release the file through PDFio after the test.

В проверке примера ожидается: `2`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/pdf_extra_pdfio.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `pdfio/pdfio-content.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\pdf\pdfioArrayCreateColorFromICCObj`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L65) | `extern pdfio_array_t * pdfioArrayCreateColorFromICCObj ( pdfio_file_t * pdf , pdfio_obj_t * icc_object ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioArrayCreateColorFromMatrix`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L66) | `extern pdfio_array_t * pdfioArrayCreateColorFromMatrix ( pdfio_file_t * pdf , size_t num_colors , double gamma , const double matrix [ 3 ] [ 3 ] , const double white_point [ 3 ] ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioArrayCreateColorFromPalette`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L67) | `extern pdfio_array_t * pdfioArrayCreateColorFromPalette ( pdfio_file_t * pdf , size_t num_colors , const unsigned char * colors ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioArrayCreateColorFromPrimaries`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L68) | `extern pdfio_array_t * pdfioArrayCreateColorFromPrimaries ( pdfio_file_t * pdf , size_t num_colors , double gamma , double wx , double wy , double rx , double ry , double gx , double gy , double bx , double by ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioArrayCreateColorFromStandard`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L69) | `extern pdfio_array_t * pdfioArrayCreateColorFromStandard ( pdfio_file_t * pdf , size_t num_colors , pdfio_cs_t cs )` |
| [`document\pdf\pdfioContentBeginMarked`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L72) | `extern bool pdfioContentBeginMarked ( pdfio_stream_t * st , const char * tag , pdfio_dict_t * dict ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentClip`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L73) | `extern bool pdfioContentClip ( pdfio_stream_t * st , bool even_odd ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentDrawImage`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L74) | `extern bool pdfioContentDrawImage ( pdfio_stream_t * st , const char * name , double x , double y , double w , double h ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentEndMarked`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L75) | `extern bool pdfioContentEndMarked ( pdfio_stream_t * st ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentFill`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L76) | `extern bool pdfioContentFill ( pdfio_stream_t * st , bool even_odd ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentFillAndStroke`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L77) | `extern bool pdfioContentFillAndStroke ( pdfio_stream_t * st , bool even_odd ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentMatrixConcat`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L78) | `extern bool pdfioContentMatrixConcat ( pdfio_stream_t * st , pdfio_matrix_t m ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentMatrixRotate`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L79) | `extern bool pdfioContentMatrixRotate ( pdfio_stream_t * st , double degrees ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentMatrixScale`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L80) | `extern bool pdfioContentMatrixScale ( pdfio_stream_t * st , double sx , double sy ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentMatrixTranslate`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L81) | `extern bool pdfioContentMatrixTranslate ( pdfio_stream_t * st , double tx , double ty ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentPathClose`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L82) | `extern bool pdfioContentPathClose ( pdfio_stream_t * st ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentPathCurve`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L83) | `extern bool pdfioContentPathCurve ( pdfio_stream_t * st , double x1 , double y1 , double x2 , double y2 , double x3 , double y3 ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentPathCurve13`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L84) | `extern bool pdfioContentPathCurve13 ( pdfio_stream_t * st , double x1 , double y1 , double x3 , double y3 ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentPathCurve23`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L85) | `extern bool pdfioContentPathCurve23 ( pdfio_stream_t * st , double x2 , double y2 , double x3 , double y3 ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentPathEnd`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L86) | `extern bool pdfioContentPathEnd ( pdfio_stream_t * st ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentPathLineTo`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L87) | `extern bool pdfioContentPathLineTo ( pdfio_stream_t * st , double x , double y ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentPathMoveTo`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L88) | `extern bool pdfioContentPathMoveTo ( pdfio_stream_t * st , double x , double y ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentPathRect`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L89) | `extern bool pdfioContentPathRect ( pdfio_stream_t * st , double x , double y , double width , double height ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentRestore`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L90) | `extern bool pdfioContentRestore ( pdfio_stream_t * st ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentSave`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L91) | `extern bool pdfioContentSave ( pdfio_stream_t * st ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentSetDashPattern`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L92) | `extern bool pdfioContentSetDashPattern ( pdfio_stream_t * st , double phase , double on , double off ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentSetFillColorDeviceCMYK`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L93) | `extern bool pdfioContentSetFillColorDeviceCMYK ( pdfio_stream_t * st , double c , double m , double y , double k ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentSetFillColorDeviceGray`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L94) | `extern bool pdfioContentSetFillColorDeviceGray ( pdfio_stream_t * st , double g ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentSetFillColorDeviceRGB`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L95) | `extern bool pdfioContentSetFillColorDeviceRGB ( pdfio_stream_t * st , double r , double g , double b ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentSetFillColorGray`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L96) | `extern bool pdfioContentSetFillColorGray ( pdfio_stream_t * st , double g ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentSetFillColorRGB`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L97) | `extern bool pdfioContentSetFillColorRGB ( pdfio_stream_t * st , double r , double g , double b ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentSetFillColorSpace`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L98) | `extern bool pdfioContentSetFillColorSpace ( pdfio_stream_t * st , const char * name ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentSetFlatness`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L99) | `extern bool pdfioContentSetFlatness ( pdfio_stream_t * st , double f ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentSetLineCap`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L100) | `extern bool pdfioContentSetLineCap ( pdfio_stream_t * st , pdfio_linecap_t lc ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentSetLineJoin`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L101) | `extern bool pdfioContentSetLineJoin ( pdfio_stream_t * st , pdfio_linejoin_t lj ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentSetLineWidth`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L102) | `extern bool pdfioContentSetLineWidth ( pdfio_stream_t * st , double width ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentSetMiterLimit`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L103) | `extern bool pdfioContentSetMiterLimit ( pdfio_stream_t * st , double limit ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentSetStrokeColorDeviceCMYK`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L104) | `extern bool pdfioContentSetStrokeColorDeviceCMYK ( pdfio_stream_t * st , double c , double m , double y , double k ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentSetStrokeColorDeviceGray`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L105) | `extern bool pdfioContentSetStrokeColorDeviceGray ( pdfio_stream_t * st , double g ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentSetStrokeColorDeviceRGB`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L106) | `extern bool pdfioContentSetStrokeColorDeviceRGB ( pdfio_stream_t * st , double r , double g , double b ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentSetStrokeColorGray`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L107) | `extern bool pdfioContentSetStrokeColorGray ( pdfio_stream_t * st , double g ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentSetStrokeColorRGB`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L108) | `extern bool pdfioContentSetStrokeColorRGB ( pdfio_stream_t * st , double r , double g , double b ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentSetStrokeColorSpace`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L109) | `extern bool pdfioContentSetStrokeColorSpace ( pdfio_stream_t * st , const char * name ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentSetTextCharacterSpacing`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L110) | `extern bool pdfioContentSetTextCharacterSpacing ( pdfio_stream_t * st , double spacing ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentSetTextFont`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L111) | `extern bool pdfioContentSetTextFont ( pdfio_stream_t * st , const char * name , double size ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentSetTextLeading`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L112) | `extern bool pdfioContentSetTextLeading ( pdfio_stream_t * st , double leading ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentSetTextMatrix`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L113) | `extern bool pdfioContentSetTextMatrix ( pdfio_stream_t * st , pdfio_matrix_t m ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentSetTextRenderingMode`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L114) | `extern bool pdfioContentSetTextRenderingMode ( pdfio_stream_t * st , pdfio_textrendering_t mode ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentSetTextRise`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L115) | `extern bool pdfioContentSetTextRise ( pdfio_stream_t * st , double rise ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentSetTextWordSpacing`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L116) | `extern bool pdfioContentSetTextWordSpacing ( pdfio_stream_t * st , double spacing ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentSetTextXScaling`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L117) | `extern bool pdfioContentSetTextXScaling ( pdfio_stream_t * st , double percent ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentStroke`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L118) | `extern bool pdfioContentStroke ( pdfio_stream_t * st ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentTextBegin`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L119) | `extern bool pdfioContentTextBegin ( pdfio_stream_t * st ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentTextEnd`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L120) | `extern bool pdfioContentTextEnd ( pdfio_stream_t * st ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentTextMeasure`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L121) | `extern double pdfioContentTextMeasure ( pdfio_obj_t * font , const char * s , double size ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentTextMoveLine`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L122) | `extern bool pdfioContentTextMoveLine ( pdfio_stream_t * st , double tx , double ty ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentTextMoveTo`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L123) | `extern bool pdfioContentTextMoveTo ( pdfio_stream_t * st , double tx , double ty ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentTextNewLine`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L124) | `extern bool pdfioContentTextNewLine ( pdfio_stream_t * st ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentTextNewLineShow`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L125) | `extern bool pdfioContentTextNewLineShow ( pdfio_stream_t * st , double ws , double cs , bool unicode , const char * s ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentTextNewLineShowf`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L126) | `extern bool pdfioContentTextNewLineShowf ( pdfio_stream_t * st , double ws , double cs , bool unicode , const char * format , ... ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentTextNextLine`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L127) | `extern bool pdfioContentTextNextLine ( pdfio_stream_t * st ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentTextShow`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L128) | `extern bool pdfioContentTextShow ( pdfio_stream_t * st , bool unicode , const char * s ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentTextShowJustified`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L130) | `extern bool pdfioContentTextShowJustified ( pdfio_stream_t * st , bool unicode , size_t num_fragments , const double * offsets , const char * const * fragments ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioContentTextShowf`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L129) | `extern bool pdfioContentTextShowf ( pdfio_stream_t * st , bool unicode , const char * format , ... ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileAddOutputIntent`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L133) | `extern void pdfioFileAddOutputIntent ( pdfio_file_t * pdf , const char * subtype , const char * condition , const char * cond_id , const char * reg_name , const char * info , pdfio_obj_t * profile ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileCreateFontObjFromBase`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L134) | `extern pdfio_obj_t * pdfioFileCreateFontObjFromBase ( pdfio_file_t * pdf , const char * name ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileCreateFontObjFromData`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L135) | `extern pdfio_obj_t * pdfioFileCreateFontObjFromData ( pdfio_file_t * pdf , const void * data , size_t datasize , bool unicode ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileCreateFontObjFromFile`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L136) | `extern pdfio_obj_t * pdfioFileCreateFontObjFromFile ( pdfio_file_t * pdf , const char * filename , bool unicode ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileCreateICCObjFromData`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L137) | `extern pdfio_obj_t * pdfioFileCreateICCObjFromData ( pdfio_file_t * pdf , const unsigned char * data , size_t datalen , size_t num_colors ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileCreateICCObjFromFile`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L138) | `extern pdfio_obj_t * pdfioFileCreateICCObjFromFile ( pdfio_file_t * pdf , const char * filename , size_t num_colors ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileCreateImageObjFromData`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L139) | `extern pdfio_obj_t * pdfioFileCreateImageObjFromData ( pdfio_file_t * pdf , const unsigned char * data , size_t width , size_t height , size_t num_colors , pdfio_array_t * color_data , bool alpha , bool interpolate ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileCreateImageObjFromFile`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L140) | `extern pdfio_obj_t * pdfioFileCreateImageObjFromFile ( pdfio_file_t * pdf , const char * filename , bool interpolate ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioImageGetBytesPerLine`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L143) | `extern size_t pdfioImageGetBytesPerLine ( pdfio_obj_t * obj ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioImageGetHeight`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L144) | `extern double pdfioImageGetHeight ( pdfio_obj_t * obj ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioImageGetWidth`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L145) | `extern double pdfioImageGetWidth ( pdfio_obj_t * obj ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioPageDictAddColorSpace`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L148) | `extern bool pdfioPageDictAddColorSpace ( pdfio_dict_t * dict , const char * name , pdfio_array_t * data ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioPageDictAddFont`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L149) | `extern bool pdfioPageDictAddFont ( pdfio_dict_t * dict , const char * name , pdfio_obj_t * obj ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioPageDictAddImage`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.h#L150) | `extern bool pdfioPageDictAddImage ( pdfio_dict_t * dict , const char * name , pdfio_obj_t * obj ) _PDFIO_PUBLIC` |

#### `pdfio/pdfio.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\pdf\pdfioArrayAppendArray`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L132) | `extern bool pdfioArrayAppendArray ( pdfio_array_t * a , pdfio_array_t * value ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioArrayAppendBinary`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L133) | `extern bool pdfioArrayAppendBinary ( pdfio_array_t * a , const unsigned char * value , size_t valuelen ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioArrayAppendBoolean`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L134) | `extern bool pdfioArrayAppendBoolean ( pdfio_array_t * a , bool value ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioArrayAppendDate`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L135) | `extern bool pdfioArrayAppendDate ( pdfio_array_t * a , time_t value ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioArrayAppendDict`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L136) | `extern bool pdfioArrayAppendDict ( pdfio_array_t * a , pdfio_dict_t * value ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioArrayAppendName`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L137) | `extern bool pdfioArrayAppendName ( pdfio_array_t * a , const char * value ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioArrayAppendNumber`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L138) | `extern bool pdfioArrayAppendNumber ( pdfio_array_t * a , double value ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioArrayAppendObj`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L139) | `extern bool pdfioArrayAppendObj ( pdfio_array_t * a , pdfio_obj_t * value ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioArrayAppendString`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L140) | `extern bool pdfioArrayAppendString ( pdfio_array_t * a , const char * value ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioArrayCopy`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L141) | `extern pdfio_array_t * pdfioArrayCopy ( pdfio_file_t * pdf , pdfio_array_t * a ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioArrayCreate`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L142) | `extern pdfio_array_t * pdfioArrayCreate ( pdfio_file_t * pdf ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioArrayGetArray`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L143) | `extern pdfio_array_t * pdfioArrayGetArray ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioArrayGetBinary`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L144) | `extern unsigned char * pdfioArrayGetBinary ( pdfio_array_t * a , size_t n , size_t * length ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioArrayGetBoolean`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L145) | `extern bool pdfioArrayGetBoolean ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioArrayGetDate`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L146) | `extern time_t pdfioArrayGetDate ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioArrayGetDict`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L147) | `extern pdfio_dict_t * pdfioArrayGetDict ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioArrayGetName`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L148) | `extern const char * pdfioArrayGetName ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioArrayGetNumber`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L149) | `extern double pdfioArrayGetNumber ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioArrayGetObj`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L150) | `extern pdfio_obj_t * pdfioArrayGetObj ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioArrayGetSize`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L151) | `extern size_t pdfioArrayGetSize ( pdfio_array_t * a ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioArrayGetString`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L152) | `extern const char * pdfioArrayGetString ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioArrayGetType`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L153) | `extern pdfio_valtype_t pdfioArrayGetType ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioArrayRemove`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L154) | `extern bool pdfioArrayRemove ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioDictClear`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L156) | `extern bool pdfioDictClear ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioDictCopy`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L157) | `extern pdfio_dict_t * pdfioDictCopy ( pdfio_file_t * pdf , pdfio_dict_t * dict ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioDictCreate`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L158) | `extern pdfio_dict_t * pdfioDictCreate ( pdfio_file_t * pdf ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioDictGetArray`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L159) | `extern pdfio_array_t * pdfioDictGetArray ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioDictGetBinary`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L160) | `extern unsigned char * pdfioDictGetBinary ( pdfio_dict_t * dict , const char * key , size_t * length ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioDictGetBoolean`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L161) | `extern bool pdfioDictGetBoolean ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioDictGetDate`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L162) | `extern time_t pdfioDictGetDate ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioDictGetDict`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L163) | `extern pdfio_dict_t * pdfioDictGetDict ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioDictGetKey`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L164) | `extern const char * pdfioDictGetKey ( pdfio_dict_t * dict , size_t n ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioDictGetName`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L165) | `extern const char * pdfioDictGetName ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioDictGetNumPairs`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L166) | `extern size_t pdfioDictGetNumPairs ( pdfio_dict_t * dict ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioDictGetNumber`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L167) | `extern double pdfioDictGetNumber ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioDictGetObj`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L168) | `extern pdfio_obj_t * pdfioDictGetObj ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioDictGetRect`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L169) | `extern pdfio_rect_t * pdfioDictGetRect ( pdfio_dict_t * dict , const char * key , pdfio_rect_t * rect ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioDictGetString`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L170) | `extern const char * pdfioDictGetString ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioDictGetType`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L171) | `extern pdfio_valtype_t pdfioDictGetType ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioDictIterateKeys`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L172) | `extern void pdfioDictIterateKeys ( pdfio_dict_t * dict , pdfio_dict_cb_t cb , void * cb_data ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioDictSetArray`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L173) | `extern bool pdfioDictSetArray ( pdfio_dict_t * dict , const char * key , pdfio_array_t * value ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioDictSetBinary`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L174) | `extern bool pdfioDictSetBinary ( pdfio_dict_t * dict , const char * key , const unsigned char * value , size_t valuelen ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioDictSetBoolean`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L175) | `extern bool pdfioDictSetBoolean ( pdfio_dict_t * dict , const char * key , bool value ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioDictSetDate`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L176) | `extern bool pdfioDictSetDate ( pdfio_dict_t * dict , const char * key , time_t value ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioDictSetDict`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L177) | `extern bool pdfioDictSetDict ( pdfio_dict_t * dict , const char * key , pdfio_dict_t * value ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioDictSetName`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L178) | `extern bool pdfioDictSetName ( pdfio_dict_t * dict , const char * key , const char * value ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioDictSetNull`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L179) | `extern bool pdfioDictSetNull ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioDictSetNumber`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L180) | `extern bool pdfioDictSetNumber ( pdfio_dict_t * dict , const char * key , double value ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioDictSetObj`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L181) | `extern bool pdfioDictSetObj ( pdfio_dict_t * dict , const char * key , pdfio_obj_t * value ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioDictSetRect`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L182) | `extern bool pdfioDictSetRect ( pdfio_dict_t * dict , const char * key , pdfio_rect_t * value ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioDictSetString`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L183) | `extern bool pdfioDictSetString ( pdfio_dict_t * dict , const char * key , const char * value ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioDictSetStringf`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L184) | `extern bool pdfioDictSetStringf ( pdfio_dict_t * dict , const char * key , const char * format , ... ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileClose`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L186) | `extern bool pdfioFileClose ( pdfio_file_t * pdf ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileCreate`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L187) | `extern pdfio_file_t * pdfioFileCreate ( const char * filename , const char * version , pdfio_rect_t * media_box , pdfio_rect_t * crop_box , pdfio_error_cb_t error_cb , void * error_data ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileCreateArrayObj`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L188) | `extern pdfio_obj_t * pdfioFileCreateArrayObj ( pdfio_file_t * pdf , pdfio_array_t * array ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileCreateNameObj`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L189) | `extern pdfio_obj_t * pdfioFileCreateNameObj ( pdfio_file_t * pdf , const char * name ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileCreateNumberObj`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L190) | `extern pdfio_obj_t * pdfioFileCreateNumberObj ( pdfio_file_t * pdf , double number ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileCreateObj`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L191) | `extern pdfio_obj_t * pdfioFileCreateObj ( pdfio_file_t * pdf , pdfio_dict_t * dict ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileCreateOutput`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L192) | `extern pdfio_file_t * pdfioFileCreateOutput ( pdfio_output_cb_t output_cb , void * output_ctx , const char * version , pdfio_rect_t * media_box , pdfio_rect_t * crop_box , pdfio_error_cb_t error_cb , void * error_data ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileCreatePage`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L194) | `extern pdfio_stream_t * pdfioFileCreatePage ( pdfio_file_t * pdf , pdfio_dict_t * dict ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileCreateStringObj`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L195) | `extern pdfio_obj_t * pdfioFileCreateStringObj ( pdfio_file_t * pdf , const char * s ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileCreateTemporary`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L196) | `extern pdfio_file_t * pdfioFileCreateTemporary ( char * buffer , size_t bufsize , const char * version , pdfio_rect_t * media_box , pdfio_rect_t * crop_box , pdfio_error_cb_t error_cb , void * error_data ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileFindObj`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L197) | `extern pdfio_obj_t * pdfioFileFindObj ( pdfio_file_t * pdf , size_t number ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileGetAuthor`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L198) | `extern const char * pdfioFileGetAuthor ( pdfio_file_t * pdf ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileGetCatalog`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L199) | `extern pdfio_dict_t * pdfioFileGetCatalog ( pdfio_file_t * pdf ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileGetCreationDate`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L200) | `extern time_t pdfioFileGetCreationDate ( pdfio_file_t * pdf ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileGetCreator`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L201) | `extern const char * pdfioFileGetCreator ( pdfio_file_t * pdf ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileGetID`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L202) | `extern pdfio_array_t * pdfioFileGetID ( pdfio_file_t * pdf ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileGetKeywords`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L203) | `extern const char * pdfioFileGetKeywords ( pdfio_file_t * pdf ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileGetLanguage`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L204) | `extern const char * pdfioFileGetLanguage ( pdfio_file_t * pdf ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileGetModificationDate`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L205) | `extern time_t pdfioFileGetModificationDate ( pdfio_file_t * pdf ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileGetName`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L206) | `extern const char * pdfioFileGetName ( pdfio_file_t * pdf ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileGetNumObjs`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L207) | `extern size_t pdfioFileGetNumObjs ( pdfio_file_t * pdf ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileGetNumPages`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L208) | `extern size_t pdfioFileGetNumPages ( pdfio_file_t * pdf ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileGetObj`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L209) | `extern pdfio_obj_t * pdfioFileGetObj ( pdfio_file_t * pdf , size_t n ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileGetPage`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L210) | `extern pdfio_obj_t * pdfioFileGetPage ( pdfio_file_t * pdf , size_t n ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileGetPermissions`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L211) | `extern pdfio_permission_t pdfioFileGetPermissions ( pdfio_file_t * pdf , pdfio_encryption_t * encryption ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileGetProducer`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L212) | `extern const char * pdfioFileGetProducer ( pdfio_file_t * pdf ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileGetSubject`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L213) | `extern const char * pdfioFileGetSubject ( pdfio_file_t * pdf ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileGetTitle`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L214) | `extern const char * pdfioFileGetTitle ( pdfio_file_t * pdf ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileGetVersion`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L215) | `extern const char * pdfioFileGetVersion ( pdfio_file_t * pdf ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileOpen`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L216) | `extern pdfio_file_t * pdfioFileOpen ( const char * filename , pdfio_password_cb_t password_cb , void * password_data , pdfio_error_cb_t error_cb , void * error_data ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileSetAuthor`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L217) | `extern void pdfioFileSetAuthor ( pdfio_file_t * pdf , const char * value ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileSetCreationDate`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L218) | `extern void pdfioFileSetCreationDate ( pdfio_file_t * pdf , time_t value ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileSetCreator`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L219) | `extern void pdfioFileSetCreator ( pdfio_file_t * pdf , const char * value ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileSetKeywords`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L220) | `extern void pdfioFileSetKeywords ( pdfio_file_t * pdf , const char * value ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileSetLanguage`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L221) | `extern void pdfioFileSetLanguage ( pdfio_file_t * pdf , const char * value ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileSetModificationDate`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L222) | `extern void pdfioFileSetModificationDate ( pdfio_file_t * pdf , time_t value ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileSetPermissions`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L223) | `extern bool pdfioFileSetPermissions ( pdfio_file_t * pdf , pdfio_permission_t permissions , pdfio_encryption_t encryption , const char * owner_password , const char * user_password ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileSetSubject`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L224) | `extern void pdfioFileSetSubject ( pdfio_file_t * pdf , const char * value ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioFileSetTitle`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L225) | `extern void pdfioFileSetTitle ( pdfio_file_t * pdf , const char * value ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioObjClose`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L227) | `extern bool pdfioObjClose ( pdfio_obj_t * obj ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioObjCopy`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L228) | `extern pdfio_obj_t * pdfioObjCopy ( pdfio_file_t * pdf , pdfio_obj_t * srcobj ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioObjCreateStream`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L229) | `extern pdfio_stream_t * pdfioObjCreateStream ( pdfio_obj_t * obj , pdfio_filter_t compression ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioObjGetArray`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L230) | `extern pdfio_array_t * pdfioObjGetArray ( pdfio_obj_t * obj ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioObjGetDict`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L231) | `extern pdfio_dict_t * pdfioObjGetDict ( pdfio_obj_t * obj ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioObjGetGeneration`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L232) | `extern unsigned short pdfioObjGetGeneration ( pdfio_obj_t * obj ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioObjGetLength`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L233) | `extern size_t pdfioObjGetLength ( pdfio_obj_t * obj ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioObjGetName`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L234) | `extern const char * pdfioObjGetName ( pdfio_obj_t * obj ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioObjGetNumber`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L235) | `extern size_t pdfioObjGetNumber ( pdfio_obj_t * obj ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioObjGetSubtype`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L236) | `extern const char * pdfioObjGetSubtype ( pdfio_obj_t * obj ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioObjGetType`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L237) | `extern const char * pdfioObjGetType ( pdfio_obj_t * obj ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioObjOpenStream`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L238) | `extern pdfio_stream_t * pdfioObjOpenStream ( pdfio_obj_t * obj , bool decode ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioPageCopy`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L240) | `extern bool pdfioPageCopy ( pdfio_file_t * pdf , pdfio_obj_t * srcpage ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioPageGetNumStreams`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L241) | `extern size_t pdfioPageGetNumStreams ( pdfio_obj_t * page ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioPageOpenStream`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L242) | `extern pdfio_stream_t * pdfioPageOpenStream ( pdfio_obj_t * page , size_t n , bool decode ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioStreamClose`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L244) | `extern bool pdfioStreamClose ( pdfio_stream_t * st ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioStreamConsume`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L245) | `extern bool pdfioStreamConsume ( pdfio_stream_t * st , size_t bytes ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioStreamGetToken`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L246) | `extern bool pdfioStreamGetToken ( pdfio_stream_t * st , char * buffer , size_t bufsize ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioStreamPeek`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L247) | `extern ssize_t pdfioStreamPeek ( pdfio_stream_t * st , void * buffer , size_t bytes ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioStreamPrintf`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L248) | `extern bool pdfioStreamPrintf ( pdfio_stream_t * st , const char * format , ... ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioStreamPutChar`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L249) | `extern bool pdfioStreamPutChar ( pdfio_stream_t * st , int ch ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioStreamPuts`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L250) | `extern bool pdfioStreamPuts ( pdfio_stream_t * st , const char * s ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioStreamRead`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L251) | `extern ssize_t pdfioStreamRead ( pdfio_stream_t * st , void * buffer , size_t bytes ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioStreamWrite`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L252) | `extern bool pdfioStreamWrite ( pdfio_stream_t * st , const void * buffer , size_t bytes ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioStringCreate`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L254) | `extern char * pdfioStringCreate ( pdfio_file_t * pdf , const char * s ) _PDFIO_PUBLIC` |
| [`document\pdf\pdfioStringCreatef`](../../third_party/lmx_c99_compact/vendor/pdfio/pdfio.h#L255) | `extern char * pdfioStringCreatef ( pdfio_file_t * pdf , const char * format , ... ) _PDFIO_PUBLIC` |

#### `pdfio/ttf.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\pdf\ttfCreate`](../../third_party/lmx_c99_compact/vendor/pdfio/ttf.h#L83) | `extern ttf_t * ttfCreate ( const char * filename , size_t idx , ttf_err_cb_t err_cb , void * err_data )` |
| [`document\pdf\ttfCreateData`](../../third_party/lmx_c99_compact/vendor/pdfio/ttf.h#L84) | `extern ttf_t * ttfCreateData ( const void * data , size_t data_size , size_t idx , ttf_err_cb_t err_cb , void * err_data )` |
| [`document\pdf\ttfDelete`](../../third_party/lmx_c99_compact/vendor/pdfio/ttf.h#L85) | `extern void ttfDelete ( ttf_t * font )` |
| [`document\pdf\ttfGetAscent`](../../third_party/lmx_c99_compact/vendor/pdfio/ttf.h#L86) | `extern int ttfGetAscent ( ttf_t * font )` |
| [`document\pdf\ttfGetBounds`](../../third_party/lmx_c99_compact/vendor/pdfio/ttf.h#L87) | `extern ttf_rect_t * ttfGetBounds ( ttf_t * font , ttf_rect_t * bounds )` |
| [`document\pdf\ttfGetCMap`](../../third_party/lmx_c99_compact/vendor/pdfio/ttf.h#L88) | `extern const int * ttfGetCMap ( ttf_t * font , size_t * num_cmap )` |
| [`document\pdf\ttfGetCapHeight`](../../third_party/lmx_c99_compact/vendor/pdfio/ttf.h#L89) | `extern int ttfGetCapHeight ( ttf_t * font )` |
| [`document\pdf\ttfGetCopyright`](../../third_party/lmx_c99_compact/vendor/pdfio/ttf.h#L90) | `extern const char * ttfGetCopyright ( ttf_t * font )` |
| [`document\pdf\ttfGetDescent`](../../third_party/lmx_c99_compact/vendor/pdfio/ttf.h#L91) | `extern int ttfGetDescent ( ttf_t * font )` |
| [`document\pdf\ttfGetExtents`](../../third_party/lmx_c99_compact/vendor/pdfio/ttf.h#L92) | `extern ttf_rect_t * ttfGetExtents ( ttf_t * font , float size , const char * s , ttf_rect_t * extents )` |
| [`document\pdf\ttfGetFamily`](../../third_party/lmx_c99_compact/vendor/pdfio/ttf.h#L93) | `extern const char * ttfGetFamily ( ttf_t * font )` |
| [`document\pdf\ttfGetItalicAngle`](../../third_party/lmx_c99_compact/vendor/pdfio/ttf.h#L94) | `extern float ttfGetItalicAngle ( ttf_t * font )` |
| [`document\pdf\ttfGetMaxChar`](../../third_party/lmx_c99_compact/vendor/pdfio/ttf.h#L95) | `extern int ttfGetMaxChar ( ttf_t * font )` |
| [`document\pdf\ttfGetMinChar`](../../third_party/lmx_c99_compact/vendor/pdfio/ttf.h#L96) | `extern int ttfGetMinChar ( ttf_t * font )` |
| [`document\pdf\ttfGetNumFonts`](../../third_party/lmx_c99_compact/vendor/pdfio/ttf.h#L97) | `extern size_t ttfGetNumFonts ( ttf_t * font )` |
| [`document\pdf\ttfGetPostScriptName`](../../third_party/lmx_c99_compact/vendor/pdfio/ttf.h#L98) | `extern const char * ttfGetPostScriptName ( ttf_t * font )` |
| [`document\pdf\ttfGetStretch`](../../third_party/lmx_c99_compact/vendor/pdfio/ttf.h#L99) | `extern ttf_stretch_t ttfGetStretch ( ttf_t * font )` |
| [`document\pdf\ttfGetStyle`](../../third_party/lmx_c99_compact/vendor/pdfio/ttf.h#L100) | `extern ttf_style_t ttfGetStyle ( ttf_t * font )` |
| [`document\pdf\ttfGetVersion`](../../third_party/lmx_c99_compact/vendor/pdfio/ttf.h#L101) | `extern const char * ttfGetVersion ( ttf_t * font )` |
| [`document\pdf\ttfGetWeight`](../../third_party/lmx_c99_compact/vendor/pdfio/ttf.h#L103) | `extern ttf_weight_t ttfGetWeight ( ttf_t * font )` |
| [`document\pdf\ttfGetWidth`](../../third_party/lmx_c99_compact/vendor/pdfio/ttf.h#L102) | `extern int ttfGetWidth ( ttf_t * font , int ch )` |
| [`document\pdf\ttfGetXHeight`](../../third_party/lmx_c99_compact/vendor/pdfio/ttf.h#L104) | `extern int ttfGetXHeight ( ttf_t * font )` |
| [`document\pdf\ttfIsFixedPitch`](../../third_party/lmx_c99_compact/vendor/pdfio/ttf.h#L105) | `extern bool ttfIsFixedPitch ( ttf_t * font )` |

[Все группы операторов](../operators.ru.md)
