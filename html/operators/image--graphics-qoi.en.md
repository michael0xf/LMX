# qoi

[All operator groups](../operators.en.md) · [Images](image.en.md)

Group: `image`.

<a id="library-graphics-qoi"></a>
## qoi

Encode and decode Quite OK Image data; successful decoding returns an owned pixel buffer.

[Library help](../../docs/core_catalog/bindings/graphics_qoi.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/graphics_qoi.lm3) · [Operation catalog](../../docs/core_catalog/catalog/graphics_qoi.lmx)

### Example

Reject a 22-byte all-zero input as an invalid QOI header before allocating pixels.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_graphics_qoi\capi_3d56ff4bdb00c6eb(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `data` | Exactly 22 readable bytes, all zero. |
| `size` | `22` — Actual byte length of data. |
| `desc` | Writable live qoi\_desc; its fields are not trusted after the rejected header. |
| `channels` | `4` — Request RGBA if input were valid. |

Expected value used by the example check: `1`.

[Example, result check and source references](../../docs/core_catalog/bindings/graphics_qoi.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`image\qoi_decode`](../../third_party/lmx_c99_compact/vendor/qoi/qoi.h#L289) | `void * qoi_decode ( const void * data , int size , qoi_desc * desc , int channels )` |
| [`image\qoi_encode`](../../third_party/lmx_c99_compact/vendor/qoi/qoi.h#L278) | `void * qoi_encode ( const void * data , const qoi_desc * desc , int * out_len )` |
| [`image\qoi_read`](../../third_party/lmx_c99_compact/vendor/qoi/qoi.h#L265) | `void * qoi_read ( const char * filename , qoi_desc * desc , int channels )` |
| [`image\qoi_write`](../../third_party/lmx_c99_compact/vendor/qoi/qoi.h#L252) | `int qoi_write ( const char * filename , const void * data , const qoi_desc * desc )` |

[All operator groups](../operators.en.md) · [Images](image.en.md)
