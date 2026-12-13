# netsurf_extra:libsvgtiny — method reference

Pinned source version: `0.1.8`. License: MIT.

<a id="example"></a>
## LMX example · `svgtiny_parse`

Create an empty diagram with `svgtiny_create`. Supply the name `lmx-test.svg` and the 108 bytes of `<svg xmlns="http://www.w3.org/2000/svg" width="16" height="8"><rect x="0" y="0" width="4" height="2"/></svg>`.

```lm2
ReadRectangle:
    @image\svg\libsvgtiny\struct_svgtiny_diagram: diagram
    const: @char: svg
    const: @char: url
    return: image\svg\libsvgtiny\svgtiny_code
    run:
        size_t: length := 108
        int: width := 16
        int: height := 8
        return: image\svg\libsvgtiny\svgtiny_parse(diagram svg length url width height)
```

Status 0 leaves one 4 × 2 rectangle in a 16 × 8 diagram. Release the diagram with `svgtiny_free` after use.

[`svgtiny_parse`](#method-capi_58bd4a7e8160fa7a)

## Practical examples

- [Convert an SVG rectangle into a path](#scenario-more_data_svgtiny_rectangle)

## Function examples

[`svgtiny_create`](#worked-capi_6cf4d2e35be6982c)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_6cf4d2e35be6982c"></a>
## `svgtiny_create`

Create a new svgtiny_diagram structure.

### Arguments

No arguments.

**LMX result type:** `@struct_svgtiny_diagram`.

```c
struct svgtiny_diagram * svgtiny_create ( void )
```

**Native result:** `struct svgtiny_diagram *`.

**Call shape [`svgtiny_create`](../image.lm2#L79699):**

```lm2
image\svg\libsvgtiny\svgtiny_create()
```

<a id="worked-capi_6cf4d2e35be6982c"></a>
**LMX example · `svgtiny_create`**

Save the address returned by `svgtiny_create` and check it before accessing the data.

```lm2
@image\svg\libsvgtiny\struct_svgtiny_diagram: address := image\svg\libsvgtiny\svgtiny_create()
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [svgtiny.c:1300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Fsrc%2Fsvgtiny.c&lang=en#line-1300)

Source: [svgtiny.c:1297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Fsrc%2Fsvgtiny.c&lang=en#line-1297) · [svgtiny.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Finclude%2Fsvgtiny.h&lang=en#line-66) · [LMX adapter: image.lm2:79693](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79693)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: SVG](https://en.wikipedia.org/wiki/SVG) · [C source: svgtiny.h:66 (libsvgtiny: svgtiny_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Finclude%2Fsvgtiny.h&lang=en#line-66) · [LMX adapter: image.lm2:79693](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79693)


<a id="method-capi_352a1c0fb5fe6ac7"></a>
## `svgtiny_free`

Free all memory used by a diagram.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `svg` | `@struct_svgtiny_diagram` | Parsed SVG diagram containing its shapes, paths, text and allocated storage to release. † |

```c
void svgtiny_free ( struct svgtiny_diagram * svg )
```

**Native result:** `void`.

**Call shape [`svgtiny_free`](../image.lm2#L79710):**

```lm2
image\svg\libsvgtiny\svgtiny_free(input_svg)
```

**C implementation:** [svgtiny.c:1356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Fsrc%2Fsvgtiny.c&lang=en#line-1356)

Source: [svgtiny.c:1353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Fsrc%2Fsvgtiny.c&lang=en#line-1353) · [svgtiny.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Finclude%2Fsvgtiny.h&lang=en#line-70) · [LMX adapter: image.lm2:79704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79704) · [svgtiny.c:1353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Fsrc%2Fsvgtiny.c&lang=en#line-1353)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: SVG](https://en.wikipedia.org/wiki/SVG) · [C source: svgtiny.h:70 (libsvgtiny: svgtiny_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Finclude%2Fsvgtiny.h&lang=en#line-70) · [LMX adapter: image.lm2:79704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79704)


<a id="method-capi_58bd4a7e8160fa7a"></a>
## `svgtiny_parse`

Parse a block of memory into a svgtiny_diagram.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `diagram` | `@struct_svgtiny_diagram` | Diagram object receiving the parsed SVG shapes and geometry. † |
| `buffer` | `const: @char` | Input bytes of the SVG document. † |
| `size` | `size_t` | Length of the SVG input in bytes. † |
| `url` | `const: @char` | URI or URL identifying the resource used by the operation. † |
| `width` | `int` | Available viewport width used to resolve SVG lengths. † |
| `height` | `int` | Available viewport height used to resolve SVG lengths. † |

**LMX result type:** `svgtiny_code`.

```c
svgtiny_code svgtiny_parse ( struct svgtiny_diagram * diagram , const char * buffer , size_t size , const char * url , int width , int height )
```

**Native result:** `svgtiny_code`.

**Call shape [`svgtiny_parse`](../image.lm2#L79689):**

```lm2
image\svg\libsvgtiny\svgtiny_parse(input_diagram input_buffer input_size input_url input_width input_height)
```

**C implementation:** [svgtiny.c:1313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Fsrc%2Fsvgtiny.c&lang=en#line-1313)

Source: [svgtiny.c:1310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Fsrc%2Fsvgtiny.c&lang=en#line-1310) · [svgtiny.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Finclude%2Fsvgtiny.h&lang=en#line-67) · [LMX adapter: image.lm2:79673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79673) · [svgtiny.c:1310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Fsrc%2Fsvgtiny.c&lang=en#line-1310)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: SVG](https://en.wikipedia.org/wiki/SVG) · [C source: svgtiny.h:67 (libsvgtiny: svgtiny_parse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Finclude%2Fsvgtiny.h&lang=en#line-67) · [LMX adapter: image.lm2:79673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79673)

<a id="scenario-more_data_svgtiny_rectangle"></a>
**Convert an SVG rectangle into a path**

Parse an SVG containing a red rectangle. libsvgtiny exposes geometric paths and fill colors suitable for a caller’s drawing code.

```lm3
include: "../bindings/image.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/netsurf_extra_libsvgtiny.lm2"

SvgtinyRectangle:
    return: int
    run:
        []char: svgSource := "<svg xmlns='http://www.w3.org/2000/svg' width='100' height='50'><rect x='1' y='2' width='10' height='20' fill='red'/></svg>\0"
        @image\svg\libsvgtiny\struct_svgtiny_diagram: diagram := image\svg\svgtiny_create()
        Standard\assert(diagram != 0)
        Standard\assert(image\svg\svgtiny_parse(diagram, @svgSource[0], Standard\strlen(@svgSource[0]), "file:///rectangle.svg", 100, 50) = SvgtinyNative\svgtiny_OK())
        Standard\assert(diagram\width = 100 && diagram\height = 50 && diagram\shape_count = 1)
        Standard\assert(diagram\shape[0]\fill = SvgtinyNative\rgb(255, 0, 0))
        Standard\assert(diagram\shape[0]\path_length > 0 && diagram\shape[0]\path[0] = SvgtinyNative\svgtiny_PATH_MOVE())
        image\svg\svgtiny_free(diagram)
        Standard\puts("SVG 100 x 50: one red rectangle path")
        return: 0
```

Check a 100×50 canvas, one path and a red fill. The first path command moves the pen; releasing the diagram releases all of its shapes.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_svgtiny_rectangle.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_svgtiny_rectangle.lm3&lang=en&ref=main#line-1)
