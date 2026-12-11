# netsurf_extra:libsvgtiny — method reference

Pinned source version: `0.1.8`. License: MIT.

<a id="example"></a>
## LMX example · `svgtiny_parse`

Create an empty diagram with `svgtiny_create`. Supply the name `lmx-test.svg` and the 108 bytes of `<svg xmlns="http://www.w3.org/2000/svg" width="16" height="8"><rect x="0" y="0" width="4" height="2"/></svg>`.

```lm2
ReadRectangle:
    @image\svg\libsvgtiny\struct_svgtiny_diagram: diagram
    const_char_ptr: svg
    const_char_ptr: url
    return: image\svg\libsvgtiny\svgtiny_code
    run:
        size_t: length 108
        int: width 16
        int: height 8
        return: image\svg\libsvgtiny\svgtiny_parse(diagram svg length url width height)
```

Status 0 leaves one 4 × 2 rectangle in a 16 × 8 diagram. Release the diagram with `svgtiny_free` after use.

[`svgtiny_parse`](#method-capi_58bd4a7e8160fa7a)

## Function examples

[`svgtiny_create`](#worked-capi_6cf4d2e35be6982c)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_6cf4d2e35be6982c"></a>
## `svgtiny_create`

### Arguments

No arguments.

**LMX result type:** `@struct_svgtiny_diagram`.

```c
struct svgtiny_diagram * svgtiny_create ( void )
```

Create a new svgtiny_diagram structure.

**Native result:** `struct svgtiny_diagram *`.

**Call shape [`svgtiny_create`](../image.lm2#L80379):**

```lm2
image\svg\libsvgtiny\svgtiny_create()
```

<a id="worked-capi_6cf4d2e35be6982c"></a>
**LMX example · `svgtiny_create`**

Save the address returned by `svgtiny_create` and check it before accessing the data.

```lm2
@image\svg\libsvgtiny\struct_svgtiny_diagram: address image\svg\libsvgtiny\svgtiny_create()
int: hasAddress address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [svgtiny.c:1300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Fsrc%2Fsvgtiny.c&lang=en#line-1300)

Source: [svgtiny.c:1297](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/src/svgtiny.c#L1297) · [svgtiny.h:66](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/include/svgtiny.h#L66)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: SVG](https://en.wikipedia.org/wiki/SVG) · [Repository: libsvgtiny: svgtiny_create](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/include/svgtiny.h#L66)


<a id="method-capi_352a1c0fb5fe6ac7"></a>
## `svgtiny_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `svg` | `@struct_svgtiny_diagram` | Parsed SVG diagram containing its shapes, paths, text and allocated storage to release. † |

```c
void svgtiny_free ( struct svgtiny_diagram * svg )
```

Free all memory used by a diagram.

**Native result:** `void`.

**Call shape [`svgtiny_free`](../image.lm2#L80389):**

```lm2
image\svg\libsvgtiny\svgtiny_free(input_svg)
```

**C implementation:** [svgtiny.c:1356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Fsrc%2Fsvgtiny.c&lang=en#line-1356)

Source: [svgtiny.c:1353](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/src/svgtiny.c#L1353) · [svgtiny.h:70](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/include/svgtiny.h#L70) · [svgtiny.c:1353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsvgtiny/src/svgtiny.c#L1353)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: SVG](https://en.wikipedia.org/wiki/SVG) · [Repository: libsvgtiny: svgtiny_free](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/include/svgtiny.h#L70)


<a id="method-capi_58bd4a7e8160fa7a"></a>
## `svgtiny_parse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `diagram` | `@struct_svgtiny_diagram` | Diagram object receiving the parsed SVG shapes and geometry. † |
| `buffer` | `const_char_ptr` | Input bytes of the SVG document. † |
| `size` | `size_t` | Length of the SVG input in bytes. † |
| `url` | `const_char_ptr` | URI or URL identifying the resource used by the operation. † |
| `width` | `int` | Available viewport width used to resolve SVG lengths. † |
| `height` | `int` | Available viewport height used to resolve SVG lengths. † |

**LMX result type:** `svgtiny_code`.

```c
svgtiny_code svgtiny_parse ( struct svgtiny_diagram * diagram , const char * buffer , size_t size , const char * url , int width , int height )
```

Parse a block of memory into a svgtiny_diagram.

**Native result:** `svgtiny_code`.

**Call shape [`svgtiny_parse`](../image.lm2#L80369):**

```lm2
image\svg\libsvgtiny\svgtiny_parse(input_diagram input_buffer input_size input_url input_width input_height)
```

**C implementation:** [svgtiny.c:1313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Fsrc%2Fsvgtiny.c&lang=en#line-1313)

Source: [svgtiny.c:1310](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/src/svgtiny.c#L1310) · [svgtiny.h:67](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/include/svgtiny.h#L67) · [svgtiny.c:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsvgtiny/src/svgtiny.c#L1310)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: SVG](https://en.wikipedia.org/wiki/SVG) · [Repository: libsvgtiny: svgtiny_parse](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/include/svgtiny.h#L67)
