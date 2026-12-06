# documents:pdfgen — method reference

Pinned source version: `0.1.0`. License: Unlicense.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_2c32cb1db1b808a6"></a>
## `pdf_add_barcode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `struct pdf_doc *` | PDF document to add barcode to |
| `page` | `struct pdf_object *` | Page to add barcode to (NULL => most recently added page) |
| `code` | `int` | Type of barcode to add (PDF_BARCODE_xxx) |
| `x` | `float` | X offset to put barcode at |
| `y` | `float` | Y offset to put barcode at |
| `width` | `float` | Width of barcode |
| `height` | `float` | Height of barcode |
| `string` | `const char *` | Barcode contents |
| `colour` | `uint32_t` | Colour to draw barcode |

```c
int pdf_add_barcode ( struct pdf_doc * pdf , struct pdf_object * page , int code , float x , float y , float width , float height , const char * string , uint32_t colour )
```

Add a barcode to the document

**Result:** < 0 on failure, >= 0 on success

**Call shape:**

```lm2
document\pdf\pdfgen\pdf_add_barcode(pdf := input_pdf; page := input_page; code := input_code; x := input_x; y := input_y; width := input_width; height := input_height; string := input_string; colour := input_colour)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfgen.h:507](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L507) · [pdfgen.h:520](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L520)


<a id="method-capi_03b8acb9845478f8"></a>
## `pdf_add_bookmark`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `struct pdf_doc *` | PDF document to add bookmark to |
| `page` | `struct pdf_object *` | Page to jump to for bookmark (or NULL for the most recently added page) |
| `parent` | `int` | ID of a previously created bookmark that is the parent of this one. -1 if this should be a top-level bookmark. |
| `name` | `const char *` | String to associate with the bookmark |

```c
int pdf_add_bookmark ( struct pdf_doc * pdf , struct pdf_object * page , int parent , const char * name )
```

Add a bookmark to the document

**Result:** < 0 on failure, new bookmark id on success

**Call shape:**

```lm2
document\pdf\pdfgen\pdf_add_bookmark(pdf := input_pdf; page := input_page; parent := input_parent; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfgen.h:486](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L486) · [pdfgen.h:496](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L496)


<a id="method-capi_b30090617c8d9753"></a>
## `pdf_add_circle`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `struct pdf_doc *` | PDF document to add to |
| `page` | `struct pdf_object *` | Page to add object to (NULL => most recently added page) |
| `x` | `float` | X offset of the center of the circle |
| `y` | `float` | Y offset of the center of the circle |
| `radius` | `float` | Radius of the circle |
| `width` | `float` | Width of the circle outline stroke |
| `colour` | `uint32_t` | Colour to draw the circle outline stroke |
| `fill_colour` | `uint32_t` | Colour to fill the circle |

```c
int pdf_add_circle ( struct pdf_doc * pdf , struct pdf_object * page , float x , float y , float radius , float width , uint32_t colour , uint32_t fill_colour )
```

Add a circle to the document

**Result:** 0 on success, < 0 on failure

**Call shape:**

```lm2
document\pdf\pdfgen\pdf_add_circle(pdf := input_pdf; page := input_page; x := input_x; y := input_y; radius := input_radius; width := input_width; colour := input_colour; fill_colour := input_fill_colour)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfgen.h:408](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L408) · [pdfgen.h:420](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L420)


<a id="method-capi_1a17667a1f85af20"></a>
## `pdf_add_cubic_bezier`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `struct pdf_doc *` | PDF document to add to |
| `page` | `struct pdf_object *` | Page to add object to (NULL => most recently added page) |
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

```c
int pdf_add_cubic_bezier ( struct pdf_doc * pdf , struct pdf_object * page , float x1 , float y1 , float x2 , float y2 , float xq1 , float yq1 , float xq2 , float yq2 , float width , uint32_t colour )
```

Add a cubic bezier curve to the document

**Result:** 0 on success, < 0 on failure

**Call shape:**

```lm2
document\pdf\pdfgen\pdf_add_cubic_bezier(pdf := input_pdf; page := input_page; x1 := input_x1; y1 := input_y1; x2 := input_x2; y2 := input_y2; xq1 := input_xq1; yq1 := input_yq1; xq2 := input_xq2; yq2 := input_yq2; width := input_width; colour := input_colour)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfgen.h:335](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L335) · [pdfgen.h:351](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L351)


<a id="method-capi_ca42ffc3b9d6c9a9"></a>
## `pdf_add_custom_path`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `struct pdf_doc *` | PDF document to add to |
| `page` | `struct pdf_object *` | Page to add object to (NULL => most recently added page) |
| `operations` | `struct pdf_path_operation *` | Array of drawing operations |
| `operation_count` | `int` | The number of operations |
| `stroke_width` | `float` | Width of the stroke |
| `stroke_colour` | `uint32_t` | Colour to stroke the curve |
| `fill_colour` | `uint32_t` | Colour to fill the path |

```c
int pdf_add_custom_path ( struct pdf_doc * pdf , struct pdf_object * page , struct pdf_path_operation * operations , int operation_count , float stroke_width , uint32_t stroke_colour , uint32_t fill_colour )
```

Add a custom path to the document

**Result:** 0 on success, < 0 on failure

**Call shape:**

```lm2
document\pdf\pdfgen\pdf_add_custom_path(pdf := input_pdf; page := input_page; operations := input_operations; operation_count := input_operation_count; stroke_width := input_stroke_width; stroke_colour := input_stroke_colour; fill_colour := input_fill_colour)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfgen.h:375](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L375) · [pdfgen.h:386](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L386)


<a id="method-capi_f413221b3703a0f5"></a>
## `pdf_add_ellipse`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `struct pdf_doc *` | PDF document to add to |
| `page` | `struct pdf_object *` | Page to add object to (NULL => most recently added page) |
| `x` | `float` | X offset of the center of the ellipse |
| `y` | `float` | Y offset of the center of the ellipse |
| `xradius` | `float` | Radius of the ellipse in the X axis |
| `yradius` | `float` | Radius of the ellipse in the Y axis |
| `width` | `float` | Width of the ellipse outline stroke |
| `colour` | `uint32_t` | Colour to draw the ellipse outline stroke |
| `fill_colour` | `uint32_t` | Colour to fill the ellipse |

```c
int pdf_add_ellipse ( struct pdf_doc * pdf , struct pdf_object * page , float x , float y , float xradius , float yradius , float width , uint32_t colour , uint32_t fill_colour )
```

Add an ellipse to the document

**Result:** 0 on success, < 0 on failure

**Call shape:**

```lm2
document\pdf\pdfgen\pdf_add_ellipse(pdf := input_pdf; page := input_page; x := input_x; y := input_y; xradius := input_xradius; yradius := input_yradius; width := input_width; colour := input_colour; fill_colour := input_fill_colour)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfgen.h:391](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L391) · [pdfgen.h:404](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L404)


<a id="method-capi_75e90b0934ed70ed"></a>
## `pdf_add_filled_polygon`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `struct pdf_doc *` | PDF document to add to |
| `page` | `struct pdf_object *` | Page to add object to (NULL => most recently added page) |
| `x` | `float [ ]` | array of X offsets of points comprising the polygon |
| `y` | `float [ ]` | array of Y offsets of points comprising the polygon |
| `count` | `int` | Number of points comprising the polygon |
| `border_width` | `float` | Width of polygon border |
| `colour` | `uint32_t` | Colour to draw the polygon |

```c
int pdf_add_filled_polygon ( struct pdf_doc * pdf , struct pdf_object * page , float x [ ] , float y [ ] , int count , float border_width , uint32_t colour )
```

Add a filled polygon to the document

**Result:** 0 on success, < 0 on failure

**Call shape:**

```lm2
document\pdf\pdfgen\pdf_add_filled_polygon(pdf := input_pdf; page := input_page; x := input_x; y := input_y; count := input_count; border_width := input_border_width; colour := input_colour)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfgen.h:471](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L471) · [pdfgen.h:482](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L482)


<a id="method-capi_b2271a8e19431571"></a>
## `pdf_add_filled_rectangle`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `struct pdf_doc *` | PDF document to add to |
| `page` | `struct pdf_object *` | Page to add object to (NULL => most recently added page) |
| `x` | `float` | X offset to start rectangle at |
| `y` | `float` | Y offset to start rectangle at |
| `width` | `float` | Width of rectangle |
| `height` | `float` | Height of rectangle |
| `border_width` | `float` | Width of rectangle border |
| `colour` | `uint32_t` | Colour to draw the rectangle |

```c
int pdf_add_filled_rectangle ( struct pdf_doc * pdf , struct pdf_object * page , float x , float y , float width , float height , float border_width , uint32_t colour )
```

Add a filled rectangle to the document

**Result:** 0 on success, < 0 on failure

**Call shape:**

```lm2
document\pdf\pdfgen\pdf_add_filled_rectangle(pdf := input_pdf; page := input_page; x := input_x; y := input_y; width := input_width; height := input_height; border_width := input_border_width; colour := input_colour)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfgen.h:440](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L440) · [pdfgen.h:452](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L452)


<a id="method-capi_36152f0243ee3de4"></a>
## `pdf_add_image_data`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `struct pdf_doc *` | PDF document to add image to |
| `page` | `struct pdf_object *` | Page to add image to (NULL => most recently added page) |
| `x` | `float` | X offset to put image at |
| `y` | `float` | Y offset to put image at |
| `display_width` | `float` | Displayed width of image |
| `display_height` | `float` | Displayed height of image |
| `data` | `const uint8_t *` | Image data bytes |
| `len` | `size_t` | Length of data |

```c
int pdf_add_image_data ( struct pdf_doc * pdf , struct pdf_object * page , float x , float y , float display_width , float display_height , const uint8_t * data , size_t len )
```

Add image data as an image to the document. Image data must be one of: JPEG, PNG, PPM or BMP formats

**Result:** < 0 on failure, >= 0 on success

**Call shape:**

```lm2
document\pdf\pdfgen\pdf_add_image_data(pdf := input_pdf; page := input_page; x := input_x; y := input_y; display_width := input_display_width; display_height := input_display_height; data := input_data; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfgen.h:524](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L524) · [pdfgen.h:537](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L537)


<a id="method-capi_6f284dd1c94adb4f"></a>
## `pdf_add_image_file`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `struct pdf_doc *` | PDF document to add bookmark to |
| `page` | `struct pdf_object *` | Page to add BMP to (NULL => most recently added page) |
| `x` | `float` | X offset to put BMP at |
| `y` | `float` | Y offset to put BMP at |
| `display_width` | `float` | Displayed width of image |
| `display_height` | `float` | Displayed height of image |
| `image_filename` | `const char *` | Filename of image file to display |

```c
int pdf_add_image_file ( struct pdf_doc * pdf , struct pdf_object * page , float x , float y , float display_width , float display_height , const char * image_filename )
```

Add an image file as an image to the document. Support image formats: JPEG, PNG, BMP & PPM

**Result:** < 0 on failure, >= 0 on success

**Call shape:**

```lm2
document\pdf\pdfgen\pdf_add_image_file(pdf := input_pdf; page := input_page; x := input_x; y := input_y; display_width := input_display_width; display_height := input_display_height; image_filename := input_image_filename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfgen.h:558](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L558) · [pdfgen.h:570](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L570)


<a id="method-capi_02378b6a48c3d7be"></a>
## `pdf_add_line`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `struct pdf_doc *` | PDF document to add to |
| `page` | `struct pdf_object *` | Page to add object to (NULL => most recently added page) |
| `x1` | `float` | X offset of start of line |
| `y1` | `float` | Y offset of start of line |
| `x2` | `float` | X offset of end of line |
| `y2` | `float` | Y offset of end of line |
| `width` | `float` | Width of the line |
| `colour` | `uint32_t` | Colour to draw the line |

```c
int pdf_add_line ( struct pdf_doc * pdf , struct pdf_object * page , float x1 , float y1 , float x2 , float y2 , float width , uint32_t colour )
```

Add a line to the document

**Result:** 0 on success, < 0 on failure

**Call shape:**

```lm2
document\pdf\pdfgen\pdf_add_line(pdf := input_pdf; page := input_page; x1 := input_x1; y1 := input_y1; x2 := input_x2; y2 := input_y2; width := input_width; colour := input_colour)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfgen.h:320](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L320) · [pdfgen.h:332](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L332)


<a id="method-capi_989a3135dd634eb5"></a>
## `pdf_add_polygon`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `struct pdf_doc *` | PDF document to add to |
| `page` | `struct pdf_object *` | Page to add object to (NULL => most recently added page) |
| `x` | `float [ ]` | array of X offsets for points comprising the polygon |
| `y` | `float [ ]` | array of Y offsets for points comprising the polygon |
| `count` | `int` | Number of points comprising the polygon |
| `border_width` | `float` | Width of polygon border |
| `colour` | `uint32_t` | Colour to draw the polygon |

```c
int pdf_add_polygon ( struct pdf_doc * pdf , struct pdf_object * page , float x [ ] , float y [ ] , int count , float border_width , uint32_t colour )
```

Add an outline polygon to the document

**Result:** 0 on success, < 0 on failure

**Call shape:**

```lm2
document\pdf\pdfgen\pdf_add_polygon(pdf := input_pdf; page := input_page; x := input_x; y := input_y; count := input_count; border_width := input_border_width; colour := input_colour)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfgen.h:456](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L456) · [pdfgen.h:467](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L467)


<a id="method-capi_7c342e1cfffe64f3"></a>
## `pdf_add_quadratic_bezier`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `struct pdf_doc *` | PDF document to add to |
| `page` | `struct pdf_object *` | Page to add object to (NULL => most recently added page) |
| `x1` | `float` | X offset of the initial point of the curve |
| `y1` | `float` | Y offset of the initial point of the curve |
| `x2` | `float` | X offset of the final point of the curve |
| `y2` | `float` | Y offset of the final point of the curve |
| `xq1` | `float` | X offset of the control point of the curve |
| `yq1` | `float` | Y offset of the control point of the curve |
| `width` | `float` | Width of the curve |
| `colour` | `uint32_t` | Colour to draw the curve |

```c
int pdf_add_quadratic_bezier ( struct pdf_doc * pdf , struct pdf_object * page , float x1 , float y1 , float x2 , float y2 , float xq1 , float yq1 , float width , uint32_t colour )
```

Add a quadratic bezier curve to the document

**Result:** 0 on success, < 0 on failure

**Call shape:**

```lm2
document\pdf\pdfgen\pdf_add_quadratic_bezier(pdf := input_pdf; page := input_page; x1 := input_x1; y1 := input_y1; x2 := input_x2; y2 := input_y2; xq1 := input_xq1; yq1 := input_yq1; width := input_width; colour := input_colour)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfgen.h:356](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L356) · [pdfgen.h:370](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L370)


<a id="method-capi_0fc9f8b49fc9e63b"></a>
## `pdf_add_rectangle`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `struct pdf_doc *` | PDF document to add to |
| `page` | `struct pdf_object *` | Page to add object to (NULL => most recently added page) |
| `x` | `float` | X offset to start rectangle at |
| `y` | `float` | Y offset to start rectangle at |
| `width` | `float` | Width of rectangle |
| `height` | `float` | Height of rectangle |
| `border_width` | `float` | Width of rectangle border |
| `colour` | `uint32_t` | Colour to draw the rectangle |

```c
int pdf_add_rectangle ( struct pdf_doc * pdf , struct pdf_object * page , float x , float y , float width , float height , float border_width , uint32_t colour )
```

Add an outline rectangle to the document

**Result:** 0 on success, < 0 on failure

**Call shape:**

```lm2
document\pdf\pdfgen\pdf_add_rectangle(pdf := input_pdf; page := input_page; x := input_x; y := input_y; width := input_width; height := input_height; border_width := input_border_width; colour := input_colour)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfgen.h:424](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L424) · [pdfgen.h:436](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L436)


<a id="method-capi_61b9e555f702f33d"></a>
## `pdf_add_rgb24`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `struct pdf_doc *` | PDF document to add image to |
| `page` | `struct pdf_object *` | Page to add image to (NULL => most recently added page) |
| `x` | `float` | X offset to put image at |
| `y` | `float` | Y offset to put image at |
| `display_width` | `float` | Displayed width of image |
| `display_height` | `float` | Displayed height of image |
| `data` | `const uint8_t *` | RGB data to add |
| `width` | `unsigned` | width of image in pixels |
| `height` | `unsigned` | height of image in pixels |

```c
int pdf_add_rgb24 ( struct pdf_doc * pdf , struct pdf_object * page , float x , float y , float display_width , float display_height , const uint8_t * data , unsigned width , unsigned height )
```

Add a raw 24 bit per pixel RGB buffer as an image to the document

**Result:** < 0 on failure, >= 0 on success

**Call shape:**

```lm2
document\pdf\pdfgen\pdf_add_rgb24(pdf := input_pdf; page := input_page; x := input_x; y := input_y; display_width := input_display_width; display_height := input_display_height; data := input_data; width := input_width; height := input_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfgen.h:541](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L541) · [pdfgen.h:554](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L554)


<a id="method-capi_030ad8ee2780a076"></a>
## `pdf_add_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `struct pdf_doc *` | PDF document to add to |
| `page` | `struct pdf_object *` | Page to add object to (NULL => most recently added page) |
| `text` | `const char *` | String to display |
| `size` | `float` | Point size of the font |
| `xoff` | `float` | X location to put it in |
| `yoff` | `float` | Y location to put it in |
| `colour` | `uint32_t` | Colour to draw the text |

```c
int pdf_add_text ( struct pdf_doc * pdf , struct pdf_object * page , const char * text , float size , float xoff , float yoff , uint32_t colour )
```

Add a text string to the document

**Result:** 0 on success, < 0 on failure

**Call shape:**

```lm2
document\pdf\pdfgen\pdf_add_text(pdf := input_pdf; page := input_page; text := input_text; size := input_size; xoff := input_xoff; yoff := input_yoff; colour := input_colour)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfgen.h:285](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L285) · [pdfgen.h:296](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L296)


<a id="method-capi_8fc3a9675c1fc27c"></a>
## `pdf_add_text_wrap`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `struct pdf_doc *` | PDF document to add to |
| `page` | `struct pdf_object *` | Page to add object to (NULL => most recently added page) |
| `text` | `const char *` | String to display |
| `size` | `float` | Point size of the font |
| `xoff` | `float` | X location to put it in |
| `yoff` | `float` | Y location to put it in |
| `colour` | `uint32_t` | Colour to draw the text |
| `wrap_width` | `float` | Width at which to wrap the text |
| `align` | `int` | Text alignment (see PDF_ALIGN_xxx) |
| `height` | `float *` | Store the final height of the wrapped text here (optional) |

```c
int pdf_add_text_wrap ( struct pdf_doc * pdf , struct pdf_object * page , const char * text , float size , float xoff , float yoff , uint32_t colour , float wrap_width , int align , float * height )
```

Add a text string to the document, making it wrap if it is too long

**Result:** < 0 on failure, >= 0 on success

**Call shape:**

```lm2
document\pdf\pdfgen\pdf_add_text_wrap(pdf := input_pdf; page := input_page; text := input_text; size := input_size; xoff := input_xoff; yoff := input_yoff; colour := input_colour; wrap_width := input_wrap_width; align := input_align; height := input_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfgen.h:300](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L300) · [pdfgen.h:315](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L315)


<a id="method-capi_268c763fd31be329"></a>
## `pdf_append_page`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `struct pdf_doc *` | PDF document to append page to |

```c
struct pdf_object * pdf_append_page ( struct pdf_doc * pdf )
```

Add a new page to the given pdf

**Result:** new page object

**Call shape:**

```lm2
document\pdf\pdfgen\pdf_append_page(pdf := input_pdf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfgen.h:251](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L251) · [pdfgen.h:256](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L256)


<a id="method-capi_b1892ab295be00ea"></a>
## `pdf_clear_err`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `struct pdf_doc *` | pdf document to clear the error message from |

```c
void pdf_clear_err ( struct pdf_doc * pdf )
```

Acknowledge an outstanding pdf error

**Native result:** `void`.

**Call shape:**

```lm2
document\pdf\pdfgen\pdf_clear_err(pdf := input_pdf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfgen.h:199](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L199) · [pdfgen.h:203](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L203)


<a id="method-capi_500e16312f328667"></a>
## `pdf_create`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `width` | `float` | Width of the page |
| `height` | `float` | Height of the page |
| `info` | `const struct pdf_info *` | Optional information to be put into the PDF header |

```c
struct pdf_doc * pdf_create ( float width , float height , const struct pdf_info * info )
```

Create a new PDF object, with the given page width/height

**Result:** PDF document object, or NULL on failure

**Call shape:**

```lm2
document\pdf\pdfgen\pdf_create(width := input_width; height := input_height; info := input_info)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfgen.h:174](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L174) · [pdfgen.h:182](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L182)


<a id="method-capi_3c5cd83b84fc9838"></a>
## `pdf_destroy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `struct pdf_doc *` | PDF document to clean up |

```c
void pdf_destroy ( struct pdf_doc * pdf )
```

Destroy the pdf object, and all of its associated memory

**Native result:** `void`.

**Call shape:**

```lm2
document\pdf\pdfgen\pdf_destroy(pdf := input_pdf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfgen.h:185](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L185) · [pdfgen.h:189](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L189)


<a id="method-capi_fd5d2c46593ba029"></a>
## `pdf_get_err`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `const struct pdf_doc *` | pdf document to retrieve error message from |
| `errval` | `int *` | optional pointer to an integer to be set to the error code |

```c
const char * pdf_get_err ( const struct pdf_doc * pdf , int * errval )
```

Retrieve the error message if any operation fails

**Result:** NULL if no error message, string description of error otherwise

**Call shape:**

```lm2
document\pdf\pdfgen\pdf_get_err(pdf := input_pdf; errval := input_errval)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfgen.h:191](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L191) · [pdfgen.h:197](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L197)


<a id="method-capi_c6041e80ea268b49"></a>
## `pdf_get_font_text_width`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `struct pdf_doc *` | PDF document |
| `font_name` | `const char *` | Name of the font to get the width of. This must be one of the standard PDF fonts: Courier, Courier-Bold, Courier-BoldOblique, Courier-Oblique, Helvetica, Helvetica-Bold, Helvetica-BoldOblique, Helvetica-Oblique, Times-Roman, Times-Bold, Times-Italic, Times-BoldItalic, Symbol or ZapfDingbats |
| `text` | `const char *` | Text to determine width of |
| `size` | `float` | Size of the text, in points |
| `text_width` | `float *` | area to store calculated width in |

```c
int pdf_get_font_text_width ( struct pdf_doc * pdf , const char * font_name , const char * text , float size , float * text_width )
```

Calculate the width of a given string in the current font

**Result:** < 0 on failure, 0 on success

**Call shape:**

```lm2
document\pdf\pdfgen\pdf_get_font_text_width(pdf := input_pdf; font_name := input_font_name; text := input_text; size := input_size; text_width := input_text_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfgen.h:220](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L220) · [pdfgen.h:234](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L234)


<a id="method-capi_0664010e65fe2217"></a>
## `pdf_height`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `const struct pdf_doc *` | PDF document to get height of |

```c
float pdf_height ( const struct pdf_doc * pdf )
```

Retrieves a PDF document height

**Result:** height of PDF document (in points)

**Call shape:**

```lm2
document\pdf\pdfgen\pdf_height(pdf := input_pdf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfgen.h:237](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L237) · [pdfgen.h:242](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L242)


<a id="method-capi_6c560ee1679af1ca"></a>
## `pdf_page_set_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `struct pdf_doc *` | PDF document that the page belongs to |
| `page` | `struct pdf_object *` | object returned from `pdf_append_page` |
| `width` | `float` | Width of the page in points |
| `height` | `float` | Height of the page in points |

```c
int pdf_page_set_size ( struct pdf_doc * pdf , struct pdf_object * page , float width , float height )
```

Adjust the width/height of a specific page

**Result:** < 0 on failure, 0 on success

**Call shape:**

```lm2
document\pdf\pdfgen\pdf_page_set_size(pdf := input_pdf; page := input_page; width := input_width; height := input_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfgen.h:258](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L258) · [pdfgen.h:266](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L266)


<a id="method-capi_eb75225f4319609c"></a>
## `pdf_save`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `struct pdf_doc *` | PDF document to save |
| `filename` | `const char *` | Name of the file to store the PDF into (NULL for stdout) |

```c
int pdf_save ( struct pdf_doc * pdf , const char * filename )
```

Save the given pdf document to the supplied filename.

**Result:** < 0 on failure, >= 0 on success

**Call shape:**

```lm2
document\pdf\pdfgen\pdf_save(pdf := input_pdf; filename := input_filename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfgen.h:269](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L269) · [pdfgen.h:275](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L275)


<a id="method-capi_0d0fae05dbd2b55f"></a>
## `pdf_save_file`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `struct pdf_doc *` | PDF document to save |
| `fp` | `FILE *` | FILE pointer to store the data into (must be writable) |

```c
int pdf_save_file ( struct pdf_doc * pdf , FILE * fp )
```

Save the given pdf document to the given FILE output

**Result:** < 0 on failure, >= 0 on success

**Call shape:**

```lm2
document\pdf\pdfgen\pdf_save_file(pdf := input_pdf; fp := input_fp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfgen.h:277](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L277) · [pdfgen.h:283](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L283)


<a id="method-capi_5281e01e5fb4f699"></a>
## `pdf_set_font`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `struct pdf_doc *` | PDF document to update font on |
| `font` | `const char *` | New font to use. This must be one of the standard PDF fonts: Courier, Courier-Bold, Courier-BoldOblique, Courier-Oblique, Helvetica, Helvetica-Bold, Helvetica-BoldOblique, Helvetica-Oblique, Times-Roman, Times-Bold, Times-Italic, Times-BoldItalic, Symbol or ZapfDingbats |

```c
int pdf_set_font ( struct pdf_doc * pdf , const char * font )
```

Sets the font to use for text objects. Default value is Times-Roman if this function is not called. Note: The font selection should be done before text is output, and will remain until pdf_set_font is called again.

**Result:** < 0 on failure, 0 on success

**Call shape:**

```lm2
document\pdf\pdfgen\pdf_set_font(pdf := input_pdf; font := input_font)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfgen.h:205](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L205) · [pdfgen.h:218](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L218)


<a id="method-capi_69504dbf1022ce9e"></a>
## `pdf_width`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `const struct pdf_doc *` | PDF document to get width of |

```c
float pdf_width ( const struct pdf_doc * pdf )
```

Retrieves a PDF document width

**Result:** width of PDF document (in points)

**Call shape:**

```lm2
document\pdf\pdfgen\pdf_width(pdf := input_pdf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfgen.h:244](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L244) · [pdfgen.h:249](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L249)
