# Frames and animation

Frames and animation — the gifdec, jo_gif, LibNSGIF, libwebp, msf_gif and Olive.c libraries.

[All operator groups](../operators.en.md) · [Images](image.en.md)

Group: `image`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| gifdec | [Help](../../docs/core_catalog/bindings/graphics_gifdec.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_gifdec.lm3) | Decode GIF frames and compose RGB canvases using a live GIF decoder and its active palette. |
| msf_gif | [Help](../../docs/core_catalog/bindings/graphics_msf_gif.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_msf_gif.lm3) | Encode animated GIF frames into owned memory buffers, with explicit encoder and result cleanup. |
| Olive.c | [Help](../../docs/core_catalog/bindings/graphics_olive.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_olive.lm3) | Draw into caller-owned pixel canvases with explicit width, height and row stride. |
| jo_gif | [Help](../../docs/core_catalog/bindings/media_jo_gif.help.lmx) | [Adapters](../../docs/core_catalog/bindings/media_jo_gif.lm3) | Writing images and animations to GIF. |
| libwebp | [Help](../../docs/core_catalog/bindings/media_libwebp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/media_libwebp.lm3) | WebP encoding and decoding, color conversion and animation containers. |
| LibNSGIF | [Help](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.help.lmx) | [Adapters](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.lm3) | Scan and decode animated GIF data, distinguishing global palettes from per-frame palettes. |

<a id="purpose-animation"></a>
## Frames and animation

An animation combines frames, timing and rules for updating the composed image. When reading, advance through frames and account for the palette; when writing, initialize the sequence, add frames and finish the stream.

<a id="family-animation-read"></a>
### Reading frames and animation chunks

- `image\WebPDemux`
- `image\WebPDemuxDelete`
- `image\WebPDemuxGetChunk`
- `image\WebPDemuxGetFrame`
- `image\WebPDemuxGetI`
- `image\WebPDemuxInternal`
- `image\WebPDemuxNextChunk`
- `image\WebPDemuxNextFrame`
- `image\WebPDemuxPartial`
- `image\WebPDemuxPrevChunk`
- `image\WebPDemuxPrevFrame`
- `image\WebPDemuxReleaseChunkIterator`
- `image\WebPDemuxReleaseIterator`
- `image\WebPGetDemuxVersion`
- `image\gd_close_gif`
- `image\gd_get_frame`
- `image\gd_is_bgcolor`
- `image\gd_render_frame`
- `image\gd_rewind`
- `image\nsgif_create` — Create the NSGIF object.
- `image\nsgif_data_complete` — Tell libnsgif that all the gif data has been provided.
- `image\nsgif_data_scan` — Scan the source image data.
- `image\nsgif_destroy` — Free a NSGIF object.
- `image\nsgif_frame_prepare` — Prepare to show a frame.
- `image\nsgif_get_frame_info` — Get information about a GIF from an nsgif_t object.
- `image\nsgif_get_info` — Get information about a GIF from an nsgif_t object.
- `image\nsgif_global_palette` — Get the global colour palette.
- `image\nsgif_local_palette` — Get the local colour palette for a frame.
- `image\nsgif_reset` — Reset a GIF animation.
- `image\nsgif_set_frame_delay_behaviour` — Configure handling of small frame delays.
- `image\nsgif_str_disposal` — Convert a disposal method to a string.
- `image\nsgif_strerror` — Convert an error code to a string.

<a id="example-capi_f3edcc8f2606fd75"></a>
#### Example: `image\gd_is_bgcolor`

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
| `gif` | Live gd_GIF whose active palette entry at bgindex contains RGB bytes [10,20,30]. |
| `color` | Three readable uint8_t bytes [10,20,30]. |

Conditions of this example:

- Keep the decoder and active palette alive; do not substitute a color from a different palette.

The example check expects: `1`.

[LMX example](../../docs/core_catalog/bindings/graphics_gifdec.help.lmx#L47) · [LMX test](../../docs/core_catalog/bindings/graphics_gifdec.help.lmx#L64)

<a id="example-capi_7824027916fd19fc"></a>
#### Example: `image\nsgif_local_palette`

A valid frame that uses only the global palette reports no local palette.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_netsurf_extra_libnsgif\capi_7824027916fd19fc(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `gif` | Live nsgif_t after successful scanning of a complete one-frame GIF with a global color table and no local color table. |
| `frame` | `0` — Existing first frame. |
| `table` | Writable array of NSGIF_MAX_COLOURS native uint32_t entries, despite the expected no-palette result. |
| `entries` | Writable native size_t initialized to sentinel 123. |

Conditions of this example:

- Keep the scanned GIF input bytes live through palette access; select an actual frame rather than using the out-of-range guard as the example.

The example check expects: `0`.

[LMX example](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.help.lmx#L59) · [LMX test](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.help.lmx#L81)

<a id="family-animation-write"></a>
### Creating an animation

- `image\jo_gif_end`
- `image\jo_gif_frame`
- `image\jo_gif_start`
- `image\msf_gif_begin`
- `image\msf_gif_begin_to_file`
- `image\msf_gif_end`
- `image\msf_gif_end_to_file`
- `image\msf_gif_frame`
- `image\msf_gif_frame_to_file`
- `image\msf_gif_free`

<a id="example-capi_004a3b6330597532"></a>
#### Example: `image\jo_gif_start`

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

- Admit the exact by-value jo_gif_t return layout; the saved plan uses NativeValue.
- The fixture observer must check fp is non-null, append one live 16x16 RGBA frame, finalize exactly once with jo_gif_end and then inspect the closed output file.
- The retained encoder writes native short dimension bytes directly, so this fixture uses the supported little-endian profile.
- The fixture owns and removes only its own temporary output file after checks.

The example check expects: `16`.

[LMX example](../../docs/core_catalog/bindings/media_jo_gif.help.lmx#L71) · [LMX test](../../docs/core_catalog/bindings/media_jo_gif.help.lmx#L108)

<a id="example-capi_a98b7ab22c3a203c"></a>
#### Example: `image\msf_gif_begin`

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

- The fixture owns and finalizes the encoder with msf_gif_end, then releases any returned buffer with msf_gif_free.
- The retained header writes width/height bytes from native integers, so this concrete byte oracle requires the supported little-endian native profile.

The example check expects: `1`.

[LMX example](../../docs/core_catalog/bindings/graphics_msf_gif.help.lmx#L60) · [LMX test](../../docs/core_catalog/bindings/graphics_msf_gif.help.lmx#L92)

<a id="family-animation-data"></a>
### Animation data storage

- `image\WebPDataClear`
- `image\WebPDataCopy`
- `image\WebPDataInit`

<a id="family-animation-container"></a>
### WebP container frames and chunks

- `image\WebPGetMuxVersion`
- `image\WebPMuxAssemble`
- `image\WebPMuxCreate`
- `image\WebPMuxCreateInternal`
- `image\WebPMuxDelete`
- `image\WebPMuxDeleteChunk`
- `image\WebPMuxDeleteFrame`
- `image\WebPMuxGetAnimationParams`
- `image\WebPMuxGetCanvasSize`
- `image\WebPMuxGetChunk`
- `image\WebPMuxGetFeatures`
- `image\WebPMuxGetFrame`
- `image\WebPMuxNew`
- `image\WebPMuxNumChunks`
- `image\WebPMuxPushFrame`
- `image\WebPMuxSetAnimationParams`
- `image\WebPMuxSetCanvasSize`
- `image\WebPMuxSetChunk`
- `image\WebPMuxSetImage`
- `image\WebPNewInternal`

<a id="family-animation-frame"></a>
### Frame output

- `image\olivec_frame`

[All operator groups](../operators.en.md) · [Images](image.en.md)
