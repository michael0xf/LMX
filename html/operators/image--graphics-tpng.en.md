# tpng

[All operator groups](../operators.en.md) · [Images](image.en.md)

Group: `image`.

<a id="library-graphics-tpng"></a>
## tpng

Decode a PNG byte buffer into allocated RGBA pixels with explicit width and height outputs.

[Library help](../../docs/core_catalog/bindings/graphics_tpng.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/graphics_tpng.lm3) · [Operation catalog](../../docs/core_catalog/catalog/graphics_tpng.lmx)

### Example

Reject an 8-byte zero signature and reset both output dimensions to zero.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_graphics_tpng\capi_fccffc9fb2add23b(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `rawData` | Exactly eight readable bytes, all zero. |
| `rawSize` | `8` — Actual input byte length. |
| `w` | Writable uint32\_t initialized to 99. |
| `h` | Writable uint32\_t initialized to 99. |

Expected value used by the example check: `1`.

[Example, result check and source references](../../docs/core_catalog/bindings/graphics_tpng.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`image\tpng_get_rgba`](../../third_party/lmx_c99_compact/vendor/tpng/tpng.h#L45) | `uint8_t * tpng_get_rgba ( const uint8_t * rawData , uint32_t rawSize , uint32_t * w , uint32_t * h )` |

[All operator groups](../operators.en.md) · [Images](image.en.md)
