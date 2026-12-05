# Frames and animation

Frames and animation — the gifdec, jo_gif, LibNSGIF, libwebp, msf_gif and Olive.c libraries.

[All operator groups](../operators.en.md) · [Images](image.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| gifdec | [Help](../../docs/core_catalog/bindings/graphics_gifdec.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2993) | Decode GIF frames and compose RGB canvases using a live GIF decoder and its active palette. |
| msf_gif | [Help](../../docs/core_catalog/bindings/graphics_msf_gif.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L88730) | Encode animated GIF frames into owned memory buffers, with explicit encoder and result cleanup. |
| Olive.c | [Help](../../docs/core_catalog/bindings/graphics_olive.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L89024) | Draw into caller-owned pixel canvases with explicit width, height and row stride. |
| jo_gif | [Help](../../docs/core_catalog/bindings/media_jo_gif.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L82228) | Writing images and animations to GIF. |
| libwebp | [Help](../../docs/core_catalog/bindings/media_libwebp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L84154) | WebP encoding and decoding, color conversion and animation containers. |
| LibNSGIF | [Help](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L82507) | Scan and decode animated GIF data, distinguishing global palettes from per-frame palettes. |

<a id="purpose-animation"></a>
## Frames and animation

An animation combines frames, timing and rules for updating the composed image. When reading, advance through frames and account for the palette; when writing, initialize the sequence, add frames and finish the stream.

<a id="family-animation-read"></a>
### Reading frames and animation chunks

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4` | In WebPDemuxInternal: WebP byte description, partial-input flag, parser-state output and ABI version, in arg1…arg4 order. |
| `gif`, `dmux`, `state` | Active animation, decoder or container state. |
| `data`, `size`, `buffer` | Container input/output data or frame pixels; pitchInBytes specifies byte row stride. |
| `frame`, `frame_new`, `frame_number`, `iter`, `chunk_number`, `fourcc` | Frame/chunk index, chunk identifier and storage for its description or count. |
| `delay_cs`, `delay_default`, `delay_min`, `disposal` | Frame duration in hundredths of a second, animation repetition and disposal of the preceding frame. |
| `table`, `entries`, `color`, `bitmap_fmt`, `bitmap_vt`, `feature` | Palette, pixel format, quality/container options and ownership of copied data. |
| `gif_out`, `area`, `err` | Output sink or storage for the result, changed region and error code. |

- [`image\WebPDemux`](../../docs/core_catalog/bindings/image.lm2#L100769)
- [`image\WebPDemuxDelete`](../../docs/core_catalog/bindings/image.lm2#L100770)
- [`image\WebPDemuxGetChunk`](../../docs/core_catalog/bindings/image.lm2#L100771)
- [`image\WebPDemuxGetFrame`](../../docs/core_catalog/bindings/image.lm2#L100772)
- [`image\WebPDemuxGetI`](../../docs/core_catalog/bindings/image.lm2#L100773)
- [`image\WebPDemuxInternal`](../../docs/core_catalog/bindings/image.lm2#L100774)
- [`image\WebPDemuxNextChunk`](../../docs/core_catalog/bindings/image.lm2#L100775)
- [`image\WebPDemuxNextFrame`](../../docs/core_catalog/bindings/image.lm2#L100776)
- [`image\WebPDemuxPartial`](../../docs/core_catalog/bindings/image.lm2#L100777)
- [`image\WebPDemuxPrevChunk`](../../docs/core_catalog/bindings/image.lm2#L100778)
- [`image\WebPDemuxPrevFrame`](../../docs/core_catalog/bindings/image.lm2#L100779)
- [`image\WebPDemuxReleaseChunkIterator`](../../docs/core_catalog/bindings/image.lm2#L100780)
- [`image\WebPDemuxReleaseIterator`](../../docs/core_catalog/bindings/image.lm2#L100781)
- [`image\WebPGetDemuxVersion`](../../docs/core_catalog/bindings/image.lm2#L100794)
- [`image\gd_close_gif`](../../docs/core_catalog/bindings/image.lm2#L100890)
- [`image\gd_get_frame`](../../docs/core_catalog/bindings/image.lm2#L100891)
- [`image\gd_is_bgcolor`](../../docs/core_catalog/bindings/image.lm2#L100892)
- [`image\gd_render_frame`](../../docs/core_catalog/bindings/image.lm2#L100894)
- [`image\gd_rewind`](../../docs/core_catalog/bindings/image.lm2#L100895)
- [`image\nsgif_create`](../../docs/core_catalog/bindings/image.lm2#L101001) — Create the NSGIF object.
- [`image\nsgif_data_complete`](../../docs/core_catalog/bindings/image.lm2#L101002) — Tell libnsgif that all the gif data has been provided.
- [`image\nsgif_data_scan`](../../docs/core_catalog/bindings/image.lm2#L101003) — Scan the source image data.
- [`image\nsgif_destroy`](../../docs/core_catalog/bindings/image.lm2#L101004) — Free a NSGIF object.
- [`image\nsgif_frame_prepare`](../../docs/core_catalog/bindings/image.lm2#L101006) — Prepare to show a frame.
- [`image\nsgif_get_frame_info`](../../docs/core_catalog/bindings/image.lm2#L101007) — Get information about a GIF from an nsgif_t object.
- [`image\nsgif_get_info`](../../docs/core_catalog/bindings/image.lm2#L101008) — Get information about a GIF from an nsgif_t object.
- [`image\nsgif_global_palette`](../../docs/core_catalog/bindings/image.lm2#L101009) — Get the global colour palette.
- [`image\nsgif_local_palette`](../../docs/core_catalog/bindings/image.lm2#L101010) — Get the local colour palette for a frame.
- [`image\nsgif_reset`](../../docs/core_catalog/bindings/image.lm2#L101011) — Reset a GIF animation.
- [`image\nsgif_set_frame_delay_behaviour`](../../docs/core_catalog/bindings/image.lm2#L101012) — Configure handling of small frame delays.
- [`image\nsgif_str_disposal`](../../docs/core_catalog/bindings/image.lm2#L101013) — Convert a disposal method to a string.
- [`image\nsgif_strerror`](../../docs/core_catalog/bindings/image.lm2#L101014) — Convert an error code to a string.

<a id="example-capi_f3edcc8f2606fd75"></a>
#### Example: `image\gd_is_bgcolor`

Recognize the palette background color [10, 20, 30].

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: image\gifdec\prepared\gd_is_bgcolor(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `gif` | Live gd_GIF whose active palette entry at bgindex contains RGB bytes [10,20,30]. |
| `color` | Three readable uint8_t bytes [10,20,30]. |

Conditions of this example:

- Keep the decoder and active palette alive; do not substitute a color from a different palette.

The example check expects: `1`.

[LMX example](../../docs/core_catalog/bindings/graphics_gifdec.help.lmx#L49) · [LMX test](../../docs/core_catalog/bindings/graphics_gifdec.help.lmx#L65)

<a id="example-capi_7824027916fd19fc"></a>
#### Example: `image\nsgif_local_palette`

A valid frame that uses only the global palette reports no local palette.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: image\libnsgif\prepared\nsgif_local_palette(request := activeRequest)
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

[LMX example](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.help.lmx#L61) · [LMX test](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.help.lmx#L82)

<a id="family-animation-write"></a>
### Creating an animation

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `gif`, `handle` | Active animation, decoder or container state. |
| `width`, `height` | Width and height in pixels. A conversion specifies its input and output dimensions separately. |
| `rgba`, `pixelData`, `pitchInBytes` | Container input/output data or frame pixels; pitchInBytes specifies byte row stride. |
| `centiSecondsPerFrame`, `delayCsec`, `repeat` | Frame duration in hundredths of a second, animation repetition and disposal of the preceding frame. |
| `quality`, `localPalette`, `palSize` | Palette, pixel format, quality/container options and ownership of copied data. |
| `filePointer`, `filename`, `func`, `result` | Output sink or storage for the result, changed region and error code. |

- [`image\jo_gif_end`](../../docs/core_catalog/bindings/image.lm2#L100907)
- [`image\jo_gif_frame`](../../docs/core_catalog/bindings/image.lm2#L100908)
- [`image\jo_gif_start`](../../docs/core_catalog/bindings/image.lm2#L100909)
- [`image\msf_gif_begin`](../../docs/core_catalog/bindings/image.lm2#L100986)
- [`image\msf_gif_begin_to_file`](../../docs/core_catalog/bindings/image.lm2#L100987)
- [`image\msf_gif_end`](../../docs/core_catalog/bindings/image.lm2#L100988)
- [`image\msf_gif_end_to_file`](../../docs/core_catalog/bindings/image.lm2#L100989)
- [`image\msf_gif_frame`](../../docs/core_catalog/bindings/image.lm2#L100990)
- [`image\msf_gif_frame_to_file`](../../docs/core_catalog/bindings/image.lm2#L100991)
- [`image\msf_gif_free`](../../docs/core_catalog/bindings/image.lm2#L100992)

<a id="example-capi_004a3b6330597532"></a>
#### Example: `image\jo_gif_start`

Create a 16 by 16 GIF, append a frame, finalize it and check GIF89a header dimensions and trailer.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: image\jo_gif\prepared\jo_gif_start(request := activeRequest)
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

[LMX example](../../docs/core_catalog/bindings/media_jo_gif.help.lmx#L73) · [LMX test](../../docs/core_catalog/bindings/media_jo_gif.help.lmx#L109)

<a id="example-capi_a98b7ab22c3a203c"></a>
#### Example: `image\msf_gif_begin`

Start a 16 by 16 GIF and verify its generated GIF89a logical-screen header.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: image\msf_gif\prepared\msf_gif_begin(request := activeRequest)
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

[LMX example](../../docs/core_catalog/bindings/graphics_msf_gif.help.lmx#L62) · [LMX test](../../docs/core_catalog/bindings/graphics_msf_gif.help.lmx#L93)

<a id="family-animation-data"></a>
### Animation data storage

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `webp_data`, `src`, `dst` | WebP byte-array description; copying reads src and gives dst its own copy. Clear releases the selected description’s data. |

- [`image\WebPDataClear`](../../docs/core_catalog/bindings/image.lm2#L100753)
- [`image\WebPDataCopy`](../../docs/core_catalog/bindings/image.lm2#L100754)
- [`image\WebPDataInit`](../../docs/core_catalog/bindings/image.lm2#L100755)

<a id="family-animation-container"></a>
### WebP container frames and chunks

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3` | WebPMuxCreateInternal takes an input bitstream, copy-data flag and ABI version. WebPNewInternal has only arg1, the ABI version. |
| `mux` | Active animation, decoder or container state. |
| `width`, `height` | Width and height in pixels. A conversion specifies its input and output dimensions separately. |
| `bitstream`, `chunk_data`, `assembled_data` | Container input/output data or frame pixels; pitchInBytes specifies byte row stride. |
| `frame`, `nth`, `fourcc`, `id`, `num_elements` | Frame/chunk index, chunk identifier and storage for its description or count. |
| `params`, `flags`, `copy_data` | Palette, pixel format, quality/container options and ownership of copied data. |

- [`image\WebPGetMuxVersion`](../../docs/core_catalog/bindings/image.lm2#L100799)
- [`image\WebPMuxAssemble`](../../docs/core_catalog/bindings/image.lm2#L100823)
- [`image\WebPMuxCreate`](../../docs/core_catalog/bindings/image.lm2#L100824)
- [`image\WebPMuxCreateInternal`](../../docs/core_catalog/bindings/image.lm2#L100825)
- [`image\WebPMuxDelete`](../../docs/core_catalog/bindings/image.lm2#L100826)
- [`image\WebPMuxDeleteChunk`](../../docs/core_catalog/bindings/image.lm2#L100827)
- [`image\WebPMuxDeleteFrame`](../../docs/core_catalog/bindings/image.lm2#L100828)
- [`image\WebPMuxGetAnimationParams`](../../docs/core_catalog/bindings/image.lm2#L100829)
- [`image\WebPMuxGetCanvasSize`](../../docs/core_catalog/bindings/image.lm2#L100830)
- [`image\WebPMuxGetChunk`](../../docs/core_catalog/bindings/image.lm2#L100831)
- [`image\WebPMuxGetFeatures`](../../docs/core_catalog/bindings/image.lm2#L100832)
- [`image\WebPMuxGetFrame`](../../docs/core_catalog/bindings/image.lm2#L100833)
- [`image\WebPMuxNew`](../../docs/core_catalog/bindings/image.lm2#L100834)
- [`image\WebPMuxNumChunks`](../../docs/core_catalog/bindings/image.lm2#L100835)
- [`image\WebPMuxPushFrame`](../../docs/core_catalog/bindings/image.lm2#L100836)
- [`image\WebPMuxSetAnimationParams`](../../docs/core_catalog/bindings/image.lm2#L100837)
- [`image\WebPMuxSetCanvasSize`](../../docs/core_catalog/bindings/image.lm2#L100838)
- [`image\WebPMuxSetChunk`](../../docs/core_catalog/bindings/image.lm2#L100839)
- [`image\WebPMuxSetImage`](../../docs/core_catalog/bindings/image.lm2#L100840)
- [`image\WebPNewInternal`](../../docs/core_catalog/bindings/image.lm2#L100841)

<a id="family-animation-frame"></a>
### Drawing a rectangular outline

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `oc` | Destination canvas. |
| `x`, `y`, `w`, `h` | Outline top-left position, width and height in pixels. |
| `color` | Packed outline color. |
| `thiccness` | Outline thickness in pixels. |

- [`image\olivec_frame`](../../docs/core_catalog/bindings/image.lm2#L101021)

[All operator groups](../operators.en.md) · [Images](image.en.md)
