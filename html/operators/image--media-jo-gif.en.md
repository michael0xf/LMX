# jo_gif

[All operator groups](../operators.en.md) · [Images](image.en.md)

Group: `image`.

<a id="library-media-jo-gif"></a>
## jo_gif

Write GIF frames through the retained C99 view of jo_gif; the returned struct owns an open FILE until finalization.

[Library help](../../docs/core_catalog/bindings/media_jo_gif.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/media_jo_gif.lm3) · [Operation catalog](../../docs/core_catalog/catalog/media_jo_gif.lmx)

### Example

Create a 16 by 16 GIF, append a frame, finalize it and check GIF89a header dimensions and trailer.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_media_jo_gif\capi_004a3b6330597532(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `filename` | NUL-terminated path to a fresh isolated test output file, never an existing user document. |
| `width` | `16` — Frame width. |
| `height` | `16` — Frame height. |
| `repeat` | `0` — Loop forever according to the retained GIF API. |
| `palSize` | `32` — The declaration names this palSize, but the implementation consumes number of colors; use 32 colors. |

Conditions of this example:

- Admit the exact by-value jo\_gif\_t return layout; the saved plan uses NativeValue.
- The fixture observer must check fp is non-null, append one live 16x16 RGBA frame, finalize exactly once with jo\_gif\_end and then inspect the closed output file.
- The retained encoder writes native short dimension bytes directly, so this fixture uses the supported little-endian profile.
- The fixture owns and removes only its own temporary output file after checks.

The example check expects: `16`.

[Example, result check and source references](../../docs/core_catalog/bindings/media_jo_gif.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`image\jo_gif_end`](../../third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L47) | `extern void jo_gif_end ( jo_gif_t * gif )` |
| [`image\jo_gif_frame`](../../third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L44) | `extern void jo_gif_frame ( jo_gif_t * gif , unsigned char * rgba , short delayCsec , bool localPalette )` |
| [`image\jo_gif_start`](../../third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L38) | `extern jo_gif_t jo_gif_start ( const char * filename , short width , short height , short repeat , int palSize )` |

[All operator groups](../operators.en.md) · [Images](image.en.md)
