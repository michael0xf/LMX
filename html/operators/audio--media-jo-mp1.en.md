# jo_mp1

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Group: `audio`.

<a id="library-media-jo-mp1"></a>
## jo_mp1

Decode MPEG Layer I audio through the generated C99 pointer-based view of the upstream reference-parameter API.

[Library help](../../docs/core_catalog/bindings/media_jo_mp1.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/media_jo_mp1.lm3) · [Operation catalog](../../docs/core_catalog/catalog/media_jo_mp1.lmx)

### Example

Reject the sync-like header FF F0 00 00 followed by four zero bytes because it is not a supported Layer I header.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_media_jo_mp1\capi_dd7db9a5c2d6654c(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `input` | Eight readable bytes \[255,240,0,0,0,0,0,0\]. |
| `inputSize` | `8` — Actual input size. |
| `output` | Writable slot for a native short pointer, initialized to null; no existing allocation may be discarded here. |
| `outputSize` | Writable native int initialized to 99. |
| `hz` | Writable native int initialized to 99. |
| `channels` | Writable native int initialized to 99. |

The example check expects: `0`.

[Example, result check and source references](../../docs/core_catalog/bindings/media_jo_mp1.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`audio\jo_read_mp1`](../../third_party/lmx_c99_compact/vendor/jo_mp1/jo_mp1.cpp#L18) | `extern bool jo_read_mp1 ( const void * input , int inputSize , short ** output , int * outputSize , int * hz , int * channels )` |

[All operator groups](../operators.en.md) · [Audio](audio.en.md)
