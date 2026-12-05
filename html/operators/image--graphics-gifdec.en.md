# gifdec

[All operator groups](../operators.en.md) · [Images](image.en.md)

Group: `image`.

<a id="library-graphics-gifdec"></a>
## gifdec

Decode GIF frames and compose RGB canvases using a live GIF decoder and its active palette.

[Library help](../../docs/core_catalog/bindings/graphics_gifdec.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/graphics_gifdec.lm3) · [Operation catalog](../../docs/core_catalog/catalog/graphics_gifdec.lmx)

### Example

Recognize the palette background color [10, 20, 30].

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_graphics_gifdec\capi_f3edcc8f2606fd75(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `gif` | Live gd\_GIF whose active palette entry at bgindex contains RGB bytes \[10,20,30\]. |
| `color` | Three readable uint8\_t bytes \[10,20,30\]. |

Conditions of this example:

- Keep the decoder and active palette alive; do not substitute a color from a different palette.

The example check expects: `1`.

[Example, result check and source references](../../docs/core_catalog/bindings/graphics_gifdec.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`image\gd_close_gif`](../../third_party/lmx_c99_compact/vendor/gifdec/gifdec.h#L50) | `void gd_close_gif ( gd_GIF * gif )` |
| [`image\gd_get_frame`](../../third_party/lmx_c99_compact/vendor/gifdec/gifdec.h#L46) | `int gd_get_frame ( gd_GIF * gif )` |
| [`image\gd_is_bgcolor`](../../third_party/lmx_c99_compact/vendor/gifdec/gifdec.h#L48) | `int gd_is_bgcolor ( gd_GIF * gif , uint8_t color [ 3 ] )` |
| [`image\gd_open_gif`](../../third_party/lmx_c99_compact/vendor/gifdec/gifdec.h#L45) | `gd_GIF * gd_open_gif ( const char * fname )` |
| [`image\gd_render_frame`](../../third_party/lmx_c99_compact/vendor/gifdec/gifdec.h#L47) | `void gd_render_frame ( gd_GIF * gif , uint8_t * buffer )` |
| [`image\gd_rewind`](../../third_party/lmx_c99_compact/vendor/gifdec/gifdec.h#L49) | `void gd_rewind ( gd_GIF * gif )` |

[All operator groups](../operators.en.md) · [Images](image.en.md)
