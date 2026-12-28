# Frames and animation

Frames and animation — the gifdec, jo_gif, LibNSGIF, libwebp, msf_gif and Olive.c libraries.

[All operator groups](../operators.en.md) · [Images](image.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| gifdec | [Help](../../docs/core_catalog/bindings/graphics_gifdec.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_gifdec.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2503) | Decode GIF frames and compose RGB canvases using a live GIF decoder and its active palette. |
| msf_gif | [Help](../../docs/core_catalog/bindings/graphics_msf_gif.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_msf_gif.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L69866) | Encode animated GIF frames into owned memory buffers, with explicit encoder and result cleanup. |
| Olive.c | [Help](../../docs/core_catalog/bindings/graphics_olive.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_olive.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L70110) | Draw into caller-owned pixel canvases with explicit width, height and row stride. |
| jo_gif | [Help](../../docs/core_catalog/bindings/media_jo_gif.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_jo_gif.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L64132) | Writing images and animations to GIF. |
| libwebp | [Help](../../docs/core_catalog/bindings/media_libwebp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_libwebp.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L65726) | WebP encoding and decoding, color conversion and animation containers. |
| LibNSGIF | [Help](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.help.lm2) · [Example](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L64377) | Scan and decode animated GIF data, distinguishing global palettes from per-frame palettes. |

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

- [`image.WebPDemux`](../../docs/core_catalog/bindings/image.lm2#L68352)

  Parses the full WebP file given by 'data'. For single images the WebP file header alone or the file header and the chunk header may be absent. Returns a WebPDemuxer object on successful parse, NULL otherwise.

  **Call shape [`WebPDemux`](../../docs/core_catalog/bindings/image.lm2#L68352):**

  ```lm2
  image.libwebp\WebPDemux(input_data)
  ```

  **Implementation in header:** [demux.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-97) · [LMX adapter: image.lm2:68345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68345)

  Source: [demux.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-94) · [LMX adapter: image.lm2:68345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68345) · [demux.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-97) · [LMX adapter: image.lm2:68345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68345)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_3204c87f4198c840).

  <a id="reading-method-capi_3204c87f4198c840"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPDemuxDelete`](../../docs/core_catalog/bindings/image.lm2#L68175)

  Frees memory associated with 'dmux'.

  **Call shape [`WebPDemuxDelete`](../../docs/core_catalog/bindings/image.lm2#L68175):**

  ```lm2
  image.libwebp\WebPDemuxDelete(input_dmux)
  ```

  **C implementation:** [demux.c:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-767)

  Source: [demux.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-114) · [LMX adapter: image.lm2:68170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68170) · [demux.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-115) · [LMX adapter: image.lm2:68170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68170)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_fdd599e080b05f82).

  <a id="reading-method-capi_fdd599e080b05f82"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPDemuxGetChunk`](../../docs/core_catalog/bindings/image.lm2#L67605)

  Retrieves the 'chunk_number' instance of the chunk with id 'fourcc' from 'dmux'. 'fourcc' is a character array containing the fourcc of the chunk to return, e.g., "ICCP", "XMP ", "EXIF", etc. Setting 'chunk_number' equal to 0 will return the last chunk in a set. Returns true if the chunk is found, false otherwise. Image related chunk payloads are accessed through WebPDemuxGetFrame() and related functions. Call WebPDemuxReleaseChunkIterator() when use of the iterator is complete. NOTE: 'dmux' must persist for the lifetime of the iterator.

  **Call shape [`WebPDemuxGetChunk`](../../docs/core_catalog/bindings/image.lm2#L67605):**

  ```lm2
  image.libwebp\WebPDemuxGetChunk(input_dmux input_fourcc input_chunk_number input_iter)
  ```

  **C implementation:** [demux.c:947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-947)

  Source: [demux.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-199) · [LMX adapter: image.lm2:67590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67590) · [demux.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-208) · [LMX adapter: image.lm2:67590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67590)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_b6c544d4c0221619).

  <a id="reading-method-capi_b6c544d4c0221619"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPDemuxGetFrame`](../../docs/core_catalog/bindings/image.lm2#L67623)

  Retrieves frame 'frame_number' from 'dmux'. 'iter->fragment' points to the frame on return from this function. Setting 'frame_number' equal to 0 will return the last frame of the image. Returns false if 'dmux' is NULL or frame 'frame_number' is not present. Call WebPDemuxReleaseIterator() when use of the iterator is complete. NOTE: 'dmux' must persist for the lifetime of 'iter'.

  **Call shape [`WebPDemuxGetFrame`](../../docs/core_catalog/bindings/image.lm2#L67623):**

  ```lm2
  image.libwebp\WebPDemuxGetFrame(input_dmux input_frame_number input_iter)
  ```

  **C implementation:** [demux.c:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-875)

  Source: [demux.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-164) · [LMX adapter: image.lm2:67610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67610) · [demux.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-170) · [LMX adapter: image.lm2:67610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67610)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_91749a3286fe859c).

  <a id="reading-method-capi_91749a3286fe859c"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPDemuxGetI`](../../docs/core_catalog/bindings/image.lm2#L67585)

  Get the 'feature' value from the 'dmux'. NOTE: values are only valid if WebPDemux() was used or WebPDemuxPartial() returned a state > WEBP_DEMUX_PARSING_HEADER. If 'feature' is WEBP_FF_FORMAT_FLAGS, the returned value is a bit-wise combination of WebPFeatureFlags values. If 'feature' is WEBP_FF_LOOP_COUNT, WEBP_FF_BACKGROUND_COLOR, the returned value is only meaningful if the bitstream is animated.

  **Call shape [`WebPDemuxGetI`](../../docs/core_catalog/bindings/image.lm2#L67585):**

  ```lm2
  image.libwebp\WebPDemuxGetI(input_dmux input_feature)
  ```

  **C implementation:** [demux.c:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-787)

  Source: [demux.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-133) · [LMX adapter: image.lm2:67573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67573) · [demux.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-140) · [LMX adapter: image.lm2:67573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67573)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_299a4f1be02a42b0).

  <a id="reading-method-capi_299a4f1be02a42b0"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPDemuxInternal`](../../docs/core_catalog/bindings/image.lm2#L67503)

  Internal, version-checked, entry point

  **Call shape [`WebPDemuxInternal`](../../docs/core_catalog/bindings/image.lm2#L67503):**

  ```lm2
  image.libwebp\WebPDemuxInternal(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [demux.c:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-708)

  Source: [demux.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-90) · [LMX adapter: image.lm2:67491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67491) · [demux.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-91) · [LMX adapter: image.lm2:67491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67491)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_7d7641b573db065d).

  <a id="reading-method-capi_7d7641b573db065d"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPDemuxNextChunk`](../../docs/core_catalog/bindings/image.lm2#L68074)

  Sets 'iter->chunk' to point to the next ('iter->chunk_num' + 1) or previous ('iter->chunk_num' - 1) chunk. These functions do not loop. Returns true on success, false otherwise.

  **Call shape [`WebPDemuxNextChunk`](../../docs/core_catalog/bindings/image.lm2#L68074):**

  ```lm2
  image.libwebp\WebPDemuxNextChunk(input_iter)
  ```

  **C implementation:** [demux.c:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-957)

  Source: [demux.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-213) · [LMX adapter: image.lm2:68067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68067) · [demux.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-216) · [LMX adapter: image.lm2:68067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68067)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_10a1fda2e3ec0ba4).

  <a id="reading-method-capi_10a1fda2e3ec0ba4"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPDemuxNextFrame`](../../docs/core_catalog/bindings/image.lm2#L68198)

  Sets 'iter->fragment' to point to the next ('iter->frame_num' + 1) or previous ('iter->frame_num' - 1) frame. These functions do not loop. Returns true on success, false otherwise.

  **Call shape [`WebPDemuxNextFrame`](../../docs/core_catalog/bindings/image.lm2#L68198):**

  ```lm2
  image.libwebp\WebPDemuxNextFrame(input_iter)
  ```

  **C implementation:** [demux.c:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-883)

  Source: [demux.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-173) · [LMX adapter: image.lm2:68191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68191) · [demux.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-176) · [LMX adapter: image.lm2:68191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68191)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_5524db8ae23c92ae).

  <a id="reading-method-capi_5524db8ae23c92ae"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPDemuxPartial`](../../docs/core_catalog/bindings/image.lm2#L67533)

  Parses the possibly incomplete WebP file given by 'data'. If 'state' is non-NULL it will be set to indicate the status of the demuxer. Returns NULL in case of error or if there isn't enough data to start parsing; and a WebPDemuxer object on successful parse. Note that WebPDemuxer keeps internal pointers to 'data' memory segment. If this data is volatile, the demuxer object should be deleted (by calling WebPDemuxDelete()) and WebPDemuxPartial() called again on the new data. This is usually an inexpensive operation.

  **Call shape [`WebPDemuxPartial`](../../docs/core_catalog/bindings/image.lm2#L67533):**

  ```lm2
  image.libwebp\WebPDemuxPartial(input_data input_state)
  ```

  **Implementation in header:** [demux.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-109) · [LMX adapter: image.lm2:67521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67521)

  Source: [demux.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-101) · [LMX adapter: image.lm2:67521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67521) · [demux.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-109) · [LMX adapter: image.lm2:67521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67521)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_8fd0075f38566ecf).

  <a id="reading-method-capi_8fd0075f38566ecf"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPDemuxPrevChunk`](../../docs/core_catalog/bindings/image.lm2#L68079)

  **Call shape [`WebPDemuxPrevChunk`](../../docs/core_catalog/bindings/image.lm2#L68079):**

  ```lm2
  image.libwebp\WebPDemuxPrevChunk(input_iter)
  ```

  **C implementation:** [demux.c:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-966)

  Source: [demux.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-217) · [LMX adapter: image.lm2:68067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68067)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_698356ffdf68dc4a).

  <a id="reading-method-capi_698356ffdf68dc4a"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPDemuxPrevFrame`](../../docs/core_catalog/bindings/image.lm2#L68203)

  **Call shape [`WebPDemuxPrevFrame`](../../docs/core_catalog/bindings/image.lm2#L68203):**

  ```lm2
  image.libwebp\WebPDemuxPrevFrame(input_iter)
  ```

  **C implementation:** [demux.c:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-888)

  Source: [demux.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-177) · [LMX adapter: image.lm2:68191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68191)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_76f0738567f8ad79).

  <a id="reading-method-capi_76f0738567f8ad79"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPDemuxReleaseChunkIterator`](../../docs/core_catalog/bindings/image.lm2#L68089)

  Releases any memory associated with 'iter'. Must be called before destroying the associated WebPDemuxer with WebPDemuxDelete().

  **Call shape [`WebPDemuxReleaseChunkIterator`](../../docs/core_catalog/bindings/image.lm2#L68089):**

  ```lm2
  image.libwebp\WebPDemuxReleaseChunkIterator(input_iter)
  ```

  **C implementation:** [demux.c:975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-975)

  Source: [demux.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-219) · [LMX adapter: image.lm2:68083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68083) · [demux.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-222) · [LMX adapter: image.lm2:68083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68083)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_20a1b105fc736cfa).

  <a id="reading-method-capi_20a1b105fc736cfa"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPDemuxReleaseIterator`](../../docs/core_catalog/bindings/image.lm2#L68213)

  Releases any memory associated with 'iter'. Must be called before any subsequent calls to WebPDemuxGetChunk() on the same iter. Also, must be called before destroying the associated WebPDemuxer with WebPDemuxDelete().

  **Call shape [`WebPDemuxReleaseIterator`](../../docs/core_catalog/bindings/image.lm2#L68213):**

  ```lm2
  image.libwebp\WebPDemuxReleaseIterator(input_iter)
  ```

  **C implementation:** [demux.c:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-894)

  Source: [demux.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-179) · [LMX adapter: image.lm2:68207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68207) · [demux.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-183) · [LMX adapter: image.lm2:68207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68207)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_ad8121c5f1924fc7).

  <a id="reading-method-capi_ad8121c5f1924fc7"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPGetDemuxVersion`](../../docs/core_catalog/bindings/image.lm2#L67959)

  ------------------------------------------------------------------------------

  **Call shape [`WebPGetDemuxVersion`](../../docs/core_catalog/bindings/image.lm2#L67959):**

  ```lm2
  image.libwebp\WebPGetDemuxVersion()
  ```

  <a id="worked-capi_63dd141c89e87558"></a>
  **LMX example · `WebPGetDemuxVersion`**

  Compare the version number with a previously recorded `expectedVersion`.

  ```lm2
  int:
      versionCode := image.libwebp\WebPGetDemuxVersion()
      sameVersion := versionCode = expectedVersion
  ```

  If they differ, both numbers remain available for display.

  <details>
  <summary>Details from the library documentation</summary>

  Returns the version number of the demux library, packed in hexadecimal using
  8bits for each of major/minor/revision. E.g: v2.5.7 is 0x020507.

  </details>

  **C implementation:** [demux.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-105)

  Source: [demux.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-73) · [LMX adapter: image.lm2:67940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67940) · [demux.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-77) · [LMX adapter: image.lm2:67940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67940)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_63dd141c89e87558).

  <a id="reading-method-capi_63dd141c89e87558"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gd_close_gif`](../../docs/core_catalog/bindings/image.lm2#L2554)

  **Call shape [`gd_close_gif`](../../docs/core_catalog/bindings/image.lm2#L2554):**

  ```lm2
  image.gifdec\gd_close_gif(input_gif)
  ```

  **C implementation:** [gifdec.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=en#line-525)

  Source: [gifdec.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=en#line-50) · [LMX adapter: image.lm2:2550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2550) · [gifdec.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=en#line-50) · [LMX adapter: image.lm2:2550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2550)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_gifdec.md#method-capi_4de055fe79192dc9).

  <a id="reading-method-capi_4de055fe79192dc9"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gd_get_frame`](../../docs/core_catalog/bindings/image.lm2#L2546)

  Return 1 if got a frame; 0 if got GIF trailer; -1 if error.

  **Call shape [`gd_get_frame`](../../docs/core_catalog/bindings/image.lm2#L2546):**

  ```lm2
  image.gifdec\gd_get_frame(input_gif)
  ```

  **C implementation:** [gifdec.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=en#line-486)

  Source: [gifdec.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=en#line-484) · [gifdec.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=en#line-46) · [LMX adapter: image.lm2:2540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2540)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_gifdec.md#method-capi_d4936fc32c91ea9e).

  <a id="reading-method-capi_d4936fc32c91ea9e"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gd_is_bgcolor`](../../docs/core_catalog/bindings/image.lm2#L2535)

  **Call shape [`gd_is_bgcolor`](../../docs/core_catalog/bindings/image.lm2#L2535):**

  ```lm2
  image.gifdec\gd_is_bgcolor(input_gif input_color)
  ```

  **C implementation:** [gifdec.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=en#line-513)

  Source: [gifdec.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=en#line-48) · [LMX adapter: image.lm2:2528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2528) · [gifdec.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=en#line-48) · [LMX adapter: image.lm2:2528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2528)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_gifdec.md#method-capi_f3edcc8f2606fd75).

  <a id="reading-method-capi_f3edcc8f2606fd75"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gd_render_frame`](../../docs/core_catalog/bindings/image.lm2#L2523)

  **Call shape [`gd_render_frame`](../../docs/core_catalog/bindings/image.lm2#L2523):**

  ```lm2
  image.gifdec\gd_render_frame(input_gif input_buffer)
  ```

  **C implementation:** [gifdec.c:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=en#line-506)

  Source: [gifdec.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=en#line-47) · [LMX adapter: image.lm2:2517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2517) · [gifdec.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=en#line-47) · [LMX adapter: image.lm2:2517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2517)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_gifdec.md#method-capi_7201a249ce2ea2f3).

  <a id="reading-method-capi_7201a249ce2ea2f3"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gd_rewind`](../../docs/core_catalog/bindings/image.lm2#L2559)

  **Call shape [`gd_rewind`](../../docs/core_catalog/bindings/image.lm2#L2559):**

  ```lm2
  image.gifdec\gd_rewind(input_gif)
  ```

  **C implementation:** [gifdec.c:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=en#line-519)

  Source: [gifdec.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=en#line-49) · [LMX adapter: image.lm2:2550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2550) · [gifdec.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=en#line-49) · [LMX adapter: image.lm2:2550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2550)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_gifdec.md#method-capi_873df9178571cf2c).

  <a id="reading-method-capi_873df9178571cf2c"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.nsgif_create`](../../docs/core_catalog/bindings/image.lm2#L64404)

  Create the NSGIF object.

  **Result:** NSGIF_OK on success, or appropriate error otherwise.

  **Call shape [`nsgif_create`](../../docs/core_catalog/bindings/image.lm2#L64404):**

  ```lm2
  image.libnsgif\nsgif_create(input_bitmap_vt input_bitmap_fmt input_gif_out)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  exported function documented in nsgif.h

  </details>

  **C implementation:** [gif.c:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1492)

  Source: [gif.c:1491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1491) · [nsgif.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-251) · [LMX adapter: image.lm2:64393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64393)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.md#method-capi_98e336c155c20086).

  <a id="reading-method-capi_98e336c155c20086"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.nsgif_data_complete`](../../docs/core_catalog/bindings/image.lm2#L64558)

  Tell libnsgif that all the gif data has been provided.

  **Call shape [`nsgif_data_complete`](../../docs/core_catalog/bindings/image.lm2#L64558):**

  ```lm2
  image.libnsgif\nsgif_data_complete(input_gif)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Call this after calling `nsgif_data_scan` with the the entire GIF
  source data. You can call `nsgif_data_scan` multiple times up until
  this is called, and after this is called, `nsgif_data_scan` will
  return an error.

  You can decode a GIF before this is called, however, it will fail to
  decode any truncated final frame data and will not perform loops when
  driven via `nsgif_frame_prepare` (because it doesn't know if there
  will be more frames supplied in future data).

  exported function documented in nsgif.h

  </details>

  **C implementation:** [gif.c:1767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1767)

  Source: [gif.c:1766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1766) · [nsgif.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-306) · [LMX adapter: image.lm2:64553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64553)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.md#method-capi_246cd58d9ad18755).

  <a id="reading-method-capi_246cd58d9ad18755"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.nsgif_data_scan`](../../docs/core_catalog/bindings/image.lm2#L64483)

  Scan the source image data.

  **Result:** NSGIF_OK on success, or appropriate error otherwise.

  **Call shape [`nsgif_data_scan`](../../docs/core_catalog/bindings/image.lm2#L64483):**

  ```lm2
  image.libnsgif\nsgif_data_scan(input_gif input_size input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is used to feed the source data into LibNSGIF. This must be called
  before calling `nsgif_frame_decode`.

  It can be called multiple times with, with increasing sizes. If it is called
  several times, as more data is available (e.g. slow network fetch) the data
  already given to `nsgif_data_scan` must be provided each time.

  Once all the data has been provided, call `nsgif_data_complete`.

  For example, if you call `nsgif_data_scan` with 25 bytes of data, and then
  fetch another 10 bytes, you would need to call `nsgif_data_scan` with a
  size of 35 bytes, and the whole 35 bytes must be contiguous memory. It is
  safe to `realloc` the source buffer between calls to `nsgif_data_scan`.
  (The actual data pointer is allowed to be different.)

  If an error occurs, all previously scanned frames are retained.

  Note that an error returned from this function is purely informational.
  So long as at least one frame is available, you can display frames.

  exported function documented in nsgif.h

  </details>

  **C implementation:** [gif.c:1612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1612)

  Source: [gif.c:1611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1611) · [nsgif.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-272) · [LMX adapter: image.lm2:64472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64472)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.md#method-capi_2c56dfa10ef8b568).

  <a id="reading-method-capi_2c56dfa10ef8b568"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.nsgif_destroy`](../../docs/core_catalog/bindings/image.lm2#L64564)

  Free a NSGIF object.

  **Call shape [`nsgif_destroy`](../../docs/core_catalog/bindings/image.lm2#L64564):**

  ```lm2
  image.libnsgif\nsgif_destroy(input_gif)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  exported function documented in nsgif.h

  </details>

  **C implementation:** [gif.c:1387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1387)

  Source: [gif.c:1386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1386) · [nsgif.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-265) · [LMX adapter: image.lm2:64553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64553)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.md#method-capi_f91738f806f53732).

  <a id="reading-method-capi_f91738f806f53732"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.nsgif_frame_prepare`](../../docs/core_catalog/bindings/image.lm2#L64467)

  Prepare to show a frame.

  **Result:** NSGIF_OK on success, or appropriate error otherwise.

  **Call shape [`nsgif_frame_prepare`](../../docs/core_catalog/bindings/image.lm2#L64467):**

  ```lm2
  image.libnsgif\nsgif_frame_prepare(input_gif input_area input_delay_cs input_frame_new)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If this is the last frame of an animation with a finite loop count, the
  returned `delay_cs` will be `NSGIF_INFINITE`, indicating that the frame
  should be shown forever.

  Note that if `nsgif_data_complete` has not been called on this gif,
  animated GIFs will not loop back to the start. Instead it will return
  NSGIF_ERR_END_OF_DATA.

  exported function documented in nsgif.h

  </details>

  **C implementation:** [gif.c:1877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1877)

  Source: [gif.c:1876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1876) · [nsgif.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-324) · [LMX adapter: image.lm2:64455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64455)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.md#method-capi_f79d51bb6df6f93e).

  <a id="reading-method-capi_f79d51bb6df6f93e"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.nsgif_get_frame_info`](../../docs/core_catalog/bindings/image.lm2#L64418)

  Get information about a GIF from an `nsgif_t` object.

  **Result:** The gif frame info, or NULL on error.

  **Call shape [`nsgif_get_frame_info`](../../docs/core_catalog/bindings/image.lm2#L64418):**

  ```lm2
  image.libnsgif\nsgif_get_frame_info(input_gif input_frame)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  exported function documented in nsgif.h

  </details>

  **C implementation:** [gif.c:1994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1994)

  Source: [gif.c:1993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1993) · [nsgif.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-452) · [LMX adapter: image.lm2:64409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64409)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.md#method-capi_033b2f8e2b6ab4f6).

  <a id="reading-method-capi_033b2f8e2b6ab4f6"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.nsgif_get_info`](../../docs/core_catalog/bindings/image.lm2#L64537)

  Get information about a GIF from an `nsgif_t` object.

  **Result:** The gif info, or NULL on error.

  **Call shape [`nsgif_get_info`](../../docs/core_catalog/bindings/image.lm2#L64537):**

  ```lm2
  image.libnsgif\nsgif_get_info(input_gif)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  exported function documented in nsgif.h

  </details>

  **C implementation:** [gif.c:1988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1988)

  Source: [gif.c:1987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1987) · [nsgif.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-443) · [LMX adapter: image.lm2:64530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64530)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.md#method-capi_ee651b4a8b37800a).

  <a id="reading-method-capi_ee651b4a8b37800a"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.nsgif_global_palette`](../../docs/core_catalog/bindings/image.lm2#L64432)

  Get the global colour palette.

  **Call shape [`nsgif_global_palette`](../../docs/core_catalog/bindings/image.lm2#L64432):**

  ```lm2
  image.libnsgif\nsgif_global_palette(input_gif input_table input_entries)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the GIF has no global colour table, this will return the default
  colour palette.

  Colours in same pixel format as `nsgif_bitmap_t`.

  exported function documented in nsgif.h

  </details>

  **C implementation:** [gif.c:2006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-2006)

  Source: [gif.c:2005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-2005) · [nsgif.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-464) · [LMX adapter: image.lm2:64423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64423)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.md#method-capi_7ced7007f6340456).

  <a id="reading-method-capi_7ced7007f6340456"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.nsgif_local_palette`](../../docs/core_catalog/bindings/image.lm2#L64450)

  Get the local colour palette for a frame.

  **Result:** true if a palette is returned, false otherwise.

  **Call shape [`nsgif_local_palette`](../../docs/core_catalog/bindings/image.lm2#L64450):**

  ```lm2
  image.libnsgif\nsgif_local_palette(input_gif input_frame input_table input_entries)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Frames may have no local palette. In this case they use the global palette.
  This function returns false if the frame has no local palette.

  Colours in same pixel format as `nsgif_bitmap_t`.

  exported function documented in nsgif.h

  </details>

  **C implementation:** [gif.c:2018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-2018)

  Source: [gif.c:2017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-2017) · [nsgif.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-481) · [LMX adapter: image.lm2:64437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64437)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.md#method-capi_7824027916fd19fc).

  <a id="reading-method-capi_7824027916fd19fc"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.nsgif_reset`](../../docs/core_catalog/bindings/image.lm2#L64549)

  Reset a GIF animation.

  **Result:** NSGIF_OK on success, or appropriate error otherwise.

  **Call shape [`nsgif_reset`](../../docs/core_catalog/bindings/image.lm2#L64549):**

  ```lm2
  image.libnsgif\nsgif_reset(input_gif)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Some animations are only meant to loop N times, and then show the
  final frame forever. This function resets the loop and frame counters,
  so that the animation can be replayed without the overhead of recreating
  the `nsgif_t` object and rescanning the raw data.

  </details>

  **C implementation:** [gif.c:1867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1867)

  Source: [nsgif.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-363) · [LMX adapter: image.lm2:64542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64542) · [nsgif.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-375) · [LMX adapter: image.lm2:64542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64542)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.md#method-capi_5acdbee38771f57c).

  <a id="reading-method-capi_5acdbee38771f57c"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.nsgif_set_frame_delay_behaviour`](../../docs/core_catalog/bindings/image.lm2#L64496)

  Configure handling of small frame delays.

  **Call shape [`nsgif_set_frame_delay_behaviour`](../../docs/core_catalog/bindings/image.lm2#L64496):**

  ```lm2
  image.libnsgif\nsgif_set_frame_delay_behaviour(input_gif input_delay_min input_delay_default)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Historically people created GIFs with a tiny frame delay, however the slow
  hardware of the time meant they actually played much slower. As computers
  sped up, to prevent animations playing faster than intended, decoders came
  to ignore overly small frame delays.

  By default a `nsgif_frame_prepare`() managed animation will override
  frame delays of less than 2 centiseconds with a default frame delay of
  10 centiseconds. This matches the behaviour of web browsers and other
  renderers.

  Both the minimum and the default values can be overridden for a given GIF
  by the client. To get frame delays exactly as specified by the GIF file, set
  `delay_min` to zero.

  Note that this does not affect the frame delay in the frame info
  (`nsgif_frame_info_t`) structure, which will always contain values
  specified by the GIF.

  exported function documented in nsgif.h

  </details>

  **C implementation:** [gif.c:1518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1518)

  Source: [gif.c:1517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1517) · [nsgif.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-501) · [LMX adapter: image.lm2:64488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64488)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.md#method-capi_d009b30a7b436657).

  <a id="reading-method-capi_d009b30a7b436657"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.nsgif_str_disposal`](../../docs/core_catalog/bindings/image.lm2#L64388)

  Convert a disposal method to a string.

  **Result:** String representation of given disposal method.

  **Call shape [`nsgif_str_disposal`](../../docs/core_catalog/bindings/image.lm2#L64388):**

  ```lm2
  image.libnsgif\nsgif_str_disposal(input_disposal)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  exported function documented in nsgif.h

  </details>

  **C implementation:** [gif.c:2065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-2065)

  Source: [gif.c:2064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-2064) · [nsgif.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-414) · [LMX adapter: image.lm2:64381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64381)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.md#method-capi_2c8edb29c9478e34).

  <a id="reading-method-capi_2c8edb29c9478e34"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.nsgif_strerror`](../../docs/core_catalog/bindings/image.lm2#L64525)

  Convert an error code to a string.

  **Result:** String representation of given error code.

  **Call shape [`nsgif_strerror`](../../docs/core_catalog/bindings/image.lm2#L64525):**

  ```lm2
  image.libnsgif\nsgif_strerror(input_err)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  exported function documented in nsgif.h

  </details>

  **C implementation:** [gif.c:2043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-2043)

  Source: [gif.c:2042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-2042) · [nsgif.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-243) · [LMX adapter: image.lm2:64518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64518)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.md#method-capi_8e35f8b1b5e35732).

  <a id="reading-method-capi_8e35f8b1b5e35732"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

<a id="example-capi_f3edcc8f2606fd75"></a>
#### LMX example · `gd_is_bgcolor`

In the active GIF palette the background has components 10, 20 and 30. Supply three bytes in red, green, blue order.

```lm2
IsBackground:
    gif :@image.gifdec\gd_GIF
    rgb :@[]uint8_t
    return: int
    run:
        return: image.gifdec\gd_is_bgcolor(gif rgb)
```

The result 1 confirms a match with the current palette’s background.

[`gd_is_bgcolor`](../../docs/core_catalog/bindings/help/graphics_gifdec.md#method-capi_f3edcc8f2606fd75) · [Reference inputs](../../docs/core_catalog/bindings/graphics_gifdec.help.lm2#L51) · [Call check](../../docs/core_catalog/bindings/graphics_gifdec.help.lm2#L65)

**Practical examples**

- [Read a GIF frame and rewind](../../docs/core_catalog/bindings/help/graphics_gifdec.md#scenario-more_systems_gif_single_frame)

<a id="example-capi_7824027916fd19fc"></a>
#### LMX example · `nsgif_local_palette`

The first frame of a parsed GIF uses the global palette. Ask for frame 0’s own palette with room for `NSGIF_MAX_COLOURS` colours and a count field.

```lm2
HasLocalPalette:
    const: gif :@image.libnsgif\nsgif_t
    palette :@[]uint32_t
    entries :@size_t
    return: native_bool
    run:
        frame :uint32_t 0
        return: image.libnsgif\nsgif_local_palette(gif frame palette entries)
```

The method returns false. The frame has no local palette, so use the global palette.

[`nsgif_local_palette`](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.md#method-capi_7824027916fd19fc) · [Reference inputs](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.help.lm2#L65) · [Call check](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.help.lm2#L87)

**Practical examples**

- [Decode a GIF frame](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.md#scenario-more_data_nsgif_frame)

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

- [`image.jo_gif_end`](../../docs/core_catalog/bindings/image.lm2#L64178)

  gif | the state (returned from jo_gif_start)

  **Call shape [`jo_gif_end`](../../docs/core_catalog/bindings/image.lm2#L64178):**

  ```lm2
  image.jo_gif\jo_gif_end(input_gif)
  ```

  Source: [jo_gif.cpp:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjo_gif%2Fjo_gif.cpp&lang=en#line-46) · [jo_gif.cpp:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjo_gif%2Fjo_gif.cpp&lang=en#line-47)

  [Full method reference](../../docs/core_catalog/bindings/help/media_jo_gif.md#method-capi_b51b879aeb0dccae).

  <a id="reading-method-capi_b51b879aeb0dccae"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.jo_gif_frame`](../../docs/core_catalog/bindings/image.lm2#L64168)

  gif | the state (returned from jo_gif_start) rgba | the pixels delayCsec | amount of time in between frames (in centiseconds) localPalette | true if you want a unique palette generated for this frame (does not effect future frames)

  **Call shape [`jo_gif_frame`](../../docs/core_catalog/bindings/image.lm2#L64168):**

  ```lm2
  image.jo_gif\jo_gif_frame(input_gif input_rgba input_delayCsec input_localPalette)
  ```

  Source: [jo_gif.cpp:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjo_gif%2Fjo_gif.cpp&lang=en#line-40) · [jo_gif.cpp:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjo_gif%2Fjo_gif.cpp&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/media_jo_gif.md#method-capi_d0152a072505d0ae).

  <a id="reading-method-capi_d0152a072505d0ae"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.jo_gif_start`](../../docs/core_catalog/bindings/image.lm2#L64149)

  width/height | the same for every frame repeat | 0 = loop forever, 1 = loop once, etc... palSize | must be power of 2 - 1. so, 255 not 256.

  **Call shape [`jo_gif_start`](../../docs/core_catalog/bindings/image.lm2#L64149):**

  ```lm2
  image.jo_gif\jo_gif_start(input_filename input_width input_height input_repeat input_palSize)
  ```

  Source: [jo_gif.cpp:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjo_gif%2Fjo_gif.cpp&lang=en#line-35) · [jo_gif.cpp:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjo_gif%2Fjo_gif.cpp&lang=en#line-38)

  [Full method reference](../../docs/core_catalog/bindings/help/media_jo_gif.md#method-capi_004a3b6330597532).

  <a id="reading-method-capi_004a3b6330597532"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

  <a id="scenario-more_systems_jo_gif_file"></a>
  **Write a GIF frame with its palette**

  Create a red 4 × 4 frame and pass it to jo_gif. A palette is the colour table referenced by GIF pixels.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsJoGifFile:
      return: int
      run:
          pixels :[64]uchar
          i :int 0
          while: i < 16
              pixels[4 * i] := 255
              pixels[4 * i + 1] := 0
              pixels[4 * i + 2] := 0
              pixels[4 * i + 3] := 255
              i += 1
          writer :image.jo_gif\jo_gif_t image.jo_gif\jo_gif_start("palette.gif" 4 4 0 255)
          standard.assert(writer\fp != 0)
          image.jo_gif\jo_gif_frame(@writer @pixels[0] 5 0)
          image.jo_gif\jo_gif_end(@writer)
          reader :@image.gifdec\gd_GIF image.gifdec\gd_open_gif("palette.gif")
          standard.assert(reader != 0 && reader\width = 4 && reader\height = 4)
          standard.assert(image.gifdec\gd_get_frame(reader) = 1 && reader\gce\delay = 5)
          rgb :[48]uchar
          image.gifdec\gd_render_frame(reader @rgb[0])
          i := 0
          while: i < 16
              standard.assert(rgb[3 * i] >= 240 && rgb[3 * i + 1] <= 16 && rgb[3 * i + 2] <= 16)
              i += 1
          standard.assert(image.gifdec\gd_get_frame(reader) = 0)
          image.gifdec\gd_close_gif(reader)
          standard.assert(standard.remove("palette.gif") = 0)
          standard.puts("jo_gif: red 4x4 frame, delay = 5 cs")
          return: 0
  ```

  After closing the file, gifdec reads a red 4 × 4 frame with a delay of five hundredths of a second. Allow for palette quantization when checking colour.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_jo_gif_file.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_jo_gif_file.lm3&lang=en&ref=main#line-1)

- [`image.msf_gif_begin`](../../docs/core_catalog/bindings/image.lm2#L69918)

  **Result:** Non-zero on success, 0 on error.

  **Call shape [`msf_gif_begin`](../../docs/core_catalog/bindings/image.lm2#L69918):**

  ```lm2
  image.msf_gif\msf_gif_begin(input_handle input_width input_height)
  ```

  **Implementation in header:** [msf_gif.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-560) · [LMX adapter: image.lm2:69909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69909)

  Source: [msf_gif.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-114) · [LMX adapter: image.lm2:69909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69909) · [msf_gif.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-119) · [LMX adapter: image.lm2:69909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69909)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_msf_gif.md#method-capi_a98b7ab22c3a203c).

  <a id="reading-method-capi_a98b7ab22c3a203c"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

  <a id="scenario-more_systems_msf_gif_memory"></a>
  **Build a GIF in memory and read its frame**

  Encode a red 2 × 2 image as GIF with a delay of ten hundredths of a second. Read the result with stb_image, which supports GIF local palettes.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsMsfGifMemory:
      return: int
      run:
          pixels :[]uchar [255 0 0 255 255 0 0 255 255 0 0 255 255 0 0 255]
          state :image.msf_gif\MsfGifState
          standard.memset(@state 0 sizeof(state))
          standard.assert(image.msf_gif\msf_gif_begin(@state 2 2))
          standard.assert(image.msf_gif\msf_gif_frame(@state @pixels[0] 10 16 8))
          result :image.msf_gif\MsfGifResult image.msf_gif\msf_gif_end(@state)
          standard.assert(result\data != 0 && result\dataSize > 0)
          int:
              width := 0
              height := 0
              channels := 0
          rgb :@uchar image.stb\stbi_load_from_memory(result\data result\dataSize @width @height @channels 3)
          standard.assert(rgb != 0 && width = 2 && height = 2)
          i :int 0
          while: i < 4
              standard.assert(rgb[3 * i] >= 248 && rgb[3 * i + 1] <= 7 && rgb[3 * i + 2] <= 7)
              i += 1
          image.stb\stbi_image_free(rgb)
          image.msf_gif\msf_gif_free(result)
          standard.puts("GIF memory encode: 2x2 red, delay = 10 cs")
          return: 0
  ```

  The reader restores a red frame with the expected dimensions. Release the encoded buffer with msf_gif_free.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_msf_gif_memory.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_msf_gif_memory.lm3&lang=en&ref=main#line-1)

- [`image.msf_gif_begin_to_file`](../../docs/core_catalog/bindings/image.lm2#L69939)

  TO-FILE FUNCTIONS These functions are equivalent to the ones above, but they write results to a file incrementally, instead of building a buffer in memory. This can result in lower memory usage when saving large gifs, because memory usage is bounded by only the size of a single frame, and is not dependent on the number of frames. There is currently no reason to use these unless you are on a memory-constrained platform.

  **Call shape [`msf_gif_begin_to_file`](../../docs/core_catalog/bindings/image.lm2#L69939):**

  ```lm2
  image.msf_gif\msf_gif_begin_to_file(input_handle input_width input_height input_func input_filePointer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  TO-FILE FUNCTIONS These functions are equivalent to the ones above, but they write results to a file incrementally, instead of building a buffer in memory. This can result in lower memory usage when saving large gifs, because memory usage is bounded by only the size of a single frame, and is not dependent on the number of frames. There is currently no reason to use these unless you are on a memory-constrained platform.

  If in doubt about which API to use, for now you should use the normal (non-file) functions above. The signature of MsfGifFileWriteFunc matches fwrite for convenience, so that you can use the C file API like so: FILE * fp = fopen("MyGif.gif", "wb"); msf_gif_begin_to_file(&handle, width, height, (MsfGifFileWriteFunc) fwrite, (void *) fp); msf_gif_frame_to_file(...) msf_gif_end_to_file(&handle); fclose(fp); If you use a custom file write function, you must take care to return the same values that fwrite() would return. Note that all three functions will potentially write to the file.

  </details>

  **Implementation in header:** [msf_gif.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-667) · [LMX adapter: image.lm2:69923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69923)

  Source: [msf_gif.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-162) · [LMX adapter: image.lm2:69923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69923) · [msf_gif.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-176) · [LMX adapter: image.lm2:69923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69923)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_msf_gif.md#method-capi_e2465970a924a42c).

  <a id="reading-method-capi_e2465970a924a42c"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.msf_gif_end`](../../docs/core_catalog/bindings/image.lm2#L69986)

  **Result:** A block of memory containing the gif file data, or NULL on error.
  You are responsible for freeing this via `msf_gif_free()`.

  **Call shape [`msf_gif_end`](../../docs/core_catalog/bindings/image.lm2#L69986):**

  ```lm2
  image.msf_gif\msf_gif_end(input_handle)
  ```

  <a id="worked-capi_e362bf5394bf3291"></a>
  **LMX example · `msf_gif_end`**

  Collect the inputs of `msf_gif_end` in one method description.

  ```lm2
  ReadMsfGifEnd:
      handle :@image.msf_gif\MsfGifState
      return: image.msf_gif\MsfGifResult
      run:
          return: image.msf_gif\msf_gif_end(handle)
  ```

  Calling `run` yields a `MsfGifResult` value that another method of the same input type can receive.

  **Implementation in header:** [msf_gif.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-634) · [LMX adapter: image.lm2:69979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69979)

  Source: [msf_gif.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-140) · [LMX adapter: image.lm2:69979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69979) · [msf_gif.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-144) · [LMX adapter: image.lm2:69979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69979)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_msf_gif.md#method-capi_e362bf5394bf3291).

  <a id="reading-method-capi_e362bf5394bf3291"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.msf_gif_end_to_file`](../../docs/core_catalog/bindings/image.lm2#L69995)

  **Call shape [`msf_gif_end_to_file`](../../docs/core_catalog/bindings/image.lm2#L69995):**

  ```lm2
  image.msf_gif\msf_gif_end_to_file(input_handle)
  ```

  **Implementation in header:** [msf_gif.h:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-684) · [LMX adapter: image.lm2:69990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69990)

  Source: [msf_gif.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-178) · [LMX adapter: image.lm2:69990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69990) · [msf_gif.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-178) · [LMX adapter: image.lm2:69990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69990)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_msf_gif.md#method-capi_bfd93ef75c1c7915).

  <a id="reading-method-capi_bfd93ef75c1c7915"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.msf_gif_frame`](../../docs/core_catalog/bindings/image.lm2#L69965)

  **Result:** Non-zero on success, 0 on error.

  **Call shape [`msf_gif_frame`](../../docs/core_catalog/bindings/image.lm2#L69965):**

  ```lm2
  image.msf_gif\msf_gif_frame(input_handle input_pixelData input_centiSecondsPerFrame input_quality input_pitchInBytes)
  ```

  **Implementation in header:** [msf_gif.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-607) · [LMX adapter: image.lm2:69944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69944)

  Source: [msf_gif.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-121) · [LMX adapter: image.lm2:69944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69944) · [msf_gif.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-138) · [LMX adapter: image.lm2:69944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69944)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_msf_gif.md#method-capi_3ceab790ef2a7849).

  <a id="reading-method-capi_3ceab790ef2a7849"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.msf_gif_frame_to_file`](../../docs/core_catalog/bindings/image.lm2#L69974)

  **Call shape [`msf_gif_frame_to_file`](../../docs/core_catalog/bindings/image.lm2#L69974):**

  ```lm2
  image.msf_gif\msf_gif_frame_to_file(input_handle input_pixelData input_centiSecondsPerFrame input_quality input_pitchInBytes)
  ```

  **Implementation in header:** [msf_gif.h:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-673) · [LMX adapter: image.lm2:69944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69944)

  Source: [msf_gif.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-177) · [LMX adapter: image.lm2:69944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69944) · [msf_gif.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-177) · [LMX adapter: image.lm2:69944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69944)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_msf_gif.md#method-capi_9736a133ad7c4c13).

  <a id="reading-method-capi_9736a133ad7c4c13"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.msf_gif_free`](../../docs/core_catalog/bindings/image.lm2#L69904)

  **Call shape [`msf_gif_free`](../../docs/core_catalog/bindings/image.lm2#L69904):**

  ```lm2
  image.msf_gif\msf_gif_free(input_result)
  ```

  **Implementation in header:** [msf_gif.h:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-659) · [LMX adapter: image.lm2:69900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69900)

  Source: [msf_gif.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-146) · [LMX adapter: image.lm2:69900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69900) · [msf_gif.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-149) · [LMX adapter: image.lm2:69900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69900)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_msf_gif.md#method-capi_5cc2ad6823eafb44).

  <a id="reading-method-capi_5cc2ad6823eafb44"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

<a id="example-capi_004a3b6330597532"></a>
#### LMX example · `jo_gif_start`

Supply a new GIF filename as a C string. Start a 16 × 16 image with 32 colours. Repeat count zero requests continuous looping.

```lm2
CreateSmallGif:
    const: filename :@char
    return: image.jo_gif\jo_gif_t
    run:
        short:
            width := 16
            height := 16
            repeat := 0
        colors :int 32
        return: image.jo_gif\jo_gif_start(filename width height repeat colors)
```

The result holds the writer state. Check `fp`, add a frame with `jo_gif_frame` and finish the file with `jo_gif_end`.

[`jo_gif_start`](../../docs/core_catalog/bindings/help/media_jo_gif.md#method-capi_004a3b6330597532) · [Reference inputs](../../docs/core_catalog/bindings/media_jo_gif.help.lm2#L76) · [Call check](../../docs/core_catalog/bindings/media_jo_gif.help.lm2#L115)

**Practical examples**

- [Write a GIF frame with its palette](../../docs/core_catalog/bindings/help/media_jo_gif.md#scenario-more_systems_jo_gif_file)

<a id="example-capi_a98b7ab22c3a203c"></a>
#### LMX example · `msf_gif_begin`

Begin a 16 × 16 GIF animation with a fresh zero-initialized encoder state.

```lm2
StartAnimation:
    encoder :@image.msf_gif\MsfGifState
    return: int
    run:
        int:
            width := 16, height := 16
        return: image.msf_gif\msf_gif_begin(encoder width height)
```

A result of 1 means frames can be added. Finish with `msf_gif_end` and release the resulting buffer with `msf_gif_free` after use.

[`msf_gif_begin`](../../docs/core_catalog/bindings/help/graphics_msf_gif.md#method-capi_a98b7ab22c3a203c) · [Reference inputs](../../docs/core_catalog/bindings/graphics_msf_gif.help.lm2#L64) · [Call check](../../docs/core_catalog/bindings/graphics_msf_gif.help.lm2#L96)

**Practical examples**

- [Build a GIF in memory and read its frame](../../docs/core_catalog/bindings/help/graphics_msf_gif.md#scenario-more_systems_msf_gif_memory)

<a id="family-animation-data"></a>
### Animation data storage

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `webp_data`, `src`, `dst` | WebP byte-array description; copying reads src and gives dst its own copy. Clear releases the selected description’s data. |

- [`image.WebPDataClear`](../../docs/core_catalog/bindings/image.lm2#L68112)

  Clears the contents of the 'webp_data' object by calling WebPFree(). Does not deallocate the object itself.

  **Upstream usage excerpt:**

  ```c

  void ExUtilDeleteCommandLineArguments(CommandLineArguments* const args) {
    if (args != NULL) {
      if (args->own_argv) {
        WebPFree((void*)args->argv);
        WebPDataClear(&args->argv_data);
      }
      ResetCommandLineArguments(0, NULL, args);
    }
  }

  #define MAX_ARGC 16384
  int ExUtilInitCommandLineArguments(int argc, const char* argv[],
  ```

  Example license — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Call shape [`WebPDataClear`](../../docs/core_catalog/bindings/image.lm2#L68112):**

  ```lm2
  image.libwebp\WebPDataClear(input_webp_data)
  ```

  **Implementation in header:** [mux_types.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=en#line-74) · [LMX adapter: image.lm2:68107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68107)

  Source: [mux_types.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=en#line-72) · [LMX adapter: image.lm2:68107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68107) · [mux_types.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=en#line-74) · [LMX adapter: image.lm2:68107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68107)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_33279b1754e93e04).

  <a id="reading-method-capi_33279b1754e93e04"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPDataCopy`](../../docs/core_catalog/bindings/image.lm2#L67516)

  Allocates necessary storage for 'dst' and copies the contents of 'src'. Returns true on success.

  **Call shape [`WebPDataCopy`](../../docs/core_catalog/bindings/image.lm2#L67516):**

  ```lm2
  image.libwebp\WebPDataCopy(input_src input_dst)
  ```

  **Implementation in header:** [mux_types.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=en#line-83) · [LMX adapter: image.lm2:67508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67508)

  Source: [mux_types.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=en#line-81) · [LMX adapter: image.lm2:67508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67508) · [mux_types.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=en#line-83) · [LMX adapter: image.lm2:67508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67508)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_7144bfcf73b1bf73).

  <a id="reading-method-capi_7144bfcf73b1bf73"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPDataInit`](../../docs/core_catalog/bindings/image.lm2#L68118)

  Initializes the contents of the 'webp_data' object with default values.

  **Upstream usage excerpt:**

  ```c
                                        CommandLineArguments* const args) {
    assert(args != NULL);
    args->argc = argc;
    args->argv = argv;
    args->own_argv = 0;
    WebPDataInit(&args->argv_data);
  }

  void ExUtilDeleteCommandLineArguments(CommandLineArguments* const args) {
    if (args != NULL) {
      if (args->own_argv) {
        WebPFree((void*)args->argv);
        WebPDataClear(&args->argv_data);
  ```

  Example license — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Call shape [`WebPDataInit`](../../docs/core_catalog/bindings/image.lm2#L68118):**

  ```lm2
  image.libwebp\WebPDataInit(input_webp_data)
  ```

  <a id="worked-capi_ed404817c844e0d8"></a>
  **LMX example · `WebPDataInit`**

  Call `WebPDataInit` only after a settings change.

  ```lm2
  if: settingsChanged
      image.libwebp\WebPDataInit(webp_data)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  **Implementation in header:** [mux_types.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=en#line-66) · [LMX adapter: image.lm2:68107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68107)

  Source: [mux_types.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=en#line-65) · [LMX adapter: image.lm2:68107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68107) · [mux_types.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=en#line-66) · [LMX adapter: image.lm2:68107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68107)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_ed404817c844e0d8).

  <a id="reading-method-capi_ed404817c844e0d8"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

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

- [`image.WebPGetMuxVersion`](../../docs/core_catalog/bindings/image.lm2#L67972)

  ------------------------------------------------------------------------------

  **Upstream usage excerpt:**

  ```c
    PrintHelp();
    DeleteConfig(config);
    LOCAL_FREE((W_CHAR** const)unicode_argv);
    exit(0);
  } else if (!strcmp(argv[i], "-version")) {
    const int version = WebPGetMuxVersion();
    printf("%d.%d.%d\n",
           (version >> 16) & 0xff, (version >> 8) & 0xff, version & 0xff);
    DeleteConfig(config);
    LOCAL_FREE((W_CHAR** const)unicode_argv);
    exit(0);
  } else if (!strcmp(argv[i], "--")) {
    if (i < argc - 1) {
  ```

  Specify the WebP images and output filenames as command arguments. Example license — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Call shape [`WebPGetMuxVersion`](../../docs/core_catalog/bindings/image.lm2#L67972):**

  ```lm2
  image.libwebp\WebPGetMuxVersion()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns the version number of the mux library, packed in hexadecimal using
  8bits for each of major/minor/revision. E.g: v2.5.7 is 0x020507.

  </details>

  **C implementation:** [muxinternal.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxinternal.c&lang=en#line-45)

  Source: [mux.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-98) · [LMX adapter: image.lm2:67940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67940) · [mux.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-102) · [LMX adapter: image.lm2:67940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67940)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_876e6ad063c417b6).

  <a id="reading-method-capi_876e6ad063c417b6"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPMuxAssemble`](../../docs/core_catalog/bindings/image.lm2#L67106)

  Assembles all chunks in WebP RIFF format and returns in 'assembled_data'. This function also validates the mux object.

  **Result:** WEBP_MUX_BAD_DATA - if mux object is invalid.
  WEBP_MUX_INVALID_ARGUMENT - if mux or assembled_data is NULL.
  WEBP_MUX_MEMORY_ERROR - on memory allocation error.
  WEBP_MUX_OK - on success.

  **Upstream usage excerpt:**

  ```c
  }

  static int WriteWebP(WebPMux* const mux, const char* filename) {
    int ok;
    WebPData webp_data;
    const WebPMuxError err = WebPMuxAssemble(mux, &webp_data);
    if (err != WEBP_MUX_OK) {
      fprintf(stderr, "Error (%s) assembling the WebP file.\n", ErrorString(err));
      return 0;
    }
    ok = WriteData(filename, &webp_data);
    WebPDataClear(&webp_data);
    return ok;
  ```

  Specify the WebP images and output filenames as command arguments. Example license — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Call shape [`WebPMuxAssemble`](../../docs/core_catalog/bindings/image.lm2#L67106):**

  ```lm2
  image.libwebp\WebPMuxAssemble(input_mux input_assembled_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Assembles all chunks in WebP RIFF format and returns in 'assembled_data'. This function also validates the mux object.

  Note: The content of 'assembled_data' will be ignored and overwritten. Also, the content of 'assembled_data' is allocated using WebPMalloc(), and NOT owned by the 'mux' object. It MUST be deallocated by the caller by calling WebPDataClear(). It's always safe to call WebPDataClear() upon return, even in case of error. Parameters: mux - (in/out) object whose chunks are to be assembled assembled_data - (out) assembled WebP data

  </details>

  **C implementation:** [muxedit.c:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-610)

  Source: [mux.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-386) · [LMX adapter: image.lm2:67093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67093) · [mux.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-401) · [LMX adapter: image.lm2:67093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67093)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_92cd8b0256c94397).

  <a id="reading-method-capi_92cd8b0256c94397"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPMuxCreate`](../../docs/core_catalog/bindings/image.lm2#L67471)

  Creates a mux object from raw data given in WebP RIFF format. Parameters: bitstream - (in) the bitstream data in WebP RIFF format copy_data - (in) value 1 indicates given data WILL be copied to the mux object and value 0 indicates data will NOT be copied. If the data is not copied, it must exist for the lifetime of the mux object.

  **Result:** A pointer to the mux object created from given data - on success.
  NULL - In case of invalid data or memory error.

  **Upstream usage excerpt:**

  ```c

  static int CreateMux(const char* const filename, WebPMux** mux) {
    WebPData bitstream;
    assert(mux != NULL);
    if (!ExUtilReadFileToWebPData(filename, &bitstream)) return 0;
    *mux = WebPMuxCreate(&bitstream, 1);
    WebPDataClear(&bitstream);
    if (*mux != NULL) return 1;
    WFPRINTF(stderr, "Failed to create mux object from file %s.\n",
             (const W_CHAR*)filename);
    return 0;
  }

  ```

  Specify the WebP images and output filenames as command arguments. Example license — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Call shape [`WebPMuxCreate`](../../docs/core_catalog/bindings/image.lm2#L67471):**

  ```lm2
  image.libwebp\WebPMuxCreate(input_bitstream input_copy_data)
  ```

  **Implementation in header:** [mux.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-140) · [LMX adapter: image.lm2:67458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67458)

  Source: [mux.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-130) · [LMX adapter: image.lm2:67458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67458) · [mux.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-140) · [LMX adapter: image.lm2:67458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67458)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_4e495e7a65bdb14b).

  <a id="reading-method-capi_4e495e7a65bdb14b"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPMuxCreateInternal`](../../docs/core_catalog/bindings/image.lm2#L67486)

  ------------------------------------------------------------------------------ Create a mux object from WebP-RIFF data.

  **Call shape [`WebPMuxCreateInternal`](../../docs/core_catalog/bindings/image.lm2#L67486):**

  ```lm2
  image.libwebp\WebPMuxCreateInternal(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [muxread.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=en#line-187)

  Source: [muxread.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=en#line-184) · [mux.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-127) · [LMX adapter: image.lm2:67476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67476)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_c67f2c99f5ae8dc2).

  <a id="reading-method-capi_c67f2c99f5ae8dc2"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPMuxDelete`](../../docs/core_catalog/bindings/image.lm2#L68241)

  Deletes the mux object. Parameters: mux - (in/out) object to be deleted

  **Upstream usage excerpt:**

  ```c
      }
    }

   End:
    if (!ok) {
      WebPMuxDelete(new_mux);
      new_mux = NULL;
    }
    return new_mux;
  }

  static int ParseFrameArgs(const char* args, WebPMuxFrameInfo* const info) {
    int dispose_method, unused;
  ```

  Specify the WebP images and output filenames as command arguments. Example license — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Call shape [`WebPMuxDelete`](../../docs/core_catalog/bindings/image.lm2#L68241):**

  ```lm2
  image.libwebp\WebPMuxDelete(input_mux)
  ```

  **C implementation:** [muxedit.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-65)

  Source: [mux.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-118) · [LMX adapter: image.lm2:68236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68236) · [mux.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-121) · [LMX adapter: image.lm2:68236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68236)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_4ae08005508cae8b).

  <a id="reading-method-capi_4ae08005508cae8b"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPMuxDeleteChunk`](../../docs/core_catalog/bindings/image.lm2#L67051)

  Deletes the chunk with the given 'fourcc' from the mux object. Parameters: mux - (in/out) object from which the chunk is to be deleted fourcc - (in) a character array containing the fourcc of the chunk; e.g., "ICCP", "XMP ", "EXIF" etc.

  **Result:** WEBP_MUX_INVALID_ARGUMENT - if mux or fourcc is NULL
  or if fourcc corresponds to an image chunk.
  WEBP_MUX_NOT_FOUND - If mux does not contain a chunk with the given fourcc.
  WEBP_MUX_OK - on success.

  **Upstream usage excerpt:**

  ```c
  case ACTION_STRIP: {
    ok = CreateMux(config->input, &mux);
    if (!ok) goto Err2;
    if (config->type == FEATURE_ICCP || config->type == FEATURE_EXIF ||
        config->type == FEATURE_XMP) {
      err = WebPMuxDeleteChunk(mux, kFourccList[config->type]);
      if (err != WEBP_MUX_OK) {
        ERROR_GOTO3("ERROR (%s): Could not strip the %s.\n",
                    ErrorString(err), kDescriptions[config->type], Err2);
      }
    } else {
      ERROR_GOTO1("ERROR: Invalid feature for action 'strip'.\n", Err2);
      break;
  ```

  Specify the WebP images and output filenames as command arguments. Example license — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Call shape [`WebPMuxDeleteChunk`](../../docs/core_catalog/bindings/image.lm2#L67051):**

  ```lm2
  image.libwebp\WebPMuxDeleteChunk(input_mux input_fourcc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ------------------------------------------------------------------------------
  Delete API(s).

  </details>

  **C implementation:** [muxedit.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-386)

  Source: [muxedit.c:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-383) · [mux.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-188) · [LMX adapter: image.lm2:67038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67038)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_7b617a39a3d0712a).

  <a id="reading-method-capi_7b617a39a3d0712a"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPMuxDeleteFrame`](../../docs/core_catalog/bindings/image.lm2#L67180)

  Deletes a frame from the mux object. nth=0 has a special meaning - last position. Parameters: mux - (in/out) object from which a frame is to be deleted nth - (in) The position from which the frame is to be deleted

  **Result:** WEBP_MUX_INVALID_ARGUMENT - if mux is NULL.
  WEBP_MUX_NOT_FOUND - If there are less than nth frames in the mux object
  before deletion.
  WEBP_MUX_OK - on success.

  **Call shape [`WebPMuxDeleteFrame`](../../docs/core_catalog/bindings/image.lm2#L67180):**

  ```lm2
  image.libwebp\WebPMuxDeleteFrame(input_mux input_nth)
  ```

  **C implementation:** [muxedit.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-391)

  Source: [mux.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-275) · [LMX adapter: image.lm2:67169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67169) · [mux.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-285) · [LMX adapter: image.lm2:67169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67169)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_b1f340c9d7d08b34).

  <a id="reading-method-capi_b1f340c9d7d08b34"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPMuxGetAnimationParams`](../../docs/core_catalog/bindings/image.lm2#L67761)

  Gets the animation parameters from the mux object. Parameters: mux - (in) object from which the animation parameters to be fetched params - (out) animation parameters extracted from the ANIM chunk

  **Result:** WEBP_MUX_INVALID_ARGUMENT - if mux or params is NULL.
  WEBP_MUX_NOT_FOUND - if ANIM chunk is not present in mux object.
  WEBP_MUX_OK - on success.

  **Upstream usage excerpt:**

  ```c
  const WebPChunkId id = WEBP_CHUNK_ANMF;
  const char* const type_str = "frame";
  int nFrames;

  WebPMuxAnimParams params;
  err = WebPMuxGetAnimationParams(mux, &params);
  assert(err == WEBP_MUX_OK);
  printf("Background color : 0x%.8X  Loop Count : %d\n",
         params.bgcolor, params.loop_count);

  err = WebPMuxNumChunks(mux, id, &nFrames);
  assert(err == WEBP_MUX_OK);

  ```

  Specify the WebP images and output filenames as command arguments. Example license — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Call shape [`WebPMuxGetAnimationParams`](../../docs/core_catalog/bindings/image.lm2#L67761):**

  ```lm2
  image.libwebp\WebPMuxGetAnimationParams(input_mux input_params)
  ```

  **C implementation:** [muxread.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=en#line-515)

  Source: [mux.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-312) · [LMX adapter: image.lm2:67750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67750) · [mux.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-320) · [LMX adapter: image.lm2:67750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67750)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_0d295b5817b0c8a5).

  <a id="reading-method-capi_0d295b5817b0c8a5"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPMuxGetCanvasSize`](../../docs/core_catalog/bindings/image.lm2#L67779)

  Gets the canvas size from the mux object.

  **Result:** WEBP_MUX_INVALID_ARGUMENT - if mux, width or height is NULL.
  WEBP_MUX_BAD_DATA - if VP8X/VP8/VP8L chunk or canvas size is invalid.
  WEBP_MUX_OK - on success.

  **Upstream usage excerpt:**

  ```c

  static WebPMuxError DisplayInfo(const WebPMux* mux) {
    int width, height;
    uint32_t flag;

    WebPMuxError err = WebPMuxGetCanvasSize(mux, &width, &height);
    assert(err == WEBP_MUX_OK);  // As WebPMuxCreate() was successful earlier.
    printf("Canvas size: %d x %d\n", width, height);

    err = WebPMuxGetFeatures(mux, &flag);
    RETURN_IF_ERROR("Failed to retrieve features\n");

    if (flag == 0) {
  ```

  Specify the WebP images and output filenames as command arguments. Example license — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Call shape [`WebPMuxGetCanvasSize`](../../docs/core_catalog/bindings/image.lm2#L67779):**

  ```lm2
  image.libwebp\WebPMuxGetCanvasSize(input_mux input_width input_height)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Gets the canvas size from the mux object.

  Note: This method assumes that the VP8X chunk, if present, is up-to-date. That is, the mux object hasn't been modified since the last call to WebPMuxAssemble() or WebPMuxCreate(). Parameters: mux - (in) object from which the canvas size is to be fetched width - (out) canvas width height - (out) canvas height

  </details>

  **C implementation:** [muxread.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=en#line-374)

  Source: [mux.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-344) · [LMX adapter: image.lm2:67766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67766) · [mux.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-356) · [LMX adapter: image.lm2:67766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67766)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_2e8cb8d63b3f2d90).

  <a id="reading-method-capi_2e8cb8d63b3f2d90"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPMuxGetChunk`](../../docs/core_catalog/bindings/image.lm2#L67745)

  Gets a reference to the data of the chunk with id 'fourcc' in the mux object. The caller should NOT free the returned data. Parameters: mux - (in) object from which the chunk data is to be fetched fourcc - (in) a character array containing the fourcc of the chunk; e.g., "ICCP", "XMP ", "EXIF" etc. chunk_data - (out) returned chunk data

  **Result:** WEBP_MUX_INVALID_ARGUMENT - if mux, fourcc or chunk_data is NULL
  or if fourcc corresponds to an image chunk.
  WEBP_MUX_NOT_FOUND - If mux does not contain a chunk with the given id.
  WEBP_MUX_OK - on success.

  **Upstream usage excerpt:**

  ```c
    }
  }

  if (flag & ICCP_FLAG) {
    WebPData icc_profile;
    err = WebPMuxGetChunk(mux, "ICCP", &icc_profile);
    assert(err == WEBP_MUX_OK);
    printf("Size of the ICC profile data: %d\n", (int)icc_profile.size);
  }

  if (flag & EXIF_FLAG) {
    WebPData exif;
    err = WebPMuxGetChunk(mux, "EXIF", &exif);
  ```

  Specify the WebP images and output filenames as command arguments. Example license — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Call shape [`WebPMuxGetChunk`](../../docs/core_catalog/bindings/image.lm2#L67745):**

  ```lm2
  image.libwebp\WebPMuxGetChunk(input_mux input_fourcc input_chunk_data)
  ```

  **C implementation:** [muxread.c:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=en#line-437)

  Source: [mux.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-173) · [LMX adapter: image.lm2:67729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67729) · [mux.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-185) · [LMX adapter: image.lm2:67729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67729)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_52e3cd93051553c8).

  <a id="reading-method-capi_52e3cd93051553c8"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPMuxGetFeatures`](../../docs/core_catalog/bindings/image.lm2#L67798)

  Gets the feature flags from the mux object.

  **Result:** WEBP_MUX_INVALID_ARGUMENT - if mux or flags is NULL.
  WEBP_MUX_BAD_DATA - if VP8X/VP8/VP8L chunk or canvas size is invalid.
  WEBP_MUX_OK - on success.

  **Upstream usage excerpt:**

  ```c

  WebPMuxError err = WebPMuxGetCanvasSize(mux, &width, &height);
  assert(err == WEBP_MUX_OK);  // As WebPMuxCreate() was successful earlier.
  printf("Canvas size: %d x %d\n", width, height);

  err = WebPMuxGetFeatures(mux, &flag);
  RETURN_IF_ERROR("Failed to retrieve features\n");

  if (flag == 0) {
    printf("No features present.\n");
    return err;
  }

  ```

  Specify the WebP images and output filenames as command arguments. Example license — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Call shape [`WebPMuxGetFeatures`](../../docs/core_catalog/bindings/image.lm2#L67798):**

  ```lm2
  image.libwebp\WebPMuxGetFeatures(input_mux input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Gets the feature flags from the mux object.

  Note: This method assumes that the VP8X chunk, if present, is up-to-date. That is, the mux object hasn't been modified since the last call to WebPMuxAssemble() or WebPMuxCreate(). Parameters: mux - (in) object from which the features are to be fetched flags - (out) the flags specifying which features are present in the mux object. This will be an OR of various flag values. Enum 'WebPFeatureFlags' can be used to test individual flag values.

  </details>

  **C implementation:** [muxread.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=en#line-381)

  Source: [mux.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-359) · [LMX adapter: image.lm2:67784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67784) · [mux.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-372) · [LMX adapter: image.lm2:67784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67784)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_8f8c59b620975263).

  <a id="reading-method-capi_8f8c59b620975263"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPMuxGetFrame`](../../docs/core_catalog/bindings/image.lm2#L67819)

  Gets the nth frame from the mux object. The content of 'frame->bitstream' is allocated using WebPMalloc(), and NOT owned by the 'mux' object. It MUST be deallocated by the caller by calling WebPDataClear(). nth=0 has a special meaning - last position. Parameters: mux - (in) object from which the info is to be fetched nth - (in) index of the frame in the mux object frame - (out) data of the returned frame

  **Result:** WEBP_MUX_INVALID_ARGUMENT - if mux or frame is NULL.
  WEBP_MUX_NOT_FOUND - if there are less than nth frames in the mux object.
  WEBP_MUX_BAD_DATA - if nth frame chunk in mux is invalid.
  WEBP_MUX_MEMORY_ERROR - on memory allocation error.
  WEBP_MUX_OK - on success.

  **Upstream usage excerpt:**

  ```c
  printf("No.: width height alpha x_offset y_offset ");
  printf("duration   dispose blend ");
  printf("image_size  compression\n");
  for (i = 1; i <= nFrames; i++) {
    WebPMuxFrameInfo frame;
    err = WebPMuxGetFrame(mux, i, &frame);
    if (err == WEBP_MUX_OK) {
      WebPBitstreamFeatures features;
      const VP8StatusCode status = WebPGetFeatures(
          frame.bitstream.bytes, frame.bitstream.size, &features);
      assert(status == VP8_STATUS_OK);  // Checked by WebPMuxCreate().
      (void)status;
      printf("%3d: %5d %5d %5s %8d %8d ", i, features.width,
  ```

  Specify the WebP images and output filenames as command arguments. Example license — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Call shape [`WebPMuxGetFrame`](../../docs/core_catalog/bindings/image.lm2#L67819):**

  ```lm2
  image.libwebp\WebPMuxGetFrame(input_mux input_nth input_frame)
  ```

  **C implementation:** [muxread.c:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=en#line-494)

  Source: [mux.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-257) · [LMX adapter: image.lm2:67803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67803) · [mux.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-272) · [LMX adapter: image.lm2:67803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67803)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_546caf516e3a1cb7).

  <a id="reading-method-capi_546caf516e3a1cb7"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPMuxNew`](../../docs/core_catalog/bindings/image.lm2#L67982)

  Creates an empty mux object.

  **Result:** A pointer to the newly created empty mux object.
  Or NULL in case of memory error.

  **Upstream usage excerpt:**

  ```c
    WebPDataClear(&webp_data);
    return ok;
  }

  static WebPMux* DuplicateMuxHeader(const WebPMux* const mux) {
    WebPMux* new_mux = WebPMuxNew();
    WebPMuxAnimParams p;
    WebPMuxError err;
    int i;
    int ok = 1;

    if (new_mux == NULL) return NULL;

  ```

  Specify the WebP images and output filenames as command arguments. Example license — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Call shape [`WebPMuxNew`](../../docs/core_catalog/bindings/image.lm2#L67982):**

  ```lm2
  image.libwebp\WebPMuxNew()
  ```

  **Implementation in header:** [mux.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-114) · [LMX adapter: image.lm2:67975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67975)

  Source: [mux.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-110) · [LMX adapter: image.lm2:67975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67975) · [mux.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-114) · [LMX adapter: image.lm2:67975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67975)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_98e2050dd796478f).

  <a id="reading-method-capi_98e2050dd796478f"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPMuxNumChunks`](../../docs/core_catalog/bindings/image.lm2#L67724)

  Gets number of chunks with the given 'id' in the mux object. Parameters: mux - (in) object from which the info is to be fetched id - (in) chunk id specifying the type of chunk num_elements - (out) number of chunks with the given chunk id

  **Result:** WEBP_MUX_INVALID_ARGUMENT - if mux, or num_elements is NULL.
  WEBP_MUX_OK - on success.

  **Upstream usage excerpt:**

  ```c
  err = WebPMuxGetAnimationParams(mux, &params);
  assert(err == WEBP_MUX_OK);
  printf("Background color : 0x%.8X  Loop Count : %d\n",
         params.bgcolor, params.loop_count);

  err = WebPMuxNumChunks(mux, id, &nFrames);
  assert(err == WEBP_MUX_OK);

  printf("Number of %ss: %d\n", type_str, nFrames);
  if (nFrames > 0) {
    int i;
    printf("No.: width height alpha x_offset y_offset ");
    printf("duration   dispose blend ");
  ```

  Specify the WebP images and output filenames as command arguments. Example license — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Call shape [`WebPMuxNumChunks`](../../docs/core_catalog/bindings/image.lm2#L67724):**

  ```lm2
  image.libwebp\WebPMuxNumChunks(input_mux input_id input_num_elements)
  ```

  **C implementation:** [muxread.c:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=en#line-553)

  Source: [mux.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-375) · [LMX adapter: image.lm2:67711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67711) · [mux.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-383) · [LMX adapter: image.lm2:67711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67711)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_553417cff9b70485).

  <a id="reading-method-capi_553417cff9b70485"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPMuxPushFrame`](../../docs/core_catalog/bindings/image.lm2#L67164)

  Adds a frame at the end of the mux object.

  **Result:** WEBP_MUX_INVALID_ARGUMENT - if mux or frame is NULL
  or if content of 'frame' is invalid.
  WEBP_MUX_MEMORY_ERROR - on memory allocation error.
  WEBP_MUX_OK - on success.

  **Upstream usage excerpt:**

  ```c
    if (!ok) {
      WebPDataClear(&frame.bitstream);
      ERROR_GOTO1("ERROR: Could not parse frame properties.\n",
                  Err2);
    }
    err = WebPMuxPushFrame(mux, &frame, 1);
    WebPDataClear(&frame.bitstream);
    if (err != WEBP_MUX_OK) {
      ERROR_GOTO3("ERROR (%s): Could not add a frame at index %d."
                  "\n", ErrorString(err), i, Err2);
    }
    break;
  }
  ```

  Specify the WebP images and output filenames as command arguments. Example license — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Call shape [`WebPMuxPushFrame`](../../docs/core_catalog/bindings/image.lm2#L67164):**

  ```lm2
  image.libwebp\WebPMuxPushFrame(input_mux input_frame input_copy_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Adds a frame at the end of the mux object. Notes: (1) frame.id should be WEBP_CHUNK_ANMF (2) For setting a non-animated image, use WebPMuxSetImage() instead. (3) Type of frame being pushed must be same as the frames in mux. (4) As WebP only supports even offsets, any odd offset will be snapped to an even location using: offset &= ~1 Parameters: mux - (in/out) object to which the frame is to be added frame - (in) frame data. copy_data - (in) value 1 indicates given data WILL be copied to the mux object and value 0 indicates data will NOT be copied. If the data is not copied, it must exist until a call to WebPMuxAssemble() is made.

  </details>

  **C implementation:** [muxedit.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-275)

  Source: [mux.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-236) · [LMX adapter: image.lm2:67148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67148) · [mux.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-254) · [LMX adapter: image.lm2:67148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67148)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_b86c576fa2d14c62).

  <a id="reading-method-capi_b86c576fa2d14c62"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPMuxSetAnimationParams`](../../docs/core_catalog/bindings/image.lm2#L67143)

  Sets the animation parameters in the mux object. Any existing ANIM chunks will be removed. Parameters: mux - (in/out) object in which ANIM chunk is to be set/added params - (in) animation parameters.

  **Result:** WEBP_MUX_INVALID_ARGUMENT - if mux or params is NULL.
  WEBP_MUX_MEMORY_ERROR - on memory allocation error.
  WEBP_MUX_OK - on success.

  **Upstream usage excerpt:**

  ```c

  if (new_mux == NULL) return NULL;

  err = WebPMuxGetAnimationParams(mux, &p);
  if (err == WEBP_MUX_OK) {
    err = WebPMuxSetAnimationParams(new_mux, &p);
    if (err != WEBP_MUX_OK) {
      ERROR_GOTO2("Error (%s) handling animation params.\n",
                  ErrorString(err), End);
    }
  } else {
    /* it might not be an animation. Just keep moving. */
  }
  ```

  Specify the WebP images and output filenames as command arguments. Example license — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Call shape [`WebPMuxSetAnimationParams`](../../docs/core_catalog/bindings/image.lm2#L67143):**

  ```lm2
  image.libwebp\WebPMuxSetAnimationParams(input_mux input_params)
  ```

  **C implementation:** [muxedit.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-336)

  Source: [mux.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-300) · [LMX adapter: image.lm2:67132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67132) · [mux.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-309) · [LMX adapter: image.lm2:67132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67132)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_e2f8107d9aa69ed5).

  <a id="reading-method-capi_e2f8107d9aa69ed5"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPMuxSetCanvasSize`](../../docs/core_catalog/bindings/image.lm2#L67088)

  ------------------------------------------------------------------------------ Misc Utilities.

  **Result:** WEBP_MUX_INVALID_ARGUMENT - if mux is NULL; or
  width or height are invalid or out of bounds
  WEBP_MUX_OK - on success.

  **Call shape [`WebPMuxSetCanvasSize`](../../docs/core_catalog/bindings/image.lm2#L67088):**

  ```lm2
  image.libwebp\WebPMuxSetCanvasSize(input_mux input_width input_height)
  ```

  <a id="worked-capi_71108fe4dc023c97"></a>
  **LMX example · `WebPMuxSetCanvasSize`**

  Collect the inputs of `WebPMuxSetCanvasSize` in one method description.

  ```lm2
  ReadWebPMuxSetCanvasSize:
      mux :@image.libwebp\WebPMux
      int: width height
      return: image.libwebp\WebPMuxError
      run:
          return: image.libwebp\WebPMuxSetCanvasSize(mux width height)
  ```

  Calling `run` yields a `WebPMuxError` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  Sets the canvas size for the mux object. The width and height can be
  specified explicitly or left as zero (0, 0).
  * When width and height are specified explicitly, then this frame bound is
  enforced during subsequent calls to WebPMuxAssemble() and an error is
  reported if any animated frame does not completely fit within the canvas.
  * When unspecified (0, 0), the constructed canvas will get the frame bounds
  from the bounding-box over all frames after calling WebPMuxAssemble().
  Parameters:
  mux - (in) object to which the canvas size is to be set
  width - (in) canvas width
  height - (in) canvas height

  </details>

  **C implementation:** [muxedit.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-357)

  Source: [mux.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-323) · [LMX adapter: image.lm2:67077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67077) · [mux.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-341) · [LMX adapter: image.lm2:67077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67077)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_71108fe4dc023c97).

  <a id="reading-method-capi_71108fe4dc023c97"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPMuxSetChunk`](../../docs/core_catalog/bindings/image.lm2#L67072)

  ------------------------------------------------------------------------------ Non-image chunks.

  **Result:** WEBP_MUX_INVALID_ARGUMENT - if mux, fourcc or chunk_data is NULL
  or if fourcc corresponds to an image chunk.
  WEBP_MUX_MEMORY_ERROR - on memory allocation error.
  WEBP_MUX_OK - on success.

  **Upstream usage excerpt:**

  ```c

  for (i = 1; i <= 3; ++i) {
    WebPData metadata;
    err = WebPMuxGetChunk(mux, kFourccList[i], &metadata);
    if (err == WEBP_MUX_OK && metadata.size > 0) {
      err = WebPMuxSetChunk(new_mux, kFourccList[i], &metadata, 1);
      if (err != WEBP_MUX_OK) {
        ERROR_GOTO1("Error transferring metadata in DuplicateMuxHeader().",
                    End);
      }
    }
  }

  ```

  Specify the WebP images and output filenames as command arguments. Example license — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Call shape [`WebPMuxSetChunk`](../../docs/core_catalog/bindings/image.lm2#L67072):**

  ```lm2
  image.libwebp\WebPMuxSetChunk(input_mux input_fourcc input_chunk_data input_copy_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note: Only non-image related chunks should be managed through chunk APIs.
  (Image related chunks are: "ANMF", "VP8 ", "VP8L" and "ALPH").
  To add, get and delete images, use WebPMuxSetImage(), WebPMuxPushFrame(),
  WebPMuxGetFrame() and WebPMuxDeleteFrame().

  Adds a chunk with id 'fourcc' and data 'chunk_data' in the mux object.
  Any existing chunk(s) with the same id will be removed.
  Parameters:
  mux - (in/out) object to which the chunk is to be added
  fourcc - (in) a character array containing the fourcc of the given chunk;
  e.g., "ICCP", "XMP ", "EXIF" etc.
  chunk_data - (in) the chunk data to be added
  copy_data - (in) value 1 indicates given data WILL be copied to the mux
  object and value 0 indicates data will NOT be copied. If the
  data is not copied, it must exist until a call to
  WebPMuxAssemble() is made.

  ------------------------------------------------------------------------------
  Set API(s).

  </details>

  **C implementation:** [muxedit.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-189)

  Source: [muxedit.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-186) · [mux.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-145) · [LMX adapter: image.lm2:67056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67056)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_55e09cd02e043d3a).

  <a id="reading-method-capi_55e09cd02e043d3a"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPMuxSetImage`](../../docs/core_catalog/bindings/image.lm2#L67127)

  Sets the (non-animated) image in the mux object.

  **Result:** WEBP_MUX_INVALID_ARGUMENT - if mux is NULL or bitstream is NULL.
  WEBP_MUX_MEMORY_ERROR - on memory allocation error.
  WEBP_MUX_OK - on success.

  **Upstream usage excerpt:**

  ```c
  if (mux_single == NULL) {
    err = WEBP_MUX_MEMORY_ERROR;
    ERROR_GOTO2("ERROR (%s): Could not allocate a mux object.\n",
                ErrorString(err), ErrGet);
  }
  err = WebPMuxSetImage(mux_single, &info.bitstream, 1);
  if (err != WEBP_MUX_OK) {
    ERROR_GOTO2("ERROR (%s): Could not create single image mux object.\n",
                ErrorString(err), ErrGet);
  }

  ok = WriteWebP(mux_single, config->output);

  ```

  Specify the WebP images and output filenames as command arguments. Example license — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Call shape [`WebPMuxSetImage`](../../docs/core_catalog/bindings/image.lm2#L67127):**

  ```lm2
  image.libwebp\WebPMuxSetImage(input_mux input_bitstream input_copy_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Sets the (non-animated) image in the mux object.

  Note: Any existing images (including frames) will be removed. Parameters: mux - (in/out) object in which the image is to be set bitstream - (in) can be a raw VP8/VP8L bitstream or a single-image WebP file (non-animated) copy_data - (in) value 1 indicates given data WILL be copied to the mux object and value 0 indicates data will NOT be copied. If the data is not copied, it must exist until a call to WebPMuxAssemble() is made.

  </details>

  **C implementation:** [muxedit.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-244)

  Source: [mux.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-219) · [LMX adapter: image.lm2:67111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67111) · [mux.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-233) · [LMX adapter: image.lm2:67111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67111)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_7d7fc335f32bad84).

  <a id="reading-method-capi_7d7fc335f32bad84"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPNewInternal`](../../docs/core_catalog/bindings/image.lm2#L66217)

  **Call shape [`WebPNewInternal`](../../docs/core_catalog/bindings/image.lm2#L66217):**

  ```lm2
  image.libwebp\WebPNewInternal(input_arg1)
  ```

  **C implementation:** [muxedit.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-37)

  Source: [mux.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-108) · [LMX adapter: image.lm2:66212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66212) · [muxedit.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_5e113a2544a5e9d5).

  <a id="reading-method-capi_5e113a2544a5e9d5"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

<a id="family-animation-frame"></a>
### Drawing a rectangular outline

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `oc` | Destination canvas. |
| `x`, `y`, `w`, `h` | Outline top-left position, width and height in pixels. |
| `color` | Packed outline color. |
| `thiccness` | Outline thickness in pixels. |

- [`image.olivec_frame`](../../docs/core_catalog/bindings/image.lm2#L70365)

  **Call shape [`olivec_frame`](../../docs/core_catalog/bindings/image.lm2#L70365):**

  ```lm2
  image.olive\olivec_frame(input_oc input_x input_y input_w input_h input_thiccness input_color)
  ```

  <a id="worked-capi_e48062f17698344a"></a>
  **LMX example · `olivec_frame`**

  Count calls to `olivec_frame` while processing the next item.

  ```lm2
  if: hasItem
      image.olive\olivec_frame(oc x y w h thiccness color)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **C implementation:** [olive.c:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-574)

  Source: [olive.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-421) · [olive.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-421)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_olive.md#method-capi_e48062f17698344a).

  <a id="reading-method-capi_e48062f17698344a"></a>

  [Explore: How vector shapes turn into pixels on a screen](../read.html?doc=html/reading/raster-vector.en.md&lang=en)

[All operator groups](../operators.en.md) · [Images](image.en.md)
