# msf_gif

[All operator groups](../operators.en.md) · [Images](image.en.md)

Group: `image`.

<a id="library-graphics-msf-gif"></a>
## msf_gif

Encode animated GIF frames into owned memory buffers, with explicit encoder and result cleanup.

[Library help](../../docs/core_catalog/bindings/graphics_msf_gif.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/graphics_msf_gif.lm3) · [Operation catalog](../../docs/core_catalog/catalog/graphics_msf_gif.lmx)

### Example

Start a 16 by 16 GIF and verify its generated GIF89a logical-screen header.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_graphics_msf_gif\capi_a98b7ab22c3a203c(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `handle` | Writable zero-initialized MsfGifState not already owning an active encoding. |
| `width` | `16` — Logical-screen width. |
| `height` | `16` — Logical-screen height. |

Conditions of this example:

- The fixture owns and finalizes the encoder with msf\_gif\_end, then releases any returned buffer with msf\_gif\_free.
- The retained header writes width/height bytes from native integers, so this concrete byte oracle requires the supported little-endian native profile.

The example check expects: `1`.

[Example, result check and source references](../../docs/core_catalog/bindings/graphics_msf_gif.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`image\msf_gif_begin`](../../third_party/lmx_c99_compact/vendor/msf_gif/msf_gif.h#L119) | `int msf_gif_begin ( MsfGifState * handle , int width , int height )` |
| [`image\msf_gif_begin_to_file`](../../third_party/lmx_c99_compact/vendor/msf_gif/msf_gif.h#L176) | `int msf_gif_begin_to_file ( MsfGifState * handle , int width , int height , MsfGifFileWriteFunc func , void * filePointer )` |
| [`image\msf_gif_end`](../../third_party/lmx_c99_compact/vendor/msf_gif/msf_gif.h#L144) | `MsfGifResult msf_gif_end ( MsfGifState * handle )` |
| [`image\msf_gif_end_to_file`](../../third_party/lmx_c99_compact/vendor/msf_gif/msf_gif.h#L178) | `int msf_gif_end_to_file ( MsfGifState * handle )` |
| [`image\msf_gif_frame`](../../third_party/lmx_c99_compact/vendor/msf_gif/msf_gif.h#L138) | `int msf_gif_frame ( MsfGifState * handle , uint8_t * pixelData , int centiSecondsPerFrame , int quality , int pitchInBytes )` |
| [`image\msf_gif_frame_to_file`](../../third_party/lmx_c99_compact/vendor/msf_gif/msf_gif.h#L177) | `int msf_gif_frame_to_file ( MsfGifState * handle , uint8_t * pixelData , int centiSecondsPerFrame , int quality , int pitchInBytes )` |
| [`image\msf_gif_free`](../../third_party/lmx_c99_compact/vendor/msf_gif/msf_gif.h#L149) | `void msf_gif_free ( MsfGifResult result )` |

[All operator groups](../operators.en.md) · [Images](image.en.md)
