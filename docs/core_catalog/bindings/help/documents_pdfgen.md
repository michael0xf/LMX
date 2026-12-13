# documents:pdfgen — method reference

Pinned source version: `0.1.0`. License: Unlicense.

<a id="example"></a>
## LMX example · `pdf_width`

Create a PDF document 300 points wide and 200 points high. Leave a 20-point margin on each side.

```lm2
TextWidth:
    const: @document\pdf\pdfgen\struct_pdf_doc: page
    return: float
    run:
        float: width := document\pdf\pdfgen\pdf_width(page)
        return: width - 40.0
```

Subtracting both margins gives a text width of 260 points. The document need not be saved first.

[`pdf_width`](#method-capi_69504dbf1022ce9e)

## Practical examples

- [Build a PDF page containing text](#scenario-more_data_pdfgen_page)

## Function examples

[`pdf_add_bookmark`](#worked-capi_03b8acb9845478f8) · [`pdf_height`](#worked-capi_0664010e65fe2217)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_2c32cb1db1b808a6"></a>
## `pdf_add_barcode`

Add a barcode to the document

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF document to add barcode to |
| `page` | `@struct_pdf_object` | Page to add barcode to (NULL => most recently added page) |
| `code` | `int` | Type of barcode to add (PDF_BARCODE_xxx) |
| `x` | `float` | X offset to put barcode at |
| `y` | `float` | Y offset to put barcode at |
| `width` | `float` | Width of barcode |
| `height` | `float` | Height of barcode |
| `string` | `const: @char` | Barcode contents |
| `colour` | `uint32_t` | Colour to draw barcode |

**LMX result type:** `int`.

```c
int pdf_add_barcode ( struct pdf_doc * pdf , struct pdf_object * page , int code , float x , float y , float width , float height , const char * string , uint32_t colour )
```

**Result:** < 0 on failure, >= 0 on success

**Call shape [`pdf_add_barcode`](../document.lm2#L99898):**

```lm2
document\pdf\pdfgen\pdf_add_barcode(input_pdf input_page input_code input_x input_y input_width input_height input_string input_colour)
```

**C implementation:** [pdfgen.c:2237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-2237)

Source: [pdfgen.h:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-507) · [LMX adapter: document.lm2:99875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99875) · [pdfgen.h:520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-520) · [LMX adapter: document.lm2:99875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99875)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:520 (pdfgen: pdf_add_barcode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-520) · [LMX adapter: document.lm2:99875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99875)


<a id="method-capi_03b8acb9845478f8"></a>
## `pdf_add_bookmark`

Add a bookmark to the document

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF document to add bookmark to |
| `page` | `@struct_pdf_object` | Page to jump to for bookmark (or NULL for the most recently added page) |
| `parent` | `int` | ID of a previously created bookmark that is the parent of this one. -1 if this should be a top-level bookmark. |
| `name` | `const: @char` | String to associate with the bookmark |

**LMX result type:** `int`.

```c
int pdf_add_bookmark ( struct pdf_doc * pdf , struct pdf_object * page , int parent , const char * name )
```

**Result:** < 0 on failure, new bookmark id on success

**Call shape [`pdf_add_bookmark`](../document.lm2#L99870):**

```lm2
document\pdf\pdfgen\pdf_add_bookmark(input_pdf input_page input_parent input_name)
```

<a id="worked-capi_03b8acb9845478f8"></a>
**LMX example · `pdf_add_bookmark`**

Compare the result of `pdf_add_bookmark` with a reference value `expected` of the same type.

```lm2
int: observed := document\pdf\pdfgen\pdf_add_bookmark(pdf page parent name)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [pdfgen.c:1179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1179)

Source: [pdfgen.h:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-486) · [LMX adapter: document.lm2:99856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99856) · [pdfgen.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-496) · [LMX adapter: document.lm2:99856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99856)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:496 (pdfgen: pdf_add_bookmark)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-496) · [LMX adapter: document.lm2:99856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99856)


<a id="method-capi_b30090617c8d9753"></a>
## `pdf_add_circle`

Add a circle to the document

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF document to add to |
| `page` | `@struct_pdf_object` | Page to add object to (NULL => most recently added page) |
| `x` | `float` | X offset of the center of the circle |
| `y` | `float` | Y offset of the center of the circle |
| `radius` | `float` | Radius of the circle |
| `width` | `float` | Width of the circle outline stroke |
| `colour` | `uint32_t` | Colour to draw the circle outline stroke |
| `fill_colour` | `uint32_t` | Colour to fill the circle |

**LMX result type:** `int`.

```c
int pdf_add_circle ( struct pdf_doc * pdf , struct pdf_object * page , float x , float y , float radius , float width , uint32_t colour , uint32_t fill_colour )
```

**Result:** 0 on success, < 0 on failure

**Call shape [`pdf_add_circle`](../document.lm2#L99851):**

```lm2
document\pdf\pdfgen\pdf_add_circle(input_pdf input_page input_x input_y input_radius input_width input_colour input_fill_colour)
```

**C implementation:** [pdfgen.c:1948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1948)

Source: [pdfgen.h:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-408) · [LMX adapter: document.lm2:99830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99830) · [pdfgen.h:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-420) · [LMX adapter: document.lm2:99830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99830)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:420 (pdfgen: pdf_add_circle)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-420) · [LMX adapter: document.lm2:99830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99830)


<a id="method-capi_1a17667a1f85af20"></a>
## `pdf_add_cubic_bezier`

Add a cubic bezier curve to the document

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF document to add to |
| `page` | `@struct_pdf_object` | Page to add object to (NULL => most recently added page) |
| `x1` | `float` | X offset of the initial point of the curve |
| `y1` | `float` | Y offset of the initial point of the curve |
| `x2` | `float` | X offset of the final point of the curve |
| `y2` | `float` | Y offset of the final point of the curve |
| `xq1` | `float` | X offset of the first control point of the curve |
| `yq1` | `float` | Y offset of the first control point of the curve |
| `xq2` | `float` | X offset of the second control of the curve |
| `yq2` | `float` | Y offset of the second control of the curve |
| `width` | `float` | Width of the curve |
| `colour` | `uint32_t` | Colour to draw the curve |

**LMX result type:** `int`.

```c
int pdf_add_cubic_bezier ( struct pdf_doc * pdf , struct pdf_object * page , float x1 , float y1 , float x2 , float y2 , float xq1 , float yq1 , float xq2 , float yq2 , float width , uint32_t colour )
```

**Result:** 0 on success, < 0 on failure

**Call shape [`pdf_add_cubic_bezier`](../document.lm2#L99624):**

```lm2
document\pdf\pdfgen\pdf_add_cubic_bezier(input_pdf input_page input_x1 input_y1 input_x2 input_y2 input_xq1 input_yq1 input_xq2 input_yq2 input_width input_colour)
```

**C implementation:** [pdfgen.c:1805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1805)

Source: [pdfgen.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-335) · [LMX adapter: document.lm2:99595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99595) · [pdfgen.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-351) · [LMX adapter: document.lm2:99595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99595)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:351 (pdfgen: pdf_add_cubic_bezier)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-351) · [LMX adapter: document.lm2:99595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99595)


<a id="method-capi_ca42ffc3b9d6c9a9"></a>
## `pdf_add_custom_path`

Add a custom path to the document

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF document to add to |
| `page` | `@struct_pdf_object` | Page to add object to (NULL => most recently added page) |
| `operations` | `@struct_pdf_path_operation` | Array of drawing operations |
| `operation_count` | `int` | The number of operations |
| `stroke_width` | `float` | Width of the stroke |
| `stroke_colour` | `uint32_t` | Colour to stroke the curve |
| `fill_colour` | `uint32_t` | Colour to fill the path |

**LMX result type:** `int`.

```c
int pdf_add_custom_path ( struct pdf_doc * pdf , struct pdf_object * page , struct pdf_path_operation * operations , int operation_count , float stroke_width , uint32_t stroke_colour , uint32_t fill_colour )
```

**Result:** 0 on success, < 0 on failure

**Call shape [`pdf_add_custom_path`](../document.lm2#L99922):**

```lm2
document\pdf\pdfgen\pdf_add_custom_path(input_pdf input_page input_operations input_operation_count input_stroke_width input_stroke_colour input_fill_colour)
```

**C implementation:** [pdfgen.c:1840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1840)

Source: [pdfgen.h:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-375) · [LMX adapter: document.lm2:99903](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99903) · [pdfgen.h:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-386) · [LMX adapter: document.lm2:99903](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99903)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:386 (pdfgen: pdf_add_custom_path)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-386) · [LMX adapter: document.lm2:99903](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99903)


<a id="method-capi_f413221b3703a0f5"></a>
## `pdf_add_ellipse`

Add an ellipse to the document

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF document to add to |
| `page` | `@struct_pdf_object` | Page to add object to (NULL => most recently added page) |
| `x` | `float` | X offset of the center of the ellipse |
| `y` | `float` | Y offset of the center of the ellipse |
| `xradius` | `float` | Radius of the ellipse in the X axis |
| `yradius` | `float` | Radius of the ellipse in the Y axis |
| `width` | `float` | Width of the ellipse outline stroke |
| `colour` | `uint32_t` | Colour to draw the ellipse outline stroke |
| `fill_colour` | `uint32_t` | Colour to fill the ellipse |

**LMX result type:** `int`.

```c
int pdf_add_ellipse ( struct pdf_doc * pdf , struct pdf_object * page , float x , float y , float xradius , float yradius , float width , uint32_t colour , uint32_t fill_colour )
```

**Result:** 0 on success, < 0 on failure

**Call shape [`pdf_add_ellipse`](../document.lm2#L99678):**

```lm2
document\pdf\pdfgen\pdf_add_ellipse(input_pdf input_page input_x input_y input_xradius input_yradius input_width input_colour input_fill_colour)
```

**C implementation:** [pdfgen.c:1899](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1899)

Source: [pdfgen.h:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-391) · [LMX adapter: document.lm2:99655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99655) · [pdfgen.h:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-404) · [LMX adapter: document.lm2:99655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99655)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:404 (pdfgen: pdf_add_ellipse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-404) · [LMX adapter: document.lm2:99655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99655)


<a id="method-capi_75e90b0934ed70ed"></a>
## `pdf_add_filled_polygon`

Add a filled polygon to the document

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF document to add to |
| `page` | `@struct_pdf_object` | Page to add object to (NULL => most recently added page) |
| `x` | `@[]float` | array of X offsets of points comprising the polygon |
| `y` | `@[]float` | array of Y offsets of points comprising the polygon |
| `count` | `int` | Number of points comprising the polygon |
| `border_width` | `float` | Width of polygon border |
| `colour` | `uint32_t` | Colour to draw the polygon |

**LMX result type:** `int`.

```c
int pdf_add_filled_polygon ( struct pdf_doc * pdf , struct pdf_object * page , float x [ ] , float y [ ] , int count , float border_width , uint32_t colour )
```

**Result:** 0 on success, < 0 on failure

**Call shape [`pdf_add_filled_polygon`](../document.lm2#L99559):**

```lm2
document\pdf\pdfgen\pdf_add_filled_polygon(input_pdf input_page input_x input_y input_count input_border_width input_colour)
```

**C implementation:** [pdfgen.c:2013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-2013)

Source: [pdfgen.h:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-471) · [LMX adapter: document.lm2:99540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99540) · [pdfgen.h:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-482) · [LMX adapter: document.lm2:99540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99540)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:482 (pdfgen: pdf_add_filled_polygon)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-482) · [LMX adapter: document.lm2:99540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99540)


<a id="method-capi_b2271a8e19431571"></a>
## `pdf_add_filled_rectangle`

Add a filled rectangle to the document

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF document to add to |
| `page` | `@struct_pdf_object` | Page to add object to (NULL => most recently added page) |
| `x` | `float` | X offset to start rectangle at |
| `y` | `float` | Y offset to start rectangle at |
| `width` | `float` | Width of rectangle |
| `height` | `float` | Height of rectangle |
| `border_width` | `float` | Width of rectangle border |
| `colour` | `uint32_t` | Colour to draw the rectangle |

**LMX result type:** `int`.

```c
int pdf_add_filled_rectangle ( struct pdf_doc * pdf , struct pdf_object * page , float x , float y , float width , float height , float border_width , uint32_t colour )
```

**Result:** 0 on success, < 0 on failure

**Call shape [`pdf_add_filled_rectangle`](../document.lm2#L99811):**

```lm2
document\pdf\pdfgen\pdf_add_filled_rectangle(input_pdf input_page input_x input_y input_width input_height input_border_width input_colour)
```

**C implementation:** [pdfgen.c:1974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1974)

Source: [pdfgen.h:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-440) · [LMX adapter: document.lm2:99790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99790) · [pdfgen.h:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-452) · [LMX adapter: document.lm2:99790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99790)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:452 (pdfgen: pdf_add_filled_rectangle)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-452) · [LMX adapter: document.lm2:99790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99790)


<a id="method-capi_36152f0243ee3de4"></a>
## `pdf_add_image_data`

Add image data as an image to the document. Image data must be one of: JPEG, PNG, PPM or BMP formats

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF document to add image to |
| `page` | `@struct_pdf_object` | Page to add image to (NULL => most recently added page) |
| `x` | `float` | X offset to put image at |
| `y` | `float` | Y offset to put image at |
| `display_width` | `float` | Displayed width of image |
| `display_height` | `float` | Displayed height of image |
| `data` | `const: @uint8_t` | Image data bytes |
| `len` | `size_t` | Length of data |

**LMX result type:** `int`.

```c
int pdf_add_image_data ( struct pdf_doc * pdf , struct pdf_object * page , float x , float y , float display_width , float display_height , const uint8_t * data , size_t len )
```

**Result:** < 0 on failure, >= 0 on success

**Call shape [`pdf_add_image_data`](../document.lm2#L99650):**

```lm2
document\pdf\pdfgen\pdf_add_image_data(input_pdf input_page input_x input_y input_display_width input_display_height input_data input_len)
```

**C implementation:** [pdfgen.c:2803](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-2803)

Source: [pdfgen.h:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-524) · [LMX adapter: document.lm2:99629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99629) · [pdfgen.h:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-537) · [LMX adapter: document.lm2:99629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99629)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:537 (pdfgen: pdf_add_image_data)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-537) · [LMX adapter: document.lm2:99629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99629)


<a id="method-capi_6f284dd1c94adb4f"></a>
## `pdf_add_image_file`

Add an image file as an image to the document. Support image formats: JPEG, PNG, BMP & PPM

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF document to add bookmark to |
| `page` | `@struct_pdf_object` | Page to add BMP to (NULL => most recently added page) |
| `x` | `float` | X offset to put BMP at |
| `y` | `float` | Y offset to put BMP at |
| `display_width` | `float` | Displayed width of image |
| `display_height` | `float` | Displayed height of image |
| `image_filename` | `const: @char` | Filename of image file to display |

**LMX result type:** `int`.

```c
int pdf_add_image_file ( struct pdf_doc * pdf , struct pdf_object * page , float x , float y , float display_width , float display_height , const char * image_filename )
```

**Result:** < 0 on failure, >= 0 on success

**Call shape [`pdf_add_image_file`](../document.lm2#L99760):**

```lm2
document\pdf\pdfgen\pdf_add_image_file(input_pdf input_page input_x input_y input_display_width input_display_height input_image_filename)
```

**C implementation:** [pdfgen.c:2829](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-2829)

Source: [pdfgen.h:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-558) · [LMX adapter: document.lm2:99741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99741) · [pdfgen.h:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-570) · [LMX adapter: document.lm2:99741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99741)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:570 (pdfgen: pdf_add_image_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-570) · [LMX adapter: document.lm2:99741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99741)


<a id="method-capi_02378b6a48c3d7be"></a>
## `pdf_add_line`

Add a line to the document

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF document to add to |
| `page` | `@struct_pdf_object` | Page to add object to (NULL => most recently added page) |
| `x1` | `float` | X offset of start of line |
| `y1` | `float` | Y offset of start of line |
| `x2` | `float` | X offset of end of line |
| `y2` | `float` | Y offset of end of line |
| `width` | `float` | Width of the line |
| `colour` | `uint32_t` | Colour to draw the line |

**LMX result type:** `int`.

```c
int pdf_add_line ( struct pdf_doc * pdf , struct pdf_object * page , float x1 , float y1 , float x2 , float y2 , float width , uint32_t colour )
```

**Result:** 0 on success, < 0 on failure

**Call shape [`pdf_add_line`](../document.lm2#L99786):**

```lm2
document\pdf\pdfgen\pdf_add_line(input_pdf input_page input_x1 input_y1 input_x2 input_y2 input_width input_colour)
```

**C implementation:** [pdfgen.c:1786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1786)

Source: [pdfgen.h:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-320) · [LMX adapter: document.lm2:99765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99765) · [pdfgen.h:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-332) · [LMX adapter: document.lm2:99765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99765)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:332 (pdfgen: pdf_add_line)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-332) · [LMX adapter: document.lm2:99765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99765)


<a id="method-capi_989a3135dd634eb5"></a>
## `pdf_add_polygon`

Add an outline polygon to the document

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF document to add to |
| `page` | `@struct_pdf_object` | Page to add object to (NULL => most recently added page) |
| `x` | `@[]float` | array of X offsets for points comprising the polygon |
| `y` | `@[]float` | array of Y offsets for points comprising the polygon |
| `count` | `int` | Number of points comprising the polygon |
| `border_width` | `float` | Width of polygon border |
| `colour` | `uint32_t` | Colour to draw the polygon |

**LMX result type:** `int`.

```c
int pdf_add_polygon ( struct pdf_doc * pdf , struct pdf_object * page , float x [ ] , float y [ ] , int count , float border_width , uint32_t colour )
```

**Result:** 0 on success, < 0 on failure

**Call shape [`pdf_add_polygon`](../document.lm2#L99572):**

```lm2
document\pdf\pdfgen\pdf_add_polygon(input_pdf input_page input_x input_y input_count input_border_width input_colour)
```

**C implementation:** [pdfgen.c:1992](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1992)

Source: [pdfgen.h:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-456) · [LMX adapter: document.lm2:99540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99540) · [pdfgen.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-467) · [LMX adapter: document.lm2:99540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99540)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:467 (pdfgen: pdf_add_polygon)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-467) · [LMX adapter: document.lm2:99540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99540)


<a id="method-capi_7c342e1cfffe64f3"></a>
## `pdf_add_quadratic_bezier`

Add a quadratic bezier curve to the document

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF document to add to |
| `page` | `@struct_pdf_object` | Page to add object to (NULL => most recently added page) |
| `x1` | `float` | X offset of the initial point of the curve |
| `y1` | `float` | Y offset of the initial point of the curve |
| `x2` | `float` | X offset of the final point of the curve |
| `y2` | `float` | Y offset of the final point of the curve |
| `xq1` | `float` | X offset of the control point of the curve |
| `yq1` | `float` | Y offset of the control point of the curve |
| `width` | `float` | Width of the curve |
| `colour` | `uint32_t` | Colour to draw the curve |

**LMX result type:** `int`.

```c
int pdf_add_quadratic_bezier ( struct pdf_doc * pdf , struct pdf_object * page , float x1 , float y1 , float x2 , float y2 , float xq1 , float yq1 , float width , uint32_t colour )
```

**Result:** 0 on success, < 0 on failure

**Call shape [`pdf_add_quadratic_bezier`](../document.lm2#L99708):**

```lm2
document\pdf\pdfgen\pdf_add_quadratic_bezier(input_pdf input_page input_x1 input_y1 input_x2 input_y2 input_xq1 input_yq1 input_width input_colour)
```

**C implementation:** [pdfgen.c:1827](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1827)

Source: [pdfgen.h:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-356) · [LMX adapter: document.lm2:99683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99683) · [pdfgen.h:370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-370) · [LMX adapter: document.lm2:99683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99683)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:370 (pdfgen: pdf_add_quadratic_bezier)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-370) · [LMX adapter: document.lm2:99683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99683)


<a id="method-capi_0fc9f8b49fc9e63b"></a>
## `pdf_add_rectangle`

Add an outline rectangle to the document

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF document to add to |
| `page` | `@struct_pdf_object` | Page to add object to (NULL => most recently added page) |
| `x` | `float` | X offset to start rectangle at |
| `y` | `float` | Y offset to start rectangle at |
| `width` | `float` | Width of rectangle |
| `height` | `float` | Height of rectangle |
| `border_width` | `float` | Width of rectangle border |
| `colour` | `uint32_t` | Colour to draw the rectangle |

**LMX result type:** `int`.

```c
int pdf_add_rectangle ( struct pdf_doc * pdf , struct pdf_object * page , float x , float y , float width , float height , float border_width , uint32_t colour )
```

**Result:** 0 on success, < 0 on failure

**Call shape [`pdf_add_rectangle`](../document.lm2#L99825):**

```lm2
document\pdf\pdfgen\pdf_add_rectangle(input_pdf input_page input_x input_y input_width input_height input_border_width input_colour)
```

**C implementation:** [pdfgen.c:1956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1956)

Source: [pdfgen.h:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-424) · [LMX adapter: document.lm2:99790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99790) · [pdfgen.h:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-436) · [LMX adapter: document.lm2:99790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99790)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:436 (pdfgen: pdf_add_rectangle)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-436) · [LMX adapter: document.lm2:99790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99790)


<a id="method-capi_61b9e555f702f33d"></a>
## `pdf_add_rgb24`

Add a raw 24 bit per pixel RGB buffer as an image to the document

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF document to add image to |
| `page` | `@struct_pdf_object` | Page to add image to (NULL => most recently added page) |
| `x` | `float` | X offset to put image at |
| `y` | `float` | Y offset to put image at |
| `display_width` | `float` | Displayed width of image |
| `display_height` | `float` | Displayed height of image |
| `data` | `const: @uint8_t` | RGB data to add |
| `width` | `uint` | width of image in pixels |
| `height` | `uint` | height of image in pixels |

**LMX result type:** `int`.

```c
int pdf_add_rgb24 ( struct pdf_doc * pdf , struct pdf_object * page , float x , float y , float display_width , float display_height , const uint8_t * data , unsigned width , unsigned height )
```

**Result:** < 0 on failure, >= 0 on success

**Call shape [`pdf_add_rgb24`](../document.lm2#L99736):**

```lm2
document\pdf\pdfgen\pdf_add_rgb24(input_pdf input_page input_x input_y input_display_width input_display_height input_data input_width input_height)
```

**C implementation:** [pdfgen.c:2502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-2502)

Source: [pdfgen.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-541) · [LMX adapter: document.lm2:99713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99713) · [pdfgen.h:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-554) · [LMX adapter: document.lm2:99713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99713)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:554 (pdfgen: pdf_add_rgb24)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-554) · [LMX adapter: document.lm2:99713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99713)


<a id="method-capi_030ad8ee2780a076"></a>
## `pdf_add_text`

Add a text string to the document

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF document to add to |
| `page` | `@struct_pdf_object` | Page to add object to (NULL => most recently added page) |
| `text` | `const: @char` | String to display |
| `size` | `float` | Point size of the font |
| `xoff` | `float` | X location to put it in |
| `yoff` | `float` | Y location to put it in |
| `colour` | `uint32_t` | Colour to draw the text |

**LMX result type:** `int`.

```c
int pdf_add_text ( struct pdf_doc * pdf , struct pdf_object * page , const char * text , float size , float xoff , float yoff , uint32_t colour )
```

**Result:** 0 on success, < 0 on failure

**Call shape [`pdf_add_text`](../document.lm2#L99535):**

```lm2
document\pdf\pdfgen\pdf_add_text(input_pdf input_page input_text input_size input_xoff input_yoff input_colour)
```

**C implementation:** [pdfgen.c:1338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1338)

Source: [pdfgen.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-285) · [LMX adapter: document.lm2:99516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99516) · [pdfgen.h:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-296) · [LMX adapter: document.lm2:99516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99516)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:296 (pdfgen: pdf_add_text)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-296) · [LMX adapter: document.lm2:99516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99516)


<a id="method-capi_8fc3a9675c1fc27c"></a>
## `pdf_add_text_wrap`

Add a text string to the document, making it wrap if it is too long

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF document to add to |
| `page` | `@struct_pdf_object` | Page to add object to (NULL => most recently added page) |
| `text` | `const: @char` | String to display |
| `size` | `float` | Point size of the font |
| `xoff` | `float` | X location to put it in |
| `yoff` | `float` | Y location to put it in |
| `colour` | `uint32_t` | Colour to draw the text |
| `wrap_width` | `float` | Width at which to wrap the text |
| `align` | `int` | Text alignment (see PDF_ALIGN_xxx) |
| `height` | `@float` | Store the final height of the wrapped text here (optional) |

**LMX result type:** `int`.

```c
int pdf_add_text_wrap ( struct pdf_doc * pdf , struct pdf_object * page , const char * text , float size , float xoff , float yoff , uint32_t colour , float wrap_width , int align , float * height )
```

**Result:** < 0 on failure, >= 0 on success

**Call shape [`pdf_add_text_wrap`](../document.lm2#L99511):**

```lm2
document\pdf\pdfgen\pdf_add_text_wrap(input_pdf input_page input_text input_size input_xoff input_yoff input_colour input_wrap_width input_align input_height)
```

**C implementation:** [pdfgen.c:1675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1675)

Source: [pdfgen.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-300) · [LMX adapter: document.lm2:99486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99486) · [pdfgen.h:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-315) · [LMX adapter: document.lm2:99486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99486)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:315 (pdfgen: pdf_add_text_wrap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-315) · [LMX adapter: document.lm2:99486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99486)


<a id="method-capi_268c763fd31be329"></a>
## `pdf_append_page`

Add a new page to the given pdf

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF document to append page to |

**LMX result type:** `@struct_pdf_object`.

```c
struct pdf_object * pdf_append_page ( struct pdf_doc * pdf )
```

**Result:** new page object

**Call shape [`pdf_append_page`](../document.lm2#L99953):**

```lm2
document\pdf\pdfgen\pdf_append_page(input_pdf)
```

**C implementation:** [pdfgen.c:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-816)

Source: [pdfgen.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-251) · [LMX adapter: document.lm2:99946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99946) · [pdfgen.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-256) · [LMX adapter: document.lm2:99946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99946)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:256 (pdfgen: pdf_append_page)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-256) · [LMX adapter: document.lm2:99946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99946)


<a id="method-capi_b1892ab295be00ea"></a>
## `pdf_clear_err`

Acknowledge an outstanding pdf error

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | pdf document to clear the error message from |

```c
void pdf_clear_err ( struct pdf_doc * pdf )
```

**Native result:** `void`.

**Call shape [`pdf_clear_err`](../document.lm2#L99962):**

```lm2
document\pdf\pdfgen\pdf_clear_err(input_pdf)
```

**C implementation:** [pdfgen.c:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-574)

Source: [pdfgen.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-199) · [LMX adapter: document.lm2:99957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99957) · [pdfgen.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-203) · [LMX adapter: document.lm2:99957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99957)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:203 (pdfgen: pdf_clear_err)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-203) · [LMX adapter: document.lm2:99957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99957)


<a id="method-capi_500e16312f328667"></a>
## `pdf_create`

Create a new PDF object, with the given page width/height

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `width` | `float` | Width of the page |
| `height` | `float` | Height of the page |
| `info` | `const: @struct_pdf_info` | Optional information to be put into the PDF header |

**LMX result type:** `@struct_pdf_doc`.

```c
struct pdf_doc * pdf_create ( float width , float height , const struct pdf_info * info )
```

**Result:** PDF document object, or NULL on failure

**Call shape [`pdf_create`](../document.lm2#L99401):**

```lm2
document\pdf\pdfgen\pdf_create(input_width input_height input_info)
```

**C implementation:** [pdfgen.c:686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-686)

Source: [pdfgen.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-174) · [LMX adapter: document.lm2:99390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99390) · [pdfgen.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-182) · [LMX adapter: document.lm2:99390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99390)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:182 (pdfgen: pdf_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-182) · [LMX adapter: document.lm2:99390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99390)

<a id="scenario-more_data_pdfgen_page"></a>
**Build a PDF page containing text**

Create a page measuring 200 by 100 points and place Hello in Courier. A PDF point is 1/72 inch; measure the text with the same font.

```lm3
include: "../bindings/document.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/documents_pdfgen.lm2"

PdfgenPage:
    return: int
    run:
        @document\pdf\pdfgen\struct_pdf_doc: pdfDocument := document\pdf\pdf_create(200, 100, 0)
        float: width
        [5]char: signature
        @Standard\File: file := Standard\tmpfile()
        Standard\assert(pdfDocument != 0 && file != 0)
        Standard\assert(document\pdf\pdf_set_font(pdfDocument, "Courier") = 0)
        @document\pdf\pdfgen\struct_pdf_object: page := document\pdf\pdf_append_page(pdfDocument)
        Standard\assert(page != 0)
        Standard\assert(document\pdf\pdf_add_text(pdfDocument, page, "Hello", 10, 20, 50, PdfgenNative\PDF_BLACK()) = 0)
        Standard\assert(document\pdf\pdf_get_font_text_width(pdfDocument, "Courier", "Hello", 10, @width) = 0 && width > 29.95 && width < 29.97)
        Standard\assert(document\pdf\pdf_save_file(pdfDocument, file) = 0)
        Standard\rewind(file)
        Standard\assert(Standard\fread(@signature[0], 1, 5, file) = 5 && Standard\memcmp(@signature[0], "%PDF-", 5) = 0)
        Standard\assert(Standard\fclose(file) = 0)
        document\pdf\pdf_destroy(pdfDocument)
        Standard\puts("PDF page: 200 x 100; text width: 29.96")
        return: 0
```

At font size 10, the computed width of Hello is about 29.96 points. The saved stream starts with %PDF-; close the file and release the document after checking it.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_pdfgen_page.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_pdfgen_page.lm3&lang=en&ref=main#line-1)


<a id="method-capi_3c5cd83b84fc9838"></a>
## `pdf_destroy`

Destroy the pdf object, and all of its associated memory

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF document to clean up |

```c
void pdf_destroy ( struct pdf_doc * pdf )
```

**Native result:** `void`.

**Call shape [`pdf_destroy`](../document.lm2#L99968):**

```lm2
document\pdf\pdfgen\pdf_destroy(input_pdf)
```

**C implementation:** [pdfgen.c:763](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-763)

Source: [pdfgen.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-185) · [LMX adapter: document.lm2:99957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99957) · [pdfgen.h:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-189) · [LMX adapter: document.lm2:99957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99957)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:189 (pdfgen: pdf_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-189) · [LMX adapter: document.lm2:99957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99957)


<a id="method-capi_fd5d2c46593ba029"></a>
## `pdf_get_err`

Retrieve the error message if any operation fails

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `const: @struct_pdf_doc` | pdf document to retrieve error message from |
| `errval` | `@int` | optional pointer to an integer to be set to the error code |

**LMX result type:** `const: @char`.

```c
const char * pdf_get_err ( const struct pdf_doc * pdf , int * errval )
```

**Result:** NULL if no error message, string description of error otherwise

**Call shape [`pdf_get_err`](../document.lm2#L99415):**

```lm2
document\pdf\pdfgen\pdf_get_err(input_pdf input_errval)
```

**C implementation:** [pdfgen.c:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-563)

Source: [pdfgen.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-191) · [LMX adapter: document.lm2:99406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99406) · [pdfgen.h:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-197) · [LMX adapter: document.lm2:99406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99406)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:197 (pdfgen: pdf_get_err)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-197) · [LMX adapter: document.lm2:99406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99406)


<a id="method-capi_c6041e80ea268b49"></a>
## `pdf_get_font_text_width`

Calculate the width of a given string in the current font

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF document |
| `font_name` | `const: @char` | Name of the font to get the width of. This must be one of the standard PDF fonts: Courier, Courier-Bold, Courier-BoldOblique, Courier-Oblique, Helvetica, Helvetica-Bold, Helvetica-BoldOblique, Helvetica-Oblique, Times-Roman, Times-Bold, Times-Italic, Times-BoldItalic, Symbol or ZapfDingbats |
| `text` | `const: @char` | Text to determine width of |
| `size` | `float` | Size of the text, in points |
| `text_width` | `@float` | area to store calculated width in |

**LMX result type:** `int`.

```c
int pdf_get_font_text_width ( struct pdf_doc * pdf , const char * font_name , const char * text , float size , float * text_width )
```

**Result:** < 0 on failure, 0 on success

**Call shape [`pdf_get_font_text_width`](../document.lm2#L99467):**

```lm2
document\pdf\pdfgen\pdf_get_font_text_width(input_pdf input_font_name input_text input_size input_text_width)
```

**C implementation:** [pdfgen.c:1654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1654)

Source: [pdfgen.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-220) · [LMX adapter: document.lm2:99450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99450) · [pdfgen.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-234) · [LMX adapter: document.lm2:99450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99450)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:234 (pdfgen: pdf_get_font_text_width)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-234) · [LMX adapter: document.lm2:99450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99450)


<a id="method-capi_0664010e65fe2217"></a>
## `pdf_height`

Retrieves a PDF document height

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `const: @struct_pdf_doc` | PDF document to get height of |

**LMX result type:** `float`.

```c
float pdf_height ( const struct pdf_doc * pdf )
```

**Result:** height of PDF document (in points)

**Call shape [`pdf_height`](../document.lm2#L99934):**

```lm2
document\pdf\pdfgen\pdf_height(input_pdf)
```

<a id="worked-capi_0664010e65fe2217"></a>
**LMX example · `pdf_height`**

Measure how far the result of `pdf_height` lies from `reference`.

```lm2
float: observed := document\pdf\pdfgen\pdf_height(pdf)
float: difference := observed - reference
```

The sign gives the direction. For 2.5 and 2 the difference is 0.5.

**C implementation:** [pdfgen.c:758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-758)

Source: [pdfgen.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-237) · [LMX adapter: document.lm2:99927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99927) · [pdfgen.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-242) · [LMX adapter: document.lm2:99927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99927)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:242 (pdfgen: pdf_height)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-242) · [LMX adapter: document.lm2:99927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99927)


<a id="method-capi_6c560ee1679af1ca"></a>
## `pdf_page_set_size`

Adjust the width/height of a specific page

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF document that the page belongs to |
| `page` | `@struct_pdf_object` | object returned from `pdf_append_page` |
| `width` | `float` | Width of the page in points |
| `height` | `float` | Height of the page in points |

**LMX result type:** `int`.

```c
int pdf_page_set_size ( struct pdf_doc * pdf , struct pdf_object * page , float width , float height )
```

**Result:** < 0 on failure, 0 on success

**Call shape [`pdf_page_set_size`](../document.lm2#L99590):**

```lm2
document\pdf\pdfgen\pdf_page_set_size(input_pdf input_page input_width input_height)
```

**C implementation:** [pdfgen.c:831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-831)

Source: [pdfgen.h:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-258) · [LMX adapter: document.lm2:99577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99577) · [pdfgen.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-266) · [LMX adapter: document.lm2:99577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99577)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:266 (pdfgen: pdf_page_set_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-266) · [LMX adapter: document.lm2:99577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99577)


<a id="method-capi_eb75225f4319609c"></a>
## `pdf_save`

Save the given pdf document to the supplied filename.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF document to save |
| `filename` | `const: @char` | Name of the file to store the PDF into (NULL for stdout) |

**LMX result type:** `int`.

```c
int pdf_save ( struct pdf_doc * pdf , const char * filename )
```

**Result:** < 0 on failure, >= 0 on success

**Call shape [`pdf_save`](../document.lm2#L99429):**

```lm2
document\pdf\pdfgen\pdf_save(input_pdf input_filename)
```

**C implementation:** [pdfgen.c:1130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1130)

Source: [pdfgen.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-269) · [LMX adapter: document.lm2:99420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99420) · [pdfgen.h:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-275) · [LMX adapter: document.lm2:99420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99420)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:275 (pdfgen: pdf_save)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-275) · [LMX adapter: document.lm2:99420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99420)


<a id="method-capi_0d0fae05dbd2b55f"></a>
## `pdf_save_file`

Save the given pdf document to the given FILE output

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF document to save |
| `fp` | `@FILE` | FILE pointer to store the data into (must be writable) |

**LMX result type:** `int`.

```c
int pdf_save_file ( struct pdf_doc * pdf , FILE * fp )
```

**Result:** < 0 on failure, >= 0 on success

**Call shape [`pdf_save_file`](../document.lm2#L99481):**

```lm2
document\pdf\pdfgen\pdf_save_file(input_pdf input_fp)
```

**C implementation:** [pdfgen.c:1080](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1080)

Source: [pdfgen.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-277) · [LMX adapter: document.lm2:99472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99472) · [pdfgen.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-283) · [LMX adapter: document.lm2:99472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99472)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:283 (pdfgen: pdf_save_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-283) · [LMX adapter: document.lm2:99472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99472)


<a id="method-capi_5281e01e5fb4f699"></a>
## `pdf_set_font`

Sets the font to use for text objects. Default value is Times-Roman if this function is not called.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@struct_pdf_doc` | PDF document to update font on |
| `font` | `const: @char` | New font to use. This must be one of the standard PDF fonts: Courier, Courier-Bold, Courier-BoldOblique, Courier-Oblique, Helvetica, Helvetica-Bold, Helvetica-BoldOblique, Helvetica-Oblique, Times-Roman, Times-Bold, Times-Italic, Times-BoldItalic, Symbol or ZapfDingbats |

**LMX result type:** `int`.

```c
int pdf_set_font ( struct pdf_doc * pdf , const char * font )
```

**Result:** < 0 on failure, 0 on success

**Call shape [`pdf_set_font`](../document.lm2#L99445):**

```lm2
document\pdf\pdfgen\pdf_set_font(input_pdf input_font)
```

<details>
<summary>Details from the library documentation</summary>

Sets the font to use for text objects. Default value is Times-Roman if this function is not called.

Note: The font selection should be done before text is output, and will remain until pdf_set_font is called again.

</details>

**C implementation:** [pdfgen.c:789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-789)

Source: [pdfgen.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-205) · [LMX adapter: document.lm2:99433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99433) · [pdfgen.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-218) · [LMX adapter: document.lm2:99433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99433)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:218 (pdfgen: pdf_set_font)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-218) · [LMX adapter: document.lm2:99433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99433)


<a id="method-capi_69504dbf1022ce9e"></a>
## `pdf_width`

Retrieves a PDF document width

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `const: @struct_pdf_doc` | PDF document to get width of |

**LMX result type:** `float`.

```c
float pdf_width ( const struct pdf_doc * pdf )
```

**Result:** width of PDF document (in points)

**Call shape [`pdf_width`](../document.lm2#L99941):**

```lm2
document\pdf\pdfgen\pdf_width(input_pdf)
```

**C implementation:** [pdfgen.c:753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-753)

Source: [pdfgen.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-244) · [LMX adapter: document.lm2:99927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99927) · [pdfgen.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-249) · [LMX adapter: document.lm2:99927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99927)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:249 (pdfgen: pdf_width)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-249) · [LMX adapter: document.lm2:99927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99927)
