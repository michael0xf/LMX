# Frames and animation

Frames and animation — the gifdec, jo_gif, LibNSGIF, libwebp, msf_gif and Olive.c libraries.

[All operator groups](../operators.en.md) · [Images](image.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| gifdec | [Help](../../docs/core_catalog/bindings/graphics_gifdec.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2627) | Decode GIF frames and compose RGB canvases using a live GIF decoder and its active palette. |
| msf_gif | [Help](../../docs/core_catalog/bindings/graphics_msf_gif.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L73035) | Encode animated GIF frames into owned memory buffers, with explicit encoder and result cleanup. |
| Olive.c | [Help](../../docs/core_catalog/bindings/graphics_olive.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L73281) | Draw into caller-owned pixel canvases with explicit width, height and row stride. |
| jo_gif | [Help](../../docs/core_catalog/bindings/media_jo_gif.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L67016) | Writing images and animations to GIF. |
| libwebp | [Help](../../docs/core_catalog/bindings/media_libwebp.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L68633) | WebP encoding and decoding, color conversion and animation containers. |
| LibNSGIF | [Help](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L67260) | Scan and decode animated GIF data, distinguishing global palettes from per-frame palettes. |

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

- [`image\WebPDemux`](../../docs/core_catalog/bindings/image.lm2#L71458)

  Parses the full WebP file given by 'data'. For single images the WebP file header alone or the file header and the chunk header may be absent. Returns a WebPDemuxer object on successful parse, NULL otherwise.

  **Call shape [`WebPDemux`](../../docs/core_catalog/bindings/image.lm2#L71458):**

  ```lm2
  image\libwebp\WebPDemux(input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [demux.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-97)

  Source: [demux.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L94) · [demux.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_3204c87f4198c840).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDemuxDelete`](../../docs/core_catalog/bindings/image.lm2#L71283)

  Frees memory associated with 'dmux'.

  **Call shape [`WebPDemuxDelete`](../../docs/core_catalog/bindings/image.lm2#L71283):**

  ```lm2
  image\libwebp\WebPDemuxDelete(input_dmux)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [demux.c:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-767)

  Source: [demux.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L114) · [demux.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_fdd599e080b05f82).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDemuxGetChunk`](../../docs/core_catalog/bindings/image.lm2#L70694)

  Retrieves the 'chunk_number' instance of the chunk with id 'fourcc' from 'dmux'. 'fourcc' is a character array containing the fourcc of the chunk to return, e.g., "ICCP", "XMP ", "EXIF", etc. Setting 'chunk_number' equal to 0 will return the last chunk in a set. Returns true if the chunk is found, false otherwise. Image related chunk payloads are accessed through WebPDemuxGetFrame() and related functions. Call WebPDemuxReleaseChunkIterator() when use of the iterator is complete. NOTE: 'dmux' must persist for the lifetime of the iterator.

  **Call shape [`WebPDemuxGetChunk`](../../docs/core_catalog/bindings/image.lm2#L70694):**

  ```lm2
  image\libwebp\WebPDemuxGetChunk(input_dmux input_fourcc input_chunk_number input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [demux.c:947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-947)

  Source: [demux.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L199) · [demux.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L208)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_b6c544d4c0221619).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDemuxGetFrame`](../../docs/core_catalog/bindings/image.lm2#L70712)

  Retrieves frame 'frame_number' from 'dmux'. 'iter->fragment' points to the frame on return from this function. Setting 'frame_number' equal to 0 will return the last frame of the image. Returns false if 'dmux' is NULL or frame 'frame_number' is not present. Call WebPDemuxReleaseIterator() when use of the iterator is complete. NOTE: 'dmux' must persist for the lifetime of 'iter'.

  **Call shape [`WebPDemuxGetFrame`](../../docs/core_catalog/bindings/image.lm2#L70712):**

  ```lm2
  image\libwebp\WebPDemuxGetFrame(input_dmux input_frame_number input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [demux.c:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-875)

  Source: [demux.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L164) · [demux.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L170)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_91749a3286fe859c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDemuxGetI`](../../docs/core_catalog/bindings/image.lm2#L70674)

  Get the 'feature' value from the 'dmux'. NOTE: values are only valid if WebPDemux() was used or WebPDemuxPartial() returned a state > WEBP_DEMUX_PARSING_HEADER. If 'feature' is WEBP_FF_FORMAT_FLAGS, the returned value is a bit-wise combination of WebPFeatureFlags values. If 'feature' is WEBP_FF_LOOP_COUNT, WEBP_FF_BACKGROUND_COLOR, the returned value is only meaningful if the bitstream is animated.

  **Call shape [`WebPDemuxGetI`](../../docs/core_catalog/bindings/image.lm2#L70674):**

  ```lm2
  image\libwebp\WebPDemuxGetI(input_dmux input_feature)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [demux.c:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-787)

  Source: [demux.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L133) · [demux.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_299a4f1be02a42b0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDemuxInternal`](../../docs/core_catalog/bindings/image.lm2#L70595)

  Internal, version-checked, entry point

  **Call shape [`WebPDemuxInternal`](../../docs/core_catalog/bindings/image.lm2#L70595):**

  ```lm2
  image\libwebp\WebPDemuxInternal(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [demux.c:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-708)

  Source: [demux.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L90) · [demux.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_7d7641b573db065d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDemuxNextChunk`](../../docs/core_catalog/bindings/image.lm2#L71182)

  Sets 'iter->chunk' to point to the next ('iter->chunk_num' + 1) or previous ('iter->chunk_num' - 1) chunk. These functions do not loop. Returns true on success, false otherwise.

  **Call shape [`WebPDemuxNextChunk`](../../docs/core_catalog/bindings/image.lm2#L71182):**

  ```lm2
  image\libwebp\WebPDemuxNextChunk(input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [demux.c:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-957)

  Source: [demux.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L213) · [demux.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L216)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_10a1fda2e3ec0ba4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDemuxNextFrame`](../../docs/core_catalog/bindings/image.lm2#L71306)

  Sets 'iter->fragment' to point to the next ('iter->frame_num' + 1) or previous ('iter->frame_num' - 1) frame. These functions do not loop. Returns true on success, false otherwise.

  **Call shape [`WebPDemuxNextFrame`](../../docs/core_catalog/bindings/image.lm2#L71306):**

  ```lm2
  image\libwebp\WebPDemuxNextFrame(input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [demux.c:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-883)

  Source: [demux.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L173) · [demux.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L176)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_5524db8ae23c92ae).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDemuxPartial`](../../docs/core_catalog/bindings/image.lm2#L70624)

  Parses the possibly incomplete WebP file given by 'data'. If 'state' is non-NULL it will be set to indicate the status of the demuxer. Returns NULL in case of error or if there isn't enough data to start parsing; and a WebPDemuxer object on successful parse. Note that WebPDemuxer keeps internal pointers to 'data' memory segment. If this data is volatile, the demuxer object should be deleted (by calling WebPDemuxDelete()) and WebPDemuxPartial() called again on the new data. This is usually an inexpensive operation.

  **Call shape [`WebPDemuxPartial`](../../docs/core_catalog/bindings/image.lm2#L70624):**

  ```lm2
  image\libwebp\WebPDemuxPartial(input_data input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [demux.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-109)

  Source: [demux.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L101) · [demux.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L109)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_8fd0075f38566ecf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDemuxPrevChunk`](../../docs/core_catalog/bindings/image.lm2#L71187)

  **Call shape [`WebPDemuxPrevChunk`](../../docs/core_catalog/bindings/image.lm2#L71187):**

  ```lm2
  image\libwebp\WebPDemuxPrevChunk(input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [demux.c:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-966)

  Source: [demux.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L217)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_698356ffdf68dc4a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDemuxPrevFrame`](../../docs/core_catalog/bindings/image.lm2#L71311)

  **Call shape [`WebPDemuxPrevFrame`](../../docs/core_catalog/bindings/image.lm2#L71311):**

  ```lm2
  image\libwebp\WebPDemuxPrevFrame(input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [demux.c:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-888)

  Source: [demux.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L177)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_76f0738567f8ad79).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDemuxReleaseChunkIterator`](../../docs/core_catalog/bindings/image.lm2#L71197)

  Releases any memory associated with 'iter'. Must be called before destroying the associated WebPDemuxer with WebPDemuxDelete().

  **Call shape [`WebPDemuxReleaseChunkIterator`](../../docs/core_catalog/bindings/image.lm2#L71197):**

  ```lm2
  image\libwebp\WebPDemuxReleaseChunkIterator(input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [demux.c:975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-975)

  Source: [demux.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L219) · [demux.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L222)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_20a1b105fc736cfa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDemuxReleaseIterator`](../../docs/core_catalog/bindings/image.lm2#L71321)

  Releases any memory associated with 'iter'. Must be called before any subsequent calls to WebPDemuxGetChunk() on the same iter. Also, must be called before destroying the associated WebPDemuxer with WebPDemuxDelete().

  **Call shape [`WebPDemuxReleaseIterator`](../../docs/core_catalog/bindings/image.lm2#L71321):**

  ```lm2
  image\libwebp\WebPDemuxReleaseIterator(input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [demux.c:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-894)

  Source: [demux.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L179) · [demux.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L183)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_ad8121c5f1924fc7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPGetDemuxVersion`](../../docs/core_catalog/bindings/image.lm2#L71069)

  ------------------------------------------------------------------------------

  **Call shape [`WebPGetDemuxVersion`](../../docs/core_catalog/bindings/image.lm2#L71069):**

  ```lm2
  image\libwebp\WebPGetDemuxVersion()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [demux.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-105)

  Source: [demux.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L73) · [demux.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_63dd141c89e87558).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\gd_close_gif`](../../docs/core_catalog/bindings/image.lm2#L2687)

  **Call shape [`gd_close_gif`](../../docs/core_catalog/bindings/image.lm2#L2687):**

  ```lm2
  image\gifdec\gd_close_gif(input_gif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gifdec.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=en#line-525)

  Source: [gifdec.h:50](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L50) · [gifdec.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/gifdec/gifdec.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_gifdec.md#method-capi_4de055fe79192dc9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: gifdec: gd_close_gif](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L50)

- [`image\gd_get_frame`](../../docs/core_catalog/bindings/image.lm2#L2679)

  Return 1 if got a frame; 0 if got GIF trailer; -1 if error.

  **Call shape [`gd_get_frame`](../../docs/core_catalog/bindings/image.lm2#L2679):**

  ```lm2
  image\gifdec\gd_get_frame(input_gif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gifdec.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=en#line-486)

  Source: [gifdec.c:484](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.c#L484) · [gifdec.h:46](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_gifdec.md#method-capi_d4936fc32c91ea9e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: gifdec: gd_get_frame](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L46)

- [`image\gd_is_bgcolor`](../../docs/core_catalog/bindings/image.lm2#L2668)

  **Call shape [`gd_is_bgcolor`](../../docs/core_catalog/bindings/image.lm2#L2668):**

  ```lm2
  image\gifdec\gd_is_bgcolor(input_gif input_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gifdec.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=en#line-513)

  Source: [gifdec.h:48](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L48) · [gifdec.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/gifdec/gifdec.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_gifdec.md#method-capi_f3edcc8f2606fd75).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: gifdec: gd_is_bgcolor](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L48)

- [`image\gd_render_frame`](../../docs/core_catalog/bindings/image.lm2#L2656)

  **Call shape [`gd_render_frame`](../../docs/core_catalog/bindings/image.lm2#L2656):**

  ```lm2
  image\gifdec\gd_render_frame(input_gif input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gifdec.c:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=en#line-506)

  Source: [gifdec.h:47](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L47) · [gifdec.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/gifdec/gifdec.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_gifdec.md#method-capi_7201a249ce2ea2f3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: gifdec: gd_render_frame](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L47)

- [`image\gd_rewind`](../../docs/core_catalog/bindings/image.lm2#L2692)

  **Call shape [`gd_rewind`](../../docs/core_catalog/bindings/image.lm2#L2692):**

  ```lm2
  image\gifdec\gd_rewind(input_gif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gifdec.c:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=en#line-519)

  Source: [gifdec.h:49](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L49) · [gifdec.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/gifdec/gifdec.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_gifdec.md#method-capi_873df9178571cf2c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: gifdec: gd_rewind](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L49)

- [`image\nsgif_create`](../../docs/core_catalog/bindings/image.lm2#L67336)

  Create the NSGIF object.

  **Result:** NSGIF_OK on success, or appropriate error otherwise.

  **Call shape [`nsgif_create`](../../docs/core_catalog/bindings/image.lm2#L67336):**

  ```lm2
  image\libnsgif\nsgif_create(input_bitmap_vt input_bitmap_fmt input_gif_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gif.c:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1492)

  Source: [gif.c:1491](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/src/gif.c#L1491) · [nsgif.h:251](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L251)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.md#method-capi_98e336c155c20086).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: libnsgif: nsgif_create](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L260)

- [`image\nsgif_data_complete`](../../docs/core_catalog/bindings/image.lm2#L67542)

  Tell libnsgif that all the gif data has been provided.

  **Call shape [`nsgif_data_complete`](../../docs/core_catalog/bindings/image.lm2#L67542):**

  ```lm2
  image\libnsgif\nsgif_data_complete(input_gif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gif.c:1767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1767)

  Source: [gif.c:1766](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/src/gif.c#L1766) · [nsgif.h:306](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L306)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.md#method-capi_246cd58d9ad18755).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: libnsgif: nsgif_data_complete](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L321)

- [`image\nsgif_data_scan`](../../docs/core_catalog/bindings/image.lm2#L67416)

  Scan the source image data.

  **Result:** NSGIF_OK on success, or appropriate error otherwise.

  **Call shape [`nsgif_data_scan`](../../docs/core_catalog/bindings/image.lm2#L67416):**

  ```lm2
  image\libnsgif\nsgif_data_scan(input_gif input_size input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gif.c:1612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1612)

  Source: [gif.c:1611](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/src/gif.c#L1611) · [nsgif.h:272](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L272)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.md#method-capi_2c56dfa10ef8b568).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: libnsgif: nsgif_data_scan](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L301)

- [`image\nsgif_destroy`](../../docs/core_catalog/bindings/image.lm2#L67548)

  Free a NSGIF object.

  **Call shape [`nsgif_destroy`](../../docs/core_catalog/bindings/image.lm2#L67548):**

  ```lm2
  image\libnsgif\nsgif_destroy(input_gif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gif.c:1387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1387)

  Source: [gif.c:1386](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/src/gif.c#L1386) · [nsgif.h:265](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L265)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.md#method-capi_f91738f806f53732).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: libnsgif: nsgif_destroy](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L270)

- [`image\nsgif_frame_prepare`](../../docs/core_catalog/bindings/image.lm2#L67400)

  Prepare to show a frame.

  **Result:** NSGIF_OK on success, or appropriate error otherwise.

  **Call shape [`nsgif_frame_prepare`](../../docs/core_catalog/bindings/image.lm2#L67400):**

  ```lm2
  image\libnsgif\nsgif_frame_prepare(input_gif input_area input_delay_cs input_frame_new)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gif.c:1877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1877)

  Source: [gif.c:1876](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/src/gif.c#L1876) · [nsgif.h:324](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L324)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.md#method-capi_f79d51bb6df6f93e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: libnsgif: nsgif_frame_prepare](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L342)

- [`image\nsgif_get_frame_info`](../../docs/core_catalog/bindings/image.lm2#L67350)

  Get information about a GIF from an `nsgif_t` object.

  **Result:** The gif frame info, or NULL on error.

  **Call shape [`nsgif_get_frame_info`](../../docs/core_catalog/bindings/image.lm2#L67350):**

  ```lm2
  image\libnsgif\nsgif_get_frame_info(input_gif input_frame)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gif.c:1994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1994)

  Source: [gif.c:1993](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/src/gif.c#L1993) · [nsgif.h:452](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L452)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.md#method-capi_033b2f8e2b6ab4f6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: libnsgif: nsgif_get_frame_info](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L460)

- [`image\nsgif_get_info`](../../docs/core_catalog/bindings/image.lm2#L67521)

  Get information about a GIF from an `nsgif_t` object.

  **Result:** The gif info, or NULL on error.

  **Call shape [`nsgif_get_info`](../../docs/core_catalog/bindings/image.lm2#L67521):**

  ```lm2
  image\libnsgif\nsgif_get_info(input_gif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gif.c:1988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1988)

  Source: [gif.c:1987](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/src/gif.c#L1987) · [nsgif.h:443](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L443)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.md#method-capi_ee651b4a8b37800a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: libnsgif: nsgif_get_info](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L450)

- [`image\nsgif_global_palette`](../../docs/core_catalog/bindings/image.lm2#L67364)

  Get the global colour palette.

  **Call shape [`nsgif_global_palette`](../../docs/core_catalog/bindings/image.lm2#L67364):**

  ```lm2
  image\libnsgif\nsgif_global_palette(input_gif input_table input_entries)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gif.c:2006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-2006)

  Source: [gif.c:2005](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/src/gif.c#L2005) · [nsgif.h:464](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L464)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.md#method-capi_7ced7007f6340456).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: libnsgif: nsgif_global_palette](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L476)

- [`image\nsgif_local_palette`](../../docs/core_catalog/bindings/image.lm2#L67382)

  Get the local colour palette for a frame.

  **Result:** true if a palette is returned, false otherwise.

  **Call shape [`nsgif_local_palette`](../../docs/core_catalog/bindings/image.lm2#L67382):**

  ```lm2
  image\libnsgif\nsgif_local_palette(input_gif input_frame input_table input_entries)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gif.c:2018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-2018)

  Source: [gif.c:2017](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/src/gif.c#L2017) · [nsgif.h:481](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L481)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.md#method-capi_7824027916fd19fc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: libnsgif: nsgif_local_palette](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L495)

- [`image\nsgif_reset`](../../docs/core_catalog/bindings/image.lm2#L67533)

  Reset a GIF animation.

  **Result:** NSGIF_OK on success, or appropriate error otherwise.

  **Call shape [`nsgif_reset`](../../docs/core_catalog/bindings/image.lm2#L67533):**

  ```lm2
  image\libnsgif\nsgif_reset(input_gif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gif.c:1867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1867)

  Source: [nsgif.h:363](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L363) · [nsgif.h:375](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L375)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.md#method-capi_5acdbee38771f57c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: libnsgif: nsgif_reset](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L375)

- [`image\nsgif_set_frame_delay_behaviour`](../../docs/core_catalog/bindings/image.lm2#L67430)

  Configure handling of small frame delays.

  **Call shape [`nsgif_set_frame_delay_behaviour`](../../docs/core_catalog/bindings/image.lm2#L67430):**

  ```lm2
  image\libnsgif\nsgif_set_frame_delay_behaviour(input_gif input_delay_min input_delay_default)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gif.c:1518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1518)

  Source: [gif.c:1517](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/src/gif.c#L1517) · [nsgif.h:501](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L501)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.md#method-capi_d009b30a7b436657).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: libnsgif: nsgif_set_frame_delay_behaviour](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L527)

- [`image\nsgif_str_disposal`](../../docs/core_catalog/bindings/image.lm2#L67320)

  Convert a disposal method to a string.

  **Result:** String representation of given disposal method.

  **Call shape [`nsgif_str_disposal`](../../docs/core_catalog/bindings/image.lm2#L67320):**

  ```lm2
  image\libnsgif\nsgif_str_disposal(input_disposal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gif.c:2065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-2065)

  Source: [gif.c:2064](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/src/gif.c#L2064) · [nsgif.h:414](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L414)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.md#method-capi_2c8edb29c9478e34).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: libnsgif: nsgif_str_disposal](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L420)

- [`image\nsgif_strerror`](../../docs/core_catalog/bindings/image.lm2#L67489)

  Convert an error code to a string.

  **Result:** String representation of given error code.

  **Call shape [`nsgif_strerror`](../../docs/core_catalog/bindings/image.lm2#L67489):**

  ```lm2
  image\libnsgif\nsgif_strerror(input_err)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gif.c:2043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-2043)

  Source: [gif.c:2042](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/src/gif.c#L2042) · [nsgif.h:243](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L243)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.md#method-capi_8e35f8b1b5e35732).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: libnsgif: nsgif_strerror](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L249)

<a id="example-capi_f3edcc8f2606fd75"></a>
#### Call template: `image\gd_is_bgcolor`

Recognize the palette background color [10, 20, 30].

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @image\gifdec\gd_GIF: gif
        uint8_t_array_3_parameter: color
        return: int
        run:
            return: image\gd_is_bgcolor(gif color)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `gif` | Live gd_GIF whose active palette entry at bgindex contains RGB bytes [10,20,30]. |
| `color` | Three readable uint8_t bytes [10,20,30]. |

Conditions of this example:

- Keep the decoder and active palette alive; do not substitute a color from a different palette.

The check expects the native result: `1`.

[LMX example](../../docs/core_catalog/bindings/graphics_gifdec.help.lm2#L51) · [LMX test](../../docs/core_catalog/bindings/graphics_gifdec.help.lm2#L65)

Test execution status: `NOT_RUN`.

<a id="example-capi_7824027916fd19fc"></a>
#### Call template: `image\nsgif_local_palette`

A valid frame that uses only the global palette reports no local palette.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @image\libnsgif\const_nsgif_t: gif
        uint32_t: frame
        image\libnsgif\uint32_t_array_NSGIF_MAX_COLOURS: table
        @size_t: entries
        return: native_bool
        run:
            return: image\nsgif_local_palette(gif frame table entries)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `gif` | Live nsgif_t after successful scanning of a complete one-frame GIF with a global color table and no local color table. |
| `frame` | `0` — Existing first frame. |
| `table` | Writable array of NSGIF_MAX_COLOURS native uint32_t entries, despite the expected no-palette result. |
| `entries` | Writable native size_t initialized to sentinel 123. |

Conditions of this example:

- Keep the scanned GIF input bytes live through palette access; select an actual frame rather than using the out-of-range guard as the example.

The check expects the native result: `0`.

The check observes the result and output data:

| Observation | Expected |
| --- | --- |
| Observe that the entries sentinel is unchanged when no local palette exists. | `123` |

[LMX example](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.help.lm2#L65) · [LMX test](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.help.lm2#L87)

Test execution status: `NOT_RUN`.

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

- [`image\jo_gif_end`](../../docs/core_catalog/bindings/image.lm2#L67072)

  gif | the state (returned from jo_gif_start)

  **Call shape [`jo_gif_end`](../../docs/core_catalog/bindings/image.lm2#L67072):**

  ```lm2
  image\jo_gif\jo_gif_end(input_gif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jo_gif.cpp:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L46) · [jo_gif.cpp:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/media_jo_gif.md#method-capi_b51b879aeb0dccae).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Author's source: jo_gif](https://www.jonolick.com/code.html)

- [`image\jo_gif_frame`](../../docs/core_catalog/bindings/image.lm2#L67062)

  gif | the state (returned from jo_gif_start) rgba | the pixels delayCsec | amount of time in between frames (in centiseconds) localPalette | true if you want a unique palette generated for this frame (does not effect future frames)

  **Call shape [`jo_gif_frame`](../../docs/core_catalog/bindings/image.lm2#L67062):**

  ```lm2
  image\jo_gif\jo_gif_frame(input_gif input_rgba input_delayCsec input_localPalette)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jo_gif.cpp:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L40) · [jo_gif.cpp:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/media_jo_gif.md#method-capi_d0152a072505d0ae).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Author's source: jo_gif](https://www.jonolick.com/code.html)

- [`image\jo_gif_start`](../../docs/core_catalog/bindings/image.lm2#L67044)

  width/height | the same for every frame repeat | 0 = loop forever, 1 = loop once, etc... palSize | must be power of 2 - 1. so, 255 not 256.

  **Call shape [`jo_gif_start`](../../docs/core_catalog/bindings/image.lm2#L67044):**

  ```lm2
  image\jo_gif\jo_gif_start(input_filename input_width input_height input_repeat input_palSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jo_gif.cpp:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L35) · [jo_gif.cpp:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/media_jo_gif.md#method-capi_004a3b6330597532).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Author's source: jo_gif](https://www.jonolick.com/code.html)

- [`image\msf_gif_begin`](../../docs/core_catalog/bindings/image.lm2#L73087)

  **Result:** Non-zero on success, 0 on error.

  **Call shape [`msf_gif_begin`](../../docs/core_catalog/bindings/image.lm2#L73087):**

  ```lm2
  image\msf_gif\msf_gif_begin(input_handle input_width input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [msf_gif.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-560)

  Source: [msf_gif.h:114](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L114) · [msf_gif.h:119](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_msf_gif.md#method-capi_a98b7ab22c3a203c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: msf_gif: msf_gif_begin](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L119)

- [`image\msf_gif_begin_to_file`](../../docs/core_catalog/bindings/image.lm2#L73109)

  TO-FILE FUNCTIONS These functions are equivalent to the ones above, but they write results to a file incrementally, instead of building a buffer in memory. This can result in lower memory usage when saving large gifs, because memory usage is bounded by only the size of a single frame, and is not dependent on the number of frames. There is currently no reason to use these unless you are on a memory-constrained platform. If in doubt about which API to use, for now you should use the normal (non-file) functions above. The signature of MsfGifFileWriteFunc matches fwrite for convenience, so that you can use the C file API like so: FILE * fp = fopen("MyGif.gif", "wb"); msf_gif_begin_to_file(&handle, width, height, (MsfGifFileWriteFunc) fwrite, (void *) fp); msf_gif_frame_to_file(...) msf_gif_end_to_file(&handle); fclose(fp); If you use a custom file write function, you must take care to return the same values that fwrite() would return. Note that all three functions will potentially write to the file.

  **Call shape [`msf_gif_begin_to_file`](../../docs/core_catalog/bindings/image.lm2#L73109):**

  ```lm2
  image\msf_gif\msf_gif_begin_to_file(input_handle input_width input_height input_func input_filePointer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [msf_gif.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-667)

  Source: [msf_gif.h:162](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L162) · [msf_gif.h:176](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L176)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_msf_gif.md#method-capi_e2465970a924a42c).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: msf_gif: msf_gif_begin_to_file](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L176)

- [`image\msf_gif_end`](../../docs/core_catalog/bindings/image.lm2#L73158)

  **Result:** A block of memory containing the gif file data, or NULL on error.
  You are responsible for freeing this via `msf_gif_free()`.

  **Call shape [`msf_gif_end`](../../docs/core_catalog/bindings/image.lm2#L73158):**

  ```lm2
  image\msf_gif\msf_gif_end(input_handle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [msf_gif.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-634)

  Source: [msf_gif.h:140](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L140) · [msf_gif.h:144](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L144)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_msf_gif.md#method-capi_e362bf5394bf3291).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: msf_gif: msf_gif_end](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L144)

- [`image\msf_gif_end_to_file`](../../docs/core_catalog/bindings/image.lm2#L73167)

  **Call shape [`msf_gif_end_to_file`](../../docs/core_catalog/bindings/image.lm2#L73167):**

  ```lm2
  image\msf_gif\msf_gif_end_to_file(input_handle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [msf_gif.h:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-684)

  Source: [msf_gif.h:178](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L178) · [msf_gif.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/msf_gif/msf_gif.h#L178)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_msf_gif.md#method-capi_bfd93ef75c1c7915).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: msf_gif: msf_gif_end_to_file](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L178)

- [`image\msf_gif_frame`](../../docs/core_catalog/bindings/image.lm2#L73137)

  **Result:** Non-zero on success, 0 on error.

  **Call shape [`msf_gif_frame`](../../docs/core_catalog/bindings/image.lm2#L73137):**

  ```lm2
  image\msf_gif\msf_gif_frame(input_handle input_pixelData input_centiSecondsPerFrame input_quality input_pitchInBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [msf_gif.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-607)

  Source: [msf_gif.h:121](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L121) · [msf_gif.h:138](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_msf_gif.md#method-capi_3ceab790ef2a7849).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: msf_gif: msf_gif_frame](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L138)

- [`image\msf_gif_frame_to_file`](../../docs/core_catalog/bindings/image.lm2#L73146)

  **Call shape [`msf_gif_frame_to_file`](../../docs/core_catalog/bindings/image.lm2#L73146):**

  ```lm2
  image\msf_gif\msf_gif_frame_to_file(input_handle input_pixelData input_centiSecondsPerFrame input_quality input_pitchInBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [msf_gif.h:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-673)

  Source: [msf_gif.h:177](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L177) · [msf_gif.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/msf_gif/msf_gif.h#L177)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_msf_gif.md#method-capi_9736a133ad7c4c13).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: msf_gif: msf_gif_frame_to_file](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L177)

- [`image\msf_gif_free`](../../docs/core_catalog/bindings/image.lm2#L73062)

  **Call shape [`msf_gif_free`](../../docs/core_catalog/bindings/image.lm2#L73062):**

  ```lm2
  image\msf_gif\msf_gif_free(input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [msf_gif.h:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-659)

  Source: [msf_gif.h:146](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L146) · [msf_gif.h:149](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L149)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_msf_gif.md#method-capi_5cc2ad6823eafb44).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: msf_gif: msf_gif_free](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L149)

<a id="example-capi_004a3b6330597532"></a>
#### Call template: `image\jo_gif_start`

Create a 16 by 16 GIF, append a frame, finalize it and check GIF89a header dimensions and trailer.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        const_char_ptr: filename
        short: width
        short: height
        short: repeat
        int: palSize
        return: image\jo_gif\jo_gif_t
        run:
            return: image\jo_gif_start(filename width height repeat palSize)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `filename` | NUL-terminated path to a fresh isolated test output file, never an existing user document. |
| `width` | `16` — Frame width. |
| `height` | `16` — Frame height. |
| `repeat` | `0` — Loop forever according to the retained GIF API. |
| `palSize` | `32` — The declaration names this palSize, but the implementation consumes number of colors; use 32 colors. |

Conditions of this example:

- Use the by-value jo_gif_t result under the selected C header/build profile.
- The fixture observer must check fp is non-null, append one live 16x16 RGBA frame, finalize exactly once with jo_gif_end and then inspect the closed output file.
- The retained encoder writes native short dimension bytes directly, so this fixture uses the supported little-endian profile.
- The fixture owns and removes only its own temporary output file after checks.

The check observes the result and output data:

| Observation | Expected |
| --- | --- |
| Project returned jo_gif_t.width as int while retaining the same mutable struct instance for frame/end calls. | `16` |
| Read exactly the first six bytes of the completed GIF file. Return exactly these published output bytes as a live LMX []u8 array; comparison is performed by the LMX check. | `[71, 73, 70, 56, 57, 97]` |
| Decode file header bytes 8..9 as little-endian height. | `16` |
| The last output byte after jo_gif_end is GIF trailer 0x3b. | `59` |

[LMX example](../../docs/core_catalog/bindings/media_jo_gif.help.lm2#L78) · [LMX test](../../docs/core_catalog/bindings/media_jo_gif.help.lm2#L119)

Test execution status: `NOT_RUN`.

<a id="example-capi_a98b7ab22c3a203c"></a>
#### Call template: `image\msf_gif_begin`

Start a 16 by 16 GIF and verify its generated GIF89a logical-screen header.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @image\msf_gif\MsfGifState: handle
        int: width
        int: height
        return: int
        run:
            return: image\msf_gif_begin(handle width height)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `handle` | Writable zero-initialized MsfGifState not already owning an active encoding. |
| `width` | `16` — Logical-screen width. |
| `height` | `16` — Logical-screen height. |

Conditions of this example:

- The fixture owns and finalizes the encoder with msf_gif_end, then releases any returned buffer with msf_gif_free.
- The retained header writes width/height bytes from native integers, so this concrete byte oracle requires the supported little-endian native profile.

The check expects the native result: `1`.

The check observes the result and output data:

| Observation | Expected |
| --- | --- |
| Read exactly the first six bytes of the completed GIF file. Return exactly these published output bytes as a live LMX []u8 array; comparison is performed by the LMX check. | `[71, 73, 70, 56, 57, 97]` |
| Decode header bytes 6..7 as little-endian unsigned width. | `16` |
| Decode header bytes 8..9 as little-endian unsigned height. | `16` |

[LMX example](../../docs/core_catalog/bindings/graphics_msf_gif.help.lm2#L65) · [LMX test](../../docs/core_catalog/bindings/graphics_msf_gif.help.lm2#L98)

Test execution status: `NOT_RUN`.

<a id="family-animation-data"></a>
### Animation data storage

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `webp_data`, `src`, `dst` | WebP byte-array description; copying reads src and gives dst its own copy. Clear releases the selected description’s data. |

- [`image\WebPDataClear`](../../docs/core_catalog/bindings/image.lm2#L71220)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Execution: NOT_RUN.

  **Call shape [`WebPDataClear`](../../docs/core_catalog/bindings/image.lm2#L71220):**

  ```lm2
  image\libwebp\WebPDataClear(input_webp_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mux_types.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=en#line-74)

  Source: [mux_types.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux_types.h#L72) · [mux_types.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux_types.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_33279b1754e93e04).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDataCopy`](../../docs/core_catalog/bindings/image.lm2#L70608)

  Allocates necessary storage for 'dst' and copies the contents of 'src'. Returns true on success.

  **Call shape [`WebPDataCopy`](../../docs/core_catalog/bindings/image.lm2#L70608):**

  ```lm2
  image\libwebp\WebPDataCopy(input_src input_dst)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mux_types.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=en#line-83)

  Source: [mux_types.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux_types.h#L81) · [mux_types.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux_types.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_7144bfcf73b1bf73).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDataInit`](../../docs/core_catalog/bindings/image.lm2#L71226)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Execution: NOT_RUN.

  **Call shape [`WebPDataInit`](../../docs/core_catalog/bindings/image.lm2#L71226):**

  ```lm2
  image\libwebp\WebPDataInit(input_webp_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mux_types.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=en#line-66)

  Source: [mux_types.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux_types.h#L65) · [mux_types.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux_types.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_ed404817c844e0d8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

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

- [`image\WebPGetMuxVersion`](../../docs/core_catalog/bindings/image.lm2#L71082)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Execution: NOT_RUN. Source prerequisites: WebP-файл(ы) пользователя, параметры CLI; выходные файлы по явным аргументам.

  **Call shape [`WebPGetMuxVersion`](../../docs/core_catalog/bindings/image.lm2#L71082):**

  ```lm2
  image\libwebp\WebPGetMuxVersion()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [muxinternal.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxinternal.c&lang=en#line-45)

  Source: [mux.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L98) · [mux.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_876e6ad063c417b6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxAssemble`](../../docs/core_catalog/bindings/image.lm2#L70198)

  Assembles all chunks in WebP RIFF format and returns in 'assembled_data'. This function also validates the mux object. Note: The content of 'assembled_data' will be ignored and overwritten. Also, the content of 'assembled_data' is allocated using WebPMalloc(), and NOT owned by the 'mux' object. It MUST be deallocated by the caller by calling WebPDataClear(). It's always safe to call WebPDataClear() upon return, even in case of error. Parameters: mux - (in/out) object whose chunks are to be assembled assembled_data - (out) assembled WebP data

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Execution: NOT_RUN. Source prerequisites: WebP-файл(ы) пользователя, параметры CLI; выходные файлы по явным аргументам.

  **Call shape [`WebPMuxAssemble`](../../docs/core_catalog/bindings/image.lm2#L70198):**

  ```lm2
  image\libwebp\WebPMuxAssemble(input_mux input_assembled_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [muxedit.c:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-610)

  Source: [mux.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L386) · [mux.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L401)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_92cd8b0256c94397).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxCreate`](../../docs/core_catalog/bindings/image.lm2#L70562)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Execution: NOT_RUN. Source prerequisites: WebP-файл(ы) пользователя, параметры CLI; выходные файлы по явным аргументам.

  **Call shape [`WebPMuxCreate`](../../docs/core_catalog/bindings/image.lm2#L70562):**

  ```lm2
  image\libwebp\WebPMuxCreate(input_bitstream input_copy_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mux.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-140)

  Source: [mux.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L130) · [mux.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_4e495e7a65bdb14b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxCreateInternal`](../../docs/core_catalog/bindings/image.lm2#L70578)

  ------------------------------------------------------------------------------ Create a mux object from WebP-RIFF data.

  **Call shape [`WebPMuxCreateInternal`](../../docs/core_catalog/bindings/image.lm2#L70578):**

  ```lm2
  image\libwebp\WebPMuxCreateInternal(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [muxread.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=en#line-187)

  Source: [muxread.c:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/mux/muxread.c#L184) · [mux.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_c67f2c99f5ae8dc2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxDelete`](../../docs/core_catalog/bindings/image.lm2#L71347)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Execution: NOT_RUN. Source prerequisites: WebP-файл(ы) пользователя, параметры CLI; выходные файлы по явным аргументам.

  **Call shape [`WebPMuxDelete`](../../docs/core_catalog/bindings/image.lm2#L71347):**

  ```lm2
  image\libwebp\WebPMuxDelete(input_mux)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [muxedit.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-65)

  Source: [mux.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L118) · [mux.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_4ae08005508cae8b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxDeleteChunk`](../../docs/core_catalog/bindings/image.lm2#L70142)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Execution: NOT_RUN. Source prerequisites: WebP-файл(ы) пользователя, параметры CLI; выходные файлы по явным аргументам.

  **Call shape [`WebPMuxDeleteChunk`](../../docs/core_catalog/bindings/image.lm2#L70142):**

  ```lm2
  image\libwebp\WebPMuxDeleteChunk(input_mux input_fourcc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [muxedit.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-386)

  Source: [muxedit.c:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/mux/muxedit.c#L383) · [mux.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L188)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_7b617a39a3d0712a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxDeleteFrame`](../../docs/core_catalog/bindings/image.lm2#L70272)

  Deletes a frame from the mux object. nth=0 has a special meaning - last position. Parameters: mux - (in/out) object from which a frame is to be deleted nth - (in) The position from which the frame is to be deleted

  **Result:** WEBP_MUX_INVALID_ARGUMENT - if mux is NULL.
  WEBP_MUX_NOT_FOUND - If there are less than nth frames in the mux object
  before deletion.
  WEBP_MUX_OK - on success.

  **Call shape [`WebPMuxDeleteFrame`](../../docs/core_catalog/bindings/image.lm2#L70272):**

  ```lm2
  image\libwebp\WebPMuxDeleteFrame(input_mux input_nth)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [muxedit.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-391)

  Source: [mux.h:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L275) · [mux.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L285)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_b1f340c9d7d08b34).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxGetAnimationParams`](../../docs/core_catalog/bindings/image.lm2#L70866)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Execution: NOT_RUN. Source prerequisites: WebP-файл(ы) пользователя, параметры CLI; выходные файлы по явным аргументам.

  **Call shape [`WebPMuxGetAnimationParams`](../../docs/core_catalog/bindings/image.lm2#L70866):**

  ```lm2
  image\libwebp\WebPMuxGetAnimationParams(input_mux input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [muxread.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=en#line-515)

  Source: [mux.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L312) · [mux.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L320)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_0d295b5817b0c8a5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxGetCanvasSize`](../../docs/core_catalog/bindings/image.lm2#L70885)

  Gets the canvas size from the mux object. Note: This method assumes that the VP8X chunk, if present, is up-to-date. That is, the mux object hasn't been modified since the last call to WebPMuxAssemble() or WebPMuxCreate(). Parameters: mux - (in) object from which the canvas size is to be fetched width - (out) canvas width height - (out) canvas height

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Execution: NOT_RUN. Source prerequisites: WebP-файл(ы) пользователя, параметры CLI; выходные файлы по явным аргументам.

  **Call shape [`WebPMuxGetCanvasSize`](../../docs/core_catalog/bindings/image.lm2#L70885):**

  ```lm2
  image\libwebp\WebPMuxGetCanvasSize(input_mux input_width input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [muxread.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=en#line-374)

  Source: [mux.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L344) · [mux.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L356)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_2e8cb8d63b3f2d90).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxGetChunk`](../../docs/core_catalog/bindings/image.lm2#L70850)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Execution: NOT_RUN. Source prerequisites: WebP-файл(ы) пользователя, параметры CLI; выходные файлы по явным аргументам.

  **Call shape [`WebPMuxGetChunk`](../../docs/core_catalog/bindings/image.lm2#L70850):**

  ```lm2
  image\libwebp\WebPMuxGetChunk(input_mux input_fourcc input_chunk_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [muxread.c:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=en#line-437)

  Source: [mux.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L173) · [mux.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L185)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_52e3cd93051553c8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxGetFeatures`](../../docs/core_catalog/bindings/image.lm2#L70904)

  Gets the feature flags from the mux object. Note: This method assumes that the VP8X chunk, if present, is up-to-date. That is, the mux object hasn't been modified since the last call to WebPMuxAssemble() or WebPMuxCreate(). Parameters: mux - (in) object from which the features are to be fetched flags - (out) the flags specifying which features are present in the mux object. This will be an OR of various flag values. Enum 'WebPFeatureFlags' can be used to test individual flag values.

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Execution: NOT_RUN. Source prerequisites: WebP-файл(ы) пользователя, параметры CLI; выходные файлы по явным аргументам.

  **Call shape [`WebPMuxGetFeatures`](../../docs/core_catalog/bindings/image.lm2#L70904):**

  ```lm2
  image\libwebp\WebPMuxGetFeatures(input_mux input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [muxread.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=en#line-381)

  Source: [mux.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L359) · [mux.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L372)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_8f8c59b620975263).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxGetFrame`](../../docs/core_catalog/bindings/image.lm2#L70925)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Execution: NOT_RUN. Source prerequisites: WebP-файл(ы) пользователя, параметры CLI; выходные файлы по явным аргументам.

  **Call shape [`WebPMuxGetFrame`](../../docs/core_catalog/bindings/image.lm2#L70925):**

  ```lm2
  image\libwebp\WebPMuxGetFrame(input_mux input_nth input_frame)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [muxread.c:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=en#line-494)

  Source: [mux.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L257) · [mux.h:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L272)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_546caf516e3a1cb7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxNew`](../../docs/core_catalog/bindings/image.lm2#L71092)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Execution: NOT_RUN. Source prerequisites: WebP-файл(ы) пользователя, параметры CLI; выходные файлы по явным аргументам.

  **Call shape [`WebPMuxNew`](../../docs/core_catalog/bindings/image.lm2#L71092):**

  ```lm2
  image\libwebp\WebPMuxNew()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [mux.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-114)

  Source: [mux.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L110) · [mux.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_98e2050dd796478f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxNumChunks`](../../docs/core_catalog/bindings/image.lm2#L70829)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Execution: NOT_RUN. Source prerequisites: WebP-файл(ы) пользователя, параметры CLI; выходные файлы по явным аргументам.

  **Call shape [`WebPMuxNumChunks`](../../docs/core_catalog/bindings/image.lm2#L70829):**

  ```lm2
  image\libwebp\WebPMuxNumChunks(input_mux input_id input_num_elements)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [muxread.c:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=en#line-553)

  Source: [mux.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L375) · [mux.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L383)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_553417cff9b70485).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxPushFrame`](../../docs/core_catalog/bindings/image.lm2#L70256)

  Adds a frame at the end of the mux object. Notes: (1) frame.id should be WEBP_CHUNK_ANMF (2) For setting a non-animated image, use WebPMuxSetImage() instead. (3) Type of frame being pushed must be same as the frames in mux. (4) As WebP only supports even offsets, any odd offset will be snapped to an even location using: offset &= ~1 Parameters: mux - (in/out) object to which the frame is to be added frame - (in) frame data. copy_data - (in) value 1 indicates given data WILL be copied to the mux object and value 0 indicates data will NOT be copied. If the data is not copied, it must exist until a call to WebPMuxAssemble() is made.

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Execution: NOT_RUN. Source prerequisites: WebP-файл(ы) пользователя, параметры CLI; выходные файлы по явным аргументам.

  **Call shape [`WebPMuxPushFrame`](../../docs/core_catalog/bindings/image.lm2#L70256):**

  ```lm2
  image\libwebp\WebPMuxPushFrame(input_mux input_frame input_copy_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [muxedit.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-275)

  Source: [mux.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L236) · [mux.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L254)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_b86c576fa2d14c62).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxSetAnimationParams`](../../docs/core_catalog/bindings/image.lm2#L70235)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Execution: NOT_RUN. Source prerequisites: WebP-файл(ы) пользователя, параметры CLI; выходные файлы по явным аргументам.

  **Call shape [`WebPMuxSetAnimationParams`](../../docs/core_catalog/bindings/image.lm2#L70235):**

  ```lm2
  image\libwebp\WebPMuxSetAnimationParams(input_mux input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [muxedit.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-336)

  Source: [mux.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L300) · [mux.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L309)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_e2f8107d9aa69ed5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxSetCanvasSize`](../../docs/core_catalog/bindings/image.lm2#L70180)

  ------------------------------------------------------------------------------ Misc Utilities.

  **Result:** WEBP_MUX_INVALID_ARGUMENT - if mux is NULL; or
  width or height are invalid or out of bounds
  WEBP_MUX_OK - on success.

  **Call shape [`WebPMuxSetCanvasSize`](../../docs/core_catalog/bindings/image.lm2#L70180):**

  ```lm2
  image\libwebp\WebPMuxSetCanvasSize(input_mux input_width input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [muxedit.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-357)

  Source: [mux.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L323) · [mux.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L341)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_71108fe4dc023c97).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxSetChunk`](../../docs/core_catalog/bindings/image.lm2#L70163)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Execution: NOT_RUN. Source prerequisites: WebP-файл(ы) пользователя, параметры CLI; выходные файлы по явным аргументам.

  **Call shape [`WebPMuxSetChunk`](../../docs/core_catalog/bindings/image.lm2#L70163):**

  ```lm2
  image\libwebp\WebPMuxSetChunk(input_mux input_fourcc input_chunk_data input_copy_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [muxedit.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-189)

  Source: [muxedit.c:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/mux/muxedit.c#L186) · [mux.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_55e09cd02e043d3a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxSetImage`](../../docs/core_catalog/bindings/image.lm2#L70219)

  Sets the (non-animated) image in the mux object. Note: Any existing images (including frames) will be removed. Parameters: mux - (in/out) object in which the image is to be set bitstream - (in) can be a raw VP8/VP8L bitstream or a single-image WebP file (non-animated) copy_data - (in) value 1 indicates given data WILL be copied to the mux object and value 0 indicates data will NOT be copied. If the data is not copied, it must exist until a call to WebPMuxAssemble() is made.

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Execution: NOT_RUN. Source prerequisites: WebP-файл(ы) пользователя, параметры CLI; выходные файлы по явным аргументам.

  **Call shape [`WebPMuxSetImage`](../../docs/core_catalog/bindings/image.lm2#L70219):**

  ```lm2
  image\libwebp\WebPMuxSetImage(input_mux input_bitstream input_copy_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [muxedit.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-244)

  Source: [mux.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L219) · [mux.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L233)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_7d7fc335f32bad84).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPNewInternal`](../../docs/core_catalog/bindings/image.lm2#L69283)

  **Call shape [`WebPNewInternal`](../../docs/core_catalog/bindings/image.lm2#L69283):**

  ```lm2
  image\libwebp\WebPNewInternal(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [muxedit.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-37)

  Source: [mux.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L108) · [muxedit.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/mux/muxedit.c#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_5e113a2544a5e9d5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

<a id="family-animation-frame"></a>
### Drawing a rectangular outline

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `oc` | Destination canvas. |
| `x`, `y`, `w`, `h` | Outline top-left position, width and height in pixels. |
| `color` | Packed outline color. |
| `thiccness` | Outline thickness in pixels. |

- [`image\olivec_frame`](../../docs/core_catalog/bindings/image.lm2#L73581)

  **Call shape [`olivec_frame`](../../docs/core_catalog/bindings/image.lm2#L73581):**

  ```lm2
  image\olive\olivec_frame(input_oc input_x input_y input_w input_h input_thiccness input_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [olive.c:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-574)

  Source: [olive.c:421](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L421) · [olive.c:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L421)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_olive.md#method-capi_e48062f17698344a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_frame](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L421)

[All operator groups](../operators.en.md) · [Images](image.en.md)
