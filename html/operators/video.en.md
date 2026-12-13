# Video

Video — the h264bsd, jo_mpeg, minih264, nestegg and pl_mpeg libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `video`.

A container is first split into streams and packets; a decoder then receives compressed data and produces frames. An encoder performs the reverse task, accepting frames in a specified format and producing a compressed stream.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| h264bsd | [Help](../../docs/core_catalog/bindings/media_h264bsd.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_h264bsd.md#example) | [Adapters](../../docs/core_catalog/bindings/video.lm2#L8) | Decode H.264 bitstreams and use the scalar code-word utilities in the retained non-NEON profile. |
| jo_mpeg | [Help](../../docs/core_catalog/bindings/media_jo_mpeg.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_jo_mpeg.md#example) | [Adapters](../../docs/core_catalog/bindings/video.lm2#L2299) | Writing video frames to an MPEG stream. |
| minih264 | [Help](../../docs/core_catalog/bindings/media_minih264.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_minih264.md#example) | [Adapters](../../docs/core_catalog/bindings/video.lm2#L2322) | Encode H.264 with caller-allocated persistent and scratch storage after checking frame-creation parameters. |
| nestegg | [Help](../../docs/core_catalog/bindings/media_nestegg.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_nestegg.md#example) | [Adapters](../../docs/core_catalog/bindings/video.lm2#L2452) | Demultiplex WebM/Matroska and inspect container headers without opening a network connection. |
| pl_mpeg | [Help](../../docs/core_catalog/bindings/media_pl_mpeg.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#example) | [Adapters](../../docs/core_catalog/bindings/video.lm2#L3135) | Demultiplex and decode MPEG streams through explicit buffers and callbacks. |

## Contents

- [Decoding and frames](#purpose-decoding)
- [Encoding](#purpose-encoding)
- [Streams and containers](#purpose-demux)
- [Reading and seeking](#purpose-input)
- [Contexts and options](#purpose-configuration)

<a id="purpose-decoding"></a>
## Decoding and frames

| Arguments | Meaning and use |
| --- | --- |
| `pStorage`, `self`, `context` | Decoder state and its current position/frame buffers. |
| `pStrmData`, `data`, `pNalUnit`, `pSeqParamSet` | Input stream or parsed H.264 NAL/sequence parameters. |
| `frame`, `image`, `pOutput` | Decoded frame or destination for its pointer; its lifetime is tied to decoder state. |
| `dest`, `stride`, `width`, `height` | Pixel buffer, row stride in bytes and image dimensions in pixels for pl_mpeg conversion functions. |
| `picId`, `isIdrPic`, `numErrMbs` | Picture ID, IDR flag and number of macroblocks with errors. |

- [`video\h264bsdAlloc`](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_5951aef988d939ad)

  **Call form `h264bsdAlloc`:** C99 f() does not establish the argument contract

  **C implementation:** [h264bsd_decoder.c:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-1110)

  Source: [h264bsd_decoder.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-88) · [LMX description: media_h264bsd.lmx:77](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fmedia_h264bsd.lmx&lang=en#line-77)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_5951aef988d939ad).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_decoder.h:88 (h264bsd: h264bsdAlloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-88) · [LMX description: media_h264bsd.lmx:77](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fmedia_h264bsd.lmx&lang=en#line-77)

- [`video\h264bsdAllocateDpbImage`](../../docs/core_catalog/bindings/video.lm2#L1714)

  ------------------------------------------------------------------------------

  **Result:** pointer to memory area for the image

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdAllocateDpbImage`](../../docs/core_catalog/bindings/video.lm2#L1714):**

  ```lm2
  video\h264bsd\h264bsdAllocateDpbImage(input_dpb)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdAllocateDpbImage

  Functional description:
  function to allocate memory for a image. This function does not
  really allocate any memory but reserves one of the buffer
  positions for decoding of current picture

  </details>

  **C implementation:** [h264bsd_dpb.c:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-878)

  Source: [h264bsd_dpb.c:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-863) · [h264bsd_dpb.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-120) · [LMX adapter: video.lm2:1706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1706)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_c493a317820c48d2).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_dpb.h:120 (h264bsd: h264bsdAllocateDpbImage)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-120) · [LMX adapter: video.lm2:1706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1706)

- [`video\h264bsdCheckFrameNum`](../../docs/core_catalog/bindings/video.lm2#L1201)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK       success
  HANTRO_NOK      invalid stream data

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdCheckFrameNum`](../../docs/core_catalog/bindings/video.lm2#L1201):**

  ```lm2
  video\h264bsd\h264bsdCheckFrameNum(input_pStrmData input_maxFrameNum input_frameNum)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdCheckFrameNum

  Functional description:
  Peek value of frame_num from the slice header. Function does not
  modify current stream positions but copies the stream data
  structure to tmp structure which is used while accessing stream
  data.

  Inputs:
  pStrmData       pointer to stream data structure
  maxFrameNum

  Outputs:
  frameNum        value is stored here

  </details>

  **C implementation:** [h264bsd_slice_header.c:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-791)

  Source: [h264bsd_slice_header.c:768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-768) · [h264bsd_slice_header.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.h&lang=en#line-143) · [LMX adapter: video.lm2:1189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1189)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_81591d8beefe24c3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCheckGapsInFrameNum`](../../docs/core_catalog/bindings/video.lm2#L230)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK   success
  HANTRO_NOK  error in sliding window reference picture marking or
  frameNum equal to previous reference frame used for
  a reference picture

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdCheckGapsInFrameNum`](../../docs/core_catalog/bindings/video.lm2#L230):**

  ```lm2
  video\h264bsd\h264bsdCheckGapsInFrameNum(input_dpb input_frameNum input_isRefPic input_gapsAllowed)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdCheckGapsInFrameNum

  Functional description:
  Function to check gaps in frame_num and generate non-existing
  (short term) reference pictures if necessary. This function should
  be called only for non-IDR pictures.

  Inputs:
  dpb         pointer to dpb data structure
  frameNum    frame number of the current picture
  isRefPic    flag to indicate if current picture is a reference or
  non-reference picture
  gapsAllowed Flag which indicates active SPS stance on whether
  to allow gaps

  Outputs:
  dpb         'buffer' possibly modified by inserting non-existing
  pictures with sliding window marking process

  </details>

  **C implementation:** [h264bsd_dpb.c:1245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-1245)

  Source: [h264bsd_dpb.c:1216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-1216) · [h264bsd_dpb.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-140) · [LMX adapter: video.lm2:215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-215)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_854002bebf34e96e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_dpb.h:140 (h264bsd: h264bsdCheckGapsInFrameNum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-140) · [LMX adapter: video.lm2:215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-215)

- [`video\h264bsdCheckValidParamSets`](../../docs/core_catalog/bindings/video.lm2#L1777)

  ------------------------------------------------------------------------------

  **Result:** 1       at least one valid SPS/PPS combination found
  0       no valid param set combinations found

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdCheckValidParamSets`](../../docs/core_catalog/bindings/video.lm2#L1777):**

  ```lm2
  video\h264bsd\h264bsdCheckValidParamSets(input_pStorage)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdCheckValidParamSets

  Functional description:
  Check if any valid parameter set combinations (SPS/PPS) exists.

  Inputs:
  pStorage    pointer to storage structure

  </details>

  **C implementation:** [h264bsd_decoder.c:864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-864)

  Source: [h264bsd_decoder.c:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-847) · [h264bsd_decoder.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-82) · [LMX adapter: video.lm2:1769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1769)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_90e7a9011b0c9f94).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_decoder.h:82 (h264bsd: h264bsdCheckValidParamSets)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-82) · [LMX adapter: video.lm2:1769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1769)

- [`video\h264bsdConvertToBGRA`](../../docs/core_catalog/bindings/video.lm2#L1589)

  ------------------------------------------------------------------------------

  **Result:** none

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdConvertToBGRA`](../../docs/core_catalog/bindings/video.lm2#L1589):**

  ```lm2
  video\h264bsd\h264bsdConvertToBGRA(input_width input_height input_data input_pOutput)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdConvertToBGRA

  Functional description:
  Convert decoded image data BGRA format.
  BGRA is the color format most commonly used by Windows.
  BGRA format uses u32 pixels where the MSB is alpha.
  Note* While this function is available, it is not heavily optimized.
  If possible, you should use decoded image data directly.
  This function should only be used when there is no other way to get BGRA data.

  Inputs:
  width       width of the image in pixels
  height      height of the image in pixels
  data        pointer to decoded image data

  Outputs:
  pOutput     pointer to the buffer where the BGRA data will be written

  </details>

  **C implementation:** [h264bsd_decoder.c:1244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-1244)

  Source: [h264bsd_decoder.c:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-1219) · [h264bsd_decoder.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-92) · [LMX adapter: video.lm2:1577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1577)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_98a5337727438e35).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_decoder.h:92 (h264bsd: h264bsdConvertToBGRA)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-92) · [LMX adapter: video.lm2:1577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1577)

- [`video\h264bsdConvertToRGBA`](../../docs/core_catalog/bindings/video.lm2#L1599)

  ------------------------------------------------------------------------------

  **Result:** none

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdConvertToRGBA`](../../docs/core_catalog/bindings/video.lm2#L1599):**

  ```lm2
  video\h264bsd\h264bsdConvertToRGBA(input_width input_height input_data input_pOutput)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdConvertToRGBA

  Functional description:
  Convert decoded image data RGBA format.
  RGBA is the color format most commonly used by OpenGL.
  RGBA format uses u32 pixels where the MSB is alpha.
  Note* While this function is available, it is not heavily optimized.
  If possible, you should use decoded image data directly.
  This function should only be used when there is no other way to get RGBA data.

  Inputs:
  width       width of the image in pixels
  height      height of the image in pixels
  data        pointer to decoded image data

  Outputs:
  pOutput     pointer to the buffer where the RGBA data will be written

  </details>

  **C implementation:** [h264bsd_decoder.c:1163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-1163)

  Source: [h264bsd_decoder.c:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-1138) · [h264bsd_decoder.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-91) · [LMX adapter: video.lm2:1577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1577)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_264231cb63c00539).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_decoder.h:91 (h264bsd: h264bsdConvertToRGBA)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-91) · [LMX adapter: video.lm2:1577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1577)

- [`video\h264bsdConvertToYCbCrA`](../../docs/core_catalog/bindings/video.lm2#L1609)

  ------------------------------------------------------------------------------

  **Result:** none

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdConvertToYCbCrA`](../../docs/core_catalog/bindings/video.lm2#L1609):**

  ```lm2
  video\h264bsd\h264bsdConvertToYCbCrA(input_width input_height input_data input_pOutput)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdConvertToYCbCrA

  Functional description:
  Convert decoded image data YCbCrA format.
  YCbCrA is a 4:4:4 format that uses u32 pixels where the MSB is alpha.
  Note* While this function is available, it is not heavily optimized.
  If possible, you should use decoded image data directly.
  This function should only be used when there is no other way to get YCbCrA data.

  Inputs:
  width       width of the image in pixels
  height      height of the image in pixels
  data        pointer to decoded image data

  Outputs:
  pOutput     pointer to the buffer where the YCbCrA data will be written

  </details>

  **C implementation:** [h264bsd_decoder.c:1324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-1324)

  Source: [h264bsd_decoder.c:1300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-1300) · [h264bsd_decoder.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-93) · [LMX adapter: video.lm2:1577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1577)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_29584b41e7b9e2a0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_decoder.h:93 (h264bsd: h264bsdConvertToYCbCrA)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-93) · [LMX adapter: video.lm2:1577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1577)

- [`video\h264bsdCroppingParams`](../../docs/core_catalog/bindings/video.lm2#L721)

  ------------------------------------------------------------------------------

  **Result:** none

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdCroppingParams`](../../docs/core_catalog/bindings/video.lm2#L721):**

  ```lm2
  video\h264bsd\h264bsdCroppingParams(input_pStorage input_croppingFlag input_left input_width input_top input_height)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: hh264bsdCroppingParams

  Functional description:
  Get cropping parameters of the active SPS

  Inputs:
  pStorage    pointer to storage structure

  Outputs:
  croppingFlag    flag indicating if cropping params present is
  stored here
  leftOffset      cropping left offset in pixels is stored here
  width           width of the image after cropping is stored here
  topOffset       cropping top offset in pixels is stored here
  height          height of the image after cropping is stored here

  </details>

  **C implementation:** [h264bsd_decoder.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-970)

  Source: [h264bsd_decoder.c:947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-947) · [h264bsd_decoder.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-78) · [LMX adapter: video.lm2:705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-705)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_439d7a02394763d4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_decoder.h:78 (h264bsd: h264bsdCroppingParams)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-78) · [LMX adapter: video.lm2:705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-705)

- [`video\h264bsdDecode`](../../docs/core_catalog/bindings/video.lm2#L744)

  ------------------------------------------------------------------------------

  **Result:** H264BSD_RDY             decoding finished, nothing special
  H264BSD_PIC_RDY         decoding of a picture finished
  H264BSD_HDRS_RDY        param sets activated, information like
  picture dimensions etc can be read
  H264BSD_ERROR           error in decoding
  H264BSD_PARAM_SET_ERROR serius error in decoding, failed to
  activate param sets

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdDecode`](../../docs/core_catalog/bindings/video.lm2#L744):**

  ```lm2
  video\h264bsd\h264bsdDecode(input_pStorage input_byteStrm input_len input_picId input_readBytes)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdDecode

  Functional description:
  Decode a NAL unit. This function calls other modules to perform
  tasks like
  extract and decode NAL unit from the byte stream
  decode parameter sets
  decode slice header and slice data
  conceal errors in the picture
  perform deblocking filtering

  This function contains top level control logic of the decoder.

  Inputs:
  pStorage        pointer to storage data structure
  byteStrm        pointer to stream buffer given by application
  len             length of the buffer in bytes
  picId           identifier for a picture, assigned by the
  application

  Outputs:
  readBytes       number of bytes read from the stream is stored
  here

  </details>

  **C implementation:** [h264bsd_decoder.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-152)

  Source: [h264bsd_decoder.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-115) · [h264bsd_decoder.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-65) · [LMX adapter: video.lm2:726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-726)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_c1b625c2f0adf553).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_decoder.h:65 (h264bsd: h264bsdDecode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-65) · [LMX adapter: video.lm2:726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-726)

- [`video\h264bsdDecodeExpGolombMapped`](../../docs/core_catalog/bindings/video.lm2#L1125)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK       success
  HANTRO_NOK      failure, no valid code word found

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdDecodeExpGolombMapped`](../../docs/core_catalog/bindings/video.lm2#L1125):**

  ```lm2
  video\h264bsd\h264bsdDecodeExpGolombMapped(input_pStrmData input_value input_isIntra)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  5.3  Function: h264bsdDecodeExpGolombMapped

  Functional description:
  Decode mapped Exp-Golomb code. Code num is determined by
  h264bsdDecodeExpGolombUnsigned and then mapped to codedBlockPattern
  either for intra or inter macroblock. The mapping is implemented by
  look-up tables defined in the beginning of the file.

  Inputs:
  pStrmData       pointer to stream data structure
  isIntra         flag to indicate if intra or inter mapping is to
  be used

  Outputs:
  value           decoded code word is stored here

  </details>

  **C implementation:** [h264bsd_vlc.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.c&lang=en#line-302)

  Source: [h264bsd_vlc.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.c&lang=en#line-278) · [h264bsd_vlc.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.h&lang=en#line-57) · [LMX adapter: video.lm2:1113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1113)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_178837f759e78f26).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeExpGolombSigned`](../../docs/core_catalog/bindings/video.lm2#L816)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK       success
  HANTRO_NOK      failure, no valid code word found

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdDecodeExpGolombSigned`](../../docs/core_catalog/bindings/video.lm2#L816):**

  ```lm2
  video\h264bsd\h264bsdDecodeExpGolombSigned(input_pStrmData input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  5.2  Function: h264bsdDecodeExpGolombSigned

  Functional description:
  Decode signed Exp-Golomb code. Code num is determined by
  h264bsdDecodeExpGolombUnsigned and then mapped to signed
  representation as

  symbol = (-1)^(codeNum+1) * (codeNum+1)/2

  Signed symbols shall be in the range [-2^31, 2^31 - 1]. Symbol
  -2^31 is obtained when codeNum is 2^32, which cannot be expressed
  by unsigned 32-bit value. This is signaled as a special case from
  the h264bsdDecodeExpGolombUnsigned by setting codeNum to
  BIG_CODE_NUM and returning HANTRO_NOK status.

  Inputs:
  pStrmData       pointer to stream data structure

  Outputs:
  value           decoded code word is stored here

  </details>

  **C implementation:** [h264bsd_vlc.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.c&lang=en#line-232)

  Source: [h264bsd_vlc.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.c&lang=en#line-203) · [h264bsd_vlc.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.h&lang=en#line-55) · [LMX adapter: video.lm2:806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-806)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_a0d615548b14b32e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeExpGolombTruncated`](../../docs/core_catalog/bindings/video.lm2#L1109)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK       success
  HANTRO_NOK      failure, no valid code word found

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdDecodeExpGolombTruncated`](../../docs/core_catalog/bindings/video.lm2#L1109):**

  ```lm2
  video\h264bsd\h264bsdDecodeExpGolombTruncated(input_pStrmData input_value input_greaterThanOne)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  5.4  Function: h264bsdDecodeExpGolombTruncated

  Functional description:
  Decode truncated Exp-Golomb code. greaterThanOne flag indicates
  the range of the symbol to be decoded as follows:
  FALSE   ->  [0,1]
  TRUE    ->  [0,2^32-1]

  If flag is false the decoding is performed by reading one bit
  from the stream with h264bsdGetBits and mapping this to decoded
  symbol as
  symbol = bit ? 0 : 1

  Otherwise, i.e. when flag is TRUE, code num is determined by
  h264bsdDecodeExpGolombUnsigned and this is used as the decoded
  symbol.

  Inputs:
  pStrmData       pointer to stream data structure
  greaterThanOne  flag to indicate if range is wider than [0,1]

  Outputs:
  value           decoded code word is stored here

  </details>

  **C implementation:** [h264bsd_vlc.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.c&lang=en#line-365)

  Source: [h264bsd_vlc.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.c&lang=en#line-333) · [h264bsd_vlc.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.h&lang=en#line-60) · [LMX adapter: video.lm2:1096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1096)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_79617c18407b9545).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeExpGolombUnsigned`](../../docs/core_catalog/bindings/video.lm2#L1091)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK       success
  HANTRO_NOK      failure, no valid code word found, note exception
  with BIG_CODE_NUM

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdDecodeExpGolombUnsigned`](../../docs/core_catalog/bindings/video.lm2#L1091):**

  ```lm2
  video\h264bsd\h264bsdDecodeExpGolombUnsigned(input_pStrmData input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  5.1  Function: h264bsdDecodeExpGolombUnsigned

  Functional description:
  Decode unsigned Exp-Golomb code. This is the same as codeNum used
  in other Exp-Golomb code mappings. Code num (i.e. the decoded
  symbol) is determined as

  codeNum = 2^leadingZeros - 1 + GetBits(leadingZeros)

  Normal decoded symbols are in the range [0, 2^32 - 2]. Symbol
  2^32-1 is indicated by BIG_CODE_NUM with return value HANTRO_OK
  while symbol 2^32  is indicated by BIG_CODE_NUM with return value
  HANTRO_NOK.  These two symbols are special cases with code length
  of 65, i.e.  32 '0' bits, a '1' bit, and either 0 or 1 represented
  by 32 bits.

  Symbol 2^32 is out of unsigned 32-bit range but is needed for
  DecodeExpGolombSigned to express value -2^31.

  Inputs:
  pStrmData       pointer to stream data structure

  Outputs:
  codeNum         decoded code word is stored here

  </details>

  **C implementation:** [h264bsd_vlc.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.c&lang=en#line-105)

  Source: [h264bsd_vlc.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.c&lang=en#line-71) · [h264bsd_vlc.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.h&lang=en#line-53) · [LMX adapter: video.lm2:1081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1081)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_a886825cfffaf152).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

  <a id="scenario-more_systems_h264_golomb"></a>
  **Read three numbers from an H.264 bitstream**

  An exponential Golomb code represents small integers with short bit sequences. Pack the codes 1, 010 and 011 into the byte 0xA6.

  ```lm3
  include: "../bindings/video.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/media_h264bsd.lm2"

  MoreSystemsH264Golomb:
      return: int
      run:
          []uchar: bytes := [0xa6]
          video\h264bsd\strmData_t: stream
          stream\pStrmBuffStart := @bytes[0]
          stream\pStrmCurrPos := @bytes[0]
          stream\bitPosInWord := 0
          stream\strmBuffSize := 1
          stream\strmBuffReadBits := 0
          uint: value := 99
          uint: expected := 0
          while: expected < 3
              Standard\assert(video\h264bsd\h264bsdDecodeExpGolombUnsigned(@stream @value) = H264bsdNative\HANTRO_OK())
              Standard\assert(value = expected)
              expected += 1
          Standard\assert(stream\strmBuffReadBits = 7)
          Standard\assert(video\h264bsd\h264bsdGetBits(@stream 1) = 0)
          Standard\assert(stream\strmBuffReadBits = 8)
          Standard\puts("Exp-Golomb values = 0, 1, 2; bits = 7")
          return: 0
  ```

  The decoder reads 0, 1 and 2 in order, consuming seven bits. The final zero bit remains unread.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_h264_golomb.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_h264_golomb.lm3&lang=en&ref=main#line-1)

- [`video\h264bsdDecodeMacroblock`](../../docs/core_catalog/bindings/video.lm2#L454)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK     success
  HANTRO_NOK    error in macroblock decoding

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdDecodeMacroblock`](../../docs/core_catalog/bindings/video.lm2#L454):**

  ```lm2
  video\h264bsd\h264bsdDecodeMacroblock(input_pMb input_pMbLayer input_currImage input_dpb input_qpY input_mbNum input_constrainedIntraPredFlag input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdDecodeMacroblock

  Functional description:
  Decode one macroblock and write into output image.

  Inputs:
  pMb           pointer to macroblock specific information
  mbLayer       pointer to current macroblock data from stream
  currImage     pointer to output image
  dpb           pointer to decoded picture buffer
  qpY           pointer to slice QP
  mbNum         current macroblock number
  constrainedIntraPred  flag specifying if neighbouring inter
  macroblocks are used in intra prediction

  Outputs:
  pMb           structure is updated with current macroblock
  currImage     decoded macroblock is written into output image

  </details>

  **C implementation:** [h264bsd_macroblock_layer.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=en#line-965)

  Source: [h264bsd_macroblock_layer.c:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=en#line-938) · [h264bsd_macroblock_layer.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.h&lang=en#line-200) · [LMX adapter: video.lm2:430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-430)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_f127c7289ff61b3f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeMacroblockLayer`](../../docs/core_catalog/bindings/video.lm2#L858)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK         success
  HANTRO_NOK        end of stream or error in stream

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdDecodeMacroblockLayer`](../../docs/core_catalog/bindings/video.lm2#L858):**

  ```lm2
  video\h264bsd\h264bsdDecodeMacroblockLayer(input_pStrmData input_pMbLayer input_pMb input_sliceType input_numRefIdxActive)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function name: h264bsdDecodeMacroblockLayer

  Functional description:
  Parse macroblock specific information from bit stream.

  Inputs:
  pStrmData         pointer to stream data structure
  pMb               pointer to macroblock storage structure
  sliceType         type of the current slice
  numRefIdxActive   maximum reference index

  Outputs:
  pMbLayer          stores the macroblock data parsed from stream

  </details>

  **C implementation:** [h264bsd_macroblock_layer.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=en#line-134)

  Source: [h264bsd_macroblock_layer.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=en#line-112) · [h264bsd_macroblock_layer.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.h&lang=en#line-191) · [LMX adapter: video.lm2:841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-841)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_1d8d36d391e6dd1d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeNalUnit`](../../docs/core_catalog/bindings/video.lm2#L873)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK       success
  HANTRO_NOK      invalid NAL unit header information

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdDecodeNalUnit`](../../docs/core_catalog/bindings/video.lm2#L873):**

  ```lm2
  video\h264bsd\h264bsdDecodeNalUnit(input_pStrmData input_pNalUnit)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function name: h264bsdDecodeNalUnit

  Functional description:
  Decode NAL unit header information

  Inputs:
  pStrmData       pointer to stream data structure

  Outputs:
  pNalUnit        NAL unit header information is stored here

  </details>

  **C implementation:** [h264bsd_nal_unit.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_nal_unit.c&lang=en#line-69)

  Source: [h264bsd_nal_unit.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_nal_unit.c&lang=en#line-50) · [h264bsd_nal_unit.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_nal_unit.h&lang=en#line-74) · [LMX adapter: video.lm2:863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-863)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_6f60c16618fc31a5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodePicOrderCnt`](../../docs/core_catalog/bindings/video.lm2#L581)

  ------------------------------------------------------------------------------

  **Result:** picture order count

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdDecodePicOrderCnt`](../../docs/core_catalog/bindings/video.lm2#L581):**

  ```lm2
  video\h264bsd\h264bsdDecodePicOrderCnt(input_poc input_sps input_sliceHeader input_pNalUnit)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdDecodePicOrderCnt

  Functional description:
  Compute picture order count for a picture. Function implements
  computation of all POC types (0, 1 and 2), type is obtained from
  sps. See standard for description of the POC types and how POC is
  computed for each type.

  Function returns the minimum of top field and bottom field pic
  order counts.

  Inputs:
  poc         pointer to previous results
  sps         pointer to sequence parameter set
  slicHeader  pointer to current slice header, frame number and
  other params needed for POC computation
  pNalUnit    pointer to current NAL unit structrue, function needs
  to know if this is an IDR picture and also if this is
  a reference picture

  Outputs:
  poc         results stored here for computation of next POC

  </details>

  **C implementation:** [h264bsd_pic_order_cnt.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_pic_order_cnt.c&lang=en#line-80)

  Source: [h264bsd_pic_order_cnt.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_pic_order_cnt.c&lang=en#line-50) · [h264bsd_pic_order_cnt.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_pic_order_cnt.h&lang=en#line-65) · [LMX adapter: video.lm2:568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-568)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_f39c65f309ebcf44).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodePicParamSet`](../../docs/core_catalog/bindings/video.lm2#L907)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK       success
  HANTRO_NOK      failure, invalid information or end of stream
  MEMORY_ALLOCATION_ERROR for memory allocation failure

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdDecodePicParamSet`](../../docs/core_catalog/bindings/video.lm2#L907):**

  ```lm2
  video\h264bsd\h264bsdDecodePicParamSet(input_pStrmData input_pPicParamSet)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function name: h264bsdDecodePicParamSet

  Functional description:
  Decode picture parameter set information from the stream.

  Function allocates memory for
  - run lengths if slice group map type is 0
  - top-left and bottom-right arrays if map type is 2
  - for slice group ids if map type is 6

  Validity of some of the slice group mapping information depends
  on the image dimensions which are not known here. Therefore the
  validity has to be checked afterwards, currently in the parameter
  set activation phase.

  Inputs:
  pStrmData       pointer to stream data structure

  Outputs:
  pPicParamSet    decoded information is stored here

  </details>

  **C implementation:** [h264bsd_pic_param_set.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_pic_param_set.c&lang=en#line-90)

  Source: [h264bsd_pic_param_set.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_pic_param_set.c&lang=en#line-59) · [h264bsd_pic_param_set.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_pic_param_set.h&lang=en#line-74) · [LMX adapter: video.lm2:897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-897)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_be94eaeff1db64dd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeResidualBlockCavlc`](../../docs/core_catalog/bindings/video.lm2#L836)

  ------------------------------------------------------------------------------

  **Result:** numCoeffs             on bits [4,11] if successful
  coeffMap              on bits [16,31] if successful, this is bit map
  where each bit indicates if the corresponding
  coefficient was zero (0) or non-zero (1)
  HANTRO_NOK            end of stream or error in stream

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdDecodeResidualBlockCavlc`](../../docs/core_catalog/bindings/video.lm2#L836):**

  ```lm2
  video\h264bsd\h264bsdDecodeResidualBlockCavlc(input_pStrmData input_coeffLevel input_nc input_maxNumCoeff)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: DecodeResidualBlockCavlc

  Functional description:
  Function to decode one CAVLC coded block. This corresponds to
  syntax elements residual_block_cavlc() in the standard.

  Inputs:
  pStrmData             pointer to stream data structure
  nc                    nC value
  maxNumCoeff           maximum number of residual coefficients

  Outputs:
  coeffLevel            stores decoded coefficient levels

  </details>

  **C implementation:** [h264bsd_cavlc.c:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_cavlc.c&lang=en#line-749)

  Source: [h264bsd_cavlc.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_cavlc.c&lang=en#line-724) · [h264bsd_cavlc.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_cavlc.h&lang=en#line-52) · [LMX adapter: video.lm2:821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-821)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_020e9d6074e0b5d6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeSeiMessage`](../../docs/core_catalog/bindings/video.lm2#L1021)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdDecodeSeiMessage`](../../docs/core_catalog/bindings/video.lm2#L1021):**

  ```lm2
  video\h264bsd\h264bsdDecodeSeiMessage(input_pStrmData input_pSeqParamSet input_pSeiMessage input_numSliceGroups)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdDecodeSeiMessage

  Functional description:
  <++>
  Inputs:
  <++>
  Outputs:
  <++>

  ------------------------------------------------------------------------------

  </details>

  **C implementation:** [h264bsd_sei.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_sei.c&lang=en#line-179)

  Source: [h264bsd_sei.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_sei.c&lang=en#line-166) · [h264bsd_sei.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_sei.h&lang=en#line-246) · [LMX adapter: video.lm2:1008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1008)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_797ef26fa893361f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeSeqParamSet`](../../docs/core_catalog/bindings/video.lm2#L922)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK       success
  HANTRO_NOK      failure, invalid information or end of stream
  MEMORY_ALLOCATION_ERROR for memory allocation failure

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdDecodeSeqParamSet`](../../docs/core_catalog/bindings/video.lm2#L922):**

  ```lm2
  video\h264bsd\h264bsdDecodeSeqParamSet(input_pStrmData input_pSeqParamSet)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function name: h264bsdDecodeSeqParamSet

  Functional description:
  Decode sequence parameter set information from the stream.

  Function allocates memory for offsetForRefFrame array if
  picture order count type is 1 and numRefFramesInPicOrderCntCycle
  is greater than zero.

  Inputs:
  pStrmData       pointer to stream data structure

  Outputs:
  pSeqParamSet    decoded information is stored here

  </details>

  **C implementation:** [h264bsd_seq_param_set.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_seq_param_set.c&lang=en#line-84)

  Source: [h264bsd_seq_param_set.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_seq_param_set.c&lang=en#line-60) · [h264bsd_seq_param_set.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_seq_param_set.h&lang=en#line-81) · [LMX adapter: video.lm2:912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-912)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_e90b532a937a7790).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeSliceData`](../../docs/core_catalog/bindings/video.lm2#L1062)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK       success
  HANTRO_NOK      invalid stream data

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdDecodeSliceData`](../../docs/core_catalog/bindings/video.lm2#L1062):**

  ```lm2
  video\h264bsd\h264bsdDecodeSliceData(input_pStrmData input_pStorage input_currImage input_pSliceHeader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  5.1  Function name: h264bsdDecodeSliceData

  Functional description:
  Decode one slice. Function decodes stream data, i.e. macroblocks
  and possible skip_run fields. h264bsdDecodeMacroblock function is
  called to handle all other macroblock related processing.
  Macroblock to slice group mapping is considered when next
  macroblock to process is determined (h264bsdNextMbAddress function)
  map

  Inputs:
  pStrmData       pointer to stream data structure
  pStorage        pointer to storage structure
  currImage       pointer to current processed picture, needed for
  intra prediction of the macroblocks
  pSliceHeader    pointer to slice header of the current slice

  Outputs:
  currImage       processed macroblocks are written to current image
  pStorage        mbStorage structure of each processed macroblock
  is updated here

  </details>

  **C implementation:** [h264bsd_slice_data.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_data.c&lang=en#line-86)

  Source: [h264bsd_slice_data.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_data.c&lang=en#line-56) · [h264bsd_slice_data.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_data.h&lang=en#line-54) · [LMX adapter: video.lm2:1047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1047)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_9ba2b212d6e708d9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeSliceGroupMap`](../../docs/core_catalog/bindings/video.lm2#L1240)

  ------------------------------------------------------------------------------

  **Result:** none

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdDecodeSliceGroupMap`](../../docs/core_catalog/bindings/video.lm2#L1240):**

  ```lm2
  video\h264bsd\h264bsdDecodeSliceGroupMap(input_map input_pps input_sliceGroupChangeCycle input_picWidth input_picHeight)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdDecodeSliceGroupMap

  Functional description:
  Function to decode macroblock to slice group map. Construction
  of different slice group map types is handled by separate
  functions defined above. See standard for details how slice group
  maps are computed.

  Inputs:
  pps                     active picture parameter set
  sliceGroupChangeCycle   slice_group_change_cycle
  picWidth                picture width in macroblocks
  picHeight               picture height in macroblocks

  Outputs:
  map                     slice group map is stored here

  </details>

  **C implementation:** [h264bsd_slice_group_map.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_group_map.c&lang=en#line-504)

  Source: [h264bsd_slice_group_map.c:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_group_map.c&lang=en#line-480) · [h264bsd_slice_group_map.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_group_map.h&lang=en#line-53) · [LMX adapter: video.lm2:1226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1226)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_b543ee9a4291dc61).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeSliceHeader`](../../docs/core_catalog/bindings/video.lm2#L1042)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK       success
  HANTRO_NOK      invalid stream data or end of stream

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdDecodeSliceHeader`](../../docs/core_catalog/bindings/video.lm2#L1042):**

  ```lm2
  video\h264bsd\h264bsdDecodeSliceHeader(input_pStrmData input_pSliceHeader input_pSeqParamSet input_pPicParamSet input_pNalUnit)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function name: h264bsdDecodeSliceHeader

  Functional description:
  Decode slice header data from the stream.

  Inputs:
  pStrmData       pointer to stream data structure
  pSeqParamSet    pointer to active sequence parameter set
  pPicParamSet    pointer to active picture parameter set
  pNalUnit        pointer to current NAL unit structure

  Outputs:
  pSliceHeader    decoded data is stored here

  </details>

  **C implementation:** [h264bsd_slice_header.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-96)

  Source: [h264bsd_slice_header.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-74) · [h264bsd_slice_header.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.h&lang=en#line-135) · [LMX adapter: video.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1026)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_c50b0b5fcf92f1b4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeVuiParameters`](../../docs/core_catalog/bindings/video.lm2#L1141)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK       success
  HANTRO_NOK      invalid stream data or end of stream

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdDecodeVuiParameters`](../../docs/core_catalog/bindings/video.lm2#L1141):**

  ```lm2
  video\h264bsd\h264bsdDecodeVuiParameters(input_pStrmData input_pVuiParameters)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdDecodeVuiParameters

  Functional description:
  Decode VUI parameters from the stream. See standard for details.

  Inputs:
  pStrmData       pointer to stream data structure

  Outputs:
  pVuiParameters  decoded information is stored here

  </details>

  **C implementation:** [h264bsd_vui.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vui.c&lang=en#line-82)

  Source: [h264bsd_vui.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vui.c&lang=en#line-63) · [h264bsd_vui.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vui.h&lang=en#line-127) · [LMX adapter: video.lm2:1130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1130)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_1617ef3ec9108f8f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDpbOutputPicture`](../../docs/core_catalog/bindings/video.lm2#L1702)

  ------------------------------------------------------------------------------

  **Result:** pointer to output picture structure, NULL if no pictures to
  display

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdDpbOutputPicture`](../../docs/core_catalog/bindings/video.lm2#L1702):**

  ```lm2
  video\h264bsd\h264bsdDpbOutputPicture(input_dpb)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdDpbOutputPicture

  Functional description:
  Function to get next display order picture from the output buffer.

  </details>

  **C implementation:** [h264bsd_dpb.c:1473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-1473)

  Source: [h264bsd_dpb.c:1460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-1460) · [h264bsd_dpb.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-143) · [LMX adapter: video.lm2:1694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1694)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_56edf3d82b3b6999).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_dpb.h:143 (h264bsd: h264bsdDpbOutputPicture)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-143) · [LMX adapter: video.lm2:1694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1694)

- [`video\h264bsdFilterPicture`](../../docs/core_catalog/bindings/video.lm2#L315)

  **Call shape [`h264bsdFilterPicture`](../../docs/core_catalog/bindings/video.lm2#L315):**

  ```lm2
  video\h264bsd\h264bsdFilterPicture(input_image input_mb)
  ```

  **C implementation — source variants:** [h264bsd_deblocking.c:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_deblocking.c&lang=en#line-575) · [h264bsd_deblocking.c:1775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_deblocking.c&lang=en#line-1775)

  Source: [h264bsd_deblocking.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_deblocking.h&lang=en#line-52) · [LMX adapter: video.lm2:309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-309)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_dc57902dcaabb57f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdFlushBuffer`](../../docs/core_catalog/bindings/video.lm2#L1844)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdFlushBuffer`](../../docs/core_catalog/bindings/video.lm2#L1844):**

  ```lm2
  video\h264bsd\h264bsdFlushBuffer(input_pStorage)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdFlushBuffer

  Functional description:
  Flush the decoded picture buffer, see dpb.c for details

  Inputs:
  pStorage    pointer to storage data structure

  ------------------------------------------------------------------------------

  </details>

  **C implementation:** [h264bsd_decoder.c:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-834)

  Source: [h264bsd_decoder.c:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-822) · [h264bsd_decoder.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-84) · [LMX adapter: video.lm2:1839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1839)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_3f1b68bc2b3b62eb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_decoder.h:84 (h264bsd: h264bsdFlushBuffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-84) · [LMX adapter: video.lm2:1839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1839)

- [`video\h264bsdFree`](../../docs/core_catalog/bindings/video.lm2#L1851)

  ------------------------------------------------------------------------------

  **Result:** none

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdFree`](../../docs/core_catalog/bindings/video.lm2#L1851):**

  ```lm2
  video\h264bsd\h264bsdFree(input_pStorage)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function name: h264bsdFree

  Functional description:
  Free storage for a decoder

  Inputs:
  pStorage            pointer to storage structure

  Outputs:
  none

  </details>

  **C implementation:** [h264bsd_decoder.c:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-1133)

  Source: [h264bsd_decoder.c:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-1115) · [h264bsd_decoder.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-89) · [LMX adapter: video.lm2:1839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1839)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_c7c21b60f0282daa).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_decoder.h:89 (h264bsd: h264bsdFree)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-89) · [LMX adapter: video.lm2:1839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1839)

- [`video\h264bsdInit`](../../docs/core_catalog/bindings/video.lm2#L770)

  ------------------------------------------------------------------------------

  **Result:** none

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdInit`](../../docs/core_catalog/bindings/video.lm2#L770):**

  ```lm2
  video\h264bsd\h264bsdInit(input_pStorage input_noOutputReordering)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function name: h264bsdInit

  Functional description:
  Initialize the decoder.

  Inputs:
  noOutputReordering  flag to indicate the decoder that it does not
  have to perform reordering of display images.

  Outputs:
  pStorage            pointer to initialized storage structure

  </details>

  **C implementation:** [h264bsd_decoder.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-90)

  Source: [h264bsd_decoder.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-71) · [h264bsd_decoder.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-64) · [LMX adapter: video.lm2:761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-761)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_e999410b22010c2b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_decoder.h:64 (h264bsd: h264bsdInit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-64) · [LMX adapter: video.lm2:761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-761)

- [`video\h264bsdIsEndOfPicture`](../../docs/core_catalog/bindings/video.lm2#L1785)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_TRUE        end of picture
  HANTRO_FALSE       noup

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdIsEndOfPicture`](../../docs/core_catalog/bindings/video.lm2#L1785):**

  ```lm2
  video\h264bsd\h264bsdIsEndOfPicture(input_pStorage)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdIsEndOfPicture

  Functional description:
  Determine if the decoder is in the end of a picture. This
  information is needed to determine when deblocking filtering
  and reference picture marking processes should be performed.

  If the decoder is processing primary slices the return value
  is determined by checking the value of numDecodedMbs in the
  storage. On the other hand, if the decoder is processing
  redundant slices the numDecodedMbs may not contain valid
  informationa and each macroblock has to be checked separately.

  Inputs:
  pStorage    pointer to storage structure

  Outputs:
  none

  </details>

  **C implementation:** [h264bsd_storage.c:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-528)

  Source: [h264bsd_storage.c:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-501) · [h264bsd_storage.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.h&lang=en#line-161) · [LMX adapter: video.lm2:1769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1769)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_244dbf9ddb9f073f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdIsStartOfPicture`](../../docs/core_catalog/bindings/video.lm2#L1793)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_TRUE        new picture is starting
  HANTRO_FALSE       not starting

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdIsStartOfPicture`](../../docs/core_catalog/bindings/video.lm2#L1793):**

  ```lm2
  video\h264bsd\h264bsdIsStartOfPicture(input_pStorage)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdIsStartOfPicture

  Functional description:
  Determine if the decoder is in the start of a picture. This
  information is needed to decide if h264bsdActivateParamSets and
  h264bsdCheckGapsInFrameNum functions should be called. Function
  considers that new picture is starting if no slice headers
  have been successfully decoded for the current access unit.

  Inputs:
  pStorage    pointer to storage structure

  Outputs:
  none

  </details>

  **C implementation:** [h264bsd_storage.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-486)

  Source: [h264bsd_storage.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-463) · [h264bsd_storage.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.h&lang=en#line-160) · [LMX adapter: video.lm2:1769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1769)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_4f267c23a1fa8cd7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdMatrixCoefficients`](../../docs/core_catalog/bindings/video.lm2#L1799)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdMatrixCoefficients`](../../docs/core_catalog/bindings/video.lm2#L1799):**

  ```lm2
  video\h264bsd\h264bsdMatrixCoefficients(input_pStorage)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdMatrixCoefficients

  Functional description:
  Get value of matrix_coefficients received in the VUI data

  Inputs:
  pStorage    pointer to storage structure

  Outputs:
  value of matrix_coefficients if received
  2   otherwise (this is the default value)

  ------------------------------------------------------------------------------

  </details>

  **C implementation:** [h264bsd_decoder.c:928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-928)

  Source: [h264bsd_decoder.c:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-912) · [h264bsd_decoder.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-77) · [LMX adapter: video.lm2:1769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1769)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_18db15f107ca08ac).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_decoder.h:77 (h264bsd: h264bsdMatrixCoefficients)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-77) · [LMX adapter: video.lm2:1769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1769)

- [`video\h264bsdNextOutputPicture`](../../docs/core_catalog/bindings/video.lm2#L700)

  ------------------------------------------------------------------------------

  **Result:** pointer to the picture data
  NULL if no pictures available for display

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdNextOutputPicture`](../../docs/core_catalog/bindings/video.lm2#L700):**

  ```lm2
  video\h264bsd\h264bsdNextOutputPicture(input_pStorage input_picId input_isIdrPic input_numErrMbs)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdNextOutputPicture

  Functional description:
  Get next output picture in display order.

  Inputs:
  pStorage    pointer to storage data structure

  Outputs:
  picId       identifier of the picture will be stored here
  isIdrPic    IDR flag of the picture will be stored here
  numErrMbs   number of concealed macroblocks in the picture
  will be stored here

  </details>

  **C implementation:** [h264bsd_decoder.c:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-599)

  Source: [h264bsd_decoder.c:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-577) · [h264bsd_decoder.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-69) · [LMX adapter: video.lm2:686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-686)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_c063a63c80af8cae).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_decoder.h:69 (h264bsd: h264bsdNextOutputPicture)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-69) · [LMX adapter: video.lm2:686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-686)

- [`video\h264bsdNextOutputPictureBGRA`](../../docs/core_catalog/bindings/video.lm2#L660)

  ------------------------------------------------------------------------------

  **Result:** pointer to the picture data
  NULL if no pictures available for display

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdNextOutputPictureBGRA`](../../docs/core_catalog/bindings/video.lm2#L660):**

  ```lm2
  video\h264bsd\h264bsdNextOutputPictureBGRA(input_pStorage input_picId input_isIdrPic input_numErrMbs)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdNextOutputPictureRGBA

  Functional description:
  Get next output picture in display order, converted to BGRA.
  BGRA is the color format most commonly used by Windows.

  Inputs:
  pStorage    pointer to storage data structure

  Outputs:
  picId       identifier of the picture will be stored here
  isIdrPic    IDR flag of the picture will be stored here
  numErrMbs   number of concealed macroblocks in the picture
  will be stored here

  </details>

  **C implementation:** [h264bsd_decoder.c:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-690)

  Source: [h264bsd_decoder.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-668) · [h264bsd_decoder.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-71) · [LMX adapter: video.lm2:646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-646)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_bf0a65bd2bc1c67e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_decoder.h:71 (h264bsd: h264bsdNextOutputPictureBGRA)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-71) · [LMX adapter: video.lm2:646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-646)

- [`video\h264bsdNextOutputPictureRGBA`](../../docs/core_catalog/bindings/video.lm2#L671)

  ------------------------------------------------------------------------------

  **Result:** pointer to the picture data
  NULL if no pictures available for display

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdNextOutputPictureRGBA`](../../docs/core_catalog/bindings/video.lm2#L671):**

  ```lm2
  video\h264bsd\h264bsdNextOutputPictureRGBA(input_pStorage input_picId input_isIdrPic input_numErrMbs)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdNextOutputPictureRGBA

  Functional description:
  Get next output picture in display order, converted to RGBA.
  RGBA is the color format most commonly used by OpenGL.

  Inputs:
  pStorage    pointer to storage data structure

  Outputs:
  picId       identifier of the picture will be stored here
  isIdrPic    IDR flag of the picture will be stored here
  numErrMbs   number of concealed macroblocks in the picture
  will be stored here

  </details>

  **C implementation:** [h264bsd_decoder.c:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-648)

  Source: [h264bsd_decoder.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-626) · [h264bsd_decoder.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-70) · [LMX adapter: video.lm2:646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-646)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_f7978bacba2f298c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_decoder.h:70 (h264bsd: h264bsdNextOutputPictureRGBA)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-70) · [LMX adapter: video.lm2:646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-646)

- [`video\h264bsdNextOutputPictureYCbCrA`](../../docs/core_catalog/bindings/video.lm2#L682)

  ------------------------------------------------------------------------------

  **Result:** pointer to the picture data
  NULL if no pictures available for display

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdNextOutputPictureYCbCrA`](../../docs/core_catalog/bindings/video.lm2#L682):**

  ```lm2
  video\h264bsd\h264bsdNextOutputPictureYCbCrA(input_pStorage input_picId input_isIdrPic input_numErrMbs)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdNextOutputPictureYCbCrA

  Functional description:
  Get next output picture in display order, converted to YCbCrA.
  YCbCrA is a 4:4:4 format that uses u32 pixels where the MSB is alpha.

  Inputs:
  pStorage    pointer to storage data structure

  Outputs:
  picId       identifier of the picture will be stored here
  isIdrPic    IDR flag of the picture will be stored here
  numErrMbs   number of concealed macroblocks in the picture
  will be stored here

  </details>

  **C implementation:** [h264bsd_decoder.c:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-732)

  Source: [h264bsd_decoder.c:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-710) · [h264bsd_decoder.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-72) · [LMX adapter: video.lm2:646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-646)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_15de9c4d105ffd52).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_decoder.h:72 (h264bsd: h264bsdNextOutputPictureYCbCrA)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-72) · [LMX adapter: video.lm2:646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-646)

- [`video\h264bsdPicHeight`](../../docs/core_catalog/bindings/video.lm2#L1807)

  ------------------------------------------------------------------------------

  **Result:** picture width
  0 if parameters sets not yet activated

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdPicHeight`](../../docs/core_catalog/bindings/video.lm2#L1807):**

  ```lm2
  video\h264bsd\h264bsdPicHeight(input_pStorage)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdPicHeight

  Functional description:
  Get height of the picture in macroblocks

  Inputs:
  pStorage    pointer to storage data structure

  Outputs:
  none

  </details>

  **C implementation:** [h264bsd_decoder.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-806)

  Source: [h264bsd_decoder.c:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-787) · [h264bsd_decoder.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-75) · [LMX adapter: video.lm2:1769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1769)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_286216f5492e4d39).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_decoder.h:75 (h264bsd: h264bsdPicHeight)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-75) · [LMX adapter: video.lm2:1769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1769)

- [`video\h264bsdPicWidth`](../../docs/core_catalog/bindings/video.lm2#L1815)

  ------------------------------------------------------------------------------

  **Result:** picture width
  0 if parameters sets not yet activated

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdPicWidth`](../../docs/core_catalog/bindings/video.lm2#L1815):**

  ```lm2
  video\h264bsd\h264bsdPicWidth(input_pStorage)
  ```

  <a id="worked-capi_6d5be7998ad2af01"></a>
  **LMX example · `h264bsdPicWidth`**

  Collect the inputs of `h264bsdPicWidth` in one method description.

  ```lm2
  ReadH264bsdPicWidth:
      @video\h264bsd\storage_t: pStorage
      return: video\h264bsd\u32
      run:
          return: video\h264bsd\h264bsdPicWidth(pStorage)
  ```

  Calling `run` yields a `u32` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdPicWidth

  Functional description:
  Get width of the picture in macroblocks

  Inputs:
  pStorage    pointer to storage data structure

  Outputs:
  none

  </details>

  **C implementation:** [h264bsd_decoder.c:771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-771)

  Source: [h264bsd_decoder.c:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-752) · [h264bsd_decoder.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-74) · [LMX adapter: video.lm2:1769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1769)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_6d5be7998ad2af01).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_decoder.h:74 (h264bsd: h264bsdPicWidth)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-74) · [LMX adapter: video.lm2:1769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1769)

- [`video\h264bsdProfile`](../../docs/core_catalog/bindings/video.lm2#L1821)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdProfile`](../../docs/core_catalog/bindings/video.lm2#L1821):**

  ```lm2
  video\h264bsd\h264bsdProfile(input_pStorage)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdProfile

  Functional description:
  Get profile information from active SPS

  Inputs:
  pStorage    pointer to storage structure

  Outputs:
  profile   current profile

  ------------------------------------------------------------------------------

  </details>

  **C implementation:** [h264bsd_decoder.c:1084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-1084)

  Source: [h264bsd_decoder.c:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-1070) · [h264bsd_decoder.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-86) · [LMX adapter: video.lm2:1769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1769)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_615725e872c3fa2a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_decoder.h:86 (h264bsd: h264bsdProfile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-86) · [LMX adapter: video.lm2:1769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1769)

- [`video\h264bsdSampleAspectRatio`](../../docs/core_catalog/bindings/video.lm2#L641)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdSampleAspectRatio`](../../docs/core_catalog/bindings/video.lm2#L641):**

  ```lm2
  video\h264bsd\h264bsdSampleAspectRatio(input_pStorage input_sarWidth input_sarHeight)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdSampleAspectRatio

  Functional description:
  Get aspect ratio received in the VUI data

  Inputs:
  pStorage    pointer to storage structure

  Outputs:
  sarWidth    sample aspect ratio height
  sarHeight   sample aspect ratio width

  ------------------------------------------------------------------------------

  </details>

  **C implementation:** [h264bsd_decoder.c:1019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-1019)

  Source: [h264bsd_decoder.c:1003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-1003) · [h264bsd_decoder.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-80) · [LMX adapter: video.lm2:632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-632)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_183b82f896aae20d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_decoder.h:80 (h264bsd: h264bsdSampleAspectRatio)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-80) · [LMX adapter: video.lm2:632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-632)

- [`video\h264bsdSetCurrImageMbPointers`](../../docs/core_catalog/bindings/video.lm2#L357)

  ------------------------------------------------------------------------------

  **Result:** none
  ------------------------------------------------------------------------------

  **Call shape [`h264bsdSetCurrImageMbPointers`](../../docs/core_catalog/bindings/video.lm2#L357):**

  ```lm2
  video\h264bsd\h264bsdSetCurrImageMbPointers(input_image input_mbNum)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  5.5  Function: h264bsdSetCurrImageMbPointers

  Functional description:
  Set luma and chroma pointers in image_t for current MB

  Inputs:
  image       Current image
  mbNum       number of current MB

  Outputs:
  none

  </details>

  **C implementation:** [h264bsd_util.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=en#line-265)

  Source: [h264bsd_util.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=en#line-248) · [h264bsd_util.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.h&lang=en#line-176) · [LMX adapter: video.lm2:349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-349)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_01bb584f85f220df).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdShutdown`](../../docs/core_catalog/bindings/video.lm2#L1872)

  ------------------------------------------------------------------------------

  **Result:** none

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdShutdown`](../../docs/core_catalog/bindings/video.lm2#L1872):**

  ```lm2
  video\h264bsd\h264bsdShutdown(input_pStorage)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdShutdown

  Functional description:
  Shutdown a decoder instance. Function frees all the memories
  allocated for the decoder instance.

  Inputs:
  pStorage    pointer to storage data structure

  </details>

  **C implementation:** [h264bsd_decoder.c:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-534)

  Source: [h264bsd_decoder.c:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-517) · [h264bsd_decoder.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-67) · [LMX adapter: video.lm2:1839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1839)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_f9ff8ff378b7025d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_decoder.h:67 (h264bsd: h264bsdShutdown)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-67) · [LMX adapter: video.lm2:1839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1839)

- [`video\h264bsdVideoRange`](../../docs/core_catalog/bindings/video.lm2#L1835)

  ------------------------------------------------------------------------------

  **Result:** 1   video_full_range_flag received and value is 1
  0   otherwise

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdVideoRange`](../../docs/core_catalog/bindings/video.lm2#L1835):**

  ```lm2
  video\h264bsd\h264bsdVideoRange(input_pStorage)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdVideoRange

  Functional description:
  Get value of video_full_range_flag received in the VUI data.

  Inputs:
  pStorage    pointer to storage structure

  </details>

  **C implementation:** [h264bsd_decoder.c:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-893)

  Source: [h264bsd_decoder.c:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-877) · [h264bsd_decoder.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-76) · [LMX adapter: video.lm2:1769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1769)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_2dfffe7cd461e528).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_decoder.h:76 (h264bsd: h264bsdVideoRange)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-76) · [LMX adapter: video.lm2:1769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1769)

- [`video\h264bsdWriteMacroblock`](../../docs/core_catalog/bindings/video.lm2#L328)

  ------------------------------------------------------------------------------

  **Result:** none

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdWriteMacroblock`](../../docs/core_catalog/bindings/video.lm2#L328):**

  ```lm2
  video\h264bsd\h264bsdWriteMacroblock(input_image input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdWriteMacroblock

  Functional description:
  Write one macroblock into the image. Both luma and chroma
  components will be written at the same time.

  Inputs:
  data    pointer to macroblock data to be written, 256 values for
  luma followed by 64 values for both chroma components

  Outputs:
  image   pointer to the image where the macroblock will be written

  </details>

  **C implementation:** [h264bsd_image.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_image.c&lang=en#line-81)

  Source: [h264bsd_image.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_image.c&lang=en#line-61) · [h264bsd_image.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_image.h&lang=en#line-61) · [LMX adapter: video.lm2:320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-320)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_d31a2e527fceba26).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdWriteOutputBlocks`](../../docs/core_catalog/bindings/video.lm2#L374)

  ------------------------------------------------------------------------------

  **Result:** none

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdWriteOutputBlocks`](../../docs/core_catalog/bindings/video.lm2#L374):**

  ```lm2
  video\h264bsd\h264bsdWriteOutputBlocks(input_image input_mbNum input_data input_residual)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdWriteOutputBlocks

  Functional description:
  Write one macroblock into the image. Prediction for the macroblock
  and the residual are given separately and will be combined while
  writing the data to the image

  Inputs:
  data        pointer to macroblock prediction data, 256 values for
  luma followed by 64 values for both chroma components
  mbNum       number of the macroblock
  residual    pointer to residual data, 16 16-element arrays for luma
  followed by 4 16-element arrays for both chroma
  components

  Outputs:
  image       pointer to the image where the data will be written

  </details>

  **C implementation:** [h264bsd_image.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_image.c&lang=en#line-172)

  Source: [h264bsd_image.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_image.c&lang=en#line-147) · [h264bsd_image.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_image.h&lang=en#line-64) · [LMX adapter: video.lm2:362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-362)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_15865c2a605ca3ba).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\nestegg_offset_seek`](../../docs/core_catalog/bindings/video.lm2#L2761)

  Seek to `offset.` Stream will seek directly to offset. Must be used to seek to the start of a cluster; the parser will not be able to understand other offsets.

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_offset_seek`](../../docs/core_catalog/bindings/video.lm2#L2761):**

  ```lm2
  video\nestegg\nestegg_offset_seek(input_context input_offset)
  ```

  **C implementation:** [nestegg.c:2869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-2869)

  Source: [nestegg.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-272) · [LMX adapter: video.lm2:2751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2751) · [nestegg.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-279) · [LMX adapter: video.lm2:2751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2751)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_b8c46b23489e6e1d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:279 (nestegg: nestegg_offset_seek)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-279) · [LMX adapter: video.lm2:2751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2751)

- [`video\nestegg_packet_has_keyframe`](../../docs/core_catalog/bindings/video.lm2#L3052)

  Query the keyframe status for a given packet.

  **Result:** #NESTEGG_PACKET_HAS_KEYFRAME_FALSE   Packet contains no keyframes.
  #NESTEGG_PACKET_HAS_KEYFRAME_TRUE    Packet contains keyframes.
  #NESTEGG_PACKET_HAS_KEYFRAME_UNKNOWN Unknown packet keyframe content.
  -1 Error.

  **Call shape [`nestegg_packet_has_keyframe`](../../docs/core_catalog/bindings/video.lm2#L3052):**

  ```lm2
  video\nestegg\nestegg_packet_has_keyframe(input_packet)
  ```

  **C implementation:** [nestegg.c:3775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3775)

  Source: [nestegg.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-425) · [LMX adapter: video.lm2:3033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3033) · [nestegg.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-431) · [LMX adapter: video.lm2:3033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3033)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_f1fc0486dabc6791).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:431 (nestegg: nestegg_packet_has_keyframe)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-431) · [LMX adapter: video.lm2:3033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3033)

- [`video\nestegg_read_total_frames_count`](../../docs/core_catalog/bindings/video.lm2#L2699)

  Read total frame count for a track without affecting current parser state.\ This MUST be called before any call to nestegg_read_packet!

  **Result:** 0         Success.
  -1        Error.

  **Call shape [`nestegg_read_total_frames_count`](../../docs/core_catalog/bindings/video.lm2#L2699):**

  ```lm2
  video\nestegg\nestegg_read_total_frames_count(input_context input_frames_out)
  ```

  **C implementation:** [nestegg.c:4235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-4235)

  Source: [nestegg.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-413) · [LMX adapter: video.lm2:2689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2689) · [nestegg.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-419) · [LMX adapter: video.lm2:2689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2689)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_2aefd2c70e0dc63b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:419 (nestegg: nestegg_read_total_frames_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-419) · [LMX adapter: video.lm2:2689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2689)

- [`video\nestegg_track_seek`](../../docs/core_catalog/bindings/video.lm2#L2901)

  Seek `track` to `tstamp.` Stream seek will terminate at the earliest key point in the stream at or before `tstamp.` Other tracks in the stream will output packets with unspecified but nearby timestamps.

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_track_seek`](../../docs/core_catalog/bindings/video.lm2#L2901):**

  ```lm2
  video\nestegg\nestegg_track_seek(input_context input_track input_tstamp)
  ```

  **C implementation:** [nestegg.c:2888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-2888)

  Source: [nestegg.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-281) · [LMX adapter: video.lm2:2889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2889) · [nestegg.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-289) · [LMX adapter: video.lm2:2889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2889)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_3e7869317e00aff3).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:289 (nestegg: nestegg_track_seek)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-289) · [LMX adapter: video.lm2:2889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2889)

- [`video\plm_audio_decode`](../../docs/core_catalog/bindings/video.lm2#L3788)

  Decode and return one "frame" of audio and advance the internal time by (PLM_AUDIO_SAMPLES_PER_FRAME/samplerate) seconds. The returned samples_t is valid until the next call of plm_audio_decode() or until the audio decoder is destroyed.

  **Call shape [`plm_audio_decode`](../../docs/core_catalog/bindings/video.lm2#L3788):**

  ```lm2
  video\pl_mpeg\plm_audio_decode(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:3954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3954) · [LMX adapter: video.lm2:3780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3780)

  Source: [pl_mpeg.h:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-803) · [LMX adapter: video.lm2:3780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3780) · [pl_mpeg.h:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-808) · [LMX adapter: video.lm2:3780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3780)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_95a5e52f740a3bf3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:808 (pl_mpeg: plm_audio_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-808) · [LMX adapter: video.lm2:3780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3780)

- [`video\plm_decode`](../../docs/core_catalog/bindings/video.lm2#L3439)

  Advance the internal timer by seconds and decode video/audio up to this time. This will call the video_decode_callback and audio_decode_callback any number of times. A frame-skip is not implemented, i.e. everything up to current time will be decoded.

  **Call shape [`plm_decode`](../../docs/core_catalog/bindings/video.lm2#L3439):**

  ```lm2
  video\pl_mpeg\plm_decode(input_self input_seconds)
  ```

  **Implementation in header:** [pl_mpeg.h:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1132) · [LMX adapter: video.lm2:3430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3430)

  Source: [pl_mpeg.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-417) · [LMX adapter: video.lm2:3430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3430) · [pl_mpeg.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-422) · [LMX adapter: video.lm2:3430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3430)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_aa7d79717a64849e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:422 (pl_mpeg: plm_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-422) · [LMX adapter: video.lm2:3430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3430)

- [`video\plm_decode_audio`](../../docs/core_catalog/bindings/video.lm2#L4045)

  Decode and return one audio frame. Returns NULL if no frame could be decoded (either because the source ended or data is corrupt). If you only want to decode audio, you should disable video via plm_set_video_enabled(). The returned plm_samples_t is valid until the next call to plm_decode_audio() or until plm_destroy() is called.

  **Call shape [`plm_decode_audio`](../../docs/core_catalog/bindings/video.lm2#L4045):**

  ```lm2
  video\pl_mpeg\plm_decode_audio(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1210) · [LMX adapter: video.lm2:4037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4037)

  Source: [pl_mpeg.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-434) · [LMX adapter: video.lm2:4037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4037) · [pl_mpeg.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-440) · [LMX adapter: video.lm2:4037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4037)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_1c6c3518f9407bc7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:440 (pl_mpeg: plm_decode_audio)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-440) · [LMX adapter: video.lm2:4037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4037)

- [`video\plm_decode_video`](../../docs/core_catalog/bindings/video.lm2#L4033)

  Decode and return one video frame. Returns NULL if no frame could be decoded (either because the source ended or data is corrupt). If you only want to decode video, you should disable audio via plm_set_audio_enabled(). The returned plm_frame_t is valid until the next call to plm_decode_video() or until plm_destroy() is called.

  **Call shape [`plm_decode_video`](../../docs/core_catalog/bindings/video.lm2#L4033):**

  ```lm2
  video\pl_mpeg\plm_decode_video(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1191) · [LMX adapter: video.lm2:4025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4025)

  Source: [pl_mpeg.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-425) · [LMX adapter: video.lm2:4025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4025) · [pl_mpeg.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-431) · [LMX adapter: video.lm2:4025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4025)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_f4c6954f369e424b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:431 (pl_mpeg: plm_decode_video)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-431) · [LMX adapter: video.lm2:4025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4025)

- [`video\plm_demux_decode`](../../docs/core_catalog/bindings/video.lm2#L3903)

  Decode and return the next packet. The returned packet_t is valid until the next call to plm_demux_decode() or until the demuxer is destroyed.

  **Call shape [`plm_demux_decode`](../../docs/core_catalog/bindings/video.lm2#L3903):**

  ```lm2
  video\pl_mpeg\plm_demux_decode(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:2175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2175) · [LMX adapter: video.lm2:3895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3895)

  Source: [pl_mpeg.h:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-664) · [LMX adapter: video.lm2:3895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3895) · [pl_mpeg.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-667) · [LMX adapter: video.lm2:3895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3895)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_220995e7c0276685).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:667 (pl_mpeg: plm_demux_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-667) · [LMX adapter: video.lm2:3895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3895)

- [`video\plm_demux_seek`](../../docs/core_catalog/bindings/video.lm2#L3325)

  Seek to a packet of the specified type with a PTS just before specified time. If force_intra is TRUE, only packets containing an intra frame will be considered - this only makes sense when the type is PLM_DEMUX_PACKET_VIDEO_1. Note that the specified time is considered 0-based, regardless of the first PTS in the data source.

  **Call shape [`plm_demux_seek`](../../docs/core_catalog/bindings/video.lm2#L3325):**

  ```lm2
  video\pl_mpeg\plm_demux_seek(input_self input_time input_type input_force_intra)
  ```

  **Implementation in header:** [pl_mpeg.h:2032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2032) · [LMX adapter: video.lm2:3308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3308)

  Source: [pl_mpeg.h:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-642) · [LMX adapter: video.lm2:3308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3308) · [pl_mpeg.h:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-648) · [LMX adapter: video.lm2:3308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3308)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_90e1f437cf511582).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:648 (pl_mpeg: plm_demux_seek)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-648) · [LMX adapter: video.lm2:3308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3308)

- [`video\plm_frame_to_abgr`](../../docs/core_catalog/bindings/video.lm2#L3376)

  **Call shape [`plm_frame_to_abgr`](../../docs/core_catalog/bindings/video.lm2#L3376):**

  ```lm2
  video\pl_mpeg\plm_frame_to_abgr(input_frame input_dest input_stride)
  ```

  **Implementation in header:** [pl_mpeg.h:3646 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3646) · [LMX adapter: video.lm2:3368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3368) · [macro body: pl_mpeg.h:3613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3613) · [LMX adapter: video.lm2:3368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3368)

  Source: [pl_mpeg.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-752) · [LMX adapter: video.lm2:3368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3368)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_b1002f651a6d421f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:752 (pl_mpeg: plm_frame_to_abgr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-752) · [LMX adapter: video.lm2:3368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3368)

- [`video\plm_frame_to_argb`](../../docs/core_catalog/bindings/video.lm2#L3383)

  **Call shape [`plm_frame_to_argb`](../../docs/core_catalog/bindings/video.lm2#L3383):**

  ```lm2
  video\pl_mpeg\plm_frame_to_argb(input_frame input_dest input_stride)
  ```

  **Implementation in header:** [pl_mpeg.h:3645 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3645) · [LMX adapter: video.lm2:3368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3368) · [macro body: pl_mpeg.h:3613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3613) · [LMX adapter: video.lm2:3368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3368)

  Source: [pl_mpeg.h:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-751) · [LMX adapter: video.lm2:3368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3368)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_2855ef61a6a164ea).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:751 (pl_mpeg: plm_frame_to_argb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-751) · [LMX adapter: video.lm2:3368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3368)

- [`video\plm_frame_to_bgr`](../../docs/core_catalog/bindings/video.lm2#L3390)

  **Call shape [`plm_frame_to_bgr`](../../docs/core_catalog/bindings/video.lm2#L3390):**

  ```lm2
  video\pl_mpeg\plm_frame_to_bgr(input_frame input_dest input_stride)
  ```

  **Implementation in header:** [pl_mpeg.h:3642 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3642) · [LMX adapter: video.lm2:3368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3368) · [macro body: pl_mpeg.h:3613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3613) · [LMX adapter: video.lm2:3368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3368)

  Source: [pl_mpeg.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-748) · [LMX adapter: video.lm2:3368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3368)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_69a55a427504b5d9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:748 (pl_mpeg: plm_frame_to_bgr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-748) · [LMX adapter: video.lm2:3368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3368)

- [`video\plm_frame_to_bgra`](../../docs/core_catalog/bindings/video.lm2#L3397)

  **Call shape [`plm_frame_to_bgra`](../../docs/core_catalog/bindings/video.lm2#L3397):**

  ```lm2
  video\pl_mpeg\plm_frame_to_bgra(input_frame input_dest input_stride)
  ```

  **Implementation in header:** [pl_mpeg.h:3644 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3644) · [LMX adapter: video.lm2:3368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3368) · [macro body: pl_mpeg.h:3613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3613) · [LMX adapter: video.lm2:3368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3368)

  Source: [pl_mpeg.h:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-750) · [LMX adapter: video.lm2:3368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3368)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_5008a17da6722f8b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:750 (pl_mpeg: plm_frame_to_bgra)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-750) · [LMX adapter: video.lm2:3368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3368)

- [`video\plm_frame_to_rgb`](../../docs/core_catalog/bindings/video.lm2#L3408)

  Convert the YCrCb data of a frame into interleaved R G B data. The stride specifies the width in bytes of the destination buffer. I.e. the number of bytes from one line to the next. The stride must be at least (frame->width * bytes_per_pixel). The buffer pointed to by *dest must have a size of at least (stride * frame->height). Note that the alpha component of the dest buffer is always left untouched.

  **Call shape [`plm_frame_to_rgb`](../../docs/core_catalog/bindings/video.lm2#L3408):**

  ```lm2
  video\pl_mpeg\plm_frame_to_rgb(input_frame input_dest input_stride)
  ```

  **Implementation in header:** [pl_mpeg.h:3641 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3641) · [LMX adapter: video.lm2:3368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3368) · [macro body: pl_mpeg.h:3613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3613) · [LMX adapter: video.lm2:3368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3368)

  Source: [pl_mpeg.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-740) · [LMX adapter: video.lm2:3368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3368) · [pl_mpeg.h:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-747) · [LMX adapter: video.lm2:3368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3368)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_28c98a79871b5fe4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:747 (pl_mpeg: plm_frame_to_rgb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-747) · [LMX adapter: video.lm2:3368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3368)

  <a id="scenario-more_systems_plmpeg_yuv_rgb"></a>
  **Convert luma and chroma planes into RGB**

  A YCbCr frame stores luma separately from colour differences. Create four neutral pixels with luma levels 16 and 235 and chroma components of 128.

  ```lm3
  include: "../bindings/video.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsPlmpegYuvRgb:
      return: int
      run:
          []uchar: luma := [16 235 16 235]
          []uchar: cb := [128]
          []uchar: cr := [128]
          [12]uchar: rgb
          video\pl_mpeg\plm_frame_t: frame
          Standard\memset(@frame 0 sizeof(frame))
          frame\width := 2
          frame\height := 2
          frame\y\width := 2
          frame\y\height := 2
          frame\y\data := @luma[0]
          frame\cb\width := 1
          frame\cb\height := 1
          frame\cb\data := @cb[0]
          frame\cr\width := 1
          frame\cr\height := 1
          frame\cr\data := @cr[0]
          video\pl_mpeg\plm_frame_to_rgb(@frame @rgb[0] 6)
          int: i := 0
          while: i < 4
              int: expected := 0
              if: i % 2 != 0
                  expected := 254
              int: channel := 0
              while: channel < 3
                  Standard\assert(rgb[3 * i + channel] = expected)
                  channel += 1
              i += 1
          Standard\puts("YCbCr -> RGB: black 0, white 254")
          return: 0
  ```

  Conversion produces black (0, 0, 0) and white (254, 254, 254). The value 254 reflects integer rounding in the conversion.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_plmpeg_yuv_rgb.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_plmpeg_yuv_rgb.lm3&lang=en&ref=main#line-1)

- [`video\plm_frame_to_rgba`](../../docs/core_catalog/bindings/video.lm2#L3415)

  **Call shape [`plm_frame_to_rgba`](../../docs/core_catalog/bindings/video.lm2#L3415):**

  ```lm2
  video\pl_mpeg\plm_frame_to_rgba(input_frame input_dest input_stride)
  ```

  **Implementation in header:** [pl_mpeg.h:3643 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3643) · [LMX adapter: video.lm2:3368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3368) · [macro body: pl_mpeg.h:3613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3613) · [LMX adapter: video.lm2:3368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3368)

  Source: [pl_mpeg.h:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-749) · [LMX adapter: video.lm2:3368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3368)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_1da46370362eaf4c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:749 (pl_mpeg: plm_frame_to_rgba)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-749) · [LMX adapter: video.lm2:3368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3368)

- [`video\plm_get_framerate`](../../docs/core_catalog/bindings/video.lm2#L3945)

  Get the framerate of the video stream in frames per second.

  **Call shape [`plm_get_framerate`](../../docs/core_catalog/bindings/video.lm2#L3945):**

  ```lm2
  video\pl_mpeg\plm_get_framerate(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1058) · [LMX adapter: video.lm2:3925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3925)

  Source: [pl_mpeg.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-341) · [LMX adapter: video.lm2:3925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3925) · [pl_mpeg.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-343) · [LMX adapter: video.lm2:3925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3925)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_e102b3d5fc5245b0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:343 (pl_mpeg: plm_get_framerate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-343) · [LMX adapter: video.lm2:3925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3925)

- [`video\plm_seek`](../../docs/core_catalog/bindings/video.lm2#L3457)

  Seek to the specified time, clamped between 0 -- duration. This can only be used when the underlying plm_buffer is seekable, i.e. for files, fixed memory buffers or _for_appending buffers. If seek_exact is TRUE this will seek to the exact time, otherwise it will seek to the last intra frame just before the desired time.

  **Call shape [`plm_seek`](../../docs/core_catalog/bindings/video.lm2#L3457):**

  ```lm2
  video\pl_mpeg\plm_seek(input_self input_time input_seek_exact)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Seek to the specified time, clamped between 0 -- duration. This can only be used when the underlying plm_buffer is seekable, i.e. for files, fixed memory buffers or _for_appending buffers. If seek_exact is TRUE this will seek to the exact time, otherwise it will seek to the last intra frame just before the desired time.

  Exact seeking can be slow, because all frames up to the seeked one have to be decoded on top of the previous intra frame. If seeking succeeds, this function will call the video_decode_callback exactly once with the target frame. If audio is enabled, it will also call the audio_decode_callback any number of times, until the audio_lead_time is satisfied.

  Returns TRUE if seeking succeeded or FALSE if no frame could be found.

  </details>

  **Implementation in header:** [pl_mpeg.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1330) · [LMX adapter: video.lm2:3444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3444)

  Source: [pl_mpeg.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-443) · [LMX adapter: video.lm2:3444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3444) · [pl_mpeg.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-456) · [LMX adapter: video.lm2:3444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3444)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_f2ba0036b618aae1).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:456 (pl_mpeg: plm_seek)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-456) · [LMX adapter: video.lm2:3444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3444)

- [`video\plm_seek_frame`](../../docs/core_catalog/bindings/video.lm2#L3472)

  Similar to plm_seek(), but will not call the video_decode_callback, audio_decode_callback or make any attempts to sync audio. Returns the found frame or NULL if no frame could be found.

  **Call shape [`plm_seek_frame`](../../docs/core_catalog/bindings/video.lm2#L3472):**

  ```lm2
  video\pl_mpeg\plm_seek_frame(input_self input_time input_seek_exact)
  ```

  **Implementation in header:** [pl_mpeg.h:1275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1275) · [LMX adapter: video.lm2:3461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3461)

  Source: [pl_mpeg.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-459) · [LMX adapter: video.lm2:3461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3461) · [pl_mpeg.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-463) · [LMX adapter: video.lm2:3461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3461)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_14d9f1531c40c96c).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:463 (pl_mpeg: plm_seek_frame)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-463) · [LMX adapter: video.lm2:3461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3461)

- [`video\plm_set_audio_decode_callback`](../../docs/core_catalog/bindings/video.lm2#L3525)

  Set the callback for decoded audio samples used with plm_decode(). If no callback is set, audio data will be ignored and not be decoded. The *user Parameter will be passed to your callback.

  **Call shape [`plm_set_audio_decode_callback`](../../docs/core_catalog/bindings/video.lm2#L3525):**

  ```lm2
  video\pl_mpeg\plm_set_audio_decode_callback(input_self input_fp input_user)
  ```

  **Implementation in header:** [pl_mpeg.h:1127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1127) · [LMX adapter: video.lm2:3515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3515)

  Source: [pl_mpeg.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-410) · [LMX adapter: video.lm2:3515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3515) · [pl_mpeg.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-414) · [LMX adapter: video.lm2:3515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3515)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_977bdad319c83b6b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:414 (pl_mpeg: plm_set_audio_decode_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-414) · [LMX adapter: video.lm2:3515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3515)

- [`video\plm_set_video_decode_callback`](../../docs/core_catalog/bindings/video.lm2#L3540)

  Set the callback for decoded video frames used with plm_decode(). If no callback is set, video data will be ignored and not be decoded. The *user Parameter will be passed to your callback.

  **Call shape [`plm_set_video_decode_callback`](../../docs/core_catalog/bindings/video.lm2#L3540):**

  ```lm2
  video\pl_mpeg\plm_set_video_decode_callback(input_self input_fp input_user)
  ```

  **Implementation in header:** [pl_mpeg.h:1122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1122) · [LMX adapter: video.lm2:3530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3530)

  Source: [pl_mpeg.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-403) · [LMX adapter: video.lm2:3530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3530) · [pl_mpeg.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-407) · [LMX adapter: video.lm2:3530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3530)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_f3f3fd7d4a3f17e4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:407 (pl_mpeg: plm_set_video_decode_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-407) · [LMX adapter: video.lm2:3530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3530)

- [`video\plm_video_decode`](../../docs/core_catalog/bindings/video.lm2#L4120)

  Decode and return one frame of video and advance the internal time by 1/framerate seconds. The returned frame_t is valid until the next call of plm_video_decode() or until the video decoder is destroyed.

  **Call shape [`plm_video_decode`](../../docs/core_catalog/bindings/video.lm2#L4120):**

  ```lm2
  video\pl_mpeg\plm_video_decode(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:2855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2855) · [LMX adapter: video.lm2:4113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4113)

  Source: [pl_mpeg.h:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-733) · [LMX adapter: video.lm2:4113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4113) · [pl_mpeg.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-737) · [LMX adapter: video.lm2:4113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4113)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_290974573333634c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:737 (pl_mpeg: plm_video_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-737) · [LMX adapter: video.lm2:4113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4113)

- [`video\plm_video_get_framerate`](../../docs/core_catalog/bindings/video.lm2#L4071)

  Get the framerate in frames per second.

  **Call shape [`plm_video_get_framerate`](../../docs/core_catalog/bindings/video.lm2#L4071):**

  ```lm2
  video\pl_mpeg\plm_video_get_framerate(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:2806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2806) · [LMX adapter: video.lm2:4065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4065)

  Source: [pl_mpeg.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-692) · [LMX adapter: video.lm2:4065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4065) · [pl_mpeg.h:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-694) · [LMX adapter: video.lm2:4065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4065)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_750e93cb9e6d0a73).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:694 (pl_mpeg: plm_video_get_framerate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-694) · [LMX adapter: video.lm2:4065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4065)

<a id="purpose-encoding"></a>
## Encoding

Set frame dimensions and format and prepare encoder storage before encoding. minih264 calculates persistent-state and scratch-storage sizes separately.

| Arguments | Meaning and use |
| --- | --- |
| `enc`, `scratch`, `run_param` | H.264 encoder state, work storage and current-frame encoding parameters. |
| `frame` | Input frame with YUV-plane pointers and row strides. |
| `coded_data`, `sizeof_coded_data` | Destinations for encoded-data address and byte size. |

- [`video\H264E_encode`](../../docs/core_catalog/bindings/video.lm2#L2408)

  Encode single video frame

  **Result:** -zero in case of success
  -error code (H264E_STATUS_*), if fails

  **Call shape [`H264E_encode`](../../docs/core_catalog/bindings/video.lm2#L2408):**

  ```lm2
  video\minih264\H264E_encode(input_enc input_scratch input_run_param input_frame input_coded_data input_sizeof_coded_data)
  ```

  <a id="worked-capi_dc0749b163baf200"></a>
  **LMX example · `H264E_encode`**

  Compare the result of `H264E_encode` with a reference value `expected` of the same type.

  ```lm2
  int: observed := video\minih264\H264E_encode(enc scratch run_param frame coded_data sizeof_coded_data)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>Details from the library documentation</summary>

  Output buffer is in the scratch RAM

  </details>

  **Implementation in header:** [minih264e.h:11464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=en#line-11464) · [LMX adapter: video.lm2:2391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2391)

  Source: [minih264e.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=en#line-282) · [LMX adapter: video.lm2:2391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2391) · [minih264e.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=en#line-291) · [LMX adapter: video.lm2:2391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2391)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minih264.md#method-capi_dc0749b163baf200).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: minih264e.h:291 (minih264: H264E_encode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=en#line-291) · [LMX adapter: video.lm2:2391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2391)

<a id="purpose-demux"></a>
## Streams and containers

| Arguments | Meaning and use |
| --- | --- |
| `self`, `context` | pl_mpeg stream state or nestegg container state. |
| `data`, `buffer`, `bytes`, `length` | Encoded-data buffer and byte count. |
| `packet`, `track` | Container packet and its track index. |
| `time`, `duration` | pl_mpeg times are in seconds; nestegg timestamps/durations are in nanoseconds. |
| `fp`, `fh`, `close_when_done`, `destroy_when_done` | Open file/buffer and flags assigning cleanup responsibility to the stream object. |
| `numBits`, `pStrmData` | H.264 bitstream and number of bits to read/skip. |

- [`video\h264bsdExtractNalUnit`](../../docs/core_catalog/bindings/video.lm2#L1572)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK       success
  HANTRO_NOK      error in byte stream

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdExtractNalUnit`](../../docs/core_catalog/bindings/video.lm2#L1572):**

  ```lm2
  video\h264bsd\h264bsdExtractNalUnit(input_pByteStream input_len input_pStrmData input_readBytes)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function name: ExtractNalUnit

  Functional description:
  Extracts one NAL unit from the byte stream buffer. Removes
  emulation prevention bytes if present. The original stream buffer
  is used directly and is therefore modified if emulation prevention
  bytes are present in the stream.

  Stream buffer is assumed to contain either exactly one NAL unit
  and nothing else, or one or more NAL units embedded in byte
  stream format described in the Annex B of the standard. Function
  detects which one is used based on the first bytes in the buffer.

  Inputs:
  pByteStream     pointer to byte stream buffer
  len             length of the stream buffer (in bytes)

  Outputs:
  pStrmData       stream information is stored here
  readBytes       number of bytes "consumed" from the stream buffer

  </details>

  **C implementation:** [h264bsd_byte_stream.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_byte_stream.c&lang=en#line-81)

  Source: [h264bsd_byte_stream.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_byte_stream.c&lang=en#line-52) · [h264bsd_byte_stream.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_byte_stream.h&lang=en#line-51) · [LMX adapter: video.lm2:1558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1558)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_425f413b59555bf9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdFlushBits`](../../docs/core_catalog/bindings/video.lm2#L1156)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK       success
  END_OF_STREAM   not enough bits left

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdFlushBits`](../../docs/core_catalog/bindings/video.lm2#L1156):**

  ```lm2
  video\h264bsd\h264bsdFlushBits(input_pStrmData input_numBits)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdFlushBits

  Functional description:
  Remove bits from the stream buffer

  Input:
  pStrmData       pointer to stream data structure
  numBits         number of bits to remove

  Output:
  none

  </details>

  **C implementation:** [h264bsd_stream.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.c&lang=en#line-189)

  Source: [h264bsd_stream.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.c&lang=en#line-169) · [h264bsd_stream.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.h&lang=en#line-63) · [LMX adapter: video.lm2:1146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1146)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_8868a3288054e45a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdGetBits`](../../docs/core_catalog/bindings/video.lm2#L1165)

  ------------------------------------------------------------------------------

  **Result:** bits read from stream
  END_OF_STREAM if not enough bits left

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdGetBits`](../../docs/core_catalog/bindings/video.lm2#L1165):**

  ```lm2
  video\h264bsd\h264bsdGetBits(input_pStrmData input_numBits)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdGetBits

  Functional description:
  Read and remove bits from the stream buffer.

  Input:
  pStrmData   pointer to stream data structure
  numBits     number of bits to read

  Output:
  none

  </details>

  **C implementation:** [h264bsd_stream.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.c&lang=en#line-73)

  Source: [h264bsd_stream.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.c&lang=en#line-53) · [h264bsd_stream.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.h&lang=en#line-59) · [LMX adapter: video.lm2:1146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1146)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_d9def4e63af4b46b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdIsByteAligned`](../../docs/core_catalog/bindings/video.lm2#L1885)

  ------------------------------------------------------------------------------

  **Result:** TRUE        stream is byte aligned
  FALSE       stream is not byte aligned

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdIsByteAligned`](../../docs/core_catalog/bindings/video.lm2#L1885):**

  ```lm2
  video\h264bsd\h264bsdIsByteAligned(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdIsByteAligned

  Functional description:
  Check if current stream position is byte aligned.

  Inputs:
  pStrmData   pointer to stream data structure

  Outputs:
  none

  </details>

  **C implementation:** [h264bsd_stream.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.c&lang=en#line-230)

  Source: [h264bsd_stream.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.c&lang=en#line-211) · [h264bsd_stream.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.h&lang=en#line-65) · [LMX adapter: video.lm2:1877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1877)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_9d64f73680fc2cfa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdPredictSamples`](../../docs/core_catalog/bindings/video.lm2#L1283)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdPredictSamples`](../../docs/core_catalog/bindings/video.lm2#L1283):**

  ```lm2
  video\h264bsd\h264bsdPredictSamples(input_data input_mv input_refPic input_xA input_yA input_partX input_partY input_partWidth input_partHeight)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdPredictSamples

  Functional description:
  This function reconstructs a prediction for a macroblock partition. The prediction is either copied or interpolated using the reference
  frame and the motion vector. Both luminance and chrominance parts are
  predicted.

  The prediction is stored in given macroblock array (data).

  Inputs:
  data          pointer to macroblock array (384 bytes) for output
  mv            pointer to motion vector used for prediction
  refPic        pointer to reference picture structure
  xA            x-coordinate for current macroblock
  yA            y-coordinate for current macroblock
  partX         x-offset for partition in macroblock
  partY         y-offset for partition in macroblock
  partWidth     width of partition
  partHeight    height of partition
  Outputs:
  data          macroblock array (16x16+8x8+8x8) where predicted
  partition is stored at correct position

  ------------------------------------------------------------------------------

  </details>

  **C implementation:** [h264bsd_reconstruct.c:1818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-1818)

  Source: [h264bsd_reconstruct.c:1793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-1793) · [h264bsd_reconstruct.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-52) · [LMX adapter: video.lm2:1262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1262)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_e25035e4e205a74f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_reconstruct.h:52 (h264bsd: h264bsdPredictSamples)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-52) · [LMX adapter: video.lm2:1262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1262)

- [`video\h264bsdShowBits32`](../../docs/core_catalog/bindings/video.lm2#L1896)

  ------------------------------------------------------------------------------

  **Result:** bits read from stream

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdShowBits32`](../../docs/core_catalog/bindings/video.lm2#L1896):**

  ```lm2
  video\h264bsd\h264bsdShowBits32(input_pStrmData)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdShowBits32

  Functional description:
  Read 32 bits from the stream buffer. Buffer is left as it is, i.e.
  no bits are removed. First bit read from the stream is the MSB of
  the return value. If there is not enough bits in the buffer ->
  bits beyong the end of the stream are set to '0' in the return
  value.

  Input:
  pStrmData   pointer to stream data structure

  Output:
  none

  </details>

  **C implementation:** [h264bsd_stream.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.c&lang=en#line-116)

  Source: [h264bsd_stream.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.c&lang=en#line-94) · [h264bsd_stream.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.h&lang=en#line-61) · [LMX adapter: video.lm2:1889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1889)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_8e743eec98933d86).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\jo_write_mpeg`](../../docs/core_catalog/bindings/video.lm2#L2317)

  To get a header file for this, either cut and paste the header, or create jo_mpeg.h, #define JO_MPEG_HEADER_FILE_ONLY, and then include jo_mpeg.c from it.

  **Call shape [`jo_write_mpeg`](../../docs/core_catalog/bindings/video.lm2#L2317):**

  ```lm2
  video\jo_mpeg\jo_write_mpeg(input_fp input_rgbx input_width input_height input_fps)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns false on failure

  </details>

  Source: [jo_mpeg.cpp:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjo_mpeg%2Fjo_mpeg.cpp&lang=en#line-39) · [jo_mpeg.cpp:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjo_mpeg%2Fjo_mpeg.cpp&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/media_jo_mpeg.md#method-capi_4b1df25f0240a045).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Author's source: jo_mpeg](https://www.jonolick.com/code.html)

  <a id="scenario-more_systems_mpeg_gray_clip"></a>
  **Encode a short grey MPEG-1 clip**

  Write four grey 16 × 16 RGBX frames at 25 frames per second, then give the temporary file to the low-level pl_mpeg video decoder.

  ```lm3
  include: "../bindings/video.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsMpegGrayClip:
      return: int
      run:
          [1024]uchar: pixels
          [768]uchar: rgb
          int: i := 0
          while: i < 256
              pixels[4 * i] := 128
              pixels[4 * i + 1] := 128
              pixels[4 * i + 2] := 128
              pixels[4 * i + 3] := 255
              i += 1
          @Standard\File: file := Standard\tmpfile()
          Standard\assert(file != 0)
          int: n := 0
          while: n < 4
              video\jo_mpeg\jo_write_mpeg(file @pixels[0] 16 16 25)
              n += 1
          Standard\assert(Standard\fflush(file) = 0)
          Standard\rewind(file)
          @video\pl_mpeg\plm_buffer_t: buffer := video\pl_mpeg\plm_buffer_create_with_file(file 0)
          Standard\assert(buffer != 0)
          @video\pl_mpeg\plm_video_t: decoder := video\pl_mpeg\plm_video_create_with_buffer(buffer 1)
          Standard\assert(decoder != 0)
          video\pl_mpeg\plm_video_set_no_delay(decoder 1)
          n := 0
          while: n < 4
              @video\pl_mpeg\plm_frame_t: frame := video\pl_mpeg\plm_video_decode(decoder)
              Standard\assert(frame != 0 && frame\width = 16 && frame\height = 16)
              Standard\assert(video\pl_mpeg\plm_video_get_framerate(decoder) = 25.0)
              video\pl_mpeg\plm_frame_to_rgb(frame @rgb[0] 48)
              i := 0
              while: i < 768
                  Standard\assert(rgb[i] >= 126 && rgb[i] <= 130)
                  i += 1
              n += 1
          Standard\assert(video\pl_mpeg\plm_video_decode(decoder) = 0)
          video\pl_mpeg\plm_video_destroy(decoder)
          Standard\assert(Standard\fclose(file) = 0)
          Standard\puts("MPEG-1: 4 grey 16x16 frames at 25 fps")
          return: 0
  ```

  The decoder returns four frames with the same dimensions and frame rate. All restored pixel channels are close to 128; a small tolerance allows for lossy compression.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mpeg_gray_clip.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mpeg_gray_clip.lm3&lang=en&ref=main#line-1)

- [`video\nestegg_free_packet`](../../docs/core_catalog/bindings/video.lm2#L3061)

  Destroy a nestegg_packet and free associated memory.

  **Call shape [`nestegg_free_packet`](../../docs/core_catalog/bindings/video.lm2#L3061):**

  ```lm2
  video\nestegg\nestegg_free_packet(input_packet)
  ```

  **C implementation:** [nestegg.c:3761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3761)

  Source: [nestegg.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-421) · [LMX adapter: video.lm2:3056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3056) · [nestegg.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-423) · [LMX adapter: video.lm2:3056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3056)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_143237ad0fb250a4).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:423 (nestegg: nestegg_free_packet)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-423) · [LMX adapter: video.lm2:3056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3056)

- [`video\nestegg_packet_additional_data`](../../docs/core_catalog/bindings/video.lm2#L2623)

  Get a pointer to additional data with identifier `id` of additional packet data. If `id` isn't present in the packet, returns -1.

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_packet_additional_data`](../../docs/core_catalog/bindings/video.lm2#L2623):**

  ```lm2
  video\nestegg\nestegg_packet_additional_data(input_packet input_id input_data input_length)
  ```

  **C implementation:** [nestegg.c:3854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3854)

  Source: [nestegg.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-472) · [LMX adapter: video.lm2:2607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2607) · [nestegg.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-482) · [LMX adapter: video.lm2:2607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2607)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_9def6d9d2205e8dc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:482 (nestegg: nestegg_packet_additional_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-482) · [LMX adapter: video.lm2:2607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2607)

- [`video\nestegg_packet_count`](../../docs/core_catalog/bindings/video.lm2#L2562)

  Query the number of data chunks contained in `packet.`

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_packet_count`](../../docs/core_catalog/bindings/video.lm2#L2562):**

  ```lm2
  video\nestegg\nestegg_packet_count(input_packet input_count)
  ```

  **C implementation:** [nestegg.c:3829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3829)

  Source: [nestegg.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-454) · [LMX adapter: video.lm2:2553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2553) · [nestegg.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-459) · [LMX adapter: video.lm2:2553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2553)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_4c74fcf8cb812ce7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:459 (nestegg: nestegg_packet_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-459) · [LMX adapter: video.lm2:2553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2553)

- [`video\nestegg_packet_data`](../../docs/core_catalog/bindings/video.lm2#L2641)

  Get a pointer to chunk number `item` of packet data.

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_packet_data`](../../docs/core_catalog/bindings/video.lm2#L2641):**

  ```lm2
  video\nestegg\nestegg_packet_data(input_packet input_item input_data input_length)
  ```

  **C implementation:** [nestegg.c:3836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3836)

  Source: [nestegg.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-461) · [LMX adapter: video.lm2:2627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2627) · [nestegg.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-469) · [LMX adapter: video.lm2:2627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2627)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_737b85f7fb38af76).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:469 (nestegg: nestegg_packet_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-469) · [LMX adapter: video.lm2:2627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2627)

- [`video\nestegg_packet_discard_padding`](../../docs/core_catalog/bindings/video.lm2#L2520)

  Returns discard_padding for given packet

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_packet_discard_padding`](../../docs/core_catalog/bindings/video.lm2#L2520):**

  ```lm2
  video\nestegg\nestegg_packet_discard_padding(input_packet input_discard_padding)
  ```

  **C implementation:** [nestegg.c:3804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3804)

  Source: [nestegg.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-485) · [LMX adapter: video.lm2:2511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2511) · [nestegg.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-490) · [LMX adapter: video.lm2:2511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2511)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_d49d119ea0ff5c8e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:490 (nestegg: nestegg_packet_discard_padding)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-490) · [LMX adapter: video.lm2:2511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2511)

- [`video\nestegg_packet_duration`](../../docs/core_catalog/bindings/video.lm2#L2589)

  Query the duration in nanoseconds of `packet.`

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_packet_duration`](../../docs/core_catalog/bindings/video.lm2#L2589):**

  ```lm2
  video\nestegg\nestegg_packet_duration(input_packet input_duration)
  ```

  **C implementation:** [nestegg.c:3795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3795)

  Source: [nestegg.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-447) · [LMX adapter: video.lm2:2580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2580) · [nestegg.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-452) · [LMX adapter: video.lm2:2580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2580)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_78230c810cfe533b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:452 (nestegg: nestegg_packet_duration)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-452) · [LMX adapter: video.lm2:2580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2580)

- [`video\nestegg_packet_encryption`](../../docs/core_catalog/bindings/video.lm2#L3044)

  Query if a packet is encrypted.

  **Result:** #NESTEGG_PACKET_HAS_SIGNAL_BYTE_FALSE No signal byte, encryption
  information not read from packet.
  #NESTEGG_PACKET_HAS_SIGNAL_BYTE_UNENCRYPTED Encrypted bit not
  set, encryption information not read from packet.
  #NESTEGG_PACKET_HAS_SIGNAL_BYTE_ENCRYPTED Encrypted bit set,
  encryption infomation read from packet.
  #NESTEGG_PACKET_HAS_SIGNAL_BYTE_PARTITIONED Partitioned bit set,
  encryption and parition information read from packet.
  -1 Error.

  **Call shape [`nestegg_packet_encryption`](../../docs/core_catalog/bindings/video.lm2#L3044):**

  ```lm2
  video\nestegg\nestegg_packet_encryption(input_packet)
  ```

  **C implementation:** [nestegg.c:3875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3875)

  Source: [nestegg.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-493) · [LMX adapter: video.lm2:3033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3033) · [nestegg.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-504) · [LMX adapter: video.lm2:3033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3033)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_fb7e74564808676f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:504 (nestegg: nestegg_packet_encryption)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-504) · [LMX adapter: video.lm2:3033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3033)

- [`video\nestegg_packet_end_offset`](../../docs/core_catalog/bindings/video.lm2#L2535)

  Query the logical stream position after a packet has been fully read. For SimpleBlock packets this is the end of the block; for BlockGroup packets this is the end of the entire group including any BlockDuration, ReferenceBlock, and BlockAdditions elements.

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_packet_end_offset`](../../docs/core_catalog/bindings/video.lm2#L2535):**

  ```lm2
  video\nestegg\nestegg_packet_end_offset(input_packet input_end_offset)
  ```

  **C implementation:** [nestegg.c:3822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3822)

  Source: [nestegg.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-538) · [LMX adapter: video.lm2:2524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2524) · [nestegg.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-546) · [LMX adapter: video.lm2:2524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2524)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_2a6d5f4302b3a832).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:546 (nestegg: nestegg_packet_end_offset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-546) · [LMX adapter: video.lm2:2524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2524)

- [`video\nestegg_packet_iv`](../../docs/core_catalog/bindings/video.lm2#L2489)

  Query the IV for an encrypted packet. Expects a packet from an encrypted track, and will return error if given a packet that has no signal btye.

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_packet_iv`](../../docs/core_catalog/bindings/video.lm2#L2489):**

  ```lm2
  video\nestegg\nestegg_packet_iv(input_packet input_iv input_length)
  ```

  **C implementation:** [nestegg.c:3900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3900)

  Source: [nestegg.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-506) · [LMX adapter: video.lm2:2477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2477) · [nestegg.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-515) · [LMX adapter: video.lm2:2477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2477)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_c4695af0858ffc8b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:515 (nestegg: nestegg_packet_iv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-515) · [LMX adapter: video.lm2:2477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2477)

- [`video\nestegg_packet_offsets`](../../docs/core_catalog/bindings/video.lm2#L2506)

  Query the packet for offsets.

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_packet_offsets`](../../docs/core_catalog/bindings/video.lm2#L2506):**

  ```lm2
  video\nestegg\nestegg_packet_offsets(input_packet input_partition_offsets input_num_offsets)
  ```

  **C implementation:** [nestegg.c:3924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3924)

  Source: [nestegg.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-518) · [LMX adapter: video.lm2:2494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2494) · [nestegg.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-526) · [LMX adapter: video.lm2:2494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2494)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_8d69ba33acb9ce16).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:526 (nestegg: nestegg_packet_offsets)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-526) · [LMX adapter: video.lm2:2494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2494)

- [`video\nestegg_packet_reference_block`](../../docs/core_catalog/bindings/video.lm2#L2548)

  Returns reference_block given packet

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_packet_reference_block`](../../docs/core_catalog/bindings/video.lm2#L2548):**

  ```lm2
  video\nestegg\nestegg_packet_reference_block(input_packet input_reference_block)
  ```

  **C implementation:** [nestegg.c:3813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3813)

  Source: [nestegg.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-530) · [LMX adapter: video.lm2:2539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2539) · [nestegg.h:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-535) · [LMX adapter: video.lm2:2539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2539)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_423ff4390deb92b0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:535 (nestegg: nestegg_packet_reference_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-535) · [LMX adapter: video.lm2:2539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2539)

- [`video\nestegg_packet_track`](../../docs/core_catalog/bindings/video.lm2#L2575)

  Query the track number of `packet.`

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_packet_track`](../../docs/core_catalog/bindings/video.lm2#L2575):**

  ```lm2
  video\nestegg\nestegg_packet_track(input_packet input_track)
  ```

  **C implementation:** [nestegg.c:3781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3781)

  Source: [nestegg.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-433) · [LMX adapter: video.lm2:2566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2566) · [nestegg.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-438) · [LMX adapter: video.lm2:2566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2566)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_e53b4d7e411647eb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:438 (nestegg: nestegg_packet_track)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-438) · [LMX adapter: video.lm2:2566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2566)

- [`video\nestegg_packet_tstamp`](../../docs/core_catalog/bindings/video.lm2#L2602)

  Query the timestamp in nanoseconds of `packet.`

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_packet_tstamp`](../../docs/core_catalog/bindings/video.lm2#L2602):**

  ```lm2
  video\nestegg\nestegg_packet_tstamp(input_packet input_tstamp)
  ```

  **C implementation:** [nestegg.c:3788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3788)

  Source: [nestegg.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-440) · [LMX adapter: video.lm2:2593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2593) · [nestegg.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-445) · [LMX adapter: video.lm2:2593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2593)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_7340c45ae49c9152).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:445 (nestegg: nestegg_packet_tstamp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-445) · [LMX adapter: video.lm2:2593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2593)

- [`video\nestegg_read_last_packet`](../../docs/core_catalog/bindings/video.lm2#L2850)

  Read the last packet for a track without affecting current parser state.

  **Result:** 0       Success.
  -1      Error.

  **Call shape [`nestegg_read_last_packet`](../../docs/core_catalog/bindings/video.lm2#L2850):**

  ```lm2
  video\nestegg\nestegg_read_last_packet(input_context input_track input_packet)
  ```

  **C implementation:** [nestegg.c:3684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3684)

  Source: [nestegg.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-403) · [LMX adapter: video.lm2:2839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2839) · [nestegg.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-409) · [LMX adapter: video.lm2:2839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2839)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_84009f994768b882).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:409 (nestegg: nestegg_read_last_packet)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-409) · [LMX adapter: video.lm2:2839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2839)

- [`video\nestegg_read_packet`](../../docs/core_catalog/bindings/video.lm2#L2657)

  Read a packet of media data. A packet consists of one or more chunks of data associated with a single track. nestegg_read_packet should be called in a loop while the return value is 1 to drive the stream parser forward. @see nestegg_free_packet

  **Result:** 1 Additional packets may be read in subsequent calls.
  0 End of stream.
  -1 Error.

  **Call shape [`nestegg_read_packet`](../../docs/core_catalog/bindings/video.lm2#L2657):**

  ```lm2
  video\nestegg\nestegg_read_packet(input_context input_packet)
  ```

  **C implementation:** [nestegg.c:3444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3444)

  Source: [nestegg.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-392) · [LMX adapter: video.lm2:2646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2646) · [nestegg.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-401) · [LMX adapter: video.lm2:2646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2646)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_18b563ab2e1eae7f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:401 (nestegg: nestegg_read_packet)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-401) · [LMX adapter: video.lm2:2646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2646)

- [`video\nestegg_track_audio_params`](../../docs/core_catalog/bindings/video.lm2#L2818)

  Query the audio parameters specified by `track.`

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_track_audio_params`](../../docs/core_catalog/bindings/video.lm2#L2818):**

  ```lm2
  video\nestegg\nestegg_track_audio_params(input_context input_track input_params)
  ```

  **C implementation:** [nestegg.c:3280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3280)

  Source: [nestegg.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-345) · [LMX adapter: video.lm2:2807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2807) · [nestegg.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-351) · [LMX adapter: video.lm2:2807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2807)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_0d9c77ab854a72e4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:351 (nestegg: nestegg_track_audio_params)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-351) · [LMX adapter: video.lm2:2807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2807)

- [`video\nestegg_track_codec_data`](../../docs/core_catalog/bindings/video.lm2#L2921)

  Get a pointer to chunk number `item` of codec initialization data for track.

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_track_codec_data`](../../docs/core_catalog/bindings/video.lm2#L2921):**

  ```lm2
  video\nestegg\nestegg_track_codec_data(input_context input_track input_item input_data input_length)
  ```

  **C implementation:** [nestegg.c:3065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3065)

  Source: [nestegg.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-323) · [LMX adapter: video.lm2:2906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2906) · [nestegg.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-333) · [LMX adapter: video.lm2:2906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2906)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_0026c79e2638eb9e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:333 (nestegg: nestegg_track_codec_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-333) · [LMX adapter: video.lm2:2906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2906)

- [`video\nestegg_track_codec_data_count`](../../docs/core_catalog/bindings/video.lm2#L2867)

  Query the number of codec initialization chunks for `track.` Each chunk of data should be passed to the codec initialization functions in the order returned.

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_track_codec_data_count`](../../docs/core_catalog/bindings/video.lm2#L2867):**

  ```lm2
  video\nestegg\nestegg_track_codec_data_count(input_context input_track input_count)
  ```

  **C implementation:** [nestegg.c:3013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3013)

  Source: [nestegg.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-312) · [LMX adapter: video.lm2:2855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2855) · [nestegg.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-320) · [LMX adapter: video.lm2:2855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2855)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_671b2b4e6b37e393).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:320 (nestegg: nestegg_track_codec_data_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-320) · [LMX adapter: video.lm2:2855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2855)

- [`video\nestegg_track_codec_id`](../../docs/core_catalog/bindings/video.lm2#L2728)

  Query the codec ID specified by `track.`

  **Result:** #NESTEGG_CODEC_VP8     Track codec is VP8.
  #NESTEGG_CODEC_VP9     Track codec is VP9.
  #NESTEGG_CODEC_AV1     Track codec is AV1.
  #NESTEGG_CODEC_VORBIS  Track codec is Vorbis.
  #NESTEGG_CODEC_OPUS    Track codec is Opus.
  #NESTEGG_CODEC_UNKNOWN Track codec is unknown.
  -1 Error.

  **Call shape [`nestegg_track_codec_id`](../../docs/core_catalog/bindings/video.lm2#L2728):**

  ```lm2
  video\nestegg\nestegg_track_codec_id(input_context input_track)
  ```

  **C implementation:** [nestegg.c:2956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-2956)

  Source: [nestegg.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-300) · [LMX adapter: video.lm2:2717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2717) · [nestegg.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-310) · [LMX adapter: video.lm2:2717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2717)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_78dc994acee1cd41).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:310 (nestegg: nestegg_track_codec_id)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-310) · [LMX adapter: video.lm2:2717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2717)

- [`video\nestegg_track_content_enc_key_id`](../../docs/core_catalog/bindings/video.lm2#L2780)

  Query the ContentEncKeyId for `track.` Will return an error if the track in not encrypted, or is not recognized.

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_track_content_enc_key_id`](../../docs/core_catalog/bindings/video.lm2#L2780):**

  ```lm2
  video\nestegg\nestegg_track_content_enc_key_id(input_context input_track input_content_enc_key_id input_content_enc_key_id_length)
  ```

  **C implementation:** [nestegg.c:3347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3347)

  Source: [nestegg.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-363) · [LMX adapter: video.lm2:2766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2766) · [nestegg.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-372) · [LMX adapter: video.lm2:2766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2766)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_539a23147bacaa97).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:372 (nestegg: nestegg_track_content_enc_key_id)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-372) · [LMX adapter: video.lm2:2766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2766)

- [`video\nestegg_track_count`](../../docs/core_catalog/bindings/video.lm2#L2671)

  Query the number of tracks in the media stream.

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_track_count`](../../docs/core_catalog/bindings/video.lm2#L2671):**

  ```lm2
  video\nestegg\nestegg_track_count(input_context input_tracks)
  ```

  **C implementation:** [nestegg.c:2796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-2796)

  Source: [nestegg.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-251) · [LMX adapter: video.lm2:2662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2662) · [nestegg.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-256) · [LMX adapter: video.lm2:2662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2662)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_733291c55bf38748).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:256 (nestegg: nestegg_track_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-256) · [LMX adapter: video.lm2:2662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2662)

- [`video\nestegg_track_default_duration`](../../docs/core_catalog/bindings/video.lm2#L2884)

  Query the default frame duration for `track.` For a video track, this is typically the inverse of the video frame rate.

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_track_default_duration`](../../docs/core_catalog/bindings/video.lm2#L2884):**

  ```lm2
  video\nestegg\nestegg_track_default_duration(input_context input_track input_duration)
  ```

  **C implementation:** [nestegg.c:3419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3419)

  Source: [nestegg.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-376) · [LMX adapter: video.lm2:2872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2872) · [nestegg.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-383) · [LMX adapter: video.lm2:2872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2872)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_7822adac378c2a23).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:383 (nestegg: nestegg_track_default_duration)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-383) · [LMX adapter: video.lm2:2872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2872)

- [`video\nestegg_track_encoding`](../../docs/core_catalog/bindings/video.lm2#L2737)

  Query the encoding status for `track.` If a track has multiple encodings the first will be returned.

  **Result:** #NESTEGG_ENCODING_COMPRESSION The track is compressed, but not encrypted.
  #NESTEGG_ENCODING_ENCRYPTION The track is encrypted and compressed.
  -1 Error.

  **Call shape [`nestegg_track_encoding`](../../docs/core_catalog/bindings/video.lm2#L2737):**

  ```lm2
  video\nestegg\nestegg_track_encoding(input_context input_track)
  ```

  **C implementation:** [nestegg.c:3317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3317)

  Source: [nestegg.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-354) · [LMX adapter: video.lm2:2717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2717) · [nestegg.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-361) · [LMX adapter: video.lm2:2717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2717)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_2841089fd82ca616).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:361 (nestegg: nestegg_track_encoding)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-361) · [LMX adapter: video.lm2:2717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2717)

- [`video\nestegg_track_type`](../../docs/core_catalog/bindings/video.lm2#L2746)

  Query the type specified by `track.`

  **Result:** #NESTEGG_TRACK_VIDEO   Track type is video.
  #NESTEGG_TRACK_AUDIO   Track type is audio.
  #NESTEGG_TRACK_UNKNOWN Track type is unknown.
  -1 Error.

  **Call shape [`nestegg_track_type`](../../docs/core_catalog/bindings/video.lm2#L2746):**

  ```lm2
  video\nestegg\nestegg_track_type(input_context input_track)
  ```

  **C implementation:** [nestegg.c:2934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-2934)

  Source: [nestegg.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-291) · [LMX adapter: video.lm2:2717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2717) · [nestegg.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-298) · [LMX adapter: video.lm2:2717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2717)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_8c60cd4a03dcbfe9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:298 (nestegg: nestegg_track_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-298) · [LMX adapter: video.lm2:2717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2717)

- [`video\nestegg_track_video_params`](../../docs/core_catalog/bindings/video.lm2#L2834)

  Query the video parameters specified by `track.`

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_track_video_params`](../../docs/core_catalog/bindings/video.lm2#L2834):**

  ```lm2
  video\nestegg\nestegg_track_video_params(input_context input_track input_params)
  ```

  **C implementation:** [nestegg.c:3146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3146)

  Source: [nestegg.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-336) · [LMX adapter: video.lm2:2823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2823) · [nestegg.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-342) · [LMX adapter: video.lm2:2823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2823)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_086d87a73a2b1579).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:342 (nestegg: nestegg_track_video_params)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-342) · [LMX adapter: video.lm2:2823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2823)

- [`video\plm_audio_create_with_buffer`](../../docs/core_catalog/bindings/video.lm2#L3230)

  ----------------------------------------------------------------------------- plm_audio public API Decode MPEG-1 Audio Layer II ("mp2") data into raw samples

  **Call shape [`plm_audio_create_with_buffer`](../../docs/core_catalog/bindings/video.lm2#L3230):**

  ```lm2
  video\pl_mpeg\plm_audio_create_with_buffer(input_buffer input_destroy_when_done)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create an audio decoder with a plm_buffer as source.

  </details>

  **Implementation in header:** [pl_mpeg.h:3893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3893) · [LMX adapter: video.lm2:3220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3220)

  Source: [pl_mpeg.h:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-755) · [LMX adapter: video.lm2:3220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3220) · [pl_mpeg.h:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-762) · [LMX adapter: video.lm2:3220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3220)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_069b75a031c88c74).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:762 (pl_mpeg: plm_audio_create_with_buffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-762) · [LMX adapter: video.lm2:3220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3220)

- [`video\plm_audio_destroy`](../../docs/core_catalog/bindings/video.lm2#L3797)

  Destroy an audio decoder and free all data.

  **Call shape [`plm_audio_destroy`](../../docs/core_catalog/bindings/video.lm2#L3797):**

  ```lm2
  video\pl_mpeg\plm_audio_destroy(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:3911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3911) · [LMX adapter: video.lm2:3792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3792)

  Source: [pl_mpeg.h:765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-765) · [LMX adapter: video.lm2:3792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3792) · [pl_mpeg.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-767) · [LMX adapter: video.lm2:3792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3792)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_053deaeba3faa106).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:767 (pl_mpeg: plm_audio_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-767) · [LMX adapter: video.lm2:3792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3792)

- [`video\plm_audio_get_samplerate`](../../docs/core_catalog/bindings/video.lm2#L3764)

  Get the samplerate in samples per second.

  **Call shape [`plm_audio_get_samplerate`](../../docs/core_catalog/bindings/video.lm2#L3764):**

  ```lm2
  video\pl_mpeg\plm_audio_get_samplerate(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:3927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3927) · [LMX adapter: video.lm2:3758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3758)

  Source: [pl_mpeg.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-776) · [LMX adapter: video.lm2:3758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3758) · [pl_mpeg.h:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-778) · [LMX adapter: video.lm2:3758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3758)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_11ef164780a01045).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:778 (pl_mpeg: plm_audio_get_samplerate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-778) · [LMX adapter: video.lm2:3758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3758)

- [`video\plm_audio_get_time`](../../docs/core_catalog/bindings/video.lm2#L3754)

  Get the current internal time in seconds.

  **Call shape [`plm_audio_get_time`](../../docs/core_catalog/bindings/video.lm2#L3754):**

  ```lm2
  video\pl_mpeg\plm_audio_get_time(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:3933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3933) · [LMX adapter: video.lm2:3748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3748)

  Source: [pl_mpeg.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-781) · [LMX adapter: video.lm2:3748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3748) · [pl_mpeg.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-783) · [LMX adapter: video.lm2:3748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3748)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_cb99f7a37620782f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:783 (pl_mpeg: plm_audio_get_time)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-783) · [LMX adapter: video.lm2:3748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3748)

- [`video\plm_audio_has_ended`](../../docs/core_catalog/bindings/video.lm2#L3770)

  Get whether the file has ended. This will be cleared on rewind.

  **Call shape [`plm_audio_has_ended`](../../docs/core_catalog/bindings/video.lm2#L3770):**

  ```lm2
  video\pl_mpeg\plm_audio_has_ended(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:3950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3950) · [LMX adapter: video.lm2:3758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3758)

  Source: [pl_mpeg.h:798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-798) · [LMX adapter: video.lm2:3758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3758) · [pl_mpeg.h:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-800) · [LMX adapter: video.lm2:3758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3758)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_a3e0510b7b0e4cde).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:800 (pl_mpeg: plm_audio_has_ended)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-800) · [LMX adapter: video.lm2:3758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3758)

- [`video\plm_audio_has_header`](../../docs/core_catalog/bindings/video.lm2#L3776)

  Get whether a frame header was found and we can accurately report on samplerate.

  **Call shape [`plm_audio_has_header`](../../docs/core_catalog/bindings/video.lm2#L3776):**

  ```lm2
  video\pl_mpeg\plm_audio_has_header(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:3918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3918) · [LMX adapter: video.lm2:3758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3758)

  Source: [pl_mpeg.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-770) · [LMX adapter: video.lm2:3758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3758) · [pl_mpeg.h:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-773) · [LMX adapter: video.lm2:3758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3758)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_a3277ed03bad6044).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:773 (pl_mpeg: plm_audio_has_header)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-773) · [LMX adapter: video.lm2:3758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3758)

- [`video\plm_audio_rewind`](../../docs/core_catalog/bindings/video.lm2#L3803)

  Rewind the internal buffer. See plm_buffer_rewind().

  **Call shape [`plm_audio_rewind`](../../docs/core_catalog/bindings/video.lm2#L3803):**

  ```lm2
  video\pl_mpeg\plm_audio_rewind(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:3943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3943) · [LMX adapter: video.lm2:3792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3792)

  Source: [pl_mpeg.h:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-793) · [LMX adapter: video.lm2:3792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3792) · [pl_mpeg.h:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-795) · [LMX adapter: video.lm2:3792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3792)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_10533d82417182c9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:795 (pl_mpeg: plm_audio_rewind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-795) · [LMX adapter: video.lm2:3792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3792)

- [`video\plm_audio_set_time`](../../docs/core_catalog/bindings/video.lm2#L3215)

  Set the current internal time in seconds. This is only useful when you manipulate the underlying video buffer and want to enforce a correct timestamps.

  **Call shape [`plm_audio_set_time`](../../docs/core_catalog/bindings/video.lm2#L3215):**

  ```lm2
  video\pl_mpeg\plm_audio_set_time(input_self input_time)
  ```

  **Implementation in header:** [pl_mpeg.h:3937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3937) · [LMX adapter: video.lm2:3207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3207)

  Source: [pl_mpeg.h:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-786) · [LMX adapter: video.lm2:3207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3207) · [pl_mpeg.h:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-790) · [LMX adapter: video.lm2:3207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3207)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_0fa71fd8d5709c4d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:790 (pl_mpeg: plm_audio_set_time)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-790) · [LMX adapter: video.lm2:3207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3207)

- [`video\plm_buffer_create_for_appending`](../../docs/core_catalog/bindings/video.lm2#L4159)

  Create an empty buffer with an initial capacity. The buffer will grow as needed. Decoded data will *not* be discarded. This can be used when loading a file over the network, without needing to throttle the download. It also allows for seeking in the already loaded data.

  **Call shape [`plm_buffer_create_for_appending`](../../docs/core_catalog/bindings/video.lm2#L4159):**

  ```lm2
  video\pl_mpeg\plm_buffer_create_for_appending(input_initial_capacity)
  ```

  **Implementation in header:** [pl_mpeg.h:1506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1506) · [LMX adapter: video.lm2:4151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4151)

  Source: [pl_mpeg.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-522) · [LMX adapter: video.lm2:4151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4151) · [pl_mpeg.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-527) · [LMX adapter: video.lm2:4151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4151)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_a447e25b0efec4e4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:527 (pl_mpeg: plm_buffer_create_for_appending)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-527) · [LMX adapter: video.lm2:4151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4151)

- [`video\plm_buffer_create_with_callbacks`](../../docs/core_catalog/bindings/video.lm2#L3175)

  **Call shape [`plm_buffer_create_with_callbacks`](../../docs/core_catalog/bindings/video.lm2#L3175):**

  ```lm2
  video\pl_mpeg\plm_buffer_create_with_callbacks(input_load_callback input_seek_callback input_tell_callback input_length input_user)
  ```

  **Implementation in header:** [pl_mpeg.h:1465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1465) · [LMX adapter: video.lm2:3159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3159)

  Source: [pl_mpeg.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-499) · [LMX adapter: video.lm2:3159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3159)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_1976bae8d7aa807b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:499 (pl_mpeg: plm_buffer_create_with_callbacks)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-499) · [LMX adapter: video.lm2:3159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3159)

- [`video\plm_buffer_create_with_capacity`](../../docs/core_catalog/bindings/video.lm2#L4147)

  Create an empty buffer with an initial capacity. The buffer will grow as needed. Data that has already been read, will be discarded.

  **Call shape [`plm_buffer_create_with_capacity`](../../docs/core_catalog/bindings/video.lm2#L4147):**

  ```lm2
  video\pl_mpeg\plm_buffer_create_with_capacity(input_capacity)
  ```

  **Implementation in header:** [pl_mpeg.h:1495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1495) · [LMX adapter: video.lm2:4140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4140)

  Source: [pl_mpeg.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-516) · [LMX adapter: video.lm2:4140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4140) · [pl_mpeg.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-519) · [LMX adapter: video.lm2:4140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4140)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_dd657ffc66c42088).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:519 (pl_mpeg: plm_buffer_create_with_capacity)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-519) · [LMX adapter: video.lm2:4140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4140)

- [`video\plm_buffer_create_with_file`](../../docs/core_catalog/bindings/video.lm2#L3189)

  Create a buffer instance with a file handle. Pass TRUE to close_when_done to let plmpeg call fclose() on the handle when plm_destroy() is called.

  **Call shape [`plm_buffer_create_with_file`](../../docs/core_catalog/bindings/video.lm2#L3189):**

  ```lm2
  video\pl_mpeg\plm_buffer_create_with_file(input_fh input_close_when_done)
  ```

  **Implementation in header:** [pl_mpeg.h:1446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1446) · [LMX adapter: video.lm2:3180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3180)

  Source: [pl_mpeg.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-486) · [LMX adapter: video.lm2:3180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3180) · [pl_mpeg.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-489) · [LMX adapter: video.lm2:3180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3180)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_b246fecd1b92d4d0).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:489 (pl_mpeg: plm_buffer_create_with_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-489) · [LMX adapter: video.lm2:3180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3180)

- [`video\plm_buffer_create_with_filename`](../../docs/core_catalog/bindings/video.lm2#L3144)

  Create a buffer instance with a filename. Returns NULL if the file could not be opened.

  **Call shape [`plm_buffer_create_with_filename`](../../docs/core_catalog/bindings/video.lm2#L3144):**

  ```lm2
  video\pl_mpeg\plm_buffer_create_with_filename(input_filename)
  ```

  **Implementation in header:** [pl_mpeg.h:1438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1438) · [LMX adapter: video.lm2:3138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3138)

  Source: [pl_mpeg.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-480) · [LMX adapter: video.lm2:3138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3138) · [pl_mpeg.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-483) · [LMX adapter: video.lm2:3138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3138)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_ad3db3ce5a92323d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:483 (pl_mpeg: plm_buffer_create_with_filename)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-483) · [LMX adapter: video.lm2:3138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3138)

- [`video\plm_buffer_create_with_memory`](../../docs/core_catalog/bindings/video.lm2#L3599)

  Create a buffer instance with a pointer to memory as source. This assumes the whole file is in memory. The bytes are not copied. Pass 1 to free_when_done to let plmpeg call free() on the pointer when plm_destroy() is called.

  **Call shape [`plm_buffer_create_with_memory`](../../docs/core_catalog/bindings/video.lm2#L3599):**

  ```lm2
  video\pl_mpeg\plm_buffer_create_with_memory(input_bytes input_length input_free_when_done)
  ```

  **Implementation in header:** [pl_mpeg.h:1482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1482) · [LMX adapter: video.lm2:3587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3587)

  Source: [pl_mpeg.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-508) · [LMX adapter: video.lm2:3587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3587) · [pl_mpeg.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-513) · [LMX adapter: video.lm2:3587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3587)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_d6c4353762a6f289).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:513 (pl_mpeg: plm_buffer_create_with_memory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-513) · [LMX adapter: video.lm2:3587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3587)

- [`video\plm_buffer_destroy`](../../docs/core_catalog/bindings/video.lm2#L3840)

  Destroy a buffer instance and free all data

  **Call shape [`plm_buffer_destroy`](../../docs/core_catalog/bindings/video.lm2#L3840):**

  ```lm2
  video\pl_mpeg\plm_buffer_destroy(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1513) · [LMX adapter: video.lm2:3835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3835)

  Source: [pl_mpeg.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-530) · [LMX adapter: video.lm2:3835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3835) · [pl_mpeg.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-532) · [LMX adapter: video.lm2:3835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3835)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_50787de5dbd19a09).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:532 (pl_mpeg: plm_buffer_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-532) · [LMX adapter: video.lm2:3835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3835)

- [`video\plm_buffer_get_remaining`](../../docs/core_catalog/bindings/video.lm2#L3824)

  Get the number of remaining (yet unread) bytes in the buffer. This can be useful to throttle writing.

  **Call shape [`plm_buffer_get_remaining`](../../docs/core_catalog/bindings/video.lm2#L3824):**

  ```lm2
  video\pl_mpeg\plm_buffer_get_remaining(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1531) · [LMX adapter: video.lm2:3818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3818)

  Source: [pl_mpeg.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-569) · [LMX adapter: video.lm2:3818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3818) · [pl_mpeg.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-572) · [LMX adapter: video.lm2:3818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3818)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_c159a44fbad96ea6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:572 (pl_mpeg: plm_buffer_get_remaining)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-572) · [LMX adapter: video.lm2:3818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3818)

- [`video\plm_buffer_get_size`](../../docs/core_catalog/bindings/video.lm2#L3831)

  Get the total size. For files, this returns the file size. For all other types it returns the number of bytes currently in the buffer.

  **Call shape [`plm_buffer_get_size`](../../docs/core_catalog/bindings/video.lm2#L3831):**

  ```lm2
  video\pl_mpeg\plm_buffer_get_size(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1525) · [LMX adapter: video.lm2:3818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3818)

  Source: [pl_mpeg.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-563) · [LMX adapter: video.lm2:3818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3818) · [pl_mpeg.h:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-566) · [LMX adapter: video.lm2:3818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3818)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_01d9d42dce989a2a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:566 (pl_mpeg: plm_buffer_get_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-566) · [LMX adapter: video.lm2:3818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3818)

- [`video\plm_buffer_has_ended`](../../docs/core_catalog/bindings/video.lm2#L3814)

  Get whether the read position of the buffer is at the end and no more data is expected.

  **Call shape [`plm_buffer_has_ended`](../../docs/core_catalog/bindings/video.lm2#L3814):**

  ```lm2
  video\pl_mpeg\plm_buffer_has_ended(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1652) · [LMX adapter: video.lm2:3808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3808)

  Source: [pl_mpeg.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-575) · [LMX adapter: video.lm2:3808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3808) · [pl_mpeg.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-578) · [LMX adapter: video.lm2:3808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3808)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_bdce68cb95f8b864).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:578 (pl_mpeg: plm_buffer_has_ended)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-578) · [LMX adapter: video.lm2:3808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3808)

- [`video\plm_buffer_rewind`](../../docs/core_catalog/bindings/video.lm2#L3847)

  Rewind the buffer back to the beginning. When loading from a file handle, this also seeks to the beginning of the file.

  **Call shape [`plm_buffer_rewind`](../../docs/core_catalog/bindings/video.lm2#L3847):**

  ```lm2
  video\pl_mpeg\plm_buffer_rewind(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1577) · [LMX adapter: video.lm2:3835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3835)

  Source: [pl_mpeg.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-557) · [LMX adapter: video.lm2:3835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3835) · [pl_mpeg.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-560) · [LMX adapter: video.lm2:3835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3835)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_7979f7ce9b96548a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:560 (pl_mpeg: plm_buffer_rewind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-560) · [LMX adapter: video.lm2:3835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3835)

- [`video\plm_buffer_set_load_callback`](../../docs/core_catalog/bindings/video.lm2#L3286)

  Set a callback that is called whenever the buffer needs more data

  **Call shape [`plm_buffer_set_load_callback`](../../docs/core_catalog/bindings/video.lm2#L3286):**

  ```lm2
  video\pl_mpeg\plm_buffer_set_load_callback(input_self input_fp input_user)
  ```

  **Implementation in header:** [pl_mpeg.h:1572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1572) · [LMX adapter: video.lm2:3277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3277)

  Source: [pl_mpeg.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-552) · [LMX adapter: video.lm2:3277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3277) · [pl_mpeg.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-554) · [LMX adapter: video.lm2:3277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3277)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_f09a8dfede7ffa01).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:554 (pl_mpeg: plm_buffer_set_load_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-554) · [LMX adapter: video.lm2:3277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3277)

- [`video\plm_buffer_signal_end`](../../docs/core_catalog/bindings/video.lm2#L3855)

  Mark the current byte length as the end of this buffer and signal that no more data is expected to be written to it. This function should be called just after the last plm_buffer_write(). For _with_capacity buffers, this is cleared on a plm_buffer_rewind().

  **Call shape [`plm_buffer_signal_end`](../../docs/core_catalog/bindings/video.lm2#L3855):**

  ```lm2
  video\pl_mpeg\plm_buffer_signal_end(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1568) · [LMX adapter: video.lm2:3835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3835)

  Source: [pl_mpeg.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-544) · [LMX adapter: video.lm2:3835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3835) · [pl_mpeg.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-549) · [LMX adapter: video.lm2:3835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3835)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_2c9400114d09370b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:549 (pl_mpeg: plm_buffer_signal_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-549) · [LMX adapter: video.lm2:3835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3835)

- [`video\plm_buffer_write`](../../docs/core_catalog/bindings/video.lm2#L3303)

  Copy data into the buffer. If the data to be written is larger than the available space, the buffer will realloc() with a larger capacity. Returns the number of bytes written. This will always be the same as the passed in length, except when the buffer was created _with_memory() for which _write() is forbidden.

  **Call shape [`plm_buffer_write`](../../docs/core_catalog/bindings/video.lm2#L3303):**

  ```lm2
  video\pl_mpeg\plm_buffer_write(input_self input_bytes input_length)
  ```

  **Implementation in header:** [pl_mpeg.h:1535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1535) · [LMX adapter: video.lm2:3291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3291)

  Source: [pl_mpeg.h:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-535) · [LMX adapter: video.lm2:3291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3291) · [pl_mpeg.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-541) · [LMX adapter: video.lm2:3291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3291)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_a488ad56c0c1531f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:541 (pl_mpeg: plm_buffer_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-541) · [LMX adapter: video.lm2:3291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3291)

- [`video\plm_create_with_buffer`](../../docs/core_catalog/bindings/video.lm2#L3258)

  Create a plmpeg instance with a plm_buffer as source. Pass TRUE to destroy_when_done to let plmpeg call plm_buffer_destroy() on the buffer when plm_destroy() is called.

  **Call shape [`plm_create_with_buffer`](../../docs/core_catalog/bindings/video.lm2#L3258):**

  ```lm2
  video\pl_mpeg\plm_create_with_buffer(input_buffer input_destroy_when_done)
  ```

  **Implementation in header:** [pl_mpeg.h:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-907) · [LMX adapter: video.lm2:3248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3248)

  Source: [pl_mpeg.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-287) · [LMX adapter: video.lm2:3248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3248) · [pl_mpeg.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-291) · [LMX adapter: video.lm2:3248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3248)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_2c17d8d8fba73a68).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:291 (pl_mpeg: plm_create_with_buffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-291) · [LMX adapter: video.lm2:3248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3248)

- [`video\plm_create_with_file`](../../docs/core_catalog/bindings/video.lm2#L3202)

  Create a plmpeg instance with a file handle. Pass TRUE to close_when_done to let plmpeg call fclose() on the handle when plm_destroy() is called.

  **Call shape [`plm_create_with_file`](../../docs/core_catalog/bindings/video.lm2#L3202):**

  ```lm2
  video\pl_mpeg\plm_create_with_file(input_fh input_close_when_done)
  ```

  **Implementation in header:** [pl_mpeg.h:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-895) · [LMX adapter: video.lm2:3193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3193)

  Source: [pl_mpeg.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-271) · [LMX adapter: video.lm2:3193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3193) · [pl_mpeg.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-274) · [LMX adapter: video.lm2:3193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3193)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_4040ce82df5de804).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:274 (pl_mpeg: plm_create_with_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-274) · [LMX adapter: video.lm2:3193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3193)

- [`video\plm_create_with_filename`](../../docs/core_catalog/bindings/video.lm2#L3154)

  Create a plmpeg instance with a filename. Returns NULL if the file could not be opened.

  **Call shape [`plm_create_with_filename`](../../docs/core_catalog/bindings/video.lm2#L3154):**

  ```lm2
  video\pl_mpeg\plm_create_with_filename(input_filename)
  ```

  **Implementation in header:** [pl_mpeg.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-887) · [LMX adapter: video.lm2:3148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3148)

  Source: [pl_mpeg.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-265) · [LMX adapter: video.lm2:3148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3148) · [pl_mpeg.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-268) · [LMX adapter: video.lm2:3148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3148)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_182ac8f25fea5e32).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:268 (pl_mpeg: plm_create_with_filename)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-268) · [LMX adapter: video.lm2:3148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3148)

- [`video\plm_create_with_memory`](../../docs/core_catalog/bindings/video.lm2#L3613)

  **Call shape [`plm_create_with_memory`](../../docs/core_catalog/bindings/video.lm2#L3613):**

  ```lm2
  video\pl_mpeg\plm_create_with_memory(input_bytes input_length input_free_when_done)
  ```

  **Implementation in header:** [pl_mpeg.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-902) · [LMX adapter: video.lm2:3603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3603)

  Source: [pl_mpeg.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-284) · [LMX adapter: video.lm2:3603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3603)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_f42e08836ef9cf52).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:284 (pl_mpeg: plm_create_with_memory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-284) · [LMX adapter: video.lm2:3603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3603)

- [`video\plm_demux_create`](../../docs/core_catalog/bindings/video.lm2#L3244)

  Create a demuxer with a plm_buffer as source. This will also attempt to read the pack and system headers from the buffer.

  **Call shape [`plm_demux_create`](../../docs/core_catalog/bindings/video.lm2#L3244):**

  ```lm2
  video\pl_mpeg\plm_demux_create(input_buffer input_destroy_when_done)
  ```

  **Implementation in header:** [pl_mpeg.h:1817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1817) · [LMX adapter: video.lm2:3234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3234)

  Source: [pl_mpeg.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-597) · [LMX adapter: video.lm2:3234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3234) · [pl_mpeg.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-600) · [LMX adapter: video.lm2:3234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3234)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_f5a8a67966f42592).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:600 (pl_mpeg: plm_demux_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-600) · [LMX adapter: video.lm2:3234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3234)

- [`video\plm_demux_destroy`](../../docs/core_catalog/bindings/video.lm2#L3913)

  Destroy a demuxer and free all data.

  **Call shape [`plm_demux_destroy`](../../docs/core_catalog/bindings/video.lm2#L3913):**

  ```lm2
  video\pl_mpeg\plm_demux_destroy(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1832) · [LMX adapter: video.lm2:3907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3907)

  Source: [pl_mpeg.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-603) · [LMX adapter: video.lm2:3907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3907) · [pl_mpeg.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-605) · [LMX adapter: video.lm2:3907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3907)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_d008ad1c504102dc).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:605 (pl_mpeg: plm_demux_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-605) · [LMX adapter: video.lm2:3907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3907)

- [`video\plm_demux_get_duration`](../../docs/core_catalog/bindings/video.lm2#L3340)

  Get the duration for the specified packet type - i.e. the span between the the first PTS and the last PTS in the data source. This only makes sense when the underlying data source is a file or fixed memory.

  **Call shape [`plm_demux_get_duration`](../../docs/core_catalog/bindings/video.lm2#L3340):**

  ```lm2
  video\pl_mpeg\plm_demux_get_duration(input_self input_type)
  ```

  **Implementation in header:** [pl_mpeg.h:1987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1987) · [LMX adapter: video.lm2:3330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3330)

  Source: [pl_mpeg.h:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-657) · [LMX adapter: video.lm2:3330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3330) · [pl_mpeg.h:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-661) · [LMX adapter: video.lm2:3330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3330)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_31e779aa19ca91b9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:661 (pl_mpeg: plm_demux_get_duration)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-661) · [LMX adapter: video.lm2:3330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3330)

- [`video\plm_demux_get_num_audio_streams`](../../docs/core_catalog/bindings/video.lm2#L3868)

  Returns the number of audio streams found in the system header. This will attempt to read the system header if non is present yet.

  **Call shape [`plm_demux_get_num_audio_streams`](../../docs/core_catalog/bindings/video.lm2#L3868):**

  ```lm2
  video\pl_mpeg\plm_demux_get_num_audio_streams(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1938) · [LMX adapter: video.lm2:3860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3860)

  Source: [pl_mpeg.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-626) · [LMX adapter: video.lm2:3860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3860) · [pl_mpeg.h:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-629) · [LMX adapter: video.lm2:3860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3860)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_7c60ca4ad735e4e9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:629 (pl_mpeg: plm_demux_get_num_audio_streams)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-629) · [LMX adapter: video.lm2:3860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3860)

- [`video\plm_demux_get_num_video_streams`](../../docs/core_catalog/bindings/video.lm2#L3876)

  Returns the number of video streams found in the system header. This will attempt to read the system header if non is present yet.

  **Call shape [`plm_demux_get_num_video_streams`](../../docs/core_catalog/bindings/video.lm2#L3876):**

  ```lm2
  video\pl_mpeg\plm_demux_get_num_video_streams(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1932) · [LMX adapter: video.lm2:3860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3860)

  Source: [pl_mpeg.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-620) · [LMX adapter: video.lm2:3860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3860) · [pl_mpeg.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-623) · [LMX adapter: video.lm2:3860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3860)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_1a5a933363b88348).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:623 (pl_mpeg: plm_demux_get_num_video_streams)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-623) · [LMX adapter: video.lm2:3860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3860)

- [`video\plm_demux_get_start_time`](../../docs/core_catalog/bindings/video.lm2#L3349)

  Get the PTS of the first packet of this type. Returns PLM_PACKET_INVALID_TS if not packet of this packet type can be found.

  **Call shape [`plm_demux_get_start_time`](../../docs/core_catalog/bindings/video.lm2#L3349):**

  ```lm2
  video\pl_mpeg\plm_demux_get_start_time(input_self input_type)
  ```

  **Implementation in header:** [pl_mpeg.h:1962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1962) · [LMX adapter: video.lm2:3330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3330)

  Source: [pl_mpeg.h:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-651) · [LMX adapter: video.lm2:3330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3330) · [pl_mpeg.h:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-654) · [LMX adapter: video.lm2:3330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3330)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_0daf4d70df4f7909).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:654 (pl_mpeg: plm_demux_get_start_time)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-654) · [LMX adapter: video.lm2:3330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3330)

- [`video\plm_demux_has_ended`](../../docs/core_catalog/bindings/video.lm2#L3883)

  Get whether the file has ended. This will be cleared on seeking or rewind.

  **Call shape [`plm_demux_has_ended`](../../docs/core_catalog/bindings/video.lm2#L3883):**

  ```lm2
  video\pl_mpeg\plm_demux_has_ended(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1951) · [LMX adapter: video.lm2:3860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3860)

  Source: [pl_mpeg.h:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-637) · [LMX adapter: video.lm2:3860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3860) · [pl_mpeg.h:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-639) · [LMX adapter: video.lm2:3860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3860)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_9c16ce7d8175f533).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:639 (pl_mpeg: plm_demux_has_ended)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-639) · [LMX adapter: video.lm2:3860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3860)

- [`video\plm_demux_has_headers`](../../docs/core_catalog/bindings/video.lm2#L3891)

  Returns TRUE/FALSE whether pack and system headers have been found. This will attempt to read the headers if non are present yet.

  **Call shape [`plm_demux_has_headers`](../../docs/core_catalog/bindings/video.lm2#L3891):**

  ```lm2
  video\pl_mpeg\plm_demux_has_headers(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1839) · [LMX adapter: video.lm2:3860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3860)

  Source: [pl_mpeg.h:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-608) · [LMX adapter: video.lm2:3860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3860) · [pl_mpeg.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-611) · [LMX adapter: video.lm2:3860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3860)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_0532dca61ee4c304).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:611 (pl_mpeg: plm_demux_has_headers)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-611) · [LMX adapter: video.lm2:3860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3860)

- [`video\plm_demux_probe`](../../docs/core_catalog/bindings/video.lm2#L3363)

  Probe the file for the actual number of video/audio streams. See plm_probe() for the details.

  **Call shape [`plm_demux_probe`](../../docs/core_catalog/bindings/video.lm2#L3363):**

  ```lm2
  video\pl_mpeg\plm_demux_probe(input_self input_probesize)
  ```

  **Implementation in header:** [pl_mpeg.h:1899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1899) · [LMX adapter: video.lm2:3354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3354)

  Source: [pl_mpeg.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-614) · [LMX adapter: video.lm2:3354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3354) · [pl_mpeg.h:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-617) · [LMX adapter: video.lm2:3354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3354)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_967b052762243906).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:617 (pl_mpeg: plm_demux_probe)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-617) · [LMX adapter: video.lm2:3354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3354)

- [`video\plm_demux_rewind`](../../docs/core_catalog/bindings/video.lm2#L3920)

  Rewind the internal buffer. See plm_buffer_rewind().

  **Call shape [`plm_demux_rewind`](../../docs/core_catalog/bindings/video.lm2#L3920):**

  ```lm2
  video\pl_mpeg\plm_demux_rewind(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1944) · [LMX adapter: video.lm2:3907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3907)

  Source: [pl_mpeg.h:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-632) · [LMX adapter: video.lm2:3907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3907) · [pl_mpeg.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-634) · [LMX adapter: video.lm2:3907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3907)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_0aa69290c982a0b9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:634 (pl_mpeg: plm_demux_rewind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-634) · [LMX adapter: video.lm2:3907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3907)

- [`video\plm_destroy`](../../docs/core_catalog/bindings/video.lm2#L4054)

  Destroy a plmpeg instance and free all data.

  **Call shape [`plm_destroy`](../../docs/core_catalog/bindings/video.lm2#L4054):**

  ```lm2
  video\pl_mpeg\plm_destroy(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-954) · [LMX adapter: video.lm2:4049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4049)

  Source: [pl_mpeg.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-294) · [LMX adapter: video.lm2:4049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4049) · [pl_mpeg.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-296) · [LMX adapter: video.lm2:4049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4049)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_6922b3d0e9e7665f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:296 (pl_mpeg: plm_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-296) · [LMX adapter: video.lm2:4049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4049)

- [`video\plm_get_audio_enabled`](../../docs/core_catalog/bindings/video.lm2#L3966)

  Get or set whether audio decoding is enabled. Default TRUE.

  **Call shape [`plm_get_audio_enabled`](../../docs/core_catalog/bindings/video.lm2#L3966):**

  ```lm2
  video\pl_mpeg\plm_get_audio_enabled(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-966) · [LMX adapter: video.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3960)

  Source: [pl_mpeg.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-346) · [LMX adapter: video.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3960) · [pl_mpeg.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-348) · [LMX adapter: video.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3960)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_86e01681d18ff23f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:348 (pl_mpeg: plm_get_audio_enabled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-348) · [LMX adapter: video.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3960)

- [`video\plm_get_audio_lead_time`](../../docs/core_catalog/bindings/video.lm2#L3933)

  Get or set the audio lead time in seconds - the time in which audio samples are decoded in advance (or behind) the video decode time. Typically this should be set to the duration of the buffer of the audio API that you use for output. E.g. for SDL2: (SDL_AudioSpec.samples / samplerate)

  **Call shape [`plm_get_audio_lead_time`](../../docs/core_catalog/bindings/video.lm2#L3933):**

  ```lm2
  video\pl_mpeg\plm_get_audio_lead_time(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1080) · [LMX adapter: video.lm2:3925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3925)

  Source: [pl_mpeg.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-367) · [LMX adapter: video.lm2:3925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3925) · [pl_mpeg.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-372) · [LMX adapter: video.lm2:3925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3925)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_d1cacc8d060b0758).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:372 (pl_mpeg: plm_get_audio_lead_time)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-372) · [LMX adapter: video.lm2:3925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3925)

- [`video\plm_get_duration`](../../docs/core_catalog/bindings/video.lm2#L3939)

  Get the video duration of the underlying source in seconds.

  **Call shape [`plm_get_duration`](../../docs/core_catalog/bindings/video.lm2#L3939):**

  ```lm2
  video\pl_mpeg\plm_get_duration(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1092) · [LMX adapter: video.lm2:3925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3925)

  Source: [pl_mpeg.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-381) · [LMX adapter: video.lm2:3925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3925) · [pl_mpeg.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-383) · [LMX adapter: video.lm2:3925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3925)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_aee552ab05c45083).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:383 (pl_mpeg: plm_get_duration)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-383) · [LMX adapter: video.lm2:3925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3925)

- [`video\plm_get_height`](../../docs/core_catalog/bindings/video.lm2#L3971)

  **Call shape [`plm_get_height`](../../docs/core_catalog/bindings/video.lm2#L3971):**

  ```lm2
  video\pl_mpeg\plm_get_height(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1052) · [LMX adapter: video.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3960)

  Source: [pl_mpeg.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-337) · [LMX adapter: video.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3960)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_28bb0608cd62b4c5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:337 (pl_mpeg: plm_get_height)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-337) · [LMX adapter: video.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3960)

- [`video\plm_get_loop`](../../docs/core_catalog/bindings/video.lm2#L3977)

  Get or set looping. Default FALSE.

  **Call shape [`plm_get_loop`](../../docs/core_catalog/bindings/video.lm2#L3977):**

  ```lm2
  video\pl_mpeg\plm_get_loop(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1110) · [LMX adapter: video.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3960)

  Source: [pl_mpeg.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-391) · [LMX adapter: video.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3960) · [pl_mpeg.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-393) · [LMX adapter: video.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3960)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_86da7d4d60042602).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:393 (pl_mpeg: plm_get_loop)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-393) · [LMX adapter: video.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3960)

- [`video\plm_get_num_audio_streams`](../../docs/core_catalog/bindings/video.lm2#L3983)

  Get the number of audio streams (0--4) reported in the system header.

  **Call shape [`plm_get_num_audio_streams`](../../docs/core_catalog/bindings/video.lm2#L3983):**

  ```lm2
  video\pl_mpeg\plm_get_num_audio_streams(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1070) · [LMX adapter: video.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3960)

  Source: [pl_mpeg.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-352) · [LMX adapter: video.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3960) · [pl_mpeg.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-354) · [LMX adapter: video.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3960)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_860b1a429f673c19).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:354 (pl_mpeg: plm_get_num_audio_streams)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-354) · [LMX adapter: video.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3960)

- [`video\plm_get_num_video_streams`](../../docs/core_catalog/bindings/video.lm2#L3989)

  Get the number of video streams (0--1) reported in the system header.

  **Call shape [`plm_get_num_video_streams`](../../docs/core_catalog/bindings/video.lm2#L3989):**

  ```lm2
  video\pl_mpeg\plm_get_num_video_streams(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1042) · [LMX adapter: video.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3960)

  Source: [pl_mpeg.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-329) · [LMX adapter: video.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3960) · [pl_mpeg.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-331) · [LMX adapter: video.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3960)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_ffb63fc99d8ef8fa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:331 (pl_mpeg: plm_get_num_video_streams)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-331) · [LMX adapter: video.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3960)

- [`video\plm_get_pixel_aspect_ratio`](../../docs/core_catalog/bindings/video.lm2#L3950)

  **Call shape [`plm_get_pixel_aspect_ratio`](../../docs/core_catalog/bindings/video.lm2#L3950):**

  ```lm2
  video\pl_mpeg\plm_get_pixel_aspect_ratio(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1064) · [LMX adapter: video.lm2:3925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3925)

  Source: [pl_mpeg.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-338) · [LMX adapter: video.lm2:3925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3925)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_90f78347d7f64958).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:338 (pl_mpeg: plm_get_pixel_aspect_ratio)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-338) · [LMX adapter: video.lm2:3925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3925)

- [`video\plm_get_samplerate`](../../docs/core_catalog/bindings/video.lm2#L3995)

  Get the samplerate of the audio stream in samples per second.

  **Call shape [`plm_get_samplerate`](../../docs/core_catalog/bindings/video.lm2#L3995):**

  ```lm2
  video\pl_mpeg\plm_get_samplerate(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1074) · [LMX adapter: video.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3960)

  Source: [pl_mpeg.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-362) · [LMX adapter: video.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3960) · [pl_mpeg.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-364) · [LMX adapter: video.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3960)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_785bb36ad875df54).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:364 (pl_mpeg: plm_get_samplerate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-364) · [LMX adapter: video.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3960)

- [`video\plm_get_time`](../../docs/core_catalog/bindings/video.lm2#L3956)

  Get the current internal time in seconds.

  **Call shape [`plm_get_time`](../../docs/core_catalog/bindings/video.lm2#L3956):**

  ```lm2
  video\pl_mpeg\plm_get_time(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1088) · [LMX adapter: video.lm2:3925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3925)

  Source: [pl_mpeg.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-376) · [LMX adapter: video.lm2:3925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3925) · [pl_mpeg.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-378) · [LMX adapter: video.lm2:3925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3925)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_872744fe18a24380).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:378 (pl_mpeg: plm_get_time)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-378) · [LMX adapter: video.lm2:3925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3925)

- [`video\plm_get_video_enabled`](../../docs/core_catalog/bindings/video.lm2#L4001)

  Get or set whether video decoding is enabled. Default TRUE.

  **Call shape [`plm_get_video_enabled`](../../docs/core_catalog/bindings/video.lm2#L4001):**

  ```lm2
  video\pl_mpeg\plm_get_video_enabled(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1025) · [LMX adapter: video.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3960)

  Source: [pl_mpeg.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-323) · [LMX adapter: video.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3960) · [pl_mpeg.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-325) · [LMX adapter: video.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3960)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_f52200e7db50ceb2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:325 (pl_mpeg: plm_get_video_enabled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-325) · [LMX adapter: video.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3960)

- [`video\plm_get_width`](../../docs/core_catalog/bindings/video.lm2#L4007)

  Get the display width/height of the video stream.

  **Call shape [`plm_get_width`](../../docs/core_catalog/bindings/video.lm2#L4007):**

  ```lm2
  video\pl_mpeg\plm_get_width(input_self)
  ```

  <a id="worked-capi_8f743c3fad5bb492"></a>
  **LMX example · `plm_get_width`**

  Compare the result of `plm_get_width` with a threshold of 16, including the boundary.

  ```lm2
  int: measured := video\pl_mpeg\plm_get_width(self)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **Implementation in header:** [pl_mpeg.h:1046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1046) · [LMX adapter: video.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3960)

  Source: [pl_mpeg.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-334) · [LMX adapter: video.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3960) · [pl_mpeg.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-336) · [LMX adapter: video.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3960)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_8f743c3fad5bb492).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:336 (pl_mpeg: plm_get_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-336) · [LMX adapter: video.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3960)

- [`video\plm_has_ended`](../../docs/core_catalog/bindings/video.lm2#L4013)

  Get whether the file has ended. If looping is enabled, this will always return FALSE.

  **Call shape [`plm_has_ended`](../../docs/core_catalog/bindings/video.lm2#L4013):**

  ```lm2
  video\pl_mpeg\plm_has_ended(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1118) · [LMX adapter: video.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3960)

  Source: [pl_mpeg.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-397) · [LMX adapter: video.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3960) · [pl_mpeg.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-400) · [LMX adapter: video.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3960)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_e77be6bab6615cb1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:400 (pl_mpeg: plm_has_ended)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-400) · [LMX adapter: video.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3960)

- [`video\plm_has_headers`](../../docs/core_catalog/bindings/video.lm2#L4021)

  Get whether we have headers on all available streams and we can report the number of video/audio streams, video dimensions, framerate and audio samplerate. This returns FALSE if the file is not an MPEG-PS file or - when not using a file as source - when not enough data is available yet.

  **Call shape [`plm_has_headers`](../../docs/core_catalog/bindings/video.lm2#L4021):**

  ```lm2
  video\pl_mpeg\plm_has_headers(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-970) · [LMX adapter: video.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3960)

  Source: [pl_mpeg.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-299) · [LMX adapter: video.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3960) · [pl_mpeg.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-305) · [LMX adapter: video.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3960)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_c1b3a46a4f36eec3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:305 (pl_mpeg: plm_has_headers)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-305) · [LMX adapter: video.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3960)

- [`video\plm_probe`](../../docs/core_catalog/bindings/video.lm2#L3556)

  Probe the MPEG-PS data to find the actual number of video and audio streams within the buffer. For certain files (e.g. VideoCD) this can be more accurate than just reading the number of streams from the headers.

  **Call shape [`plm_probe`](../../docs/core_catalog/bindings/video.lm2#L3556):**

  ```lm2
  video\pl_mpeg\plm_probe(input_self input_probesize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Probe the MPEG-PS data to find the actual number of video and audio streams within the buffer. For certain files (e.g. VideoCD) this can be more accurate than just reading the number of streams from the headers.

  This should only be used when the underlying plm_buffer is seekable, i.e. for files, fixed memory buffers or _for_appending buffers. If used with dynamic memory buffers it will skip decoding the probesize! The necessary probesize is dependent on the files you expect to read.

  Usually a few hundred KB should be enough to find all streams. Use plm_get_num_{audio|video}_streams() afterwards to get the number of streams in the file. Returns TRUE if any streams were found within the probesize.

  </details>

  **Implementation in header:** [pl_mpeg.h:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-989) · [LMX adapter: video.lm2:3545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3545)

  Source: [pl_mpeg.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-308) · [LMX adapter: video.lm2:3545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3545) · [pl_mpeg.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-320) · [LMX adapter: video.lm2:3545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3545)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_7bc68a7c90d49306).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:320 (pl_mpeg: plm_probe)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-320) · [LMX adapter: video.lm2:3545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3545)

- [`video\plm_rewind`](../../docs/core_catalog/bindings/video.lm2#L4060)

  Rewind all buffers back to the beginning.

  **Call shape [`plm_rewind`](../../docs/core_catalog/bindings/video.lm2#L4060):**

  ```lm2
  video\pl_mpeg\plm_rewind(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1096) · [LMX adapter: video.lm2:4049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4049)

  Source: [pl_mpeg.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-386) · [LMX adapter: video.lm2:4049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4049) · [pl_mpeg.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-388) · [LMX adapter: video.lm2:4049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4049)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_f1c5281c45eeb337).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:388 (pl_mpeg: plm_rewind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-388) · [LMX adapter: video.lm2:4049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4049)

- [`video\plm_set_audio_enabled`](../../docs/core_catalog/bindings/video.lm2#L3483)

  **Call shape [`plm_set_audio_enabled`](../../docs/core_catalog/bindings/video.lm2#L3483):**

  ```lm2
  video\pl_mpeg\plm_set_audio_enabled(input_self input_enabled)
  ```

  **Implementation in header:** [pl_mpeg.h:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1002) · [LMX adapter: video.lm2:3477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3477)

  Source: [pl_mpeg.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-349) · [LMX adapter: video.lm2:3477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3477)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_1c202554890cedfe).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:349 (pl_mpeg: plm_set_audio_enabled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-349) · [LMX adapter: video.lm2:3477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3477)

- [`video\plm_set_audio_lead_time`](../../docs/core_catalog/bindings/video.lm2#L3426)

  **Call shape [`plm_set_audio_lead_time`](../../docs/core_catalog/bindings/video.lm2#L3426):**

  ```lm2
  video\pl_mpeg\plm_set_audio_lead_time(input_self input_lead_time)
  ```

  **Implementation in header:** [pl_mpeg.h:1084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1084) · [LMX adapter: video.lm2:3420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3420)

  Source: [pl_mpeg.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-373) · [LMX adapter: video.lm2:3420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3420)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_e2adb93da36f5a9c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:373 (pl_mpeg: plm_set_audio_lead_time)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-373) · [LMX adapter: video.lm2:3420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3420)

- [`video\plm_set_audio_stream`](../../docs/core_catalog/bindings/video.lm2#L3510)

  Set the desired audio stream (0--3). Default 0.

  **Call shape [`plm_set_audio_stream`](../../docs/core_catalog/bindings/video.lm2#L3510):**

  ```lm2
  video\pl_mpeg\plm_set_audio_stream(input_self input_stream_index)
  ```

  **Implementation in header:** [pl_mpeg.h:1015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1015) · [LMX adapter: video.lm2:3503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3503)

  Source: [pl_mpeg.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-357) · [LMX adapter: video.lm2:3503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3503) · [pl_mpeg.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-359) · [LMX adapter: video.lm2:3503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3503)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_863a59573d2ce816).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:359 (pl_mpeg: plm_set_audio_stream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-359) · [LMX adapter: video.lm2:3503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3503)

- [`video\plm_set_loop`](../../docs/core_catalog/bindings/video.lm2#L3499)

  **Call shape [`plm_set_loop`](../../docs/core_catalog/bindings/video.lm2#L3499):**

  ```lm2
  video\pl_mpeg\plm_set_loop(input_self input_loop)
  ```

  **Implementation in header:** [pl_mpeg.h:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1114) · [LMX adapter: video.lm2:3493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3493)

  Source: [pl_mpeg.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-394) · [LMX adapter: video.lm2:3493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3493)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_6244fb58bb4df129).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:394 (pl_mpeg: plm_set_loop)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-394) · [LMX adapter: video.lm2:3493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3493)

- [`video\plm_set_video_enabled`](../../docs/core_catalog/bindings/video.lm2#L3489)

  **Call shape [`plm_set_video_enabled`](../../docs/core_catalog/bindings/video.lm2#L3489):**

  ```lm2
  video\pl_mpeg\plm_set_video_enabled(input_self input_enabled)
  ```

  **Implementation in header:** [pl_mpeg.h:1029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1029) · [LMX adapter: video.lm2:3477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3477)

  Source: [pl_mpeg.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-326) · [LMX adapter: video.lm2:3477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3477)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_ae210cf1c115cc84).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:326 (pl_mpeg: plm_set_video_enabled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-326) · [LMX adapter: video.lm2:3477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3477)

- [`video\plm_video_create_with_buffer`](../../docs/core_catalog/bindings/video.lm2#L3272)

  ----------------------------------------------------------------------------- plm_video public API Decode MPEG1 Video ("mpeg1") data into raw YCrCb frames

  **Call shape [`plm_video_create_with_buffer`](../../docs/core_catalog/bindings/video.lm2#L3272):**

  ```lm2
  video\pl_mpeg\plm_video_create_with_buffer(input_buffer input_destroy_when_done)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create a video decoder with a plm_buffer as source.

  </details>

  **Implementation in header:** [pl_mpeg.h:2779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2779) · [LMX adapter: video.lm2:3262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3262)

  Source: [pl_mpeg.h:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-671) · [LMX adapter: video.lm2:3262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3262) · [pl_mpeg.h:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-678) · [LMX adapter: video.lm2:3262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3262)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_f49d2556caf8a110).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:678 (pl_mpeg: plm_video_create_with_buffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-678) · [LMX adapter: video.lm2:3262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3262)

- [`video\plm_video_destroy`](../../docs/core_catalog/bindings/video.lm2#L4129)

  Destroy a video decoder and free all data.

  **Call shape [`plm_video_destroy`](../../docs/core_catalog/bindings/video.lm2#L4129):**

  ```lm2
  video\pl_mpeg\plm_video_destroy(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:2794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2794) · [LMX adapter: video.lm2:4124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4124)

  Source: [pl_mpeg.h:681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-681) · [LMX adapter: video.lm2:4124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4124) · [pl_mpeg.h:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-683) · [LMX adapter: video.lm2:4124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4124)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_82a6cf1cf026f9fe).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:683 (pl_mpeg: plm_video_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-683) · [LMX adapter: video.lm2:4124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4124)

- [`video\plm_video_get_height`](../../docs/core_catalog/bindings/video.lm2#L4091)

  **Call shape [`plm_video_get_height`](../../docs/core_catalog/bindings/video.lm2#L4091):**

  ```lm2
  video\pl_mpeg\plm_video_get_height(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:2824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2824) · [LMX adapter: video.lm2:4086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4086)

  Source: [pl_mpeg.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-701) · [LMX adapter: video.lm2:4086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4086)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_5b181c63126b1116).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:701 (pl_mpeg: plm_video_get_height)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-701) · [LMX adapter: video.lm2:4086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4086)

- [`video\plm_video_get_pixel_aspect_ratio`](../../docs/core_catalog/bindings/video.lm2#L4076)

  **Call shape [`plm_video_get_pixel_aspect_ratio`](../../docs/core_catalog/bindings/video.lm2#L4076):**

  ```lm2
  video\pl_mpeg\plm_video_get_pixel_aspect_ratio(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:2812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2812) · [LMX adapter: video.lm2:4065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4065)

  Source: [pl_mpeg.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-695) · [LMX adapter: video.lm2:4065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4065)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_11c894d27c3636c3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:695 (pl_mpeg: plm_video_get_pixel_aspect_ratio)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-695) · [LMX adapter: video.lm2:4065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4065)

- [`video\plm_video_get_time`](../../docs/core_catalog/bindings/video.lm2#L4082)

  Get the current internal time in seconds.

  **Call shape [`plm_video_get_time`](../../docs/core_catalog/bindings/video.lm2#L4082):**

  ```lm2
  video\pl_mpeg\plm_video_get_time(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:2834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2834) · [LMX adapter: video.lm2:4065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4065)

  Source: [pl_mpeg.h:711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-711) · [LMX adapter: video.lm2:4065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4065) · [pl_mpeg.h:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-713) · [LMX adapter: video.lm2:4065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4065)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_c368a65c09b02a93).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:713 (pl_mpeg: plm_video_get_time)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-713) · [LMX adapter: video.lm2:4065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4065)

- [`video\plm_video_get_width`](../../docs/core_catalog/bindings/video.lm2#L4097)

  Get the display width/height.

  **Call shape [`plm_video_get_width`](../../docs/core_catalog/bindings/video.lm2#L4097):**

  ```lm2
  video\pl_mpeg\plm_video_get_width(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:2818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2818) · [LMX adapter: video.lm2:4086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4086)

  Source: [pl_mpeg.h:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-698) · [LMX adapter: video.lm2:4086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4086) · [pl_mpeg.h:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-700) · [LMX adapter: video.lm2:4086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4086)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_5e7281fc5dd157e1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:700 (pl_mpeg: plm_video_get_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-700) · [LMX adapter: video.lm2:4086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4086)

- [`video\plm_video_has_ended`](../../docs/core_catalog/bindings/video.lm2#L4103)

  Get whether the file has ended. This will be cleared on rewind.

  **Call shape [`plm_video_has_ended`](../../docs/core_catalog/bindings/video.lm2#L4103):**

  ```lm2
  video\pl_mpeg\plm_video_has_ended(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:2851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2851) · [LMX adapter: video.lm2:4086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4086)

  Source: [pl_mpeg.h:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-728) · [LMX adapter: video.lm2:4086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4086) · [pl_mpeg.h:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-730) · [LMX adapter: video.lm2:4086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4086)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_dd869313f41fc605).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:730 (pl_mpeg: plm_video_has_ended)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-730) · [LMX adapter: video.lm2:4086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4086)

- [`video\plm_video_has_header`](../../docs/core_catalog/bindings/video.lm2#L4109)

  Get whether a sequence header was found and we can accurately report on dimensions and framerate.

  **Call shape [`plm_video_has_header`](../../docs/core_catalog/bindings/video.lm2#L4109):**

  ```lm2
  video\pl_mpeg\plm_video_has_header(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:2921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2921) · [LMX adapter: video.lm2:4086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4086)

  Source: [pl_mpeg.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-686) · [LMX adapter: video.lm2:4086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4086) · [pl_mpeg.h:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-689) · [LMX adapter: video.lm2:4086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4086)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_2ce0c28e8a03479c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:689 (pl_mpeg: plm_video_has_header)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-689) · [LMX adapter: video.lm2:4086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4086)

- [`video\plm_video_rewind`](../../docs/core_catalog/bindings/video.lm2#L4135)

  Rewind the internal buffer. See plm_buffer_rewind().

  **Call shape [`plm_video_rewind`](../../docs/core_catalog/bindings/video.lm2#L4135):**

  ```lm2
  video\pl_mpeg\plm_video_rewind(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:2843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2843) · [LMX adapter: video.lm2:4124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4124)

  Source: [pl_mpeg.h:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-723) · [LMX adapter: video.lm2:4124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4124) · [pl_mpeg.h:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-725) · [LMX adapter: video.lm2:4124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4124)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_42fd88dd5c232240).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:725 (pl_mpeg: plm_video_rewind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-725) · [LMX adapter: video.lm2:4124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4124)

- [`video\plm_video_set_no_delay`](../../docs/core_catalog/bindings/video.lm2#L3582)

  Set "no delay" mode. When enabled, the decoder assumes that the video does *not* contain any B-Frames. This is useful for reducing lag when streaming. The default is FALSE.

  **Call shape [`plm_video_set_no_delay`](../../docs/core_catalog/bindings/video.lm2#L3582):**

  ```lm2
  video\pl_mpeg\plm_video_set_no_delay(input_self input_no_delay)
  ```

  **Implementation in header:** [pl_mpeg.h:2830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2830) · [LMX adapter: video.lm2:3574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3574)

  Source: [pl_mpeg.h:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-704) · [LMX adapter: video.lm2:3574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3574) · [pl_mpeg.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-708) · [LMX adapter: video.lm2:3574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3574)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_ef8a04937f5a9069).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:708 (pl_mpeg: plm_video_set_no_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-708) · [LMX adapter: video.lm2:3574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3574)

- [`video\plm_video_set_time`](../../docs/core_catalog/bindings/video.lm2#L3569)

  Set the current internal time in seconds. This is only useful when you manipulate the underlying video buffer and want to enforce a correct timestamps.

  **Call shape [`plm_video_set_time`](../../docs/core_catalog/bindings/video.lm2#L3569):**

  ```lm2
  video\pl_mpeg\plm_video_set_time(input_self input_time)
  ```

  **Implementation in header:** [pl_mpeg.h:2838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2838) · [LMX adapter: video.lm2:3561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3561)

  Source: [pl_mpeg.h:716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-716) · [LMX adapter: video.lm2:3561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3561) · [pl_mpeg.h:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-720) · [LMX adapter: video.lm2:3561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3561)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_564dbdba3f98aa0b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:720 (pl_mpeg: plm_video_set_time)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-720) · [LMX adapter: video.lm2:3561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3561)

<a id="example-capi_4b1df25f0240a045"></a>
### LMX example · `jo_write_mpeg`

Open a fresh binary output file. For a 16 × 16 black frame supply 1024 zero bytes, four bytes per RGBX pixel. Set 30 frames per second.

```lm2
BlackVideoFrame:
    @FILE: file
    const: @uchar: pixels
    run:
        int: width := 16
        int: height := 16
        int: fps := 30
        video\jo_mpeg\jo_write_mpeg(file pixels width height fps)
```

The file receives one MPEG frame. The function has no return value, so inspect the output stream for write errors.

[`jo_write_mpeg`](../../docs/core_catalog/bindings/help/media_jo_mpeg.md#method-capi_4b1df25f0240a045) · [Reference inputs](../../docs/core_catalog/bindings/media_jo_mpeg.help.lm2#L75) · [Call check](../../docs/core_catalog/bindings/media_jo_mpeg.help.lm2#L116)

**Practical examples**

- [Encode a short grey MPEG-1 clip](../../docs/core_catalog/bindings/help/media_jo_mpeg.md#scenario-more_systems_mpeg_gray_clip)

<a id="example-capi_c159a44fbad96ea6"></a>
### LMX example · `plm_buffer_get_remaining`

Wrap hexadecimal bytes `00 00 01 B3` in an MPEG buffer. Check that a four-byte sequence start code fits before reading.

```lm2
CanReadStartCode:
    @video\pl_mpeg\plm_buffer_t: buffer
    return: int
    run:
        size_t: remaining := video\pl_mpeg\plm_buffer_get_remaining(buffer)
        return: remaining >= 4
```

All four bytes remain. The length check permits a read, while the bytes themselves identify the code.

[`plm_buffer_get_remaining`](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_c159a44fbad96ea6) · [Reference inputs](../../docs/core_catalog/bindings/media_pl_mpeg.help.lm2#L47) · [Call check](../../docs/core_catalog/bindings/media_pl_mpeg.help.lm2#L60)

**Practical examples**

- [Convert luma and chroma planes into RGB](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#scenario-more_systems_plmpeg_yuv_rgb)

<a id="purpose-input"></a>
## Reading and seeking

A streaming buffer retains unprocessed bytes. File and application-provided sources use different filling interfaces; seeking follows the source's capabilities.

**Arguments:** `context` — nestegg context: `read_reset` restores the last valid parser state before `read_packet` failed.

- [`video\nestegg_read_reset`](../../docs/core_catalog/bindings/video.lm2#L3019)

  Reset parser state to the last valid state before nestegg_read_packet failed.

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_read_reset`](../../docs/core_catalog/bindings/video.lm2#L3019):**

  ```lm2
  video\nestegg\nestegg_read_reset(input_context)
  ```

  <a id="worked-capi_e6da36f56a9a2c5a"></a>
  **LMX example · `nestegg_read_reset`**

  Compare the result of `nestegg_read_reset` with a reference value `expected` of the same type.

  ```lm2
  int: observed := video\nestegg\nestegg_read_reset(context)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [nestegg.c:3437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3437)

  Source: [nestegg.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-386) · [LMX adapter: video.lm2:3005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3005) · [nestegg.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-390) · [LMX adapter: video.lm2:3005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3005)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_e6da36f56a9a2c5a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:390 (nestegg: nestegg_read_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-390) · [LMX adapter: video.lm2:3005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3005)

<a id="purpose-configuration"></a>
## Contexts and options

| Arguments | Meaning and use |
| --- | --- |
| `enc`, `param`, `sizeof_persist`, `sizeof_scratch` | H264E encoder, picture/encoding settings and destinations for persistent/work storage byte sizes. |
| `vbv_size_bytes`, `vbv_fullness_bytes` | VBV video-buffer capacity and current fullness in bytes. |
| `pStorage`, `storage`, `dpb`, `pMb`, `pMbLayer`, `pMbStorage` | Decoder state, reference-picture buffer and macroblock descriptions. |
| `pStrmData`, `strm`, `strmData`, `nuNext`, `pSeqParamSet`, `pPicParamSet`, `pSps1`, `pSps2` | Bitstream, NAL and SPS/PPS parameter sets for parsing and validation. |
| `ref`, `pRef`, `fill`, `data`, `image`, `currImage`, `above`, `left`, `mb` | Reference/current pixels, neighboring block edges and prediction buffers. |
| `width`, `height`, `partWidth`, `partHeight`, `blockWidth`, `blockHeight`, `x0`, `y0`, `fillScanLength` | Processed pixel-block sizes and positions; `fillScanLength` is destination row stride. |
| `context`, `io`, `callback`, `max_offset`, `duration`, `scale` | nestegg container, I/O/log callbacks, byte read limit and destinations for duration/timecode scale in nanoseconds. |
| `buffer`, `length`, `start_pos`, `end_pos`, `tstamp` | Bytes for container detection and output cue byte positions/timestamp in nanoseconds. |

- [`video\H264E_init`](../../docs/core_catalog/bindings/video.lm2#L2422)

  Initialize encoding session

  **Result:** -zero in case of success
  -error code (H264E_STATUS_*), if fails

  **Call shape [`H264E_init`](../../docs/core_catalog/bindings/video.lm2#L2422):**

  ```lm2
  video\minih264\H264E_init(input_enc input_param)
  ```

  **Implementation in header:** [minih264e.h:11182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=en#line-11182) · [LMX adapter: video.lm2:2413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2413)

  Source: [minih264e.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=en#line-270) · [LMX adapter: video.lm2:2413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2413) · [minih264e.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=en#line-277) · [LMX adapter: video.lm2:2413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2413)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minih264.md#method-capi_2f2d699135e1cf63).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: minih264e.h:277 (minih264: H264E_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=en#line-277) · [LMX adapter: video.lm2:2413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2413)

- [`video\H264E_set_vbv_state`](../../docs/core_catalog/bindings/video.lm2#L2386)

  This is a "hack" function to set internal rate-control state Note that encoder allows application to completely override rate-control, so this function should be used only by lazy coders, who just want to change VBV size, without implementing custom rate-control.

  **Call shape [`H264E_set_vbv_state`](../../docs/core_catalog/bindings/video.lm2#L2386):**

  ```lm2
  video\minih264\H264E_set_vbv_state(input_enc input_vbv_size_bytes input_vbv_fullness_bytes)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that H.264 level defined by VBV size on initialization.

  </details>

  **Implementation in header:** [minih264e.h:11708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=en#line-11708) · [LMX adapter: video.lm2:2375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2375)

  Source: [minih264e.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=en#line-300) · [LMX adapter: video.lm2:2375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2375) · [minih264e.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=en#line-308) · [LMX adapter: video.lm2:2375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2375)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minih264.md#method-capi_27a199f78f570bbc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: minih264e.h:308 (minih264: H264E_set_vbv_state)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=en#line-308) · [LMX adapter: video.lm2:2375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2375)

- [`video\H264E_sizeof`](../../docs/core_catalog/bindings/video.lm2#L2441)

  Return persistent and scratch memory requirements for given encoding options.

  **Result:** -zero in case of success
  -error code (H264E_STATUS_*), if fails

  example:

  int sizeof_persist, sizeof_scratch, error;
  H264E_persist_t * enc;
  H264E_scratch_t * scratch;

  error = H264E_sizeof(param, &sizeof_persist, &sizeof_scratch);
  if (!error)
  {
  enc     = malloc(sizeof_persist);
  scratch = malloc(sizeof_scratch);
  error = H264E_init(enc, param);
  }

  **Call shape [`H264E_sizeof`](../../docs/core_catalog/bindings/video.lm2#L2441):**

  ```lm2
  video\minih264\H264E_sizeof(input_param input_sizeof_persist input_sizeof_scratch)
  ```

  **Implementation in header:** [minih264e.h:11678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=en#line-11678) · [LMX adapter: video.lm2:2427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2427)

  Source: [minih264e.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=en#line-242) · [LMX adapter: video.lm2:2427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2427) · [minih264e.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=en#line-264) · [LMX adapter: video.lm2:2427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2427)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minih264.md#method-capi_456860c95259f83f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: minih264e.h:264 (minih264: H264E_sizeof)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=en#line-264) · [LMX adapter: video.lm2:2427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2427)

  <a id="scenario-more_systems_h264_key_frame"></a>
  **Encode an H.264 key frame**

  Supply a grey 16 × 16 YUV420 frame. Luma uses a full-size plane, while both chroma planes have half the width and height.

  ```lm3
  include: "../bindings/video.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/media_minih264.lm2"

  MoreSystemsH264KeyFrame:
      return: int
      run:
          Minih264Native\CreateOptions: config
          Standard\memset(@config 0 sizeof(config))
          config\width := 16
          config\height := 16
          config\gop := 1
          config\const_input_flag := 1
          config\num_layers := 1
          int: persistentSize := 0
          int: scratchSize := 0
          Standard\assert(video\minih264\H264E_sizeof(@config @persistentSize @scratchSize) = Minih264Native\H264E_STATUS_SUCCESS())
          @video\minih264\H264E_persist_t: encoder := Standard\malloc(persistentSize)
          @video\minih264\H264E_scratch_t: scratch := Standard\malloc(scratchSize)
          @uchar: pixels := Standard\malloc(384)
          Standard\assert(encoder != 0 && scratch != 0 && pixels != 0)
          Standard\memset(pixels 128 384)
          Standard\assert(video\minih264\H264E_init(encoder @config) = Minih264Native\H264E_STATUS_SUCCESS())
          video\minih264\H264E_io_yuv_t: frame
          frame\yuv[0] := pixels
          frame\yuv[1] := @pixels[256]
          frame\yuv[2] := @pixels[320]
          frame\stride[0] := 16
          frame\stride[1] := 8
          frame\stride[2] := 8
          Minih264Native\RunOptions: options
          Standard\memset(@options 0 sizeof(options))
          options\frame_type := Minih264Native\H264E_FRAME_TYPE_KEY()
          options\encode_speed := Minih264Native\H264E_SPEED_FASTEST()
          options\desired_frame_bytes := 1000
          options\qp_min := 10
          options\qp_max := 20
          @uchar: encoded := 0
          int: size := 0
          int: sps := 0
          int: pps := 0
          int: idr := 0
          Standard\assert(video\minih264\H264E_encode(encoder scratch @options @frame @encoded @size) = Minih264Native\H264E_STATUS_SUCCESS())
          Standard\assert(encoded != 0 && size > 8)
          int: i := 0
          while: i + 3 < size
              if: encoded[i] = 0 && encoded[i + 1] = 0 && encoded[i + 2] = 1
                  int: kind := encoded[i + 3] & 31
                  sps := sps | (kind = 7)
                  pps := pps | (kind = 8)
                  idr := idr | (kind = 5)
              i += 1
          Standard\assert(sps && pps && idr)
          i := 0
          while: i < 384
              Standard\assert(pixels[i] = 128)
              i += 1
          Standard\free(pixels)
          Standard\free(scratch)
          Standard\free(encoder)
          Standard\puts("H.264 key frame: SPS, PPS and IDR present")
          return: 0
  ```

  The encoder produces sequence parameters SPS, picture parameters PPS and an IDR key frame. Input pixels remain 128; the output buffer belongs to the encoder workspace.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_h264_key_frame.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_h264_key_frame.lm3&lang=en&ref=main#line-1)

- [`video\abs`](../../docs/core_catalog/bindings/video.lm2#L56)

  **Call shape [`abs`](../../docs/core_catalog/bindings/video.lm2#L56):**

  ```lm2
  video\h264bsd\abs(input_a)
  ```

  Source: [h264bsd_util.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.h&lang=en#line-178) · [LMX adapter: video.lm2:51](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-51)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_964cfbb9c1c94a4c).

  **Further reading:** [DevDocs: abs (related C operation)](https://devdocs.io/c/numeric/math/abs) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\clip`](../../docs/core_catalog/bindings/video.lm2#L69)

  **Call shape [`clip`](../../docs/core_catalog/bindings/video.lm2#L69):**

  ```lm2
  video\h264bsd\clip(input_x input_y input_z)
  ```

  Source: [h264bsd_util.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.h&lang=en#line-179) · [LMX adapter: video.lm2:60](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-60)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_cd69c1cba3d2e1c3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdActivateParamSets`](../../docs/core_catalog/bindings/video.lm2#L801)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK       success
  HANTRO_NOK      non-existing or invalid param set combination,
  trying to change SPS with non-IDR picture
  MEMORY_ALLOCATION_ERROR     failure in memory allocation

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdActivateParamSets`](../../docs/core_catalog/bindings/video.lm2#L801):**

  ```lm2
  video\h264bsd\h264bsdActivateParamSets(input_pStorage input_ppsId input_isIdr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdActivateParamSets

  Functional description:
  Activate certain SPS/PPS combination. This function shall be
  called in the beginning of each picture. Picture parameter set
  can be changed as wanted, but sequence parameter set may only be
  changed when the starting picture is an IDR picture.

  When new SPS is activated the function allocates memory for
  macroblock storages and slice group map and (re-)initializes the
  decoded picture buffer. If this is not the first activation the old
  allocations are freed and FreeDpb called before new allocations.

  Inputs:
  pStorage        pointer to storage data structure
  ppsId           identifies the PPS to be activated, SPS id obtained
  from the PPS
  isIdr           flag to indicate if the picture is an IDR picture

  Outputs:
  none

  </details>

  **C implementation:** [h264bsd_storage.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-297)

  Source: [h264bsd_storage.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-265) · [h264bsd_storage.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.h&lang=en#line-164) · [LMX adapter: video.lm2:787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-787)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_30389ad9f77b4304).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCheckAccessUnitBoundary`](../../docs/core_catalog/bindings/video.lm2#L892)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK           success
  HANTRO_NOK          failure, invalid stream data
  PARAM_SET_ERROR     invalid param set usage

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdCheckAccessUnitBoundary`](../../docs/core_catalog/bindings/video.lm2#L892):**

  ```lm2
  video\h264bsd\h264bsdCheckAccessUnitBoundary(input_strm input_nuNext input_storage input_accessUnitBoundaryFlag)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdCheckAccessUnitBoundary

  Functional description:
  Check if next NAL unit starts a new access unit. Following
  conditions specify start of a new access unit:

  -NAL unit types 6-11, 13-18 (e.g. SPS, PPS)

  following conditions checked only for slice NAL units, values
  compared to ones obtained from previous slice:

  -NAL unit type differs (slice / IDR slice)
  -frame_num differs
  -nal_ref_idc differs and one of the values is 0
  -POC information differs
  -both are IDR slices and idr_pic_id differs

  Inputs:
  strm        pointer to stream data structure
  nuNext      pointer to NAL unit structure
  storage     pointer to storage structure

  Outputs:
  accessUnitBoundaryFlag  the result is stored here, TRUE for
  access unit boundary, FALSE otherwise

  </details>

  **C implementation:** [h264bsd_storage.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-626)

  Source: [h264bsd_storage.c:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-591) · [h264bsd_storage.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.h&lang=en#line-168) · [LMX adapter: video.lm2:878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-878)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_579f9a88f15a1e05).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCheckDeltaPicOrderCnt`](../../docs/core_catalog/bindings/video.lm2#L982)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK               success
  HANTRO_NOK              invalid stream data

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdCheckDeltaPicOrderCnt`](../../docs/core_catalog/bindings/video.lm2#L982):**

  ```lm2
  video\h264bsd\h264bsdCheckDeltaPicOrderCnt(input_pStrmData input_pSeqParamSet input_nalUnitType input_picOrderPresentFlag input_deltaPicOrderCnt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdCheckDeltaPicOrderCnt

  Functional description:
  Peek values delta_pic_order_cnt[0] and delta_pic_order_cnt[1]
  from the slice header. Function does not modify current stream
  positions but copies the stream data structure to tmp structure
  which is used while accessing stream data.

  Inputs:
  pStrmData               pointer to stream data structure
  pSeqParamSet            pointer to active SPS
  nalUnitType             type of the current NAL unit
  picOrderPresentFlag     flag indicating if delta_pic_order_cnt[1]
  is present in the stream

  Outputs:
  deltaPicOrderCnt        values are stored here

  </details>

  **C implementation:** [h264bsd_slice_header.c:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-1158)

  Source: [h264bsd_slice_header.c:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-1132) · [h264bsd_slice_header.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.h&lang=en#line-166) · [LMX adapter: video.lm2:965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-965)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_0db8ed298694531d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCheckDeltaPicOrderCntBottom`](../../docs/core_catalog/bindings/video.lm2#L941)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK       success
  HANTRO_NOK      invalid stream data

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdCheckDeltaPicOrderCntBottom`](../../docs/core_catalog/bindings/video.lm2#L941):**

  ```lm2
  video\h264bsd\h264bsdCheckDeltaPicOrderCntBottom(input_pStrmData input_pSeqParamSet input_nalUnitType input_deltaPicOrderCntBottom)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdCheckDeltaPicOrderCntBottom

  Functional description:
  Peek value of delta_pic_order_cnt_bottom from the slice header.
  Function does not modify current stream positions but copies the
  stream data structure to tmp structure which is used while
  accessing stream data.

  Inputs:
  pStrmData       pointer to stream data structure
  pSeqParamSet    pointer to active SPS
  nalUnitType     type of the current NAL unit

  Outputs:
  deltaPicOrderCntBottom  value is stored here

  </details>

  **C implementation:** [h264bsd_slice_header.c:1051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-1051)

  Source: [h264bsd_slice_header.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-1027) · [h264bsd_slice_header.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.h&lang=en#line-160) · [LMX adapter: video.lm2:927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-927)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_1174148e5fbc6891).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCheckIdrPicId`](../../docs/core_catalog/bindings/video.lm2#L1184)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK       success
  HANTRO_NOK      invalid stream data

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdCheckIdrPicId`](../../docs/core_catalog/bindings/video.lm2#L1184):**

  ```lm2
  video\h264bsd\h264bsdCheckIdrPicId(input_pStrmData input_maxFrameNum input_nalUnitType input_idrPicId)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdCheckIdrPicId

  Functional description:
  Peek value of idr_pic_id from the slice header. Function does not
  modify current stream positions but copies the stream data
  structure to tmp structure which is used while accessing stream
  data.

  Inputs:
  pStrmData       pointer to stream data structure
  maxFrameNum     max frame number from active SPS
  nalUnitType     type of the current NAL unit

  Outputs:
  idrPicId        value is stored here

  </details>

  **C implementation:** [h264bsd_slice_header.c:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-866)

  Source: [h264bsd_slice_header.c:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-842) · [h264bsd_slice_header.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.h&lang=en#line-148) · [LMX adapter: video.lm2:1170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1170)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_6db9ea50442da3cf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCheckPicOrderCntLsb`](../../docs/core_catalog/bindings/video.lm2#L960)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK       success
  HANTRO_NOK      invalid stream data

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdCheckPicOrderCntLsb`](../../docs/core_catalog/bindings/video.lm2#L960):**

  ```lm2
  video\h264bsd\h264bsdCheckPicOrderCntLsb(input_pStrmData input_pSeqParamSet input_nalUnitType input_picOrderCntLsb)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdCheckPicOrderCntLsb

  Functional description:
  Peek value of pic_order_cnt_lsb from the slice header. Function
  does not modify current stream positions but copies the stream
  data structure to tmp structure which is used while accessing
  stream data.

  Inputs:
  pStrmData       pointer to stream data structure
  pSeqParamSet    pointer to active SPS
  nalUnitType     type of the current NAL unit

  Outputs:
  picOrderCntLsb  value is stored here

  </details>

  **C implementation:** [h264bsd_slice_header.c:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-951)

  Source: [h264bsd_slice_header.c:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-927) · [h264bsd_slice_header.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.h&lang=en#line-154) · [LMX adapter: video.lm2:946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-946)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_e9dd66b725dd4ab7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCheckPpsId`](../../docs/core_catalog/bindings/video.lm2#L1077)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK       success
  HANTRO_NOK      invalid stream data

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdCheckPpsId`](../../docs/core_catalog/bindings/video.lm2#L1077):**

  ```lm2
  video\h264bsd\h264bsdCheckPpsId(input_pStrmData input_ppsId)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function name: h264bsdCheckPpsId

  Functional description:
  Peek value of pic_parameter_set_id from the slice header. Function
  does not modify current stream positions but copies the stream
  data structure to tmp structure which is used while accessing
  stream data.

  Inputs:
  pStrmData       pointer to stream data structure

  Outputs:
  picParamSetId   value is stored here

  </details>

  **C implementation:** [h264bsd_slice_header.c:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-731)

  Source: [h264bsd_slice_header.c:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-709) · [h264bsd_slice_header.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.h&lang=en#line-141) · [LMX adapter: video.lm2:1067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1067)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_cf139f0a061b16fd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCheckPriorPicsFlag`](../../docs/core_catalog/bindings/video.lm2#L1221)

  lint -e715 disable lint info nalUnitType not referenced

  **Call shape [`h264bsdCheckPriorPicsFlag`](../../docs/core_catalog/bindings/video.lm2#L1221):**

  ```lm2
  video\h264bsd\h264bsdCheckPriorPicsFlag(input_noOutputOfPriorPicsFlag input_pStrmData input_pSeqParamSet input_pPicParamSet input_nalUnitType)
  ```

  **C implementation:** [h264bsd_slice_header.c:1400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-1400)

  Source: [h264bsd_slice_header.c:1399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-1399) · [h264bsd_slice_header.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.h&lang=en#line-180) · [LMX adapter: video.lm2:1206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1206)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_fefd7a42662d0e33).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCheckRedundantPicCnt`](../../docs/core_catalog/bindings/video.lm2#L1003)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK       success
  HANTRO_NOK      invalid stream data

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdCheckRedundantPicCnt`](../../docs/core_catalog/bindings/video.lm2#L1003):**

  ```lm2
  video\h264bsd\h264bsdCheckRedundantPicCnt(input_pStrmData input_pSeqParamSet input_pPicParamSet input_nalUnitType input_redundantPicCnt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdCheckRedundantPicCnt

  Functional description:
  Peek value of redundant_pic_cnt from the slice header. Function
  does not modify current stream positions but copies the stream
  data structure to tmp structure which is used while accessing
  stream data.

  Inputs:
  pStrmData       pointer to stream data structure
  pSeqParamSet    pointer to active SPS
  pPicParamSet    pointer to active PPS
  nalUnitType     type of the current NAL unit

  Outputs:
  redundantPicCnt value is stored here

  </details>

  **C implementation:** [h264bsd_slice_header.c:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-1262)

  Source: [h264bsd_slice_header.c:1237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-1237) · [h264bsd_slice_header.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.h&lang=en#line-173) · [LMX adapter: video.lm2:987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-987)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_7b562c93a5e8138e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdClearMbLayer`](../../docs/core_catalog/bindings/video.lm2#L386)

  **Call shape [`h264bsdClearMbLayer`](../../docs/core_catalog/bindings/video.lm2#L386):**

  ```lm2
  video\h264bsd\h264bsdClearMbLayer(input_pMbLayer input_size)
  ```

  Source: [h264bsd_macroblock_layer.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.h&lang=en#line-208) · [LMX adapter: video.lm2:379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_6088d056e53aaeea).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCompareSeqParamSets`](../../docs/core_catalog/bindings/video.lm2#L1764)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdCompareSeqParamSets`](../../docs/core_catalog/bindings/video.lm2#L1764):**

  ```lm2
  video\h264bsd\h264bsdCompareSeqParamSets(input_pSps1 input_pSps2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function name: h264bsdCompareSeqParamSets

  Functional description:
  Compare two sequence parameter sets.

  Inputs:
  pSps1   pointer to a sequence parameter set
  pSps2   pointer to another sequence parameter set

  Outputs:
  0       sequence parameter sets are equal
  1       otherwise

  ------------------------------------------------------------------------------

  </details>

  **C implementation:** [h264bsd_seq_param_set.c:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_seq_param_set.c&lang=en#line-509)

  Source: [h264bsd_seq_param_set.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_seq_param_set.c&lang=en#line-492) · [h264bsd_seq_param_set.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_seq_param_set.h&lang=en#line-84) · [LMX adapter: video.lm2:1756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1756)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_6bc174804c2ab2a4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdComputeSliceGroupMap`](../../docs/core_catalog/bindings/video.lm2#L782)

  ------------------------------------------------------------------------------

  **Result:** none

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdComputeSliceGroupMap`](../../docs/core_catalog/bindings/video.lm2#L782):**

  ```lm2
  video\h264bsd\h264bsdComputeSliceGroupMap(input_pStorage input_sliceGroupChangeCycle)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdComputeSliceGroupMap

  Functional description:
  Compute slice group map. Just call h264bsdDecodeSliceGroupMap with
  appropriate parameters.

  Inputs:
  pStorage                pointer to storage structure
  sliceGroupChangeCycle

  Outputs:
  none

  </details>

  **C implementation:** [h264bsd_storage.c:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-576)

  Source: [h264bsd_storage.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-556) · [h264bsd_storage.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.h&lang=en#line-165) · [LMX adapter: video.lm2:774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-774)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_c7d4a661db36e98d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdConceal`](../../docs/core_catalog/bindings/video.lm2#L597)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdConceal`](../../docs/core_catalog/bindings/video.lm2#L597):**

  ```lm2
  video\h264bsd\h264bsdConceal(input_pStorage input_currImage input_sliceType)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function name: h264bsdConceal

  Functional description:
  Perform error concealment for a picture. Two types of concealment
  is performed based on sliceType:
  1) copy from previous picture for P-slices.
  2) concealment from neighbour pixels for I-slices

  I-type concealment is based on ideas presented by Jarno Tulkki.
  The concealment algorithm determines frequency domain coefficients
  from the neighbour pixels, applies integer transform (the same
  transform used in the residual processing) and uses the results as
  pixel values for concealed macroblocks. Transform produces 4x4
  array and one pixel value has to be used for 4x4 luma blocks and
  2x2 chroma blocks.

  Similar concealment is performed for whole picture (the choise
  of the type is based on last successfully decoded slice header of
  the picture but it is handled by the calling function). It is
  acknowledged that this may result in wrong type of concealment
  when a picture contains both types of slices. However,
  determination of slice type macroblock-by-macroblock cannot
  be done due to the fact that it is impossible to know to which
  slice each corrupted (not successfully decoded) macroblock
  belongs.

  The error concealment is started by searching the first propoerly
  decoded macroblock and concealing the row containing the macroblock
  in question. After that all macroblocks above the row in question
  are concealed. Finally concealment of rows below is performed.
  The order of concealment for 4x4 picture where macroblock 9 is the
  first properly decoded one is as follows (properly decoded
  macroblocks marked with 'x', numbers indicating the order of
  concealment):

  4  6  8 10
  3  5  7  9
  1  x  x  2
  11 12 13 14

  If all macroblocks of the picture are lost, the concealment is
  copy of previous picture for P-type and setting the image to
  constant gray (pixel value 128) for I-type.

  Concealment sets quantization parameter of the concealed
  macroblocks to value 40 and macroblock type to intra to enable
  deblocking filter to smooth the edges of the concealed areas.

  Inputs:
  pStorage        pointer to storage structure
  currImage       pointer to current image structure
  sliceType       type of the slice

  Outputs:
  currImage       concealed macroblocks will be written here

  </details>

  **C implementation:** [h264bsd_conceal.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_conceal.c&lang=en#line-124)

  Source: [h264bsd_conceal.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_conceal.c&lang=en#line-61) · [h264bsd_conceal.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_conceal.h&lang=en#line-52) · [LMX adapter: video.lm2:586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-586)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_01075c0dd3ed3069).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCountLeadingZeros`](../../docs/core_catalog/bindings/video.lm2#L2068)

  ------------------------------------------------------------------------------

  **Result:** number of leading zeros in the code word

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdCountLeadingZeros`](../../docs/core_catalog/bindings/video.lm2#L2068):**

  ```lm2
  video\h264bsd\h264bsdCountLeadingZeros(input_value input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  5.1  Function: h264bsdCountLeadingZeros

  Functional description:
  Count leading zeros in a code word. Code word is assumed to be
  right-aligned, last bit of the code word in the lsb of the value.

  Inputs:
  value   code word
  length  number of bits in the code word

  Outputs:
  none

  </details>

  **C implementation:** [h264bsd_util.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=en#line-81)

  Source: [h264bsd_util.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=en#line-61) · [h264bsd_util.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.h&lang=en#line-166) · [LMX adapter: video.lm2:2058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2058)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_d95083c99fbd0633).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdFillBlock`](../../docs/core_catalog/bindings/video.lm2#L1427)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdFillBlock`](../../docs/core_catalog/bindings/video.lm2#L1427):**

  ```lm2
  video\h264bsd\h264bsdFillBlock(input_ref input_fill input_x0 input_y0 input_width input_height input_blockWidth input_blockHeight input_fillScanLength)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdFillBlock

  Functional description:
  This function gets a block of reference pels. It determines whether
  overfilling is needed or not and repeatedly calls an appropriate
  function (by using a function pointer) that fills one row the block.
  Inputs:
  ref               pointer to reference frame
  x0                x-coordinate for block
  y0                y-coordinate for block
  width             width of reference frame
  height            height of reference frame
  blockWidth        width of block
  blockHeight       height of block
  fillScanLength    length of a line in output array (pixels)
  Outputs:
  fill              pointer to array where output block is written

  ------------------------------------------------------------------------------

  </details>

  **C implementation:** [h264bsd_reconstruct.c:2244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-2244)

  Source: [h264bsd_reconstruct.c:2222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-2222) · [h264bsd_reconstruct.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-72) · [LMX adapter: video.lm2:1406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1406)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_7a04e6c7054e3e58).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_reconstruct.h:72 (h264bsd: h264bsdFillBlock)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-72) · [LMX adapter: video.lm2:1406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1406)

- [`video\h264bsdFillRow7`](../../docs/core_catalog/bindings/video.lm2#L1301)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdFillRow7`](../../docs/core_catalog/bindings/video.lm2#L1301):**

  ```lm2
  video\h264bsd\h264bsdFillRow7(input_ref input_fill input_left input_center input_right)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdFillRow7

  Functional description:
  This function gets a row of reference pels when horizontal coordinate
  is partly negative or partly greater than reference picture width
  (overfilling some pels on left and/or right edge).
  Inputs:
  ref       pointer to reference samples
  left      amount of pixels to overfill on left-edge
  center    amount of pixels to copy
  right     amount of pixels to overfill on right-edge
  Outputs:
  fill      pointer where samples are stored

  ------------------------------------------------------------------------------

  </details>

  **C implementation:** [h264bsd_reconstruct.c:2192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-2192)

  Source: [h264bsd_reconstruct.c:2174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-2174) · [h264bsd_reconstruct.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-203) · [LMX adapter: video.lm2:1288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1288)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_69a14b56f2011420).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_reconstruct.h:203 (h264bsd: h264bsdFillRow7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-203) · [LMX adapter: video.lm2:1288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1288)

- [`video\h264bsdFlushDpb`](../../docs/core_catalog/bindings/video.lm2#L1723)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdFlushDpb`](../../docs/core_catalog/bindings/video.lm2#L1723):**

  ```lm2
  video\h264bsd\h264bsdFlushDpb(input_dpb)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdFlushDpb

  Functional description:
  Function to flush the DPB. Function puts all pictures needed for
  display into the output buffer. This function shall be called in
  the end of the stream to obtain pictures buffered for display
  re-ordering purposes.

  ------------------------------------------------------------------------------

  </details>

  **C implementation:** [h264bsd_dpb.c:1501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-1501)

  Source: [h264bsd_dpb.c:1489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-1489) · [h264bsd_dpb.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-145) · [LMX adapter: video.lm2:1718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1718)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_acc63da2101fb572).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_dpb.h:145 (h264bsd: h264bsdFlushDpb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-145) · [LMX adapter: video.lm2:1718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1718)

- [`video\h264bsdFreeDpb`](../../docs/core_catalog/bindings/video.lm2#L1729)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdFreeDpb`](../../docs/core_catalog/bindings/video.lm2#L1729):**

  ```lm2
  video\h264bsd\h264bsdFreeDpb(input_dpb)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdFreeDpb

  Functional description:
  Function to free memories reserved for the DPB.

  ------------------------------------------------------------------------------

  </details>

  **C implementation:** [h264bsd_dpb.c:1524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-1524)

  Source: [h264bsd_dpb.c:1515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-1515) · [h264bsd_dpb.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-147) · [LMX adapter: video.lm2:1718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1718)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_6c972a1f804afe88).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_dpb.h:147 (h264bsd: h264bsdFreeDpb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-147) · [LMX adapter: video.lm2:1718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1718)

- [`video\h264bsdGetNeighbourMb`](../../docs/core_catalog/bindings/video.lm2#L401)

  ------------------------------------------------------------------------------

  **Result:** pointer to neighbour macroblock
  NULL if not available

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdGetNeighbourMb`](../../docs/core_catalog/bindings/video.lm2#L401):**

  ```lm2
  video\h264bsd\h264bsdGetNeighbourMb(input_pMb input_neighbour)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdGetNeighbourMb

  Functional description:
  Get pointer to neighbour macroblock.

  Inputs:
  pMb         pointer to macroblock structure of the macroblock
  whose neighbour is wanted
  neighbour   indicates which neighbour is wanted

  Outputs:
  none

  </details>

  **C implementation:** [h264bsd_neighbour.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=en#line-199)

  Source: [h264bsd_neighbour.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=en#line-178) · [h264bsd_neighbour.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.h&lang=en#line-69) · [LMX adapter: video.lm2:391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-391)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_fdbe85514e459fad).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdGetNeighbourPels`](../../docs/core_catalog/bindings/video.lm2#L344)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdGetNeighbourPels`](../../docs/core_catalog/bindings/video.lm2#L344):**

  ```lm2
  video\h264bsd\h264bsdGetNeighbourPels(input_image input_above input_left input_mbNum)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdGetNeighbourPels

  Functional description:
  Get pixel values from neighbouring macroblocks into 'above'
  and 'left' arrays.

  ------------------------------------------------------------------------------

  </details>

  **C implementation:** [h264bsd_intra_prediction.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=en#line-545)

  Source: [h264bsd_intra_prediction.c:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=en#line-535) · [h264bsd_intra_prediction.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.h&lang=en#line-64) · [LMX adapter: video.lm2:333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-333)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_687c36def289e346).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdGetRefPicData`](../../docs/core_catalog/bindings/video.lm2#L210)

  ------------------------------------------------------------------------------

  **Result:** pointer to desired reference picture data
  NULL if invalid index or non-existing picture referred

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdGetRefPicData`](../../docs/core_catalog/bindings/video.lm2#L210):**

  ```lm2
  video\h264bsd\h264bsdGetRefPicData(input_dpb input_index)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdGetRefPicData

  Functional description:
  Function to get reference picture data from the reference picture
  list

  </details>

  **C implementation:** [h264bsd_dpb.c:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-847)

  Source: [h264bsd_dpb.c:833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-833) · [h264bsd_dpb.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-122) · [LMX adapter: video.lm2:200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-200)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_dfcb44ba833de815).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_dpb.h:122 (h264bsd: h264bsdGetRefPicData)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-122) · [LMX adapter: video.lm2:200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-200)

- [`video\h264bsdInitDpb`](../../docs/core_catalog/bindings/video.lm2#L253)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK       success
  MEMORY_ALLOCATION_ERROR if memory allocation failed

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdInitDpb`](../../docs/core_catalog/bindings/video.lm2#L253):**

  ```lm2
  video\h264bsd\h264bsdInitDpb(input_dpb input_picSizeInMbs input_dpbSize input_numRefFrames input_maxFrameNum input_noReordering)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdInitDpb

  Functional description:
  Function to initialize DPB. Reserves memories for the buffer,
  reference picture list and output buffer. dpbSize indicates
  the maximum DPB size indicated by the levelIdc in the stream.
  If noReordering flag is FALSE the DPB stores dpbSize pictures
  for display reordering purposes. On the other hand, if the
  flag is TRUE the DPB only stores maxRefFrames reference pictures
  and outputs all the pictures immediately.

  Inputs:
  picSizeInMbs    picture size in macroblocks
  dpbSize         size of the DPB (number of pictures)
  maxRefFrames    max number of reference frames
  maxFrameNum     max frame number
  noReordering    flag to indicate that DPB does not have to
  prepare to reorder frames for display

  Outputs:
  dpb             pointer to dpb data storage

  </details>

  **C implementation:** [h264bsd_dpb.c:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-981)

  Source: [h264bsd_dpb.c:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-951) · [h264bsd_dpb.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-102) · [LMX adapter: video.lm2:235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-235)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_ad7b814ea506c5d5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_dpb.h:102 (h264bsd: h264bsdInitDpb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-102) · [LMX adapter: video.lm2:235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-235)

- [`video\h264bsdInitMbNeighbours`](../../docs/core_catalog/bindings/video.lm2#L563)

  ------------------------------------------------------------------------------

  **Result:** none

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdInitMbNeighbours`](../../docs/core_catalog/bindings/video.lm2#L563):**

  ```lm2
  video\h264bsd\h264bsdInitMbNeighbours(input_pMbStorage input_picWidth input_picSizeInMbs)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdInitMbNeighbours

  Functional description:
  Initialize macroblock neighbours. Function sets neighbour
  macroblock pointers in macroblock structures to point to
  macroblocks on the left, above, above-right and above-left.
  Pointers are set NULL if the neighbour does not fit into the
  picture.

  Inputs:
  picWidth        width of the picture in macroblocks
  picSizeInMbs    no need to clarify

  Outputs:
  pMbStorage      neighbour pointers of each mbStorage structure
  stored here

  </details>

  **C implementation:** [h264bsd_neighbour.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=en#line-128)

  Source: [h264bsd_neighbour.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=en#line-104) · [h264bsd_neighbour.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.h&lang=en#line-66) · [LMX adapter: video.lm2:553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-553)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_22238c7504f53c6d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdInitRefPicList`](../../docs/core_catalog/bindings/video.lm2#L1736)

  ------------------------------------------------------------------------------

  **Result:** none

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdInitRefPicList`](../../docs/core_catalog/bindings/video.lm2#L1736):**

  ```lm2
  video\h264bsd\h264bsdInitRefPicList(input_dpb)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdInitRefPicList

  Functional description:
  Function to initialize reference picture list. Function just
  sets pointers in the list according to pictures in the buffer.
  The buffer is assumed to contain pictures sorted according to
  what the H.264 standard says about initial reference picture list.

  Inputs:
  dpb     pointer to dpb data structure

  Outputs:
  dpb     'list' field initialized

  </details>

  **C implementation:** [h264bsd_dpb.c:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-1105)

  Source: [h264bsd_dpb.c:1084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-1084) · [h264bsd_dpb.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-118) · [LMX adapter: video.lm2:1718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1718)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_72a3187b4728ae36).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_dpb.h:118 (h264bsd: h264bsdInitRefPicList)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-118) · [LMX adapter: video.lm2:1718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1718)

- [`video\h264bsdInitStorage`](../../docs/core_catalog/bindings/video.lm2#L1858)

  ------------------------------------------------------------------------------

  **Result:** none

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdInitStorage`](../../docs/core_catalog/bindings/video.lm2#L1858):**

  ```lm2
  video\h264bsd\h264bsdInitStorage(input_pStorage)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function name: h264bsdInitStorage

  Functional description:
  Initialize storage structure. Sets contents of the storage to '0'
  except for the active parameter set ids, which are initialized
  to invalid values.

  Inputs:

  Outputs:
  pStorage    initialized data stored here

  </details>

  **C implementation:** [h264bsd_storage.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-87)

  Source: [h264bsd_storage.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-68) · [h264bsd_storage.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.h&lang=en#line-158) · [LMX adapter: video.lm2:1839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1839)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_43ea02b036cd194e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdInterPrediction`](../../docs/core_catalog/bindings/video.lm2#L425)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK     success
  HANTRO_NOK    error in motion vector prediction

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdInterPrediction`](../../docs/core_catalog/bindings/video.lm2#L425):**

  ```lm2
  video\h264bsd\h264bsdInterPrediction(input_pMb input_pMbLayer input_dpb input_mbNum input_image input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdInterPrediction

  Functional description:
  Processes one inter macroblock. Performs motion vector prediction
  and reconstructs prediction macroblock. Writes the final macroblock
  (prediction + residual) into the output image (currImage)

  Inputs:
  pMb           pointer to macroblock specific information
  pMbLayer      pointer to current macroblock data from stream
  dpb           pointer to decoded picture buffer
  mbNum         current macroblock number
  currImage     pointer to output image
  data          pointer where predicted macroblock will be stored

  Outputs:
  pMb           structure is updated with current macroblock
  currImage     current macroblock is written into image
  data          prediction is stored here

  </details>

  **C implementation — source variants:** [h264bsd_inter_prediction.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_inter_prediction.c&lang=en#line-198) · [h264bsd_inter_prediction.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_inter_prediction.c&lang=en#line-361)

  Source: [h264bsd_inter_prediction.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_inter_prediction.c&lang=en#line-171) · [h264bsd_inter_prediction.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_inter_prediction.h&lang=en#line-53) · [LMX adapter: video.lm2:406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-406)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_28e37bd1f0987b97).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdInterpolateChromaHor`](../../docs/core_catalog/bindings/video.lm2#L1377)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdInterpolateChromaHor`](../../docs/core_catalog/bindings/video.lm2#L1377):**

  ```lm2
  video\h264bsd\h264bsdInterpolateChromaHor(input_pRef input_predPartChroma input_x0 input_y0 input_width input_height input_xFrac input_chromaPartWidth input_chromaPartHeight)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdInterpolateChromaHor

  Functional description:
  This function performs chroma interpolation in horizontal direction. Overfilling is done only if needed.

  Reference image (pRef) is
  read at correct position and the predicted part is written to
  macroblock's chrominance (predPartChroma)
  Inputs:
  pRef              pointer to reference frame Cb top-left corner
  x0                integer x-coordinate for prediction
  y0                integer y-coordinate for prediction
  width             width of the reference frame chrominance in pixels
  height            height of the reference frame chrominance in pixels
  xFrac             horizontal fraction for prediction in 1/8 pixels
  chromaPartWidth   width of the predicted part in pixels
  chromaPartHeight  height of the predicted part in pixels
  Outputs:
  predPartChroma    pointer where predicted part is written

  ------------------------------------------------------------------------------

  </details>

  **C implementation:** [h264bsd_reconstruct.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-109)

  Source: [h264bsd_reconstruct.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-86) · [h264bsd_reconstruct.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-83) · [LMX adapter: video.lm2:1356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1356)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_292820b9aef5ab22).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_reconstruct.h:83 (h264bsd: h264bsdInterpolateChromaHor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-83) · [LMX adapter: video.lm2:1356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1356)

- [`video\h264bsdInterpolateChromaHorVer`](../../docs/core_catalog/bindings/video.lm2#L1553)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdInterpolateChromaHorVer`](../../docs/core_catalog/bindings/video.lm2#L1553):**

  ```lm2
  video\h264bsd\h264bsdInterpolateChromaHorVer(input_ref input_predPartChroma input_x0 input_y0 input_width input_height input_xFrac input_yFrac input_chromaPartWidth input_chromaPartHeight)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdInterpolateChromaHorVer

  Functional description:
  This function performs chroma interpolation in horizontal and
  vertical direction. Overfilling is done only if needed. Reference
  image (ref) is read at correct position and the predicted part
  is written to macroblock's chrominance (predPartChroma)

  ------------------------------------------------------------------------------

  </details>

  **C implementation:** [h264bsd_reconstruct.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-301)

  Source: [h264bsd_reconstruct.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-289) · [h264bsd_reconstruct.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-105) · [LMX adapter: video.lm2:1530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1530)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_8a07b90eb85010f2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_reconstruct.h:105 (h264bsd: h264bsdInterpolateChromaHorVer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-105) · [LMX adapter: video.lm2:1530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1530)

- [`video\h264bsdInterpolateChromaVer`](../../docs/core_catalog/bindings/video.lm2#L1402)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdInterpolateChromaVer`](../../docs/core_catalog/bindings/video.lm2#L1402):**

  ```lm2
  video\h264bsd\h264bsdInterpolateChromaVer(input_pRef input_predPartChroma input_x0 input_y0 input_width input_height input_yFrac input_chromaPartWidth input_chromaPartHeight)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdInterpolateChromaVer

  Functional description:
  This function performs chroma interpolation in vertical direction.
  Overfilling is done only if needed. Reference image (pRef) is
  read at correct position and the predicted part is written to
  macroblock's chrominance (predPartChroma)

  ------------------------------------------------------------------------------

  </details>

  **C implementation:** [h264bsd_reconstruct.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-205)

  Source: [h264bsd_reconstruct.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-193) · [h264bsd_reconstruct.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-94) · [LMX adapter: video.lm2:1381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1381)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_abc96977cdd27008).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_reconstruct.h:94 (h264bsd: h264bsdInterpolateChromaVer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-94) · [LMX adapter: video.lm2:1381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1381)

- [`video\h264bsdInterpolateHorHalf`](../../docs/core_catalog/bindings/video.lm2#L1325)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdInterpolateHorHalf`](../../docs/core_catalog/bindings/video.lm2#L1325):**

  ```lm2
  video\h264bsd\h264bsdInterpolateHorHalf(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdInterpolateHorHalf

  Functional description:
  Function to perform horizontal interpolation of pixel position 'b'
  for a block. Overfilling is done only if needed. Reference
  image (ref) is read at correct position and the predicted part
  is written to macroblock array (mb)

  ------------------------------------------------------------------------------

  </details>

  **C implementation:** [h264bsd_reconstruct.c:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-742)

  Source: [h264bsd_reconstruct.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-730) · [h264bsd_reconstruct.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-138) · [LMX adapter: video.lm2:1306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1306)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_329ffed4f5c73b8b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_reconstruct.h:138 (h264bsd: h264bsdInterpolateHorHalf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-138) · [LMX adapter: video.lm2:1306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1306)

- [`video\h264bsdInterpolateHorQuarter`](../../docs/core_catalog/bindings/video.lm2#L1451)

  **Call shape [`h264bsdInterpolateHorQuarter`](../../docs/core_catalog/bindings/video.lm2#L1451):**

  ```lm2
  video\h264bsd\h264bsdInterpolateHorQuarter(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight input_horOffset)
  ```

  **C implementation:** [h264bsd_reconstruct.c:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-865)

  Source: [h264bsd_reconstruct.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-148) · [LMX adapter: video.lm2:1431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1431)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_df782ee064db3416).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_reconstruct.h:148 (h264bsd: h264bsdInterpolateHorQuarter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-148) · [LMX adapter: video.lm2:1431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1431)

- [`video\h264bsdInterpolateHorVerQuarter`](../../docs/core_catalog/bindings/video.lm2#L1488)

  **Call shape [`h264bsdInterpolateHorVerQuarter`](../../docs/core_catalog/bindings/video.lm2#L1488):**

  ```lm2
  video\h264bsd\h264bsdInterpolateHorVerQuarter(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight input_horVerOffset)
  ```

  **C implementation:** [h264bsd_reconstruct.c:1003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-1003)

  Source: [h264bsd_reconstruct.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-159) · [LMX adapter: video.lm2:1468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1468)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_c8d1cabd6db659b9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_reconstruct.h:159 (h264bsd: h264bsdInterpolateHorVerQuarter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-159) · [LMX adapter: video.lm2:1468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1468)

- [`video\h264bsdInterpolateMidHalf`](../../docs/core_catalog/bindings/video.lm2#L1338)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdInterpolateMidHalf`](../../docs/core_catalog/bindings/video.lm2#L1338):**

  ```lm2
  video\h264bsd\h264bsdInterpolateMidHalf(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdInterpolateMidHalf

  Functional description:
  Function to perform horizontal and vertical interpolation of pixel
  position 'j' for a block. Overfilling is done only if needed.
  Reference image (ref) is read at correct position and the predicted
  part is written to macroblock array (mb)

  ------------------------------------------------------------------------------

  </details>

  **C implementation:** [h264bsd_reconstruct.c:1209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-1209)

  Source: [h264bsd_reconstruct.c:1197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-1197) · [h264bsd_reconstruct.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-170) · [LMX adapter: video.lm2:1306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1306)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_20e234fad4438fd9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_reconstruct.h:170 (h264bsd: h264bsdInterpolateMidHalf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-170) · [LMX adapter: video.lm2:1306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1306)

- [`video\h264bsdInterpolateMidHorQuarter`](../../docs/core_catalog/bindings/video.lm2#L1464)

  **Call shape [`h264bsdInterpolateMidHorQuarter`](../../docs/core_catalog/bindings/video.lm2#L1464):**

  ```lm2
  video\h264bsd\h264bsdInterpolateMidHorQuarter(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight input_horOffset)
  ```

  **C implementation:** [h264bsd_reconstruct.c:1599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-1599)

  Source: [h264bsd_reconstruct.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-191) · [LMX adapter: video.lm2:1431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1431)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_cfa505135aa089d3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_reconstruct.h:191 (h264bsd: h264bsdInterpolateMidHorQuarter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-191) · [LMX adapter: video.lm2:1431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1431)

- [`video\h264bsdInterpolateMidVerQuarter`](../../docs/core_catalog/bindings/video.lm2#L1512)

  **Call shape [`h264bsdInterpolateMidVerQuarter`](../../docs/core_catalog/bindings/video.lm2#L1512):**

  ```lm2
  video\h264bsd\h264bsdInterpolateMidVerQuarter(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight input_verOffset)
  ```

  **C implementation:** [h264bsd_reconstruct.c:1395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-1395)

  Source: [h264bsd_reconstruct.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-180) · [LMX adapter: video.lm2:1492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1492)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_17d2cec8eb918880).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_reconstruct.h:180 (h264bsd: h264bsdInterpolateMidVerQuarter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-180) · [LMX adapter: video.lm2:1492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1492)

- [`video\h264bsdInterpolateVerHalf`](../../docs/core_catalog/bindings/video.lm2#L1351)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdInterpolateVerHalf`](../../docs/core_catalog/bindings/video.lm2#L1351):**

  ```lm2
  video\h264bsd\h264bsdInterpolateVerHalf(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdInterpolateVerHalf

  Functional description:
  Function to perform vertical interpolation of pixel position 'h'
  for a block. Overfilling is done only if needed. Reference
  image (ref) is read at correct position and the predicted part
  is written to macroblock array (mb)

  ------------------------------------------------------------------------------

  </details>

  **C implementation:** [h264bsd_reconstruct.c:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-490)

  Source: [h264bsd_reconstruct.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-478) · [h264bsd_reconstruct.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-117) · [LMX adapter: video.lm2:1306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1306)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_b712f13b26b16e2b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_reconstruct.h:117 (h264bsd: h264bsdInterpolateVerHalf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-117) · [LMX adapter: video.lm2:1306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1306)

- [`video\h264bsdInterpolateVerQuarter`](../../docs/core_catalog/bindings/video.lm2#L1525)

  **Call shape [`h264bsdInterpolateVerQuarter`](../../docs/core_catalog/bindings/video.lm2#L1525):**

  ```lm2
  video\h264bsd\h264bsdInterpolateVerQuarter(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight input_verOffset)
  ```

  **C implementation:** [h264bsd_reconstruct.c:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-608)

  Source: [h264bsd_reconstruct.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-127) · [LMX adapter: video.lm2:1492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1492)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_ef7fc9fd00a72f6b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_reconstruct.h:127 (h264bsd: h264bsdInterpolateVerQuarter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-127) · [LMX adapter: video.lm2:1492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1492)

- [`video\h264bsdIntra16x16Prediction`](../../docs/core_catalog/bindings/video.lm2#L501)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdIntra16x16Prediction`](../../docs/core_catalog/bindings/video.lm2#L501):**

  ```lm2
  video\h264bsd\h264bsdIntra16x16Prediction(input_pMb input_data input_residual input_above input_left input_constrainedIntraPred)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: Intra16x16Prediction

  Functional description:
  Perform intra 16x16 prediction mode for luma pixels and add
  residual into prediction. The resulting luma pixels are
  stored in macroblock array 'data'.

  ------------------------------------------------------------------------------

  </details>

  **C implementation:** [h264bsd_intra_prediction.c:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=en#line-627)

  Source: [h264bsd_intra_prediction.c:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=en#line-616) · [h264bsd_intra_prediction.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.h&lang=en#line-58) · [LMX adapter: video.lm2:484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-484)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_446275260a8f3a01).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdIntra4x4Prediction`](../../docs/core_catalog/bindings/video.lm2#L548)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdIntra4x4Prediction`](../../docs/core_catalog/bindings/video.lm2#L548):**

  ```lm2
  video\h264bsd\h264bsdIntra4x4Prediction(input_pMb input_data input_mbLayer input_above input_left input_constrainedIntraPred)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: Intra4x4Prediction

  Functional description:
  Perform intra 4x4 prediction for luma pixels and add residual
  into prediction. The resulting luma pixels are stored in
  macroblock array 'data'. The intra 4x4 prediction mode for each
  block is stored in 'pMb' structure.

  ------------------------------------------------------------------------------

  </details>

  **C implementation:** [h264bsd_intra_prediction.c:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=en#line-701)

  Source: [h264bsd_intra_prediction.c:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=en#line-689) · [h264bsd_intra_prediction.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.h&lang=en#line-55) · [LMX adapter: video.lm2:530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-530)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_3ba0fd1fdcdb8fbf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdIntraChromaPrediction`](../../docs/core_catalog/bindings/video.lm2#L525)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdIntraChromaPrediction`](../../docs/core_catalog/bindings/video.lm2#L525):**

  ```lm2
  video\h264bsd\h264bsdIntraChromaPrediction(input_pMb input_data input_residual input_above input_left input_predMode input_constrainedIntraPred)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: IntraChromaPrediction

  Functional description:
  Perform intra prediction for chroma pixels and add residual
  into prediction. The resulting chroma pixels are stored in 'data'.

  ------------------------------------------------------------------------------

  </details>

  **C implementation:** [h264bsd_intra_prediction.c:845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=en#line-845)

  Source: [h264bsd_intra_prediction.c:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=en#line-835) · [h264bsd_intra_prediction.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.h&lang=en#line-61) · [LMX adapter: video.lm2:506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-506)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_4b894d0350c67b9c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdIntraPrediction`](../../docs/core_catalog/bindings/video.lm2#L479)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK     success
  HANTRO_NOK    error in intra prediction

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdIntraPrediction`](../../docs/core_catalog/bindings/video.lm2#L479):**

  ```lm2
  video\h264bsd\h264bsdIntraPrediction(input_pMb input_mbLayer input_image input_mbNum input_constrainedIntraPred input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdIntraPrediction

  Functional description:
  Processes one intra macroblock. Performs intra prediction using
  specified prediction mode. Writes the final macroblock
  (prediction + residual) into the output image (image)

  Inputs:
  pMb           pointer to macroblock specific information
  mbLayer       pointer to current macroblock data from stream
  image         pointer to output image
  mbNum         current macroblock number
  constrainedIntraPred  flag specifying if neighbouring inter
  macroblocks are used in intra prediction
  data          pointer where output macroblock will be stored

  Outputs:
  pMb           structure is updated with current macroblock
  image         current macroblock is written into image
  data          current macroblock is stored here

  </details>

  **C implementation:** [h264bsd_intra_prediction.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=en#line-478)

  Source: [h264bsd_intra_prediction.c:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=en#line-450) · [h264bsd_intra_prediction.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.h&lang=en#line-52) · [LMX adapter: video.lm2:459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-459)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_d905bc8433842a0e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdIsNeighbourAvailable`](../../docs/core_catalog/bindings/video.lm2#L1751)

  ------------------------------------------------------------------------------

  **Result:** TRUE    neighbour is available
  FALSE   neighbour is not available

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdIsNeighbourAvailable`](../../docs/core_catalog/bindings/video.lm2#L1751):**

  ```lm2
  video\h264bsd\h264bsdIsNeighbourAvailable(input_pMb input_pNeighbour)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdIsNeighbourAvailable

  Functional description:
  Check if neighbour macroblock is available. Neighbour macroblock
  is considered available if it is within the picture and belongs
  to the same slice as the current macroblock.

  Inputs:
  pMb         pointer to the current macroblock
  pNeighbour  pointer to the neighbour macroblock

  Outputs:
  none

  </details>

  **C implementation:** [h264bsd_neighbour.c:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=en#line-370)

  Source: [h264bsd_neighbour.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=en#line-348) · [h264bsd_neighbour.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.h&lang=en#line-71) · [LMX adapter: video.lm2:1741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1741)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_4ca6aeee957e07bd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdMarkDecRefPic`](../../docs/core_catalog/bindings/video.lm2#L175)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK   success
  HANTRO_NOK  failure

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdMarkDecRefPic`](../../docs/core_catalog/bindings/video.lm2#L175):**

  ```lm2
  video\h264bsd\h264bsdMarkDecRefPic(input_dpb input_mark input_image input_frameNum input_picOrderCnt input_isIdr input_picId input_numErrMbs)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdMarkDecRefPic

  Functional description:
  Function to perform reference picture marking process. This
  function should be called both for reference and non-reference
  pictures.  Non-reference pictures shall have mark pointer set to
  NULL.

  Inputs:
  dpb         pointer to the DPB data structure
  mark        pointer to reference picture marking commands
  image       pointer to current picture to be placed in the buffer
  frameNum    frame number of the current picture
  picOrderCnt picture order count for the current picture
  isIdr       flag to indicate if the current picture is an
  IDR picture
  currentPicId    identifier for the current picture, from the
  application, stored along with the picture
  numErrMbs       number of concealed macroblocks in the current
  picture, stored along with the picture

  Outputs:
  dpb         'buffer' modified, possible output frames placed into
  'outBuf'

  </details>

  **C implementation:** [h264bsd_dpb.c:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-629)

  Source: [h264bsd_dpb.c:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-596) · [h264bsd_dpb.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-130) · [LMX adapter: video.lm2:151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-151)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_d0a5348bd356ca82).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_dpb.h:130 (h264bsd: h264bsdMarkDecRefPic)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-130) · [LMX adapter: video.lm2:151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-151)

- [`video\h264bsdMarkSliceCorrupted`](../../docs/core_catalog/bindings/video.lm2#L757)

  ------------------------------------------------------------------------------

  **Result:** none

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdMarkSliceCorrupted`](../../docs/core_catalog/bindings/video.lm2#L757):**

  ```lm2
  video\h264bsd\h264bsdMarkSliceCorrupted(input_pStorage input_firstMbInSlice)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  5.3  Function name: h264bsdMarkSliceCorrupted

  Functional description:
  Mark macroblocks of the slice corrupted. If lastMbAddr in the slice
  storage is set -> picWidhtInMbs (or at least 10) macroblocks back
  from  the lastMbAddr are marked corrupted. However, if lastMbAddr
  is not set -> all macroblocks of the slice are marked.

  Inputs:
  pStorage        pointer to storage structure
  firstMbInSlice  address of the first macroblock in the slice, this
  identifies the slice to be marked corrupted

  Outputs:
  pStorage        mbStorage for the corrupted macroblocks updated

  </details>

  **C implementation:** [h264bsd_slice_data.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_data.c&lang=en#line-298)

  Source: [h264bsd_slice_data.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_data.c&lang=en#line-275) · [h264bsd_slice_data.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_data.h&lang=en#line-57) · [LMX adapter: video.lm2:749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-749)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_4def623b1bb73491).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdMbPartPredMode`](../../docs/core_catalog/bindings/video.lm2#L130)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdMbPartPredMode`](../../docs/core_catalog/bindings/video.lm2#L130):**

  ```lm2
  video\h264bsd\h264bsdMbPartPredMode(input_mbType)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdMbPartPredMode

  Functional description:
  Returns the prediction mode of a macroblock type

  ------------------------------------------------------------------------------

  </details>

  **C implementation:** [h264bsd_macroblock_layer.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=en#line-254)

  Source: [h264bsd_macroblock_layer.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=en#line-245) · [h264bsd_macroblock_layer.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.h&lang=en#line-206) · [LMX adapter: video.lm2:124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-124)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_a460881b55ccd7a0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdMoreRbspData`](../../docs/core_catalog/bindings/video.lm2#L1908)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_TRUE    there is more data
  HANTRO_FALSE   no more data

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdMoreRbspData`](../../docs/core_catalog/bindings/video.lm2#L1908):**

  ```lm2
  video\h264bsd\h264bsdMoreRbspData(input_strmData)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  5.3  Function: h264bsdMoreRbspData

  Functional description:
  Check if there is more data in the current RBSP. The standard
  defines this function so that there is more data if
  -more than 8 bits left or
  -last bits are not RBSP trailing bits

  Inputs:
  pStrmData   pointer to stream data structure

  Outputs:
  none

  </details>

  **C implementation:** [h264bsd_util.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=en#line-172)

  Source: [h264bsd_util.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=en#line-150) · [h264bsd_util.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.h&lang=en#line-172) · [LMX adapter: video.lm2:1900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1900)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_2e010c3bc7e85ca7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdNeighbour4x4BlockA`](../../docs/core_catalog/bindings/video.lm2#L2030)

  ------------------------------------------------------------------------------

  **Result:** pointer to neighbour structure

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdNeighbour4x4BlockA`](../../docs/core_catalog/bindings/video.lm2#L2030):**

  ```lm2
  video\h264bsd\h264bsdNeighbour4x4BlockA(input_blockIndex)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdNeighbour4x4BlockA

  Functional description:
  Get left neighbour of the block. Function returns pointer to
  the table defined in the beginning of the file.

  Inputs:
  blockIndex  indicates the block whose neighbours are wanted

  Outputs:

  </details>

  **C implementation:** [h264bsd_neighbour.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=en#line-242)

  Source: [h264bsd_neighbour.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=en#line-224) · [h264bsd_neighbour.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.h&lang=en#line-73) · [LMX adapter: video.lm2:2022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2022)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_7077fa7d821a036d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdNeighbour4x4BlockB`](../../docs/core_catalog/bindings/video.lm2#L2038)

  ------------------------------------------------------------------------------

  **Result:** pointer to neighbour structure

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdNeighbour4x4BlockB`](../../docs/core_catalog/bindings/video.lm2#L2038):**

  ```lm2
  video\h264bsd\h264bsdNeighbour4x4BlockB(input_blockIndex)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdNeighbour4x4BlockB

  Functional description:
  Get above neighbour of the block. Function returns pointer to
  the table defined in the beginning of the file.

  Inputs:
  blockIndex  indicates the block whose neighbours are wanted

  Outputs:

  </details>

  **C implementation:** [h264bsd_neighbour.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=en#line-273)

  Source: [h264bsd_neighbour.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=en#line-255) · [h264bsd_neighbour.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.h&lang=en#line-74) · [LMX adapter: video.lm2:2022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2022)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_441e5a3b61c0859f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdNeighbour4x4BlockC`](../../docs/core_catalog/bindings/video.lm2#L2046)

  ------------------------------------------------------------------------------

  **Result:** pointer to neighbour structure

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdNeighbour4x4BlockC`](../../docs/core_catalog/bindings/video.lm2#L2046):**

  ```lm2
  video\h264bsd\h264bsdNeighbour4x4BlockC(input_blockIndex)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdNeighbour4x4BlockC

  Functional description:
  Get above-right  neighbour of the block. Function returns pointer
  to the table defined in the beginning of the file.

  Inputs:
  blockIndex  indicates the block whose neighbours are wanted

  Outputs:

  </details>

  **C implementation:** [h264bsd_neighbour.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=en#line-304)

  Source: [h264bsd_neighbour.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=en#line-286) · [h264bsd_neighbour.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.h&lang=en#line-75) · [LMX adapter: video.lm2:2022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2022)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_da7708e07403da08).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdNeighbour4x4BlockD`](../../docs/core_catalog/bindings/video.lm2#L2054)

  ------------------------------------------------------------------------------

  **Result:** pointer to neighbour structure

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdNeighbour4x4BlockD`](../../docs/core_catalog/bindings/video.lm2#L2054):**

  ```lm2
  video\h264bsd\h264bsdNeighbour4x4BlockD(input_blockIndex)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdNeighbour4x4BlockD

  Functional description:
  Get above-left neighbour of the block. Function returns pointer to
  the table defined in the beginning of the file.

  Inputs:
  blockIndex  indicates the block whose neighbours are wanted

  Outputs:

  </details>

  **C implementation:** [h264bsd_neighbour.c:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=en#line-335)

  Source: [h264bsd_neighbour.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=en#line-317) · [h264bsd_neighbour.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.h&lang=en#line-76) · [LMX adapter: video.lm2:2022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2022)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_7d5e1c50547e4214).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdNextMbAddress`](../../docs/core_catalog/bindings/video.lm2#L1257)

  ------------------------------------------------------------------------------

  **Result:** address of the next macroblock
  0   if none of the following macroblocks belong to same slice
  group as currMbAddr

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdNextMbAddress`](../../docs/core_catalog/bindings/video.lm2#L1257):**

  ```lm2
  video\h264bsd\h264bsdNextMbAddress(input_pSliceGroupMap input_picSizeInMbs input_currMbAddr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  5.4  Function: h264bsdNextMbAddress

  Functional description:
  Get address of the next macroblock in the current slice group.

  Inputs:
  pSliceGroupMap      slice group for each macroblock
  picSizeInMbs        size of the picture
  currMbAddr          where to start

  Outputs:
  none

  </details>

  **C implementation:** [h264bsd_util.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=en#line-219)

  Source: [h264bsd_util.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=en#line-197) · [h264bsd_util.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.h&lang=en#line-174) · [LMX adapter: video.lm2:1245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1245)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_5126d8296006af97).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdNumMbPart`](../../docs/core_catalog/bindings/video.lm2#L140)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdNumMbPart`](../../docs/core_catalog/bindings/video.lm2#L140):**

  ```lm2
  video\h264bsd\h264bsdNumMbPart(input_mbType)
  ```

  <a id="worked-capi_8c122af9a1d95035"></a>
  **LMX example · `h264bsdNumMbPart`**

  Collect the inputs of `h264bsdNumMbPart` in one method description.

  ```lm2
  ReadH264bsdNumMbPart:
      video\h264bsd\mbType_e: mbType
      return: video\h264bsd\u32
      run:
          return: video\h264bsd\h264bsdNumMbPart(mbType)
  ```

  Calling `run` yields a `u32` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdNumMbPart

  Functional description:
  Returns the amount of macroblock partitions in a macroblock type

  ------------------------------------------------------------------------------

  </details>

  **C implementation:** [h264bsd_macroblock_layer.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=en#line-282)

  Source: [h264bsd_macroblock_layer.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=en#line-273) · [h264bsd_macroblock_layer.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.h&lang=en#line-195) · [LMX adapter: video.lm2:134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-134)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_8c122af9a1d95035).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdNumSubMbPart`](../../docs/core_catalog/bindings/video.lm2#L2007)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdNumSubMbPart`](../../docs/core_catalog/bindings/video.lm2#L2007):**

  ```lm2
  video\h264bsd\h264bsdNumSubMbPart(input_subMbType)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdNumSubMbPart

  Functional description:
  Returns the amount of sub-partitions in a sub-macroblock type

  ------------------------------------------------------------------------------

  </details>

  **C implementation:** [h264bsd_macroblock_layer.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=en#line-318)

  Source: [h264bsd_macroblock_layer.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=en#line-309) · [h264bsd_macroblock_layer.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.h&lang=en#line-196) · [LMX adapter: video.lm2:2001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2001)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_4d9d9dcc53e87aab).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdPredModeIntra16x16`](../../docs/core_catalog/bindings/video.lm2#L146)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdPredModeIntra16x16`](../../docs/core_catalog/bindings/video.lm2#L146):**

  ```lm2
  video\h264bsd\h264bsdPredModeIntra16x16(input_mbType)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdPredModeIntra16x16

  Functional description:
  Returns the prediction mode for intra 16x16 macroblock.

  ------------------------------------------------------------------------------

  </details>

  **C implementation:** [h264bsd_macroblock_layer.c:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=en#line-919)

  Source: [h264bsd_macroblock_layer.c:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=en#line-910) · [h264bsd_macroblock_layer.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.h&lang=en#line-204) · [LMX adapter: video.lm2:134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-134)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_dc0ed52d2cdfae7c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdProcessBlock`](../../docs/core_catalog/bindings/video.lm2#L304)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK       success
  HANTRO_NOK      processed data not in valid range [-512, 511]

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdProcessBlock`](../../docs/core_catalog/bindings/video.lm2#L304):**

  ```lm2
  video\h264bsd\h264bsdProcessBlock(input_data input_qp input_skip input_coeffMap)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdProcessBlock

  Functional description:
  Function performs inverse zig-zag scan, inverse scaling and
  inverse transform for a luma or a chroma residual block

  Inputs:
  data            pointer to data to be processed
  qp              quantization parameter
  skip            skip processing of data[0], set to non-zero value
  if dc coeff hanled separately
  coeffMap        16 lsb's indicate which coeffs are non-zero,
  bit 0 (lsb) for coeff 0, bit 1 for coeff 1 etc.

  Outputs:
  data            processed data

  </details>

  **C implementation:** [h264bsd_transform.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_transform.c&lang=en#line-97)

  Source: [h264bsd_transform.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_transform.c&lang=en#line-73) · [h264bsd_transform.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_transform.h&lang=en#line-50) · [LMX adapter: video.lm2:290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-290)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_7601d609de7ec625).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdProcessChromaDc`](../../docs/core_catalog/bindings/video.lm2#L277)

  ------------------------------------------------------------------------------

  **Result:** none

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdProcessChromaDc`](../../docs/core_catalog/bindings/video.lm2#L277):**

  ```lm2
  video\h264bsd\h264bsdProcessChromaDc(input_data input_qp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdProcessChromaDc

  Functional description:
  Function performs inverse transform and inverse scaling for a
  chroma DC coefficients block

  Inputs:
  data            pointer to data to be processed
  qp              quantization parameter

  Outputs:
  data            processed data

  </details>

  **C implementation:** [h264bsd_transform.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_transform.c&lang=en#line-359)

  Source: [h264bsd_transform.c:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_transform.c&lang=en#line-340) · [h264bsd_transform.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_transform.h&lang=en#line-52) · [LMX adapter: video.lm2:269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-269)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_3d41c472e7d9f2f5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdProcessLumaDc`](../../docs/core_catalog/bindings/video.lm2#L285)

  ------------------------------------------------------------------------------

  **Result:** none

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdProcessLumaDc`](../../docs/core_catalog/bindings/video.lm2#L285):**

  ```lm2
  video\h264bsd\h264bsdProcessLumaDc(input_data input_qp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdProcessLumaDc

  Functional description:
  Function performs inverse zig-zag scan, inverse transform and
  inverse scaling for a luma DC coefficients block

  Inputs:
  data            pointer to data to be processed
  qp              quantization parameter

  Outputs:
  data            processed data

  </details>

  **C implementation:** [h264bsd_transform.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_transform.c&lang=en#line-255)

  Source: [h264bsd_transform.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_transform.c&lang=en#line-236) · [h264bsd_transform.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_transform.h&lang=en#line-51) · [LMX adapter: video.lm2:269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-269)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_c41a555846e8967f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdRbspTrailingBits`](../../docs/core_catalog/bindings/video.lm2#L1916)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK      RBSP trailing bits found
  HANTRO_NOK     otherwise

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdRbspTrailingBits`](../../docs/core_catalog/bindings/video.lm2#L1916):**

  ```lm2
  video\h264bsd\h264bsdRbspTrailingBits(input_strmData)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  5.2  Function: h264bsdRbspTrailingBits

  Functional description:
  Check Raw Byte Stream Payload (RBSP) trailing bits, i.e. stuffing.
  Rest of the current byte (whole byte if allready byte aligned)
  in the stream buffer shall contain a '1' bit followed by zero or
  more '0' bits.

  Inputs:
  pStrmData   pointer to stream data structure

  Outputs:
  none

  </details>

  **C implementation:** [h264bsd_util.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=en#line-124)

  Source: [h264bsd_util.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=en#line-102) · [h264bsd_util.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.h&lang=en#line-170) · [LMX adapter: video.lm2:1900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1900)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_caa7d5da9a81d948).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdReorderRefPicList`](../../docs/core_catalog/bindings/video.lm2#L195)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK      success
  HANTRO_NOK     if non-existing pictures referred to in the
  reordering commands

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdReorderRefPicList`](../../docs/core_catalog/bindings/video.lm2#L195):**

  ```lm2
  video\h264bsd\h264bsdReorderRefPicList(input_dpb input_order input_currFrameNum input_numRefIdxActive)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdReorderRefPicList

  Functional description:
  Function to perform reference picture list reordering based on
  reordering commands received in the slice header. See details
  of the process in the H.264 standard.

  Inputs:
  dpb             pointer to dpb storage structure
  order           pointer to reordering commands
  currFrameNum    current frame number
  numRefIdxActive number of active reference indices for current
  picture

  Outputs:
  dpb             'list' field of the structure reordered

  </details>

  **C implementation:** [h264bsd_dpb.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-225)

  Source: [h264bsd_dpb.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-199) · [h264bsd_dpb.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-124) · [LMX adapter: video.lm2:180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-180)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_72f3c6d65475bb8e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_dpb.h:124 (h264bsd: h264bsdReorderRefPicList)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-124) · [LMX adapter: video.lm2:180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-180)

- [`video\h264bsdResetDpb`](../../docs/core_catalog/bindings/video.lm2#L264)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdResetDpb`](../../docs/core_catalog/bindings/video.lm2#L264):**

  ```lm2
  video\h264bsd\h264bsdResetDpb(input_dpb input_picSizeInMbs input_dpbSize input_numRefFrames input_maxFrameNum input_noReordering)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdResetDpb

  Functional description:
  Function to reset DPB. This function should be called when an IDR
  slice (other than the first) activates new sequence parameter set.
  Function calls h264bsdFreeDpb to free old allocated memories and
  h264bsdInitDpb to re-initialize the DPB. Same inputs, outputs and
  returns as for h264bsdInitDpb.

  ------------------------------------------------------------------------------

  </details>

  **C implementation:** [h264bsd_dpb.c:1061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-1061)

  Source: [h264bsd_dpb.c:1048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-1048) · [h264bsd_dpb.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-110) · [LMX adapter: video.lm2:235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-235)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_c1d16e32da79d3d5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_dpb.h:110 (h264bsd: h264bsdResetDpb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-110) · [LMX adapter: video.lm2:235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-235)

- [`video\h264bsdResetStorage`](../../docs/core_catalog/bindings/video.lm2#L1865)

  ------------------------------------------------------------------------------

  **Result:** none

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdResetStorage`](../../docs/core_catalog/bindings/video.lm2#L1865):**

  ```lm2
  video\h264bsd\h264bsdResetStorage(input_pStorage)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdResetStorage

  Functional description:
  Reset contents of the storage. This should be called before
  processing of new image is started.

  Inputs:
  pStorage    pointer to storage structure

  Outputs:
  none

  </details>

  **C implementation:** [h264bsd_storage.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-441)

  Source: [h264bsd_storage.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-421) · [h264bsd_storage.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.h&lang=en#line-159) · [LMX adapter: video.lm2:1839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1839)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_6045a21513f85652).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdStorePicParamSet`](../../docs/core_catalog/bindings/video.lm2#L612)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK                success
  MEMORY_ALLOCATION_ERROR  failure in memory allocation

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdStorePicParamSet`](../../docs/core_catalog/bindings/video.lm2#L612):**

  ```lm2
  video\h264bsd\h264bsdStorePicParamSet(input_pStorage input_pPicParamSet)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdStorePicParamSet

  Functional description:
  Store picture parameter set into the storage. If active PPS is
  overwritten -> check if active SPS changes and if it does -> set
  parameters to force reactivation of parameter sets

  Inputs:
  pStorage        pointer to storage structure
  pPicParamSet    pointer to param set to be stored

  Outputs:
  none

  </details>

  **C implementation:** [h264bsd_storage.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-210)

  Source: [h264bsd_storage.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-188) · [h264bsd_storage.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.h&lang=en#line-163) · [LMX adapter: video.lm2:602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-602)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_4c539e78770fd624).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdStoreSeqParamSet`](../../docs/core_catalog/bindings/video.lm2#L627)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK                success
  MEMORY_ALLOCATION_ERROR  failure in memory allocation

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdStoreSeqParamSet`](../../docs/core_catalog/bindings/video.lm2#L627):**

  ```lm2
  video\h264bsd\h264bsdStoreSeqParamSet(input_pStorage input_pSeqParamSet)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdStoreSeqParamSet

  Functional description:
  Store sequence parameter set into the storage. If active SPS is
  overwritten -> check if contents changes and if it does, set
  parameters to force reactivation of parameter sets

  Inputs:
  pStorage        pointer to storage structure
  pSeqParamSet    pointer to param set to be stored

  Outputs:
  none

  </details>

  **C implementation:** [h264bsd_storage.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-127)

  Source: [h264bsd_storage.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-104) · [h264bsd_storage.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.h&lang=en#line-162) · [LMX adapter: video.lm2:617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-617)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_09fdf163378b50fa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdSubMbPartMode`](../../docs/core_catalog/bindings/video.lm2#L1997)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdSubMbPartMode`](../../docs/core_catalog/bindings/video.lm2#L1997):**

  ```lm2
  video\h264bsd\h264bsdSubMbPartMode(input_subMbType)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdSubMbPartMode

  Functional description:
  Returns the macroblock's sub-partition mode.

  ------------------------------------------------------------------------------

  </details>

  **C implementation:** [h264bsd_macroblock_layer.c:1433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=en#line-1433)

  Source: [h264bsd_macroblock_layer.c:1424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=en#line-1424) · [h264bsd_macroblock_layer.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.h&lang=en#line-198) · [LMX adapter: video.lm2:1991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1991)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_e48290d94100ed56).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdValidParamSets`](../../docs/core_catalog/bindings/video.lm2#L1827)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdValidParamSets`](../../docs/core_catalog/bindings/video.lm2#L1827):**

  ```lm2
  video\h264bsd\h264bsdValidParamSets(input_pStorage)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Function: h264bsdValidParamSets

  Functional description:
  Check if any valid SPS/PPS combination exists in the storage.
  Function tries each PPS in the buffer and checks if corresponding
  SPS exists and calls CheckPps to determine if the PPS conforms
  to image dimensions of the SPS.

  Inputs:
  pStorage    pointer to storage structure

  Outputs:
  HANTRO_OK   there is at least one valid combination
  HANTRO_NOK  no valid combinations found

  ------------------------------------------------------------------------------

  </details>

  **C implementation:** [h264bsd_storage.c:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-863)

  Source: [h264bsd_storage.c:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-843) · [h264bsd_storage.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.h&lang=en#line-174) · [LMX adapter: video.lm2:1769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1769)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_88a711d626c8030a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\nestegg_destroy`](../../docs/core_catalog/bindings/video.lm2#L3028)

  Destroy a nestegg context and free associated memory.

  **Call shape [`nestegg_destroy`](../../docs/core_catalog/bindings/video.lm2#L3028):**

  ```lm2
  video\nestegg\nestegg_destroy(input_context)
  ```

  **C implementation:** [nestegg.c:2755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-2755)

  Source: [nestegg.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-231) · [LMX adapter: video.lm2:3023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3023) · [nestegg.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-233) · [LMX adapter: video.lm2:3023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3023)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_bf627c39be5dfc64).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:233 (nestegg: nestegg_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-233) · [LMX adapter: video.lm2:3023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3023)

- [`video\nestegg_duration`](../../docs/core_catalog/bindings/video.lm2#L2685)

  Query the duration of the media stream in nanoseconds.

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_duration`](../../docs/core_catalog/bindings/video.lm2#L2685):**

  ```lm2
  video\nestegg\nestegg_duration(input_context input_duration)
  ```

  **C implementation:** [nestegg.c:2765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-2765)

  Source: [nestegg.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-235) · [LMX adapter: video.lm2:2676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2676) · [nestegg.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-240) · [LMX adapter: video.lm2:2676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2676)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_bf4e76c6c116bd73).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:240 (nestegg: nestegg_duration)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-240) · [LMX adapter: video.lm2:2676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2676)

- [`video\nestegg_get_cue_point`](../../docs/core_catalog/bindings/video.lm2#L2802)

  Query the start and end offset for a particular cluster.

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_get_cue_point`](../../docs/core_catalog/bindings/video.lm2#L2802):**

  ```lm2
  video\nestegg\nestegg_get_cue_point(input_context input_cluster_num input_max_offset input_start_pos input_end_pos input_tstamp)
  ```

  **C implementation:** [nestegg.c:2803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-2803)

  Source: [nestegg.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-258) · [LMX adapter: video.lm2:2785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2785) · [nestegg.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-268) · [LMX adapter: video.lm2:2785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2785)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_9d7e3bfa6b458193).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:268 (nestegg: nestegg_get_cue_point)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-268) · [LMX adapter: video.lm2:2785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2785)

- [`video\nestegg_has_cues`](../../docs/core_catalog/bindings/video.lm2#L3012)

  Query the presence of cues.

  **Result:** 0 The media has no cues.
  1 The media has cues.

  **Call shape [`nestegg_has_cues`](../../docs/core_catalog/bindings/video.lm2#L3012):**

  ```lm2
  video\nestegg\nestegg_has_cues(input_context)
  ```

  **C implementation:** [nestegg.c:3953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3953)

  Source: [nestegg.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-548) · [LMX adapter: video.lm2:3005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3005) · [nestegg.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-552) · [LMX adapter: video.lm2:3005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3005)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_17acc50677033048).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:552 (nestegg: nestegg_has_cues)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-552) · [LMX adapter: video.lm2:3005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3005)

- [`video\nestegg_init`](../../docs/core_catalog/bindings/video.lm2#L2940)

  Initialize a nestegg context. During initialization the parser will read forward in the stream processing all elements until the first block of media is reached. All track metadata has been processed at this point.

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_init`](../../docs/core_catalog/bindings/video.lm2#L2940):**

  ```lm2
  video\nestegg\nestegg_init(input_context input_io input_callback input_max_offset)
  ```

  **C implementation:** [nestegg.c:2675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-2675)

  Source: [nestegg.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-220) · [LMX adapter: video.lm2:2926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2926) · [nestegg.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-229) · [LMX adapter: video.lm2:2926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2926)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_e5ab1d9446f52ebb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:229 (nestegg: nestegg_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-229) · [LMX adapter: video.lm2:2926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2926)

- [`video\nestegg_sniff_mkv`](../../docs/core_catalog/bindings/video.lm2#L2464)

  Try to determine if the buffer looks like the beginning of a Mkv file.

  **Result:** 0 The file is not a Mkv file.
  1 The file is a Mkv Mkv.

  **Call shape [`nestegg_sniff_mkv`](../../docs/core_catalog/bindings/video.lm2#L2464):**

  ```lm2
  video\nestegg\nestegg_sniff_mkv(input_buffer input_length)
  ```

  **C implementation:** [nestegg.c:3981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3981)

  Source: [nestegg.h:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-561) · [LMX adapter: video.lm2:2455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2455) · [nestegg.h:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-566) · [LMX adapter: video.lm2:2455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2455)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_66f52b7e9b1664f1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:566 (nestegg: nestegg_sniff_mkv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-566) · [LMX adapter: video.lm2:2455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2455)

- [`video\nestegg_sniff_webm`](../../docs/core_catalog/bindings/video.lm2#L2472)

  Try to determine if the buffer looks like the beginning of a WebM file.

  **Result:** 0 The file is not a WebM file.
  1 The file is a WebM file.

  **Call shape [`nestegg_sniff_webm`](../../docs/core_catalog/bindings/video.lm2#L2472):**

  ```lm2
  video\nestegg\nestegg_sniff_webm(input_buffer input_length)
  ```

  **C implementation:** [nestegg.c:3976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3976)

  Source: [nestegg.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-554) · [LMX adapter: video.lm2:2455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2455) · [nestegg.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-559) · [LMX adapter: video.lm2:2455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2455)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_10edd758cdb5fa82).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:559 (nestegg: nestegg_sniff_webm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-559) · [LMX adapter: video.lm2:2455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2455)

  <a id="scenario-more_systems_webm_signature"></a>
  **Identify WebM from its EBML header**

  EBML stores fields with identifiers and lengths; its DocType field names the container format. Supply a minimal header with DocType=webm.

  ```lm3
  include: "../bindings/video.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsWebmSignature:
      return: int
      run:
          []uchar: header := [0x1a 0x45 0xdf 0xa3 0x87 0x42 0x82 0x84 119 101 98 109]
          Standard\assert(video\nestegg\nestegg_sniff_webm(@header[0] 12) = 1)
          Standard\assert(video\nestegg\nestegg_sniff_mkv(@header[0] 12) = 0)
          Standard\assert(video\nestegg\nestegg_sniff_webm(@header[0] 4) = 0)
          Standard\puts("EBML DocType: WebM accepted, Matroska rejected")
          return: 0
  ```

  The WebM probe accepts it and the Matroska probe does not. A four-byte truncated input is not identified as WebM either.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_webm_signature.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_webm_signature.lm3&lang=en&ref=main#line-1)

- [`video\nestegg_tstamp_scale`](../../docs/core_catalog/bindings/video.lm2#L2712)

  Query the tstamp scale of the media stream in nanoseconds.

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_tstamp_scale`](../../docs/core_catalog/bindings/video.lm2#L2712):**

  ```lm2
  video\nestegg\nestegg_tstamp_scale(input_context input_scale)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: Timestamps presented by nestegg have been scaled by this value
  before presentation to the caller.

  </details>

  **C implementation:** [nestegg.c:2787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-2787)

  Source: [nestegg.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-242) · [LMX adapter: video.lm2:2703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2703) · [nestegg.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-249) · [LMX adapter: video.lm2:2703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2703)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_e8192bcbe59db5ff).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:249 (nestegg: nestegg_tstamp_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-249) · [LMX adapter: video.lm2:2703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2703)

<a id="example-capi_456860c95259f83f"></a>
### LMX example · `H264E_sizeof`

Set the H.264 encoder to width 15 and height 16, enable `const_input_flag` and use a single layer. Provide two size outputs.

```lm2
OddFrameWidth:
    const: @video\minih264\H264E_create_param_t: options
    @int: stateSize
    @int: scratchSize
    return: int
    run:
        return: video\minih264\H264E_sizeof(options stateSize scratchSize)
```

Code 5 identifies the odd width. Neither size is available yet. Retry with an even width before allocating storage.

[`H264E_sizeof`](../../docs/core_catalog/bindings/help/media_minih264.md#method-capi_456860c95259f83f) · [Reference inputs](../../docs/core_catalog/bindings/media_minih264.help.lm2#L60) · [Call check](../../docs/core_catalog/bindings/media_minih264.help.lm2#L87)

**Practical examples**

- [Encode an H.264 key frame](../../docs/core_catalog/bindings/help/media_minih264.md#scenario-more_systems_h264_key_frame)

<a id="example-capi_d95083c99fbd0633"></a>
### LMX example · `h264bsdCountLeadingZeros`

The eight-bit code word `00000001` has value 1. Supply length 8 as well to preserve its leading zeros.

```lm2
LeadingZeros:
    return: video\h264bsd\u32
    run:
        video\h264bsd\u32: word := 1
        video\h264bsd\u32: bitCount := 8
        return: video\h264bsd\h264bsdCountLeadingZeros(word bitCount)
```

Seven zeros precede the first set bit. The same value in a four-bit word would have three leading zeros.

[`h264bsdCountLeadingZeros`](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_d95083c99fbd0633) · [Reference inputs](../../docs/core_catalog/bindings/media_h264bsd.help.lm2#L53) · [Call check](../../docs/core_catalog/bindings/media_h264bsd.help.lm2#L67)

**Practical examples**

- [Read three numbers from an H.264 bitstream](../../docs/core_catalog/bindings/help/media_h264bsd.md#scenario-more_systems_h264_golomb)

<a id="example-capi_10edd758cdb5fa82"></a>
### LMX example · `nestegg_sniff_webm`

Test whether four zero bytes can begin a WebM stream.

```lm2
DetectWebm:
    const: @uchar: header
    return: int
    run:
        size_t: length := 4
        return: video\nestegg\nestegg_sniff_webm(header length)
```

The result is 0 because the required EBML header at the start of a WebM file is missing.

[`nestegg_sniff_webm`](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_10edd758cdb5fa82) · [Reference inputs](../../docs/core_catalog/bindings/media_nestegg.help.lm2#L51) · [Call check](../../docs/core_catalog/bindings/media_nestegg.help.lm2#L65)

**Practical examples**

- [Identify WebM from its EBML header](../../docs/core_catalog/bindings/help/media_nestegg.md#scenario-more_systems_webm_signature)
