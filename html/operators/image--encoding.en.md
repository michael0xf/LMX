# Encoding and writing

Encoding and writing — the cute_png, libspng, libwebp, LodePNG, QOI, SDL 3 and stb libraries.

[All operator groups](../operators.en.md) · [Images](image.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_stb.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L73772) | Image loading and processing, fonts, geometry and utility containers. |
| cute_png | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2235) | PNG processing and DEFLATE decompression. |
| libspng | [Help](../../docs/core_catalog/bindings/graphics_libspng.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_libspng.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L64684) | Decode and encode PNG data with explicit contexts and checked output sizes. |
| LodePNG | [Help](../../docs/core_catalog/bindings/graphics_lodepng.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_lodepng.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L68687) | LodePNG handles PNG compression, decompression and explicit input/output color modes. |
| QOI | [Help](../../docs/core_catalog/bindings/graphics_qoi.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_qoi.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L70575) | Encode and decode Quite OK Image data; successful decoding returns an owned pixel buffer. |
| libwebp | [Help](../../docs/core_catalog/bindings/media_libwebp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_libwebp.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L65726) | WebP encoding and decoding, color conversion and animation containers. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L71669) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-encoding"></a>
## Encoding and writing

An encoder receives pixels with known dimensions and format and produces encoded bytes. Set quality, compression and filtering before encoding; the output can be a file, a buffer or a stream of chunks.

For example, a row of two RGBA8 pixels contains eight input bytes. Supply width 2, height 1 and the matching format; the encoder reports the encoded output length.

<a id="family-encoding-settings"></a>
### Encoder configuration

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `config`, `enc_options`, `settings`, `picture`, `writer` | Encoder settings, PNG/WebP state, picture and output accumulator. Use the corresponding Init before filling fields. |
| `rgb`, `rgba`, `bgr`, `bgra`, `rgbx`, `bgrx` | Input image, row or block pixels. RGB/BGR/RGBA specifies channel order/count; stb block compressors take a 4 × 4 pixel block. |
| `width`, `height` | Image dimensions in pixels. |
| `rgb_stride`, `rgba_stride`, `bgr_stride`, `bgra_stride`, `rgbx_stride`, `bgrx_stride` | Byte distance between pixel-row starts. |
| `src`, `dst` | Source/destination WebPPicture: Copy copies pixels; View describes a region of the source image. |
| `left`, `top` | Top-left corner of the selected image region. |
| `preset`, `quality`, `level` | Preset, WebP quality from 0 to 100 and lossless preset level from 0 to 9. |
| `arg1`, `arg2`, `arg3`, `arg4` | WebPConfigInitInternal: config, preset, quality, ABI version. In WebPAnimEncoderOptionsInitInternal/WebPPictureInitInternal, arg1 is the description to initialize and arg2 is the ABI version. |

- [`image.WebPAnimEncoderOptionsInit`](../../docs/core_catalog/bindings/image.lm2#L68062)

  Should always be called, to initialize a fresh WebPAnimEncoderOptions structure before modification. Returns false in case of version mismatch. WebPAnimEncoderOptionsInit() must have succeeded before using the 'enc_options' object.

  **Call shape [`WebPAnimEncoderOptionsInit`](../../docs/core_catalog/bindings/image.lm2#L68062):**

  ```lm2
  image.libwebp\WebPAnimEncoderOptionsInit(input_enc_options)
  ```

  **Implementation in header:** [mux.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-462) · [LMX adapter: image.lm2:68053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68053)

  Source: [mux.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-458) · [LMX adapter: image.lm2:68053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68053) · [mux.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-462) · [LMX adapter: image.lm2:68053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68053)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_1f31a2390d092af0).

  <a id="reading-method-capi_1f31a2390d092af0"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPAnimEncoderOptionsInitInternal`](../../docs/core_catalog/bindings/image.lm2#L66851)

  Internal, version-checked, entry point.

  **Call shape [`WebPAnimEncoderOptionsInitInternal`](../../docs/core_catalog/bindings/image.lm2#L66851):**

  ```lm2
  image.libwebp\WebPAnimEncoderOptionsInitInternal(input_arg1 input_arg2)
  ```

  **C implementation:** [anim_encode.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-186)

  Source: [mux.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-454) · [LMX adapter: image.lm2:66842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66842) · [mux.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-455) · [LMX adapter: image.lm2:66842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66842)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_a11af4e57cb8981c).

  <a id="reading-method-capi_a11af4e57cb8981c"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPConfigInit`](../../docs/core_catalog/bindings/image.lm2#L68102)

  Should always be called, to initialize a fresh WebPConfig structure before modification. Returns false in case of version mismatch. WebPConfigInit() must have succeeded before using the 'config' object. Note that the default values are lossless=0 and quality=75.

  **Call shape [`WebPConfigInit`](../../docs/core_catalog/bindings/image.lm2#L68102):**

  ```lm2
  image.libwebp\WebPConfigInit(input_config)
  ```

  **Implementation in header:** [encode.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-176) · [LMX adapter: image.lm2:68094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68094)

  Source: [encode.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-172) · [LMX adapter: image.lm2:68094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68094) · [encode.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-176) · [LMX adapter: image.lm2:68094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68094)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_bcedf8aa6239e448).

  <a id="reading-method-capi_bcedf8aa6239e448"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPConfigInitInternal`](../../docs/core_catalog/bindings/image.lm2#L66965)

  Internal, version-checked, entry point

  **Call shape [`WebPConfigInitInternal`](../../docs/core_catalog/bindings/image.lm2#L66965):**

  ```lm2
  image.libwebp\WebPConfigInitInternal(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ------------------------------------------------------------------------------
  WebPConfig
  ------------------------------------------------------------------------------

  </details>

  **C implementation:** [config_enc.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fconfig_enc.c&lang=en#line-27)

  Source: [config_enc.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fconfig_enc.c&lang=en#line-23) · [encode.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-168) · [LMX adapter: image.lm2:66953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66953)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_6ff3241037a0669c).

  <a id="reading-method-capi_6ff3241037a0669c"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPConfigLosslessPreset`](../../docs/core_catalog/bindings/image.lm2#L66981)

  Activate the lossless compression mode with the desired efficiency level between 0 (fastest, lowest compression) and 9 (slower, best compression). A good default level is '6', providing a fair tradeoff between compression speed and final compressed size. This function will overwrite several fields from config: 'method', 'quality' and 'lossless'. Returns false in case of parameter error.

  **Call shape [`WebPConfigLosslessPreset`](../../docs/core_catalog/bindings/image.lm2#L66981):**

  ```lm2
  image.libwebp\WebPConfigLosslessPreset(input_config input_level)
  ```

  **C implementation:** [config_enc.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fconfig_enc.c&lang=en#line-148)

  Source: [encode.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-192) · [LMX adapter: image.lm2:66970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66970) · [encode.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-198) · [LMX adapter: image.lm2:66970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66970)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_282e1e9e6eda26bd).

  <a id="reading-method-capi_282e1e9e6eda26bd"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPConfigPreset`](../../docs/core_catalog/bindings/image.lm2#L66948)

  This function will initialize the configuration according to a predefined set of parameters (referred to by 'preset') and a given quality factor. This function can be called as a replacement to WebPConfigInit(). Will return false in case of error.

  **Call shape [`WebPConfigPreset`](../../docs/core_catalog/bindings/image.lm2#L66948):**

  ```lm2
  image.libwebp\WebPConfigPreset(input_config input_preset input_quality)
  ```

  **Implementation in header:** [encode.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-185) · [LMX adapter: image.lm2:66936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66936)

  Source: [encode.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-181) · [LMX adapter: image.lm2:66936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66936) · [encode.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-185) · [LMX adapter: image.lm2:66936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66936)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_3645636bbc685ea3).

  <a id="reading-method-capi_3645636bbc685ea3"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPMemoryWriterInit`](../../docs/core_catalog/bindings/image.lm2#L68231)

  The following must be called first before any use.

  **Call shape [`WebPMemoryWriterInit`](../../docs/core_catalog/bindings/image.lm2#L68231):**

  ```lm2
  image.libwebp\WebPMemoryWriterInit(input_writer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ------------------------------------------------------------------------------
  WebPMemoryWriter: Write-to-memory

  </details>

  **C implementation:** [picture_enc.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-191)

  Source: [picture_enc.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-188) · [encode.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-255) · [LMX adapter: image.lm2:68218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68218)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_d1f8d903f7ae051a).

  <a id="reading-method-capi_d1f8d903f7ae051a"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPPictureAlloc`](../../docs/core_catalog/bindings/image.lm2#L68264)

  ------------------------------------------------------------------------------ WebPPicture utils

  **Call shape [`WebPPictureAlloc`](../../docs/core_catalog/bindings/image.lm2#L68264):**

  ```lm2
  image.libwebp\WebPPictureAlloc(input_picture)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Convenience allocation / deallocation based on picture->width/height:
  Allocate y/u/v buffers as per colorspace/width/height specification.
  Note! This function will free the previous buffer if needed.
  Returns false in case of memory error.

  </details>

  **C implementation:** [picture_enc.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-167)

  Source: [encode.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-383) · [LMX adapter: image.lm2:68258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68258) · [encode.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-390) · [LMX adapter: image.lm2:68258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68258)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_c6293a0054d472f3).

  <a id="reading-method-capi_c6293a0054d472f3"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPPictureCopy`](../../docs/core_catalog/bindings/image.lm2#L67855)

  Copy the pixels of *src into *dst, using WebPPictureAlloc. Upon return, *dst will fully own the copied pixels (this is not a view). The 'dst' picture need not be initialized as its content is overwritten. Returns false in case of memory allocation error.

  **Call shape [`WebPPictureCopy`](../../docs/core_catalog/bindings/image.lm2#L67855):**

  ```lm2
  image.libwebp\WebPPictureCopy(input_src input_dst)
  ```

  **C implementation — source variants:** [picture_rescale_enc.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=en#line-63) · [picture_rescale_enc.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=en#line-284)

  Source: [encode.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-399) · [LMX adapter: image.lm2:67845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67845) · [encode.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-403) · [LMX adapter: image.lm2:67845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67845)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_b0af5fbd0891501e).

  <a id="reading-method-capi_b0af5fbd0891501e"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPPictureCrop`](../../docs/core_catalog/bindings/image.lm2#L67345)

  self-crops a picture to the rectangle defined by top/left/width/height. Returns false in case of memory allocation error, or if the rectangle is outside of the source picture. The rectangle for the view is defined by the top-left corner pixel coordinates (left, top) as well as its width and height. This rectangle must be fully be comprised inside the 'src' source picture. If the source picture uses the YUV420 colorspace, the top and left coordinates will be snapped to even values.

  **Call shape [`WebPPictureCrop`](../../docs/core_catalog/bindings/image.lm2#L67345):**

  ```lm2
  image.libwebp\WebPPictureCrop(input_picture input_left input_top input_width input_height)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ------------------------------------------------------------------------------
  Picture cropping

  </details>

  **C implementation — source variants:** [picture_rescale_enc.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=en#line-132) · [picture_rescale_enc.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=en#line-290)

  Source: [picture_rescale_enc.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=en#line-129) · [encode.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-429) · [LMX adapter: image.lm2:67331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67331)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_554798a652cb77cd).

  <a id="reading-method-capi_554798a652cb77cd"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPPictureImportBGR`](../../docs/core_catalog/bindings/image.lm2#L67227)

  Variants of the above, but taking BGR(A|X) input.

  **Call shape [`WebPPictureImportBGR`](../../docs/core_catalog/bindings/image.lm2#L67227):**

  ```lm2
  image.libwebp\WebPPictureImportBGR(input_picture input_bgr input_bgr_stride)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Public API

  </details>

  **C implementation:** [picture_csp_enc.c:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-804)

  Source: [picture_csp_enc.c:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-800) · [encode.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-482) · [LMX adapter: image.lm2:67217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67217)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_9b6600820a66fa70).

  <a id="reading-method-capi_9b6600820a66fa70"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPPictureImportBGRA`](../../docs/core_catalog/bindings/image.lm2#L67240)

  **Call shape [`WebPPictureImportBGRA`](../../docs/core_catalog/bindings/image.lm2#L67240):**

  ```lm2
  image.libwebp\WebPPictureImportBGRA(input_picture input_bgra input_bgra_stride)
  ```

  **C implementation:** [picture_csp_enc.c:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-811)

  Source: [encode.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-485) · [LMX adapter: image.lm2:67231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67231)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_3fabaaadcf2b9009).

  <a id="reading-method-capi_3fabaaadcf2b9009"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPPictureImportBGRX`](../../docs/core_catalog/bindings/image.lm2#L67253)

  **Call shape [`WebPPictureImportBGRX`](../../docs/core_catalog/bindings/image.lm2#L67253):**

  ```lm2
  image.libwebp\WebPPictureImportBGRX(input_picture input_bgrx input_bgrx_stride)
  ```

  **C implementation:** [picture_csp_enc.c:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-819)

  Source: [encode.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-487) · [LMX adapter: image.lm2:67244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67244)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_0b4ffb27024b6476).

  <a id="reading-method-capi_0b4ffb27024b6476"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPPictureImportRGB`](../../docs/core_catalog/bindings/image.lm2#L67268)

  Colorspace conversion function to import RGB samples. Previous buffer will be free'd, if any. *rgb buffer should have a size of at least height * rgb_stride. Returns false in case of memory error.

  **Call shape [`WebPPictureImportRGB`](../../docs/core_catalog/bindings/image.lm2#L67268):**

  ```lm2
  image.libwebp\WebPPictureImportRGB(input_picture input_rgb input_rgb_stride)
  ```

  **C implementation:** [picture_csp_enc.c:828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-828)

  Source: [encode.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-467) · [LMX adapter: image.lm2:67257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67257) · [encode.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-471) · [LMX adapter: image.lm2:67257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67257)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_ef4ae24ae06a305d).

  <a id="reading-method-capi_ef4ae24ae06a305d"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPPictureImportRGBA`](../../docs/core_catalog/bindings/image.lm2#L67282)

  Same, but for RGBA buffer.

  **Call shape [`WebPPictureImportRGBA`](../../docs/core_catalog/bindings/image.lm2#L67282):**

  ```lm2
  image.libwebp\WebPPictureImportRGBA(input_picture input_rgba input_rgba_stride)
  ```

  **C implementation:** [picture_csp_enc.c:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-835)

  Source: [encode.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-473) · [LMX adapter: image.lm2:67272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67272) · [encode.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-474) · [LMX adapter: image.lm2:67272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67272)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_46fff7a4c70ddf21).

  <a id="reading-method-capi_46fff7a4c70ddf21"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPPictureImportRGBX`](../../docs/core_catalog/bindings/image.lm2#L67297)

  Same, but for RGBA buffer. Imports the RGB direct from the 32-bit format input buffer ignoring the alpha channel. Avoids needing to copy the data to a temporary 24-bit RGB buffer to import the RGB only.

  **Call shape [`WebPPictureImportRGBX`](../../docs/core_catalog/bindings/image.lm2#L67297):**

  ```lm2
  image.libwebp\WebPPictureImportRGBX(input_picture input_rgbx input_rgbx_stride)
  ```

  **C implementation:** [picture_csp_enc.c:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-842)

  Source: [encode.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-476) · [LMX adapter: image.lm2:67286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67286) · [encode.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-479) · [LMX adapter: image.lm2:67286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67286)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_a920d631d26adc6b).

  <a id="reading-method-capi_a920d631d26adc6b"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPPictureInit`](../../docs/core_catalog/bindings/image.lm2#L68254)

  Should always be called, to initialize the structure. Returns false in case of version mismatch. WebPPictureInit() must have succeeded before using the 'picture' object. Note that, by default, use_argb is false and colorspace is WEBP_YUV420.

  **Call shape [`WebPPictureInit`](../../docs/core_catalog/bindings/image.lm2#L68254):**

  ```lm2
  image.libwebp\WebPPictureInit(input_picture)
  ```

  **Implementation in header:** [encode.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-379) · [LMX adapter: image.lm2:68246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68246)

  Source: [encode.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-375) · [LMX adapter: image.lm2:68246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68246) · [encode.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-379) · [LMX adapter: image.lm2:68246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68246)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_363ed8a9161e8e96).

  <a id="reading-method-capi_363ed8a9161e8e96"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPPictureInitInternal`](../../docs/core_catalog/bindings/image.lm2#L67310)

  Internal, version-checked, entry point

  **Call shape [`WebPPictureInitInternal`](../../docs/core_catalog/bindings/image.lm2#L67310):**

  ```lm2
  image.libwebp\WebPPictureInitInternal(input_arg1 input_arg2)
  ```

  **C implementation:** [picture_enc.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-37)

  Source: [encode.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-372) · [LMX adapter: image.lm2:67302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67302) · [encode.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-373) · [LMX adapter: image.lm2:67302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67302)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_e5338d740ac471af).

  <a id="reading-method-capi_e5338d740ac471af"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPPictureRescale`](../../docs/core_catalog/bindings/image.lm2#L67326)

  Rescale a picture to new dimension width x height. If either 'width' or 'height' (but not both) is 0 the corresponding dimension will be calculated preserving the aspect ratio. No gamma correction is applied. Returns false in case of error (invalid parameter or insufficient memory).

  **Call shape [`WebPPictureRescale`](../../docs/core_catalog/bindings/image.lm2#L67326):**

  ```lm2
  image.libwebp\WebPPictureRescale(input_picture input_width input_height)
  ```

  **C implementation — source variants:** [picture_rescale_enc.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=en#line-209) · [picture_rescale_enc.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=en#line-300)

  Source: [encode.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-459) · [LMX adapter: image.lm2:67315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67315) · [encode.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-464) · [LMX adapter: image.lm2:67315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67315)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_26c23d0e50a69b94).

  <a id="reading-method-capi_26c23d0e50a69b94"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPPictureView`](../../docs/core_catalog/bindings/image.lm2#L67840)

  Extracts a view from 'src' picture into 'dst'. The rectangle for the view is defined by the top-left corner pixel coordinates (left, top) as well as its width and height. This rectangle must be fully be comprised inside the 'src' source picture.

  **Call shape [`WebPPictureView`](../../docs/core_catalog/bindings/image.lm2#L67840):**

  ```lm2
  image.libwebp\WebPPictureView(input_src input_left input_top input_width input_height input_dst)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Extracts a view from 'src' picture into 'dst'. The rectangle for the view is defined by the top-left corner pixel coordinates (left, top) as well as its width and height. This rectangle must be fully be comprised inside the 'src' source picture.

  If the source picture uses the YUV420 colorspace, the top and left coordinates will be snapped to even values. Picture 'src' must out-live 'dst' picture. Self-extraction of view is allowed ('src' equal to 'dst') as a mean of fast-cropping (but note that doing so, the original dimension will be lost).

  Picture 'dst' need not be initialized with WebPPictureInit() if it is different from 'src', since its content will be overwritten. Returns false in case of invalid parameters.

  </details>

  **C implementation:** [picture_rescale_enc.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=en#line-98)

  Source: [encode.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-440) · [LMX adapter: image.lm2:67824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67824) · [encode.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-451) · [LMX adapter: image.lm2:67824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67824)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_21241bef99fb79c2).

  <a id="reading-method-capi_21241bef99fb79c2"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPValidateConfig`](../../docs/core_catalog/bindings/image.lm2#L68340)

  Returns true if 'config' is non-NULL and all configuration parameters are within their valid ranges.

  **Call shape [`WebPValidateConfig`](../../docs/core_catalog/bindings/image.lm2#L68340):**

  ```lm2
  image.libwebp\WebPValidateConfig(input_config)
  ```

  <a id="worked-capi_c415a924a107d3a6"></a>
  **LMX example · `WebPValidateConfig`**

  Collect the inputs of `WebPValidateConfig` in one method description.

  ```lm2
  ReadWebPValidateConfig:
      const: config :@image.libwebp\WebPConfig
      return: image.libwebp\WEBP_NODISCARD_int
      run:
          return: image.libwebp\WebPValidateConfig(config)
  ```

  Calling `run` yields a `WEBP_NODISCARD_int` value that another method of the same input type can receive.

  **C implementation:** [config_enc.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fconfig_enc.c&lang=en#line-100)

  Source: [encode.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-201) · [LMX adapter: image.lm2:68334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68334) · [encode.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-203) · [LMX adapter: image.lm2:68334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68334)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_c415a924a107d3a6).

  <a id="reading-method-capi_c415a924a107d3a6"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_compress_settings_init`](../../docs/core_catalog/bindings/image.lm2#L69554)

  **Call shape [`lodepng_compress_settings_init`](../../docs/core_catalog/bindings/image.lm2#L69554):**

  ```lm2
  image.lodepng\lodepng_compress_settings_init(input_settings)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2319)

  Source: [lodepng.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-375) · [LMX adapter: image.lm2:69550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69550) · [lodepng.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-375) · [LMX adapter: image.lm2:69550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69550)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_58558a2265a70e46).

  <a id="reading-method-capi_58558a2265a70e46"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_decompress_settings_init`](../../docs/core_catalog/bindings/image.lm2#L69572)

  **Call shape [`lodepng_decompress_settings_init`](../../docs/core_catalog/bindings/image.lm2#L69572):**

  ```lm2
  image.lodepng\lodepng_decompress_settings_init(input_settings)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2340)

  Source: [lodepng.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-342) · [LMX adapter: image.lm2:69568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69568) · [lodepng.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-342) · [LMX adapter: image.lm2:69568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69568)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_a68ef3d835bd314a).

  <a id="reading-method-capi_a68ef3d835bd314a"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_encoder_settings_init`](../../docs/core_catalog/bindings/image.lm2#L69581)

  **Call shape [`lodepng_encoder_settings_init`](../../docs/core_catalog/bindings/image.lm2#L69581):**

  ```lm2
  image.lodepng\lodepng_encoder_settings_init(input_settings)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:6905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6905)

  Source: [lodepng.h:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-943) · [LMX adapter: image.lm2:69577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69577) · [lodepng.h:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-943) · [LMX adapter: image.lm2:69577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69577)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_088c0b6c09bb3563).

  <a id="reading-method-capi_088c0b6c09bb3563"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

<a id="family-encoding-frames"></a>
### Encoding frame sequences

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `config`, `enc_options`, `enc` | Encoder settings, PNG/WebP state, picture and output accumulator. Use the corresponding Init before filling fields. |
| `width`, `height` | Image dimensions in pixels. |
| `frame`, `timestamp_ms` | Next frame pixels and display-start time in milliseconds. A final Add with a null frame pointer sets animation end time. |
| `webp_data` | Output description of assembled WebP bytes. |
| `fourcc`, `chunk_data`, `copy_data` | Chunk code, bytes and copy choice. With copy_data = 0, keep source storage available to the container. |
| `arg1`, `arg2`, `arg3`, `arg4` | In WebPAnimEncoderNewInternal: width, height, animation options and ABI version. |

- [`image.WebPAnimEncoderAdd`](../../docs/core_catalog/bindings/image.lm2#L66931)

  Optimize the given frame for WebP, encode it and add it to the WebPAnimEncoder object. The last call to 'WebPAnimEncoderAdd' should be with frame = NULL, which indicates that no more frames are to be added. This call is also used to determine the duration of the last frame.

  **Result:** On error, returns false and frame->error_code is set appropriately.
  Otherwise, returns true.

  **Call shape [`WebPAnimEncoderAdd`](../../docs/core_catalog/bindings/image.lm2#L66931):**

  ```lm2
  image.libwebp\WebPAnimEncoderAdd(input_enc input_frame input_timestamp_ms input_config)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Optimize the given frame for WebP, encode it and add it to the WebPAnimEncoder object. The last call to 'WebPAnimEncoderAdd' should be with frame = NULL, which indicates that no more frames are to be added. This call is also used to determine the duration of the last frame.

  Parameters: enc - (in/out) object to which the frame is to be added. frame - (in/out) frame data in ARGB or YUV(A) format. If it is in YUV(A) format, it will be converted to ARGB, which incurs a small loss. timestamp_ms - (in) timestamp of this frame in milliseconds. Duration of a frame would be calculated as "timestamp of next frame - timestamp of this frame".

  Hence, timestamps should be in non-decreasing order. config - (in) encoding options; can be passed NULL to pick reasonable defaults.

  </details>

  **C implementation:** [anim_encode.c:1340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-1340)

  Source: [mux.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-485) · [LMX adapter: image.lm2:66913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66913) · [mux.h:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-503) · [LMX adapter: image.lm2:66913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66913)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_8ac153563341d092).

  <a id="reading-method-capi_8ac153563341d092"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPAnimEncoderAssemble`](../../docs/core_catalog/bindings/image.lm2#L66908)

  Assemble all frames added so far into a WebP bitstream. This call should be preceded by a call to 'WebPAnimEncoderAdd' with frame = NULL; if not, the duration of the last frame will be internally estimated. Parameters: enc - (in/out) object from which the frames are to be assembled. webp_data - (out) generated WebP bitstream.

  **Result:** True on success.

  **Call shape [`WebPAnimEncoderAssemble`](../../docs/core_catalog/bindings/image.lm2#L66908):**

  ```lm2
  image.libwebp\WebPAnimEncoderAssemble(input_enc input_webp_data)
  ```

  **C implementation:** [anim_encode.c:1532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-1532)

  Source: [mux.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-507) · [LMX adapter: image.lm2:66896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66896) · [mux.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-516) · [LMX adapter: image.lm2:66896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66896)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_331ec3ec049d6de6).

  <a id="reading-method-capi_331ec3ec049d6de6"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPAnimEncoderDelete`](../../docs/core_catalog/bindings/image.lm2#L68048)

  Deletes the WebPAnimEncoder object. Parameters: enc - (in/out) object to be deleted

  **Call shape [`WebPAnimEncoderDelete`](../../docs/core_catalog/bindings/image.lm2#L68048):**

  ```lm2
  image.libwebp\WebPAnimEncoderDelete(input_enc)
  ```

  **C implementation:** [anim_encode.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-321)

  Source: [mux.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-529) · [LMX adapter: image.lm2:68043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68043) · [mux.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-532) · [LMX adapter: image.lm2:68043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68043)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_77e7f4934113d429).

  <a id="reading-method-capi_77e7f4934113d429"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPAnimEncoderDeleteChunk`](../../docs/core_catalog/bindings/image.lm2#L66869)

  Deletes the chunk with the given 'fourcc' from the enc object. Parameters: enc - (in/out) object from which the chunk is to be deleted fourcc - (in) a character array containing the fourcc of the chunk; e.g., "ICCP", "XMP ", "EXIF", etc.

  **Result:** WEBP_MUX_INVALID_ARGUMENT - if enc or fourcc is NULL.
  WEBP_MUX_NOT_FOUND - If enc does not contain a chunk with the given fourcc.
  WEBP_MUX_OK - on success.

  **Call shape [`WebPAnimEncoderDeleteChunk`](../../docs/core_catalog/bindings/image.lm2#L66869):**

  ```lm2
  image.libwebp\WebPAnimEncoderDeleteChunk(input_enc input_fourcc)
  ```

  **C implementation:** [anim_encode.c:1608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-1608)

  Source: [mux.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-573) · [LMX adapter: image.lm2:66856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66856) · [mux.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-582) · [LMX adapter: image.lm2:66856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66856)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_dc7c09c5d15e6571).

  <a id="reading-method-capi_dc7c09c5d15e6571"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPAnimEncoderGetChunk`](../../docs/core_catalog/bindings/image.lm2#L67440)

  Gets a reference to the data of the chunk with id 'fourcc' in the enc object. The caller should NOT free the returned data. Parameters: enc - (in) object from which the chunk data is to be fetched fourcc - (in) a character array containing the fourcc of the chunk; e.g., "ICCP", "XMP ", "EXIF", etc. chunk_data - (out) returned chunk data

  **Result:** WEBP_MUX_INVALID_ARGUMENT - if enc, fourcc or chunk_data is NULL.
  WEBP_MUX_NOT_FOUND - If enc does not contain a chunk with the given id.
  WEBP_MUX_OK - on success.

  **Call shape [`WebPAnimEncoderGetChunk`](../../docs/core_catalog/bindings/image.lm2#L67440):**

  ```lm2
  image.libwebp\WebPAnimEncoderGetChunk(input_enc input_fourcc input_chunk_data)
  ```

  **C implementation:** [anim_encode.c:1602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-1602)

  Source: [mux.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-559) · [LMX adapter: image.lm2:67424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67424) · [mux.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-570) · [LMX adapter: image.lm2:67424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67424)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_47df5d34aefabc8f).

  <a id="reading-method-capi_47df5d34aefabc8f"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPAnimEncoderGetError`](../../docs/core_catalog/bindings/image.lm2#L68039)

  Get error string corresponding to the most recent call using 'enc'. The returned string is owned by 'enc' and is valid only until the next call to WebPAnimEncoderAdd() or WebPAnimEncoderAssemble() or WebPAnimEncoderDelete(). Parameters: enc - (in/out) object from which the error string is to be fetched.

  **Result:** NULL if 'enc' is NULL. Otherwise, returns the error string if the last call
  to 'enc' had an error, or an empty string if the last call was a success.

  **Call shape [`WebPAnimEncoderGetError`](../../docs/core_catalog/bindings/image.lm2#L68039):**

  ```lm2
  image.libwebp\WebPAnimEncoderGetError(input_enc)
  ```

  <a id="worked-capi_32e7b163ed690ccb"></a>
  **LMX example · `WebPAnimEncoderGetError`**

  Save the address returned by `WebPAnimEncoderGetError` and check it before accessing the data.

  ```lm2
  const: address :@char image.libwebp\WebPAnimEncoderGetError(enc)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [anim_encode.c:1590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-1590)

  Source: [mux.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-519) · [LMX adapter: image.lm2:68029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68029) · [mux.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-527) · [LMX adapter: image.lm2:68029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68029)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_32e7b163ed690ccb).

  <a id="reading-method-capi_32e7b163ed690ccb"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPAnimEncoderNew`](../../docs/core_catalog/bindings/image.lm2#L66786)

  Creates and initializes a WebPAnimEncoder object. Parameters: width/height - (in) canvas width and height of the animation. enc_options - (in) encoding options; can be passed NULL to pick reasonable defaults.

  **Result:** A pointer to the newly created WebPAnimEncoder object.
  Or NULL in case of memory error.

  **Call shape [`WebPAnimEncoderNew`](../../docs/core_catalog/bindings/image.lm2#L66786):**

  ```lm2
  image.libwebp\WebPAnimEncoderNew(input_width input_height input_enc_options)
  ```

  **Implementation in header:** [mux.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-479) · [LMX adapter: image.lm2:66774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66774)

  Source: [mux.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-471) · [LMX adapter: image.lm2:66774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66774) · [mux.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-479) · [LMX adapter: image.lm2:66774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66774)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_eddeea7843a4610a).

  <a id="reading-method-capi_eddeea7843a4610a"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPAnimEncoderNewInternal`](../../docs/core_catalog/bindings/image.lm2#L66803)

  Internal, version-checked, entry point.

  **Call shape [`WebPAnimEncoderNewInternal`](../../docs/core_catalog/bindings/image.lm2#L66803):**

  ```lm2
  image.libwebp\WebPAnimEncoderNewInternal(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [anim_encode.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-240)

  Source: [mux.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-467) · [LMX adapter: image.lm2:66791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66791) · [mux.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-468) · [LMX adapter: image.lm2:66791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66791)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_d730e3cbc79234f2).

  <a id="reading-method-capi_d730e3cbc79234f2"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPAnimEncoderSetChunk`](../../docs/core_catalog/bindings/image.lm2#L66891)

  ------------------------------------------------------------------------------ Non-image chunks.

  **Result:** WEBP_MUX_INVALID_ARGUMENT - if enc, fourcc or chunk_data is NULL.
  WEBP_MUX_MEMORY_ERROR - on memory allocation error.
  WEBP_MUX_OK - on success.

  **Call shape [`WebPAnimEncoderSetChunk`](../../docs/core_catalog/bindings/image.lm2#L66891):**

  ```lm2
  image.libwebp\WebPAnimEncoderSetChunk(input_enc input_fourcc input_chunk_data input_copy_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note: Only non-image related chunks should be managed through chunk APIs.
  (Image related chunks are: "ANMF", "VP8 ", "VP8L" and "ALPH").

  Adds a chunk with id 'fourcc' and data 'chunk_data' in the enc object.
  Any existing chunk(s) with the same id will be removed.
  Parameters:
  enc - (in/out) object to which the chunk is to be added
  fourcc - (in) a character array containing the fourcc of the given chunk;
  e.g., "ICCP", "XMP ", "EXIF", etc.
  chunk_data - (in) the chunk data to be added
  copy_data - (in) value 1 indicates given data WILL be copied to the enc
  object and value 0 indicates data will NOT be copied. If the
  data is not copied, it must exist until a call to
  WebPAnimEncoderAssemble() is made.

  </details>

  **C implementation:** [anim_encode.c:1595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-1595)

  Source: [mux.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-534) · [LMX adapter: image.lm2:66874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66874) · [mux.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-555) · [LMX adapter: image.lm2:66874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66874)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_19887ada13b0669f).

  <a id="reading-method-capi_19887ada13b0669f"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

<a id="family-encoding-memory"></a>
### Encoding to memory

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `config`, `settings`, `state`, `ctx`, `picture`, `desc` | Encoder settings, PNG/WebP state, picture and output accumulator. Use the corresponding Init before filling fields. |
| `image`, `img`, `data`, `rgb`, `rgba`, `bgr`, `bgra`, `row`, `scanline`, `src_r_one_byte_per_pixel`, `src_rg_two_byte_per_pixel`, `src_rgba_four_bytes_per_pixel` | Input image, row or block pixels. RGB/BGR/RGBA specifies channel order/count; stb block compressors take a 4 × 4 pixel block. |
| `width`, `height`, `w`, `h` | Image dimensions in pixels. |
| `stride` | Byte distance between pixel-row starts. |
| `out`, `output`, `outsize`, `out_len` | Output addresses for allocated storage and result length. WebPEncodeRGB* returns the length directly; QOI writes it to out_len. |
| `dest` | stb output block: 8 bytes for BC4/DXT1 and 16 bytes for BC5/DXT5. alpha selects DXT1 versus DXT5. |
| `in`, `insize` | zlib input bytes and length for compression/decompression. |
| `len`, `fmt`, `flags` | spng input byte length, pixel format and encoding flags. |
| `filename` | Output filename for lodepng _file variants. |
| `quality_factor`, `bitdepth`, `colortype`, `alpha`, `mode` | WebP quality 0…100, PNG color type/bit depth, or block-compressor mode/alpha setting. |

- [`image.WebPEncode`](../../docs/core_catalog/bindings/image.lm2#L67453)

  ------------------------------------------------------------------------------ Main call

  **Call shape [`WebPEncode`](../../docs/core_catalog/bindings/image.lm2#L67453):**

  ```lm2
  image.libwebp\WebPEncode(input_config input_picture)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Main encoding call, after config and picture have been initialized.
  'picture' must be less than 16384x16384 in dimension (cf WEBP_MAX_DIMENSION),
  and the 'config' object must be a valid one.
  Returns false in case of error, true otherwise.
  In case of error, picture->error_code is updated accordingly.
  'picture' can hold the source samples in both YUV(A) or ARGB input, depending
  on the value of 'picture->use_argb'. It is highly recommended to use
  the former for lossy encoding, and the latter for lossless encoding
  (when config.lossless is true). Automatic conversion from one format to
  another is provided but they both incur some loss.

  </details>

  **C implementation:** [webp_enc.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fwebp_enc.c&lang=en#line-334)

  Source: [encode.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-538) · [LMX adapter: image.lm2:67445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67445) · [encode.h:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-551) · [LMX adapter: image.lm2:67445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67445)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_3a66edfca53c289c).

  <a id="reading-method-capi_3a66edfca53c289c"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPEncodeBGR`](../../docs/core_catalog/bindings/image.lm2#L66256)

  **Call shape [`WebPEncodeBGR`](../../docs/core_catalog/bindings/image.lm2#L66256):**

  ```lm2
  image.libwebp\WebPEncodeBGR(input_bgr input_width input_height input_stride input_quality_factor input_output)
  ```

  **Macro-generated implementation:** [picture_enc.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-284) · [macro body: picture_enc.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-275)

  Source: [encode.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-54) · [LMX adapter: image.lm2:66243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66243)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_11353bcd24426031).

  <a id="reading-method-capi_11353bcd24426031"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPEncodeBGRA`](../../docs/core_catalog/bindings/image.lm2#L66273)

  **Call shape [`WebPEncodeBGRA`](../../docs/core_catalog/bindings/image.lm2#L66273):**

  ```lm2
  image.libwebp\WebPEncodeBGRA(input_bgra input_width input_height input_stride input_quality_factor input_output)
  ```

  **Macro-generated implementation:** [picture_enc.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-285) · [macro body: picture_enc.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-275)

  Source: [encode.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-60) · [LMX adapter: image.lm2:66260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66260)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_21425cae84b9447b).

  <a id="reading-method-capi_21425cae84b9447b"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPEncodeLosslessBGR`](../../docs/core_catalog/bindings/image.lm2#L66325)

  **Call shape [`WebPEncodeLosslessBGR`](../../docs/core_catalog/bindings/image.lm2#L66325):**

  ```lm2
  image.libwebp\WebPEncodeLosslessBGR(input_bgr input_width input_height input_stride input_output)
  ```

  **Macro-generated implementation:** [picture_enc.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-299) · [macro body: picture_enc.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-291)

  Source: [encode.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-74) · [LMX adapter: image.lm2:66314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66314)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_a034e6bffe8912dd).

  <a id="reading-method-capi_a034e6bffe8912dd"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPEncodeLosslessBGRA`](../../docs/core_catalog/bindings/image.lm2#L66340)

  **Call shape [`WebPEncodeLosslessBGRA`](../../docs/core_catalog/bindings/image.lm2#L66340):**

  ```lm2
  image.libwebp\WebPEncodeLosslessBGRA(input_bgra input_width input_height input_stride input_output)
  ```

  **Macro-generated implementation:** [picture_enc.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-300) · [macro body: picture_enc.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-291)

  Source: [encode.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-80) · [LMX adapter: image.lm2:66329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66329)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_e5a390aaaab8bf80).

  <a id="reading-method-capi_e5a390aaaab8bf80"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPEncodeLosslessRGB`](../../docs/core_catalog/bindings/image.lm2#L66358)

  These functions are the equivalent of the above, but compressing in a lossless manner. Files are usually larger than lossy format, but will not suffer any compression loss. Note these functions, like the lossy versions, use the library's default settings. For lossless this means 'exact' is disabled. RGB values in transparent areas will be modified to improve compression. To avoid this, use WebPEncode() and set WebPConfig::exact to 1.

  **Call shape [`WebPEncodeLosslessRGB`](../../docs/core_catalog/bindings/image.lm2#L66358):**

  ```lm2
  image.libwebp\WebPEncodeLosslessRGB(input_rgb input_width input_height input_stride input_output)
  ```

  **Macro-generated implementation:** [picture_enc.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-296) · [macro body: picture_enc.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-291)

  Source: [encode.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-64) · [LMX adapter: image.lm2:66344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66344) · [encode.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-71) · [LMX adapter: image.lm2:66344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66344)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_8f3f71e28ae90bc4).

  <a id="reading-method-capi_8f3f71e28ae90bc4"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPEncodeLosslessRGBA`](../../docs/core_catalog/bindings/image.lm2#L66373)

  **Call shape [`WebPEncodeLosslessRGBA`](../../docs/core_catalog/bindings/image.lm2#L66373):**

  ```lm2
  image.libwebp\WebPEncodeLosslessRGBA(input_rgba input_width input_height input_stride input_output)
  ```

  **Macro-generated implementation:** [picture_enc.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-297) · [macro body: picture_enc.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-291)

  Source: [encode.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-77) · [LMX adapter: image.lm2:66362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66362)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_9c0f880d78e94f4e).

  <a id="reading-method-capi_9c0f880d78e94f4e"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

  <a id="scenario-more_systems_webp_lossless"></a>
  **Preserve RGBA losslessly in WebP**

  Encode two RGBA pixels with WebPEncodeLosslessRGBA. Supply an eight-byte stride: the distance between the starts of consecutive rows.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsWebpLossless:
      return: int
      run:
          pixels :[]uchar [20 40 60 255 90 120 150 128]
          encoded :@uchar 0
          size :size_t image.libwebp\WebPEncodeLosslessRGBA(@pixels[0] 2 1 8 @encoded)
          standard.assert(size > 0 && encoded != 0)
          int:
              width := 0
              height := 0
          restored :@uchar image.libwebp\WebPDecodeRGBA(encoded size @width @height)
          standard.assert(restored != 0 && width = 2 && height = 1)
          standard.assert(standard.memcmp(restored @pixels[0] 8) = 0)
          image.libwebp\WebPFree(restored)
          image.libwebp\WebPFree(encoded)
          standard.puts("WebP lossless: 2 RGBA pixels preserved")
          return: 0
  ```

  Decoding restores the 2 × 1 dimensions and all eight bytes. Release both allocated buffers with WebPFree.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_webp_lossless.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_webp_lossless.lm3&lang=en&ref=main#line-1)

- [`image.WebPEncodeRGB`](../../docs/core_catalog/bindings/image.lm2#L66292)

  ------------------------------------------------------------------------------ One-stop-shop call! No questions asked:

  **Call shape [`WebPEncodeRGB`](../../docs/core_catalog/bindings/image.lm2#L66292):**

  ```lm2
  image.libwebp\WebPEncodeRGB(input_rgb input_width input_height input_stride input_quality_factor input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns the size of the compressed data (pointed to by *output), or 0 if
  an error occurred. The compressed data must be released by the caller
  using the call 'WebPFree(*output)'.
  These functions compress using the lossy format, and the quality_factor
  can go from 0 (smaller output, lower quality) to 100 (best quality,
  larger output).

  </details>

  **Macro-generated implementation:** [picture_enc.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-281) · [macro body: picture_enc.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-275)

  Source: [encode.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-42) · [LMX adapter: image.lm2:66277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66277) · [encode.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-51) · [LMX adapter: image.lm2:66277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66277)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_4e3a9aecffd47348).

  <a id="reading-method-capi_4e3a9aecffd47348"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPEncodeRGBA`](../../docs/core_catalog/bindings/image.lm2#L66309)

  **Call shape [`WebPEncodeRGBA`](../../docs/core_catalog/bindings/image.lm2#L66309):**

  ```lm2
  image.libwebp\WebPEncodeRGBA(input_rgba input_width input_height input_stride input_quality_factor input_output)
  ```

  **Macro-generated implementation:** [picture_enc.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-282) · [macro body: picture_enc.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-275)

  Source: [encode.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-57) · [LMX adapter: image.lm2:66296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66296)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_7a9b281277c1c9f6).

  <a id="reading-method-capi_7a9b281277c1c9f6"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPGetEncoderVersion`](../../docs/core_catalog/bindings/image.lm2#L67966)

  Return the encoder's version number, packed in hexadecimal using 8bits for each of major/minor/revision. E.g: v2.5.7 is 0x020507.

  **Call shape [`WebPGetEncoderVersion`](../../docs/core_catalog/bindings/image.lm2#L67966):**

  ```lm2
  image.libwebp\WebPGetEncoderVersion()
  ```

  <a id="worked-capi_c90284965b3412c7"></a>
  **LMX example · `WebPGetEncoderVersion`**

  Compare the version number with a previously recorded `expectedVersion`.

  ```lm2
  int:
      versionCode := image.libwebp\WebPGetEncoderVersion()
      sameVersion := versionCode = expectedVersion
  ```

  If they differ, both numbers remain available for display.

  **C implementation:** [webp_enc.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fwebp_enc.c&lang=en#line-36)

  Source: [encode.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-38) · [LMX adapter: image.lm2:67940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67940) · [encode.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-40) · [LMX adapter: image.lm2:67940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67940)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_c90284965b3412c7).

  <a id="reading-method-capi_c90284965b3412c7"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_encode`](../../docs/core_catalog/bindings/image.lm2#L69287)

  This function allocates the out buffer with standard malloc and stores the size in *outsize.

  **Upstream usage excerpt:**

  ```c
  LodePNGState state;

  lodepng_state_init(&state);
  /*optionally customize the state*/

  error = lodepng_encode(&png, &pngsize, image, width, height, &state);
  if(!error) lodepng_save_file(png, pngsize, filename);

  /*if there's an error, display it*/
  if(error) printf("error %u: %s\n", error, lodepng_error_text(error));

  lodepng_state_cleanup(&state);
  free(png);
  ```

  Pass input and output filenames as command arguments. Example license — zlib.

  **Call shape [`lodepng_encode`](../../docs/core_catalog/bindings/image.lm2#L69287):**

  ```lm2
  image.lodepng\lodepng_encode(input_out input_outsize input_image input_w input_h input_state)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:6510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6510)

  Source: [lodepng.h:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1014) · [LMX adapter: image.lm2:69272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69272) · [lodepng.h:1015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1015) · [LMX adapter: image.lm2:69272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69272)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_ed4873d25120d1e5).

  <a id="reading-method-capi_ed4873d25120d1e5"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_encode24`](../../docs/core_catalog/bindings/image.lm2#L69232)

  Same as lodepng_encode_memory, but always encodes from 24-bit RGB raw image.

  **Call shape [`lodepng_encode24`](../../docs/core_catalog/bindings/image.lm2#L69232):**

  ```lm2
  image.lodepng\lodepng_encode24(input_out input_outsize input_image input_w input_h)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:6881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6881)

  Source: [lodepng.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-216) · [LMX adapter: image.lm2:69219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69219) · [lodepng.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-217) · [LMX adapter: image.lm2:69219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69219)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_0c064af48e4e2820).

  <a id="reading-method-capi_0c064af48e4e2820"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_encode24_file`](../../docs/core_catalog/bindings/image.lm2#L68876)

  Same as lodepng_encode_file, but always encodes from 24-bit RGB raw image.

  **Call shape [`lodepng_encode24_file`](../../docs/core_catalog/bindings/image.lm2#L68876):**

  ```lm2
  image.lodepng\lodepng_encode24_file(input_filename input_image input_w input_h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: Wide-character filenames are not supported, you can use an external method
  to handle such files and encode in-memory.

  </details>

  **C implementation in original .cpp:** [lodepng.cpp:6900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6900)

  Source: [lodepng.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-240) · [LMX adapter: image.lm2:68865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68865) · [lodepng.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-244) · [LMX adapter: image.lm2:68865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68865)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_408cd4b16bc67690).

  <a id="reading-method-capi_408cd4b16bc67690"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_encode32`](../../docs/core_catalog/bindings/image.lm2#L69242)

  Same as lodepng_encode_memory, but always encodes from 32-bit RGBA raw image.

  **Upstream usage excerpt:**

  ```c
  */
  void encodeTwoSteps(const char* filename, const unsigned char* image, unsigned width, unsigned height) {
    unsigned char* png;
    size_t pngsize;

    unsigned error = lodepng_encode32(&png, &pngsize, image, width, height);
    if(!error) lodepng_save_file(png, pngsize, filename);

    /*if there's an error, display it*/
    if(error) printf("error %u: %s\n", error, lodepng_error_text(error));

    free(png);
  }
  ```

  Pass input and output filenames as command arguments. Example license — zlib.

  **Call shape [`lodepng_encode32`](../../docs/core_catalog/bindings/image.lm2#L69242):**

  ```lm2
  image.lodepng\lodepng_encode32(input_out input_outsize input_image input_w input_h)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:6877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6877)

  Source: [lodepng.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-212) · [LMX adapter: image.lm2:69219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69219) · [lodepng.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-213) · [LMX adapter: image.lm2:69219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69219)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_15df76dd4fba9072).

  <a id="reading-method-capi_15df76dd4fba9072"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

  <a id="scenario-png-rgba-roundtrip"></a>
  **Preserve color and transparency in PNG**

  Create a 2-by-2 image with four RGBA pixels: three color channels and an alpha channel per pixel. Encode a PNG in memory and decode it again.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/image.lm2"

  PngRgbaRoundtrip:
      return: int
      run:
          pixels :[]uchar [255 0 0 255 0 255 0 255 0 0 255 128 255 255 255 255]
          @uchar:
              png := 0
              restored := 0
          size :size_t 0
          uint:
              width := 0
              height := 0
              error := image.lodepng_encode32(@png @size @pixels[0] 2 2)
          if: error != 0
              standard.free(png)
              return: 1
          error := image.lodepng_decode32(@restored @width @height png size)
          standard.free(png)
          if: error != 0
              standard.free(restored)
              return: 1
          ok :int (width = 2 && height = 2 && standard.memcmp(restored @pixels[0] 16) = 0)
          standard.free(restored)
          if: ok = 0
              return: 1
          standard.puts("png-rgba-roundtrip: ok")
          return: 0
  ```

  The dimensions and all 16 bytes are restored, including a partially transparent pixel. Both buffers allocated by LodePNG are freed.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fpng-rgba-roundtrip.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fpng-rgba-roundtrip.lm3&lang=en&ref=main#line-1)

- [`image.lodepng_encode32_file`](../../docs/core_catalog/bindings/image.lm2#L68885)

  Same as lodepng_encode_file, but always encodes from 32-bit RGBA raw image.

  **Upstream usage excerpt:**

  ```c
  Encode from raw pixels to disk with a single function call
  The image argument has width * height RGBA pixels or width * height * 4 bytes
  */
  void encodeOneStep(const char* filename, const unsigned char* image, unsigned width, unsigned height) {
    /*Encode the image*/
    unsigned error = lodepng_encode32_file(filename, image, width, height);

    /*if there's an error, display it*/
    if(error) printf("error %u: %s\n", error, lodepng_error_text(error));
  }

  /*
  Example 2
  ```

  Pass input and output filenames as command arguments. Example license — zlib.

  **Call shape [`lodepng_encode32_file`](../../docs/core_catalog/bindings/image.lm2#L68885):**

  ```lm2
  image.lodepng\lodepng_encode32_file(input_filename input_image input_w input_h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: Wide-character filenames are not supported, you can use an external method
  to handle such files and encode in-memory.

  </details>

  **C implementation in original .cpp:** [lodepng.cpp:6896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6896)

  Source: [lodepng.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-233) · [LMX adapter: image.lm2:68865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68865) · [lodepng.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-237) · [LMX adapter: image.lm2:68865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68865)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_83cc33ae18519da7).

  <a id="reading-method-capi_83cc33ae18519da7"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_encode_file`](../../docs/core_catalog/bindings/image.lm2#L68906)

  Converts raw pixel data into a PNG file on disk. Same as the other encode functions, but instead takes a filename as output.

  **Call shape [`lodepng_encode_file`](../../docs/core_catalog/bindings/image.lm2#L68906):**

  ```lm2
  image.lodepng\lodepng_encode_file(input_filename input_image input_w input_h input_colortype input_bitdepth)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: This overwrites existing files without warning!

  NOTE: Wide-character filenames are not supported, you can use an external method
  to handle such files and encode in-memory.

  </details>

  **C implementation in original .cpp:** [lodepng.cpp:6886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6886)

  Source: [lodepng.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-221) · [LMX adapter: image.lm2:68890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68890) · [lodepng.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-229) · [LMX adapter: image.lm2:68890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68890)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_da57b44af1e26f1d).

  <a id="reading-method-capi_da57b44af1e26f1d"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_encode_memory`](../../docs/core_catalog/bindings/image.lm2#L69267)

  Converts raw pixel data into a PNG image in memory. The colortype and bitdepth of the output PNG image cannot be chosen, they are automatically determined by the colortype, bitdepth and content of the input pixel data.

  **Result:** LodePNG error code (0 means no error).

  **Call shape [`lodepng_encode_memory`](../../docs/core_catalog/bindings/image.lm2#L69267):**

  ```lm2
  image.lodepng\lodepng_encode_memory(input_out input_outsize input_image input_w input_h input_colortype input_bitdepth)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Converts raw pixel data into a PNG image in memory. The colortype and bitdepth of the output PNG image cannot be chosen, they are automatically determined by the colortype, bitdepth and content of the input pixel data.

  Note: for 16-bit per channel colors, needs big endian format like PNG does. Must be freed after usage with free(*out). w * h * (bytes per pixel), bytes per pixel depends on colortype and bitdepth.

  </details>

  **C implementation in original .cpp:** [lodepng.cpp:6863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6863)

  Source: [lodepng.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-192) · [LMX adapter: image.lm2:69247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69247) · [lodepng.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-208) · [LMX adapter: image.lm2:69247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69247)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_91bd9cc5e98c4bfb).

  <a id="reading-method-capi_91bd9cc5e98c4bfb"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

  <a id="scenario-png-gray-to-rgba"></a>
  **Decode a grayscale PNG as RGBA**

  Encode four grayscale levels: 0, 85, 170 and 255. Inspect only the PNG header dimensions first, then request a full RGBA decode.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/image.lm2"
  include: "../bindings/extensions/lodepng.lm2"

  PngGrayToRgba:
      return: int
      run:
          gray :[]uchar [0 85 170 255]
          @uchar:
              png := 0
              rgba := 0
          size :size_t 0
          uint:
              width := 0
              height := 0
              error := image.lodepng_encode_memory(@png @size @gray[0] 4 1 lodepng.LCT_GREY() 8)
          if: error != 0
              standard.free(png)
              return: 1
          state :image.lodepng\LodePNGState
          image.lodepng_state_init(@state)
          error := image.lodepng_inspect(@width @height @state png size)
          image.lodepng_state_cleanup(@state)
          if: error != 0 || width != 4 || height != 1
              standard.free(png)
              return: 1
          error := image.lodepng_decode32(@rgba @width @height png size)
          standard.free(png)
          if: error != 0
              standard.free(rgba)
              return: 1
          ok :int (width = 4 && height = 1)
          i :uint 0
          while: i < 4
              if: rgba[4 * i] != gray[i] || rgba[4 * i + 1] != gray[i] || rgba[4 * i + 2] != gray[i] || rgba[4 * i + 3] != 255
                  ok := 0
              i += 1
          standard.free(rgba)
          if: ok = 0
              return: 1
          standard.puts("png-gray-to-rgba: ok")
          return: 0
  ```

  The size is 4 by 1. Each gray level is copied to red, green and blue, and the added alpha channel is 255.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fpng-gray-to-rgba.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fpng-gray-to-rgba.lm3&lang=en&ref=main#line-1)

- [`image.lodepng_zlib_compress`](../../docs/core_catalog/bindings/image.lm2#L69181)

  Compresses data with Zlib. Reallocates the out buffer and appends the data. Zlib adds a small header and trailer around the deflate data. The data is output in the format of the zlib specification. Either, *out must be NULL and *outsize must be 0, or, *out must be a valid buffer and *outsize its size in bytes. out must be freed by user after usage.

  **Call shape [`lodepng_zlib_compress`](../../docs/core_catalog/bindings/image.lm2#L69181):**

  ```lm2
  image.lodepng\lodepng_zlib_compress(input_out input_outsize input_in input_insize input_settings)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2241)

  Source: [lodepng.h:1141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1141) · [LMX adapter: image.lm2:69155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69155) · [lodepng.h:1148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1148) · [LMX adapter: image.lm2:69155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69155)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_1deed667362136f4).

  <a id="reading-method-capi_1deed667362136f4"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_zlib_decompress`](../../docs/core_catalog/bindings/image.lm2#L69214)

  Decompresses Zlib data. Reallocates the out buffer and appends the data. The data must be according to the zlib specification. Either, *out must be NULL and *outsize must be 0, or, *out must be a valid buffer and *outsize its size in bytes. out must be freed by user after usage.

  **Call shape [`lodepng_zlib_decompress`](../../docs/core_catalog/bindings/image.lm2#L69214):**

  ```lm2
  image.lodepng\lodepng_zlib_decompress(input_out input_outsize input_in input_insize input_settings)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2202)

  Source: [lodepng.h:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1129) · [LMX adapter: image.lm2:69186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69186) · [lodepng.h:1135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1135) · [LMX adapter: image.lm2:69186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69186)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_f23d619238289cc6).

  <a id="reading-method-capi_f23d619238289cc6"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.qoi_encode`](../../docs/core_catalog/bindings/image.lm2#L70638)

  Encode raw RGB or RGBA pixels into a QOI image in memory.

  **Call shape [`qoi_encode`](../../docs/core_catalog/bindings/image.lm2#L70638):**

  ```lm2
  image.qoi\qoi_encode(input_data input_desc input_out_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The function either returns NULL on failure (invalid parameters or malloc
  failed) or a pointer to the encoded data on success. On success the out_len
  is set to the size in bytes of the encoded data.

  The returned qoi data should be free()d after use.

  </details>

  **Implementation in header:** [qoi.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-356) · [LMX adapter: image.lm2:70628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70628)

  Source: [qoi.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-270) · [LMX adapter: image.lm2:70628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70628) · [qoi.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-278) · [LMX adapter: image.lm2:70628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70628)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_qoi.md#method-capi_de18374fa8b80584).

  <a id="reading-method-capi_de18374fa8b80584"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

  <a id="scenario-more_systems_qoi_pixels"></a>
  **Preserve transparent pixels in QOI**

  Encode three RGBA pixels in memory. RGBA stores red, green, blue and opacity as separate bytes.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/graphics_qoi.lm2"

  MoreSystemsQoiPixels:
      return: int
      run:
          pixels :[]uchar [255 0 0 255 0 255 0 128 0 0 255 0]
          image.qoi\qoi_desc: format restored
          format\width := 3
          format\height := 1
          format\channels := 4
          format\colorspace := graphics_qoi.QOI_SRGB()
          size :int 0
          encoded :@ image.qoi\qoi_encode(@pixels[0] @format @size)
          standard.assert(encoded != 0 && size > 0)
          decoded :@ image.qoi\qoi_decode(encoded size @restored 4)
          standard.assert(decoded != 0 && restored\width = 3 && restored\height = 1 && restored\channels = 4)
          standard.assert(standard.memcmp(decoded @pixels[0] 12) = 0)
          standard.free(decoded)
          standard.free(encoded)
          standard.puts("QOI: 3 RGBA pixels preserved")
          return: 0
  ```

  Decoding preserves the dimensions, channel count and all 12 bytes. Release both buffers allocated by the library.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_qoi_pixels.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_qoi_pixels.lm3&lang=en&ref=main#line-1)

- [`image.spng_encode_chunks`](../../docs/core_catalog/bindings/image.lm2#L65392)

  **Call shape [`spng_encode_chunks`](../../docs/core_catalog/bindings/image.lm2#L65392):**

  ```lm2
  image.libspng\spng_encode_chunks(input_ctx)
  ```

  **C implementation:** [spng.c:4703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-4703)

  Source: [spng.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-482) · [LMX adapter: image.lm2:65382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65382)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_e8f0e78507f64cd6).

  <a id="reading-method-capi_e8f0e78507f64cd6"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_encode_image`](../../docs/core_catalog/bindings/image.lm2#L64761)

  Encode

  **Upstream usage excerpt:**

  ```c
  /* When encoding fmt is the source format */
  /* SPNG_FMT_PNG is a special value that matches the format in ihdr */
  fmt = SPNG_FMT_PNG;

  /* SPNG_ENCODE_FINALIZE will finalize the PNG with the end-of-file marker */
  ret = spng_encode_image(ctx, image, length, fmt, SPNG_ENCODE_FINALIZE);

  if(ret)
  {
      printf("spng_encode_image() error: %s\n", spng_strerror(ret));
      goto encode_error;
  }

  ```

  Supply a PNG image. Example license — BSD-2-Clause.

  **Call shape [`spng_encode_image`](../../docs/core_catalog/bindings/image.lm2#L64761):**

  ```lm2
  image.libspng\spng_encode_image(input_ctx input_img input_len input_fmt input_flags)
  ```

  **C implementation:** [spng.c:4737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-4737)

  Source: [spng.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-476) · [LMX adapter: image.lm2:64748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64748) · [spng.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-477) · [LMX adapter: image.lm2:64748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64748)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_07743c075eb49b7e).

  <a id="reading-method-capi_07743c075eb49b7e"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_encode_row`](../../docs/core_catalog/bindings/image.lm2#L64729)

  **Call shape [`spng_encode_row`](../../docs/core_catalog/bindings/image.lm2#L64729):**

  ```lm2
  image.libspng\spng_encode_row(input_ctx input_row input_len)
  ```

  **C implementation:** [spng.c:4694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-4694)

  Source: [spng.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-481) · [LMX adapter: image.lm2:64720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64720) · [spng.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-481) · [LMX adapter: image.lm2:64720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64720)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_05ef9982c7700f1a).

  <a id="reading-method-capi_05ef9982c7700f1a"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_encode_scanline`](../../docs/core_catalog/bindings/image.lm2#L64743)

  Progressive encode

  **Call shape [`spng_encode_scanline`](../../docs/core_catalog/bindings/image.lm2#L64743):**

  ```lm2
  image.libspng\spng_encode_scanline(input_ctx input_scanline input_len)
  ```

  **C implementation:** [spng.c:4685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-4685)

  Source: [spng.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-479) · [LMX adapter: image.lm2:64733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64733) · [spng.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-480) · [LMX adapter: image.lm2:64733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64733)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_200cb244074c7024).

  <a id="reading-method-capi_200cb244074c7024"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stb_compress_bc4_block`](../../docs/core_catalog/bindings/image.lm2#L75940)

  **Call shape [`stb_compress_bc4_block`](../../docs/core_catalog/bindings/image.lm2#L75940):**

  ```lm2
  image.stb\stb_compress_bc4_block(input_dest input_src_r_one_byte_per_pixel)
  ```

  **Implementation in header:** [stb_dxt.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=en#line-619) · [LMX adapter: image.lm2:75932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75932)

  Source: [stb_dxt.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=en#line-60) · [LMX adapter: image.lm2:75932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75932) · [stb_dxt.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=en#line-60) · [LMX adapter: image.lm2:75932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_53676c15ead4d085).

  <a id="reading-method-capi_53676c15ead4d085"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`image.stb_compress_bc5_block`](../../docs/core_catalog/bindings/image.lm2#L75952)

  **Call shape [`stb_compress_bc5_block`](../../docs/core_catalog/bindings/image.lm2#L75952):**

  ```lm2
  image.stb\stb_compress_bc5_block(input_dest input_src_rg_two_byte_per_pixel)
  ```

  **Implementation in header:** [stb_dxt.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=en#line-624) · [LMX adapter: image.lm2:75944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75944)

  Source: [stb_dxt.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=en#line-61) · [LMX adapter: image.lm2:75944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75944) · [stb_dxt.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=en#line-61) · [LMX adapter: image.lm2:75944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75944)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_8e54211c2571b933).

  <a id="reading-method-capi_8e54211c2571b933"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`image.stb_compress_dxt_block`](../../docs/core_catalog/bindings/image.lm2#L75968)

  **Call shape [`stb_compress_dxt_block`](../../docs/core_catalog/bindings/image.lm2#L75968):**

  ```lm2
  image.stb\stb_compress_dxt_block(input_dest input_src_rgba_four_bytes_per_pixel input_alpha input_mode)
  ```

  **Implementation in header:** [stb_dxt.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=en#line-601) · [LMX adapter: image.lm2:75957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75957)

  Source: [stb_dxt.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=en#line-59) · [LMX adapter: image.lm2:75957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75957) · [stb_dxt.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=en#line-59) · [LMX adapter: image.lm2:75957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75957)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_a195492b4a42878c).

  <a id="reading-method-capi_a195492b4a42878c"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

<a id="family-encoding-output"></a>
### Writing files and streams

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `data` | For stbi_write*/qoi_write, input pixels; for WebPMemoryWrite, an encoded byte chunk appended to the writer. |
| `picture`, `writer` | WebPPicture whose custom_ptr points to a WebPMemoryWriter; writer accumulates bytes and is released with Clear. |
| `surface` | SDL surface saved as an image or modified through WriteSurfacePixel. |
| `desc` | Encoder settings, PNG/WebP state, picture and output accumulator. Use the corresponding Init before filling fields. |
| `img` | Input image, row or block pixels. RGB/BGR/RGBA specifies channel order/count; stb block compressors take a 4 × 4 pixel block. |
| `w`, `h` | Image dimensions in pixels. |
| `stride_in_bytes` | Byte distance between pixel-row starts. |
| `file`, `file_name`, `filename`, `dst`, `func`, `context`, `closeio` | Output file/stream or write callback with context data. closeio controls closing the stream after writing. |
| `buffer`, `buffersize`, `data_size` | Encoded file bytes and length for lodepng_save_file; WebPMemoryWrite data_size is the chunk length accumulated by the writer. |
| `x`, `y`, `r`, `g`, `b`, `a` | In SDL_WriteSurfacePixel, x/y is a position and r/g/b/a is the pixel color. In stbi_write_jpg, x/y is image dimensions. |
| `comp`, `quality`, `flip_boolean` | Channel count, JPEG quality and vertical-flip setting before writing. |
| `out_path_image`, `out_path_atlas_txt`, `atlas`, `imgs`, `img_count`, `names` | Atlas image/description paths, atlas pixels and sprite-description array with count/names. |

- [`image.SaveBMP`](../../docs/core_catalog/bindings/image.lm2#L72299)

  Save a surface to a file in BMP format.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SaveBMP`](../../docs/core_catalog/bindings/image.lm2#L72299):**

  ```lm2
  image.sdl\SaveBMP(input_surface input_file)
  ```

  <a id="worked-capi_f79eab64b1311f46"></a>
  **LMX example · `SDL_SaveBMP`**

  Record the answer from `SaveBMP` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool image.sdl\SaveBMP(surface file)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  Surfaces with a 24-bit, 32-bit and paletted 8-bit format get saved in the
  BMP directly. Other RGB formats with 8-bit or higher get converted to a
  24-bit surface or, if they have an alpha mask or a colorkey, to a 32-bit
  surface before they are saved. YUV and paletted 1-bit and 4-bit formats are
  not supported.

  threadsafety: This function can be called on different threads with
  different surfaces.

  since: This function is available since SDL 3.2.0.

  sa: SDL_LoadBMP
  sa: SDL_SaveBMP_IO

  </details>

  **C implementation:** [SDL_bmp.c:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_bmp.c&lang=en#line-930)

  Source: [SDL_surface.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-620) · [LMX adapter: image.lm2:72290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72290) · [SDL_surface.h:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-642) · [LMX adapter: image.lm2:72290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72290)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f79eab64b1311f46).

  <a id="reading-method-capi_f79eab64b1311f46"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`image.SaveBMP_IO`](../../docs/core_catalog/bindings/image.lm2#L72513)

  Save a surface to a seekable SDL data stream in BMP format.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SaveBMP_IO`](../../docs/core_catalog/bindings/image.lm2#L72513):**

  ```lm2
  image.sdl\SaveBMP_IO(input_surface input_dst input_closeio)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Surfaces with a 24-bit, 32-bit and paletted 8-bit format get saved in the
  BMP directly. Other RGB formats with 8-bit or higher get converted to a
  24-bit surface or, if they have an alpha mask or a colorkey, to a 32-bit
  surface before they are saved. YUV and paletted 1-bit and 4-bit formats are
  not supported.

  threadsafety: This function can be called on different threads with
  different surfaces.

  since: This function is available since SDL 3.2.0.

  sa: SDL_LoadBMP_IO
  sa: SDL_SaveBMP

  </details>

  **C implementation:** [SDL_bmp.c:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_bmp.c&lang=en#line-913)

  Source: [SDL_surface.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-594) · [LMX adapter: image.lm2:72502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72502) · [SDL_surface.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-618) · [LMX adapter: image.lm2:72502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72502)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7afedbc6933c8b51).

  <a id="reading-method-capi_7afedbc6933c8b51"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`image.SavePNG`](../../docs/core_catalog/bindings/image.lm2#L72307)

  Save a surface to a file in PNG format.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SavePNG`](../../docs/core_catalog/bindings/image.lm2#L72307):**

  ```lm2
  image.sdl\SavePNG(input_surface input_file)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function can be called on different threads with
  different surfaces.

  since: This function is available since SDL 3.4.0.

  sa: SDL_LoadPNG
  sa: SDL_SavePNG_IO

  </details>

  **C implementation:** [SDL_stb.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_stb.c&lang=en#line-513)

  Source: [SDL_surface.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-714) · [LMX adapter: image.lm2:72290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72290) · [SDL_surface.h:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-730) · [LMX adapter: image.lm2:72290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72290)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a6b72834e54a8247).

  <a id="reading-method-capi_a6b72834e54a8247"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`image.SavePNG_IO`](../../docs/core_catalog/bindings/image.lm2#L72522)

  Save a surface to a seekable SDL data stream in PNG format.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SavePNG_IO`](../../docs/core_catalog/bindings/image.lm2#L72522):**

  ```lm2
  image.sdl\SavePNG_IO(input_surface input_dst input_closeio)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function can be called on different threads with
  different surfaces.

  since: This function is available since SDL 3.4.0.

  sa: SDL_LoadPNG_IO
  sa: SDL_SavePNG

  </details>

  **C implementation:** [SDL_stb.c:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_stb.c&lang=en#line-426)

  Source: [SDL_surface.h:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-694) · [LMX adapter: image.lm2:72502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72502) · [SDL_surface.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-712) · [LMX adapter: image.lm2:72502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72502)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e4fbf337035cd760).

  <a id="reading-method-capi_e4fbf337035cd760"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`image.WriteSurfacePixel`](../../docs/core_catalog/bindings/image.lm2#L72375)

  Writes a single pixel to a surface.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_WriteSurfacePixel`](../../docs/core_catalog/bindings/image.lm2#L72375):**

  ```lm2
  image.sdl\WriteSurfacePixel(input_surface input_x input_y input_r input_g input_b input_a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function prioritizes correctness over speed: it is suitable for unit
  tests, but is not intended for use in a game engine.

  Like SDL_MapRGBA, this uses the entire 0..255 range when converting color
  components from pixel formats with less than 8 bits per RGB component.

  threadsafety: This function can be called on different threads with
  different surfaces.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_surface.c:2947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-2947)

  Source: [SDL_surface.h:1714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1714) · [LMX adapter: image.lm2:72360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72360) · [SDL_surface.h:1738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1738) · [LMX adapter: image.lm2:72360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72360)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_42b1c98d7e3dedd5).

  <a id="reading-method-capi_42b1c98d7e3dedd5"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WriteSurfacePixelFloat`](../../docs/core_catalog/bindings/image.lm2#L72395)

  Writes a single pixel to a surface.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_WriteSurfacePixelFloat`](../../docs/core_catalog/bindings/image.lm2#L72395):**

  ```lm2
  image.sdl\WriteSurfacePixelFloat(input_surface input_x input_y input_r input_g input_b input_a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function prioritizes correctness over speed: it is suitable for unit
  tests, but is not intended for use in a game engine.

  threadsafety: This function can be called on different threads with
  different surfaces.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_surface.c:3003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-3003)

  Source: [SDL_surface.h:1740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1740) · [LMX adapter: image.lm2:72380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72380) · [SDL_surface.h:1761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1761) · [LMX adapter: image.lm2:72380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72380)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_81995cd50ea221f0).

  <a id="reading-method-capi_81995cd50ea221f0"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPMemoryWrite`](../../docs/core_catalog/bindings/image.lm2#L66490)

  The custom writer to be used with WebPMemoryWriter as custom_ptr. Upon completion, writer.mem and writer.size will hold the coded data. writer.mem must be freed by calling WebPMemoryWriterClear.

  **Call shape [`WebPMemoryWrite`](../../docs/core_catalog/bindings/image.lm2#L66490):**

  ```lm2
  image.libwebp\WebPMemoryWrite(input_data input_data_size input_picture)
  ```

  **C implementation:** [picture_enc.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-197)

  Source: [encode.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-261) · [LMX adapter: image.lm2:66479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66479) · [encode.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-264) · [LMX adapter: image.lm2:66479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66479)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_338aa5b20e2e9a84).

  <a id="reading-method-capi_338aa5b20e2e9a84"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPMemoryWriterClear`](../../docs/core_catalog/bindings/image.lm2#L68224)

  The following must be called to deallocate writer->mem memory. The 'writer' object itself is not deallocated.

  **Call shape [`WebPMemoryWriterClear`](../../docs/core_catalog/bindings/image.lm2#L68224):**

  ```lm2
  image.libwebp\WebPMemoryWriterClear(input_writer)
  ```

  **C implementation:** [picture_enc.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-229)

  Source: [encode.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-258) · [LMX adapter: image.lm2:68218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68218) · [encode.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-260) · [LMX adapter: image.lm2:68218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68218)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_112432d11545be18).

  <a id="reading-method-capi_112432d11545be18"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.cp_default_save_atlas`](../../docs/core_catalog/bindings/image.lm2#L2290)

  A decent "default" function, ready to use out-of-the-box. Saves out an easy to parse text formatted info file along with an atlas image. `names` param can be optionally NULL.

  **Call shape [`cp_default_save_atlas`](../../docs/core_catalog/bindings/image.lm2#L2290):**

  ```lm2
  image.cute_png\cp_default_save_atlas(input_out_path_image input_out_path_atlas_txt input_atlas input_imgs input_img_count input_names)
  ```

  **Implementation in header:** [cute_png.h:1909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1909) · [LMX adapter: image.lm2:2274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2274)

  Source: [cute_png.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-163) · [LMX adapter: image.lm2:2274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2274) · [cute_png.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-165) · [LMX adapter: image.lm2:2274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2274)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#method-capi_9686327f68b1fc15).

  <a id="reading-method-capi_9686327f68b1fc15"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.cp_save_png`](../../docs/core_catalog/bindings/image.lm2#L2302)

  **Call shape [`cp_save_png`](../../docs/core_catalog/bindings/image.lm2#L2302):**

  ```lm2
  image.cute_png\cp_save_png(input_file_name input_img)
  ```

  **Implementation in header:** [cute_png.h:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1058) · [LMX adapter: image.lm2:2295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2295)

  Source: [cute_png.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-143) · [LMX adapter: image.lm2:2295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2295)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#method-capi_37079dffbc2f0d45).

  <a id="reading-method-capi_37079dffbc2f0d45"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.cp_save_png_to_memory`](../../docs/core_catalog/bindings/image.lm2#L2390)

  Saves a png file to memory. Call CUTE_PNG_FREE on .data when done.

  **Call shape [`cp_save_png_to_memory`](../../docs/core_catalog/bindings/image.lm2#L2390):**

  ```lm2
  image.cute_png\cp_save_png_to_memory(input_img)
  ```

  **Implementation in header:** [cute_png.h:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1020) · [LMX adapter: image.lm2:2384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2384)

  Source: [cute_png.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-153) · [LMX adapter: image.lm2:2384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2384) · [cute_png.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-155) · [LMX adapter: image.lm2:2384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2384)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#method-capi_6e4e61fa1afc35de).

  <a id="reading-method-capi_6e4e61fa1afc35de"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_save_file`](../../docs/core_catalog/bindings/image.lm2#L68962)

  Save a file from buffer to disk. Warning, if it exists, this function overwrites the file without warning!

  **Result:** error code (0 means ok)

  NOTE: Wide-character filenames are not supported, you can use an external method
  to handle such files and encode in-memory

  **Upstream usage excerpt:**

  ```c
  void encodeTwoSteps(const char* filename, const unsigned char* image, unsigned width, unsigned height) {
    unsigned char* png;
    size_t pngsize;

    unsigned error = lodepng_encode32(&png, &pngsize, image, width, height);
    if(!error) lodepng_save_file(png, pngsize, filename);

    /*if there's an error, display it*/
    if(error) printf("error %u: %s\n", error, lodepng_error_text(error));

    free(png);
  }

  ```

  Pass input and output filenames as command arguments. Example license — zlib.

  **Call shape [`lodepng_save_file`](../../docs/core_catalog/bindings/image.lm2#L68962):**

  ```lm2
  image.lodepng\lodepng_save_file(input_buffer input_buffersize input_filename)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-387)

  Source: [lodepng.h:1181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1181) · [LMX adapter: image.lm2:68950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68950) · [lodepng.h:1192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1192) · [LMX adapter: image.lm2:68950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68950)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_cb9fea4228524dbd).

  <a id="reading-method-capi_cb9fea4228524dbd"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.qoi_write`](../../docs/core_catalog/bindings/image.lm2#L70590)

  Encode raw RGB or RGBA pixels into a QOI image and write it to the file system. The qoi_desc struct must be filled with the image width, height, number of channels (3 = RGB, 4 = RGBA) and the colorspace.

  **Upstream usage excerpt:**

  ```c
  int encoded = 0;
  if (STR_ENDS_WITH(argv[2], ".png")) {
          encoded = stbi_write_png(argv[2], w, h, channels, pixels, 0);
  }
  else if (STR_ENDS_WITH(argv[2], ".qoi")) {
          encoded = qoi_write(argv[2], pixels, &(qoi_desc){
                  .width = w,
                  .height = h,
                  .channels = channels,
                  .colorspace = QOI_SRGB
          });
  }

  ```

  Supply a PNG or QOI input and an output filename ending in .png or .qoi. Example license — MIT.

  **Call shape [`qoi_write`](../../docs/core_catalog/bindings/image.lm2#L70590):**

  ```lm2
  image.qoi\qoi_write(input_filename input_data input_desc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The function returns 0 on failure (invalid parameters, or fopen or malloc
  failed) or the number of bytes written on success.

  </details>

  **Implementation in header:** [qoi.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-595) · [LMX adapter: image.lm2:70579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70579)

  Source: [qoi.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-245) · [LMX adapter: image.lm2:70579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70579) · [qoi.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-252) · [LMX adapter: image.lm2:70579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70579)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_qoi.md#method-capi_fcd773a6b86139d2).

  <a id="reading-method-capi_fcd773a6b86139d2"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stbi_flip_vertically_on_write`](../../docs/core_catalog/bindings/image.lm2#L73969)

  **Call shape [`stbi_flip_vertically_on_write`](../../docs/core_catalog/bindings/image.lm2#L73969):**

  ```lm2
  image.stb\stbi_flip_vertically_on_write(input_flip_boolean)
  ```

  **Implementation in header:** [stb_image_write.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-296) · [LMX adapter: image.lm2:73965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73965)

  Source: [stb_image_write.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-227) · [LMX adapter: image.lm2:73965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73965) · [stb_image_write.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-227) · [LMX adapter: image.lm2:73965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73965)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_07b5de06ebbabf2a).

  <a id="reading-method-capi_07b5de06ebbabf2a"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stbi_write_bmp`](../../docs/core_catalog/bindings/image.lm2#L74140)

  **Call shape [`stbi_write_bmp`](../../docs/core_catalog/bindings/image.lm2#L74140):**

  ```lm2
  image.stb\stbi_write_bmp(input_filename input_w input_h input_comp input_data)
  ```

  **Implementation in header:** [stb_image_write.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-624) · [LMX adapter: image.lm2:74129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74129)

  Source: [stb_image_write.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-199) · [LMX adapter: image.lm2:74129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74129)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_e7dac00cd0de75cd).

  <a id="reading-method-capi_e7dac00cd0de75cd"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stbi_write_bmp_strided`](../../docs/core_catalog/bindings/image.lm2#L74185)

  **Call shape [`stbi_write_bmp_strided`](../../docs/core_catalog/bindings/image.lm2#L74185):**

  ```lm2
  image.stb\stbi_write_bmp_strided(input_filename input_w input_h input_comp input_data input_stride_in_bytes)
  ```

  **Implementation in header:** [stb_image_write.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-613) · [LMX adapter: image.lm2:74172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74172)

  Source: [stb_image_write.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-204) · [LMX adapter: image.lm2:74172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74172)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_fe87935f800455ea).

  <a id="reading-method-capi_fe87935f800455ea"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stbi_write_bmp_strided_to_func`](../../docs/core_catalog/bindings/image.lm2#L75410)

  **Call shape [`stbi_write_bmp_strided_to_func`](../../docs/core_catalog/bindings/image.lm2#L75410):**

  ```lm2
  image.stb\stbi_write_bmp_strided_to_func(input_func input_context input_w input_h input_comp input_data input_stride_in_bytes)
  ```

  **Implementation in header:** [stb_image_write.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-599) · [LMX adapter: image.lm2:75395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75395)

  Source: [stb_image_write.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-222) · [LMX adapter: image.lm2:75395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75395)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_196ddfa85b99d7ce).

  <a id="reading-method-capi_196ddfa85b99d7ce"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stbi_write_bmp_to_func`](../../docs/core_catalog/bindings/image.lm2#L75360)

  **Call shape [`stbi_write_bmp_to_func`](../../docs/core_catalog/bindings/image.lm2#L75360):**

  ```lm2
  image.stb\stbi_write_bmp_to_func(input_func input_context input_w input_h input_comp input_data)
  ```

  **Implementation in header:** [stb_image_write.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-607) · [LMX adapter: image.lm2:75347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75347)

  Source: [stb_image_write.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-217) · [LMX adapter: image.lm2:75347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75347)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_135b6d9467943518).

  <a id="reading-method-capi_135b6d9467943518"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stbi_write_hdr`](../../docs/core_catalog/bindings/image.lm2#L74106)

  **Call shape [`stbi_write_hdr`](../../docs/core_catalog/bindings/image.lm2#L74106):**

  ```lm2
  image.stb\stbi_write_hdr(input_filename input_w input_h input_comp input_data)
  ```

  **Implementation in header:** [stb_image_write.h:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-972) · [LMX adapter: image.lm2:74095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74095)

  Source: [stb_image_write.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-201) · [LMX adapter: image.lm2:74095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74095)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_3abea94ea4efe8b4).

  <a id="reading-method-capi_3abea94ea4efe8b4"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stbi_write_hdr_strided`](../../docs/core_catalog/bindings/image.lm2#L74124)

  **Call shape [`stbi_write_hdr_strided`](../../docs/core_catalog/bindings/image.lm2#L74124):**

  ```lm2
  image.stb\stbi_write_hdr_strided(input_filename input_w input_h input_comp input_data input_stride_in_bytes)
  ```

  **Implementation in header:** [stb_image_write.h:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-961) · [LMX adapter: image.lm2:74111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74111)

  Source: [stb_image_write.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-206) · [LMX adapter: image.lm2:74111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74111)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_2150fc436d2c35e5).

  <a id="reading-method-capi_2150fc436d2c35e5"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stbi_write_hdr_strided_to_func`](../../docs/core_catalog/bindings/image.lm2#L75342)

  **Call shape [`stbi_write_hdr_strided_to_func`](../../docs/core_catalog/bindings/image.lm2#L75342):**

  ```lm2
  image.stb\stbi_write_hdr_strided_to_func(input_func input_context input_w input_h input_comp input_data input_stride_in_bytes)
  ```

  **Implementation in header:** [stb_image_write.h:946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-946) · [LMX adapter: image.lm2:75327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75327)

  Source: [stb_image_write.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-224) · [LMX adapter: image.lm2:75327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75327)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_168e7d846adbfff3).

  <a id="reading-method-capi_168e7d846adbfff3"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stbi_write_hdr_to_func`](../../docs/core_catalog/bindings/image.lm2#L75322)

  **Call shape [`stbi_write_hdr_to_func`](../../docs/core_catalog/bindings/image.lm2#L75322):**

  ```lm2
  image.stb\stbi_write_hdr_to_func(input_func input_context input_w input_h input_comp input_data)
  ```

  **Implementation in header:** [stb_image_write.h:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-954) · [LMX adapter: image.lm2:75309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75309)

  Source: [stb_image_write.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-219) · [LMX adapter: image.lm2:75309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75309)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_10df3bd1855df4b9).

  <a id="reading-method-capi_10df3bd1855df4b9"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stbi_write_jpg`](../../docs/core_catalog/bindings/image.lm2#L74167)

  **Call shape [`stbi_write_jpg`](../../docs/core_catalog/bindings/image.lm2#L74167):**

  ```lm2
  image.stb\stbi_write_jpg(input_filename input_x input_y input_comp input_data input_quality)
  ```

  **Implementation in header:** [stb_image_write.h:1825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-1825) · [LMX adapter: image.lm2:74154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74154)

  Source: [stb_image_write.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-202) · [LMX adapter: image.lm2:74154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74154) · [stb_image_write.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-202) · [LMX adapter: image.lm2:74154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74154)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_4ce20466e35d80b5).

  <a id="reading-method-capi_4ce20466e35d80b5"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stbi_write_jpg_strided`](../../docs/core_catalog/bindings/image.lm2#L74225)

  **Call shape [`stbi_write_jpg_strided`](../../docs/core_catalog/bindings/image.lm2#L74225):**

  ```lm2
  image.stb\stbi_write_jpg_strided(input_filename input_x input_y input_comp input_data input_stride_in_bytes input_quality)
  ```

  **Implementation in header:** [stb_image_write.h:1814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-1814) · [LMX adapter: image.lm2:74210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74210)

  Source: [stb_image_write.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-207) · [LMX adapter: image.lm2:74210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74210) · [stb_image_write.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-207) · [LMX adapter: image.lm2:74210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74210)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_51941b5f51f8bb98).

  <a id="reading-method-capi_51941b5f51f8bb98"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stbi_write_jpg_strided_to_func`](../../docs/core_catalog/bindings/image.lm2#L75454)

  **Call shape [`stbi_write_jpg_strided_to_func`](../../docs/core_catalog/bindings/image.lm2#L75454):**

  ```lm2
  image.stb\stbi_write_jpg_strided_to_func(input_func input_context input_x input_y input_comp input_data input_stride_in_bytes input_quality)
  ```

  **Implementation in header:** [stb_image_write.h:1800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-1800) · [LMX adapter: image.lm2:75437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75437)

  Source: [stb_image_write.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-225) · [LMX adapter: image.lm2:75437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75437) · [stb_image_write.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-225) · [LMX adapter: image.lm2:75437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75437)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_a74df54f1ea5e88f).

  <a id="reading-method-capi_a74df54f1ea5e88f"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stbi_write_jpg_to_func`](../../docs/core_catalog/bindings/image.lm2#L75390)

  **Call shape [`stbi_write_jpg_to_func`](../../docs/core_catalog/bindings/image.lm2#L75390):**

  ```lm2
  image.stb\stbi_write_jpg_to_func(input_func input_context input_x input_y input_comp input_data input_quality)
  ```

  **Implementation in header:** [stb_image_write.h:1808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-1808) · [LMX adapter: image.lm2:75375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75375)

  Source: [stb_image_write.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-220) · [LMX adapter: image.lm2:75375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75375) · [stb_image_write.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-220) · [LMX adapter: image.lm2:75375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75375)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_0882fbcc24af6f94).

  <a id="reading-method-capi_0882fbcc24af6f94"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stbi_write_png`](../../docs/core_catalog/bindings/image.lm2#L74195)

  **Call shape [`stbi_write_png`](../../docs/core_catalog/bindings/image.lm2#L74195):**

  ```lm2
  image.stb\stbi_write_png(input_filename input_w input_h input_comp input_data input_stride_in_bytes)
  ```

  **Implementation in header:** [stb_image_write.h:1403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-1403) · [LMX adapter: image.lm2:74172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74172)

  Source: [stb_image_write.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-198) · [LMX adapter: image.lm2:74172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74172)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_76cc157f49b4c6ed).

  <a id="reading-method-capi_76cc157f49b4c6ed"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stbi_write_png_to_func`](../../docs/core_catalog/bindings/image.lm2#L75421)

  **Call shape [`stbi_write_png_to_func`](../../docs/core_catalog/bindings/image.lm2#L75421):**

  ```lm2
  image.stb\stbi_write_png_to_func(input_func input_context input_w input_h input_comp input_data input_stride_in_bytes)
  ```

  **Implementation in header:** [stb_image_write.h:1419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-1419) · [LMX adapter: image.lm2:75395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75395)

  Source: [stb_image_write.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-216) · [LMX adapter: image.lm2:75395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75395)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_cd058da881dd03c8).

  <a id="reading-method-capi_cd058da881dd03c8"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stbi_write_tga`](../../docs/core_catalog/bindings/image.lm2#L74149)

  **Call shape [`stbi_write_tga`](../../docs/core_catalog/bindings/image.lm2#L74149):**

  ```lm2
  image.stb\stbi_write_tga(input_filename input_w input_h input_comp input_data)
  ```

  **Implementation in header:** [stb_image_write.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-737) · [LMX adapter: image.lm2:74129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74129)

  Source: [stb_image_write.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-200) · [LMX adapter: image.lm2:74129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74129)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_0148f501eb511ee9).

  <a id="reading-method-capi_0148f501eb511ee9"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stbi_write_tga_strided`](../../docs/core_catalog/bindings/image.lm2#L74205)

  **Call shape [`stbi_write_tga_strided`](../../docs/core_catalog/bindings/image.lm2#L74205):**

  ```lm2
  image.stb\stbi_write_tga_strided(input_filename input_w input_h input_comp input_data input_stride_in_bytes)
  ```

  **Implementation in header:** [stb_image_write.h:726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-726) · [LMX adapter: image.lm2:74172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74172)

  Source: [stb_image_write.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-205) · [LMX adapter: image.lm2:74172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74172)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_2f0fb5a827958057).

  <a id="reading-method-capi_2f0fb5a827958057"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stbi_write_tga_strided_to_func`](../../docs/core_catalog/bindings/image.lm2#L75432)

  **Call shape [`stbi_write_tga_strided_to_func`](../../docs/core_catalog/bindings/image.lm2#L75432):**

  ```lm2
  image.stb\stbi_write_tga_strided_to_func(input_func input_context input_w input_h input_comp input_data input_stride_in_bytes)
  ```

  **Implementation in header:** [stb_image_write.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-712) · [LMX adapter: image.lm2:75395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75395)

  Source: [stb_image_write.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-223) · [LMX adapter: image.lm2:75395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75395)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_4ab832acd61d92df).

  <a id="reading-method-capi_4ab832acd61d92df"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stbi_write_tga_to_func`](../../docs/core_catalog/bindings/image.lm2#L75370)

  **Call shape [`stbi_write_tga_to_func`](../../docs/core_catalog/bindings/image.lm2#L75370):**

  ```lm2
  image.stb\stbi_write_tga_to_func(input_func input_context input_w input_h input_comp input_data)
  ```

  **Implementation in header:** [stb_image_write.h:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-720) · [LMX adapter: image.lm2:75347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75347)

  Source: [stb_image_write.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-218) · [LMX adapter: image.lm2:75347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75347)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_d19eab730276fe09).

  <a id="reading-method-capi_d19eab730276fe09"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

<a id="family-encoding-picture"></a>
### Pixel preparation and distortion measurement

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `metric_type`, `type`, `distortion`, `result` | Metric: 0 is PSNR, 1 SSIM, 2 LSIM. PictureDistortion writes five dB scores: B, G, R, A and overall. PlaneDistortion writes raw distortion and the derived result score. |
| `x_step` | Byte distance between consecutive compared samples within a row. |
| `picture` | WebP picture to convert, inspect for transparency or release pixel storage. |
| `background_rgb`, `colorspace`, `arg2`, `dithering` | RGB background for alpha blending, YUVA format and dithering strength. WebPPictureARGBToYUVA names its format arg2. |
| `src`, `ref`, `src_stride`, `ref_stride`, `width`, `height` | Test/reference pixels, byte row strides, dimensions and spacing between compared samples. |

- [`image.WebPBlendAlpha`](../../docs/core_catalog/bindings/image.lm2#L67359)

  Remove the transparency information (if present) by blending the color with the background color 'background_rgb' (specified as 24bit RGB triplet). After this call, all alpha values are reset to 0xff.

  **Call shape [`WebPBlendAlpha`](../../docs/core_catalog/bindings/image.lm2#L67359):**

  ```lm2
  image.libwebp\WebPBlendAlpha(input_picture input_background_rgb)
  ```

  <a id="worked-capi_9f8553d3d6c17151"></a>
  **LMX example · `WebPBlendAlpha`**

  Count calls to `WebPBlendAlpha` while processing the next item.

  ```lm2
  if: hasItem
      image.libwebp\WebPBlendAlpha(picture background_rgb)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **C implementation:** [picture_tools_enc.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_tools_enc.c&lang=en#line-198)

  Source: [encode.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-533) · [LMX adapter: image.lm2:67350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67350) · [encode.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-536) · [LMX adapter: image.lm2:67350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67350)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_9f8553d3d6c17151).

  <a id="reading-method-capi_9f8553d3d6c17151"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPCleanupTransparentArea`](../../docs/core_catalog/bindings/image.lm2#L68297)

  Helper function: given a width x height plane of RGBA or YUV(A) samples clean-up or smoothen the YUV or RGB samples under fully transparent area, to help compressibility (no guarantee, though).

  **Call shape [`WebPCleanupTransparentArea`](../../docs/core_catalog/bindings/image.lm2#L68297):**

  ```lm2
  image.libwebp\WebPCleanupTransparentArea(input_picture)
  ```

  **C implementation:** [picture_tools_enc.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_tools_enc.c&lang=en#line-104)

  Source: [encode.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-523) · [LMX adapter: image.lm2:68291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68291) · [encode.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-526) · [LMX adapter: image.lm2:68291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68291)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_0660ce97ef65a01f).

  <a id="reading-method-capi_0660ce97ef65a01f"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPPictureARGBToYUVA`](../../docs/core_catalog/bindings/image.lm2#L67196)

  Converts picture->argb data to the YUV420A format. The 'colorspace' parameter is deprecated and should be equal to WEBP_YUV420. Upon return, picture->use_argb is set to false. The presence of real non-opaque transparent values is detected, and 'colorspace' will be adjusted accordingly. Note that this method is lossy. Returns false in case of error.

  **Call shape [`WebPPictureARGBToYUVA`](../../docs/core_catalog/bindings/image.lm2#L67196):**

  ```lm2
  image.libwebp\WebPPictureARGBToYUVA(input_picture input_arg2)
  ```

  **C implementation:** [picture_csp_enc.c:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-657)

  Source: [encode.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-490) · [LMX adapter: image.lm2:67185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67185) · [encode.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-496) · [LMX adapter: image.lm2:67185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67185)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_3855bbfb12460cb1).

  <a id="reading-method-capi_3855bbfb12460cb1"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPPictureARGBToYUVADithered`](../../docs/core_catalog/bindings/image.lm2#L67212)

  Same as WebPPictureARGBToYUVA(), but the conversion is done using pseudo-random dithering with a strength 'dithering' between 0.0 (no dithering) and 1.0 (maximum dithering). This is useful for photographic picture.

  **Call shape [`WebPPictureARGBToYUVADithered`](../../docs/core_catalog/bindings/image.lm2#L67212):**

  ```lm2
  image.libwebp\WebPPictureARGBToYUVADithered(input_picture input_colorspace input_dithering)
  ```

  **C implementation:** [picture_csp_enc.c:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-652)

  Source: [encode.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-499) · [LMX adapter: image.lm2:67201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67201) · [encode.h:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-503) · [LMX adapter: image.lm2:67201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67201)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_efc7ce8b34c5de44).

  <a id="reading-method-capi_efc7ce8b34c5de44"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPPictureDistortion`](../../docs/core_catalog/bindings/image.lm2#L67874)

  Compute PSNR, SSIM or LSIM distortion metric between two pictures. Results are in dB, stored in result[] in the B/G/R/A/All order. The distortion is always performed using ARGB samples. Hence if the input is YUV(A), the picture will be internally converted to ARGB (just for the measurement).

  **Call shape [`WebPPictureDistortion`](../../docs/core_catalog/bindings/image.lm2#L67874):**

  ```lm2
  image.libwebp\WebPPictureDistortion(input_src input_ref input_metric_type input_result)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Compute PSNR, SSIM or LSIM distortion metric between two pictures. Results are in dB, stored in result[] in the B/G/R/A/All order. The distortion is always performed using ARGB samples. Hence if the input is YUV(A), the picture will be internally converted to ARGB (just for the measurement).

  Warning: this function is rather CPU-intensive.

  </details>

  **C implementation — source variants:** [picture_psnr_enc.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_psnr_enc.c&lang=en#line-180) · [picture_psnr_enc.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_psnr_enc.c&lang=en#line-248)

  Source: [encode.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-419) · [LMX adapter: image.lm2:67860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67860) · [encode.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-424) · [LMX adapter: image.lm2:67860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67860)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_2e616f07a958eee0).

  <a id="reading-method-capi_2e616f07a958eee0"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPPictureFree`](../../docs/core_catalog/bindings/image.lm2#L68305)

  Release the memory allocated by WebPPictureAlloc() or WebPPictureImport*(). Note that this function does _not_ free the memory used by the 'picture' object itself. Besides memory (which is reclaimed) all other fields of 'picture' are preserved.

  **Call shape [`WebPPictureFree`](../../docs/core_catalog/bindings/image.lm2#L68305):**

  ```lm2
  image.libwebp\WebPPictureFree(input_picture)
  ```

  **C implementation:** [picture_enc.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-180)

  Source: [encode.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-392) · [LMX adapter: image.lm2:68291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68291) · [encode.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-397) · [LMX adapter: image.lm2:68291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68291)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_d68dbbff80857238).

  <a id="reading-method-capi_d68dbbff80857238"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPPictureHasTransparency`](../../docs/core_catalog/bindings/image.lm2#L68375)

  Scan the picture 'picture' for the presence of non fully opaque alpha values. Returns true in such case. Otherwise returns false (indicating that the alpha plane can be ignored altogether e.g.).

  **Call shape [`WebPPictureHasTransparency`](../../docs/core_catalog/bindings/image.lm2#L68375):**

  ```lm2
  image.libwebp\WebPPictureHasTransparency(input_picture)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Checking for the presence of non-opaque alpha.

  </details>

  **C implementation:** [picture_csp_enc.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-72)

  Source: [picture_csp_enc.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-71) · [encode.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-528) · [LMX adapter: image.lm2:68368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68368)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_82525eb4e2140649).

  <a id="reading-method-capi_82525eb4e2140649"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPPictureIsView`](../../docs/core_catalog/bindings/image.lm2#L68381)

  Returns true if the 'picture' is actually a view and therefore does not own the memory for pixels.

  **Call shape [`WebPPictureIsView`](../../docs/core_catalog/bindings/image.lm2#L68381):**

  ```lm2
  image.libwebp\WebPPictureIsView(input_picture)
  ```

  **C implementation:** [picture_rescale_enc.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=en#line-90)

  Source: [encode.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-455) · [LMX adapter: image.lm2:68368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68368) · [encode.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-457) · [LMX adapter: image.lm2:68368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68368)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_b0d4e07f72c1625e).

  <a id="reading-method-capi_b0d4e07f72c1625e"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPPictureSharpARGBToYUVA`](../../docs/core_catalog/bindings/image.lm2#L68272)

  Performs 'sharp' RGBA->YUVA420 downsampling and colorspace conversion Downsampling is handled with extra care in case of color clipping. This method is roughly 2x slower than WebPPictureARGBToYUVA() but produces better and sharper YUV representation. Returns false in case of error.

  **Call shape [`WebPPictureSharpARGBToYUVA`](../../docs/core_catalog/bindings/image.lm2#L68272):**

  ```lm2
  image.libwebp\WebPPictureSharpARGBToYUVA(input_picture)
  ```

  **C implementation:** [picture_csp_enc.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-661)

  Source: [encode.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-506) · [LMX adapter: image.lm2:68258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68258) · [encode.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-511) · [LMX adapter: image.lm2:68258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68258)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_fadabf15267dc761).

  <a id="reading-method-capi_fadabf15267dc761"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPPictureSmartARGBToYUVA`](../../docs/core_catalog/bindings/image.lm2#L68278)

  kept for backward compatibility:

  **Call shape [`WebPPictureSmartARGBToYUVA`](../../docs/core_catalog/bindings/image.lm2#L68278):**

  ```lm2
  image.libwebp\WebPPictureSmartARGBToYUVA(input_picture)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  for backward compatibility

  </details>

  **C implementation:** [picture_csp_enc.c:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-665)

  Source: [picture_csp_enc.c:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-664) · [encode.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-512) · [LMX adapter: image.lm2:68258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68258)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_6dde8040c7426fc4).

  <a id="reading-method-capi_6dde8040c7426fc4"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPPictureYUVAToARGB`](../../docs/core_catalog/bindings/image.lm2#L68287)

  Converts picture->yuv to picture->argb and sets picture->use_argb to true. The input format must be YUV_420 or YUV_420A. The conversion from YUV420 to ARGB incurs a small loss too. Note that the use of this colorspace is discouraged if one has access to the raw ARGB samples, since using YUV420 is comparatively lossy. Returns false in case of error.

  **Call shape [`WebPPictureYUVAToARGB`](../../docs/core_catalog/bindings/image.lm2#L68287):**

  ```lm2
  image.libwebp\WebPPictureYUVAToARGB(input_picture)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ------------------------------------------------------------------------------
  call for YUVA -> ARGB conversion

  </details>

  **C implementation:** [picture_csp_enc.c:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-672)

  Source: [picture_csp_enc.c:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-669) · [encode.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-515) · [LMX adapter: image.lm2:68258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68258)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_d49fe368a3e3a503).

  <a id="reading-method-capi_d49fe368a3e3a503"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPPlaneDistortion`](../../docs/core_catalog/bindings/image.lm2#L66403)

  Compute the single distortion for packed planes of samples. 'src' will be compared to 'ref', and the raw distortion stored into '*distortion'. The refined metric (log(MSE), log(1 - ssim),...' will be stored in '*result'. 'x_step' is the horizontal stride (in bytes) between samples. 'src/ref_stride' is the byte distance between rows. Returns false in case of error (bad parameter, memory allocation error, ...).

  **Call shape [`WebPPlaneDistortion`](../../docs/core_catalog/bindings/image.lm2#L66403):**

  ```lm2
  image.libwebp\WebPPlaneDistortion(input_src input_src_stride input_ref input_ref_stride input_width input_height input_x_step input_type input_distortion input_result)
  ```

  **C implementation — source variants:** [picture_psnr_enc.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_psnr_enc.c&lang=en#line-133) · [picture_psnr_enc.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_psnr_enc.c&lang=en#line-230)

  Source: [encode.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-406) · [LMX adapter: image.lm2:66378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66378) · [encode.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-413) · [LMX adapter: image.lm2:66378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66378)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_efc409fc96fe2be2).

  <a id="reading-method-capi_efc409fc96fe2be2"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

<a id="family-encoding-deflate"></a>
### Compression and Huffman codes

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `in`, `insize`, `settings` | Input bytes, length and DEFLATE settings. |
| `out`, `outsize` | Addresses of the output-buffer pointer and its size. |
| `frequencies`, `numcodes`, `lengths`, `maxbitlen` | Symbol frequencies, code count, output code lengths and maximum permitted bit length. |

- [`image.lodepng_deflate`](../../docs/core_catalog/bindings/image.lm2#L69169)

  Compress a buffer with deflate. See RFC 1951. Out buffer must be freed after use.

  **Call shape [`lodepng_deflate`](../../docs/core_catalog/bindings/image.lm2#L69169):**

  ```lm2
  image.lodepng\lodepng_deflate(input_out input_outsize input_in input_insize input_settings)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2101)

  Source: [lodepng.h:1159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1159) · [LMX adapter: image.lm2:69155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69155) · [lodepng.h:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1160) · [LMX adapter: image.lm2:69155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69155)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_b7e11434f67873aa).

  <a id="reading-method-capi_b7e11434f67873aa"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_huffman_code_lengths`](../../docs/core_catalog/bindings/image.lm2#L69483)

  Find length-limited Huffman code for given frequencies. This function is in the public interface only for tests, it's used internally by lodepng_deflate.

  **Call shape [`lodepng_huffman_code_lengths`](../../docs/core_catalog/bindings/image.lm2#L69483):**

  ```lm2
  image.lodepng\lodepng_huffman_code_lengths(input_lengths input_frequencies input_numcodes input_maxbitlen)
  ```

  <a id="worked-capi_2b3eeeea8f4cc6d0"></a>
  **LMX example · `lodepng_huffman_code_lengths`**

  Find Huffman codes of at most three bits for four symbols with known frequencies. Reserve four entries in `lengths`.

  ```lm2
  symbols :size_t 4
  uint:
      bitLimit := 3
      status := image.lodepng\lodepng_huffman_code_lengths(lengths frequencies symbols bitLimit)
  ready :int (status = 0)
  ```

  When `ready` is 1, each entry of `lengths` gives the code length for the corresponding symbol. Use these lengths to build the code.

  **C implementation in original .cpp:** [lodepng.cpp:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-934)

  Source: [lodepng.h:1152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1152) · [LMX adapter: image.lm2:69470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69470) · [lodepng.h:1156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1156) · [LMX adapter: image.lm2:69470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69470)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_2b3eeeea8f4cc6d0).

  <a id="reading-method-capi_2b3eeeea8f4cc6d0"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

<a id="family-encoding-paths"></a>
### Filename preparation

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `input` | Input wchar_t string. |
| `buffer`, `bufferlen` | UTF-8 output buffer and byte capacity. |

- [`image.stbiw_convert_wchar_to_utf8`](../../docs/core_catalog/bindings/image.lm2#L74890)

  **Call shape [`stbiw_convert_wchar_to_utf8`](../../docs/core_catalog/bindings/image.lm2#L74890):**

  ```lm2
  image.stb\stbiw_convert_wchar_to_utf8(input_buffer input_bufferlen input_input)
  ```

  <a id="worked-capi_75c40c0af4d9dd45"></a>
  **LMX example · `stbiw_convert_wchar_to_utf8`**

  Compare the result of `stbiw_convert_wchar_to_utf8` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := image.stb\stbiw_convert_wchar_to_utf8(buffer bufferlen input)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **Implementation in header:** [stb_image_write.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-338) · [LMX adapter: image.lm2:74874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74874)

  Source: [stb_image_write.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-210) · [LMX adapter: image.lm2:74874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74874) · [stb_image_write.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-210) · [LMX adapter: image.lm2:74874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74874)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_75c40c0af4d9dd45).

  <a id="reading-method-capi_75c40c0af4d9dd45"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

[All operator groups](../operators.en.md) · [Images](image.en.md)
