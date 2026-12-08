# SVG vector images

SVG vector images — the LibSVGTiny library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\svg`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LibSVGTiny | [Help](../../docs/core_catalog/bindings/netsurf_extra_libsvgtiny.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L80350) | Parse a supported SVG subset into a diagram of paths, text and colors with explicit diagram ownership. |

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

- [`image\svg\svgtiny_create`](../../docs/core_catalog/bindings/image.lm2#L80379)

  Create a new svgtiny_diagram structure.

  **Call shape [`svgtiny_create`](../../docs/core_catalog/bindings/image.lm2#L80379):**

  ```lm2
  image\svg\libsvgtiny\svgtiny_create()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [svgtiny.c:1300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Fsrc%2Fsvgtiny.c&lang=en#line-1300)

  Source: [svgtiny.c:1297](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/src/svgtiny.c#L1297) · [svgtiny.h:66](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/include/svgtiny.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libsvgtiny.md#method-capi_6cf4d2e35be6982c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: SVG](https://en.wikipedia.org/wiki/SVG) · [Repository: libsvgtiny: svgtiny_create](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/include/svgtiny.h#L66)

- [`image\svg\svgtiny_free`](../../docs/core_catalog/bindings/image.lm2#L80389)

  Free all memory used by a diagram.

  **Call shape [`svgtiny_free`](../../docs/core_catalog/bindings/image.lm2#L80389):**

  ```lm2
  image\svg\libsvgtiny\svgtiny_free(input_svg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [svgtiny.c:1356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Fsrc%2Fsvgtiny.c&lang=en#line-1356)

  Source: [svgtiny.c:1353](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/src/svgtiny.c#L1353) · [svgtiny.h:70](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/include/svgtiny.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libsvgtiny.md#method-capi_352a1c0fb5fe6ac7).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: SVG](https://en.wikipedia.org/wiki/SVG) · [Repository: libsvgtiny: svgtiny_free](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/include/svgtiny.h#L70)

- [`image\svg\svgtiny_parse`](../../docs/core_catalog/bindings/image.lm2#L80369)

  Parse a block of memory into a svgtiny_diagram.

  **Call shape [`svgtiny_parse`](../../docs/core_catalog/bindings/image.lm2#L80369):**

  ```lm2
  image\svg\libsvgtiny\svgtiny_parse(input_diagram input_buffer input_size input_url input_width input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [svgtiny.c:1313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsvgtiny%2Fsrc%2Fsvgtiny.c&lang=en#line-1313)

  Source: [svgtiny.c:1310](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/src/svgtiny.c#L1310) · [svgtiny.h:67](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/include/svgtiny.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libsvgtiny.md#method-capi_58bd4a7e8160fa7a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: SVG](https://en.wikipedia.org/wiki/SVG) · [Repository: libsvgtiny: svgtiny_parse](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/include/svgtiny.h#L67)

<a id="example-capi_58bd4a7e8160fa7a"></a>
### Call template: `image\svg\svgtiny_parse`

Parse one rectangle in a 16 by 8 SVG and obtain one shape.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @image\svg\libsvgtiny\struct_svgtiny_diagram: diagram
        const_char_ptr: buffer
        size_t: size
        const_char_ptr: url
        int: width
        int: height
        return: image\svg\libsvgtiny\svgtiny_code
        run:
            return: image\svg\svgtiny_parse(diagram buffer size url width height)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `diagram` | Fresh diagram from svgtiny_create; require non-null before parsing. |
| `buffer` | Exactly the 108 ASCII bytes: <svg xmlns="http://www.w3.org/2000/svg" width="16" height="8"><rect x="0" y="0" width="4" height="2"/></svg> |
| `size` | `108` — Actual SVG byte count, excluding any NUL. |
| `url` | NUL-terminated fixture identifier "lmx-test.svg"; the retained implementation does not fetch this URL. |
| `width` | `16` — Viewport fallback width. |
| `height` | `8` — Viewport fallback height. |

Conditions of this example:

- Admit the svgtiny_code enum projection and release the diagram with svgtiny_free after observing its shapes.

The check expects the native result: `0`.

The check observes the result and output data:

| Observation | Expected |
| --- | --- |
| Observe diagram.shape_count after successful parsing. | `1` |
| Observe diagram.width. | `16` |
| Observe diagram.height. | `8` |

[LMX example](../../docs/core_catalog/bindings/netsurf_extra_libsvgtiny.help.lm2#L77) · [LMX test](../../docs/core_catalog/bindings/netsurf_extra_libsvgtiny.help.lm2#L113)

Test execution status: `NOT_RUN`.
