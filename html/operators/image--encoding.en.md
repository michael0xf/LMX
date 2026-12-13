# Encoding and writing

Encoding and writing — the cute_png, libspng, libwebp, LodePNG, QOI, SDL 3 and stb libraries.

[All operator groups](../operators.en.md) · [Images](image.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_stb.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L75765) | Image loading and processing, fonts, geometry and utility containers. |
| cute_png | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2304) | PNG processing and DEFLATE decompression. |
| libspng | [Help](../../docs/core_catalog/bindings/graphics_libspng.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_libspng.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L66377) | Decode and encode PNG data with explicit contexts and checked output sizes. |
| LodePNG | [Help](../../docs/core_catalog/bindings/graphics_lodepng.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_lodepng.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L70523) | LodePNG handles PNG compression, decompression and explicit input/output color modes. |
| QOI | [Help](../../docs/core_catalog/bindings/graphics_qoi.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_qoi.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L72447) | Encode and decode Quite OK Image data; successful decoding returns an owned pixel buffer. |
| libwebp | [Help](../../docs/core_catalog/bindings/media_libwebp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_libwebp.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L67461) | WebP encoding and decoding, color conversion and animation containers. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L73604) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image\WebPAnimEncoderOptionsInit`](../../docs/core_catalog/bindings/image.lm2#L69886)

  Should always be called, to initialize a fresh WebPAnimEncoderOptions structure before modification. Returns false in case of version mismatch. WebPAnimEncoderOptionsInit() must have succeeded before using the 'enc_options' object.

  **Call shape [`WebPAnimEncoderOptionsInit`](../../docs/core_catalog/bindings/image.lm2#L69886):**

  ```lm2
  image\libwebp\WebPAnimEncoderOptionsInit(input_enc_options)
  ```

  **Implementation in header:** [mux.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-462) · [LMX adapter: image.lm2:69877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69877)

  Source: [mux.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-458) · [LMX adapter: image.lm2:69877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69877) · [mux.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-462) · [LMX adapter: image.lm2:69877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69877)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_1f31a2390d092af0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPAnimEncoderOptionsInitInternal`](../../docs/core_catalog/bindings/image.lm2#L68675)

  Internal, version-checked, entry point.

  **Call shape [`WebPAnimEncoderOptionsInitInternal`](../../docs/core_catalog/bindings/image.lm2#L68675):**

  ```lm2
  image\libwebp\WebPAnimEncoderOptionsInitInternal(input_arg1 input_arg2)
  ```

  **C implementation:** [anim_encode.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-186)

  Source: [mux.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-454) · [LMX adapter: image.lm2:68666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68666) · [mux.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-455) · [LMX adapter: image.lm2:68666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68666)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_a11af4e57cb8981c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPConfigInit`](../../docs/core_catalog/bindings/image.lm2#L69926)

  Should always be called, to initialize a fresh WebPConfig structure before modification. Returns false in case of version mismatch. WebPConfigInit() must have succeeded before using the 'config' object. Note that the default values are lossless=0 and quality=75.

  **Call shape [`WebPConfigInit`](../../docs/core_catalog/bindings/image.lm2#L69926):**

  ```lm2
  image\libwebp\WebPConfigInit(input_config)
  ```

  **Implementation in header:** [encode.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-176) · [LMX adapter: image.lm2:69918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69918)

  Source: [encode.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-172) · [LMX adapter: image.lm2:69918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69918) · [encode.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-176) · [LMX adapter: image.lm2:69918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69918)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_bcedf8aa6239e448).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPConfigInitInternal`](../../docs/core_catalog/bindings/image.lm2#L68789)

  Internal, version-checked, entry point

  **Call shape [`WebPConfigInitInternal`](../../docs/core_catalog/bindings/image.lm2#L68789):**

  ```lm2
  image\libwebp\WebPConfigInitInternal(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ------------------------------------------------------------------------------
  WebPConfig
  ------------------------------------------------------------------------------

  </details>

  **C implementation:** [config_enc.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fconfig_enc.c&lang=en#line-27)

  Source: [config_enc.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fconfig_enc.c&lang=en#line-23) · [encode.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-168) · [LMX adapter: image.lm2:68777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68777)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_6ff3241037a0669c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPConfigLosslessPreset`](../../docs/core_catalog/bindings/image.lm2#L68805)

  Activate the lossless compression mode with the desired efficiency level between 0 (fastest, lowest compression) and 9 (slower, best compression). A good default level is '6', providing a fair tradeoff between compression speed and final compressed size. This function will overwrite several fields from config: 'method', 'quality' and 'lossless'. Returns false in case of parameter error.

  **Call shape [`WebPConfigLosslessPreset`](../../docs/core_catalog/bindings/image.lm2#L68805):**

  ```lm2
  image\libwebp\WebPConfigLosslessPreset(input_config input_level)
  ```

  **C implementation:** [config_enc.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fconfig_enc.c&lang=en#line-148)

  Source: [encode.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-192) · [LMX adapter: image.lm2:68794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68794) · [encode.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-198) · [LMX adapter: image.lm2:68794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68794)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_282e1e9e6eda26bd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPConfigPreset`](../../docs/core_catalog/bindings/image.lm2#L68772)

  This function will initialize the configuration according to a predefined set of parameters (referred to by 'preset') and a given quality factor. This function can be called as a replacement to WebPConfigInit(). Will return false in case of error.

  **Call shape [`WebPConfigPreset`](../../docs/core_catalog/bindings/image.lm2#L68772):**

  ```lm2
  image\libwebp\WebPConfigPreset(input_config input_preset input_quality)
  ```

  **Implementation in header:** [encode.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-185) · [LMX adapter: image.lm2:68760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68760)

  Source: [encode.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-181) · [LMX adapter: image.lm2:68760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68760) · [encode.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-185) · [LMX adapter: image.lm2:68760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68760)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_3645636bbc685ea3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMemoryWriterInit`](../../docs/core_catalog/bindings/image.lm2#L70055)

  The following must be called first before any use.

  **Call shape [`WebPMemoryWriterInit`](../../docs/core_catalog/bindings/image.lm2#L70055):**

  ```lm2
  image\libwebp\WebPMemoryWriterInit(input_writer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ------------------------------------------------------------------------------
  WebPMemoryWriter: Write-to-memory

  </details>

  **C implementation:** [picture_enc.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-191)

  Source: [picture_enc.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-188) · [encode.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-255) · [LMX adapter: image.lm2:70042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70042)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_d1f8d903f7ae051a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureAlloc`](../../docs/core_catalog/bindings/image.lm2#L70088)

  ------------------------------------------------------------------------------ WebPPicture utils

  **Call shape [`WebPPictureAlloc`](../../docs/core_catalog/bindings/image.lm2#L70088):**

  ```lm2
  image\libwebp\WebPPictureAlloc(input_picture)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Convenience allocation / deallocation based on picture->width/height:
  Allocate y/u/v buffers as per colorspace/width/height specification.
  Note! This function will free the previous buffer if needed.
  Returns false in case of memory error.

  </details>

  **C implementation:** [picture_enc.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-167)

  Source: [encode.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-383) · [LMX adapter: image.lm2:70082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70082) · [encode.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-390) · [LMX adapter: image.lm2:70082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70082)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_c6293a0054d472f3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureCopy`](../../docs/core_catalog/bindings/image.lm2#L69679)

  Copy the pixels of *src into *dst, using WebPPictureAlloc. Upon return, *dst will fully own the copied pixels (this is not a view). The 'dst' picture need not be initialized as its content is overwritten. Returns false in case of memory allocation error.

  **Call shape [`WebPPictureCopy`](../../docs/core_catalog/bindings/image.lm2#L69679):**

  ```lm2
  image\libwebp\WebPPictureCopy(input_src input_dst)
  ```

  **C implementation — source variants:** [picture_rescale_enc.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=en#line-63) · [picture_rescale_enc.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=en#line-284)

  Source: [encode.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-399) · [LMX adapter: image.lm2:69669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69669) · [encode.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-403) · [LMX adapter: image.lm2:69669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69669)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_b0af5fbd0891501e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureCrop`](../../docs/core_catalog/bindings/image.lm2#L69169)

  self-crops a picture to the rectangle defined by top/left/width/height. Returns false in case of memory allocation error, or if the rectangle is outside of the source picture. The rectangle for the view is defined by the top-left corner pixel coordinates (left, top) as well as its width and height. This rectangle must be fully be comprised inside the 'src' source picture. If the source picture uses the YUV420 colorspace, the top and left coordinates will be snapped to even values.

  **Call shape [`WebPPictureCrop`](../../docs/core_catalog/bindings/image.lm2#L69169):**

  ```lm2
  image\libwebp\WebPPictureCrop(input_picture input_left input_top input_width input_height)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ------------------------------------------------------------------------------
  Picture cropping

  </details>

  **C implementation — source variants:** [picture_rescale_enc.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=en#line-132) · [picture_rescale_enc.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=en#line-290)

  Source: [picture_rescale_enc.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=en#line-129) · [encode.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-429) · [LMX adapter: image.lm2:69155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69155)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_554798a652cb77cd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureImportBGR`](../../docs/core_catalog/bindings/image.lm2#L69051)

  Variants of the above, but taking BGR(A|X) input.

  **Call shape [`WebPPictureImportBGR`](../../docs/core_catalog/bindings/image.lm2#L69051):**

  ```lm2
  image\libwebp\WebPPictureImportBGR(input_picture input_bgr input_bgr_stride)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Public API

  </details>

  **C implementation:** [picture_csp_enc.c:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-804)

  Source: [picture_csp_enc.c:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-800) · [encode.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-482) · [LMX adapter: image.lm2:69041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69041)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_9b6600820a66fa70).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureImportBGRA`](../../docs/core_catalog/bindings/image.lm2#L69064)

  **Call shape [`WebPPictureImportBGRA`](../../docs/core_catalog/bindings/image.lm2#L69064):**

  ```lm2
  image\libwebp\WebPPictureImportBGRA(input_picture input_bgra input_bgra_stride)
  ```

  **C implementation:** [picture_csp_enc.c:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-811)

  Source: [encode.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-485) · [LMX adapter: image.lm2:69055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69055)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_3fabaaadcf2b9009).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureImportBGRX`](../../docs/core_catalog/bindings/image.lm2#L69077)

  **Call shape [`WebPPictureImportBGRX`](../../docs/core_catalog/bindings/image.lm2#L69077):**

  ```lm2
  image\libwebp\WebPPictureImportBGRX(input_picture input_bgrx input_bgrx_stride)
  ```

  **C implementation:** [picture_csp_enc.c:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-819)

  Source: [encode.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-487) · [LMX adapter: image.lm2:69068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69068)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_0b4ffb27024b6476).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureImportRGB`](../../docs/core_catalog/bindings/image.lm2#L69092)

  Colorspace conversion function to import RGB samples. Previous buffer will be free'd, if any. *rgb buffer should have a size of at least height * rgb_stride. Returns false in case of memory error.

  **Call shape [`WebPPictureImportRGB`](../../docs/core_catalog/bindings/image.lm2#L69092):**

  ```lm2
  image\libwebp\WebPPictureImportRGB(input_picture input_rgb input_rgb_stride)
  ```

  **C implementation:** [picture_csp_enc.c:828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-828)

  Source: [encode.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-467) · [LMX adapter: image.lm2:69081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69081) · [encode.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-471) · [LMX adapter: image.lm2:69081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69081)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_ef4ae24ae06a305d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureImportRGBA`](../../docs/core_catalog/bindings/image.lm2#L69106)

  Same, but for RGBA buffer.

  **Call shape [`WebPPictureImportRGBA`](../../docs/core_catalog/bindings/image.lm2#L69106):**

  ```lm2
  image\libwebp\WebPPictureImportRGBA(input_picture input_rgba input_rgba_stride)
  ```

  **C implementation:** [picture_csp_enc.c:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-835)

  Source: [encode.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-473) · [LMX adapter: image.lm2:69096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69096) · [encode.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-474) · [LMX adapter: image.lm2:69096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69096)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_46fff7a4c70ddf21).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureImportRGBX`](../../docs/core_catalog/bindings/image.lm2#L69121)

  Same, but for RGBA buffer. Imports the RGB direct from the 32-bit format input buffer ignoring the alpha channel. Avoids needing to copy the data to a temporary 24-bit RGB buffer to import the RGB only.

  **Call shape [`WebPPictureImportRGBX`](../../docs/core_catalog/bindings/image.lm2#L69121):**

  ```lm2
  image\libwebp\WebPPictureImportRGBX(input_picture input_rgbx input_rgbx_stride)
  ```

  **C implementation:** [picture_csp_enc.c:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-842)

  Source: [encode.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-476) · [LMX adapter: image.lm2:69110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69110) · [encode.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-479) · [LMX adapter: image.lm2:69110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69110)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_a920d631d26adc6b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureInit`](../../docs/core_catalog/bindings/image.lm2#L70078)

  Should always be called, to initialize the structure. Returns false in case of version mismatch. WebPPictureInit() must have succeeded before using the 'picture' object. Note that, by default, use_argb is false and colorspace is WEBP_YUV420.

  **Call shape [`WebPPictureInit`](../../docs/core_catalog/bindings/image.lm2#L70078):**

  ```lm2
  image\libwebp\WebPPictureInit(input_picture)
  ```

  **Implementation in header:** [encode.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-379) · [LMX adapter: image.lm2:70070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70070)

  Source: [encode.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-375) · [LMX adapter: image.lm2:70070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70070) · [encode.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-379) · [LMX adapter: image.lm2:70070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70070)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_363ed8a9161e8e96).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureInitInternal`](../../docs/core_catalog/bindings/image.lm2#L69134)

  Internal, version-checked, entry point

  **Call shape [`WebPPictureInitInternal`](../../docs/core_catalog/bindings/image.lm2#L69134):**

  ```lm2
  image\libwebp\WebPPictureInitInternal(input_arg1 input_arg2)
  ```

  **C implementation:** [picture_enc.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-37)

  Source: [encode.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-372) · [LMX adapter: image.lm2:69126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69126) · [encode.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-373) · [LMX adapter: image.lm2:69126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69126)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_e5338d740ac471af).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureRescale`](../../docs/core_catalog/bindings/image.lm2#L69150)

  Rescale a picture to new dimension width x height. If either 'width' or 'height' (but not both) is 0 the corresponding dimension will be calculated preserving the aspect ratio. No gamma correction is applied. Returns false in case of error (invalid parameter or insufficient memory).

  **Call shape [`WebPPictureRescale`](../../docs/core_catalog/bindings/image.lm2#L69150):**

  ```lm2
  image\libwebp\WebPPictureRescale(input_picture input_width input_height)
  ```

  **C implementation — source variants:** [picture_rescale_enc.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=en#line-209) · [picture_rescale_enc.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=en#line-300)

  Source: [encode.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-459) · [LMX adapter: image.lm2:69139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69139) · [encode.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-464) · [LMX adapter: image.lm2:69139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69139)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_26c23d0e50a69b94).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureView`](../../docs/core_catalog/bindings/image.lm2#L69664)

  Extracts a view from 'src' picture into 'dst'. The rectangle for the view is defined by the top-left corner pixel coordinates (left, top) as well as its width and height. This rectangle must be fully be comprised inside the 'src' source picture.

  **Call shape [`WebPPictureView`](../../docs/core_catalog/bindings/image.lm2#L69664):**

  ```lm2
  image\libwebp\WebPPictureView(input_src input_left input_top input_width input_height input_dst)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Extracts a view from 'src' picture into 'dst'. The rectangle for the view is defined by the top-left corner pixel coordinates (left, top) as well as its width and height. This rectangle must be fully be comprised inside the 'src' source picture.

  If the source picture uses the YUV420 colorspace, the top and left coordinates will be snapped to even values. Picture 'src' must out-live 'dst' picture. Self-extraction of view is allowed ('src' equal to 'dst') as a mean of fast-cropping (but note that doing so, the original dimension will be lost).

  Picture 'dst' need not be initialized with WebPPictureInit() if it is different from 'src', since its content will be overwritten. Returns false in case of invalid parameters.

  </details>

  **C implementation:** [picture_rescale_enc.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=en#line-98)

  Source: [encode.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-440) · [LMX adapter: image.lm2:69648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69648) · [encode.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-451) · [LMX adapter: image.lm2:69648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69648)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_21241bef99fb79c2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPValidateConfig`](../../docs/core_catalog/bindings/image.lm2#L70164)

  Returns true if 'config' is non-NULL and all configuration parameters are within their valid ranges.

  **Call shape [`WebPValidateConfig`](../../docs/core_catalog/bindings/image.lm2#L70164):**

  ```lm2
  image\libwebp\WebPValidateConfig(input_config)
  ```

  <a id="worked-capi_c415a924a107d3a6"></a>
  **LMX example · `WebPValidateConfig`**

  Collect the inputs of `WebPValidateConfig` in one method description.

  ```lm2
  ReadWebPValidateConfig:
      const: @image\libwebp\WebPConfig: config
      return: image\libwebp\WEBP_NODISCARD_int
      run:
          return: image\libwebp\WebPValidateConfig(config)
  ```

  Calling `run` yields a `WEBP_NODISCARD_int` value that another method of the same input type can receive.

  **C implementation:** [config_enc.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fconfig_enc.c&lang=en#line-100)

  Source: [encode.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-201) · [LMX adapter: image.lm2:70158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70158) · [encode.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-203) · [LMX adapter: image.lm2:70158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70158)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_c415a924a107d3a6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\lodepng_compress_settings_init`](../../docs/core_catalog/bindings/image.lm2#L71407)

  **Call shape [`lodepng_compress_settings_init`](../../docs/core_catalog/bindings/image.lm2#L71407):**

  ```lm2
  image\lodepng\lodepng_compress_settings_init(input_settings)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2319)

  Source: [lodepng.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-375) · [LMX adapter: image.lm2:71403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71403) · [lodepng.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-375) · [LMX adapter: image.lm2:71403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71403)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_58558a2265a70e46).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:375 (lodepng: lodepng_compress_settings_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-375) · [LMX adapter: image.lm2:71403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71403)

- [`image\lodepng_decompress_settings_init`](../../docs/core_catalog/bindings/image.lm2#L71425)

  **Call shape [`lodepng_decompress_settings_init`](../../docs/core_catalog/bindings/image.lm2#L71425):**

  ```lm2
  image\lodepng\lodepng_decompress_settings_init(input_settings)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2340)

  Source: [lodepng.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-342) · [LMX adapter: image.lm2:71421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71421) · [lodepng.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-342) · [LMX adapter: image.lm2:71421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71421)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_a68ef3d835bd314a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:342 (lodepng: lodepng_decompress_settings_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-342) · [LMX adapter: image.lm2:71421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71421)

- [`image\lodepng_encoder_settings_init`](../../docs/core_catalog/bindings/image.lm2#L71434)

  **Call shape [`lodepng_encoder_settings_init`](../../docs/core_catalog/bindings/image.lm2#L71434):**

  ```lm2
  image\lodepng\lodepng_encoder_settings_init(input_settings)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:6905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6905)

  Source: [lodepng.h:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-943) · [LMX adapter: image.lm2:71430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71430) · [lodepng.h:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-943) · [LMX adapter: image.lm2:71430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71430)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_088c0b6c09bb3563).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:943 (lodepng: lodepng_encoder_settings_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-943) · [LMX adapter: image.lm2:71430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71430)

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

- [`image\WebPAnimEncoderAdd`](../../docs/core_catalog/bindings/image.lm2#L68755)

  Optimize the given frame for WebP, encode it and add it to the WebPAnimEncoder object. The last call to 'WebPAnimEncoderAdd' should be with frame = NULL, which indicates that no more frames are to be added. This call is also used to determine the duration of the last frame.

  **Result:** On error, returns false and frame->error_code is set appropriately.
  Otherwise, returns true.

  **Call shape [`WebPAnimEncoderAdd`](../../docs/core_catalog/bindings/image.lm2#L68755):**

  ```lm2
  image\libwebp\WebPAnimEncoderAdd(input_enc input_frame input_timestamp_ms input_config)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Optimize the given frame for WebP, encode it and add it to the WebPAnimEncoder object. The last call to 'WebPAnimEncoderAdd' should be with frame = NULL, which indicates that no more frames are to be added. This call is also used to determine the duration of the last frame.

  Parameters: enc - (in/out) object to which the frame is to be added. frame - (in/out) frame data in ARGB or YUV(A) format. If it is in YUV(A) format, it will be converted to ARGB, which incurs a small loss. timestamp_ms - (in) timestamp of this frame in milliseconds. Duration of a frame would be calculated as "timestamp of next frame - timestamp of this frame".

  Hence, timestamps should be in non-decreasing order. config - (in) encoding options; can be passed NULL to pick reasonable defaults.

  </details>

  **C implementation:** [anim_encode.c:1340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-1340)

  Source: [mux.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-485) · [LMX adapter: image.lm2:68737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68737) · [mux.h:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-503) · [LMX adapter: image.lm2:68737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68737)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_8ac153563341d092).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPAnimEncoderAssemble`](../../docs/core_catalog/bindings/image.lm2#L68732)

  Assemble all frames added so far into a WebP bitstream. This call should be preceded by a call to 'WebPAnimEncoderAdd' with frame = NULL; if not, the duration of the last frame will be internally estimated. Parameters: enc - (in/out) object from which the frames are to be assembled. webp_data - (out) generated WebP bitstream.

  **Result:** True on success.

  **Call shape [`WebPAnimEncoderAssemble`](../../docs/core_catalog/bindings/image.lm2#L68732):**

  ```lm2
  image\libwebp\WebPAnimEncoderAssemble(input_enc input_webp_data)
  ```

  **C implementation:** [anim_encode.c:1532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-1532)

  Source: [mux.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-507) · [LMX adapter: image.lm2:68720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68720) · [mux.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-516) · [LMX adapter: image.lm2:68720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68720)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_331ec3ec049d6de6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPAnimEncoderDelete`](../../docs/core_catalog/bindings/image.lm2#L69872)

  Deletes the WebPAnimEncoder object. Parameters: enc - (in/out) object to be deleted

  **Call shape [`WebPAnimEncoderDelete`](../../docs/core_catalog/bindings/image.lm2#L69872):**

  ```lm2
  image\libwebp\WebPAnimEncoderDelete(input_enc)
  ```

  **C implementation:** [anim_encode.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-321)

  Source: [mux.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-529) · [LMX adapter: image.lm2:69867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69867) · [mux.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-532) · [LMX adapter: image.lm2:69867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69867)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_77e7f4934113d429).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPAnimEncoderDeleteChunk`](../../docs/core_catalog/bindings/image.lm2#L68693)

  Deletes the chunk with the given 'fourcc' from the enc object. Parameters: enc - (in/out) object from which the chunk is to be deleted fourcc - (in) a character array containing the fourcc of the chunk; e.g., "ICCP", "XMP ", "EXIF", etc.

  **Result:** WEBP_MUX_INVALID_ARGUMENT - if enc or fourcc is NULL.
  WEBP_MUX_NOT_FOUND - If enc does not contain a chunk with the given fourcc.
  WEBP_MUX_OK - on success.

  **Call shape [`WebPAnimEncoderDeleteChunk`](../../docs/core_catalog/bindings/image.lm2#L68693):**

  ```lm2
  image\libwebp\WebPAnimEncoderDeleteChunk(input_enc input_fourcc)
  ```

  **C implementation:** [anim_encode.c:1608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-1608)

  Source: [mux.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-573) · [LMX adapter: image.lm2:68680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68680) · [mux.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-582) · [LMX adapter: image.lm2:68680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68680)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_dc7c09c5d15e6571).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPAnimEncoderGetChunk`](../../docs/core_catalog/bindings/image.lm2#L69264)

  Gets a reference to the data of the chunk with id 'fourcc' in the enc object. The caller should NOT free the returned data. Parameters: enc - (in) object from which the chunk data is to be fetched fourcc - (in) a character array containing the fourcc of the chunk; e.g., "ICCP", "XMP ", "EXIF", etc. chunk_data - (out) returned chunk data

  **Result:** WEBP_MUX_INVALID_ARGUMENT - if enc, fourcc or chunk_data is NULL.
  WEBP_MUX_NOT_FOUND - If enc does not contain a chunk with the given id.
  WEBP_MUX_OK - on success.

  **Call shape [`WebPAnimEncoderGetChunk`](../../docs/core_catalog/bindings/image.lm2#L69264):**

  ```lm2
  image\libwebp\WebPAnimEncoderGetChunk(input_enc input_fourcc input_chunk_data)
  ```

  **C implementation:** [anim_encode.c:1602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-1602)

  Source: [mux.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-559) · [LMX adapter: image.lm2:69248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69248) · [mux.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-570) · [LMX adapter: image.lm2:69248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69248)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_47df5d34aefabc8f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPAnimEncoderGetError`](../../docs/core_catalog/bindings/image.lm2#L69863)

  Get error string corresponding to the most recent call using 'enc'. The returned string is owned by 'enc' and is valid only until the next call to WebPAnimEncoderAdd() or WebPAnimEncoderAssemble() or WebPAnimEncoderDelete(). Parameters: enc - (in/out) object from which the error string is to be fetched.

  **Result:** NULL if 'enc' is NULL. Otherwise, returns the error string if the last call
  to 'enc' had an error, or an empty string if the last call was a success.

  **Call shape [`WebPAnimEncoderGetError`](../../docs/core_catalog/bindings/image.lm2#L69863):**

  ```lm2
  image\libwebp\WebPAnimEncoderGetError(input_enc)
  ```

  <a id="worked-capi_32e7b163ed690ccb"></a>
  **LMX example · `WebPAnimEncoderGetError`**

  Save the address returned by `WebPAnimEncoderGetError` and check it before accessing the data.

  ```lm2
  const: @char: address := image\libwebp\WebPAnimEncoderGetError(enc)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [anim_encode.c:1590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-1590)

  Source: [mux.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-519) · [LMX adapter: image.lm2:69853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69853) · [mux.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-527) · [LMX adapter: image.lm2:69853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69853)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_32e7b163ed690ccb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPAnimEncoderNew`](../../docs/core_catalog/bindings/image.lm2#L68610)

  Creates and initializes a WebPAnimEncoder object. Parameters: width/height - (in) canvas width and height of the animation. enc_options - (in) encoding options; can be passed NULL to pick reasonable defaults.

  **Result:** A pointer to the newly created WebPAnimEncoder object.
  Or NULL in case of memory error.

  **Call shape [`WebPAnimEncoderNew`](../../docs/core_catalog/bindings/image.lm2#L68610):**

  ```lm2
  image\libwebp\WebPAnimEncoderNew(input_width input_height input_enc_options)
  ```

  **Implementation in header:** [mux.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-479) · [LMX adapter: image.lm2:68598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68598)

  Source: [mux.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-471) · [LMX adapter: image.lm2:68598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68598) · [mux.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-479) · [LMX adapter: image.lm2:68598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68598)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_eddeea7843a4610a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPAnimEncoderNewInternal`](../../docs/core_catalog/bindings/image.lm2#L68627)

  Internal, version-checked, entry point.

  **Call shape [`WebPAnimEncoderNewInternal`](../../docs/core_catalog/bindings/image.lm2#L68627):**

  ```lm2
  image\libwebp\WebPAnimEncoderNewInternal(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [anim_encode.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-240)

  Source: [mux.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-467) · [LMX adapter: image.lm2:68615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68615) · [mux.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-468) · [LMX adapter: image.lm2:68615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68615)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_d730e3cbc79234f2).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPAnimEncoderSetChunk`](../../docs/core_catalog/bindings/image.lm2#L68715)

  ------------------------------------------------------------------------------ Non-image chunks.

  **Result:** WEBP_MUX_INVALID_ARGUMENT - if enc, fourcc or chunk_data is NULL.
  WEBP_MUX_MEMORY_ERROR - on memory allocation error.
  WEBP_MUX_OK - on success.

  **Call shape [`WebPAnimEncoderSetChunk`](../../docs/core_catalog/bindings/image.lm2#L68715):**

  ```lm2
  image\libwebp\WebPAnimEncoderSetChunk(input_enc input_fourcc input_chunk_data input_copy_data)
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

  Source: [mux.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-534) · [LMX adapter: image.lm2:68698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68698) · [mux.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-555) · [LMX adapter: image.lm2:68698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68698)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_19887ada13b0669f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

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

- [`image\WebPEncode`](../../docs/core_catalog/bindings/image.lm2#L69277)

  ------------------------------------------------------------------------------ Main call

  **Call shape [`WebPEncode`](../../docs/core_catalog/bindings/image.lm2#L69277):**

  ```lm2
  image\libwebp\WebPEncode(input_config input_picture)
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

  Source: [encode.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-538) · [LMX adapter: image.lm2:69269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69269) · [encode.h:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-551) · [LMX adapter: image.lm2:69269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69269)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_3a66edfca53c289c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPEncodeBGR`](../../docs/core_catalog/bindings/image.lm2#L68080)

  **Call shape [`WebPEncodeBGR`](../../docs/core_catalog/bindings/image.lm2#L68080):**

  ```lm2
  image\libwebp\WebPEncodeBGR(input_bgr input_width input_height input_stride input_quality_factor input_output)
  ```

  **Macro-generated implementation:** [picture_enc.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-284) · [macro body: picture_enc.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-275)

  Source: [encode.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-54) · [LMX adapter: image.lm2:68067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68067)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_11353bcd24426031).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPEncodeBGRA`](../../docs/core_catalog/bindings/image.lm2#L68097)

  **Call shape [`WebPEncodeBGRA`](../../docs/core_catalog/bindings/image.lm2#L68097):**

  ```lm2
  image\libwebp\WebPEncodeBGRA(input_bgra input_width input_height input_stride input_quality_factor input_output)
  ```

  **Macro-generated implementation:** [picture_enc.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-285) · [macro body: picture_enc.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-275)

  Source: [encode.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-60) · [LMX adapter: image.lm2:68084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68084)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_21425cae84b9447b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPEncodeLosslessBGR`](../../docs/core_catalog/bindings/image.lm2#L68149)

  **Call shape [`WebPEncodeLosslessBGR`](../../docs/core_catalog/bindings/image.lm2#L68149):**

  ```lm2
  image\libwebp\WebPEncodeLosslessBGR(input_bgr input_width input_height input_stride input_output)
  ```

  **Macro-generated implementation:** [picture_enc.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-299) · [macro body: picture_enc.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-291)

  Source: [encode.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-74) · [LMX adapter: image.lm2:68138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68138)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_a034e6bffe8912dd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPEncodeLosslessBGRA`](../../docs/core_catalog/bindings/image.lm2#L68164)

  **Call shape [`WebPEncodeLosslessBGRA`](../../docs/core_catalog/bindings/image.lm2#L68164):**

  ```lm2
  image\libwebp\WebPEncodeLosslessBGRA(input_bgra input_width input_height input_stride input_output)
  ```

  **Macro-generated implementation:** [picture_enc.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-300) · [macro body: picture_enc.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-291)

  Source: [encode.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-80) · [LMX adapter: image.lm2:68153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68153)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_e5a390aaaab8bf80).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPEncodeLosslessRGB`](../../docs/core_catalog/bindings/image.lm2#L68182)

  These functions are the equivalent of the above, but compressing in a lossless manner. Files are usually larger than lossy format, but will not suffer any compression loss. Note these functions, like the lossy versions, use the library's default settings. For lossless this means 'exact' is disabled. RGB values in transparent areas will be modified to improve compression. To avoid this, use WebPEncode() and set WebPConfig::exact to 1.

  **Call shape [`WebPEncodeLosslessRGB`](../../docs/core_catalog/bindings/image.lm2#L68182):**

  ```lm2
  image\libwebp\WebPEncodeLosslessRGB(input_rgb input_width input_height input_stride input_output)
  ```

  **Macro-generated implementation:** [picture_enc.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-296) · [macro body: picture_enc.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-291)

  Source: [encode.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-64) · [LMX adapter: image.lm2:68168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68168) · [encode.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-71) · [LMX adapter: image.lm2:68168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68168)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_8f3f71e28ae90bc4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPEncodeLosslessRGBA`](../../docs/core_catalog/bindings/image.lm2#L68197)

  **Call shape [`WebPEncodeLosslessRGBA`](../../docs/core_catalog/bindings/image.lm2#L68197):**

  ```lm2
  image\libwebp\WebPEncodeLosslessRGBA(input_rgba input_width input_height input_stride input_output)
  ```

  **Macro-generated implementation:** [picture_enc.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-297) · [macro body: picture_enc.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-291)

  Source: [encode.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-77) · [LMX adapter: image.lm2:68186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68186)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_9c0f880d78e94f4e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

  <a id="scenario-more_systems_webp_lossless"></a>
  **Preserve RGBA losslessly in WebP**

  Encode two RGBA pixels with WebPEncodeLosslessRGBA. Supply an eight-byte stride: the distance between the starts of consecutive rows.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsWebpLossless:
      return: int
      run:
          []uchar: pixels := [20 40 60 255 90 120 150 128]
          @uchar: encoded := 0
          size_t: size := image\libwebp\WebPEncodeLosslessRGBA(@pixels[0] 2 1 8 @encoded)
          Standard\assert(size > 0 && encoded != 0)
          int:
              width := 0
              height := 0
          @uchar: restored := image\libwebp\WebPDecodeRGBA(encoded size @width @height)
          Standard\assert(restored != 0 && width = 2 && height = 1)
          Standard\assert(Standard\memcmp(restored @pixels[0] 8) = 0)
          image\libwebp\WebPFree(restored)
          image\libwebp\WebPFree(encoded)
          Standard\puts("WebP lossless: 2 RGBA pixels preserved")
          return: 0
  ```

  Decoding restores the 2 × 1 dimensions and all eight bytes. Release both allocated buffers with WebPFree.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_webp_lossless.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_webp_lossless.lm3&lang=en&ref=main#line-1)

- [`image\WebPEncodeRGB`](../../docs/core_catalog/bindings/image.lm2#L68116)

  ------------------------------------------------------------------------------ One-stop-shop call! No questions asked:

  **Call shape [`WebPEncodeRGB`](../../docs/core_catalog/bindings/image.lm2#L68116):**

  ```lm2
  image\libwebp\WebPEncodeRGB(input_rgb input_width input_height input_stride input_quality_factor input_output)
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

  Source: [encode.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-42) · [LMX adapter: image.lm2:68101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68101) · [encode.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-51) · [LMX adapter: image.lm2:68101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68101)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_4e3a9aecffd47348).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPEncodeRGBA`](../../docs/core_catalog/bindings/image.lm2#L68133)

  **Call shape [`WebPEncodeRGBA`](../../docs/core_catalog/bindings/image.lm2#L68133):**

  ```lm2
  image\libwebp\WebPEncodeRGBA(input_rgba input_width input_height input_stride input_quality_factor input_output)
  ```

  **Macro-generated implementation:** [picture_enc.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-282) · [macro body: picture_enc.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-275)

  Source: [encode.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-57) · [LMX adapter: image.lm2:68120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68120)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_7a9b281277c1c9f6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPGetEncoderVersion`](../../docs/core_catalog/bindings/image.lm2#L69790)

  Return the encoder's version number, packed in hexadecimal using 8bits for each of major/minor/revision. E.g: v2.5.7 is 0x020507.

  **Call shape [`WebPGetEncoderVersion`](../../docs/core_catalog/bindings/image.lm2#L69790):**

  ```lm2
  image\libwebp\WebPGetEncoderVersion()
  ```

  <a id="worked-capi_c90284965b3412c7"></a>
  **LMX example · `WebPGetEncoderVersion`**

  Compare the version number with a previously recorded `expectedVersion`.

  ```lm2
  int:
      versionCode := image\libwebp\WebPGetEncoderVersion()
      sameVersion := versionCode = expectedVersion
  ```

  If they differ, both numbers remain available for display.

  **C implementation:** [webp_enc.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fwebp_enc.c&lang=en#line-36)

  Source: [encode.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-38) · [LMX adapter: image.lm2:69764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69764) · [encode.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-40) · [LMX adapter: image.lm2:69764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69764)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_c90284965b3412c7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\lodepng_encode`](../../docs/core_catalog/bindings/image.lm2#L71140)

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

  **Call shape [`lodepng_encode`](../../docs/core_catalog/bindings/image.lm2#L71140):**

  ```lm2
  image\lodepng\lodepng_encode(input_out input_outsize input_image input_w input_h input_state)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:6510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6510)

  Source: [lodepng.h:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1014) · [LMX adapter: image.lm2:71125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71125) · [lodepng.h:1015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1015) · [LMX adapter: image.lm2:71125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71125)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_ed4873d25120d1e5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1015 (lodepng: lodepng_encode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1015) · [LMX adapter: image.lm2:71125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71125)

- [`image\lodepng_encode24`](../../docs/core_catalog/bindings/image.lm2#L71085)

  Same as lodepng_encode_memory, but always encodes from 24-bit RGB raw image.

  **Call shape [`lodepng_encode24`](../../docs/core_catalog/bindings/image.lm2#L71085):**

  ```lm2
  image\lodepng\lodepng_encode24(input_out input_outsize input_image input_w input_h)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:6881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6881)

  Source: [lodepng.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-216) · [LMX adapter: image.lm2:71072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71072) · [lodepng.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-217) · [LMX adapter: image.lm2:71072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71072)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_0c064af48e4e2820).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:217 (lodepng: lodepng_encode24)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-217) · [LMX adapter: image.lm2:71072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71072)

- [`image\lodepng_encode24_file`](../../docs/core_catalog/bindings/image.lm2#L70729)

  Same as lodepng_encode_file, but always encodes from 24-bit RGB raw image.

  **Call shape [`lodepng_encode24_file`](../../docs/core_catalog/bindings/image.lm2#L70729):**

  ```lm2
  image\lodepng\lodepng_encode24_file(input_filename input_image input_w input_h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: Wide-character filenames are not supported, you can use an external method
  to handle such files and encode in-memory.

  </details>

  **C implementation in original .cpp:** [lodepng.cpp:6900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6900)

  Source: [lodepng.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-240) · [LMX adapter: image.lm2:70718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70718) · [lodepng.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-244) · [LMX adapter: image.lm2:70718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70718)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_408cd4b16bc67690).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:244 (lodepng: lodepng_encode24_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-244) · [LMX adapter: image.lm2:70718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70718)

- [`image\lodepng_encode32`](../../docs/core_catalog/bindings/image.lm2#L71095)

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

  **Call shape [`lodepng_encode32`](../../docs/core_catalog/bindings/image.lm2#L71095):**

  ```lm2
  image\lodepng\lodepng_encode32(input_out input_outsize input_image input_w input_h)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:6877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6877)

  Source: [lodepng.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-212) · [LMX adapter: image.lm2:71072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71072) · [lodepng.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-213) · [LMX adapter: image.lm2:71072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71072)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_15df76dd4fba9072).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:213 (lodepng: lodepng_encode32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-213) · [LMX adapter: image.lm2:71072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71072)

  <a id="scenario-png-rgba-roundtrip"></a>
  **Preserve color and transparency in PNG**

  Create a 2-by-2 image with four RGBA pixels: three color channels and an alpha channel per pixel. Encode a PNG in memory and decode it again.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/image.lm2"

  PngRgbaRoundtrip:
      return: int
      run:
          []uchar: pixels := [255 0 0 255 0 255 0 255 0 0 255 128 255 255 255 255]
          @uchar:
              png := 0
              restored := 0
          size_t: size := 0
          uint:
              width := 0
              height := 0
              error := image\lodepng_encode32(@png @size @pixels[0] 2 2)
          if: error != 0
              Standard\free(png)
              return: 1
          error := image\lodepng_decode32(@restored @width @height png size)
          Standard\free(png)
          if: error != 0
              Standard\free(restored)
              return: 1
          int: ok := width = 2 && height = 2 && Standard\memcmp(restored @pixels[0] 16) = 0
          Standard\free(restored)
          if: ok = 0
              return: 1
          Standard\puts("png-rgba-roundtrip: ok")
          return: 0
  ```

  The dimensions and all 16 bytes are restored, including a partially transparent pixel. Both buffers allocated by LodePNG are freed.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fpng-rgba-roundtrip.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fpng-rgba-roundtrip.lm3&lang=en&ref=main#line-1)

- [`image\lodepng_encode32_file`](../../docs/core_catalog/bindings/image.lm2#L70738)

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

  **Call shape [`lodepng_encode32_file`](../../docs/core_catalog/bindings/image.lm2#L70738):**

  ```lm2
  image\lodepng\lodepng_encode32_file(input_filename input_image input_w input_h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: Wide-character filenames are not supported, you can use an external method
  to handle such files and encode in-memory.

  </details>

  **C implementation in original .cpp:** [lodepng.cpp:6896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6896)

  Source: [lodepng.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-233) · [LMX adapter: image.lm2:70718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70718) · [lodepng.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-237) · [LMX adapter: image.lm2:70718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70718)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_83cc33ae18519da7).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:237 (lodepng: lodepng_encode32_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-237) · [LMX adapter: image.lm2:70718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70718)

- [`image\lodepng_encode_file`](../../docs/core_catalog/bindings/image.lm2#L70759)

  Converts raw pixel data into a PNG file on disk. Same as the other encode functions, but instead takes a filename as output.

  **Call shape [`lodepng_encode_file`](../../docs/core_catalog/bindings/image.lm2#L70759):**

  ```lm2
  image\lodepng\lodepng_encode_file(input_filename input_image input_w input_h input_colortype input_bitdepth)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: This overwrites existing files without warning!

  NOTE: Wide-character filenames are not supported, you can use an external method
  to handle such files and encode in-memory.

  </details>

  **C implementation in original .cpp:** [lodepng.cpp:6886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6886)

  Source: [lodepng.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-221) · [LMX adapter: image.lm2:70743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70743) · [lodepng.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-229) · [LMX adapter: image.lm2:70743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70743)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_da57b44af1e26f1d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:229 (lodepng: lodepng_encode_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-229) · [LMX adapter: image.lm2:70743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70743)

- [`image\lodepng_encode_memory`](../../docs/core_catalog/bindings/image.lm2#L71120)

  Converts raw pixel data into a PNG image in memory. The colortype and bitdepth of the output PNG image cannot be chosen, they are automatically determined by the colortype, bitdepth and content of the input pixel data.

  **Result:** LodePNG error code (0 means no error).

  **Call shape [`lodepng_encode_memory`](../../docs/core_catalog/bindings/image.lm2#L71120):**

  ```lm2
  image\lodepng\lodepng_encode_memory(input_out input_outsize input_image input_w input_h input_colortype input_bitdepth)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Converts raw pixel data into a PNG image in memory. The colortype and bitdepth of the output PNG image cannot be chosen, they are automatically determined by the colortype, bitdepth and content of the input pixel data.

  Note: for 16-bit per channel colors, needs big endian format like PNG does. Must be freed after usage with free(*out). w * h * (bytes per pixel), bytes per pixel depends on colortype and bitdepth.

  </details>

  **C implementation in original .cpp:** [lodepng.cpp:6863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6863)

  Source: [lodepng.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-192) · [LMX adapter: image.lm2:71100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71100) · [lodepng.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-208) · [LMX adapter: image.lm2:71100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71100)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_91bd9cc5e98c4bfb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:208 (lodepng: lodepng_encode_memory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-208) · [LMX adapter: image.lm2:71100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71100)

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
          []uchar: gray := [0 85 170 255]
          @uchar:
              png := 0
              rgba := 0
          size_t: size := 0
          uint:
              width := 0
              height := 0
              error := image\lodepng_encode_memory(@png @size @gray[0] 4 1 LodepngNative\LCT_GREY() 8)
          if: error != 0
              Standard\free(png)
              return: 1
          image\lodepng\LodePNGState: state
          image\lodepng_state_init(@state)
          error := image\lodepng_inspect(@width @height @state png size)
          image\lodepng_state_cleanup(@state)
          if: error != 0 || width != 4 || height != 1
              Standard\free(png)
              return: 1
          error := image\lodepng_decode32(@rgba @width @height png size)
          Standard\free(png)
          if: error != 0
              Standard\free(rgba)
              return: 1
          int: ok := width = 4 && height = 1
          uint: i := 0
          while: i < 4
              if: rgba[4 * i] != gray[i] || rgba[4 * i + 1] != gray[i] || rgba[4 * i + 2] != gray[i] || rgba[4 * i + 3] != 255
                  ok := 0
              i += 1
          Standard\free(rgba)
          if: ok = 0
              return: 1
          Standard\puts("png-gray-to-rgba: ok")
          return: 0
  ```

  The size is 4 by 1. Each gray level is copied to red, green and blue, and the added alpha channel is 255.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fpng-gray-to-rgba.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fpng-gray-to-rgba.lm3&lang=en&ref=main#line-1)

- [`image\lodepng_zlib_compress`](../../docs/core_catalog/bindings/image.lm2#L71034)

  Compresses data with Zlib. Reallocates the out buffer and appends the data. Zlib adds a small header and trailer around the deflate data. The data is output in the format of the zlib specification. Either, *out must be NULL and *outsize must be 0, or, *out must be a valid buffer and *outsize its size in bytes. out must be freed by user after usage.

  **Call shape [`lodepng_zlib_compress`](../../docs/core_catalog/bindings/image.lm2#L71034):**

  ```lm2
  image\lodepng\lodepng_zlib_compress(input_out input_outsize input_in input_insize input_settings)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2241)

  Source: [lodepng.h:1141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1141) · [LMX adapter: image.lm2:71008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71008) · [lodepng.h:1148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1148) · [LMX adapter: image.lm2:71008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71008)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_1deed667362136f4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1148 (lodepng: lodepng_zlib_compress)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1148) · [LMX adapter: image.lm2:71008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71008)

- [`image\lodepng_zlib_decompress`](../../docs/core_catalog/bindings/image.lm2#L71067)

  Decompresses Zlib data. Reallocates the out buffer and appends the data. The data must be according to the zlib specification. Either, *out must be NULL and *outsize must be 0, or, *out must be a valid buffer and *outsize its size in bytes. out must be freed by user after usage.

  **Call shape [`lodepng_zlib_decompress`](../../docs/core_catalog/bindings/image.lm2#L71067):**

  ```lm2
  image\lodepng\lodepng_zlib_decompress(input_out input_outsize input_in input_insize input_settings)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2202)

  Source: [lodepng.h:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1129) · [LMX adapter: image.lm2:71039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71039) · [lodepng.h:1135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1135) · [LMX adapter: image.lm2:71039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71039)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_f23d619238289cc6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1135 (lodepng: lodepng_zlib_decompress)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1135) · [LMX adapter: image.lm2:71039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71039)

- [`image\qoi_encode`](../../docs/core_catalog/bindings/image.lm2#L72509)

  Encode raw RGB or RGBA pixels into a QOI image in memory.

  **Call shape [`qoi_encode`](../../docs/core_catalog/bindings/image.lm2#L72509):**

  ```lm2
  image\qoi\qoi_encode(input_data input_desc input_out_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The function either returns NULL on failure (invalid parameters or malloc
  failed) or a pointer to the encoded data on success. On success the out_len
  is set to the size in bytes of the encoded data.

  The returned qoi data should be free()d after use.

  </details>

  **Implementation in header:** [qoi.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-356) · [LMX adapter: image.lm2:72499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72499)

  Source: [qoi.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-270) · [LMX adapter: image.lm2:72499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72499) · [qoi.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-278) · [LMX adapter: image.lm2:72499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72499)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_qoi.md#method-capi_de18374fa8b80584).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QOI (image format)](https://en.wikipedia.org/wiki/QOI_%28image_format%29) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [C source: qoi.h:278 (qoi: qoi_encode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-278) · [LMX adapter: image.lm2:72499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72499)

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
          []uchar: pixels := [255 0 0 255 0 255 0 128 0 0 255 0]
          image\qoi\qoi_desc: format restored
          format\width := 3
          format\height := 1
          format\channels := 4
          format\colorspace := QoiNative\QOI_SRGB()
          int: size := 0
          @: encoded := image\qoi\qoi_encode(@pixels[0] @format @size)
          Standard\assert(encoded != 0 && size > 0)
          @: decoded := image\qoi\qoi_decode(encoded size @restored 4)
          Standard\assert(decoded != 0 && restored\width = 3 && restored\height = 1 && restored\channels = 4)
          Standard\assert(Standard\memcmp(decoded @pixels[0] 12) = 0)
          Standard\free(decoded)
          Standard\free(encoded)
          Standard\puts("QOI: 3 RGBA pixels preserved")
          return: 0
  ```

  Decoding preserves the dimensions, channel count and all 12 bytes. Release both buffers allocated by the library.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_qoi_pixels.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_qoi_pixels.lm3&lang=en&ref=main#line-1)

- [`image\spng_encode_chunks`](../../docs/core_catalog/bindings/image.lm2#L67096)

  **Call shape [`spng_encode_chunks`](../../docs/core_catalog/bindings/image.lm2#L67096):**

  ```lm2
  image\libspng\spng_encode_chunks(input_ctx)
  ```

  **C implementation:** [spng.c:4703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-4703)

  Source: [spng.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-482) · [LMX adapter: image.lm2:67086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67086)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_e8f0e78507f64cd6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:482 (libspng: spng_encode_chunks)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-482) · [LMX adapter: image.lm2:67086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67086)

- [`image\spng_encode_image`](../../docs/core_catalog/bindings/image.lm2#L66465)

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

  **Call shape [`spng_encode_image`](../../docs/core_catalog/bindings/image.lm2#L66465):**

  ```lm2
  image\libspng\spng_encode_image(input_ctx input_img input_len input_fmt input_flags)
  ```

  **C implementation:** [spng.c:4737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-4737)

  Source: [spng.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-476) · [LMX adapter: image.lm2:66452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66452) · [spng.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-477) · [LMX adapter: image.lm2:66452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66452)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_07743c075eb49b7e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:477 (libspng: spng_encode_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-477) · [LMX adapter: image.lm2:66452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66452)

- [`image\spng_encode_row`](../../docs/core_catalog/bindings/image.lm2#L66433)

  **Call shape [`spng_encode_row`](../../docs/core_catalog/bindings/image.lm2#L66433):**

  ```lm2
  image\libspng\spng_encode_row(input_ctx input_row input_len)
  ```

  **C implementation:** [spng.c:4694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-4694)

  Source: [spng.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-481) · [LMX adapter: image.lm2:66424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66424) · [spng.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-481) · [LMX adapter: image.lm2:66424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66424)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_05ef9982c7700f1a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:481 (libspng: spng_encode_row)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-481) · [LMX adapter: image.lm2:66424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66424)

- [`image\spng_encode_scanline`](../../docs/core_catalog/bindings/image.lm2#L66447)

  Progressive encode

  **Call shape [`spng_encode_scanline`](../../docs/core_catalog/bindings/image.lm2#L66447):**

  ```lm2
  image\libspng\spng_encode_scanline(input_ctx input_scanline input_len)
  ```

  **C implementation:** [spng.c:4685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-4685)

  Source: [spng.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-479) · [LMX adapter: image.lm2:66437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66437) · [spng.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-480) · [LMX adapter: image.lm2:66437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66437)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_200cb244074c7024).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:480 (libspng: spng_encode_scanline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-480) · [LMX adapter: image.lm2:66437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66437)

- [`image\stb_compress_bc4_block`](../../docs/core_catalog/bindings/image.lm2#L77962)

  **Call shape [`stb_compress_bc4_block`](../../docs/core_catalog/bindings/image.lm2#L77962):**

  ```lm2
  image\stb\stb_compress_bc4_block(input_dest input_src_r_one_byte_per_pixel)
  ```

  **Implementation in header:** [stb_dxt.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=en#line-619) · [LMX adapter: image.lm2:77954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77954)

  Source: [stb_dxt.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=en#line-60) · [LMX adapter: image.lm2:77954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77954) · [stb_dxt.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=en#line-60) · [LMX adapter: image.lm2:77954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77954)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_53676c15ead4d085).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stb_compress_bc5_block`](../../docs/core_catalog/bindings/image.lm2#L77974)

  **Call shape [`stb_compress_bc5_block`](../../docs/core_catalog/bindings/image.lm2#L77974):**

  ```lm2
  image\stb\stb_compress_bc5_block(input_dest input_src_rg_two_byte_per_pixel)
  ```

  **Implementation in header:** [stb_dxt.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=en#line-624) · [LMX adapter: image.lm2:77966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77966)

  Source: [stb_dxt.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=en#line-61) · [LMX adapter: image.lm2:77966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77966) · [stb_dxt.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=en#line-61) · [LMX adapter: image.lm2:77966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77966)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_8e54211c2571b933).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stb_compress_dxt_block`](../../docs/core_catalog/bindings/image.lm2#L77990)

  **Call shape [`stb_compress_dxt_block`](../../docs/core_catalog/bindings/image.lm2#L77990):**

  ```lm2
  image\stb\stb_compress_dxt_block(input_dest input_src_rgba_four_bytes_per_pixel input_alpha input_mode)
  ```

  **Implementation in header:** [stb_dxt.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=en#line-601) · [LMX adapter: image.lm2:77979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77979)

  Source: [stb_dxt.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=en#line-59) · [LMX adapter: image.lm2:77979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77979) · [stb_dxt.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=en#line-59) · [LMX adapter: image.lm2:77979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77979)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_a195492b4a42878c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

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

- [`image\SaveBMP`](../../docs/core_catalog/bindings/image.lm2#L74267)

  Save a surface to a file in BMP format.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SaveBMP`](../../docs/core_catalog/bindings/image.lm2#L74267):**

  ```lm2
  image\sdl\SaveBMP(input_surface input_file)
  ```

  <a id="worked-capi_f79eab64b1311f46"></a>
  **LMX example · `SDL_SaveBMP`**

  Record the answer from `SaveBMP` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := image\sdl\SaveBMP(surface file)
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

  Source: [SDL_surface.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-620) · [LMX adapter: image.lm2:74258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74258) · [SDL_surface.h:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-642) · [LMX adapter: image.lm2:74258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74258)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f79eab64b1311f46).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SaveBMP](https://wiki.libsdl.org/SDL3/SDL_SaveBMP) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\SaveBMP_IO`](../../docs/core_catalog/bindings/image.lm2#L74481)

  Save a surface to a seekable SDL data stream in BMP format.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SaveBMP_IO`](../../docs/core_catalog/bindings/image.lm2#L74481):**

  ```lm2
  image\sdl\SaveBMP_IO(input_surface input_dst input_closeio)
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

  Source: [SDL_surface.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-594) · [LMX adapter: image.lm2:74470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74470) · [SDL_surface.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-618) · [LMX adapter: image.lm2:74470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74470)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7afedbc6933c8b51).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SaveBMP_IO](https://wiki.libsdl.org/SDL3/SDL_SaveBMP_IO) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\SavePNG`](../../docs/core_catalog/bindings/image.lm2#L74275)

  Save a surface to a file in PNG format.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SavePNG`](../../docs/core_catalog/bindings/image.lm2#L74275):**

  ```lm2
  image\sdl\SavePNG(input_surface input_file)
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

  Source: [SDL_surface.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-714) · [LMX adapter: image.lm2:74258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74258) · [SDL_surface.h:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-730) · [LMX adapter: image.lm2:74258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74258)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a6b72834e54a8247).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SavePNG](https://wiki.libsdl.org/SDL3/SDL_SavePNG) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\SavePNG_IO`](../../docs/core_catalog/bindings/image.lm2#L74490)

  Save a surface to a seekable SDL data stream in PNG format.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SavePNG_IO`](../../docs/core_catalog/bindings/image.lm2#L74490):**

  ```lm2
  image\sdl\SavePNG_IO(input_surface input_dst input_closeio)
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

  Source: [SDL_surface.h:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-694) · [LMX adapter: image.lm2:74470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74470) · [SDL_surface.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-712) · [LMX adapter: image.lm2:74470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74470)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e4fbf337035cd760).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SavePNG_IO](https://wiki.libsdl.org/SDL3/SDL_SavePNG_IO) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\WriteSurfacePixel`](../../docs/core_catalog/bindings/image.lm2#L74343)

  Writes a single pixel to a surface.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_WriteSurfacePixel`](../../docs/core_catalog/bindings/image.lm2#L74343):**

  ```lm2
  image\sdl\WriteSurfacePixel(input_surface input_x input_y input_r input_g input_b input_a)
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

  Source: [SDL_surface.h:1714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1714) · [LMX adapter: image.lm2:74328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74328) · [SDL_surface.h:1738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1738) · [LMX adapter: image.lm2:74328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74328)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_42b1c98d7e3dedd5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WriteSurfacePixel](https://wiki.libsdl.org/SDL3/SDL_WriteSurfacePixel) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\WriteSurfacePixelFloat`](../../docs/core_catalog/bindings/image.lm2#L74363)

  Writes a single pixel to a surface.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_WriteSurfacePixelFloat`](../../docs/core_catalog/bindings/image.lm2#L74363):**

  ```lm2
  image\sdl\WriteSurfacePixelFloat(input_surface input_x input_y input_r input_g input_b input_a)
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

  Source: [SDL_surface.h:1740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1740) · [LMX adapter: image.lm2:74348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74348) · [SDL_surface.h:1761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1761) · [LMX adapter: image.lm2:74348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74348)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_81995cd50ea221f0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WriteSurfacePixelFloat](https://wiki.libsdl.org/SDL3/SDL_WriteSurfacePixelFloat) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\WebPMemoryWrite`](../../docs/core_catalog/bindings/image.lm2#L68314)

  The custom writer to be used with WebPMemoryWriter as custom_ptr. Upon completion, writer.mem and writer.size will hold the coded data. writer.mem must be freed by calling WebPMemoryWriterClear.

  **Call shape [`WebPMemoryWrite`](../../docs/core_catalog/bindings/image.lm2#L68314):**

  ```lm2
  image\libwebp\WebPMemoryWrite(input_data input_data_size input_picture)
  ```

  **C implementation:** [picture_enc.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-197)

  Source: [encode.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-261) · [LMX adapter: image.lm2:68303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68303) · [encode.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-264) · [LMX adapter: image.lm2:68303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68303)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_338aa5b20e2e9a84).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMemoryWriterClear`](../../docs/core_catalog/bindings/image.lm2#L70048)

  The following must be called to deallocate writer->mem memory. The 'writer' object itself is not deallocated.

  **Call shape [`WebPMemoryWriterClear`](../../docs/core_catalog/bindings/image.lm2#L70048):**

  ```lm2
  image\libwebp\WebPMemoryWriterClear(input_writer)
  ```

  **C implementation:** [picture_enc.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-229)

  Source: [encode.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-258) · [LMX adapter: image.lm2:70042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70042) · [encode.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-260) · [LMX adapter: image.lm2:70042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70042)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_112432d11545be18).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\cp_default_save_atlas`](../../docs/core_catalog/bindings/image.lm2#L2406)

  A decent "default" function, ready to use out-of-the-box. Saves out an easy to parse text formatted info file along with an atlas image. `names` param can be optionally NULL.

  **Call shape [`cp_default_save_atlas`](../../docs/core_catalog/bindings/image.lm2#L2406):**

  ```lm2
  image\cute_png\cp_default_save_atlas(input_out_path_image input_out_path_atlas_txt input_atlas input_imgs input_img_count input_names)
  ```

  **Implementation in header:** [cute_png.h:1909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1909) · [LMX adapter: image.lm2:2390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2390)

  Source: [cute_png.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-163) · [LMX adapter: image.lm2:2390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2390) · [cute_png.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-165) · [LMX adapter: image.lm2:2390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2390)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#method-capi_9686327f68b1fc15).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)

- [`image\cp_save_png`](../../docs/core_catalog/bindings/image.lm2#L2418)

  **Call shape [`cp_save_png`](../../docs/core_catalog/bindings/image.lm2#L2418):**

  ```lm2
  image\cute_png\cp_save_png(input_file_name input_img)
  ```

  **Implementation in header:** [cute_png.h:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1058) · [LMX adapter: image.lm2:2411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2411)

  Source: [cute_png.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-143) · [LMX adapter: image.lm2:2411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2411)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#method-capi_37079dffbc2f0d45).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)

- [`image\cp_save_png_to_memory`](../../docs/core_catalog/bindings/image.lm2#L2506)

  Saves a png file to memory. Call CUTE_PNG_FREE on .data when done.

  **Call shape [`cp_save_png_to_memory`](../../docs/core_catalog/bindings/image.lm2#L2506):**

  ```lm2
  image\cute_png\cp_save_png_to_memory(input_img)
  ```

  **Implementation in header:** [cute_png.h:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1020) · [LMX adapter: image.lm2:2500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2500)

  Source: [cute_png.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-153) · [LMX adapter: image.lm2:2500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2500) · [cute_png.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-155) · [LMX adapter: image.lm2:2500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2500)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#method-capi_6e4e61fa1afc35de).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)

- [`image\lodepng_save_file`](../../docs/core_catalog/bindings/image.lm2#L70815)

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

  **Call shape [`lodepng_save_file`](../../docs/core_catalog/bindings/image.lm2#L70815):**

  ```lm2
  image\lodepng\lodepng_save_file(input_buffer input_buffersize input_filename)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-387)

  Source: [lodepng.h:1181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1181) · [LMX adapter: image.lm2:70803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70803) · [lodepng.h:1192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1192) · [LMX adapter: image.lm2:70803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70803)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_cb9fea4228524dbd).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1192 (lodepng: lodepng_save_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1192) · [LMX adapter: image.lm2:70803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70803)

- [`image\qoi_write`](../../docs/core_catalog/bindings/image.lm2#L72461)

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

  **Call shape [`qoi_write`](../../docs/core_catalog/bindings/image.lm2#L72461):**

  ```lm2
  image\qoi\qoi_write(input_filename input_data input_desc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The function returns 0 on failure (invalid parameters, or fopen or malloc
  failed) or the number of bytes written on success.

  </details>

  **Implementation in header:** [qoi.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-595) · [LMX adapter: image.lm2:72450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72450)

  Source: [qoi.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-245) · [LMX adapter: image.lm2:72450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72450) · [qoi.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-252) · [LMX adapter: image.lm2:72450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72450)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_qoi.md#method-capi_fcd773a6b86139d2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QOI (image format)](https://en.wikipedia.org/wiki/QOI_%28image_format%29) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [C source: qoi.h:252 (qoi: qoi_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-252) · [LMX adapter: image.lm2:72450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72450)

- [`image\stbi_flip_vertically_on_write`](../../docs/core_catalog/bindings/image.lm2#L75991)

  **Call shape [`stbi_flip_vertically_on_write`](../../docs/core_catalog/bindings/image.lm2#L75991):**

  ```lm2
  image\stb\stbi_flip_vertically_on_write(input_flip_boolean)
  ```

  **Implementation in header:** [stb_image_write.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-296) · [LMX adapter: image.lm2:75987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75987)

  Source: [stb_image_write.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-227) · [LMX adapter: image.lm2:75987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75987) · [stb_image_write.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-227) · [LMX adapter: image.lm2:75987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75987)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_07b5de06ebbabf2a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbi_write_bmp`](../../docs/core_catalog/bindings/image.lm2#L76162)

  **Call shape [`stbi_write_bmp`](../../docs/core_catalog/bindings/image.lm2#L76162):**

  ```lm2
  image\stb\stbi_write_bmp(input_filename input_w input_h input_comp input_data)
  ```

  **Implementation in header:** [stb_image_write.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-624) · [LMX adapter: image.lm2:76151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76151)

  Source: [stb_image_write.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-199) · [LMX adapter: image.lm2:76151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76151)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_e7dac00cd0de75cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbi_write_bmp_strided`](../../docs/core_catalog/bindings/image.lm2#L76207)

  **Call shape [`stbi_write_bmp_strided`](../../docs/core_catalog/bindings/image.lm2#L76207):**

  ```lm2
  image\stb\stbi_write_bmp_strided(input_filename input_w input_h input_comp input_data input_stride_in_bytes)
  ```

  **Implementation in header:** [stb_image_write.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-613) · [LMX adapter: image.lm2:76194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76194)

  Source: [stb_image_write.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-204) · [LMX adapter: image.lm2:76194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76194)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_fe87935f800455ea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbi_write_bmp_strided_to_func`](../../docs/core_catalog/bindings/image.lm2#L77432)

  **Call shape [`stbi_write_bmp_strided_to_func`](../../docs/core_catalog/bindings/image.lm2#L77432):**

  ```lm2
  image\stb\stbi_write_bmp_strided_to_func(input_func input_context input_w input_h input_comp input_data input_stride_in_bytes)
  ```

  **Implementation in header:** [stb_image_write.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-599) · [LMX adapter: image.lm2:77417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77417)

  Source: [stb_image_write.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-222) · [LMX adapter: image.lm2:77417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77417)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_196ddfa85b99d7ce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbi_write_bmp_to_func`](../../docs/core_catalog/bindings/image.lm2#L77382)

  **Call shape [`stbi_write_bmp_to_func`](../../docs/core_catalog/bindings/image.lm2#L77382):**

  ```lm2
  image\stb\stbi_write_bmp_to_func(input_func input_context input_w input_h input_comp input_data)
  ```

  **Implementation in header:** [stb_image_write.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-607) · [LMX adapter: image.lm2:77369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77369)

  Source: [stb_image_write.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-217) · [LMX adapter: image.lm2:77369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77369)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_135b6d9467943518).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbi_write_hdr`](../../docs/core_catalog/bindings/image.lm2#L76128)

  **Call shape [`stbi_write_hdr`](../../docs/core_catalog/bindings/image.lm2#L76128):**

  ```lm2
  image\stb\stbi_write_hdr(input_filename input_w input_h input_comp input_data)
  ```

  **Implementation in header:** [stb_image_write.h:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-972) · [LMX adapter: image.lm2:76117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76117)

  Source: [stb_image_write.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-201) · [LMX adapter: image.lm2:76117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76117)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_3abea94ea4efe8b4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbi_write_hdr_strided`](../../docs/core_catalog/bindings/image.lm2#L76146)

  **Call shape [`stbi_write_hdr_strided`](../../docs/core_catalog/bindings/image.lm2#L76146):**

  ```lm2
  image\stb\stbi_write_hdr_strided(input_filename input_w input_h input_comp input_data input_stride_in_bytes)
  ```

  **Implementation in header:** [stb_image_write.h:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-961) · [LMX adapter: image.lm2:76133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76133)

  Source: [stb_image_write.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-206) · [LMX adapter: image.lm2:76133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76133)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_2150fc436d2c35e5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbi_write_hdr_strided_to_func`](../../docs/core_catalog/bindings/image.lm2#L77364)

  **Call shape [`stbi_write_hdr_strided_to_func`](../../docs/core_catalog/bindings/image.lm2#L77364):**

  ```lm2
  image\stb\stbi_write_hdr_strided_to_func(input_func input_context input_w input_h input_comp input_data input_stride_in_bytes)
  ```

  **Implementation in header:** [stb_image_write.h:946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-946) · [LMX adapter: image.lm2:77349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77349)

  Source: [stb_image_write.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-224) · [LMX adapter: image.lm2:77349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77349)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_168e7d846adbfff3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbi_write_hdr_to_func`](../../docs/core_catalog/bindings/image.lm2#L77344)

  **Call shape [`stbi_write_hdr_to_func`](../../docs/core_catalog/bindings/image.lm2#L77344):**

  ```lm2
  image\stb\stbi_write_hdr_to_func(input_func input_context input_w input_h input_comp input_data)
  ```

  **Implementation in header:** [stb_image_write.h:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-954) · [LMX adapter: image.lm2:77331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77331)

  Source: [stb_image_write.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-219) · [LMX adapter: image.lm2:77331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77331)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_10df3bd1855df4b9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbi_write_jpg`](../../docs/core_catalog/bindings/image.lm2#L76189)

  **Call shape [`stbi_write_jpg`](../../docs/core_catalog/bindings/image.lm2#L76189):**

  ```lm2
  image\stb\stbi_write_jpg(input_filename input_x input_y input_comp input_data input_quality)
  ```

  **Implementation in header:** [stb_image_write.h:1825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-1825) · [LMX adapter: image.lm2:76176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76176)

  Source: [stb_image_write.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-202) · [LMX adapter: image.lm2:76176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76176) · [stb_image_write.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-202) · [LMX adapter: image.lm2:76176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76176)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_4ce20466e35d80b5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbi_write_jpg_strided`](../../docs/core_catalog/bindings/image.lm2#L76247)

  **Call shape [`stbi_write_jpg_strided`](../../docs/core_catalog/bindings/image.lm2#L76247):**

  ```lm2
  image\stb\stbi_write_jpg_strided(input_filename input_x input_y input_comp input_data input_stride_in_bytes input_quality)
  ```

  **Implementation in header:** [stb_image_write.h:1814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-1814) · [LMX adapter: image.lm2:76232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76232)

  Source: [stb_image_write.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-207) · [LMX adapter: image.lm2:76232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76232) · [stb_image_write.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-207) · [LMX adapter: image.lm2:76232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76232)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_51941b5f51f8bb98).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbi_write_jpg_strided_to_func`](../../docs/core_catalog/bindings/image.lm2#L77476)

  **Call shape [`stbi_write_jpg_strided_to_func`](../../docs/core_catalog/bindings/image.lm2#L77476):**

  ```lm2
  image\stb\stbi_write_jpg_strided_to_func(input_func input_context input_x input_y input_comp input_data input_stride_in_bytes input_quality)
  ```

  **Implementation in header:** [stb_image_write.h:1800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-1800) · [LMX adapter: image.lm2:77459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77459)

  Source: [stb_image_write.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-225) · [LMX adapter: image.lm2:77459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77459) · [stb_image_write.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-225) · [LMX adapter: image.lm2:77459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77459)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_a74df54f1ea5e88f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbi_write_jpg_to_func`](../../docs/core_catalog/bindings/image.lm2#L77412)

  **Call shape [`stbi_write_jpg_to_func`](../../docs/core_catalog/bindings/image.lm2#L77412):**

  ```lm2
  image\stb\stbi_write_jpg_to_func(input_func input_context input_x input_y input_comp input_data input_quality)
  ```

  **Implementation in header:** [stb_image_write.h:1808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-1808) · [LMX adapter: image.lm2:77397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77397)

  Source: [stb_image_write.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-220) · [LMX adapter: image.lm2:77397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77397) · [stb_image_write.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-220) · [LMX adapter: image.lm2:77397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77397)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_0882fbcc24af6f94).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbi_write_png`](../../docs/core_catalog/bindings/image.lm2#L76217)

  **Call shape [`stbi_write_png`](../../docs/core_catalog/bindings/image.lm2#L76217):**

  ```lm2
  image\stb\stbi_write_png(input_filename input_w input_h input_comp input_data input_stride_in_bytes)
  ```

  **Implementation in header:** [stb_image_write.h:1403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-1403) · [LMX adapter: image.lm2:76194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76194)

  Source: [stb_image_write.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-198) · [LMX adapter: image.lm2:76194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76194)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_76cc157f49b4c6ed).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbi_write_png_to_func`](../../docs/core_catalog/bindings/image.lm2#L77443)

  **Call shape [`stbi_write_png_to_func`](../../docs/core_catalog/bindings/image.lm2#L77443):**

  ```lm2
  image\stb\stbi_write_png_to_func(input_func input_context input_w input_h input_comp input_data input_stride_in_bytes)
  ```

  **Implementation in header:** [stb_image_write.h:1419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-1419) · [LMX adapter: image.lm2:77417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77417)

  Source: [stb_image_write.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-216) · [LMX adapter: image.lm2:77417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77417)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_cd058da881dd03c8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbi_write_tga`](../../docs/core_catalog/bindings/image.lm2#L76171)

  **Call shape [`stbi_write_tga`](../../docs/core_catalog/bindings/image.lm2#L76171):**

  ```lm2
  image\stb\stbi_write_tga(input_filename input_w input_h input_comp input_data)
  ```

  **Implementation in header:** [stb_image_write.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-737) · [LMX adapter: image.lm2:76151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76151)

  Source: [stb_image_write.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-200) · [LMX adapter: image.lm2:76151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76151)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_0148f501eb511ee9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbi_write_tga_strided`](../../docs/core_catalog/bindings/image.lm2#L76227)

  **Call shape [`stbi_write_tga_strided`](../../docs/core_catalog/bindings/image.lm2#L76227):**

  ```lm2
  image\stb\stbi_write_tga_strided(input_filename input_w input_h input_comp input_data input_stride_in_bytes)
  ```

  **Implementation in header:** [stb_image_write.h:726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-726) · [LMX adapter: image.lm2:76194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76194)

  Source: [stb_image_write.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-205) · [LMX adapter: image.lm2:76194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76194)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_2f0fb5a827958057).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbi_write_tga_strided_to_func`](../../docs/core_catalog/bindings/image.lm2#L77454)

  **Call shape [`stbi_write_tga_strided_to_func`](../../docs/core_catalog/bindings/image.lm2#L77454):**

  ```lm2
  image\stb\stbi_write_tga_strided_to_func(input_func input_context input_w input_h input_comp input_data input_stride_in_bytes)
  ```

  **Implementation in header:** [stb_image_write.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-712) · [LMX adapter: image.lm2:77417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77417)

  Source: [stb_image_write.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-223) · [LMX adapter: image.lm2:77417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77417)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_4ab832acd61d92df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbi_write_tga_to_func`](../../docs/core_catalog/bindings/image.lm2#L77392)

  **Call shape [`stbi_write_tga_to_func`](../../docs/core_catalog/bindings/image.lm2#L77392):**

  ```lm2
  image\stb\stbi_write_tga_to_func(input_func input_context input_w input_h input_comp input_data)
  ```

  **Implementation in header:** [stb_image_write.h:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-720) · [LMX adapter: image.lm2:77369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77369)

  Source: [stb_image_write.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-218) · [LMX adapter: image.lm2:77369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77369)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_d19eab730276fe09).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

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

- [`image\WebPBlendAlpha`](../../docs/core_catalog/bindings/image.lm2#L69183)

  Remove the transparency information (if present) by blending the color with the background color 'background_rgb' (specified as 24bit RGB triplet). After this call, all alpha values are reset to 0xff.

  **Call shape [`WebPBlendAlpha`](../../docs/core_catalog/bindings/image.lm2#L69183):**

  ```lm2
  image\libwebp\WebPBlendAlpha(input_picture input_background_rgb)
  ```

  <a id="worked-capi_9f8553d3d6c17151"></a>
  **LMX example · `WebPBlendAlpha`**

  Count calls to `WebPBlendAlpha` while processing the next item.

  ```lm2
  if: hasItem
      image\libwebp\WebPBlendAlpha(picture background_rgb)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **C implementation:** [picture_tools_enc.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_tools_enc.c&lang=en#line-198)

  Source: [encode.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-533) · [LMX adapter: image.lm2:69174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69174) · [encode.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-536) · [LMX adapter: image.lm2:69174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69174)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_9f8553d3d6c17151).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPCleanupTransparentArea`](../../docs/core_catalog/bindings/image.lm2#L70121)

  Helper function: given a width x height plane of RGBA or YUV(A) samples clean-up or smoothen the YUV or RGB samples under fully transparent area, to help compressibility (no guarantee, though).

  **Call shape [`WebPCleanupTransparentArea`](../../docs/core_catalog/bindings/image.lm2#L70121):**

  ```lm2
  image\libwebp\WebPCleanupTransparentArea(input_picture)
  ```

  **C implementation:** [picture_tools_enc.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_tools_enc.c&lang=en#line-104)

  Source: [encode.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-523) · [LMX adapter: image.lm2:70115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70115) · [encode.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-526) · [LMX adapter: image.lm2:70115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70115)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_0660ce97ef65a01f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureARGBToYUVA`](../../docs/core_catalog/bindings/image.lm2#L69020)

  Converts picture->argb data to the YUV420A format. The 'colorspace' parameter is deprecated and should be equal to WEBP_YUV420. Upon return, picture->use_argb is set to false. The presence of real non-opaque transparent values is detected, and 'colorspace' will be adjusted accordingly. Note that this method is lossy. Returns false in case of error.

  **Call shape [`WebPPictureARGBToYUVA`](../../docs/core_catalog/bindings/image.lm2#L69020):**

  ```lm2
  image\libwebp\WebPPictureARGBToYUVA(input_picture input_arg2)
  ```

  **C implementation:** [picture_csp_enc.c:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-657)

  Source: [encode.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-490) · [LMX adapter: image.lm2:69009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69009) · [encode.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-496) · [LMX adapter: image.lm2:69009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69009)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_3855bbfb12460cb1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureARGBToYUVADithered`](../../docs/core_catalog/bindings/image.lm2#L69036)

  Same as WebPPictureARGBToYUVA(), but the conversion is done using pseudo-random dithering with a strength 'dithering' between 0.0 (no dithering) and 1.0 (maximum dithering). This is useful for photographic picture.

  **Call shape [`WebPPictureARGBToYUVADithered`](../../docs/core_catalog/bindings/image.lm2#L69036):**

  ```lm2
  image\libwebp\WebPPictureARGBToYUVADithered(input_picture input_colorspace input_dithering)
  ```

  **C implementation:** [picture_csp_enc.c:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-652)

  Source: [encode.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-499) · [LMX adapter: image.lm2:69025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69025) · [encode.h:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-503) · [LMX adapter: image.lm2:69025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69025)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_efc7ce8b34c5de44).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureDistortion`](../../docs/core_catalog/bindings/image.lm2#L69698)

  Compute PSNR, SSIM or LSIM distortion metric between two pictures. Results are in dB, stored in result[] in the B/G/R/A/All order. The distortion is always performed using ARGB samples. Hence if the input is YUV(A), the picture will be internally converted to ARGB (just for the measurement).

  **Call shape [`WebPPictureDistortion`](../../docs/core_catalog/bindings/image.lm2#L69698):**

  ```lm2
  image\libwebp\WebPPictureDistortion(input_src input_ref input_metric_type input_result)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Compute PSNR, SSIM or LSIM distortion metric between two pictures. Results are in dB, stored in result[] in the B/G/R/A/All order. The distortion is always performed using ARGB samples. Hence if the input is YUV(A), the picture will be internally converted to ARGB (just for the measurement).

  Warning: this function is rather CPU-intensive.

  </details>

  **C implementation — source variants:** [picture_psnr_enc.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_psnr_enc.c&lang=en#line-180) · [picture_psnr_enc.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_psnr_enc.c&lang=en#line-248)

  Source: [encode.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-419) · [LMX adapter: image.lm2:69684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69684) · [encode.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-424) · [LMX adapter: image.lm2:69684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69684)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_2e616f07a958eee0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureFree`](../../docs/core_catalog/bindings/image.lm2#L70129)

  Release the memory allocated by WebPPictureAlloc() or WebPPictureImport*(). Note that this function does _not_ free the memory used by the 'picture' object itself. Besides memory (which is reclaimed) all other fields of 'picture' are preserved.

  **Call shape [`WebPPictureFree`](../../docs/core_catalog/bindings/image.lm2#L70129):**

  ```lm2
  image\libwebp\WebPPictureFree(input_picture)
  ```

  **C implementation:** [picture_enc.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-180)

  Source: [encode.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-392) · [LMX adapter: image.lm2:70115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70115) · [encode.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-397) · [LMX adapter: image.lm2:70115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70115)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_d68dbbff80857238).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureHasTransparency`](../../docs/core_catalog/bindings/image.lm2#L70199)

  Scan the picture 'picture' for the presence of non fully opaque alpha values. Returns true in such case. Otherwise returns false (indicating that the alpha plane can be ignored altogether e.g.).

  **Call shape [`WebPPictureHasTransparency`](../../docs/core_catalog/bindings/image.lm2#L70199):**

  ```lm2
  image\libwebp\WebPPictureHasTransparency(input_picture)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Checking for the presence of non-opaque alpha.

  </details>

  **C implementation:** [picture_csp_enc.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-72)

  Source: [picture_csp_enc.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-71) · [encode.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-528) · [LMX adapter: image.lm2:70192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70192)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_82525eb4e2140649).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureIsView`](../../docs/core_catalog/bindings/image.lm2#L70205)

  Returns true if the 'picture' is actually a view and therefore does not own the memory for pixels.

  **Call shape [`WebPPictureIsView`](../../docs/core_catalog/bindings/image.lm2#L70205):**

  ```lm2
  image\libwebp\WebPPictureIsView(input_picture)
  ```

  **C implementation:** [picture_rescale_enc.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=en#line-90)

  Source: [encode.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-455) · [LMX adapter: image.lm2:70192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70192) · [encode.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-457) · [LMX adapter: image.lm2:70192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70192)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_b0d4e07f72c1625e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureSharpARGBToYUVA`](../../docs/core_catalog/bindings/image.lm2#L70096)

  Performs 'sharp' RGBA->YUVA420 downsampling and colorspace conversion Downsampling is handled with extra care in case of color clipping. This method is roughly 2x slower than WebPPictureARGBToYUVA() but produces better and sharper YUV representation. Returns false in case of error.

  **Call shape [`WebPPictureSharpARGBToYUVA`](../../docs/core_catalog/bindings/image.lm2#L70096):**

  ```lm2
  image\libwebp\WebPPictureSharpARGBToYUVA(input_picture)
  ```

  **C implementation:** [picture_csp_enc.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-661)

  Source: [encode.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-506) · [LMX adapter: image.lm2:70082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70082) · [encode.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-511) · [LMX adapter: image.lm2:70082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70082)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_fadabf15267dc761).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureSmartARGBToYUVA`](../../docs/core_catalog/bindings/image.lm2#L70102)

  kept for backward compatibility:

  **Call shape [`WebPPictureSmartARGBToYUVA`](../../docs/core_catalog/bindings/image.lm2#L70102):**

  ```lm2
  image\libwebp\WebPPictureSmartARGBToYUVA(input_picture)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  for backward compatibility

  </details>

  **C implementation:** [picture_csp_enc.c:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-665)

  Source: [picture_csp_enc.c:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-664) · [encode.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-512) · [LMX adapter: image.lm2:70082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70082)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_6dde8040c7426fc4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureYUVAToARGB`](../../docs/core_catalog/bindings/image.lm2#L70111)

  Converts picture->yuv to picture->argb and sets picture->use_argb to true. The input format must be YUV_420 or YUV_420A. The conversion from YUV420 to ARGB incurs a small loss too. Note that the use of this colorspace is discouraged if one has access to the raw ARGB samples, since using YUV420 is comparatively lossy. Returns false in case of error.

  **Call shape [`WebPPictureYUVAToARGB`](../../docs/core_catalog/bindings/image.lm2#L70111):**

  ```lm2
  image\libwebp\WebPPictureYUVAToARGB(input_picture)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ------------------------------------------------------------------------------
  call for YUVA -> ARGB conversion

  </details>

  **C implementation:** [picture_csp_enc.c:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-672)

  Source: [picture_csp_enc.c:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-669) · [encode.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-515) · [LMX adapter: image.lm2:70082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70082)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_d49fe368a3e3a503).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPlaneDistortion`](../../docs/core_catalog/bindings/image.lm2#L68227)

  Compute the single distortion for packed planes of samples. 'src' will be compared to 'ref', and the raw distortion stored into '*distortion'. The refined metric (log(MSE), log(1 - ssim),...' will be stored in '*result'. 'x_step' is the horizontal stride (in bytes) between samples. 'src/ref_stride' is the byte distance between rows. Returns false in case of error (bad parameter, memory allocation error, ...).

  **Call shape [`WebPPlaneDistortion`](../../docs/core_catalog/bindings/image.lm2#L68227):**

  ```lm2
  image\libwebp\WebPPlaneDistortion(input_src input_src_stride input_ref input_ref_stride input_width input_height input_x_step input_type input_distortion input_result)
  ```

  **C implementation — source variants:** [picture_psnr_enc.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_psnr_enc.c&lang=en#line-133) · [picture_psnr_enc.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_psnr_enc.c&lang=en#line-230)

  Source: [encode.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-406) · [LMX adapter: image.lm2:68202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68202) · [encode.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-413) · [LMX adapter: image.lm2:68202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68202)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_efc409fc96fe2be2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

<a id="family-encoding-deflate"></a>
### Compression and Huffman codes

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `in`, `insize`, `settings` | Input bytes, length and DEFLATE settings. |
| `out`, `outsize` | Addresses of the output-buffer pointer and its size. |
| `frequencies`, `numcodes`, `lengths`, `maxbitlen` | Symbol frequencies, code count, output code lengths and maximum permitted bit length. |

- [`image\lodepng_deflate`](../../docs/core_catalog/bindings/image.lm2#L71022)

  Compress a buffer with deflate. See RFC 1951. Out buffer must be freed after use.

  **Call shape [`lodepng_deflate`](../../docs/core_catalog/bindings/image.lm2#L71022):**

  ```lm2
  image\lodepng\lodepng_deflate(input_out input_outsize input_in input_insize input_settings)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2101)

  Source: [lodepng.h:1159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1159) · [LMX adapter: image.lm2:71008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71008) · [lodepng.h:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1160) · [LMX adapter: image.lm2:71008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71008)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_b7e11434f67873aa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1160 (lodepng: lodepng_deflate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1160) · [LMX adapter: image.lm2:71008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71008)

- [`image\lodepng_huffman_code_lengths`](../../docs/core_catalog/bindings/image.lm2#L71336)

  Find length-limited Huffman code for given frequencies. This function is in the public interface only for tests, it's used internally by lodepng_deflate.

  **Call shape [`lodepng_huffman_code_lengths`](../../docs/core_catalog/bindings/image.lm2#L71336):**

  ```lm2
  image\lodepng\lodepng_huffman_code_lengths(input_lengths input_frequencies input_numcodes input_maxbitlen)
  ```

  <a id="worked-capi_2b3eeeea8f4cc6d0"></a>
  **LMX example · `lodepng_huffman_code_lengths`**

  Find Huffman codes of at most three bits for four symbols with known frequencies. Reserve four entries in `lengths`.

  ```lm2
  size_t: symbols := 4
  uint:
      bitLimit := 3
      status := image\lodepng\lodepng_huffman_code_lengths(lengths frequencies symbols bitLimit)
  int: ready := status = 0
  ```

  When `ready` is 1, each entry of `lengths` gives the code length for the corresponding symbol. Use these lengths to build the code.

  **C implementation in original .cpp:** [lodepng.cpp:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-934)

  Source: [lodepng.h:1152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1152) · [LMX adapter: image.lm2:71323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71323) · [lodepng.h:1156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1156) · [LMX adapter: image.lm2:71323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71323)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_2b3eeeea8f4cc6d0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1156 (lodepng: lodepng_huffman_code_lengths)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1156) · [LMX adapter: image.lm2:71323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71323)

<a id="family-encoding-paths"></a>
### Filename preparation

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `input` | Input wchar_t string. |
| `buffer`, `bufferlen` | UTF-8 output buffer and byte capacity. |

- [`image\stbiw_convert_wchar_to_utf8`](../../docs/core_catalog/bindings/image.lm2#L76912)

  **Call shape [`stbiw_convert_wchar_to_utf8`](../../docs/core_catalog/bindings/image.lm2#L76912):**

  ```lm2
  image\stb\stbiw_convert_wchar_to_utf8(input_buffer input_bufferlen input_input)
  ```

  <a id="worked-capi_75c40c0af4d9dd45"></a>
  **LMX example · `stbiw_convert_wchar_to_utf8`**

  Compare the result of `stbiw_convert_wchar_to_utf8` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := image\stb\stbiw_convert_wchar_to_utf8(buffer bufferlen input)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **Implementation in header:** [stb_image_write.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-338) · [LMX adapter: image.lm2:76896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76896)

  Source: [stb_image_write.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-210) · [LMX adapter: image.lm2:76896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76896) · [stb_image_write.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-210) · [LMX adapter: image.lm2:76896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76896)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_75c40c0af4d9dd45).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

[All operator groups](../operators.en.md) · [Images](image.en.md)
