# Video

Video — the h264bsd, jo_mpeg, minih264, nestegg and pl_mpeg libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `video`.

A container is first split into streams and packets; a decoder then receives compressed data and produces frames. An encoder performs the reverse task, accepting frames in a specified format and producing a compressed stream.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| h264bsd | [Help](../../docs/core_catalog/bindings/media_h264bsd.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_h264bsd.md#example) | [Adapters](../../docs/core_catalog/bindings/video.lm2#L8) | Decode H.264 bitstreams and use the scalar code-word utilities in the retained non-NEON profile. |
| jo_mpeg | [Help](../../docs/core_catalog/bindings/media_jo_mpeg.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_jo_mpeg.md#example) | [Adapters](../../docs/core_catalog/bindings/video.lm2#L2319) | Writing video frames to an MPEG stream. |
| minih264 | [Help](../../docs/core_catalog/bindings/media_minih264.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_minih264.md#example) | [Adapters](../../docs/core_catalog/bindings/video.lm2#L2341) | Encode H.264 with caller-allocated persistent and scratch storage after checking frame-creation parameters. |
| nestegg | [Help](../../docs/core_catalog/bindings/media_nestegg.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_nestegg.md#example) | [Adapters](../../docs/core_catalog/bindings/video.lm2#L2471) | Demultiplex WebM/Matroska and inspect container headers without opening a network connection. |
| pl_mpeg | [Help](../../docs/core_catalog/bindings/media_pl_mpeg.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#example) | [Adapters](../../docs/core_catalog/bindings/video.lm2#L3154) | Demultiplex and decode MPEG streams through explicit buffers and callbacks. |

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

  Source: [h264bsd_decoder.h:88](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_5951aef988d939ad).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdAlloc](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L88)

- [`video\h264bsdAllocateDpbImage`](../../docs/core_catalog/bindings/video.lm2#L1734)

  ------------------------------------------------------------------------------

  **Result:** pointer to memory area for the image

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdAllocateDpbImage`](../../docs/core_catalog/bindings/video.lm2#L1734):**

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

  Source: [h264bsd_dpb.c:863](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L863) · [h264bsd_dpb.h:120](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L120)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_c493a317820c48d2).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdAllocateDpbImage](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L120)

- [`video\h264bsdCheckFrameNum`](../../docs/core_catalog/bindings/video.lm2#L1232)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK       success
  HANTRO_NOK      invalid stream data

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdCheckFrameNum`](../../docs/core_catalog/bindings/video.lm2#L1232):**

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

  Source: [h264bsd_slice_header.c:768](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L768) · [h264bsd_slice_header.h:143](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_81591d8beefe24c3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCheckGapsInFrameNum`](../../docs/core_catalog/bindings/video.lm2#L277)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK   success
  HANTRO_NOK  error in sliding window reference picture marking or
  frameNum equal to previous reference frame used for
  a reference picture

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdCheckGapsInFrameNum`](../../docs/core_catalog/bindings/video.lm2#L277):**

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

  Source: [h264bsd_dpb.c:1216](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L1216) · [h264bsd_dpb.h:140](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_854002bebf34e96e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdCheckGapsInFrameNum](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L140)

- [`video\h264bsdCheckValidParamSets`](../../docs/core_catalog/bindings/video.lm2#L1797)

  ------------------------------------------------------------------------------

  **Result:** 1       at least one valid SPS/PPS combination found
  0       no valid param set combinations found

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdCheckValidParamSets`](../../docs/core_catalog/bindings/video.lm2#L1797):**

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

  Source: [h264bsd_decoder.c:847](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L847) · [h264bsd_decoder.h:82](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_90e7a9011b0c9f94).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdCheckValidParamSets](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L82)

- [`video\h264bsdConvertToBGRA`](../../docs/core_catalog/bindings/video.lm2#L1619)

  ------------------------------------------------------------------------------

  **Result:** none

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdConvertToBGRA`](../../docs/core_catalog/bindings/video.lm2#L1619):**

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

  Source: [h264bsd_decoder.c:1219](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L1219) · [h264bsd_decoder.h:92](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_98a5337727438e35).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdConvertToBGRA](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L92)

- [`video\h264bsdConvertToRGBA`](../../docs/core_catalog/bindings/video.lm2#L1629)

  ------------------------------------------------------------------------------

  **Result:** none

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdConvertToRGBA`](../../docs/core_catalog/bindings/video.lm2#L1629):**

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

  Source: [h264bsd_decoder.c:1138](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L1138) · [h264bsd_decoder.h:91](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_264231cb63c00539).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdConvertToRGBA](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L91)

- [`video\h264bsdConvertToYCbCrA`](../../docs/core_catalog/bindings/video.lm2#L1639)

  ------------------------------------------------------------------------------

  **Result:** none

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdConvertToYCbCrA`](../../docs/core_catalog/bindings/video.lm2#L1639):**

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

  Source: [h264bsd_decoder.c:1300](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L1300) · [h264bsd_decoder.h:93](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L93)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_29584b41e7b9e2a0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdConvertToYCbCrA](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L93)

- [`video\h264bsdCroppingParams`](../../docs/core_catalog/bindings/video.lm2#L759)

  ------------------------------------------------------------------------------

  **Result:** none

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdCroppingParams`](../../docs/core_catalog/bindings/video.lm2#L759):**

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

  Source: [h264bsd_decoder.c:947](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L947) · [h264bsd_decoder.h:78](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_439d7a02394763d4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdCroppingParams](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L78)

- [`video\h264bsdDecode`](../../docs/core_catalog/bindings/video.lm2#L782)

  ------------------------------------------------------------------------------

  **Result:** H264BSD_RDY             decoding finished, nothing special
  H264BSD_PIC_RDY         decoding of a picture finished
  H264BSD_HDRS_RDY        param sets activated, information like
  picture dimensions etc can be read
  H264BSD_ERROR           error in decoding
  H264BSD_PARAM_SET_ERROR serius error in decoding, failed to
  activate param sets

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdDecode`](../../docs/core_catalog/bindings/video.lm2#L782):**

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

  Source: [h264bsd_decoder.c:115](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L115) · [h264bsd_decoder.h:65](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_c1b625c2f0adf553).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdDecode](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L65)

- [`video\h264bsdDecodeExpGolombMapped`](../../docs/core_catalog/bindings/video.lm2#L1157)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK       success
  HANTRO_NOK      failure, no valid code word found

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdDecodeExpGolombMapped`](../../docs/core_catalog/bindings/video.lm2#L1157):**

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

  Source: [h264bsd_vlc.c:278](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vlc.c#L278) · [h264bsd_vlc.h:57](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vlc.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_178837f759e78f26).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeExpGolombSigned`](../../docs/core_catalog/bindings/video.lm2#L853)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK       success
  HANTRO_NOK      failure, no valid code word found

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdDecodeExpGolombSigned`](../../docs/core_catalog/bindings/video.lm2#L853):**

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

  Source: [h264bsd_vlc.c:203](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vlc.c#L203) · [h264bsd_vlc.h:55](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vlc.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_a0d615548b14b32e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeExpGolombTruncated`](../../docs/core_catalog/bindings/video.lm2#L1141)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK       success
  HANTRO_NOK      failure, no valid code word found

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdDecodeExpGolombTruncated`](../../docs/core_catalog/bindings/video.lm2#L1141):**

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

  Source: [h264bsd_vlc.c:333](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vlc.c#L333) · [h264bsd_vlc.h:60](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vlc.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_79617c18407b9545).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeExpGolombUnsigned`](../../docs/core_catalog/bindings/video.lm2#L1124)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK       success
  HANTRO_NOK      failure, no valid code word found, note exception
  with BIG_CODE_NUM

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdDecodeExpGolombUnsigned`](../../docs/core_catalog/bindings/video.lm2#L1124):**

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

  Source: [h264bsd_vlc.c:71](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vlc.c#L71) · [h264bsd_vlc.h:53](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vlc.h#L53)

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
          []uchar: bytes [0xa6]
          video\h264bsd\strmData_t: stream
          stream\pStrmBuffStart := @bytes[0]
          stream\pStrmCurrPos := @bytes[0]
          stream\bitPosInWord := 0
          stream\strmBuffSize := 1
          stream\strmBuffReadBits := 0
          uint: value 99
          uint: expected 0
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

- [`video\h264bsdDecodeMacroblock`](../../docs/core_catalog/bindings/video.lm2#L498)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK     success
  HANTRO_NOK    error in macroblock decoding

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdDecodeMacroblock`](../../docs/core_catalog/bindings/video.lm2#L498):**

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

  Source: [h264bsd_macroblock_layer.c:938](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.c#L938) · [h264bsd_macroblock_layer.h:200](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.h#L200)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_f127c7289ff61b3f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeMacroblockLayer`](../../docs/core_catalog/bindings/video.lm2#L894)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK         success
  HANTRO_NOK        end of stream or error in stream

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdDecodeMacroblockLayer`](../../docs/core_catalog/bindings/video.lm2#L894):**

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

  Source: [h264bsd_macroblock_layer.c:112](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.c#L112) · [h264bsd_macroblock_layer.h:191](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.h#L191)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_1d8d36d391e6dd1d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeNalUnit`](../../docs/core_catalog/bindings/video.lm2#L909)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK       success
  HANTRO_NOK      invalid NAL unit header information

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdDecodeNalUnit`](../../docs/core_catalog/bindings/video.lm2#L909):**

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

  Source: [h264bsd_nal_unit.c:50](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_nal_unit.c#L50) · [h264bsd_nal_unit.h:74](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_nal_unit.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_6f60c16618fc31a5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodePicOrderCnt`](../../docs/core_catalog/bindings/video.lm2#L619)

  ------------------------------------------------------------------------------

  **Result:** picture order count

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdDecodePicOrderCnt`](../../docs/core_catalog/bindings/video.lm2#L619):**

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

  Source: [h264bsd_pic_order_cnt.c:50](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_pic_order_cnt.c#L50) · [h264bsd_pic_order_cnt.h:65](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_pic_order_cnt.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_f39c65f309ebcf44).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodePicParamSet`](../../docs/core_catalog/bindings/video.lm2#L943)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK       success
  HANTRO_NOK      failure, invalid information or end of stream
  MEMORY_ALLOCATION_ERROR for memory allocation failure

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdDecodePicParamSet`](../../docs/core_catalog/bindings/video.lm2#L943):**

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

  Source: [h264bsd_pic_param_set.c:59](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_pic_param_set.c#L59) · [h264bsd_pic_param_set.h:74](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_pic_param_set.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_be94eaeff1db64dd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeResidualBlockCavlc`](../../docs/core_catalog/bindings/video.lm2#L873)

  ------------------------------------------------------------------------------

  **Result:** numCoeffs             on bits [4,11] if successful
  coeffMap              on bits [16,31] if successful, this is bit map
  where each bit indicates if the corresponding
  coefficient was zero (0) or non-zero (1)
  HANTRO_NOK            end of stream or error in stream

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdDecodeResidualBlockCavlc`](../../docs/core_catalog/bindings/video.lm2#L873):**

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

  Source: [h264bsd_cavlc.c:724](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_cavlc.c#L724) · [h264bsd_cavlc.h:52](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_cavlc.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_020e9d6074e0b5d6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeSeiMessage`](../../docs/core_catalog/bindings/video.lm2#L1055)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdDecodeSeiMessage`](../../docs/core_catalog/bindings/video.lm2#L1055):**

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

  Source: [h264bsd_sei.c:166](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_sei.c#L166) · [h264bsd_sei.h:246](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_sei.h#L246)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_797ef26fa893361f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeSeqParamSet`](../../docs/core_catalog/bindings/video.lm2#L958)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK       success
  HANTRO_NOK      failure, invalid information or end of stream
  MEMORY_ALLOCATION_ERROR for memory allocation failure

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdDecodeSeqParamSet`](../../docs/core_catalog/bindings/video.lm2#L958):**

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

  Source: [h264bsd_seq_param_set.c:60](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_seq_param_set.c#L60) · [h264bsd_seq_param_set.h:81](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_seq_param_set.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_e90b532a937a7790).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeSliceData`](../../docs/core_catalog/bindings/video.lm2#L1095)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK       success
  HANTRO_NOK      invalid stream data

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdDecodeSliceData`](../../docs/core_catalog/bindings/video.lm2#L1095):**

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

  Source: [h264bsd_slice_data.c:56](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_data.c#L56) · [h264bsd_slice_data.h:54](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_data.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_9ba2b212d6e708d9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeSliceGroupMap`](../../docs/core_catalog/bindings/video.lm2#L1270)

  ------------------------------------------------------------------------------

  **Result:** none

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdDecodeSliceGroupMap`](../../docs/core_catalog/bindings/video.lm2#L1270):**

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

  Source: [h264bsd_slice_group_map.c:480](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_group_map.c#L480) · [h264bsd_slice_group_map.h:53](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_group_map.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_b543ee9a4291dc61).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeSliceHeader`](../../docs/core_catalog/bindings/video.lm2#L1076)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK       success
  HANTRO_NOK      invalid stream data or end of stream

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdDecodeSliceHeader`](../../docs/core_catalog/bindings/video.lm2#L1076):**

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

  Source: [h264bsd_slice_header.c:74](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L74) · [h264bsd_slice_header.h:135](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_c50b0b5fcf92f1b4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeVuiParameters`](../../docs/core_catalog/bindings/video.lm2#L1172)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK       success
  HANTRO_NOK      invalid stream data or end of stream

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdDecodeVuiParameters`](../../docs/core_catalog/bindings/video.lm2#L1172):**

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

  Source: [h264bsd_vui.c:63](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vui.c#L63) · [h264bsd_vui.h:127](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vui.h#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_1617ef3ec9108f8f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDpbOutputPicture`](../../docs/core_catalog/bindings/video.lm2#L1722)

  ------------------------------------------------------------------------------

  **Result:** pointer to output picture structure, NULL if no pictures to
  display

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdDpbOutputPicture`](../../docs/core_catalog/bindings/video.lm2#L1722):**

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

  Source: [h264bsd_dpb.c:1460](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L1460) · [h264bsd_dpb.h:143](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_56edf3d82b3b6999).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdDpbOutputPicture](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L143)

- [`video\h264bsdFilterPicture`](../../docs/core_catalog/bindings/video.lm2#L362)

  **Call shape [`h264bsdFilterPicture`](../../docs/core_catalog/bindings/video.lm2#L362):**

  ```lm2
  video\h264bsd\h264bsdFilterPicture(input_image input_mb)
  ```

  **C implementation — source variants:** [h264bsd_deblocking.c:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_deblocking.c&lang=en#line-575) · [h264bsd_deblocking.c:1775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_deblocking.c&lang=en#line-1775)

  Source: [h264bsd_deblocking.h:52](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_deblocking.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_dc57902dcaabb57f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdFlushBuffer`](../../docs/core_catalog/bindings/video.lm2#L1864)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdFlushBuffer`](../../docs/core_catalog/bindings/video.lm2#L1864):**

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

  Source: [h264bsd_decoder.c:822](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L822) · [h264bsd_decoder.h:84](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_3f1b68bc2b3b62eb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdFlushBuffer](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L84)

- [`video\h264bsdFree`](../../docs/core_catalog/bindings/video.lm2#L1871)

  ------------------------------------------------------------------------------

  **Result:** none

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdFree`](../../docs/core_catalog/bindings/video.lm2#L1871):**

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

  Source: [h264bsd_decoder.c:1115](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L1115) · [h264bsd_decoder.h:89](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_c7c21b60f0282daa).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdFree](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L89)

- [`video\h264bsdInit`](../../docs/core_catalog/bindings/video.lm2#L808)

  ------------------------------------------------------------------------------

  **Result:** none

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdInit`](../../docs/core_catalog/bindings/video.lm2#L808):**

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

  Source: [h264bsd_decoder.c:71](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L71) · [h264bsd_decoder.h:64](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_e999410b22010c2b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdInit](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L64)

- [`video\h264bsdIsEndOfPicture`](../../docs/core_catalog/bindings/video.lm2#L1805)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_TRUE        end of picture
  HANTRO_FALSE       noup

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdIsEndOfPicture`](../../docs/core_catalog/bindings/video.lm2#L1805):**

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

  Source: [h264bsd_storage.c:501](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L501) · [h264bsd_storage.h:161](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_244dbf9ddb9f073f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdIsStartOfPicture`](../../docs/core_catalog/bindings/video.lm2#L1813)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_TRUE        new picture is starting
  HANTRO_FALSE       not starting

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdIsStartOfPicture`](../../docs/core_catalog/bindings/video.lm2#L1813):**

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

  Source: [h264bsd_storage.c:463](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L463) · [h264bsd_storage.h:160](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L160)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_4f267c23a1fa8cd7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdMatrixCoefficients`](../../docs/core_catalog/bindings/video.lm2#L1819)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdMatrixCoefficients`](../../docs/core_catalog/bindings/video.lm2#L1819):**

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

  Source: [h264bsd_decoder.c:912](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L912) · [h264bsd_decoder.h:77](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_18db15f107ca08ac).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdMatrixCoefficients](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L77)

- [`video\h264bsdNextOutputPicture`](../../docs/core_catalog/bindings/video.lm2#L738)

  ------------------------------------------------------------------------------

  **Result:** pointer to the picture data
  NULL if no pictures available for display

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdNextOutputPicture`](../../docs/core_catalog/bindings/video.lm2#L738):**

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

  Source: [h264bsd_decoder.c:577](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L577) · [h264bsd_decoder.h:69](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_c063a63c80af8cae).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdNextOutputPicture](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L69)

- [`video\h264bsdNextOutputPictureBGRA`](../../docs/core_catalog/bindings/video.lm2#L698)

  ------------------------------------------------------------------------------

  **Result:** pointer to the picture data
  NULL if no pictures available for display

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdNextOutputPictureBGRA`](../../docs/core_catalog/bindings/video.lm2#L698):**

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

  Source: [h264bsd_decoder.c:668](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L668) · [h264bsd_decoder.h:71](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_bf0a65bd2bc1c67e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdNextOutputPictureBGRA](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L71)

- [`video\h264bsdNextOutputPictureRGBA`](../../docs/core_catalog/bindings/video.lm2#L709)

  ------------------------------------------------------------------------------

  **Result:** pointer to the picture data
  NULL if no pictures available for display

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdNextOutputPictureRGBA`](../../docs/core_catalog/bindings/video.lm2#L709):**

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

  Source: [h264bsd_decoder.c:626](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L626) · [h264bsd_decoder.h:70](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_f7978bacba2f298c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdNextOutputPictureRGBA](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L70)

- [`video\h264bsdNextOutputPictureYCbCrA`](../../docs/core_catalog/bindings/video.lm2#L720)

  ------------------------------------------------------------------------------

  **Result:** pointer to the picture data
  NULL if no pictures available for display

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdNextOutputPictureYCbCrA`](../../docs/core_catalog/bindings/video.lm2#L720):**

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

  Source: [h264bsd_decoder.c:710](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L710) · [h264bsd_decoder.h:72](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_15de9c4d105ffd52).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdNextOutputPictureYCbCrA](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L72)

- [`video\h264bsdPicHeight`](../../docs/core_catalog/bindings/video.lm2#L1827)

  ------------------------------------------------------------------------------

  **Result:** picture width
  0 if parameters sets not yet activated

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdPicHeight`](../../docs/core_catalog/bindings/video.lm2#L1827):**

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

  Source: [h264bsd_decoder.c:787](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L787) · [h264bsd_decoder.h:75](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_286216f5492e4d39).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdPicHeight](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L75)

- [`video\h264bsdPicWidth`](../../docs/core_catalog/bindings/video.lm2#L1835)

  ------------------------------------------------------------------------------

  **Result:** picture width
  0 if parameters sets not yet activated

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdPicWidth`](../../docs/core_catalog/bindings/video.lm2#L1835):**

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

  Source: [h264bsd_decoder.c:752](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L752) · [h264bsd_decoder.h:74](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_6d5be7998ad2af01).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdPicWidth](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L74)

- [`video\h264bsdProfile`](../../docs/core_catalog/bindings/video.lm2#L1841)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdProfile`](../../docs/core_catalog/bindings/video.lm2#L1841):**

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

  Source: [h264bsd_decoder.c:1070](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L1070) · [h264bsd_decoder.h:86](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_615725e872c3fa2a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdProfile](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L86)

- [`video\h264bsdSampleAspectRatio`](../../docs/core_catalog/bindings/video.lm2#L679)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdSampleAspectRatio`](../../docs/core_catalog/bindings/video.lm2#L679):**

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

  Source: [h264bsd_decoder.c:1003](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L1003) · [h264bsd_decoder.h:80](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_183b82f896aae20d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdSampleAspectRatio](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L80)

- [`video\h264bsdSetCurrImageMbPointers`](../../docs/core_catalog/bindings/video.lm2#L404)

  ------------------------------------------------------------------------------

  **Result:** none
  ------------------------------------------------------------------------------

  **Call shape [`h264bsdSetCurrImageMbPointers`](../../docs/core_catalog/bindings/video.lm2#L404):**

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

  Source: [h264bsd_util.c:248](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.c#L248) · [h264bsd_util.h:176](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.h#L176)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_01bb584f85f220df).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdShutdown`](../../docs/core_catalog/bindings/video.lm2#L1892)

  ------------------------------------------------------------------------------

  **Result:** none

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdShutdown`](../../docs/core_catalog/bindings/video.lm2#L1892):**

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

  Source: [h264bsd_decoder.c:517](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L517) · [h264bsd_decoder.h:67](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_f9ff8ff378b7025d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdShutdown](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L67)

- [`video\h264bsdVideoRange`](../../docs/core_catalog/bindings/video.lm2#L1855)

  ------------------------------------------------------------------------------

  **Result:** 1   video_full_range_flag received and value is 1
  0   otherwise

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdVideoRange`](../../docs/core_catalog/bindings/video.lm2#L1855):**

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

  Source: [h264bsd_decoder.c:877](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L877) · [h264bsd_decoder.h:76](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_2dfffe7cd461e528).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdVideoRange](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L76)

- [`video\h264bsdWriteMacroblock`](../../docs/core_catalog/bindings/video.lm2#L375)

  ------------------------------------------------------------------------------

  **Result:** none

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdWriteMacroblock`](../../docs/core_catalog/bindings/video.lm2#L375):**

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

  Source: [h264bsd_image.c:61](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_image.c#L61) · [h264bsd_image.h:61](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_image.h#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_d31a2e527fceba26).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdWriteOutputBlocks`](../../docs/core_catalog/bindings/video.lm2#L421)

  ------------------------------------------------------------------------------

  **Result:** none

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdWriteOutputBlocks`](../../docs/core_catalog/bindings/video.lm2#L421):**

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

  Source: [h264bsd_image.c:147](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_image.c#L147) · [h264bsd_image.h:64](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_image.h#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_15865c2a605ca3ba).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\nestegg_offset_seek`](../../docs/core_catalog/bindings/video.lm2#L2780)

  Seek to `offset.` Stream will seek directly to offset. Must be used to seek to the start of a cluster; the parser will not be able to understand other offsets.

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_offset_seek`](../../docs/core_catalog/bindings/video.lm2#L2780):**

  ```lm2
  video\nestegg\nestegg_offset_seek(input_context input_offset)
  ```

  **C implementation:** [nestegg.c:2869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-2869)

  Source: [nestegg.h:272](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L272) · [nestegg.h:279](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L279)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_b8c46b23489e6e1d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_offset_seek](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L279)

- [`video\nestegg_packet_has_keyframe`](../../docs/core_catalog/bindings/video.lm2#L3071)

  Query the keyframe status for a given packet.

  **Result:** #NESTEGG_PACKET_HAS_KEYFRAME_FALSE   Packet contains no keyframes.
  #NESTEGG_PACKET_HAS_KEYFRAME_TRUE    Packet contains keyframes.
  #NESTEGG_PACKET_HAS_KEYFRAME_UNKNOWN Unknown packet keyframe content.
  -1 Error.

  **Call shape [`nestegg_packet_has_keyframe`](../../docs/core_catalog/bindings/video.lm2#L3071):**

  ```lm2
  video\nestegg\nestegg_packet_has_keyframe(input_packet)
  ```

  **C implementation:** [nestegg.c:3775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3775)

  Source: [nestegg.h:425](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L425) · [nestegg.h:431](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L431)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_f1fc0486dabc6791).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_packet_has_keyframe](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L431)

- [`video\nestegg_read_total_frames_count`](../../docs/core_catalog/bindings/video.lm2#L2718)

  Read total frame count for a track without affecting current parser state.\ This MUST be called before any call to nestegg_read_packet!

  **Result:** 0         Success.
  -1        Error.

  **Call shape [`nestegg_read_total_frames_count`](../../docs/core_catalog/bindings/video.lm2#L2718):**

  ```lm2
  video\nestegg\nestegg_read_total_frames_count(input_context input_frames_out)
  ```

  **C implementation:** [nestegg.c:4235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-4235)

  Source: [nestegg.h:413](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L413) · [nestegg.h:419](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L419)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_2aefd2c70e0dc63b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_read_total_frames_count](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L419)

- [`video\nestegg_track_seek`](../../docs/core_catalog/bindings/video.lm2#L2920)

  Seek `track` to `tstamp.` Stream seek will terminate at the earliest key point in the stream at or before `tstamp.` Other tracks in the stream will output packets with unspecified but nearby timestamps.

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_track_seek`](../../docs/core_catalog/bindings/video.lm2#L2920):**

  ```lm2
  video\nestegg\nestegg_track_seek(input_context input_track input_tstamp)
  ```

  **C implementation:** [nestegg.c:2888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-2888)

  Source: [nestegg.h:281](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L281) · [nestegg.h:289](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L289)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_3e7869317e00aff3).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_track_seek](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L289)

- [`video\plm_audio_decode`](../../docs/core_catalog/bindings/video.lm2#L3793)

  Decode and return one "frame" of audio and advance the internal time by (PLM_AUDIO_SAMPLES_PER_FRAME/samplerate) seconds. The returned samples_t is valid until the next call of plm_audio_decode() or until the audio decoder is destroyed.

  **Call shape [`plm_audio_decode`](../../docs/core_catalog/bindings/video.lm2#L3793):**

  ```lm2
  video\pl_mpeg\plm_audio_decode(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:3954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3954)

  Source: [pl_mpeg.h:803](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L803) · [pl_mpeg.h:808](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L808)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_95a5e52f740a3bf3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_audio_decode](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L808)

- [`video\plm_decode`](../../docs/core_catalog/bindings/video.lm2#L3446)

  Advance the internal timer by seconds and decode video/audio up to this time. This will call the video_decode_callback and audio_decode_callback any number of times. A frame-skip is not implemented, i.e. everything up to current time will be decoded.

  **Call shape [`plm_decode`](../../docs/core_catalog/bindings/video.lm2#L3446):**

  ```lm2
  video\pl_mpeg\plm_decode(input_self input_seconds)
  ```

  **Implementation in header:** [pl_mpeg.h:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1132)

  Source: [pl_mpeg.h:417](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L417) · [pl_mpeg.h:422](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L422)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_aa7d79717a64849e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_decode](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L422)

- [`video\plm_decode_audio`](../../docs/core_catalog/bindings/video.lm2#L4043)

  Decode and return one audio frame. Returns NULL if no frame could be decoded (either because the source ended or data is corrupt). If you only want to decode audio, you should disable video via plm_set_video_enabled(). The returned plm_samples_t is valid until the next call to plm_decode_audio() or until plm_destroy() is called.

  **Call shape [`plm_decode_audio`](../../docs/core_catalog/bindings/video.lm2#L4043):**

  ```lm2
  video\pl_mpeg\plm_decode_audio(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1210)

  Source: [pl_mpeg.h:434](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L434) · [pl_mpeg.h:440](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L440)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_1c6c3518f9407bc7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_decode_audio](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L440)

- [`video\plm_decode_video`](../../docs/core_catalog/bindings/video.lm2#L4031)

  Decode and return one video frame. Returns NULL if no frame could be decoded (either because the source ended or data is corrupt). If you only want to decode video, you should disable audio via plm_set_audio_enabled(). The returned plm_frame_t is valid until the next call to plm_decode_video() or until plm_destroy() is called.

  **Call shape [`plm_decode_video`](../../docs/core_catalog/bindings/video.lm2#L4031):**

  ```lm2
  video\pl_mpeg\plm_decode_video(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1191)

  Source: [pl_mpeg.h:425](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L425) · [pl_mpeg.h:431](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L431)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_f4c6954f369e424b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_decode_video](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L431)

- [`video\plm_demux_decode`](../../docs/core_catalog/bindings/video.lm2#L3903)

  Decode and return the next packet. The returned packet_t is valid until the next call to plm_demux_decode() or until the demuxer is destroyed.

  **Call shape [`plm_demux_decode`](../../docs/core_catalog/bindings/video.lm2#L3903):**

  ```lm2
  video\pl_mpeg\plm_demux_decode(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:2175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2175)

  Source: [pl_mpeg.h:664](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L664) · [pl_mpeg.h:667](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L667)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_220995e7c0276685).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_demux_decode](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L667)

- [`video\plm_demux_seek`](../../docs/core_catalog/bindings/video.lm2#L3335)

  Seek to a packet of the specified type with a PTS just before specified time. If force_intra is TRUE, only packets containing an intra frame will be considered - this only makes sense when the type is PLM_DEMUX_PACKET_VIDEO_1. Note that the specified time is considered 0-based, regardless of the first PTS in the data source.

  **Call shape [`plm_demux_seek`](../../docs/core_catalog/bindings/video.lm2#L3335):**

  ```lm2
  video\pl_mpeg\plm_demux_seek(input_self input_time input_type input_force_intra)
  ```

  **Implementation in header:** [pl_mpeg.h:2032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2032)

  Source: [pl_mpeg.h:642](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L642) · [pl_mpeg.h:648](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L648)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_90e1f437cf511582).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_demux_seek](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L648)

- [`video\plm_frame_to_abgr`](../../docs/core_catalog/bindings/video.lm2#L3383)

  **Call shape [`plm_frame_to_abgr`](../../docs/core_catalog/bindings/video.lm2#L3383):**

  ```lm2
  video\pl_mpeg\plm_frame_to_abgr(input_frame input_dest input_stride)
  ```

  **Implementation in header:** [pl_mpeg.h:3646 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3646) · [macro body: pl_mpeg.h:3613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3613)

  Source: [pl_mpeg.h:752](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L752)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_b1002f651a6d421f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_frame_to_abgr](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L752)

- [`video\plm_frame_to_argb`](../../docs/core_catalog/bindings/video.lm2#L3390)

  **Call shape [`plm_frame_to_argb`](../../docs/core_catalog/bindings/video.lm2#L3390):**

  ```lm2
  video\pl_mpeg\plm_frame_to_argb(input_frame input_dest input_stride)
  ```

  **Implementation in header:** [pl_mpeg.h:3645 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3645) · [macro body: pl_mpeg.h:3613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3613)

  Source: [pl_mpeg.h:751](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L751)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_2855ef61a6a164ea).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_frame_to_argb](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L751)

- [`video\plm_frame_to_bgr`](../../docs/core_catalog/bindings/video.lm2#L3397)

  **Call shape [`plm_frame_to_bgr`](../../docs/core_catalog/bindings/video.lm2#L3397):**

  ```lm2
  video\pl_mpeg\plm_frame_to_bgr(input_frame input_dest input_stride)
  ```

  **Implementation in header:** [pl_mpeg.h:3642 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3642) · [macro body: pl_mpeg.h:3613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3613)

  Source: [pl_mpeg.h:748](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L748)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_69a55a427504b5d9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_frame_to_bgr](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L748)

- [`video\plm_frame_to_bgra`](../../docs/core_catalog/bindings/video.lm2#L3404)

  **Call shape [`plm_frame_to_bgra`](../../docs/core_catalog/bindings/video.lm2#L3404):**

  ```lm2
  video\pl_mpeg\plm_frame_to_bgra(input_frame input_dest input_stride)
  ```

  **Implementation in header:** [pl_mpeg.h:3644 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3644) · [macro body: pl_mpeg.h:3613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3613)

  Source: [pl_mpeg.h:750](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L750)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_5008a17da6722f8b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_frame_to_bgra](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L750)

- [`video\plm_frame_to_rgb`](../../docs/core_catalog/bindings/video.lm2#L3415)

  Convert the YCrCb data of a frame into interleaved R G B data. The stride specifies the width in bytes of the destination buffer. I.e. the number of bytes from one line to the next. The stride must be at least (frame->width * bytes_per_pixel). The buffer pointed to by *dest must have a size of at least (stride * frame->height). Note that the alpha component of the dest buffer is always left untouched.

  **Call shape [`plm_frame_to_rgb`](../../docs/core_catalog/bindings/video.lm2#L3415):**

  ```lm2
  video\pl_mpeg\plm_frame_to_rgb(input_frame input_dest input_stride)
  ```

  **Implementation in header:** [pl_mpeg.h:3641 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3641) · [macro body: pl_mpeg.h:3613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3613)

  Source: [pl_mpeg.h:740](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L740) · [pl_mpeg.h:747](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L747)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_28c98a79871b5fe4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_frame_to_rgb](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L747)

  <a id="scenario-more_systems_plmpeg_yuv_rgb"></a>
  **Convert luma and chroma planes into RGB**

  A YCbCr frame stores luma separately from colour differences. Create four neutral pixels with luma levels 16 and 235 and chroma components of 128.

  ```lm3
  include: "../bindings/video.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsPlmpegYuvRgb:
      return: int
      run:
          []uchar: luma [16 235 16 235]
          []uchar: cb [128]
          []uchar: cr [128]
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
          int: i 0
          while: i < 4
              int: expected 0
              if: i % 2 != 0
                  expected := 254
              int: channel 0
              while: channel < 3
                  Standard\assert(rgb[3 * i + channel] = expected)
                  channel += 1
              i += 1
          Standard\puts("YCbCr -> RGB: black 0, white 254")
          return: 0
  ```

  Conversion produces black (0, 0, 0) and white (254, 254, 254). The value 254 reflects integer rounding in the conversion.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_plmpeg_yuv_rgb.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_plmpeg_yuv_rgb.lm3&lang=en&ref=main#line-1)

- [`video\plm_frame_to_rgba`](../../docs/core_catalog/bindings/video.lm2#L3422)

  **Call shape [`plm_frame_to_rgba`](../../docs/core_catalog/bindings/video.lm2#L3422):**

  ```lm2
  video\pl_mpeg\plm_frame_to_rgba(input_frame input_dest input_stride)
  ```

  **Implementation in header:** [pl_mpeg.h:3643 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3643) · [macro body: pl_mpeg.h:3613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3613)

  Source: [pl_mpeg.h:749](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L749)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_1da46370362eaf4c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_frame_to_rgba](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L749)

- [`video\plm_get_framerate`](../../docs/core_catalog/bindings/video.lm2#L3943)

  Get the framerate of the video stream in frames per second.

  **Call shape [`plm_get_framerate`](../../docs/core_catalog/bindings/video.lm2#L3943):**

  ```lm2
  video\pl_mpeg\plm_get_framerate(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1058)

  Source: [pl_mpeg.h:341](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L341) · [pl_mpeg.h:343](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L343)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_e102b3d5fc5245b0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_get_framerate](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L343)

- [`video\plm_seek`](../../docs/core_catalog/bindings/video.lm2#L3464)

  Seek to the specified time, clamped between 0 -- duration. This can only be used when the underlying plm_buffer is seekable, i.e. for files, fixed memory buffers or _for_appending buffers. If seek_exact is TRUE this will seek to the exact time, otherwise it will seek to the last intra frame just before the desired time.

  **Call shape [`plm_seek`](../../docs/core_catalog/bindings/video.lm2#L3464):**

  ```lm2
  video\pl_mpeg\plm_seek(input_self input_time input_seek_exact)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Seek to the specified time, clamped between 0 -- duration. This can only be used when the underlying plm_buffer is seekable, i.e. for files, fixed memory buffers or _for_appending buffers. If seek_exact is TRUE this will seek to the exact time, otherwise it will seek to the last intra frame just before the desired time.

  Exact seeking can be slow, because all frames up to the seeked one have to be decoded on top of the previous intra frame. If seeking succeeds, this function will call the video_decode_callback exactly once with the target frame. If audio is enabled, it will also call the audio_decode_callback any number of times, until the audio_lead_time is satisfied.

  Returns TRUE if seeking succeeded or FALSE if no frame could be found.

  </details>

  **Implementation in header:** [pl_mpeg.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1330)

  Source: [pl_mpeg.h:443](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L443) · [pl_mpeg.h:456](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L456)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_f2ba0036b618aae1).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_seek](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L456)

- [`video\plm_seek_frame`](../../docs/core_catalog/bindings/video.lm2#L3479)

  Similar to plm_seek(), but will not call the video_decode_callback, audio_decode_callback or make any attempts to sync audio. Returns the found frame or NULL if no frame could be found.

  **Call shape [`plm_seek_frame`](../../docs/core_catalog/bindings/video.lm2#L3479):**

  ```lm2
  video\pl_mpeg\plm_seek_frame(input_self input_time input_seek_exact)
  ```

  **Implementation in header:** [pl_mpeg.h:1275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1275)

  Source: [pl_mpeg.h:459](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L459) · [pl_mpeg.h:463](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L463)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_14d9f1531c40c96c).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_seek_frame](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L463)

- [`video\plm_set_audio_decode_callback`](../../docs/core_catalog/bindings/video.lm2#L3532)

  Set the callback for decoded audio samples used with plm_decode(). If no callback is set, audio data will be ignored and not be decoded. The *user Parameter will be passed to your callback.

  **Call shape [`plm_set_audio_decode_callback`](../../docs/core_catalog/bindings/video.lm2#L3532):**

  ```lm2
  video\pl_mpeg\plm_set_audio_decode_callback(input_self input_fp input_user)
  ```

  **Implementation in header:** [pl_mpeg.h:1127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1127)

  Source: [pl_mpeg.h:410](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L410) · [pl_mpeg.h:414](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L414)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_977bdad319c83b6b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_set_audio_decode_callback](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L414)

- [`video\plm_set_video_decode_callback`](../../docs/core_catalog/bindings/video.lm2#L3547)

  Set the callback for decoded video frames used with plm_decode(). If no callback is set, video data will be ignored and not be decoded. The *user Parameter will be passed to your callback.

  **Call shape [`plm_set_video_decode_callback`](../../docs/core_catalog/bindings/video.lm2#L3547):**

  ```lm2
  video\pl_mpeg\plm_set_video_decode_callback(input_self input_fp input_user)
  ```

  **Implementation in header:** [pl_mpeg.h:1122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1122)

  Source: [pl_mpeg.h:403](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L403) · [pl_mpeg.h:407](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L407)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_f3f3fd7d4a3f17e4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_set_video_decode_callback](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L407)

- [`video\plm_video_decode`](../../docs/core_catalog/bindings/video.lm2#L4118)

  Decode and return one frame of video and advance the internal time by 1/framerate seconds. The returned frame_t is valid until the next call of plm_video_decode() or until the video decoder is destroyed.

  **Call shape [`plm_video_decode`](../../docs/core_catalog/bindings/video.lm2#L4118):**

  ```lm2
  video\pl_mpeg\plm_video_decode(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:2855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2855)

  Source: [pl_mpeg.h:733](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L733) · [pl_mpeg.h:737](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L737)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_290974573333634c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_video_decode](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L737)

- [`video\plm_video_get_framerate`](../../docs/core_catalog/bindings/video.lm2#L4069)

  Get the framerate in frames per second.

  **Call shape [`plm_video_get_framerate`](../../docs/core_catalog/bindings/video.lm2#L4069):**

  ```lm2
  video\pl_mpeg\plm_video_get_framerate(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:2806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2806)

  Source: [pl_mpeg.h:692](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L692) · [pl_mpeg.h:694](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L694)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_750e93cb9e6d0a73).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_video_get_framerate](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L694)

<a id="purpose-encoding"></a>
## Encoding

Set frame dimensions and format and prepare encoder storage before encoding. minih264 calculates persistent-state and scratch-storage sizes separately.

| Arguments | Meaning and use |
| --- | --- |
| `enc`, `scratch`, `run_param` | H.264 encoder state, work storage and current-frame encoding parameters. |
| `frame` | Input frame with YUV-plane pointers and row strides. |
| `coded_data`, `sizeof_coded_data` | Destinations for encoded-data address and byte size. |

- [`video\H264E_encode`](../../docs/core_catalog/bindings/video.lm2#L2427)

  Encode single video frame

  **Result:** -zero in case of success
  -error code (H264E_STATUS_*), if fails

  **Call shape [`H264E_encode`](../../docs/core_catalog/bindings/video.lm2#L2427):**

  ```lm2
  video\minih264\H264E_encode(input_enc input_scratch input_run_param input_frame input_coded_data input_sizeof_coded_data)
  ```

  <a id="worked-capi_dc0749b163baf200"></a>
  **LMX example · `H264E_encode`**

  Compare the result of `H264E_encode` with a reference value `expected` of the same type.

  ```lm2
  int: observed video\minih264\H264E_encode(enc scratch run_param frame coded_data sizeof_coded_data)
  int: matches observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>Details from the library documentation</summary>

  Output buffer is in the scratch RAM

  </details>

  **Implementation in header:** [minih264e.h:11464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=en#line-11464)

  Source: [minih264e.h:282](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L282) · [minih264e.h:291](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L291)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minih264.md#method-capi_dc0749b163baf200).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: minih264: H264E_encode](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L291)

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

- [`video\h264bsdExtractNalUnit`](../../docs/core_catalog/bindings/video.lm2#L1602)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK       success
  HANTRO_NOK      error in byte stream

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdExtractNalUnit`](../../docs/core_catalog/bindings/video.lm2#L1602):**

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

  Source: [h264bsd_byte_stream.c:52](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_byte_stream.c#L52) · [h264bsd_byte_stream.h:51](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_byte_stream.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_425f413b59555bf9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdFlushBits`](../../docs/core_catalog/bindings/video.lm2#L1187)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK       success
  END_OF_STREAM   not enough bits left

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdFlushBits`](../../docs/core_catalog/bindings/video.lm2#L1187):**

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

  Source: [h264bsd_stream.c:169](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_stream.c#L169) · [h264bsd_stream.h:63](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_stream.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_8868a3288054e45a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdGetBits`](../../docs/core_catalog/bindings/video.lm2#L1196)

  ------------------------------------------------------------------------------

  **Result:** bits read from stream
  END_OF_STREAM if not enough bits left

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdGetBits`](../../docs/core_catalog/bindings/video.lm2#L1196):**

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

  Source: [h264bsd_stream.c:53](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_stream.c#L53) · [h264bsd_stream.h:59](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_stream.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_d9def4e63af4b46b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdIsByteAligned`](../../docs/core_catalog/bindings/video.lm2#L1905)

  ------------------------------------------------------------------------------

  **Result:** TRUE        stream is byte aligned
  FALSE       stream is not byte aligned

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdIsByteAligned`](../../docs/core_catalog/bindings/video.lm2#L1905):**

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

  Source: [h264bsd_stream.c:211](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_stream.c#L211) · [h264bsd_stream.h:65](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_stream.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_9d64f73680fc2cfa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdPredictSamples`](../../docs/core_catalog/bindings/video.lm2#L1313)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdPredictSamples`](../../docs/core_catalog/bindings/video.lm2#L1313):**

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

  Source: [h264bsd_reconstruct.c:1793](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L1793) · [h264bsd_reconstruct.h:52](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_e25035e4e205a74f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdPredictSamples](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L52)

- [`video\h264bsdShowBits32`](../../docs/core_catalog/bindings/video.lm2#L1916)

  ------------------------------------------------------------------------------

  **Result:** bits read from stream

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdShowBits32`](../../docs/core_catalog/bindings/video.lm2#L1916):**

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

  Source: [h264bsd_stream.c:94](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_stream.c#L94) · [h264bsd_stream.h:61](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_stream.h#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_8e743eec98933d86).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\jo_write_mpeg`](../../docs/core_catalog/bindings/video.lm2#L2336)

  To get a header file for this, either cut and paste the header, or create jo_mpeg.h, #define JO_MPEG_HEADER_FILE_ONLY, and then include jo_mpeg.c from it.

  **Call shape [`jo_write_mpeg`](../../docs/core_catalog/bindings/video.lm2#L2336):**

  ```lm2
  video\jo_mpeg\jo_write_mpeg(input_fp input_rgbx input_width input_height input_fps)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns false on failure

  </details>

  Source: [jo_mpeg.cpp:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_mpeg/jo_mpeg.cpp#L39) · [jo_mpeg.cpp:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_mpeg/jo_mpeg.cpp#L44)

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
          int: i 0
          while: i < 256
              pixels[4 * i] := 128
              pixels[4 * i + 1] := 128
              pixels[4 * i + 2] := 128
              pixels[4 * i + 3] := 255
              i += 1
          @Standard\File: file Standard\tmpfile()
          Standard\assert(file != 0)
          int: n 0
          while: n < 4
              video\jo_mpeg\jo_write_mpeg(file @pixels[0] 16 16 25)
              n += 1
          Standard\assert(Standard\fflush(file) = 0)
          Standard\rewind(file)
          @video\pl_mpeg\plm_buffer_t: buffer video\pl_mpeg\plm_buffer_create_with_file(file 0)
          Standard\assert(buffer != 0)
          @video\pl_mpeg\plm_video_t: decoder video\pl_mpeg\plm_video_create_with_buffer(buffer 1)
          Standard\assert(decoder != 0)
          video\pl_mpeg\plm_video_set_no_delay(decoder 1)
          n := 0
          while: n < 4
              @video\pl_mpeg\plm_frame_t: frame video\pl_mpeg\plm_video_decode(decoder)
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

- [`video\nestegg_free_packet`](../../docs/core_catalog/bindings/video.lm2#L3080)

  Destroy a nestegg_packet and free associated memory.

  **Call shape [`nestegg_free_packet`](../../docs/core_catalog/bindings/video.lm2#L3080):**

  ```lm2
  video\nestegg\nestegg_free_packet(input_packet)
  ```

  **C implementation:** [nestegg.c:3761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3761)

  Source: [nestegg.h:421](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L421) · [nestegg.h:423](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L423)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_143237ad0fb250a4).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_free_packet](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L423)

- [`video\nestegg_packet_additional_data`](../../docs/core_catalog/bindings/video.lm2#L2642)

  Get a pointer to additional data with identifier `id` of additional packet data. If `id` isn't present in the packet, returns -1.

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_packet_additional_data`](../../docs/core_catalog/bindings/video.lm2#L2642):**

  ```lm2
  video\nestegg\nestegg_packet_additional_data(input_packet input_id input_data input_length)
  ```

  **C implementation:** [nestegg.c:3854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3854)

  Source: [nestegg.h:472](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L472) · [nestegg.h:482](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L482)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_9def6d9d2205e8dc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_packet_additional_data](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L482)

- [`video\nestegg_packet_count`](../../docs/core_catalog/bindings/video.lm2#L2581)

  Query the number of data chunks contained in `packet.`

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_packet_count`](../../docs/core_catalog/bindings/video.lm2#L2581):**

  ```lm2
  video\nestegg\nestegg_packet_count(input_packet input_count)
  ```

  **C implementation:** [nestegg.c:3829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3829)

  Source: [nestegg.h:454](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L454) · [nestegg.h:459](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L459)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_4c74fcf8cb812ce7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_packet_count](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L459)

- [`video\nestegg_packet_data`](../../docs/core_catalog/bindings/video.lm2#L2660)

  Get a pointer to chunk number `item` of packet data.

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_packet_data`](../../docs/core_catalog/bindings/video.lm2#L2660):**

  ```lm2
  video\nestegg\nestegg_packet_data(input_packet input_item input_data input_length)
  ```

  **C implementation:** [nestegg.c:3836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3836)

  Source: [nestegg.h:461](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L461) · [nestegg.h:469](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L469)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_737b85f7fb38af76).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_packet_data](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L469)

- [`video\nestegg_packet_discard_padding`](../../docs/core_catalog/bindings/video.lm2#L2539)

  Returns discard_padding for given packet

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_packet_discard_padding`](../../docs/core_catalog/bindings/video.lm2#L2539):**

  ```lm2
  video\nestegg\nestegg_packet_discard_padding(input_packet input_discard_padding)
  ```

  **C implementation:** [nestegg.c:3804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3804)

  Source: [nestegg.h:485](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L485) · [nestegg.h:490](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L490)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_d49d119ea0ff5c8e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_packet_discard_padding](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L490)

- [`video\nestegg_packet_duration`](../../docs/core_catalog/bindings/video.lm2#L2608)

  Query the duration in nanoseconds of `packet.`

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_packet_duration`](../../docs/core_catalog/bindings/video.lm2#L2608):**

  ```lm2
  video\nestegg\nestegg_packet_duration(input_packet input_duration)
  ```

  **C implementation:** [nestegg.c:3795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3795)

  Source: [nestegg.h:447](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L447) · [nestegg.h:452](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L452)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_78230c810cfe533b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_packet_duration](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L452)

- [`video\nestegg_packet_encryption`](../../docs/core_catalog/bindings/video.lm2#L3063)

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

  **Call shape [`nestegg_packet_encryption`](../../docs/core_catalog/bindings/video.lm2#L3063):**

  ```lm2
  video\nestegg\nestegg_packet_encryption(input_packet)
  ```

  **C implementation:** [nestegg.c:3875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3875)

  Source: [nestegg.h:493](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L493) · [nestegg.h:504](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L504)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_fb7e74564808676f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_packet_encryption](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L504)

- [`video\nestegg_packet_end_offset`](../../docs/core_catalog/bindings/video.lm2#L2554)

  Query the logical stream position after a packet has been fully read. For SimpleBlock packets this is the end of the block; for BlockGroup packets this is the end of the entire group including any BlockDuration, ReferenceBlock, and BlockAdditions elements.

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_packet_end_offset`](../../docs/core_catalog/bindings/video.lm2#L2554):**

  ```lm2
  video\nestegg\nestegg_packet_end_offset(input_packet input_end_offset)
  ```

  **C implementation:** [nestegg.c:3822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3822)

  Source: [nestegg.h:538](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L538) · [nestegg.h:546](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L546)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_2a6d5f4302b3a832).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_packet_end_offset](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L546)

- [`video\nestegg_packet_iv`](../../docs/core_catalog/bindings/video.lm2#L2508)

  Query the IV for an encrypted packet. Expects a packet from an encrypted track, and will return error if given a packet that has no signal btye.

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_packet_iv`](../../docs/core_catalog/bindings/video.lm2#L2508):**

  ```lm2
  video\nestegg\nestegg_packet_iv(input_packet input_iv input_length)
  ```

  **C implementation:** [nestegg.c:3900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3900)

  Source: [nestegg.h:506](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L506) · [nestegg.h:515](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L515)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_c4695af0858ffc8b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_packet_iv](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L515)

- [`video\nestegg_packet_offsets`](../../docs/core_catalog/bindings/video.lm2#L2525)

  Query the packet for offsets.

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_packet_offsets`](../../docs/core_catalog/bindings/video.lm2#L2525):**

  ```lm2
  video\nestegg\nestegg_packet_offsets(input_packet input_partition_offsets input_num_offsets)
  ```

  **C implementation:** [nestegg.c:3924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3924)

  Source: [nestegg.h:518](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L518) · [nestegg.h:526](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L526)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_8d69ba33acb9ce16).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_packet_offsets](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L526)

- [`video\nestegg_packet_reference_block`](../../docs/core_catalog/bindings/video.lm2#L2567)

  Returns reference_block given packet

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_packet_reference_block`](../../docs/core_catalog/bindings/video.lm2#L2567):**

  ```lm2
  video\nestegg\nestegg_packet_reference_block(input_packet input_reference_block)
  ```

  **C implementation:** [nestegg.c:3813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3813)

  Source: [nestegg.h:530](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L530) · [nestegg.h:535](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L535)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_423ff4390deb92b0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_packet_reference_block](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L535)

- [`video\nestegg_packet_track`](../../docs/core_catalog/bindings/video.lm2#L2594)

  Query the track number of `packet.`

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_packet_track`](../../docs/core_catalog/bindings/video.lm2#L2594):**

  ```lm2
  video\nestegg\nestegg_packet_track(input_packet input_track)
  ```

  **C implementation:** [nestegg.c:3781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3781)

  Source: [nestegg.h:433](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L433) · [nestegg.h:438](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L438)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_e53b4d7e411647eb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_packet_track](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L438)

- [`video\nestegg_packet_tstamp`](../../docs/core_catalog/bindings/video.lm2#L2621)

  Query the timestamp in nanoseconds of `packet.`

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_packet_tstamp`](../../docs/core_catalog/bindings/video.lm2#L2621):**

  ```lm2
  video\nestegg\nestegg_packet_tstamp(input_packet input_tstamp)
  ```

  **C implementation:** [nestegg.c:3788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3788)

  Source: [nestegg.h:440](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L440) · [nestegg.h:445](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L445)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_7340c45ae49c9152).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_packet_tstamp](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L445)

- [`video\nestegg_read_last_packet`](../../docs/core_catalog/bindings/video.lm2#L2869)

  Read the last packet for a track without affecting current parser state.

  **Result:** 0       Success.
  -1      Error.

  **Call shape [`nestegg_read_last_packet`](../../docs/core_catalog/bindings/video.lm2#L2869):**

  ```lm2
  video\nestegg\nestegg_read_last_packet(input_context input_track input_packet)
  ```

  **C implementation:** [nestegg.c:3684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3684)

  Source: [nestegg.h:403](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L403) · [nestegg.h:409](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L409)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_84009f994768b882).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_read_last_packet](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L409)

- [`video\nestegg_read_packet`](../../docs/core_catalog/bindings/video.lm2#L2676)

  Read a packet of media data. A packet consists of one or more chunks of data associated with a single track. nestegg_read_packet should be called in a loop while the return value is 1 to drive the stream parser forward. @see nestegg_free_packet

  **Result:** 1 Additional packets may be read in subsequent calls.
  0 End of stream.
  -1 Error.

  **Call shape [`nestegg_read_packet`](../../docs/core_catalog/bindings/video.lm2#L2676):**

  ```lm2
  video\nestegg\nestegg_read_packet(input_context input_packet)
  ```

  **C implementation:** [nestegg.c:3444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3444)

  Source: [nestegg.h:392](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L392) · [nestegg.h:401](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L401)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_18b563ab2e1eae7f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_read_packet](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L401)

- [`video\nestegg_track_audio_params`](../../docs/core_catalog/bindings/video.lm2#L2837)

  Query the audio parameters specified by `track.`

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_track_audio_params`](../../docs/core_catalog/bindings/video.lm2#L2837):**

  ```lm2
  video\nestegg\nestegg_track_audio_params(input_context input_track input_params)
  ```

  **C implementation:** [nestegg.c:3280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3280)

  Source: [nestegg.h:345](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L345) · [nestegg.h:351](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L351)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_0d9c77ab854a72e4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_track_audio_params](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L351)

- [`video\nestegg_track_codec_data`](../../docs/core_catalog/bindings/video.lm2#L2940)

  Get a pointer to chunk number `item` of codec initialization data for track.

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_track_codec_data`](../../docs/core_catalog/bindings/video.lm2#L2940):**

  ```lm2
  video\nestegg\nestegg_track_codec_data(input_context input_track input_item input_data input_length)
  ```

  **C implementation:** [nestegg.c:3065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3065)

  Source: [nestegg.h:323](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L323) · [nestegg.h:333](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L333)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_0026c79e2638eb9e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_track_codec_data](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L333)

- [`video\nestegg_track_codec_data_count`](../../docs/core_catalog/bindings/video.lm2#L2886)

  Query the number of codec initialization chunks for `track.` Each chunk of data should be passed to the codec initialization functions in the order returned.

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_track_codec_data_count`](../../docs/core_catalog/bindings/video.lm2#L2886):**

  ```lm2
  video\nestegg\nestegg_track_codec_data_count(input_context input_track input_count)
  ```

  **C implementation:** [nestegg.c:3013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3013)

  Source: [nestegg.h:312](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L312) · [nestegg.h:320](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L320)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_671b2b4e6b37e393).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_track_codec_data_count](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L320)

- [`video\nestegg_track_codec_id`](../../docs/core_catalog/bindings/video.lm2#L2747)

  Query the codec ID specified by `track.`

  **Result:** #NESTEGG_CODEC_VP8     Track codec is VP8.
  #NESTEGG_CODEC_VP9     Track codec is VP9.
  #NESTEGG_CODEC_AV1     Track codec is AV1.
  #NESTEGG_CODEC_VORBIS  Track codec is Vorbis.
  #NESTEGG_CODEC_OPUS    Track codec is Opus.
  #NESTEGG_CODEC_UNKNOWN Track codec is unknown.
  -1 Error.

  **Call shape [`nestegg_track_codec_id`](../../docs/core_catalog/bindings/video.lm2#L2747):**

  ```lm2
  video\nestegg\nestegg_track_codec_id(input_context input_track)
  ```

  **C implementation:** [nestegg.c:2956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-2956)

  Source: [nestegg.h:300](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L300) · [nestegg.h:310](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L310)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_78dc994acee1cd41).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_track_codec_id](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L310)

- [`video\nestegg_track_content_enc_key_id`](../../docs/core_catalog/bindings/video.lm2#L2799)

  Query the ContentEncKeyId for `track.` Will return an error if the track in not encrypted, or is not recognized.

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_track_content_enc_key_id`](../../docs/core_catalog/bindings/video.lm2#L2799):**

  ```lm2
  video\nestegg\nestegg_track_content_enc_key_id(input_context input_track input_content_enc_key_id input_content_enc_key_id_length)
  ```

  **C implementation:** [nestegg.c:3347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3347)

  Source: [nestegg.h:363](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L363) · [nestegg.h:372](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L372)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_539a23147bacaa97).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_track_content_enc_key_id](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L372)

- [`video\nestegg_track_count`](../../docs/core_catalog/bindings/video.lm2#L2690)

  Query the number of tracks in the media stream.

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_track_count`](../../docs/core_catalog/bindings/video.lm2#L2690):**

  ```lm2
  video\nestegg\nestegg_track_count(input_context input_tracks)
  ```

  **C implementation:** [nestegg.c:2796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-2796)

  Source: [nestegg.h:251](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L251) · [nestegg.h:256](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L256)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_733291c55bf38748).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_track_count](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L256)

- [`video\nestegg_track_default_duration`](../../docs/core_catalog/bindings/video.lm2#L2903)

  Query the default frame duration for `track.` For a video track, this is typically the inverse of the video frame rate.

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_track_default_duration`](../../docs/core_catalog/bindings/video.lm2#L2903):**

  ```lm2
  video\nestegg\nestegg_track_default_duration(input_context input_track input_duration)
  ```

  **C implementation:** [nestegg.c:3419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3419)

  Source: [nestegg.h:376](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L376) · [nestegg.h:383](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L383)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_7822adac378c2a23).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_track_default_duration](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L383)

- [`video\nestegg_track_encoding`](../../docs/core_catalog/bindings/video.lm2#L2756)

  Query the encoding status for `track.` If a track has multiple encodings the first will be returned.

  **Result:** #NESTEGG_ENCODING_COMPRESSION The track is compressed, but not encrypted.
  #NESTEGG_ENCODING_ENCRYPTION The track is encrypted and compressed.
  -1 Error.

  **Call shape [`nestegg_track_encoding`](../../docs/core_catalog/bindings/video.lm2#L2756):**

  ```lm2
  video\nestegg\nestegg_track_encoding(input_context input_track)
  ```

  **C implementation:** [nestegg.c:3317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3317)

  Source: [nestegg.h:354](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L354) · [nestegg.h:361](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L361)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_2841089fd82ca616).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_track_encoding](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L361)

- [`video\nestegg_track_type`](../../docs/core_catalog/bindings/video.lm2#L2765)

  Query the type specified by `track.`

  **Result:** #NESTEGG_TRACK_VIDEO   Track type is video.
  #NESTEGG_TRACK_AUDIO   Track type is audio.
  #NESTEGG_TRACK_UNKNOWN Track type is unknown.
  -1 Error.

  **Call shape [`nestegg_track_type`](../../docs/core_catalog/bindings/video.lm2#L2765):**

  ```lm2
  video\nestegg\nestegg_track_type(input_context input_track)
  ```

  **C implementation:** [nestegg.c:2934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-2934)

  Source: [nestegg.h:291](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L291) · [nestegg.h:298](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L298)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_8c60cd4a03dcbfe9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_track_type](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L298)

- [`video\nestegg_track_video_params`](../../docs/core_catalog/bindings/video.lm2#L2853)

  Query the video parameters specified by `track.`

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_track_video_params`](../../docs/core_catalog/bindings/video.lm2#L2853):**

  ```lm2
  video\nestegg\nestegg_track_video_params(input_context input_track input_params)
  ```

  **C implementation:** [nestegg.c:3146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3146)

  Source: [nestegg.h:336](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L336) · [nestegg.h:342](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L342)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_086d87a73a2b1579).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_track_video_params](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L342)

- [`video\plm_audio_create_with_buffer`](../../docs/core_catalog/bindings/video.lm2#L3245)

  ----------------------------------------------------------------------------- plm_audio public API Decode MPEG-1 Audio Layer II ("mp2") data into raw samples

  **Call shape [`plm_audio_create_with_buffer`](../../docs/core_catalog/bindings/video.lm2#L3245):**

  ```lm2
  video\pl_mpeg\plm_audio_create_with_buffer(input_buffer input_destroy_when_done)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create an audio decoder with a plm_buffer as source.

  </details>

  **Implementation in header:** [pl_mpeg.h:3893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3893)

  Source: [pl_mpeg.h:755](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L755) · [pl_mpeg.h:762](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L762)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_069b75a031c88c74).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_audio_create_with_buffer](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L762)

- [`video\plm_audio_destroy`](../../docs/core_catalog/bindings/video.lm2#L3802)

  Destroy an audio decoder and free all data.

  **Call shape [`plm_audio_destroy`](../../docs/core_catalog/bindings/video.lm2#L3802):**

  ```lm2
  video\pl_mpeg\plm_audio_destroy(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:3911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3911)

  Source: [pl_mpeg.h:765](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L765) · [pl_mpeg.h:767](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L767)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_053deaeba3faa106).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_audio_destroy](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L767)

- [`video\plm_audio_get_samplerate`](../../docs/core_catalog/bindings/video.lm2#L3769)

  Get the samplerate in samples per second.

  **Call shape [`plm_audio_get_samplerate`](../../docs/core_catalog/bindings/video.lm2#L3769):**

  ```lm2
  video\pl_mpeg\plm_audio_get_samplerate(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:3927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3927)

  Source: [pl_mpeg.h:776](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L776) · [pl_mpeg.h:778](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L778)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_11ef164780a01045).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_audio_get_samplerate](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L778)

- [`video\plm_audio_get_time`](../../docs/core_catalog/bindings/video.lm2#L3759)

  Get the current internal time in seconds.

  **Call shape [`plm_audio_get_time`](../../docs/core_catalog/bindings/video.lm2#L3759):**

  ```lm2
  video\pl_mpeg\plm_audio_get_time(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:3933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3933)

  Source: [pl_mpeg.h:781](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L781) · [pl_mpeg.h:783](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L783)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_cb99f7a37620782f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_audio_get_time](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L783)

- [`video\plm_audio_has_ended`](../../docs/core_catalog/bindings/video.lm2#L3775)

  Get whether the file has ended. This will be cleared on rewind.

  **Call shape [`plm_audio_has_ended`](../../docs/core_catalog/bindings/video.lm2#L3775):**

  ```lm2
  video\pl_mpeg\plm_audio_has_ended(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:3950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3950)

  Source: [pl_mpeg.h:798](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L798) · [pl_mpeg.h:800](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L800)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_a3e0510b7b0e4cde).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_audio_has_ended](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L800)

- [`video\plm_audio_has_header`](../../docs/core_catalog/bindings/video.lm2#L3781)

  Get whether a frame header was found and we can accurately report on samplerate.

  **Call shape [`plm_audio_has_header`](../../docs/core_catalog/bindings/video.lm2#L3781):**

  ```lm2
  video\pl_mpeg\plm_audio_has_header(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:3918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3918)

  Source: [pl_mpeg.h:770](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L770) · [pl_mpeg.h:773](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L773)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_a3277ed03bad6044).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_audio_has_header](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L773)

- [`video\plm_audio_rewind`](../../docs/core_catalog/bindings/video.lm2#L3808)

  Rewind the internal buffer. See plm_buffer_rewind().

  **Call shape [`plm_audio_rewind`](../../docs/core_catalog/bindings/video.lm2#L3808):**

  ```lm2
  video\pl_mpeg\plm_audio_rewind(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:3943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3943)

  Source: [pl_mpeg.h:793](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L793) · [pl_mpeg.h:795](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L795)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_10533d82417182c9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_audio_rewind](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L795)

- [`video\plm_audio_set_time`](../../docs/core_catalog/bindings/video.lm2#L3231)

  Set the current internal time in seconds. This is only useful when you manipulate the underlying video buffer and want to enforce a correct timestamps.

  **Call shape [`plm_audio_set_time`](../../docs/core_catalog/bindings/video.lm2#L3231):**

  ```lm2
  video\pl_mpeg\plm_audio_set_time(input_self input_time)
  ```

  **Implementation in header:** [pl_mpeg.h:3937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3937)

  Source: [pl_mpeg.h:786](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L786) · [pl_mpeg.h:790](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L790)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_0fa71fd8d5709c4d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_audio_set_time](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L790)

- [`video\plm_buffer_create_for_appending`](../../docs/core_catalog/bindings/video.lm2#L4157)

  Create an empty buffer with an initial capacity. The buffer will grow as needed. Decoded data will *not* be discarded. This can be used when loading a file over the network, without needing to throttle the download. It also allows for seeking in the already loaded data.

  **Call shape [`plm_buffer_create_for_appending`](../../docs/core_catalog/bindings/video.lm2#L4157):**

  ```lm2
  video\pl_mpeg\plm_buffer_create_for_appending(input_initial_capacity)
  ```

  **Implementation in header:** [pl_mpeg.h:1506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1506)

  Source: [pl_mpeg.h:522](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L522) · [pl_mpeg.h:527](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L527)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_a447e25b0efec4e4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_buffer_create_for_appending](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L527)

- [`video\plm_buffer_create_with_callbacks`](../../docs/core_catalog/bindings/video.lm2#L3191)

  **Call shape [`plm_buffer_create_with_callbacks`](../../docs/core_catalog/bindings/video.lm2#L3191):**

  ```lm2
  video\pl_mpeg\plm_buffer_create_with_callbacks(input_load_callback input_seek_callback input_tell_callback input_length input_user)
  ```

  **Implementation in header:** [pl_mpeg.h:1465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1465)

  Source: [pl_mpeg.h:499](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L499)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_1976bae8d7aa807b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_buffer_create_with_callbacks](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L499)

- [`video\plm_buffer_create_with_capacity`](../../docs/core_catalog/bindings/video.lm2#L4145)

  Create an empty buffer with an initial capacity. The buffer will grow as needed. Data that has already been read, will be discarded.

  **Call shape [`plm_buffer_create_with_capacity`](../../docs/core_catalog/bindings/video.lm2#L4145):**

  ```lm2
  video\pl_mpeg\plm_buffer_create_with_capacity(input_capacity)
  ```

  **Implementation in header:** [pl_mpeg.h:1495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1495)

  Source: [pl_mpeg.h:516](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L516) · [pl_mpeg.h:519](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L519)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_dd657ffc66c42088).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_buffer_create_with_capacity](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L519)

- [`video\plm_buffer_create_with_file`](../../docs/core_catalog/bindings/video.lm2#L3205)

  Create a buffer instance with a file handle. Pass TRUE to close_when_done to let plmpeg call fclose() on the handle when plm_destroy() is called.

  **Call shape [`plm_buffer_create_with_file`](../../docs/core_catalog/bindings/video.lm2#L3205):**

  ```lm2
  video\pl_mpeg\plm_buffer_create_with_file(input_fh input_close_when_done)
  ```

  **Implementation in header:** [pl_mpeg.h:1446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1446)

  Source: [pl_mpeg.h:486](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L486) · [pl_mpeg.h:489](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L489)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_b246fecd1b92d4d0).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_buffer_create_with_file](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L489)

- [`video\plm_buffer_create_with_filename`](../../docs/core_catalog/bindings/video.lm2#L3163)

  Create a buffer instance with a filename. Returns NULL if the file could not be opened.

  **Call shape [`plm_buffer_create_with_filename`](../../docs/core_catalog/bindings/video.lm2#L3163):**

  ```lm2
  video\pl_mpeg\plm_buffer_create_with_filename(input_filename)
  ```

  **Implementation in header:** [pl_mpeg.h:1438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1438)

  Source: [pl_mpeg.h:480](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L480) · [pl_mpeg.h:483](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L483)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_ad3db3ce5a92323d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_buffer_create_with_filename](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L483)

- [`video\plm_buffer_create_with_memory`](../../docs/core_catalog/bindings/video.lm2#L3605)

  Create a buffer instance with a pointer to memory as source. This assumes the whole file is in memory. The bytes are not copied. Pass 1 to free_when_done to let plmpeg call free() on the pointer when plm_destroy() is called.

  **Call shape [`plm_buffer_create_with_memory`](../../docs/core_catalog/bindings/video.lm2#L3605):**

  ```lm2
  video\pl_mpeg\plm_buffer_create_with_memory(input_bytes input_length input_free_when_done)
  ```

  **Implementation in header:** [pl_mpeg.h:1482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1482)

  Source: [pl_mpeg.h:508](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L508) · [pl_mpeg.h:513](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L513)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_d6c4353762a6f289).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_buffer_create_with_memory](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L513)

- [`video\plm_buffer_destroy`](../../docs/core_catalog/bindings/video.lm2#L3845)

  Destroy a buffer instance and free all data

  **Call shape [`plm_buffer_destroy`](../../docs/core_catalog/bindings/video.lm2#L3845):**

  ```lm2
  video\pl_mpeg\plm_buffer_destroy(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1513)

  Source: [pl_mpeg.h:530](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L530) · [pl_mpeg.h:532](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L532)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_50787de5dbd19a09).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_buffer_destroy](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L532)

- [`video\plm_buffer_get_remaining`](../../docs/core_catalog/bindings/video.lm2#L3829)

  Get the number of remaining (yet unread) bytes in the buffer. This can be useful to throttle writing.

  **Call shape [`plm_buffer_get_remaining`](../../docs/core_catalog/bindings/video.lm2#L3829):**

  ```lm2
  video\pl_mpeg\plm_buffer_get_remaining(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1531)

  Source: [pl_mpeg.h:569](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L569) · [pl_mpeg.h:572](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L572)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_c159a44fbad96ea6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_buffer_get_remaining](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L572)

- [`video\plm_buffer_get_size`](../../docs/core_catalog/bindings/video.lm2#L3836)

  Get the total size. For files, this returns the file size. For all other types it returns the number of bytes currently in the buffer.

  **Call shape [`plm_buffer_get_size`](../../docs/core_catalog/bindings/video.lm2#L3836):**

  ```lm2
  video\pl_mpeg\plm_buffer_get_size(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1525)

  Source: [pl_mpeg.h:563](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L563) · [pl_mpeg.h:566](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L566)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_01d9d42dce989a2a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_buffer_get_size](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L566)

- [`video\plm_buffer_has_ended`](../../docs/core_catalog/bindings/video.lm2#L3819)

  Get whether the read position of the buffer is at the end and no more data is expected.

  **Call shape [`plm_buffer_has_ended`](../../docs/core_catalog/bindings/video.lm2#L3819):**

  ```lm2
  video\pl_mpeg\plm_buffer_has_ended(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1652)

  Source: [pl_mpeg.h:575](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L575) · [pl_mpeg.h:578](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L578)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_bdce68cb95f8b864).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_buffer_has_ended](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L578)

- [`video\plm_buffer_rewind`](../../docs/core_catalog/bindings/video.lm2#L3852)

  Rewind the buffer back to the beginning. When loading from a file handle, this also seeks to the beginning of the file.

  **Call shape [`plm_buffer_rewind`](../../docs/core_catalog/bindings/video.lm2#L3852):**

  ```lm2
  video\pl_mpeg\plm_buffer_rewind(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1577)

  Source: [pl_mpeg.h:557](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L557) · [pl_mpeg.h:560](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L560)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_7979f7ce9b96548a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_buffer_rewind](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L560)

- [`video\plm_buffer_set_load_callback`](../../docs/core_catalog/bindings/video.lm2#L3298)

  Set a callback that is called whenever the buffer needs more data

  **Call shape [`plm_buffer_set_load_callback`](../../docs/core_catalog/bindings/video.lm2#L3298):**

  ```lm2
  video\pl_mpeg\plm_buffer_set_load_callback(input_self input_fp input_user)
  ```

  **Implementation in header:** [pl_mpeg.h:1572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1572)

  Source: [pl_mpeg.h:552](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L552) · [pl_mpeg.h:554](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L554)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_f09a8dfede7ffa01).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_buffer_set_load_callback](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L554)

- [`video\plm_buffer_signal_end`](../../docs/core_catalog/bindings/video.lm2#L3860)

  Mark the current byte length as the end of this buffer and signal that no more data is expected to be written to it. This function should be called just after the last plm_buffer_write(). For _with_capacity buffers, this is cleared on a plm_buffer_rewind().

  **Call shape [`plm_buffer_signal_end`](../../docs/core_catalog/bindings/video.lm2#L3860):**

  ```lm2
  video\pl_mpeg\plm_buffer_signal_end(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1568)

  Source: [pl_mpeg.h:544](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L544) · [pl_mpeg.h:549](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_2c9400114d09370b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_buffer_signal_end](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L549)

- [`video\plm_buffer_write`](../../docs/core_catalog/bindings/video.lm2#L3315)

  Copy data into the buffer. If the data to be written is larger than the available space, the buffer will realloc() with a larger capacity. Returns the number of bytes written. This will always be the same as the passed in length, except when the buffer was created _with_memory() for which _write() is forbidden.

  **Call shape [`plm_buffer_write`](../../docs/core_catalog/bindings/video.lm2#L3315):**

  ```lm2
  video\pl_mpeg\plm_buffer_write(input_self input_bytes input_length)
  ```

  **Implementation in header:** [pl_mpeg.h:1535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1535)

  Source: [pl_mpeg.h:535](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L535) · [pl_mpeg.h:541](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L541)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_a488ad56c0c1531f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_buffer_write](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L541)

- [`video\plm_create_with_buffer`](../../docs/core_catalog/bindings/video.lm2#L3271)

  Create a plmpeg instance with a plm_buffer as source. Pass TRUE to destroy_when_done to let plmpeg call plm_buffer_destroy() on the buffer when plm_destroy() is called.

  **Call shape [`plm_create_with_buffer`](../../docs/core_catalog/bindings/video.lm2#L3271):**

  ```lm2
  video\pl_mpeg\plm_create_with_buffer(input_buffer input_destroy_when_done)
  ```

  **Implementation in header:** [pl_mpeg.h:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-907)

  Source: [pl_mpeg.h:287](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L287) · [pl_mpeg.h:291](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L291)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_2c17d8d8fba73a68).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_create_with_buffer](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L291)

- [`video\plm_create_with_file`](../../docs/core_catalog/bindings/video.lm2#L3218)

  Create a plmpeg instance with a file handle. Pass TRUE to close_when_done to let plmpeg call fclose() on the handle when plm_destroy() is called.

  **Call shape [`plm_create_with_file`](../../docs/core_catalog/bindings/video.lm2#L3218):**

  ```lm2
  video\pl_mpeg\plm_create_with_file(input_fh input_close_when_done)
  ```

  **Implementation in header:** [pl_mpeg.h:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-895)

  Source: [pl_mpeg.h:271](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L271) · [pl_mpeg.h:274](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L274)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_4040ce82df5de804).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_create_with_file](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L274)

- [`video\plm_create_with_filename`](../../docs/core_catalog/bindings/video.lm2#L3173)

  Create a plmpeg instance with a filename. Returns NULL if the file could not be opened.

  **Call shape [`plm_create_with_filename`](../../docs/core_catalog/bindings/video.lm2#L3173):**

  ```lm2
  video\pl_mpeg\plm_create_with_filename(input_filename)
  ```

  **Implementation in header:** [pl_mpeg.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-887)

  Source: [pl_mpeg.h:265](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L265) · [pl_mpeg.h:268](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L268)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_182ac8f25fea5e32).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_create_with_filename](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L268)

- [`video\plm_create_with_memory`](../../docs/core_catalog/bindings/video.lm2#L3618)

  **Call shape [`plm_create_with_memory`](../../docs/core_catalog/bindings/video.lm2#L3618):**

  ```lm2
  video\pl_mpeg\plm_create_with_memory(input_bytes input_length input_free_when_done)
  ```

  **Implementation in header:** [pl_mpeg.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-902)

  Source: [pl_mpeg.h:284](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L284)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_f42e08836ef9cf52).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_create_with_memory](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L284)

- [`video\plm_demux_create`](../../docs/core_catalog/bindings/video.lm2#L3258)

  Create a demuxer with a plm_buffer as source. This will also attempt to read the pack and system headers from the buffer.

  **Call shape [`plm_demux_create`](../../docs/core_catalog/bindings/video.lm2#L3258):**

  ```lm2
  video\pl_mpeg\plm_demux_create(input_buffer input_destroy_when_done)
  ```

  **Implementation in header:** [pl_mpeg.h:1817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1817)

  Source: [pl_mpeg.h:597](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L597) · [pl_mpeg.h:600](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L600)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_f5a8a67966f42592).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_demux_create](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L600)

- [`video\plm_demux_destroy`](../../docs/core_catalog/bindings/video.lm2#L3912)

  Destroy a demuxer and free all data.

  **Call shape [`plm_demux_destroy`](../../docs/core_catalog/bindings/video.lm2#L3912):**

  ```lm2
  video\pl_mpeg\plm_demux_destroy(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1832)

  Source: [pl_mpeg.h:603](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L603) · [pl_mpeg.h:605](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L605)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_d008ad1c504102dc).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_demux_destroy](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L605)

- [`video\plm_demux_get_duration`](../../docs/core_catalog/bindings/video.lm2#L3349)

  Get the duration for the specified packet type - i.e. the span between the the first PTS and the last PTS in the data source. This only makes sense when the underlying data source is a file or fixed memory.

  **Call shape [`plm_demux_get_duration`](../../docs/core_catalog/bindings/video.lm2#L3349):**

  ```lm2
  video\pl_mpeg\plm_demux_get_duration(input_self input_type)
  ```

  **Implementation in header:** [pl_mpeg.h:1987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1987)

  Source: [pl_mpeg.h:657](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L657) · [pl_mpeg.h:661](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L661)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_31e779aa19ca91b9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_demux_get_duration](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L661)

- [`video\plm_demux_get_num_audio_streams`](../../docs/core_catalog/bindings/video.lm2#L3872)

  Returns the number of audio streams found in the system header. This will attempt to read the system header if non is present yet.

  **Call shape [`plm_demux_get_num_audio_streams`](../../docs/core_catalog/bindings/video.lm2#L3872):**

  ```lm2
  video\pl_mpeg\plm_demux_get_num_audio_streams(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1938)

  Source: [pl_mpeg.h:626](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L626) · [pl_mpeg.h:629](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L629)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_7c60ca4ad735e4e9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_demux_get_num_audio_streams](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L629)

- [`video\plm_demux_get_num_video_streams`](../../docs/core_catalog/bindings/video.lm2#L3879)

  Returns the number of video streams found in the system header. This will attempt to read the system header if non is present yet.

  **Call shape [`plm_demux_get_num_video_streams`](../../docs/core_catalog/bindings/video.lm2#L3879):**

  ```lm2
  video\pl_mpeg\plm_demux_get_num_video_streams(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1932)

  Source: [pl_mpeg.h:620](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L620) · [pl_mpeg.h:623](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L623)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_1a5a933363b88348).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_demux_get_num_video_streams](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L623)

- [`video\plm_demux_get_start_time`](../../docs/core_catalog/bindings/video.lm2#L3357)

  Get the PTS of the first packet of this type. Returns PLM_PACKET_INVALID_TS if not packet of this packet type can be found.

  **Call shape [`plm_demux_get_start_time`](../../docs/core_catalog/bindings/video.lm2#L3357):**

  ```lm2
  video\pl_mpeg\plm_demux_get_start_time(input_self input_type)
  ```

  **Implementation in header:** [pl_mpeg.h:1962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1962)

  Source: [pl_mpeg.h:651](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L651) · [pl_mpeg.h:654](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L654)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_0daf4d70df4f7909).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_demux_get_start_time](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L654)

- [`video\plm_demux_has_ended`](../../docs/core_catalog/bindings/video.lm2#L3885)

  Get whether the file has ended. This will be cleared on seeking or rewind.

  **Call shape [`plm_demux_has_ended`](../../docs/core_catalog/bindings/video.lm2#L3885):**

  ```lm2
  video\pl_mpeg\plm_demux_has_ended(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1951)

  Source: [pl_mpeg.h:637](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L637) · [pl_mpeg.h:639](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L639)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_9c16ce7d8175f533).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_demux_has_ended](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L639)

- [`video\plm_demux_has_headers`](../../docs/core_catalog/bindings/video.lm2#L3892)

  Returns TRUE/FALSE whether pack and system headers have been found. This will attempt to read the headers if non are present yet.

  **Call shape [`plm_demux_has_headers`](../../docs/core_catalog/bindings/video.lm2#L3892):**

  ```lm2
  video\pl_mpeg\plm_demux_has_headers(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1839)

  Source: [pl_mpeg.h:608](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L608) · [pl_mpeg.h:611](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L611)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_0532dca61ee4c304).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_demux_has_headers](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L611)

- [`video\plm_demux_probe`](../../docs/core_catalog/bindings/video.lm2#L3370)

  Probe the file for the actual number of video/audio streams. See plm_probe() for the details.

  **Call shape [`plm_demux_probe`](../../docs/core_catalog/bindings/video.lm2#L3370):**

  ```lm2
  video\pl_mpeg\plm_demux_probe(input_self input_probesize)
  ```

  **Implementation in header:** [pl_mpeg.h:1899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1899)

  Source: [pl_mpeg.h:614](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L614) · [pl_mpeg.h:617](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L617)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_967b052762243906).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_demux_probe](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L617)

- [`video\plm_demux_rewind`](../../docs/core_catalog/bindings/video.lm2#L3918)

  Rewind the internal buffer. See plm_buffer_rewind().

  **Call shape [`plm_demux_rewind`](../../docs/core_catalog/bindings/video.lm2#L3918):**

  ```lm2
  video\pl_mpeg\plm_demux_rewind(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1944)

  Source: [pl_mpeg.h:632](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L632) · [pl_mpeg.h:634](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L634)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_0aa69290c982a0b9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_demux_rewind](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L634)

- [`video\plm_destroy`](../../docs/core_catalog/bindings/video.lm2#L4052)

  Destroy a plmpeg instance and free all data.

  **Call shape [`plm_destroy`](../../docs/core_catalog/bindings/video.lm2#L4052):**

  ```lm2
  video\pl_mpeg\plm_destroy(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-954)

  Source: [pl_mpeg.h:294](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L294) · [pl_mpeg.h:296](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L296)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_6922b3d0e9e7665f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_destroy](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L296)

- [`video\plm_get_audio_enabled`](../../docs/core_catalog/bindings/video.lm2#L3964)

  Get or set whether audio decoding is enabled. Default TRUE.

  **Call shape [`plm_get_audio_enabled`](../../docs/core_catalog/bindings/video.lm2#L3964):**

  ```lm2
  video\pl_mpeg\plm_get_audio_enabled(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-966)

  Source: [pl_mpeg.h:346](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L346) · [pl_mpeg.h:348](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L348)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_86e01681d18ff23f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_get_audio_enabled](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L348)

- [`video\plm_get_audio_lead_time`](../../docs/core_catalog/bindings/video.lm2#L3931)

  Get or set the audio lead time in seconds - the time in which audio samples are decoded in advance (or behind) the video decode time. Typically this should be set to the duration of the buffer of the audio API that you use for output. E.g. for SDL2: (SDL_AudioSpec.samples / samplerate)

  **Call shape [`plm_get_audio_lead_time`](../../docs/core_catalog/bindings/video.lm2#L3931):**

  ```lm2
  video\pl_mpeg\plm_get_audio_lead_time(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1080)

  Source: [pl_mpeg.h:367](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L367) · [pl_mpeg.h:372](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L372)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_d1cacc8d060b0758).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_get_audio_lead_time](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L372)

- [`video\plm_get_duration`](../../docs/core_catalog/bindings/video.lm2#L3937)

  Get the video duration of the underlying source in seconds.

  **Call shape [`plm_get_duration`](../../docs/core_catalog/bindings/video.lm2#L3937):**

  ```lm2
  video\pl_mpeg\plm_get_duration(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1092)

  Source: [pl_mpeg.h:381](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L381) · [pl_mpeg.h:383](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L383)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_aee552ab05c45083).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_get_duration](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L383)

- [`video\plm_get_height`](../../docs/core_catalog/bindings/video.lm2#L3969)

  **Call shape [`plm_get_height`](../../docs/core_catalog/bindings/video.lm2#L3969):**

  ```lm2
  video\pl_mpeg\plm_get_height(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1052)

  Source: [pl_mpeg.h:337](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L337)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_28bb0608cd62b4c5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_get_height](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L337)

- [`video\plm_get_loop`](../../docs/core_catalog/bindings/video.lm2#L3975)

  Get or set looping. Default FALSE.

  **Call shape [`plm_get_loop`](../../docs/core_catalog/bindings/video.lm2#L3975):**

  ```lm2
  video\pl_mpeg\plm_get_loop(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1110)

  Source: [pl_mpeg.h:391](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L391) · [pl_mpeg.h:393](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L393)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_86da7d4d60042602).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_get_loop](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L393)

- [`video\plm_get_num_audio_streams`](../../docs/core_catalog/bindings/video.lm2#L3981)

  Get the number of audio streams (0--4) reported in the system header.

  **Call shape [`plm_get_num_audio_streams`](../../docs/core_catalog/bindings/video.lm2#L3981):**

  ```lm2
  video\pl_mpeg\plm_get_num_audio_streams(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1070)

  Source: [pl_mpeg.h:352](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L352) · [pl_mpeg.h:354](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L354)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_860b1a429f673c19).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_get_num_audio_streams](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L354)

- [`video\plm_get_num_video_streams`](../../docs/core_catalog/bindings/video.lm2#L3987)

  Get the number of video streams (0--1) reported in the system header.

  **Call shape [`plm_get_num_video_streams`](../../docs/core_catalog/bindings/video.lm2#L3987):**

  ```lm2
  video\pl_mpeg\plm_get_num_video_streams(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1042)

  Source: [pl_mpeg.h:329](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L329) · [pl_mpeg.h:331](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L331)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_ffb63fc99d8ef8fa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_get_num_video_streams](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L331)

- [`video\plm_get_pixel_aspect_ratio`](../../docs/core_catalog/bindings/video.lm2#L3948)

  **Call shape [`plm_get_pixel_aspect_ratio`](../../docs/core_catalog/bindings/video.lm2#L3948):**

  ```lm2
  video\pl_mpeg\plm_get_pixel_aspect_ratio(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1064)

  Source: [pl_mpeg.h:338](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L338)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_90f78347d7f64958).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_get_pixel_aspect_ratio](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L338)

- [`video\plm_get_samplerate`](../../docs/core_catalog/bindings/video.lm2#L3993)

  Get the samplerate of the audio stream in samples per second.

  **Call shape [`plm_get_samplerate`](../../docs/core_catalog/bindings/video.lm2#L3993):**

  ```lm2
  video\pl_mpeg\plm_get_samplerate(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1074)

  Source: [pl_mpeg.h:362](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L362) · [pl_mpeg.h:364](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L364)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_785bb36ad875df54).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_get_samplerate](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L364)

- [`video\plm_get_time`](../../docs/core_catalog/bindings/video.lm2#L3954)

  Get the current internal time in seconds.

  **Call shape [`plm_get_time`](../../docs/core_catalog/bindings/video.lm2#L3954):**

  ```lm2
  video\pl_mpeg\plm_get_time(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1088)

  Source: [pl_mpeg.h:376](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L376) · [pl_mpeg.h:378](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L378)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_872744fe18a24380).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_get_time](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L378)

- [`video\plm_get_video_enabled`](../../docs/core_catalog/bindings/video.lm2#L3999)

  Get or set whether video decoding is enabled. Default TRUE.

  **Call shape [`plm_get_video_enabled`](../../docs/core_catalog/bindings/video.lm2#L3999):**

  ```lm2
  video\pl_mpeg\plm_get_video_enabled(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1025)

  Source: [pl_mpeg.h:323](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L323) · [pl_mpeg.h:325](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L325)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_f52200e7db50ceb2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_get_video_enabled](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L325)

- [`video\plm_get_width`](../../docs/core_catalog/bindings/video.lm2#L4005)

  Get the display width/height of the video stream.

  **Call shape [`plm_get_width`](../../docs/core_catalog/bindings/video.lm2#L4005):**

  ```lm2
  video\pl_mpeg\plm_get_width(input_self)
  ```

  <a id="worked-capi_8f743c3fad5bb492"></a>
  **LMX example · `plm_get_width`**

  Compare the result of `plm_get_width` with a threshold of 16, including the boundary.

  ```lm2
  int: measured video\pl_mpeg\plm_get_width(self)
  int: atLeast16 measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **Implementation in header:** [pl_mpeg.h:1046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1046)

  Source: [pl_mpeg.h:334](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L334) · [pl_mpeg.h:336](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L336)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_8f743c3fad5bb492).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_get_width](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L336)

- [`video\plm_has_ended`](../../docs/core_catalog/bindings/video.lm2#L4011)

  Get whether the file has ended. If looping is enabled, this will always return FALSE.

  **Call shape [`plm_has_ended`](../../docs/core_catalog/bindings/video.lm2#L4011):**

  ```lm2
  video\pl_mpeg\plm_has_ended(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1118)

  Source: [pl_mpeg.h:397](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L397) · [pl_mpeg.h:400](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L400)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_e77be6bab6615cb1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_has_ended](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L400)

- [`video\plm_has_headers`](../../docs/core_catalog/bindings/video.lm2#L4019)

  Get whether we have headers on all available streams and we can report the number of video/audio streams, video dimensions, framerate and audio samplerate. This returns FALSE if the file is not an MPEG-PS file or - when not using a file as source - when not enough data is available yet.

  **Call shape [`plm_has_headers`](../../docs/core_catalog/bindings/video.lm2#L4019):**

  ```lm2
  video\pl_mpeg\plm_has_headers(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-970)

  Source: [pl_mpeg.h:299](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L299) · [pl_mpeg.h:305](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L305)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_c1b3a46a4f36eec3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_has_headers](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L305)

- [`video\plm_probe`](../../docs/core_catalog/bindings/video.lm2#L3563)

  Probe the MPEG-PS data to find the actual number of video and audio streams within the buffer. For certain files (e.g. VideoCD) this can be more accurate than just reading the number of streams from the headers.

  **Call shape [`plm_probe`](../../docs/core_catalog/bindings/video.lm2#L3563):**

  ```lm2
  video\pl_mpeg\plm_probe(input_self input_probesize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Probe the MPEG-PS data to find the actual number of video and audio streams within the buffer. For certain files (e.g. VideoCD) this can be more accurate than just reading the number of streams from the headers.

  This should only be used when the underlying plm_buffer is seekable, i.e. for files, fixed memory buffers or _for_appending buffers. If used with dynamic memory buffers it will skip decoding the probesize! The necessary probesize is dependent on the files you expect to read.

  Usually a few hundred KB should be enough to find all streams. Use plm_get_num_{audio|video}_streams() afterwards to get the number of streams in the file. Returns TRUE if any streams were found within the probesize.

  </details>

  **Implementation in header:** [pl_mpeg.h:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-989)

  Source: [pl_mpeg.h:308](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L308) · [pl_mpeg.h:320](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L320)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_7bc68a7c90d49306).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_probe](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L320)

- [`video\plm_rewind`](../../docs/core_catalog/bindings/video.lm2#L4058)

  Rewind all buffers back to the beginning.

  **Call shape [`plm_rewind`](../../docs/core_catalog/bindings/video.lm2#L4058):**

  ```lm2
  video\pl_mpeg\plm_rewind(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1096)

  Source: [pl_mpeg.h:386](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L386) · [pl_mpeg.h:388](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L388)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_f1c5281c45eeb337).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_rewind](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L388)

- [`video\plm_set_audio_enabled`](../../docs/core_catalog/bindings/video.lm2#L3490)

  **Call shape [`plm_set_audio_enabled`](../../docs/core_catalog/bindings/video.lm2#L3490):**

  ```lm2
  video\pl_mpeg\plm_set_audio_enabled(input_self input_enabled)
  ```

  **Implementation in header:** [pl_mpeg.h:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1002)

  Source: [pl_mpeg.h:349](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L349)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_1c202554890cedfe).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_set_audio_enabled](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L349)

- [`video\plm_set_audio_lead_time`](../../docs/core_catalog/bindings/video.lm2#L3433)

  **Call shape [`plm_set_audio_lead_time`](../../docs/core_catalog/bindings/video.lm2#L3433):**

  ```lm2
  video\pl_mpeg\plm_set_audio_lead_time(input_self input_lead_time)
  ```

  **Implementation in header:** [pl_mpeg.h:1084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1084)

  Source: [pl_mpeg.h:373](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L373)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_e2adb93da36f5a9c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_set_audio_lead_time](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L373)

- [`video\plm_set_audio_stream`](../../docs/core_catalog/bindings/video.lm2#L3517)

  Set the desired audio stream (0--3). Default 0.

  **Call shape [`plm_set_audio_stream`](../../docs/core_catalog/bindings/video.lm2#L3517):**

  ```lm2
  video\pl_mpeg\plm_set_audio_stream(input_self input_stream_index)
  ```

  **Implementation in header:** [pl_mpeg.h:1015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1015)

  Source: [pl_mpeg.h:357](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L357) · [pl_mpeg.h:359](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L359)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_863a59573d2ce816).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_set_audio_stream](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L359)

- [`video\plm_set_loop`](../../docs/core_catalog/bindings/video.lm2#L3506)

  **Call shape [`plm_set_loop`](../../docs/core_catalog/bindings/video.lm2#L3506):**

  ```lm2
  video\pl_mpeg\plm_set_loop(input_self input_loop)
  ```

  **Implementation in header:** [pl_mpeg.h:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1114)

  Source: [pl_mpeg.h:394](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L394)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_6244fb58bb4df129).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_set_loop](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L394)

- [`video\plm_set_video_enabled`](../../docs/core_catalog/bindings/video.lm2#L3496)

  **Call shape [`plm_set_video_enabled`](../../docs/core_catalog/bindings/video.lm2#L3496):**

  ```lm2
  video\pl_mpeg\plm_set_video_enabled(input_self input_enabled)
  ```

  **Implementation in header:** [pl_mpeg.h:1029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1029)

  Source: [pl_mpeg.h:326](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L326)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_ae210cf1c115cc84).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_set_video_enabled](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L326)

- [`video\plm_video_create_with_buffer`](../../docs/core_catalog/bindings/video.lm2#L3284)

  ----------------------------------------------------------------------------- plm_video public API Decode MPEG1 Video ("mpeg1") data into raw YCrCb frames

  **Call shape [`plm_video_create_with_buffer`](../../docs/core_catalog/bindings/video.lm2#L3284):**

  ```lm2
  video\pl_mpeg\plm_video_create_with_buffer(input_buffer input_destroy_when_done)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create a video decoder with a plm_buffer as source.

  </details>

  **Implementation in header:** [pl_mpeg.h:2779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2779)

  Source: [pl_mpeg.h:671](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L671) · [pl_mpeg.h:678](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L678)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_f49d2556caf8a110).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_video_create_with_buffer](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L678)

- [`video\plm_video_destroy`](../../docs/core_catalog/bindings/video.lm2#L4127)

  Destroy a video decoder and free all data.

  **Call shape [`plm_video_destroy`](../../docs/core_catalog/bindings/video.lm2#L4127):**

  ```lm2
  video\pl_mpeg\plm_video_destroy(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:2794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2794)

  Source: [pl_mpeg.h:681](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L681) · [pl_mpeg.h:683](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L683)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_82a6cf1cf026f9fe).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_video_destroy](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L683)

- [`video\plm_video_get_height`](../../docs/core_catalog/bindings/video.lm2#L4089)

  **Call shape [`plm_video_get_height`](../../docs/core_catalog/bindings/video.lm2#L4089):**

  ```lm2
  video\pl_mpeg\plm_video_get_height(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:2824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2824)

  Source: [pl_mpeg.h:701](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L701)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_5b181c63126b1116).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_video_get_height](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L701)

- [`video\plm_video_get_pixel_aspect_ratio`](../../docs/core_catalog/bindings/video.lm2#L4074)

  **Call shape [`plm_video_get_pixel_aspect_ratio`](../../docs/core_catalog/bindings/video.lm2#L4074):**

  ```lm2
  video\pl_mpeg\plm_video_get_pixel_aspect_ratio(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:2812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2812)

  Source: [pl_mpeg.h:695](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L695)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_11c894d27c3636c3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_video_get_pixel_aspect_ratio](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L695)

- [`video\plm_video_get_time`](../../docs/core_catalog/bindings/video.lm2#L4080)

  Get the current internal time in seconds.

  **Call shape [`plm_video_get_time`](../../docs/core_catalog/bindings/video.lm2#L4080):**

  ```lm2
  video\pl_mpeg\plm_video_get_time(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:2834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2834)

  Source: [pl_mpeg.h:711](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L711) · [pl_mpeg.h:713](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L713)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_c368a65c09b02a93).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_video_get_time](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L713)

- [`video\plm_video_get_width`](../../docs/core_catalog/bindings/video.lm2#L4095)

  Get the display width/height.

  **Call shape [`plm_video_get_width`](../../docs/core_catalog/bindings/video.lm2#L4095):**

  ```lm2
  video\pl_mpeg\plm_video_get_width(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:2818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2818)

  Source: [pl_mpeg.h:698](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L698) · [pl_mpeg.h:700](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L700)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_5e7281fc5dd157e1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_video_get_width](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L700)

- [`video\plm_video_has_ended`](../../docs/core_catalog/bindings/video.lm2#L4101)

  Get whether the file has ended. This will be cleared on rewind.

  **Call shape [`plm_video_has_ended`](../../docs/core_catalog/bindings/video.lm2#L4101):**

  ```lm2
  video\pl_mpeg\plm_video_has_ended(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:2851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2851)

  Source: [pl_mpeg.h:728](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L728) · [pl_mpeg.h:730](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L730)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_dd869313f41fc605).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_video_has_ended](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L730)

- [`video\plm_video_has_header`](../../docs/core_catalog/bindings/video.lm2#L4107)

  Get whether a sequence header was found and we can accurately report on dimensions and framerate.

  **Call shape [`plm_video_has_header`](../../docs/core_catalog/bindings/video.lm2#L4107):**

  ```lm2
  video\pl_mpeg\plm_video_has_header(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:2921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2921)

  Source: [pl_mpeg.h:686](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L686) · [pl_mpeg.h:689](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L689)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_2ce0c28e8a03479c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_video_has_header](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L689)

- [`video\plm_video_rewind`](../../docs/core_catalog/bindings/video.lm2#L4133)

  Rewind the internal buffer. See plm_buffer_rewind().

  **Call shape [`plm_video_rewind`](../../docs/core_catalog/bindings/video.lm2#L4133):**

  ```lm2
  video\pl_mpeg\plm_video_rewind(input_self)
  ```

  **Implementation in header:** [pl_mpeg.h:2843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2843)

  Source: [pl_mpeg.h:723](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L723) · [pl_mpeg.h:725](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L725)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_42fd88dd5c232240).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_video_rewind](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L725)

- [`video\plm_video_set_no_delay`](../../docs/core_catalog/bindings/video.lm2#L3589)

  Set "no delay" mode. When enabled, the decoder assumes that the video does *not* contain any B-Frames. This is useful for reducing lag when streaming. The default is FALSE.

  **Call shape [`plm_video_set_no_delay`](../../docs/core_catalog/bindings/video.lm2#L3589):**

  ```lm2
  video\pl_mpeg\plm_video_set_no_delay(input_self input_no_delay)
  ```

  **Implementation in header:** [pl_mpeg.h:2830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2830)

  Source: [pl_mpeg.h:704](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L704) · [pl_mpeg.h:708](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L708)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_ef8a04937f5a9069).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_video_set_no_delay](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L708)

- [`video\plm_video_set_time`](../../docs/core_catalog/bindings/video.lm2#L3576)

  Set the current internal time in seconds. This is only useful when you manipulate the underlying video buffer and want to enforce a correct timestamps.

  **Call shape [`plm_video_set_time`](../../docs/core_catalog/bindings/video.lm2#L3576):**

  ```lm2
  video\pl_mpeg\plm_video_set_time(input_self input_time)
  ```

  **Implementation in header:** [pl_mpeg.h:2838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2838)

  Source: [pl_mpeg.h:716](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L716) · [pl_mpeg.h:720](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L720)

  [Full method reference](../../docs/core_catalog/bindings/help/media_pl_mpeg.md#method-capi_564dbdba3f98aa0b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Repository: pl_mpeg: plm_video_set_time](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L720)

<a id="example-capi_4b1df25f0240a045"></a>
### LMX example · `jo_write_mpeg`

Open a fresh binary output file. For a 16 × 16 black frame supply 1024 zero bytes, four bytes per RGBX pixel. Set 30 frames per second.

```lm2
BlackVideoFrame:
    @FILE: file
    const_uchar_ptr: pixels
    run:
        int: width 16
        int: height 16
        int: fps 30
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
        size_t: remaining video\pl_mpeg\plm_buffer_get_remaining(buffer)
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

- [`video\nestegg_read_reset`](../../docs/core_catalog/bindings/video.lm2#L3038)

  Reset parser state to the last valid state before nestegg_read_packet failed.

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_read_reset`](../../docs/core_catalog/bindings/video.lm2#L3038):**

  ```lm2
  video\nestegg\nestegg_read_reset(input_context)
  ```

  <a id="worked-capi_e6da36f56a9a2c5a"></a>
  **LMX example · `nestegg_read_reset`**

  Compare the result of `nestegg_read_reset` with a reference value `expected` of the same type.

  ```lm2
  int: observed video\nestegg\nestegg_read_reset(context)
  int: matches observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [nestegg.c:3437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3437)

  Source: [nestegg.h:386](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L386) · [nestegg.h:390](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L390)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_e6da36f56a9a2c5a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_read_reset](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L390)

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

- [`video\H264E_init`](../../docs/core_catalog/bindings/video.lm2#L2441)

  Initialize encoding session

  **Result:** -zero in case of success
  -error code (H264E_STATUS_*), if fails

  **Call shape [`H264E_init`](../../docs/core_catalog/bindings/video.lm2#L2441):**

  ```lm2
  video\minih264\H264E_init(input_enc input_param)
  ```

  **Implementation in header:** [minih264e.h:11182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=en#line-11182)

  Source: [minih264e.h:270](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L270) · [minih264e.h:277](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L277)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minih264.md#method-capi_2f2d699135e1cf63).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: minih264: H264E_init](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L277)

- [`video\H264E_set_vbv_state`](../../docs/core_catalog/bindings/video.lm2#L2405)

  This is a "hack" function to set internal rate-control state Note that encoder allows application to completely override rate-control, so this function should be used only by lazy coders, who just want to change VBV size, without implementing custom rate-control.

  **Call shape [`H264E_set_vbv_state`](../../docs/core_catalog/bindings/video.lm2#L2405):**

  ```lm2
  video\minih264\H264E_set_vbv_state(input_enc input_vbv_size_bytes input_vbv_fullness_bytes)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that H.264 level defined by VBV size on initialization.

  </details>

  **Implementation in header:** [minih264e.h:11708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=en#line-11708)

  Source: [minih264e.h:300](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L300) · [minih264e.h:308](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L308)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minih264.md#method-capi_27a199f78f570bbc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: minih264: H264E_set_vbv_state](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L308)

- [`video\H264E_sizeof`](../../docs/core_catalog/bindings/video.lm2#L2460)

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

  **Call shape [`H264E_sizeof`](../../docs/core_catalog/bindings/video.lm2#L2460):**

  ```lm2
  video\minih264\H264E_sizeof(input_param input_sizeof_persist input_sizeof_scratch)
  ```

  **Implementation in header:** [minih264e.h:11678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=en#line-11678)

  Source: [minih264e.h:242](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L242) · [minih264e.h:264](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L264)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minih264.md#method-capi_456860c95259f83f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: minih264: H264E_sizeof](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L264)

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
          int: persistentSize 0
          int: scratchSize 0
          Standard\assert(video\minih264\H264E_sizeof(@config @persistentSize @scratchSize) = Minih264Native\H264E_STATUS_SUCCESS())
          @video\minih264\H264E_persist_t: encoder Standard\malloc(persistentSize)
          @video\minih264\H264E_scratch_t: scratch Standard\malloc(scratchSize)
          @uchar: pixels Standard\malloc(384)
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
          @uchar: encoded 0
          int: size 0
          int: sps 0
          int: pps 0
          int: idr 0
          Standard\assert(video\minih264\H264E_encode(encoder scratch @options @frame @encoded @size) = Minih264Native\H264E_STATUS_SUCCESS())
          Standard\assert(encoded != 0 && size > 8)
          int: i 0
          while: i + 3 < size
              if: encoded[i] = 0 && encoded[i + 1] = 0 && encoded[i + 2] = 1
                  int: kind encoded[i + 3] & 31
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

- [`video\abs`](../../docs/core_catalog/bindings/video.lm2#L96)

  **Call shape [`abs`](../../docs/core_catalog/bindings/video.lm2#L96):**

  ```lm2
  video\h264bsd\abs(input_a)
  ```

  Source: [h264bsd_util.h:178](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.h#L178)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_964cfbb9c1c94a4c).

  **Further reading:** [DevDocs: abs (related C operation)](https://devdocs.io/c/numeric/math/abs) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\clip`](../../docs/core_catalog/bindings/video.lm2#L109)

  **Call shape [`clip`](../../docs/core_catalog/bindings/video.lm2#L109):**

  ```lm2
  video\h264bsd\clip(input_x input_y input_z)
  ```

  Source: [h264bsd_util.h:179](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.h#L179)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_cd69c1cba3d2e1c3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdActivateParamSets`](../../docs/core_catalog/bindings/video.lm2#L838)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK       success
  HANTRO_NOK      non-existing or invalid param set combination,
  trying to change SPS with non-IDR picture
  MEMORY_ALLOCATION_ERROR     failure in memory allocation

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdActivateParamSets`](../../docs/core_catalog/bindings/video.lm2#L838):**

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

  Source: [h264bsd_storage.c:265](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L265) · [h264bsd_storage.h:164](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L164)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_30389ad9f77b4304).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCheckAccessUnitBoundary`](../../docs/core_catalog/bindings/video.lm2#L928)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK           success
  HANTRO_NOK          failure, invalid stream data
  PARAM_SET_ERROR     invalid param set usage

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdCheckAccessUnitBoundary`](../../docs/core_catalog/bindings/video.lm2#L928):**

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

  Source: [h264bsd_storage.c:591](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L591) · [h264bsd_storage.h:168](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L168)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_579f9a88f15a1e05).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCheckDeltaPicOrderCnt`](../../docs/core_catalog/bindings/video.lm2#L1017)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK               success
  HANTRO_NOK              invalid stream data

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdCheckDeltaPicOrderCnt`](../../docs/core_catalog/bindings/video.lm2#L1017):**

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

  Source: [h264bsd_slice_header.c:1132](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L1132) · [h264bsd_slice_header.h:166](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L166)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_0db8ed298694531d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCheckDeltaPicOrderCntBottom`](../../docs/core_catalog/bindings/video.lm2#L977)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK       success
  HANTRO_NOK      invalid stream data

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdCheckDeltaPicOrderCntBottom`](../../docs/core_catalog/bindings/video.lm2#L977):**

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

  Source: [h264bsd_slice_header.c:1027](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L1027) · [h264bsd_slice_header.h:160](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L160)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_1174148e5fbc6891).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCheckIdrPicId`](../../docs/core_catalog/bindings/video.lm2#L1215)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK       success
  HANTRO_NOK      invalid stream data

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdCheckIdrPicId`](../../docs/core_catalog/bindings/video.lm2#L1215):**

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

  Source: [h264bsd_slice_header.c:842](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L842) · [h264bsd_slice_header.h:148](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L148)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_6db9ea50442da3cf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCheckPicOrderCntLsb`](../../docs/core_catalog/bindings/video.lm2#L996)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK       success
  HANTRO_NOK      invalid stream data

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdCheckPicOrderCntLsb`](../../docs/core_catalog/bindings/video.lm2#L996):**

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

  Source: [h264bsd_slice_header.c:927](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L927) · [h264bsd_slice_header.h:154](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_e9dd66b725dd4ab7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCheckPpsId`](../../docs/core_catalog/bindings/video.lm2#L1110)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK       success
  HANTRO_NOK      invalid stream data

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdCheckPpsId`](../../docs/core_catalog/bindings/video.lm2#L1110):**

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

  Source: [h264bsd_slice_header.c:709](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L709) · [h264bsd_slice_header.h:141](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L141)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_cf139f0a061b16fd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCheckPriorPicsFlag`](../../docs/core_catalog/bindings/video.lm2#L1251)

  lint -e715 disable lint info nalUnitType not referenced

  **Call shape [`h264bsdCheckPriorPicsFlag`](../../docs/core_catalog/bindings/video.lm2#L1251):**

  ```lm2
  video\h264bsd\h264bsdCheckPriorPicsFlag(input_noOutputOfPriorPicsFlag input_pStrmData input_pSeqParamSet input_pPicParamSet input_nalUnitType)
  ```

  **C implementation:** [h264bsd_slice_header.c:1400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-1400)

  Source: [h264bsd_slice_header.c:1399](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L1399) · [h264bsd_slice_header.h:180](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L180)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_fefd7a42662d0e33).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCheckRedundantPicCnt`](../../docs/core_catalog/bindings/video.lm2#L1038)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK       success
  HANTRO_NOK      invalid stream data

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdCheckRedundantPicCnt`](../../docs/core_catalog/bindings/video.lm2#L1038):**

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

  Source: [h264bsd_slice_header.c:1237](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L1237) · [h264bsd_slice_header.h:173](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L173)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_7b562c93a5e8138e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdClearMbLayer`](../../docs/core_catalog/bindings/video.lm2#L433)

  **Call shape [`h264bsdClearMbLayer`](../../docs/core_catalog/bindings/video.lm2#L433):**

  ```lm2
  video\h264bsd\h264bsdClearMbLayer(input_pMbLayer input_size)
  ```

  Source: [h264bsd_macroblock_layer.h:208](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.h#L208)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_6088d056e53aaeea).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCompareSeqParamSets`](../../docs/core_catalog/bindings/video.lm2#L1784)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdCompareSeqParamSets`](../../docs/core_catalog/bindings/video.lm2#L1784):**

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

  Source: [h264bsd_seq_param_set.c:492](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_seq_param_set.c#L492) · [h264bsd_seq_param_set.h:84](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_seq_param_set.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_6bc174804c2ab2a4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdComputeSliceGroupMap`](../../docs/core_catalog/bindings/video.lm2#L820)

  ------------------------------------------------------------------------------

  **Result:** none

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdComputeSliceGroupMap`](../../docs/core_catalog/bindings/video.lm2#L820):**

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

  Source: [h264bsd_storage.c:556](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L556) · [h264bsd_storage.h:165](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_c7d4a661db36e98d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdConceal`](../../docs/core_catalog/bindings/video.lm2#L635)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdConceal`](../../docs/core_catalog/bindings/video.lm2#L635):**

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

  Source: [h264bsd_conceal.c:61](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_conceal.c#L61) · [h264bsd_conceal.h:52](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_conceal.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_01075c0dd3ed3069).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCountLeadingZeros`](../../docs/core_catalog/bindings/video.lm2#L2088)

  ------------------------------------------------------------------------------

  **Result:** number of leading zeros in the code word

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdCountLeadingZeros`](../../docs/core_catalog/bindings/video.lm2#L2088):**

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

  Source: [h264bsd_util.c:61](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.c#L61) · [h264bsd_util.h:166](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.h#L166)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_d95083c99fbd0633).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdFillBlock`](../../docs/core_catalog/bindings/video.lm2#L1457)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdFillBlock`](../../docs/core_catalog/bindings/video.lm2#L1457):**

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

  Source: [h264bsd_reconstruct.c:2222](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L2222) · [h264bsd_reconstruct.h:72](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_7a04e6c7054e3e58).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdFillBlock](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L72)

- [`video\h264bsdFillRow7`](../../docs/core_catalog/bindings/video.lm2#L1331)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdFillRow7`](../../docs/core_catalog/bindings/video.lm2#L1331):**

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

  Source: [h264bsd_reconstruct.c:2174](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L2174) · [h264bsd_reconstruct.h:203](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L203)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_69a14b56f2011420).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdFillRow7](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L203)

- [`video\h264bsdFlushDpb`](../../docs/core_catalog/bindings/video.lm2#L1743)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdFlushDpb`](../../docs/core_catalog/bindings/video.lm2#L1743):**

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

  Source: [h264bsd_dpb.c:1489](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L1489) · [h264bsd_dpb.h:145](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_acc63da2101fb572).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdFlushDpb](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L145)

- [`video\h264bsdFreeDpb`](../../docs/core_catalog/bindings/video.lm2#L1749)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdFreeDpb`](../../docs/core_catalog/bindings/video.lm2#L1749):**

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

  Source: [h264bsd_dpb.c:1515](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L1515) · [h264bsd_dpb.h:147](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L147)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_6c972a1f804afe88).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdFreeDpb](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L147)

- [`video\h264bsdGetNeighbourMb`](../../docs/core_catalog/bindings/video.lm2#L448)

  ------------------------------------------------------------------------------

  **Result:** pointer to neighbour macroblock
  NULL if not available

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdGetNeighbourMb`](../../docs/core_catalog/bindings/video.lm2#L448):**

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

  Source: [h264bsd_neighbour.c:178](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.c#L178) · [h264bsd_neighbour.h:69](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_fdbe85514e459fad).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdGetNeighbourPels`](../../docs/core_catalog/bindings/video.lm2#L391)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdGetNeighbourPels`](../../docs/core_catalog/bindings/video.lm2#L391):**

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

  Source: [h264bsd_intra_prediction.c:535](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.c#L535) · [h264bsd_intra_prediction.h:64](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.h#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_687c36def289e346).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdGetRefPicData`](../../docs/core_catalog/bindings/video.lm2#L257)

  ------------------------------------------------------------------------------

  **Result:** pointer to desired reference picture data
  NULL if invalid index or non-existing picture referred

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdGetRefPicData`](../../docs/core_catalog/bindings/video.lm2#L257):**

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

  Source: [h264bsd_dpb.c:833](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L833) · [h264bsd_dpb.h:122](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_dfcb44ba833de815).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdGetRefPicData](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L122)

- [`video\h264bsdInitDpb`](../../docs/core_catalog/bindings/video.lm2#L300)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK       success
  MEMORY_ALLOCATION_ERROR if memory allocation failed

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdInitDpb`](../../docs/core_catalog/bindings/video.lm2#L300):**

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

  Source: [h264bsd_dpb.c:951](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L951) · [h264bsd_dpb.h:102](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_ad7b814ea506c5d5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdInitDpb](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L102)

- [`video\h264bsdInitMbNeighbours`](../../docs/core_catalog/bindings/video.lm2#L601)

  ------------------------------------------------------------------------------

  **Result:** none

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdInitMbNeighbours`](../../docs/core_catalog/bindings/video.lm2#L601):**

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

  Source: [h264bsd_neighbour.c:104](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.c#L104) · [h264bsd_neighbour.h:66](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_22238c7504f53c6d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdInitRefPicList`](../../docs/core_catalog/bindings/video.lm2#L1756)

  ------------------------------------------------------------------------------

  **Result:** none

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdInitRefPicList`](../../docs/core_catalog/bindings/video.lm2#L1756):**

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

  Source: [h264bsd_dpb.c:1084](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L1084) · [h264bsd_dpb.h:118](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_72a3187b4728ae36).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdInitRefPicList](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L118)

- [`video\h264bsdInitStorage`](../../docs/core_catalog/bindings/video.lm2#L1878)

  ------------------------------------------------------------------------------

  **Result:** none

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdInitStorage`](../../docs/core_catalog/bindings/video.lm2#L1878):**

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

  Source: [h264bsd_storage.c:68](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L68) · [h264bsd_storage.h:158](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_43ea02b036cd194e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdInterPrediction`](../../docs/core_catalog/bindings/video.lm2#L471)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK     success
  HANTRO_NOK    error in motion vector prediction

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdInterPrediction`](../../docs/core_catalog/bindings/video.lm2#L471):**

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

  Source: [h264bsd_inter_prediction.c:171](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_inter_prediction.c#L171) · [h264bsd_inter_prediction.h:53](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_inter_prediction.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_28e37bd1f0987b97).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdInterpolateChromaHor`](../../docs/core_catalog/bindings/video.lm2#L1407)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdInterpolateChromaHor`](../../docs/core_catalog/bindings/video.lm2#L1407):**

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

  Source: [h264bsd_reconstruct.c:86](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L86) · [h264bsd_reconstruct.h:83](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_292820b9aef5ab22).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdInterpolateChromaHor](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L83)

- [`video\h264bsdInterpolateChromaHorVer`](../../docs/core_catalog/bindings/video.lm2#L1583)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdInterpolateChromaHorVer`](../../docs/core_catalog/bindings/video.lm2#L1583):**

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

  Source: [h264bsd_reconstruct.c:289](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L289) · [h264bsd_reconstruct.h:105](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L105)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_8a07b90eb85010f2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdInterpolateChromaHorVer](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L105)

- [`video\h264bsdInterpolateChromaVer`](../../docs/core_catalog/bindings/video.lm2#L1432)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdInterpolateChromaVer`](../../docs/core_catalog/bindings/video.lm2#L1432):**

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

  Source: [h264bsd_reconstruct.c:193](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L193) · [h264bsd_reconstruct.h:94](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L94)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_abc96977cdd27008).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdInterpolateChromaVer](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L94)

- [`video\h264bsdInterpolateHorHalf`](../../docs/core_catalog/bindings/video.lm2#L1355)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdInterpolateHorHalf`](../../docs/core_catalog/bindings/video.lm2#L1355):**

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

  Source: [h264bsd_reconstruct.c:730](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L730) · [h264bsd_reconstruct.h:138](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_329ffed4f5c73b8b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdInterpolateHorHalf](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L138)

- [`video\h264bsdInterpolateHorQuarter`](../../docs/core_catalog/bindings/video.lm2#L1481)

  **Call shape [`h264bsdInterpolateHorQuarter`](../../docs/core_catalog/bindings/video.lm2#L1481):**

  ```lm2
  video\h264bsd\h264bsdInterpolateHorQuarter(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight input_horOffset)
  ```

  **C implementation:** [h264bsd_reconstruct.c:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-865)

  Source: [h264bsd_reconstruct.h:148](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L148)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_df782ee064db3416).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdInterpolateHorQuarter](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L148)

- [`video\h264bsdInterpolateHorVerQuarter`](../../docs/core_catalog/bindings/video.lm2#L1518)

  **Call shape [`h264bsdInterpolateHorVerQuarter`](../../docs/core_catalog/bindings/video.lm2#L1518):**

  ```lm2
  video\h264bsd\h264bsdInterpolateHorVerQuarter(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight input_horVerOffset)
  ```

  **C implementation:** [h264bsd_reconstruct.c:1003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-1003)

  Source: [h264bsd_reconstruct.h:159](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L159)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_c8d1cabd6db659b9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdInterpolateHorVerQuarter](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L159)

- [`video\h264bsdInterpolateMidHalf`](../../docs/core_catalog/bindings/video.lm2#L1368)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdInterpolateMidHalf`](../../docs/core_catalog/bindings/video.lm2#L1368):**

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

  Source: [h264bsd_reconstruct.c:1197](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L1197) · [h264bsd_reconstruct.h:170](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L170)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_20e234fad4438fd9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdInterpolateMidHalf](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L170)

- [`video\h264bsdInterpolateMidHorQuarter`](../../docs/core_catalog/bindings/video.lm2#L1494)

  **Call shape [`h264bsdInterpolateMidHorQuarter`](../../docs/core_catalog/bindings/video.lm2#L1494):**

  ```lm2
  video\h264bsd\h264bsdInterpolateMidHorQuarter(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight input_horOffset)
  ```

  **C implementation:** [h264bsd_reconstruct.c:1599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-1599)

  Source: [h264bsd_reconstruct.h:191](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L191)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_cfa505135aa089d3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdInterpolateMidHorQuarter](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L191)

- [`video\h264bsdInterpolateMidVerQuarter`](../../docs/core_catalog/bindings/video.lm2#L1542)

  **Call shape [`h264bsdInterpolateMidVerQuarter`](../../docs/core_catalog/bindings/video.lm2#L1542):**

  ```lm2
  video\h264bsd\h264bsdInterpolateMidVerQuarter(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight input_verOffset)
  ```

  **C implementation:** [h264bsd_reconstruct.c:1395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-1395)

  Source: [h264bsd_reconstruct.h:180](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L180)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_17d2cec8eb918880).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdInterpolateMidVerQuarter](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L180)

- [`video\h264bsdInterpolateVerHalf`](../../docs/core_catalog/bindings/video.lm2#L1381)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdInterpolateVerHalf`](../../docs/core_catalog/bindings/video.lm2#L1381):**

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

  Source: [h264bsd_reconstruct.c:478](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L478) · [h264bsd_reconstruct.h:117](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L117)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_b712f13b26b16e2b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdInterpolateVerHalf](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L117)

- [`video\h264bsdInterpolateVerQuarter`](../../docs/core_catalog/bindings/video.lm2#L1555)

  **Call shape [`h264bsdInterpolateVerQuarter`](../../docs/core_catalog/bindings/video.lm2#L1555):**

  ```lm2
  video\h264bsd\h264bsdInterpolateVerQuarter(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight input_verOffset)
  ```

  **C implementation:** [h264bsd_reconstruct.c:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-608)

  Source: [h264bsd_reconstruct.h:127](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_ef7fc9fd00a72f6b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdInterpolateVerQuarter](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L127)

- [`video\h264bsdIntra16x16Prediction`](../../docs/core_catalog/bindings/video.lm2#L542)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdIntra16x16Prediction`](../../docs/core_catalog/bindings/video.lm2#L542):**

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

  Source: [h264bsd_intra_prediction.c:616](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.c#L616) · [h264bsd_intra_prediction.h:58](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_446275260a8f3a01).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdIntra4x4Prediction`](../../docs/core_catalog/bindings/video.lm2#L586)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdIntra4x4Prediction`](../../docs/core_catalog/bindings/video.lm2#L586):**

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

  Source: [h264bsd_intra_prediction.c:689](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.c#L689) · [h264bsd_intra_prediction.h:55](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_3ba0fd1fdcdb8fbf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdIntraChromaPrediction`](../../docs/core_catalog/bindings/video.lm2#L565)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdIntraChromaPrediction`](../../docs/core_catalog/bindings/video.lm2#L565):**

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

  Source: [h264bsd_intra_prediction.c:835](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.c#L835) · [h264bsd_intra_prediction.h:61](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.h#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_4b894d0350c67b9c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdIntraPrediction`](../../docs/core_catalog/bindings/video.lm2#L521)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK     success
  HANTRO_NOK    error in intra prediction

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdIntraPrediction`](../../docs/core_catalog/bindings/video.lm2#L521):**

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

  Source: [h264bsd_intra_prediction.c:450](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.c#L450) · [h264bsd_intra_prediction.h:52](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_d905bc8433842a0e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdIsNeighbourAvailable`](../../docs/core_catalog/bindings/video.lm2#L1771)

  ------------------------------------------------------------------------------

  **Result:** TRUE    neighbour is available
  FALSE   neighbour is not available

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdIsNeighbourAvailable`](../../docs/core_catalog/bindings/video.lm2#L1771):**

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

  Source: [h264bsd_neighbour.c:348](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.c#L348) · [h264bsd_neighbour.h:71](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_4ca6aeee957e07bd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdMarkDecRefPic`](../../docs/core_catalog/bindings/video.lm2#L223)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK   success
  HANTRO_NOK  failure

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdMarkDecRefPic`](../../docs/core_catalog/bindings/video.lm2#L223):**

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

  Source: [h264bsd_dpb.c:596](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L596) · [h264bsd_dpb.h:130](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_d0a5348bd356ca82).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdMarkDecRefPic](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L130)

- [`video\h264bsdMarkSliceCorrupted`](../../docs/core_catalog/bindings/video.lm2#L795)

  ------------------------------------------------------------------------------

  **Result:** none

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdMarkSliceCorrupted`](../../docs/core_catalog/bindings/video.lm2#L795):**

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

  Source: [h264bsd_slice_data.c:275](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_data.c#L275) · [h264bsd_slice_data.h:57](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_data.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_4def623b1bb73491).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdMbPartPredMode`](../../docs/core_catalog/bindings/video.lm2#L180)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdMbPartPredMode`](../../docs/core_catalog/bindings/video.lm2#L180):**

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

  Source: [h264bsd_macroblock_layer.c:245](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.c#L245) · [h264bsd_macroblock_layer.h:206](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.h#L206)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_a460881b55ccd7a0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdMoreRbspData`](../../docs/core_catalog/bindings/video.lm2#L1928)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_TRUE    there is more data
  HANTRO_FALSE   no more data

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdMoreRbspData`](../../docs/core_catalog/bindings/video.lm2#L1928):**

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

  Source: [h264bsd_util.c:150](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.c#L150) · [h264bsd_util.h:172](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.h#L172)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_2e010c3bc7e85ca7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdNeighbour4x4BlockA`](../../docs/core_catalog/bindings/video.lm2#L2050)

  ------------------------------------------------------------------------------

  **Result:** pointer to neighbour structure

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdNeighbour4x4BlockA`](../../docs/core_catalog/bindings/video.lm2#L2050):**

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

  Source: [h264bsd_neighbour.c:224](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.c#L224) · [h264bsd_neighbour.h:73](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_7077fa7d821a036d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdNeighbour4x4BlockB`](../../docs/core_catalog/bindings/video.lm2#L2058)

  ------------------------------------------------------------------------------

  **Result:** pointer to neighbour structure

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdNeighbour4x4BlockB`](../../docs/core_catalog/bindings/video.lm2#L2058):**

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

  Source: [h264bsd_neighbour.c:255](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.c#L255) · [h264bsd_neighbour.h:74](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_441e5a3b61c0859f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdNeighbour4x4BlockC`](../../docs/core_catalog/bindings/video.lm2#L2066)

  ------------------------------------------------------------------------------

  **Result:** pointer to neighbour structure

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdNeighbour4x4BlockC`](../../docs/core_catalog/bindings/video.lm2#L2066):**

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

  Source: [h264bsd_neighbour.c:286](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.c#L286) · [h264bsd_neighbour.h:75](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_da7708e07403da08).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdNeighbour4x4BlockD`](../../docs/core_catalog/bindings/video.lm2#L2074)

  ------------------------------------------------------------------------------

  **Result:** pointer to neighbour structure

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdNeighbour4x4BlockD`](../../docs/core_catalog/bindings/video.lm2#L2074):**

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

  Source: [h264bsd_neighbour.c:317](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.c#L317) · [h264bsd_neighbour.h:76](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_7d5e1c50547e4214).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdNextMbAddress`](../../docs/core_catalog/bindings/video.lm2#L1287)

  ------------------------------------------------------------------------------

  **Result:** address of the next macroblock
  0   if none of the following macroblocks belong to same slice
  group as currMbAddr

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdNextMbAddress`](../../docs/core_catalog/bindings/video.lm2#L1287):**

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

  Source: [h264bsd_util.c:197](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.c#L197) · [h264bsd_util.h:174](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.h#L174)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_5126d8296006af97).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdNumMbPart`](../../docs/core_catalog/bindings/video.lm2#L190)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdNumMbPart`](../../docs/core_catalog/bindings/video.lm2#L190):**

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

  Source: [h264bsd_macroblock_layer.c:273](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.c#L273) · [h264bsd_macroblock_layer.h:195](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.h#L195)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_8c122af9a1d95035).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdNumSubMbPart`](../../docs/core_catalog/bindings/video.lm2#L2027)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdNumSubMbPart`](../../docs/core_catalog/bindings/video.lm2#L2027):**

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

  Source: [h264bsd_macroblock_layer.c:309](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.c#L309) · [h264bsd_macroblock_layer.h:196](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.h#L196)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_4d9d9dcc53e87aab).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdPredModeIntra16x16`](../../docs/core_catalog/bindings/video.lm2#L196)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdPredModeIntra16x16`](../../docs/core_catalog/bindings/video.lm2#L196):**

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

  Source: [h264bsd_macroblock_layer.c:910](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.c#L910) · [h264bsd_macroblock_layer.h:204](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.h#L204)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_dc0ed52d2cdfae7c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdProcessBlock`](../../docs/core_catalog/bindings/video.lm2#L351)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK       success
  HANTRO_NOK      processed data not in valid range [-512, 511]

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdProcessBlock`](../../docs/core_catalog/bindings/video.lm2#L351):**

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

  Source: [h264bsd_transform.c:73](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_transform.c#L73) · [h264bsd_transform.h:50](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_transform.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_7601d609de7ec625).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdProcessChromaDc`](../../docs/core_catalog/bindings/video.lm2#L324)

  ------------------------------------------------------------------------------

  **Result:** none

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdProcessChromaDc`](../../docs/core_catalog/bindings/video.lm2#L324):**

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

  Source: [h264bsd_transform.c:340](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_transform.c#L340) · [h264bsd_transform.h:52](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_transform.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_3d41c472e7d9f2f5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdProcessLumaDc`](../../docs/core_catalog/bindings/video.lm2#L332)

  ------------------------------------------------------------------------------

  **Result:** none

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdProcessLumaDc`](../../docs/core_catalog/bindings/video.lm2#L332):**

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

  Source: [h264bsd_transform.c:236](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_transform.c#L236) · [h264bsd_transform.h:51](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_transform.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_c41a555846e8967f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdRbspTrailingBits`](../../docs/core_catalog/bindings/video.lm2#L1936)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK      RBSP trailing bits found
  HANTRO_NOK     otherwise

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdRbspTrailingBits`](../../docs/core_catalog/bindings/video.lm2#L1936):**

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

  Source: [h264bsd_util.c:102](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.c#L102) · [h264bsd_util.h:170](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.h#L170)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_caa7d5da9a81d948).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdReorderRefPicList`](../../docs/core_catalog/bindings/video.lm2#L242)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK      success
  HANTRO_NOK     if non-existing pictures referred to in the
  reordering commands

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdReorderRefPicList`](../../docs/core_catalog/bindings/video.lm2#L242):**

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

  Source: [h264bsd_dpb.c:199](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L199) · [h264bsd_dpb.h:124](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L124)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_72f3c6d65475bb8e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdReorderRefPicList](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L124)

- [`video\h264bsdResetDpb`](../../docs/core_catalog/bindings/video.lm2#L311)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdResetDpb`](../../docs/core_catalog/bindings/video.lm2#L311):**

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

  Source: [h264bsd_dpb.c:1048](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L1048) · [h264bsd_dpb.h:110](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_c1d16e32da79d3d5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdResetDpb](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L110)

- [`video\h264bsdResetStorage`](../../docs/core_catalog/bindings/video.lm2#L1885)

  ------------------------------------------------------------------------------

  **Result:** none

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdResetStorage`](../../docs/core_catalog/bindings/video.lm2#L1885):**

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

  Source: [h264bsd_storage.c:421](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L421) · [h264bsd_storage.h:159](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L159)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_6045a21513f85652).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdStorePicParamSet`](../../docs/core_catalog/bindings/video.lm2#L650)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK                success
  MEMORY_ALLOCATION_ERROR  failure in memory allocation

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdStorePicParamSet`](../../docs/core_catalog/bindings/video.lm2#L650):**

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

  Source: [h264bsd_storage.c:188](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L188) · [h264bsd_storage.h:163](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L163)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_4c539e78770fd624).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdStoreSeqParamSet`](../../docs/core_catalog/bindings/video.lm2#L665)

  ------------------------------------------------------------------------------

  **Result:** HANTRO_OK                success
  MEMORY_ALLOCATION_ERROR  failure in memory allocation

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdStoreSeqParamSet`](../../docs/core_catalog/bindings/video.lm2#L665):**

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

  Source: [h264bsd_storage.c:104](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L104) · [h264bsd_storage.h:162](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L162)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_09fdf163378b50fa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdSubMbPartMode`](../../docs/core_catalog/bindings/video.lm2#L2017)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdSubMbPartMode`](../../docs/core_catalog/bindings/video.lm2#L2017):**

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

  Source: [h264bsd_macroblock_layer.c:1424](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.c#L1424) · [h264bsd_macroblock_layer.h:198](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.h#L198)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_e48290d94100ed56).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdValidParamSets`](../../docs/core_catalog/bindings/video.lm2#L1847)

  ------------------------------------------------------------------------------

  **Call shape [`h264bsdValidParamSets`](../../docs/core_catalog/bindings/video.lm2#L1847):**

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

  Source: [h264bsd_storage.c:843](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L843) · [h264bsd_storage.h:174](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L174)

  [Full method reference](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_88a711d626c8030a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

- [`video\nestegg_destroy`](../../docs/core_catalog/bindings/video.lm2#L3047)

  Destroy a nestegg context and free associated memory.

  **Call shape [`nestegg_destroy`](../../docs/core_catalog/bindings/video.lm2#L3047):**

  ```lm2
  video\nestegg\nestegg_destroy(input_context)
  ```

  **C implementation:** [nestegg.c:2755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-2755)

  Source: [nestegg.h:231](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L231) · [nestegg.h:233](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L233)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_bf627c39be5dfc64).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_destroy](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L233)

- [`video\nestegg_duration`](../../docs/core_catalog/bindings/video.lm2#L2704)

  Query the duration of the media stream in nanoseconds.

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_duration`](../../docs/core_catalog/bindings/video.lm2#L2704):**

  ```lm2
  video\nestegg\nestegg_duration(input_context input_duration)
  ```

  **C implementation:** [nestegg.c:2765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-2765)

  Source: [nestegg.h:235](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L235) · [nestegg.h:240](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L240)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_bf4e76c6c116bd73).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_duration](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L240)

- [`video\nestegg_get_cue_point`](../../docs/core_catalog/bindings/video.lm2#L2821)

  Query the start and end offset for a particular cluster.

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_get_cue_point`](../../docs/core_catalog/bindings/video.lm2#L2821):**

  ```lm2
  video\nestegg\nestegg_get_cue_point(input_context input_cluster_num input_max_offset input_start_pos input_end_pos input_tstamp)
  ```

  **C implementation:** [nestegg.c:2803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-2803)

  Source: [nestegg.h:258](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L258) · [nestegg.h:268](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L268)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_9d7e3bfa6b458193).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_get_cue_point](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L268)

- [`video\nestegg_has_cues`](../../docs/core_catalog/bindings/video.lm2#L3031)

  Query the presence of cues.

  **Result:** 0 The media has no cues.
  1 The media has cues.

  **Call shape [`nestegg_has_cues`](../../docs/core_catalog/bindings/video.lm2#L3031):**

  ```lm2
  video\nestegg\nestegg_has_cues(input_context)
  ```

  **C implementation:** [nestegg.c:3953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3953)

  Source: [nestegg.h:548](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L548) · [nestegg.h:552](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L552)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_17acc50677033048).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_has_cues](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L552)

- [`video\nestegg_init`](../../docs/core_catalog/bindings/video.lm2#L2959)

  Initialize a nestegg context. During initialization the parser will read forward in the stream processing all elements until the first block of media is reached. All track metadata has been processed at this point.

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_init`](../../docs/core_catalog/bindings/video.lm2#L2959):**

  ```lm2
  video\nestegg\nestegg_init(input_context input_io input_callback input_max_offset)
  ```

  **C implementation:** [nestegg.c:2675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-2675)

  Source: [nestegg.h:220](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L220) · [nestegg.h:229](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L229)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_e5ab1d9446f52ebb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_init](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L229)

- [`video\nestegg_sniff_mkv`](../../docs/core_catalog/bindings/video.lm2#L2483)

  Try to determine if the buffer looks like the beginning of a Mkv file.

  **Result:** 0 The file is not a Mkv file.
  1 The file is a Mkv Mkv.

  **Call shape [`nestegg_sniff_mkv`](../../docs/core_catalog/bindings/video.lm2#L2483):**

  ```lm2
  video\nestegg\nestegg_sniff_mkv(input_buffer input_length)
  ```

  **C implementation:** [nestegg.c:3981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3981)

  Source: [nestegg.h:561](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L561) · [nestegg.h:566](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L566)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_66f52b7e9b1664f1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_sniff_mkv](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L566)

- [`video\nestegg_sniff_webm`](../../docs/core_catalog/bindings/video.lm2#L2491)

  Try to determine if the buffer looks like the beginning of a WebM file.

  **Result:** 0 The file is not a WebM file.
  1 The file is a WebM file.

  **Call shape [`nestegg_sniff_webm`](../../docs/core_catalog/bindings/video.lm2#L2491):**

  ```lm2
  video\nestegg\nestegg_sniff_webm(input_buffer input_length)
  ```

  **C implementation:** [nestegg.c:3976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3976)

  Source: [nestegg.h:554](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L554) · [nestegg.h:559](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L559)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_10edd758cdb5fa82).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_sniff_webm](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L559)

  <a id="scenario-more_systems_webm_signature"></a>
  **Identify WebM from its EBML header**

  EBML stores fields with identifiers and lengths; its DocType field names the container format. Supply a minimal header with DocType=webm.

  ```lm3
  include: "../bindings/video.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsWebmSignature:
      return: int
      run:
          []uchar: header [0x1a 0x45 0xdf 0xa3 0x87 0x42 0x82 0x84 119 101 98 109]
          Standard\assert(video\nestegg\nestegg_sniff_webm(@header[0] 12) = 1)
          Standard\assert(video\nestegg\nestegg_sniff_mkv(@header[0] 12) = 0)
          Standard\assert(video\nestegg\nestegg_sniff_webm(@header[0] 4) = 0)
          Standard\puts("EBML DocType: WebM accepted, Matroska rejected")
          return: 0
  ```

  The WebM probe accepts it and the Matroska probe does not. A four-byte truncated input is not identified as WebM either.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_webm_signature.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_webm_signature.lm3&lang=en&ref=main#line-1)

- [`video\nestegg_tstamp_scale`](../../docs/core_catalog/bindings/video.lm2#L2731)

  Query the tstamp scale of the media stream in nanoseconds.

  **Result:** 0 Success.
  -1 Error.

  **Call shape [`nestegg_tstamp_scale`](../../docs/core_catalog/bindings/video.lm2#L2731):**

  ```lm2
  video\nestegg\nestegg_tstamp_scale(input_context input_scale)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: Timestamps presented by nestegg have been scaled by this value
  before presentation to the caller.

  </details>

  **C implementation:** [nestegg.c:2787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-2787)

  Source: [nestegg.h:242](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L242) · [nestegg.h:249](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L249)

  [Full method reference](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_e8192bcbe59db5ff).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_tstamp_scale](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L249)

<a id="example-capi_456860c95259f83f"></a>
### LMX example · `H264E_sizeof`

Set the H.264 encoder to width 15 and height 16, enable `const_input_flag` and use a single layer. Provide two size outputs.

```lm2
OddFrameWidth:
    @video\minih264\const_H264E_create_param_t: options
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
        video\h264bsd\u32: word 1
        video\h264bsd\u32: bitCount 8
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
    const_uchar_ptr: header
    return: int
    run:
        size_t: length 4
        return: video\nestegg\nestegg_sniff_webm(header length)
```

The result is 0 because the required EBML header at the start of a WebM file is missing.

[`nestegg_sniff_webm`](../../docs/core_catalog/bindings/help/media_nestegg.md#method-capi_10edd758cdb5fa82) · [Reference inputs](../../docs/core_catalog/bindings/media_nestegg.help.lm2#L51) · [Call check](../../docs/core_catalog/bindings/media_nestegg.help.lm2#L65)

**Practical examples**

- [Identify WebM from its EBML header](../../docs/core_catalog/bindings/help/media_nestegg.md#scenario-more_systems_webm_signature)
