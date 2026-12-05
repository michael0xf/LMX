# Frames and animation

Frames and animation — the gifdec, jo_gif, LibNSGIF, libwebp, msf_gif and Olive.c libraries.

[All operator groups](../operators.en.md) · [Images](image.en.md)

Group: `image`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| gifdec | [Help](../../docs/core_catalog/bindings/graphics_gifdec.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_gifdec.lm3) | [Catalog](../../docs/core_catalog/catalog/graphics_gifdec.lmx) |
| msf_gif | [Help](../../docs/core_catalog/bindings/graphics_msf_gif.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_msf_gif.lm3) | [Catalog](../../docs/core_catalog/catalog/graphics_msf_gif.lmx) |
| Olive.c | [Help](../../docs/core_catalog/bindings/graphics_olive.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_olive.lm3) | [Catalog](../../docs/core_catalog/catalog/graphics_olive.lmx) |
| jo_gif | [Help](../../docs/core_catalog/bindings/media_jo_gif.help.lmx) | [Adapters](../../docs/core_catalog/bindings/media_jo_gif.lm3) | [Catalog](../../docs/core_catalog/catalog/media_jo_gif.lmx) |
| libwebp | [Help](../../docs/core_catalog/bindings/media_libwebp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/media_libwebp.lm3) | [Catalog](../../docs/core_catalog/catalog/media_libwebp.lmx) |
| LibNSGIF | [Help](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.help.lmx) | [Adapters](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.lm3) | [Catalog](../../docs/core_catalog/catalog/netsurf_extra_libnsgif.lmx) |

<a id="purpose-animation"></a>
## Frames and animation

- [`image\WebPDataClear`](../../docs/core_catalog/catalog/media_libwebp.lmx#L91)
- [`image\WebPDataCopy`](../../docs/core_catalog/catalog/media_libwebp.lmx#L92)
- [`image\WebPDataInit`](../../docs/core_catalog/catalog/media_libwebp.lmx#L93)
- [`image\WebPDemux`](../../docs/core_catalog/catalog/media_libwebp.lmx#L107)
- [`image\WebPDemuxDelete`](../../docs/core_catalog/catalog/media_libwebp.lmx#L108)
- [`image\WebPDemuxGetChunk`](../../docs/core_catalog/catalog/media_libwebp.lmx#L109)
- [`image\WebPDemuxGetFrame`](../../docs/core_catalog/catalog/media_libwebp.lmx#L110)
- [`image\WebPDemuxGetI`](../../docs/core_catalog/catalog/media_libwebp.lmx#L111)
- [`image\WebPDemuxInternal`](../../docs/core_catalog/catalog/media_libwebp.lmx#L112)
- [`image\WebPDemuxNextChunk`](../../docs/core_catalog/catalog/media_libwebp.lmx#L113)
- [`image\WebPDemuxNextFrame`](../../docs/core_catalog/catalog/media_libwebp.lmx#L114)
- [`image\WebPDemuxPartial`](../../docs/core_catalog/catalog/media_libwebp.lmx#L115)
- [`image\WebPDemuxPrevChunk`](../../docs/core_catalog/catalog/media_libwebp.lmx#L116)
- [`image\WebPDemuxPrevFrame`](../../docs/core_catalog/catalog/media_libwebp.lmx#L117)
- [`image\WebPDemuxReleaseChunkIterator`](../../docs/core_catalog/catalog/media_libwebp.lmx#L118)
- [`image\WebPDemuxReleaseIterator`](../../docs/core_catalog/catalog/media_libwebp.lmx#L119)
- [`image\WebPGetDemuxVersion`](../../docs/core_catalog/catalog/media_libwebp.lmx#L132)
- [`image\WebPGetMuxVersion`](../../docs/core_catalog/catalog/media_libwebp.lmx#L137)
- [`image\WebPMuxAssemble`](../../docs/core_catalog/catalog/media_libwebp.lmx#L161)
- [`image\WebPMuxCreate`](../../docs/core_catalog/catalog/media_libwebp.lmx#L162)
- [`image\WebPMuxCreateInternal`](../../docs/core_catalog/catalog/media_libwebp.lmx#L163)
- [`image\WebPMuxDelete`](../../docs/core_catalog/catalog/media_libwebp.lmx#L164)
- [`image\WebPMuxDeleteChunk`](../../docs/core_catalog/catalog/media_libwebp.lmx#L165)
- [`image\WebPMuxDeleteFrame`](../../docs/core_catalog/catalog/media_libwebp.lmx#L166)
- [`image\WebPMuxGetAnimationParams`](../../docs/core_catalog/catalog/media_libwebp.lmx#L167)
- [`image\WebPMuxGetCanvasSize`](../../docs/core_catalog/catalog/media_libwebp.lmx#L168)
- [`image\WebPMuxGetChunk`](../../docs/core_catalog/catalog/media_libwebp.lmx#L169)
- [`image\WebPMuxGetFeatures`](../../docs/core_catalog/catalog/media_libwebp.lmx#L170)
- [`image\WebPMuxGetFrame`](../../docs/core_catalog/catalog/media_libwebp.lmx#L171)
- [`image\WebPMuxNew`](../../docs/core_catalog/catalog/media_libwebp.lmx#L172)
- [`image\WebPMuxNumChunks`](../../docs/core_catalog/catalog/media_libwebp.lmx#L173)
- [`image\WebPMuxPushFrame`](../../docs/core_catalog/catalog/media_libwebp.lmx#L174)
- [`image\WebPMuxSetAnimationParams`](../../docs/core_catalog/catalog/media_libwebp.lmx#L175)
- [`image\WebPMuxSetCanvasSize`](../../docs/core_catalog/catalog/media_libwebp.lmx#L176)
- [`image\WebPMuxSetChunk`](../../docs/core_catalog/catalog/media_libwebp.lmx#L177)
- [`image\WebPMuxSetImage`](../../docs/core_catalog/catalog/media_libwebp.lmx#L178)
- [`image\WebPNewInternal`](../../docs/core_catalog/catalog/media_libwebp.lmx#L179)
- [`image\gd_close_gif`](../../docs/core_catalog/catalog/graphics_gifdec.lmx#L43)
- [`image\gd_get_frame`](../../docs/core_catalog/catalog/graphics_gifdec.lmx#L44)
- [`image\gd_is_bgcolor`](../../docs/core_catalog/catalog/graphics_gifdec.lmx#L45)
- [`image\gd_render_frame`](../../docs/core_catalog/catalog/graphics_gifdec.lmx#L47)
- [`image\gd_rewind`](../../docs/core_catalog/catalog/graphics_gifdec.lmx#L48)
- [`image\jo_gif_end`](../../docs/core_catalog/catalog/media_jo_gif.lmx#L43)
- [`image\jo_gif_frame`](../../docs/core_catalog/catalog/media_jo_gif.lmx#L44)
- [`image\jo_gif_start`](../../docs/core_catalog/catalog/media_jo_gif.lmx#L48)
- [`image\msf_gif_begin`](../../docs/core_catalog/catalog/graphics_msf_gif.lmx#L52)
- [`image\msf_gif_begin_to_file`](../../docs/core_catalog/catalog/graphics_msf_gif.lmx#L53)
- [`image\msf_gif_end`](../../docs/core_catalog/catalog/graphics_msf_gif.lmx#L54)
- [`image\msf_gif_end_to_file`](../../docs/core_catalog/catalog/graphics_msf_gif.lmx#L55)
- [`image\msf_gif_frame`](../../docs/core_catalog/catalog/graphics_msf_gif.lmx#L56)
- [`image\msf_gif_frame_to_file`](../../docs/core_catalog/catalog/graphics_msf_gif.lmx#L57)
- [`image\msf_gif_free`](../../docs/core_catalog/catalog/graphics_msf_gif.lmx#L58)
- [`image\nsgif_create`](../../docs/core_catalog/catalog/netsurf_extra_libnsgif.lmx#L46) — Create the NSGIF object.
- [`image\nsgif_data_complete`](../../docs/core_catalog/catalog/netsurf_extra_libnsgif.lmx#L47) — Tell libnsgif that all the gif data has been provided.
- [`image\nsgif_data_scan`](../../docs/core_catalog/catalog/netsurf_extra_libnsgif.lmx#L48) — Scan the source image data.
- [`image\nsgif_destroy`](../../docs/core_catalog/catalog/netsurf_extra_libnsgif.lmx#L49) — Free a NSGIF object.
- [`image\nsgif_frame_prepare`](../../docs/core_catalog/catalog/netsurf_extra_libnsgif.lmx#L51) — Prepare to show a frame.
- [`image\nsgif_get_frame_info`](../../docs/core_catalog/catalog/netsurf_extra_libnsgif.lmx#L52) — Get information about a GIF from an nsgif_t object.
- [`image\nsgif_get_info`](../../docs/core_catalog/catalog/netsurf_extra_libnsgif.lmx#L53) — Get information about a GIF from an nsgif_t object.
- [`image\nsgif_global_palette`](../../docs/core_catalog/catalog/netsurf_extra_libnsgif.lmx#L54) — Get the global colour palette.
- [`image\nsgif_local_palette`](../../docs/core_catalog/catalog/netsurf_extra_libnsgif.lmx#L55) — Get the local colour palette for a frame.
- [`image\nsgif_reset`](../../docs/core_catalog/catalog/netsurf_extra_libnsgif.lmx#L56) — Reset a GIF animation.
- [`image\nsgif_set_frame_delay_behaviour`](../../docs/core_catalog/catalog/netsurf_extra_libnsgif.lmx#L57) — Configure handling of small frame delays.
- [`image\nsgif_str_disposal`](../../docs/core_catalog/catalog/netsurf_extra_libnsgif.lmx#L58) — Convert a disposal method to a string.
- [`image\nsgif_strerror`](../../docs/core_catalog/catalog/netsurf_extra_libnsgif.lmx#L59) — Convert an error code to a string.
- [`image\olivec_frame`](../../docs/core_catalog/catalog/graphics_olive.lmx#L63)

<a id="example-capi_f3edcc8f2606fd75"></a>
### Example: `image\gd_is_bgcolor`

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

[Example and result check](../../docs/core_catalog/bindings/graphics_gifdec.help.lmx)

<a id="example-capi_a98b7ab22c3a203c"></a>
### Example: `image\msf_gif_begin`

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

[Example and result check](../../docs/core_catalog/bindings/graphics_msf_gif.help.lmx)

<a id="example-capi_004a3b6330597532"></a>
### Example: `image\jo_gif_start`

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

[Example and result check](../../docs/core_catalog/bindings/media_jo_gif.help.lmx)

<a id="example-capi_7824027916fd19fc"></a>
### Example: `image\nsgif_local_palette`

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

[Example and result check](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.help.lmx)

[All operator groups](../operators.en.md) · [Images](image.en.md)
