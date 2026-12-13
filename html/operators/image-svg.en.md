# SVG vector images

SVG vector images — the LibSVGTiny library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\svg`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LibSVGTiny | [Help](../../docs/core_catalog/bindings/netsurf_extra_libsvgtiny.help.lm2) · [Example](../../docs/core_catalog/bindings/help/netsurf_extra_libsvgtiny.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L79670) | Parse a supported SVG subset into a diagram of paths, text and colors with explicit diagram ownership. |

<a id="purpose-operations"></a>
## Parsing SVG into vector shapes

The SVG parser produces vector shapes and paths. Allocate a diagram, parse the text and consume the geometry; release the diagram and its shapes when finished.

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `width`, `height` | Viewport dimensions in pixels used when parsing SVG. |
| `diagram`, `svg` | Diagram description to populate or release. |
| `buffer`, `size` | SVG source bytes and length. |
| `url` | Document base URL. |

- [`image\svg\svgtiny_create`](../../docs/core_catalog/bindings/image.lm2#L79699)

  Create a new svgtiny_diagram structure.

  **Call shape [`svgtiny_create`](../../docs/core_catalog/bindings/image.lm2#L79699):**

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

  **C implementation:** [svgtiny.c:1300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Fsrc%2Fsvgtiny.c&lang=en#line-1300)

  Source: [svgtiny.c:1297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Fsrc%2Fsvgtiny.c&lang=en#line-1297) · [svgtiny.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Finclude%2Fsvgtiny.h&lang=en#line-66) · [LMX adapter: image.lm2:79693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79693)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libsvgtiny.md#method-capi_6cf4d2e35be6982c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: SVG](https://en.wikipedia.org/wiki/SVG) · [C source: svgtiny.h:66 (libsvgtiny: svgtiny_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Finclude%2Fsvgtiny.h&lang=en#line-66) · [LMX adapter: image.lm2:79693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79693)

- [`image\svg\svgtiny_free`](../../docs/core_catalog/bindings/image.lm2#L79710)

  Free all memory used by a diagram.

  **Call shape [`svgtiny_free`](../../docs/core_catalog/bindings/image.lm2#L79710):**

  ```lm2
  image\svg\libsvgtiny\svgtiny_free(input_svg)
  ```

  **C implementation:** [svgtiny.c:1356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Fsrc%2Fsvgtiny.c&lang=en#line-1356)

  Source: [svgtiny.c:1353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Fsrc%2Fsvgtiny.c&lang=en#line-1353) · [svgtiny.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Finclude%2Fsvgtiny.h&lang=en#line-70) · [LMX adapter: image.lm2:79704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79704)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libsvgtiny.md#method-capi_352a1c0fb5fe6ac7).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: SVG](https://en.wikipedia.org/wiki/SVG) · [C source: svgtiny.h:70 (libsvgtiny: svgtiny_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Finclude%2Fsvgtiny.h&lang=en#line-70) · [LMX adapter: image.lm2:79704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79704)

- [`image\svg\svgtiny_parse`](../../docs/core_catalog/bindings/image.lm2#L79689)

  Parse a block of memory into a svgtiny_diagram.

  **Call shape [`svgtiny_parse`](../../docs/core_catalog/bindings/image.lm2#L79689):**

  ```lm2
  image\svg\libsvgtiny\svgtiny_parse(input_diagram input_buffer input_size input_url input_width input_height)
  ```

  **C implementation:** [svgtiny.c:1313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Fsrc%2Fsvgtiny.c&lang=en#line-1313)

  Source: [svgtiny.c:1310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Fsrc%2Fsvgtiny.c&lang=en#line-1310) · [svgtiny.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Finclude%2Fsvgtiny.h&lang=en#line-67) · [LMX adapter: image.lm2:79673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79673)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libsvgtiny.md#method-capi_58bd4a7e8160fa7a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: SVG](https://en.wikipedia.org/wiki/SVG) · [C source: svgtiny.h:67 (libsvgtiny: svgtiny_parse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Finclude%2Fsvgtiny.h&lang=en#line-67) · [LMX adapter: image.lm2:79673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79673)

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

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_svgtiny_rectangle.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_svgtiny_rectangle.lm3&lang=en&ref=main#line-1)

<a id="example-capi_58bd4a7e8160fa7a"></a>
### LMX example · `svgtiny_parse`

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

[`svgtiny_parse`](../../docs/core_catalog/bindings/help/netsurf_extra_libsvgtiny.md#method-capi_58bd4a7e8160fa7a) · [Reference inputs](../../docs/core_catalog/bindings/netsurf_extra_libsvgtiny.help.lm2#L77) · [Call check](../../docs/core_catalog/bindings/netsurf_extra_libsvgtiny.help.lm2#L113)

**Practical examples**

- [Convert an SVG rectangle into a path](../../docs/core_catalog/bindings/help/netsurf_extra_libsvgtiny.md#scenario-more_data_svgtiny_rectangle)
