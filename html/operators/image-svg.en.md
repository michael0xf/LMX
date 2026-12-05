# SVG vector images

SVG vector images — the LibSVGTiny library.

[All operator groups](../operators.en.md)

Group: `image\svg`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| LibSVGTiny | [Help](../../docs/core_catalog/bindings/netsurf_extra_libsvgtiny.help.lmx) | [Adapters](../../docs/core_catalog/bindings/netsurf_extra_libsvgtiny.lm3) | [Catalog](../../docs/core_catalog/catalog/netsurf_extra_libsvgtiny.lmx) |

<a id="purpose-operations"></a>
## Vector image parsing and rasterization

- [`image\svg\svgtiny_create`](../../docs/core_catalog/catalog/netsurf_extra_libsvgtiny.lmx#L46)
- [`image\svg\svgtiny_free`](../../docs/core_catalog/catalog/netsurf_extra_libsvgtiny.lmx#L47)
- [`image\svg\svgtiny_parse`](../../docs/core_catalog/catalog/netsurf_extra_libsvgtiny.lmx#L48)

<a id="example-capi_58bd4a7e8160fa7a"></a>
### Example: `image\svg\svgtiny_parse`

Parse one rectangle in a 16 by 8 SVG and obtain one shape.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_netsurf_extra_libsvgtiny\capi_58bd4a7e8160fa7a(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `diagram` | Fresh diagram from svgtiny_create; require non-null before parsing. |
| `buffer` | Exactly the 108 ASCII bytes: <svg xmlns=" width="16" height="8"><rect x="0" y="0" width="4" height="2"/></svg> |
| `size` | `108` — Actual SVG byte count, excluding any NUL. |
| `url` | NUL-terminated fixture identifier "lmx-test.svg"; the retained implementation does not fetch this URL. |
| `width` | `16` — Viewport fallback width. |
| `height` | `8` — Viewport fallback height. |

Conditions of this example:

- Admit the svgtiny_code enum projection and release the diagram with svgtiny_free after observing its shapes.

The example check expects: `0`.

[Example and result check](../../docs/core_catalog/bindings/netsurf_extra_libsvgtiny.help.lmx)

[All operator groups](../operators.en.md)
