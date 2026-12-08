# Encoding and writing

Encoding and writing — the cute_png, libspng, libwebp, LodePNG, QOI, SDL 3 and stb libraries.

[All operator groups](../operators.en.md) · [Images](image.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L77065) | Image loading and processing, fonts, geometry and utility containers. |
| cute_png | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2337) | PNG processing and DEFLATE decompression. |
| libspng | [Help](../../docs/core_catalog/bindings/graphics_libspng.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L67588) | Decode and encode PNG data with explicit contexts and checked output sizes. |
| LodePNG | [Help](../../docs/core_catalog/bindings/graphics_lodepng.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L71783) | LodePNG handles PNG compression, decompression and explicit input/output color modes. |
| QOI | [Help](../../docs/core_catalog/bindings/graphics_qoi.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L73826) | Encode and decode Quite OK Image data; successful decoding returns an owned pixel buffer. |
| libwebp | [Help](../../docs/core_catalog/bindings/media_libwebp.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L68633) | WebP encoding and decoding, color conversion and animation containers. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L74883) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image\WebPAnimEncoderOptionsInit`](../../docs/core_catalog/bindings/image.lm2#L71170)

  Should always be called, to initialize a fresh WebPAnimEncoderOptions structure before modification. Returns false in case of version mismatch. WebPAnimEncoderOptionsInit() must have succeeded before using the 'enc_options' object.

  **Call shape [`WebPAnimEncoderOptionsInit`](../../docs/core_catalog/bindings/image.lm2#L71170):**

  ```lm2
  image\libwebp\WebPAnimEncoderOptionsInit(input_enc_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mux.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-462)

  Source: [mux.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L458) · [mux.h:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L462)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_1f31a2390d092af0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPAnimEncoderOptionsInitInternal`](../../docs/core_catalog/bindings/image.lm2#L69942)

  Internal, version-checked, entry point.

  **Call shape [`WebPAnimEncoderOptionsInitInternal`](../../docs/core_catalog/bindings/image.lm2#L69942):**

  ```lm2
  image\libwebp\WebPAnimEncoderOptionsInitInternal(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [anim_encode.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-186)

  Source: [mux.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L454) · [mux.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L455)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_a11af4e57cb8981c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPConfigInit`](../../docs/core_catalog/bindings/image.lm2#L71210)

  Should always be called, to initialize a fresh WebPConfig structure before modification. Returns false in case of version mismatch. WebPConfigInit() must have succeeded before using the 'config' object. Note that the default values are lossless=0 and quality=75.

  **Call shape [`WebPConfigInit`](../../docs/core_catalog/bindings/image.lm2#L71210):**

  ```lm2
  image\libwebp\WebPConfigInit(input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [encode.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-176)

  Source: [encode.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L172) · [encode.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L176)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_bcedf8aa6239e448).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPConfigInitInternal`](../../docs/core_catalog/bindings/image.lm2#L70056)

  Internal, version-checked, entry point

  **Call shape [`WebPConfigInitInternal`](../../docs/core_catalog/bindings/image.lm2#L70056):**

  ```lm2
  image\libwebp\WebPConfigInitInternal(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [config_enc.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fconfig_enc.c&lang=en#line-27)

  Source: [config_enc.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/enc/config_enc.c#L23) · [encode.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L168)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_6ff3241037a0669c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPConfigLosslessPreset`](../../docs/core_catalog/bindings/image.lm2#L70072)

  Activate the lossless compression mode with the desired efficiency level between 0 (fastest, lowest compression) and 9 (slower, best compression). A good default level is '6', providing a fair tradeoff between compression speed and final compressed size. This function will overwrite several fields from config: 'method', 'quality' and 'lossless'. Returns false in case of parameter error.

  **Call shape [`WebPConfigLosslessPreset`](../../docs/core_catalog/bindings/image.lm2#L70072):**

  ```lm2
  image\libwebp\WebPConfigLosslessPreset(input_config input_level)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [config_enc.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fconfig_enc.c&lang=en#line-148)

  Source: [encode.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L192) · [encode.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L198)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_282e1e9e6eda26bd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPConfigPreset`](../../docs/core_catalog/bindings/image.lm2#L70039)

  This function will initialize the configuration according to a predefined set of parameters (referred to by 'preset') and a given quality factor. This function can be called as a replacement to WebPConfigInit(). Will return false in case of error.

  **Call shape [`WebPConfigPreset`](../../docs/core_catalog/bindings/image.lm2#L70039):**

  ```lm2
  image\libwebp\WebPConfigPreset(input_config input_preset input_quality)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [encode.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-185)

  Source: [encode.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L181) · [encode.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L185)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_3645636bbc685ea3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMemoryWriterInit`](../../docs/core_catalog/bindings/image.lm2#L71337)

  The following must be called first before any use.

  **Call shape [`WebPMemoryWriterInit`](../../docs/core_catalog/bindings/image.lm2#L71337):**

  ```lm2
  image\libwebp\WebPMemoryWriterInit(input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [picture_enc.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-191)

  Source: [picture_enc.c:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/enc/picture_enc.c#L188) · [encode.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L255)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_d1f8d903f7ae051a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureAlloc`](../../docs/core_catalog/bindings/image.lm2#L71370)

  ------------------------------------------------------------------------------ WebPPicture utils

  **Call shape [`WebPPictureAlloc`](../../docs/core_catalog/bindings/image.lm2#L71370):**

  ```lm2
  image\libwebp\WebPPictureAlloc(input_picture)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [picture_enc.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-167)

  Source: [encode.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L383) · [encode.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L390)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_c6293a0054d472f3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureCopy`](../../docs/core_catalog/bindings/image.lm2#L70964)

  Copy the pixels of *src into *dst, using WebPPictureAlloc. Upon return, *dst will fully own the copied pixels (this is not a view). The 'dst' picture need not be initialized as its content is overwritten. Returns false in case of memory allocation error.

  **Call shape [`WebPPictureCopy`](../../docs/core_catalog/bindings/image.lm2#L70964):**

  ```lm2
  image\libwebp\WebPPictureCopy(input_src input_dst)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [picture_rescale_enc.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=en#line-63) · [picture_rescale_enc.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=en#line-284)

  Source: [encode.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L399) · [encode.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L403)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_b0af5fbd0891501e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureCrop`](../../docs/core_catalog/bindings/image.lm2#L70441)

  self-crops a picture to the rectangle defined by top/left/width/height. Returns false in case of memory allocation error, or if the rectangle is outside of the source picture. The rectangle for the view is defined by the top-left corner pixel coordinates (left, top) as well as its width and height. This rectangle must be fully be comprised inside the 'src' source picture. If the source picture uses the YUV420 colorspace, the top and left coordinates will be snapped to even values.

  **Call shape [`WebPPictureCrop`](../../docs/core_catalog/bindings/image.lm2#L70441):**

  ```lm2
  image\libwebp\WebPPictureCrop(input_picture input_left input_top input_width input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [picture_rescale_enc.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=en#line-132) · [picture_rescale_enc.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=en#line-290)

  Source: [picture_rescale_enc.c:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/enc/picture_rescale_enc.c#L129) · [encode.h:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L429)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_554798a652cb77cd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureImportBGR`](../../docs/core_catalog/bindings/image.lm2#L70319)

  Variants of the above, but taking BGR(A|X) input.

  **Call shape [`WebPPictureImportBGR`](../../docs/core_catalog/bindings/image.lm2#L70319):**

  ```lm2
  image\libwebp\WebPPictureImportBGR(input_picture input_bgr input_bgr_stride)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [picture_csp_enc.c:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-804)

  Source: [picture_csp_enc.c:800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/enc/picture_csp_enc.c#L800) · [encode.h:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L482)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_9b6600820a66fa70).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureImportBGRA`](../../docs/core_catalog/bindings/image.lm2#L70332)

  **Call shape [`WebPPictureImportBGRA`](../../docs/core_catalog/bindings/image.lm2#L70332):**

  ```lm2
  image\libwebp\WebPPictureImportBGRA(input_picture input_bgra input_bgra_stride)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [picture_csp_enc.c:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-811)

  Source: [encode.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L485)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_3fabaaadcf2b9009).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureImportBGRX`](../../docs/core_catalog/bindings/image.lm2#L70345)

  **Call shape [`WebPPictureImportBGRX`](../../docs/core_catalog/bindings/image.lm2#L70345):**

  ```lm2
  image\libwebp\WebPPictureImportBGRX(input_picture input_bgrx input_bgrx_stride)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [picture_csp_enc.c:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-819)

  Source: [encode.h:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L487)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_0b4ffb27024b6476).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureImportRGB`](../../docs/core_catalog/bindings/image.lm2#L70360)

  Colorspace conversion function to import RGB samples. Previous buffer will be free'd, if any. *rgb buffer should have a size of at least height * rgb_stride. Returns false in case of memory error.

  **Call shape [`WebPPictureImportRGB`](../../docs/core_catalog/bindings/image.lm2#L70360):**

  ```lm2
  image\libwebp\WebPPictureImportRGB(input_picture input_rgb input_rgb_stride)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [picture_csp_enc.c:828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-828)

  Source: [encode.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L467) · [encode.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L471)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_ef4ae24ae06a305d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureImportRGBA`](../../docs/core_catalog/bindings/image.lm2#L70374)

  Same, but for RGBA buffer.

  **Call shape [`WebPPictureImportRGBA`](../../docs/core_catalog/bindings/image.lm2#L70374):**

  ```lm2
  image\libwebp\WebPPictureImportRGBA(input_picture input_rgba input_rgba_stride)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [picture_csp_enc.c:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-835)

  Source: [encode.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L473) · [encode.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L474)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_46fff7a4c70ddf21).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureImportRGBX`](../../docs/core_catalog/bindings/image.lm2#L70389)

  Same, but for RGBA buffer. Imports the RGB direct from the 32-bit format input buffer ignoring the alpha channel. Avoids needing to copy the data to a temporary 24-bit RGB buffer to import the RGB only.

  **Call shape [`WebPPictureImportRGBX`](../../docs/core_catalog/bindings/image.lm2#L70389):**

  ```lm2
  image\libwebp\WebPPictureImportRGBX(input_picture input_rgbx input_rgbx_stride)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [picture_csp_enc.c:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-842)

  Source: [encode.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L476) · [encode.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L479)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_a920d631d26adc6b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureInit`](../../docs/core_catalog/bindings/image.lm2#L71360)

  Should always be called, to initialize the structure. Returns false in case of version mismatch. WebPPictureInit() must have succeeded before using the 'picture' object. Note that, by default, use_argb is false and colorspace is WEBP_YUV420.

  **Call shape [`WebPPictureInit`](../../docs/core_catalog/bindings/image.lm2#L71360):**

  ```lm2
  image\libwebp\WebPPictureInit(input_picture)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [encode.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-379)

  Source: [encode.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L375) · [encode.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_363ed8a9161e8e96).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureInitInternal`](../../docs/core_catalog/bindings/image.lm2#L70402)

  Internal, version-checked, entry point

  **Call shape [`WebPPictureInitInternal`](../../docs/core_catalog/bindings/image.lm2#L70402):**

  ```lm2
  image\libwebp\WebPPictureInitInternal(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [picture_enc.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-37)

  Source: [encode.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L372) · [encode.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L373)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_e5338d740ac471af).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureRescale`](../../docs/core_catalog/bindings/image.lm2#L70419)

  Rescale a picture to new dimension width x height. If either 'width' or 'height' (but not both) is 0 the corresponding dimension will be calculated preserving the aspect ratio. No gamma correction is applied. Returns false in case of error (invalid parameter or insufficient memory).

  **Call shape [`WebPPictureRescale`](../../docs/core_catalog/bindings/image.lm2#L70419):**

  ```lm2
  image\libwebp\WebPPictureRescale(input_picture input_width input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [picture_rescale_enc.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=en#line-209) · [picture_rescale_enc.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=en#line-300)

  Source: [encode.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L459) · [encode.h:464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L464)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_26c23d0e50a69b94).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureView`](../../docs/core_catalog/bindings/image.lm2#L70949)

  Extracts a view from 'src' picture into 'dst'. The rectangle for the view is defined by the top-left corner pixel coordinates (left, top) as well as its width and height. This rectangle must be fully be comprised inside the 'src' source picture. If the source picture uses the YUV420 colorspace, the top and left coordinates will be snapped to even values. Picture 'src' must out-live 'dst' picture. Self-extraction of view is allowed ('src' equal to 'dst') as a mean of fast-cropping (but note that doing so, the original dimension will be lost). Picture 'dst' need not be initialized with WebPPictureInit() if it is different from 'src', since its content will be overwritten. Returns false in case of invalid parameters.

  **Call shape [`WebPPictureView`](../../docs/core_catalog/bindings/image.lm2#L70949):**

  ```lm2
  image\libwebp\WebPPictureView(input_src input_left input_top input_width input_height input_dst)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [picture_rescale_enc.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=en#line-98)

  Source: [encode.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L440) · [encode.h:451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L451)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_21241bef99fb79c2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPValidateConfig`](../../docs/core_catalog/bindings/image.lm2#L71446)

  Returns true if 'config' is non-NULL and all configuration parameters are within their valid ranges.

  **Call shape [`WebPValidateConfig`](../../docs/core_catalog/bindings/image.lm2#L71446):**

  ```lm2
  image\libwebp\WebPValidateConfig(input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [config_enc.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fconfig_enc.c&lang=en#line-100)

  Source: [encode.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L201) · [encode.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L203)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_c415a924a107d3a6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\lodepng_compress_settings_init`](../../docs/core_catalog/bindings/image.lm2#L72722)

  **Call shape [`lodepng_compress_settings_init`](../../docs/core_catalog/bindings/image.lm2#L72722):**

  ```lm2
  image\lodepng\lodepng_compress_settings_init(input_settings)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:2319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2319)

  Source: [lodepng.h:375](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L375) · [lodepng.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L375)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_58558a2265a70e46).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_compress_settings_init](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L375)

- [`image\lodepng_decompress_settings_init`](../../docs/core_catalog/bindings/image.lm2#L72740)

  **Call shape [`lodepng_decompress_settings_init`](../../docs/core_catalog/bindings/image.lm2#L72740):**

  ```lm2
  image\lodepng\lodepng_decompress_settings_init(input_settings)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:2340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2340)

  Source: [lodepng.h:342](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L342) · [lodepng.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L342)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_a68ef3d835bd314a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_decompress_settings_init](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L342)

- [`image\lodepng_encoder_settings_init`](../../docs/core_catalog/bindings/image.lm2#L72749)

  **Call shape [`lodepng_encoder_settings_init`](../../docs/core_catalog/bindings/image.lm2#L72749):**

  ```lm2
  image\lodepng\lodepng_encoder_settings_init(input_settings)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:6905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6905)

  Source: [lodepng.h:943](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L943) · [lodepng.h:943](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L943)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_088c0b6c09bb3563).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_encoder_settings_init](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L943)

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

- [`image\WebPAnimEncoderAdd`](../../docs/core_catalog/bindings/image.lm2#L70022)

  Optimize the given frame for WebP, encode it and add it to the WebPAnimEncoder object. The last call to 'WebPAnimEncoderAdd' should be with frame = NULL, which indicates that no more frames are to be added. This call is also used to determine the duration of the last frame. Parameters: enc - (in/out) object to which the frame is to be added. frame - (in/out) frame data in ARGB or YUV(A) format. If it is in YUV(A) format, it will be converted to ARGB, which incurs a small loss. timestamp_ms - (in) timestamp of this frame in milliseconds. Duration of a frame would be calculated as "timestamp of next frame - timestamp of this frame". Hence, timestamps should be in non-decreasing order. config - (in) encoding options; can be passed NULL to pick reasonable defaults.

  **Result:** On error, returns false and frame->error_code is set appropriately.
  Otherwise, returns true.

  **Call shape [`WebPAnimEncoderAdd`](../../docs/core_catalog/bindings/image.lm2#L70022):**

  ```lm2
  image\libwebp\WebPAnimEncoderAdd(input_enc input_frame input_timestamp_ms input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [anim_encode.c:1340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-1340)

  Source: [mux.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L485) · [mux.h:503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L503)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_8ac153563341d092).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPAnimEncoderAssemble`](../../docs/core_catalog/bindings/image.lm2#L69999)

  Assemble all frames added so far into a WebP bitstream. This call should be preceded by a call to 'WebPAnimEncoderAdd' with frame = NULL; if not, the duration of the last frame will be internally estimated. Parameters: enc - (in/out) object from which the frames are to be assembled. webp_data - (out) generated WebP bitstream.

  **Result:** True on success.

  **Call shape [`WebPAnimEncoderAssemble`](../../docs/core_catalog/bindings/image.lm2#L69999):**

  ```lm2
  image\libwebp\WebPAnimEncoderAssemble(input_enc input_webp_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [anim_encode.c:1532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-1532)

  Source: [mux.h:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L507) · [mux.h:516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L516)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_331ec3ec049d6de6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPAnimEncoderDelete`](../../docs/core_catalog/bindings/image.lm2#L71157)

  Deletes the WebPAnimEncoder object. Parameters: enc - (in/out) object to be deleted

  **Call shape [`WebPAnimEncoderDelete`](../../docs/core_catalog/bindings/image.lm2#L71157):**

  ```lm2
  image\libwebp\WebPAnimEncoderDelete(input_enc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [anim_encode.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-321)

  Source: [mux.h:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L529) · [mux.h:532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L532)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_77e7f4934113d429).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPAnimEncoderDeleteChunk`](../../docs/core_catalog/bindings/image.lm2#L69960)

  Deletes the chunk with the given 'fourcc' from the enc object. Parameters: enc - (in/out) object from which the chunk is to be deleted fourcc - (in) a character array containing the fourcc of the chunk; e.g., "ICCP", "XMP ", "EXIF", etc.

  **Result:** WEBP_MUX_INVALID_ARGUMENT - if enc or fourcc is NULL.
  WEBP_MUX_NOT_FOUND - If enc does not contain a chunk with the given fourcc.
  WEBP_MUX_OK - on success.

  **Call shape [`WebPAnimEncoderDeleteChunk`](../../docs/core_catalog/bindings/image.lm2#L69960):**

  ```lm2
  image\libwebp\WebPAnimEncoderDeleteChunk(input_enc input_fourcc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [anim_encode.c:1608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-1608)

  Source: [mux.h:573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L573) · [mux.h:582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L582)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_dc7c09c5d15e6571).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPAnimEncoderGetChunk`](../../docs/core_catalog/bindings/image.lm2#L70531)

  Gets a reference to the data of the chunk with id 'fourcc' in the enc object. The caller should NOT free the returned data. Parameters: enc - (in) object from which the chunk data is to be fetched fourcc - (in) a character array containing the fourcc of the chunk; e.g., "ICCP", "XMP ", "EXIF", etc. chunk_data - (out) returned chunk data

  **Result:** WEBP_MUX_INVALID_ARGUMENT - if enc, fourcc or chunk_data is NULL.
  WEBP_MUX_NOT_FOUND - If enc does not contain a chunk with the given id.
  WEBP_MUX_OK - on success.

  **Call shape [`WebPAnimEncoderGetChunk`](../../docs/core_catalog/bindings/image.lm2#L70531):**

  ```lm2
  image\libwebp\WebPAnimEncoderGetChunk(input_enc input_fourcc input_chunk_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [anim_encode.c:1602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-1602)

  Source: [mux.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L559) · [mux.h:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L570)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_47df5d34aefabc8f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPAnimEncoderGetError`](../../docs/core_catalog/bindings/image.lm2#L71148)

  Get error string corresponding to the most recent call using 'enc'. The returned string is owned by 'enc' and is valid only until the next call to WebPAnimEncoderAdd() or WebPAnimEncoderAssemble() or WebPAnimEncoderDelete(). Parameters: enc - (in/out) object from which the error string is to be fetched.

  **Result:** NULL if 'enc' is NULL. Otherwise, returns the error string if the last call
  to 'enc' had an error, or an empty string if the last call was a success.

  **Call shape [`WebPAnimEncoderGetError`](../../docs/core_catalog/bindings/image.lm2#L71148):**

  ```lm2
  image\libwebp\WebPAnimEncoderGetError(input_enc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [anim_encode.c:1590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-1590)

  Source: [mux.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L519) · [mux.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L527)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_32e7b163ed690ccb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPAnimEncoderNew`](../../docs/core_catalog/bindings/image.lm2#L69879)

  Creates and initializes a WebPAnimEncoder object. Parameters: width/height - (in) canvas width and height of the animation. enc_options - (in) encoding options; can be passed NULL to pick reasonable defaults.

  **Result:** A pointer to the newly created WebPAnimEncoder object.
  Or NULL in case of memory error.

  **Call shape [`WebPAnimEncoderNew`](../../docs/core_catalog/bindings/image.lm2#L69879):**

  ```lm2
  image\libwebp\WebPAnimEncoderNew(input_width input_height input_enc_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mux.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-479)

  Source: [mux.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L471) · [mux.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L479)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_eddeea7843a4610a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPAnimEncoderNewInternal`](../../docs/core_catalog/bindings/image.lm2#L69896)

  Internal, version-checked, entry point.

  **Call shape [`WebPAnimEncoderNewInternal`](../../docs/core_catalog/bindings/image.lm2#L69896):**

  ```lm2
  image\libwebp\WebPAnimEncoderNewInternal(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [anim_encode.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-240)

  Source: [mux.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L467) · [mux.h:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L468)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_d730e3cbc79234f2).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPAnimEncoderSetChunk`](../../docs/core_catalog/bindings/image.lm2#L69982)

  ------------------------------------------------------------------------------ Non-image chunks.

  **Result:** WEBP_MUX_INVALID_ARGUMENT - if enc, fourcc or chunk_data is NULL.
  WEBP_MUX_MEMORY_ERROR - on memory allocation error.
  WEBP_MUX_OK - on success.

  **Call shape [`WebPAnimEncoderSetChunk`](../../docs/core_catalog/bindings/image.lm2#L69982):**

  ```lm2
  image\libwebp\WebPAnimEncoderSetChunk(input_enc input_fourcc input_chunk_data input_copy_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [anim_encode.c:1595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-1595)

  Source: [mux.h:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L534) · [mux.h:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L555)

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

- [`image\WebPEncode`](../../docs/core_catalog/bindings/image.lm2#L70544)

  ------------------------------------------------------------------------------ Main call

  **Call shape [`WebPEncode`](../../docs/core_catalog/bindings/image.lm2#L70544):**

  ```lm2
  image\libwebp\WebPEncode(input_config input_picture)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [webp_enc.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fwebp_enc.c&lang=en#line-334)

  Source: [encode.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L538) · [encode.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L551)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_3a66edfca53c289c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPEncodeBGR`](../../docs/core_catalog/bindings/image.lm2#L69323)

  **Call shape [`WebPEncodeBGR`](../../docs/core_catalog/bindings/image.lm2#L69323):**

  ```lm2
  image\libwebp\WebPEncodeBGR(input_bgr input_width input_height input_stride input_quality_factor input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [picture_enc.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-284) · [macro body: picture_enc.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-275)

  Source: [encode.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_11353bcd24426031).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPEncodeBGRA`](../../docs/core_catalog/bindings/image.lm2#L69342)

  **Call shape [`WebPEncodeBGRA`](../../docs/core_catalog/bindings/image.lm2#L69342):**

  ```lm2
  image\libwebp\WebPEncodeBGRA(input_bgra input_width input_height input_stride input_quality_factor input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [picture_enc.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-285) · [macro body: picture_enc.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-275)

  Source: [encode.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_21425cae84b9447b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPEncodeLosslessBGR`](../../docs/core_catalog/bindings/image.lm2#L69400)

  **Call shape [`WebPEncodeLosslessBGR`](../../docs/core_catalog/bindings/image.lm2#L69400):**

  ```lm2
  image\libwebp\WebPEncodeLosslessBGR(input_bgr input_width input_height input_stride input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [picture_enc.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-299) · [macro body: picture_enc.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-291)

  Source: [encode.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_a034e6bffe8912dd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPEncodeLosslessBGRA`](../../docs/core_catalog/bindings/image.lm2#L69417)

  **Call shape [`WebPEncodeLosslessBGRA`](../../docs/core_catalog/bindings/image.lm2#L69417):**

  ```lm2
  image\libwebp\WebPEncodeLosslessBGRA(input_bgra input_width input_height input_stride input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [picture_enc.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-300) · [macro body: picture_enc.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-291)

  Source: [encode.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_e5a390aaaab8bf80).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPEncodeLosslessRGB`](../../docs/core_catalog/bindings/image.lm2#L69437)

  These functions are the equivalent of the above, but compressing in a lossless manner. Files are usually larger than lossy format, but will not suffer any compression loss. Note these functions, like the lossy versions, use the library's default settings. For lossless this means 'exact' is disabled. RGB values in transparent areas will be modified to improve compression. To avoid this, use WebPEncode() and set WebPConfig::exact to 1.

  **Call shape [`WebPEncodeLosslessRGB`](../../docs/core_catalog/bindings/image.lm2#L69437):**

  ```lm2
  image\libwebp\WebPEncodeLosslessRGB(input_rgb input_width input_height input_stride input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [picture_enc.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-296) · [macro body: picture_enc.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-291)

  Source: [encode.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L64) · [encode.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_8f3f71e28ae90bc4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPEncodeLosslessRGBA`](../../docs/core_catalog/bindings/image.lm2#L69454)

  **Call shape [`WebPEncodeLosslessRGBA`](../../docs/core_catalog/bindings/image.lm2#L69454):**

  ```lm2
  image\libwebp\WebPEncodeLosslessRGBA(input_rgba input_width input_height input_stride input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [picture_enc.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-297) · [macro body: picture_enc.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-291)

  Source: [encode.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_9c0f880d78e94f4e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPEncodeRGB`](../../docs/core_catalog/bindings/image.lm2#L69363)

  ------------------------------------------------------------------------------ One-stop-shop call! No questions asked:

  **Call shape [`WebPEncodeRGB`](../../docs/core_catalog/bindings/image.lm2#L69363):**

  ```lm2
  image\libwebp\WebPEncodeRGB(input_rgb input_width input_height input_stride input_quality_factor input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [picture_enc.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-281) · [macro body: picture_enc.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-275)

  Source: [encode.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L42) · [encode.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_4e3a9aecffd47348).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPEncodeRGBA`](../../docs/core_catalog/bindings/image.lm2#L69382)

  **Call shape [`WebPEncodeRGBA`](../../docs/core_catalog/bindings/image.lm2#L69382):**

  ```lm2
  image\libwebp\WebPEncodeRGBA(input_rgba input_width input_height input_stride input_quality_factor input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [picture_enc.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-282) · [macro body: picture_enc.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-275)

  Source: [encode.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_7a9b281277c1c9f6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPGetEncoderVersion`](../../docs/core_catalog/bindings/image.lm2#L71076)

  Return the encoder's version number, packed in hexadecimal using 8bits for each of major/minor/revision. E.g: v2.5.7 is 0x020507.

  **Call shape [`WebPGetEncoderVersion`](../../docs/core_catalog/bindings/image.lm2#L71076):**

  ```lm2
  image\libwebp\WebPGetEncoderVersion()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [webp_enc.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fwebp_enc.c&lang=en#line-36)

  Source: [encode.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L38) · [encode.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_c90284965b3412c7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\lodepng_encode`](../../docs/core_catalog/bindings/image.lm2#L72445)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: zlib. Execution: NOT_RUN. Source prerequisites: Имена входного/выходного файла задаются аргументами.

  **Call shape [`lodepng_encode`](../../docs/core_catalog/bindings/image.lm2#L72445):**

  ```lm2
  image\lodepng\lodepng_encode(input_out input_outsize input_image input_w input_h input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:6510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6510)

  Source: [lodepng.h:1014](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1014) · [lodepng.h:1015](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1015)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_ed4873d25120d1e5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_encode](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1015)

- [`image\lodepng_encode24`](../../docs/core_catalog/bindings/image.lm2#L72388)

  Same as lodepng_encode_memory, but always encodes from 24-bit RGB raw image.

  **Call shape [`lodepng_encode24`](../../docs/core_catalog/bindings/image.lm2#L72388):**

  ```lm2
  image\lodepng\lodepng_encode24(input_out input_outsize input_image input_w input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:6881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6881)

  Source: [lodepng.h:216](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L216) · [lodepng.h:217](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L217)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_0c064af48e4e2820).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_encode24](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L217)

- [`image\lodepng_encode24_file`](../../docs/core_catalog/bindings/image.lm2#L72023)

  Same as lodepng_encode_file, but always encodes from 24-bit RGB raw image.

  **Call shape [`lodepng_encode24_file`](../../docs/core_catalog/bindings/image.lm2#L72023):**

  ```lm2
  image\lodepng\lodepng_encode24_file(input_filename input_image input_w input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:6900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6900)

  Source: [lodepng.h:240](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L240) · [lodepng.h:244](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L244)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_408cd4b16bc67690).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_encode24_file](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L244)

- [`image\lodepng_encode32`](../../docs/core_catalog/bindings/image.lm2#L72398)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: zlib. Execution: NOT_RUN. Source prerequisites: Имена входного/выходного файла задаются аргументами.

  **Call shape [`lodepng_encode32`](../../docs/core_catalog/bindings/image.lm2#L72398):**

  ```lm2
  image\lodepng\lodepng_encode32(input_out input_outsize input_image input_w input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:6877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6877)

  Source: [lodepng.h:212](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L212) · [lodepng.h:213](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L213)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_15df76dd4fba9072).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_encode32](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L213)

- [`image\lodepng_encode32_file`](../../docs/core_catalog/bindings/image.lm2#L72032)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: zlib. Execution: NOT_RUN. Source prerequisites: Имена входного/выходного файла задаются аргументами.

  **Call shape [`lodepng_encode32_file`](../../docs/core_catalog/bindings/image.lm2#L72032):**

  ```lm2
  image\lodepng\lodepng_encode32_file(input_filename input_image input_w input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:6896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6896)

  Source: [lodepng.h:233](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L233) · [lodepng.h:237](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L237)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_83cc33ae18519da7).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_encode32_file](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L237)

- [`image\lodepng_encode_file`](../../docs/core_catalog/bindings/image.lm2#L72054)

  Converts raw pixel data into a PNG file on disk. Same as the other encode functions, but instead takes a filename as output.

  **Call shape [`lodepng_encode_file`](../../docs/core_catalog/bindings/image.lm2#L72054):**

  ```lm2
  image\lodepng\lodepng_encode_file(input_filename input_image input_w input_h input_colortype input_bitdepth)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:6886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6886)

  Source: [lodepng.h:221](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L221) · [lodepng.h:229](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L229)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_da57b44af1e26f1d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_encode_file](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L229)

- [`image\lodepng_encode_memory`](../../docs/core_catalog/bindings/image.lm2#L72424)

  Converts raw pixel data into a PNG image in memory. The colortype and bitdepth of the output PNG image cannot be chosen, they are automatically determined by the colortype, bitdepth and content of the input pixel data. Note: for 16-bit per channel colors, needs big endian format like PNG does. Must be freed after usage with free(*out). w * h * (bytes per pixel), bytes per pixel depends on colortype and bitdepth.

  **Result:** LodePNG error code (0 means no error).

  **Call shape [`lodepng_encode_memory`](../../docs/core_catalog/bindings/image.lm2#L72424):**

  ```lm2
  image\lodepng\lodepng_encode_memory(input_out input_outsize input_image input_w input_h input_colortype input_bitdepth)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:6863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6863)

  Source: [lodepng.h:192](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L192) · [lodepng.h:208](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L208)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_91bd9cc5e98c4bfb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_encode_memory](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L208)

- [`image\lodepng_zlib_compress`](../../docs/core_catalog/bindings/image.lm2#L72338)

  Compresses data with Zlib. Reallocates the out buffer and appends the data. Zlib adds a small header and trailer around the deflate data. The data is output in the format of the zlib specification. Either, *out must be NULL and *outsize must be 0, or, *out must be a valid buffer and *outsize its size in bytes. out must be freed by user after usage.

  **Call shape [`lodepng_zlib_compress`](../../docs/core_catalog/bindings/image.lm2#L72338):**

  ```lm2
  image\lodepng\lodepng_zlib_compress(input_out input_outsize input_in input_insize input_settings)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:2241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2241)

  Source: [lodepng.h:1141](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1141) · [lodepng.h:1148](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1148)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_1deed667362136f4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_zlib_compress](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1148)

- [`image\lodepng_zlib_decompress`](../../docs/core_catalog/bindings/image.lm2#L72369)

  Decompresses Zlib data. Reallocates the out buffer and appends the data. The data must be according to the zlib specification. Either, *out must be NULL and *outsize must be 0, or, *out must be a valid buffer and *outsize its size in bytes. out must be freed by user after usage.

  **Call shape [`lodepng_zlib_decompress`](../../docs/core_catalog/bindings/image.lm2#L72369):**

  ```lm2
  image\lodepng\lodepng_zlib_decompress(input_out input_outsize input_in input_insize input_settings)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:2202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2202)

  Source: [lodepng.h:1129](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1129) · [lodepng.h:1135](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1135)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_f23d619238289cc6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_zlib_decompress](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1135)

- [`image\qoi_encode`](../../docs/core_catalog/bindings/image.lm2#L73898)

  Encode raw RGB or RGBA pixels into a QOI image in memory.

  **Call shape [`qoi_encode`](../../docs/core_catalog/bindings/image.lm2#L73898):**

  ```lm2
  image\qoi\qoi_encode(input_data input_desc input_out_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qoi.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-356)

  Source: [qoi.h:270](https://github.com/phoboslab/qoi/blob/ffb2d2cb74a1de60819b21b939f7209aa53e91c1/qoi.h#L270) · [qoi.h:278](https://github.com/phoboslab/qoi/blob/ffb2d2cb74a1de60819b21b939f7209aa53e91c1/qoi.h#L278)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_qoi.md#method-capi_de18374fa8b80584).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QOI (image format)](https://en.wikipedia.org/wiki/QOI_%28image_format%29) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Repository: qoi: qoi_encode](https://github.com/phoboslab/qoi/blob/ffb2d2cb74a1de60819b21b939f7209aa53e91c1/qoi.h#L278)

- [`image\spng_encode_chunks`](../../docs/core_catalog/bindings/image.lm2#L68309)

  **Call shape [`spng_encode_chunks`](../../docs/core_catalog/bindings/image.lm2#L68309):**

  ```lm2
  image\libspng\spng_encode_chunks(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:4703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-4703)

  Source: [spng.h:482](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L482)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_e8f0e78507f64cd6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_encode_chunks](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L482)

- [`image\spng_encode_image`](../../docs/core_catalog/bindings/image.lm2#L67675)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-2-Clause. Execution: NOT_RUN. Source prerequisites: PNG-файл пользователя.

  **Call shape [`spng_encode_image`](../../docs/core_catalog/bindings/image.lm2#L67675):**

  ```lm2
  image\libspng\spng_encode_image(input_ctx input_img input_len input_fmt input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:4737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-4737)

  Source: [spng.h:476](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L476) · [spng.h:477](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L477)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_07743c075eb49b7e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_encode_image](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L477)

- [`image\spng_encode_row`](../../docs/core_catalog/bindings/image.lm2#L67642)

  **Call shape [`spng_encode_row`](../../docs/core_catalog/bindings/image.lm2#L67642):**

  ```lm2
  image\libspng\spng_encode_row(input_ctx input_row input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:4694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-4694)

  Source: [spng.h:481](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L481) · [spng.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L481)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_05ef9982c7700f1a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_encode_row](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L481)

- [`image\spng_encode_scanline`](../../docs/core_catalog/bindings/image.lm2#L67656)

  Progressive encode

  **Call shape [`spng_encode_scanline`](../../docs/core_catalog/bindings/image.lm2#L67656):**

  ```lm2
  image\libspng\spng_encode_scanline(input_ctx input_scanline input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:4685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-4685)

  Source: [spng.h:479](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L479) · [spng.h:480](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L480)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_200cb244074c7024).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_encode_scanline](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L480)

- [`image\stb_compress_bc4_block`](../../docs/core_catalog/bindings/image.lm2#L79414)

  **Call shape [`stb_compress_bc4_block`](../../docs/core_catalog/bindings/image.lm2#L79414):**

  ```lm2
  image\stb\stb_compress_bc4_block(input_dest input_src_r_one_byte_per_pixel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_dxt.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=en#line-619)

  Source: [stb_dxt.h:60](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_dxt.h#L60) · [stb_dxt.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_dxt.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_53676c15ead4d085).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stb_compress_bc5_block`](../../docs/core_catalog/bindings/image.lm2#L79425)

  **Call shape [`stb_compress_bc5_block`](../../docs/core_catalog/bindings/image.lm2#L79425):**

  ```lm2
  image\stb\stb_compress_bc5_block(input_dest input_src_rg_two_byte_per_pixel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_dxt.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=en#line-624)

  Source: [stb_dxt.h:61](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_dxt.h#L61) · [stb_dxt.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_dxt.h#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_8e54211c2571b933).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stb_compress_dxt_block`](../../docs/core_catalog/bindings/image.lm2#L79441)

  **Call shape [`stb_compress_dxt_block`](../../docs/core_catalog/bindings/image.lm2#L79441):**

  ```lm2
  image\stb\stb_compress_dxt_block(input_dest input_src_rgba_four_bytes_per_pixel input_alpha input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_dxt.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=en#line-601)

  Source: [stb_dxt.h:59](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_dxt.h#L59) · [stb_dxt.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_dxt.h#L59)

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

- [`image\SaveBMP`](../../docs/core_catalog/bindings/image.lm2#L75566)

  Save a surface to a file in BMP format.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SaveBMP`](../../docs/core_catalog/bindings/image.lm2#L75566):**

  ```lm2
  image\sdl\SaveBMP(input_surface input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_bmp.c:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_bmp.c&lang=en#line-930)

  Source: [SDL_surface.h:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L620) · [SDL_surface.h:642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L642)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f79eab64b1311f46).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SaveBMP](https://wiki.libsdl.org/SDL3/SDL_SaveBMP) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\SaveBMP_IO`](../../docs/core_catalog/bindings/image.lm2#L75800)

  Save a surface to a seekable SDL data stream in BMP format.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SaveBMP_IO`](../../docs/core_catalog/bindings/image.lm2#L75800):**

  ```lm2
  image\sdl\SaveBMP_IO(input_surface input_dst input_closeio)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_bmp.c:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_bmp.c&lang=en#line-913)

  Source: [SDL_surface.h:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L594) · [SDL_surface.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L618)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7afedbc6933c8b51).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SaveBMP_IO](https://wiki.libsdl.org/SDL3/SDL_SaveBMP_IO) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\SavePNG`](../../docs/core_catalog/bindings/image.lm2#L75574)

  Save a surface to a file in PNG format.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SavePNG`](../../docs/core_catalog/bindings/image.lm2#L75574):**

  ```lm2
  image\sdl\SavePNG(input_surface input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_stb.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_stb.c&lang=en#line-513)

  Source: [SDL_surface.h:714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L714) · [SDL_surface.h:730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L730)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a6b72834e54a8247).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SavePNG](https://wiki.libsdl.org/SDL3/SDL_SavePNG) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\SavePNG_IO`](../../docs/core_catalog/bindings/image.lm2#L75809)

  Save a surface to a seekable SDL data stream in PNG format.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SavePNG_IO`](../../docs/core_catalog/bindings/image.lm2#L75809):**

  ```lm2
  image\sdl\SavePNG_IO(input_surface input_dst input_closeio)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_stb.c:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_stb.c&lang=en#line-426)

  Source: [SDL_surface.h:694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L694) · [SDL_surface.h:712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L712)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e4fbf337035cd760).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SavePNG_IO](https://wiki.libsdl.org/SDL3/SDL_SavePNG_IO) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\WriteSurfacePixel`](../../docs/core_catalog/bindings/image.lm2#L75650)

  Writes a single pixel to a surface.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_WriteSurfacePixel`](../../docs/core_catalog/bindings/image.lm2#L75650):**

  ```lm2
  image\sdl\WriteSurfacePixel(input_surface input_x input_y input_r input_g input_b input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_surface.c:2947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-2947)

  Source: [SDL_surface.h:1714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1714) · [SDL_surface.h:1738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1738)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_42b1c98d7e3dedd5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WriteSurfacePixel](https://wiki.libsdl.org/SDL3/SDL_WriteSurfacePixel) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\WriteSurfacePixelFloat`](../../docs/core_catalog/bindings/image.lm2#L75674)

  Writes a single pixel to a surface.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_WriteSurfacePixelFloat`](../../docs/core_catalog/bindings/image.lm2#L75674):**

  ```lm2
  image\sdl\WriteSurfacePixelFloat(input_surface input_x input_y input_r input_g input_b input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_surface.c:3003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-3003)

  Source: [SDL_surface.h:1740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1740) · [SDL_surface.h:1761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1761)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_81995cd50ea221f0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WriteSurfacePixelFloat](https://wiki.libsdl.org/SDL3/SDL_WriteSurfacePixelFloat) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\WebPMemoryWrite`](../../docs/core_catalog/bindings/image.lm2#L69571)

  The custom writer to be used with WebPMemoryWriter as custom_ptr. Upon completion, writer.mem and writer.size will hold the coded data. writer.mem must be freed by calling WebPMemoryWriterClear.

  **Call shape [`WebPMemoryWrite`](../../docs/core_catalog/bindings/image.lm2#L69571):**

  ```lm2
  image\libwebp\WebPMemoryWrite(input_data input_data_size input_picture)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [picture_enc.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-197)

  Source: [encode.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L261) · [encode.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L264)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_338aa5b20e2e9a84).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMemoryWriterClear`](../../docs/core_catalog/bindings/image.lm2#L71331)

  The following must be called to deallocate writer->mem memory. The 'writer' object itself is not deallocated.

  **Call shape [`WebPMemoryWriterClear`](../../docs/core_catalog/bindings/image.lm2#L71331):**

  ```lm2
  image\libwebp\WebPMemoryWriterClear(input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [picture_enc.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-229)

  Source: [encode.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L258) · [encode.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L260)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_112432d11545be18).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\cp_default_save_atlas`](../../docs/core_catalog/bindings/image.lm2#L2453)

  A decent "default" function, ready to use out-of-the-box. Saves out an easy to parse text formatted info file along with an atlas image. `names` param can be optionally NULL.

  **Call shape [`cp_default_save_atlas`](../../docs/core_catalog/bindings/image.lm2#L2453):**

  ```lm2
  image\cute_png\cp_default_save_atlas(input_out_path_image input_out_path_atlas_txt input_atlas input_imgs input_img_count input_names)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_png.h:1909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1909)

  Source: [cute_png.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L163) · [cute_png.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#method-capi_9686327f68b1fc15).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)

- [`image\cp_save_png`](../../docs/core_catalog/bindings/image.lm2#L2465)

  **Call shape [`cp_save_png`](../../docs/core_catalog/bindings/image.lm2#L2465):**

  ```lm2
  image\cute_png\cp_save_png(input_file_name input_img)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_png.h:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1058)

  Source: [cute_png.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#method-capi_37079dffbc2f0d45).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)

- [`image\cp_save_png_to_memory`](../../docs/core_catalog/bindings/image.lm2#L2554)

  Saves a png file to memory. Call CUTE_PNG_FREE on .data when done.

  **Call shape [`cp_save_png_to_memory`](../../docs/core_catalog/bindings/image.lm2#L2554):**

  ```lm2
  image\cute_png\cp_save_png_to_memory(input_img)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_png.h:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1020)

  Source: [cute_png.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L153) · [cute_png.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L155)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#method-capi_6e4e61fa1afc35de).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)

- [`image\lodepng_save_file`](../../docs/core_catalog/bindings/image.lm2#L72111)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: zlib. Execution: NOT_RUN. Source prerequisites: Имена входного/выходного файла задаются аргументами.

  **Call shape [`lodepng_save_file`](../../docs/core_catalog/bindings/image.lm2#L72111):**

  ```lm2
  image\lodepng\lodepng_save_file(input_buffer input_buffersize input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-387)

  Source: [lodepng.h:1181](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1181) · [lodepng.h:1192](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1192)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_cb9fea4228524dbd).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_save_file](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1192)

- [`image\qoi_write`](../../docs/core_catalog/bindings/image.lm2#L73850)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Входной PNG/QOI и выходное имя с расширением .png либо .qoi.

  **Call shape [`qoi_write`](../../docs/core_catalog/bindings/image.lm2#L73850):**

  ```lm2
  image\qoi\qoi_write(input_filename input_data input_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qoi.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-595)

  Source: [qoi.h:245](https://github.com/phoboslab/qoi/blob/ffb2d2cb74a1de60819b21b939f7209aa53e91c1/qoi.h#L245) · [qoi.h:252](https://github.com/phoboslab/qoi/blob/ffb2d2cb74a1de60819b21b939f7209aa53e91c1/qoi.h#L252)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_qoi.md#method-capi_fcd773a6b86139d2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QOI (image format)](https://en.wikipedia.org/wiki/QOI_%28image_format%29) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Repository: qoi: qoi_write](https://github.com/phoboslab/qoi/blob/ffb2d2cb74a1de60819b21b939f7209aa53e91c1/qoi.h#L252)

- [`image\stbi_flip_vertically_on_write`](../../docs/core_catalog/bindings/image.lm2#L77289)

  **Call shape [`stbi_flip_vertically_on_write`](../../docs/core_catalog/bindings/image.lm2#L77289):**

  ```lm2
  image\stb\stbi_flip_vertically_on_write(input_flip_boolean)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_write.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-296)

  Source: [stb_image_write.h:227](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L227) · [stb_image_write.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_write.h#L227)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_07b5de06ebbabf2a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbi_write_bmp`](../../docs/core_catalog/bindings/image.lm2#L77481)

  **Call shape [`stbi_write_bmp`](../../docs/core_catalog/bindings/image.lm2#L77481):**

  ```lm2
  image\stb\stbi_write_bmp(input_filename input_w input_h input_comp input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_write.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-624)

  Source: [stb_image_write.h:199](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L199)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_e7dac00cd0de75cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbi_write_bmp_strided`](../../docs/core_catalog/bindings/image.lm2#L77530)

  **Call shape [`stbi_write_bmp_strided`](../../docs/core_catalog/bindings/image.lm2#L77530):**

  ```lm2
  image\stb\stbi_write_bmp_strided(input_filename input_w input_h input_comp input_data input_stride_in_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_write.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-613)

  Source: [stb_image_write.h:204](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L204)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_fe87935f800455ea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbi_write_bmp_strided_to_func`](../../docs/core_catalog/bindings/image.lm2#L78845)

  **Call shape [`stbi_write_bmp_strided_to_func`](../../docs/core_catalog/bindings/image.lm2#L78845):**

  ```lm2
  image\stb\stbi_write_bmp_strided_to_func(input_func input_context input_w input_h input_comp input_data input_stride_in_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_write.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-599)

  Source: [stb_image_write.h:222](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L222)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_196ddfa85b99d7ce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbi_write_bmp_to_func`](../../docs/core_catalog/bindings/image.lm2#L78791)

  **Call shape [`stbi_write_bmp_to_func`](../../docs/core_catalog/bindings/image.lm2#L78791):**

  ```lm2
  image\stb\stbi_write_bmp_to_func(input_func input_context input_w input_h input_comp input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_write.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-607)

  Source: [stb_image_write.h:217](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L217)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_135b6d9467943518).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbi_write_hdr`](../../docs/core_catalog/bindings/image.lm2#L77443)

  **Call shape [`stbi_write_hdr`](../../docs/core_catalog/bindings/image.lm2#L77443):**

  ```lm2
  image\stb\stbi_write_hdr(input_filename input_w input_h input_comp input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_write.h:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-972)

  Source: [stb_image_write.h:201](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L201)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_3abea94ea4efe8b4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbi_write_hdr_strided`](../../docs/core_catalog/bindings/image.lm2#L77463)

  **Call shape [`stbi_write_hdr_strided`](../../docs/core_catalog/bindings/image.lm2#L77463):**

  ```lm2
  image\stb\stbi_write_hdr_strided(input_filename input_w input_h input_comp input_data input_stride_in_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_write.h:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-961)

  Source: [stb_image_write.h:206](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L206)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_2150fc436d2c35e5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbi_write_hdr_strided_to_func`](../../docs/core_catalog/bindings/image.lm2#L78771)

  **Call shape [`stbi_write_hdr_strided_to_func`](../../docs/core_catalog/bindings/image.lm2#L78771):**

  ```lm2
  image\stb\stbi_write_hdr_strided_to_func(input_func input_context input_w input_h input_comp input_data input_stride_in_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_write.h:946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-946)

  Source: [stb_image_write.h:224](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L224)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_168e7d846adbfff3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbi_write_hdr_to_func`](../../docs/core_catalog/bindings/image.lm2#L78749)

  **Call shape [`stbi_write_hdr_to_func`](../../docs/core_catalog/bindings/image.lm2#L78749):**

  ```lm2
  image\stb\stbi_write_hdr_to_func(input_func input_context input_w input_h input_comp input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_write.h:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-954)

  Source: [stb_image_write.h:219](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L219)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_10df3bd1855df4b9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbi_write_jpg`](../../docs/core_catalog/bindings/image.lm2#L77510)

  **Call shape [`stbi_write_jpg`](../../docs/core_catalog/bindings/image.lm2#L77510):**

  ```lm2
  image\stb\stbi_write_jpg(input_filename input_x input_y input_comp input_data input_quality)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_write.h:1825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-1825)

  Source: [stb_image_write.h:202](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L202) · [stb_image_write.h:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_write.h#L202)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_4ce20466e35d80b5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbi_write_jpg_strided`](../../docs/core_catalog/bindings/image.lm2#L77572)

  **Call shape [`stbi_write_jpg_strided`](../../docs/core_catalog/bindings/image.lm2#L77572):**

  ```lm2
  image\stb\stbi_write_jpg_strided(input_filename input_x input_y input_comp input_data input_stride_in_bytes input_quality)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_write.h:1814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-1814)

  Source: [stb_image_write.h:207](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L207) · [stb_image_write.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_write.h#L207)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_51941b5f51f8bb98).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbi_write_jpg_strided_to_func`](../../docs/core_catalog/bindings/image.lm2#L78891)

  **Call shape [`stbi_write_jpg_strided_to_func`](../../docs/core_catalog/bindings/image.lm2#L78891):**

  ```lm2
  image\stb\stbi_write_jpg_strided_to_func(input_func input_context input_x input_y input_comp input_data input_stride_in_bytes input_quality)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_write.h:1800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-1800)

  Source: [stb_image_write.h:225](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L225) · [stb_image_write.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_write.h#L225)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_a74df54f1ea5e88f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbi_write_jpg_to_func`](../../docs/core_catalog/bindings/image.lm2#L78823)

  **Call shape [`stbi_write_jpg_to_func`](../../docs/core_catalog/bindings/image.lm2#L78823):**

  ```lm2
  image\stb\stbi_write_jpg_to_func(input_func input_context input_x input_y input_comp input_data input_quality)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_write.h:1808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-1808)

  Source: [stb_image_write.h:220](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L220) · [stb_image_write.h:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_write.h#L220)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_0882fbcc24af6f94).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbi_write_png`](../../docs/core_catalog/bindings/image.lm2#L77540)

  **Call shape [`stbi_write_png`](../../docs/core_catalog/bindings/image.lm2#L77540):**

  ```lm2
  image\stb\stbi_write_png(input_filename input_w input_h input_comp input_data input_stride_in_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_write.h:1403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-1403)

  Source: [stb_image_write.h:198](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L198)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_76cc157f49b4c6ed).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbi_write_png_to_func`](../../docs/core_catalog/bindings/image.lm2#L78856)

  **Call shape [`stbi_write_png_to_func`](../../docs/core_catalog/bindings/image.lm2#L78856):**

  ```lm2
  image\stb\stbi_write_png_to_func(input_func input_context input_w input_h input_comp input_data input_stride_in_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_write.h:1419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-1419)

  Source: [stb_image_write.h:216](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L216)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_cd058da881dd03c8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbi_write_tga`](../../docs/core_catalog/bindings/image.lm2#L77490)

  **Call shape [`stbi_write_tga`](../../docs/core_catalog/bindings/image.lm2#L77490):**

  ```lm2
  image\stb\stbi_write_tga(input_filename input_w input_h input_comp input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_write.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-737)

  Source: [stb_image_write.h:200](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L200)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_0148f501eb511ee9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbi_write_tga_strided`](../../docs/core_catalog/bindings/image.lm2#L77550)

  **Call shape [`stbi_write_tga_strided`](../../docs/core_catalog/bindings/image.lm2#L77550):**

  ```lm2
  image\stb\stbi_write_tga_strided(input_filename input_w input_h input_comp input_data input_stride_in_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_write.h:726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-726)

  Source: [stb_image_write.h:205](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L205)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_2f0fb5a827958057).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbi_write_tga_strided_to_func`](../../docs/core_catalog/bindings/image.lm2#L78867)

  **Call shape [`stbi_write_tga_strided_to_func`](../../docs/core_catalog/bindings/image.lm2#L78867):**

  ```lm2
  image\stb\stbi_write_tga_strided_to_func(input_func input_context input_w input_h input_comp input_data input_stride_in_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_write.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-712)

  Source: [stb_image_write.h:223](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L223)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_4ab832acd61d92df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbi_write_tga_to_func`](../../docs/core_catalog/bindings/image.lm2#L78801)

  **Call shape [`stbi_write_tga_to_func`](../../docs/core_catalog/bindings/image.lm2#L78801):**

  ```lm2
  image\stb\stbi_write_tga_to_func(input_func input_context input_w input_h input_comp input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_write.h:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-720)

  Source: [stb_image_write.h:218](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L218)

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

- [`image\WebPBlendAlpha`](../../docs/core_catalog/bindings/image.lm2#L70454)

  Remove the transparency information (if present) by blending the color with the background color 'background_rgb' (specified as 24bit RGB triplet). After this call, all alpha values are reset to 0xff.

  **Call shape [`WebPBlendAlpha`](../../docs/core_catalog/bindings/image.lm2#L70454):**

  ```lm2
  image\libwebp\WebPBlendAlpha(input_picture input_background_rgb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [picture_tools_enc.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_tools_enc.c&lang=en#line-198)

  Source: [encode.h:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L533) · [encode.h:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L536)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_9f8553d3d6c17151).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPCleanupTransparentArea`](../../docs/core_catalog/bindings/image.lm2#L71403)

  Helper function: given a width x height plane of RGBA or YUV(A) samples clean-up or smoothen the YUV or RGB samples under fully transparent area, to help compressibility (no guarantee, though).

  **Call shape [`WebPCleanupTransparentArea`](../../docs/core_catalog/bindings/image.lm2#L71403):**

  ```lm2
  image\libwebp\WebPCleanupTransparentArea(input_picture)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [picture_tools_enc.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_tools_enc.c&lang=en#line-104)

  Source: [encode.h:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L523) · [encode.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L526)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_0660ce97ef65a01f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureARGBToYUVA`](../../docs/core_catalog/bindings/image.lm2#L70288)

  Converts picture->argb data to the YUV420A format. The 'colorspace' parameter is deprecated and should be equal to WEBP_YUV420. Upon return, picture->use_argb is set to false. The presence of real non-opaque transparent values is detected, and 'colorspace' will be adjusted accordingly. Note that this method is lossy. Returns false in case of error.

  **Call shape [`WebPPictureARGBToYUVA`](../../docs/core_catalog/bindings/image.lm2#L70288):**

  ```lm2
  image\libwebp\WebPPictureARGBToYUVA(input_picture input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [picture_csp_enc.c:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-657)

  Source: [encode.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L490) · [encode.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L496)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_3855bbfb12460cb1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureARGBToYUVADithered`](../../docs/core_catalog/bindings/image.lm2#L70304)

  Same as WebPPictureARGBToYUVA(), but the conversion is done using pseudo-random dithering with a strength 'dithering' between 0.0 (no dithering) and 1.0 (maximum dithering). This is useful for photographic picture.

  **Call shape [`WebPPictureARGBToYUVADithered`](../../docs/core_catalog/bindings/image.lm2#L70304):**

  ```lm2
  image\libwebp\WebPPictureARGBToYUVADithered(input_picture input_colorspace input_dithering)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [picture_csp_enc.c:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-652)

  Source: [encode.h:499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L499) · [encode.h:503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L503)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_efc7ce8b34c5de44).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureDistortion`](../../docs/core_catalog/bindings/image.lm2#L70984)

  Compute PSNR, SSIM or LSIM distortion metric between two pictures. Results are in dB, stored in result[] in the B/G/R/A/All order. The distortion is always performed using ARGB samples. Hence if the input is YUV(A), the picture will be internally converted to ARGB (just for the measurement). Warning: this function is rather CPU-intensive.

  **Call shape [`WebPPictureDistortion`](../../docs/core_catalog/bindings/image.lm2#L70984):**

  ```lm2
  image\libwebp\WebPPictureDistortion(input_src input_ref input_metric_type input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [picture_psnr_enc.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_psnr_enc.c&lang=en#line-180) · [picture_psnr_enc.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_psnr_enc.c&lang=en#line-248)

  Source: [encode.h:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L419) · [encode.h:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L424)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_2e616f07a958eee0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureFree`](../../docs/core_catalog/bindings/image.lm2#L71411)

  Release the memory allocated by WebPPictureAlloc() or WebPPictureImport*(). Note that this function does _not_ free the memory used by the 'picture' object itself. Besides memory (which is reclaimed) all other fields of 'picture' are preserved.

  **Call shape [`WebPPictureFree`](../../docs/core_catalog/bindings/image.lm2#L71411):**

  ```lm2
  image\libwebp\WebPPictureFree(input_picture)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [picture_enc.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-180)

  Source: [encode.h:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L392) · [encode.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L397)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_d68dbbff80857238).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureHasTransparency`](../../docs/core_catalog/bindings/image.lm2#L71481)

  Scan the picture 'picture' for the presence of non fully opaque alpha values. Returns true in such case. Otherwise returns false (indicating that the alpha plane can be ignored altogether e.g.).

  **Call shape [`WebPPictureHasTransparency`](../../docs/core_catalog/bindings/image.lm2#L71481):**

  ```lm2
  image\libwebp\WebPPictureHasTransparency(input_picture)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [picture_csp_enc.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-72)

  Source: [picture_csp_enc.c:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/enc/picture_csp_enc.c#L71) · [encode.h:528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L528)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_82525eb4e2140649).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureIsView`](../../docs/core_catalog/bindings/image.lm2#L71487)

  Returns true if the 'picture' is actually a view and therefore does not own the memory for pixels.

  **Call shape [`WebPPictureIsView`](../../docs/core_catalog/bindings/image.lm2#L71487):**

  ```lm2
  image\libwebp\WebPPictureIsView(input_picture)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [picture_rescale_enc.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=en#line-90)

  Source: [encode.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L455) · [encode.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L457)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_b0d4e07f72c1625e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureSharpARGBToYUVA`](../../docs/core_catalog/bindings/image.lm2#L71378)

  Performs 'sharp' RGBA->YUVA420 downsampling and colorspace conversion Downsampling is handled with extra care in case of color clipping. This method is roughly 2x slower than WebPPictureARGBToYUVA() but produces better and sharper YUV representation. Returns false in case of error.

  **Call shape [`WebPPictureSharpARGBToYUVA`](../../docs/core_catalog/bindings/image.lm2#L71378):**

  ```lm2
  image\libwebp\WebPPictureSharpARGBToYUVA(input_picture)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [picture_csp_enc.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-661)

  Source: [encode.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L506) · [encode.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L511)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_fadabf15267dc761).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureSmartARGBToYUVA`](../../docs/core_catalog/bindings/image.lm2#L71384)

  kept for backward compatibility:

  **Call shape [`WebPPictureSmartARGBToYUVA`](../../docs/core_catalog/bindings/image.lm2#L71384):**

  ```lm2
  image\libwebp\WebPPictureSmartARGBToYUVA(input_picture)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [picture_csp_enc.c:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-665)

  Source: [picture_csp_enc.c:664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/enc/picture_csp_enc.c#L664) · [encode.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L512)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_6dde8040c7426fc4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureYUVAToARGB`](../../docs/core_catalog/bindings/image.lm2#L71393)

  Converts picture->yuv to picture->argb and sets picture->use_argb to true. The input format must be YUV_420 or YUV_420A. The conversion from YUV420 to ARGB incurs a small loss too. Note that the use of this colorspace is discouraged if one has access to the raw ARGB samples, since using YUV420 is comparatively lossy. Returns false in case of error.

  **Call shape [`WebPPictureYUVAToARGB`](../../docs/core_catalog/bindings/image.lm2#L71393):**

  ```lm2
  image\libwebp\WebPPictureYUVAToARGB(input_picture)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [picture_csp_enc.c:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-672)

  Source: [picture_csp_enc.c:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/enc/picture_csp_enc.c#L669) · [encode.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L515)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_d49fe368a3e3a503).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPlaneDistortion`](../../docs/core_catalog/bindings/image.lm2#L69486)

  Compute the single distortion for packed planes of samples. 'src' will be compared to 'ref', and the raw distortion stored into '*distortion'. The refined metric (log(MSE), log(1 - ssim),...' will be stored in '*result'. 'x_step' is the horizontal stride (in bytes) between samples. 'src/ref_stride' is the byte distance between rows. Returns false in case of error (bad parameter, memory allocation error, ...).

  **Call shape [`WebPPlaneDistortion`](../../docs/core_catalog/bindings/image.lm2#L69486):**

  ```lm2
  image\libwebp\WebPPlaneDistortion(input_src input_src_stride input_ref input_ref_stride input_width input_height input_x_step input_type input_distortion input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [picture_psnr_enc.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_psnr_enc.c&lang=en#line-133) · [picture_psnr_enc.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_psnr_enc.c&lang=en#line-230)

  Source: [encode.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L406) · [encode.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L413)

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

- [`image\lodepng_deflate`](../../docs/core_catalog/bindings/image.lm2#L72326)

  Compress a buffer with deflate. See RFC 1951. Out buffer must be freed after use.

  **Call shape [`lodepng_deflate`](../../docs/core_catalog/bindings/image.lm2#L72326):**

  ```lm2
  image\lodepng\lodepng_deflate(input_out input_outsize input_in input_insize input_settings)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:2101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2101)

  Source: [lodepng.h:1159](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1159) · [lodepng.h:1160](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1160)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_b7e11434f67873aa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_deflate](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1160)

- [`image\lodepng_huffman_code_lengths`](../../docs/core_catalog/bindings/image.lm2#L72649)

  Find length-limited Huffman code for given frequencies. This function is in the public interface only for tests, it's used internally by lodepng_deflate.

  **Call shape [`lodepng_huffman_code_lengths`](../../docs/core_catalog/bindings/image.lm2#L72649):**

  ```lm2
  image\lodepng\lodepng_huffman_code_lengths(input_lengths input_frequencies input_numcodes input_maxbitlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-934)

  Source: [lodepng.h:1152](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1152) · [lodepng.h:1156](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1156)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_2b3eeeea8f4cc6d0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_huffman_code_lengths](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1156)

<a id="family-encoding-paths"></a>
### Filename preparation

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `input` | Input wchar_t string. |
| `buffer`, `bufferlen` | UTF-8 output buffer and byte capacity. |

- [`image\stbiw_convert_wchar_to_utf8`](../../docs/core_catalog/bindings/image.lm2#L78280)

  **Call shape [`stbiw_convert_wchar_to_utf8`](../../docs/core_catalog/bindings/image.lm2#L78280):**

  ```lm2
  image\stb\stbiw_convert_wchar_to_utf8(input_buffer input_bufferlen input_input)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_write.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-338)

  Source: [stb_image_write.h:210](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L210) · [stb_image_write.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_write.h#L210)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_75c40c0af4d9dd45).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

[All operator groups](../operators.en.md) · [Images](image.en.md)
