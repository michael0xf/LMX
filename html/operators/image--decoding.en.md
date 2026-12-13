# Decoding and reading

Decoding and reading — the cute_png, gifdec, LibNSBMP, LibNSGIF, libspng, libwebp, LodePNG, NanoJPEG, QOI, SDL 3, stb and TJpgDec libraries.

[All operator groups](../operators.en.md) · [Images](image.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_stb.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L76410) | Image loading and processing, fonts, geometry and utility containers. |
| cute_png | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2282) | PNG processing and DEFLATE decompression. |
| gifdec | [Help](../../docs/core_catalog/bindings/graphics_gifdec.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_gifdec.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2553) | Decode GIF frames and compose RGB canvases using a live GIF decoder and its active palette. |
| libspng | [Help](../../docs/core_catalog/bindings/graphics_libspng.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_libspng.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L67077) | Decode and encode PNG data with explicit contexts and checked output sizes. |
| LodePNG | [Help](../../docs/core_catalog/bindings/graphics_lodepng.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_lodepng.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L71151) | LodePNG handles PNG compression, decompression and explicit input/output color modes. |
| NanoJPEG | [Help](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_nanojpeg.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L72503) | Decode baseline JPEG images into library-owned buffers; the retained decoder keeps one global image state. |
| QOI | [Help](../../docs/core_catalog/bindings/graphics_qoi.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_qoi.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L73146) | Encode and decode Quite OK Image data; successful decoding returns an owned pixel buffer. |
| TJpgDec | [Help](../../docs/core_catalog/bindings/graphics_tjpgdec.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_tjpgdec.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L82525) | Decode baseline JPEG through a synchronous stream callback and caller-provided work pool. |
| libwebp | [Help](../../docs/core_catalog/bindings/media_libwebp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_libwebp.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L68125) | WebP encoding and decoding, color conversion and animation containers. |
| LibNSBMP | [Help](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L66589) | Analyze BMP and ICO data, select the closest icon size and decode through caller-supplied bitmap callbacks. |
| LibNSGIF | [Help](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.help.lm2) · [Example](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L66769) | Scan and decode animated GIF data, distinguishing global palettes from per-frame palettes. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L74238) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-decoding"></a>
## Decoding and reading

A decoder turns compressed bytes into pixels. Read the dimensions and format, then supply output storage or obtain it from the decoder. Streaming forms continue as more input arrives.

<a id="family-decoding-decoder"></a>
### Decoder setup and result information

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `dec`, `idec`, `dec_options`, `info`, `features` | Decoder state, settings or output image description. Init prepares settings; Decode uses prepared state. |
| `data`, `data_size`, `buffer`, `len`, `ibuffer`, `ilen` | Encoded input bytes and length. For spng_decode_image/row, len is output capacity; spng_decoded_image_size writes the required size there. |
| `outlen`, `obuffer`, `olen`, `u`, `v`, `a` | Decoded result: supplied storage or an output pointer to allocated memory. Into/New *_size and olen bounds supplied storage in bytes; outsize/outlen returns allocated result size. |
| `width`, `height` | Pixel width/height: information queries and decoding fill them; cp_load_blank takes desired blank-image dimensions. |
| `stride`, `uv_stride`, `a_stride` | Byte row stride of pixels or a plane. GetRGB/GetYUV returns stride with decoded-data addresses; Into/New takes supplied-storage stride. |
| `initial_size`, `parse_header` | Initial allocation capacity and whether a zlib header is present. |
| `last_y` | Number of decoded rows currently available in the output buffer. |
| `webp_data` | Input WebP-animation byte-array description. |
| `arg1`, `arg2`, `arg3`, `arg4` | WebPAnimDecoderNewInternal takes WebP data, options and ABI version. WebPGetFeaturesInternal takes input bytes, byte count, output features and ABI version, in arg1…arg4 order. |

- [`image\WebPAnimDecoderDelete`](../../docs/core_catalog/bindings/image.lm2#L70466)

  Deletes the WebPAnimDecoder object. Parameters: dec - (in/out) decoder instance to be deleted

  **Call shape [`WebPAnimDecoderDelete`](../../docs/core_catalog/bindings/image.lm2#L70466):**

  ```lm2
  image\libwebp\WebPAnimDecoderDelete(input_dec)
  ```

  **C implementation:** [anim_decode.c:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=en#line-473)

  Source: [demux.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-360) · [LMX adapter: image.lm2:70461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70461) · [demux.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-363) · [LMX adapter: image.lm2:70461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70461)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_66075bf45dd6b172).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPAnimDecoderGetInfo`](../../docs/core_catalog/bindings/image.lm2#L69861)

  Get global information about the animation. Parameters: dec - (in) decoder instance to get information from. info - (out) global information fetched from the animation.

  **Result:** True on success.

  **Call shape [`WebPAnimDecoderGetInfo`](../../docs/core_catalog/bindings/image.lm2#L69861):**

  ```lm2
  image\libwebp\WebPAnimDecoderGetInfo(input_dec input_info)
  ```

  <a id="worked-capi_02dde58c9e069586"></a>
  **LMX example · `WebPAnimDecoderGetInfo`**

  Collect the inputs of `WebPAnimDecoderGetInfo` in one method description.

  ```lm2
  ReadWebPAnimDecoderGetInfo:
      const: @image\libwebp\WebPAnimDecoder: dec
      @image\libwebp\WebPAnimInfo: info
      return: image\libwebp\WEBP_NODISCARD_int
      run:
          return: image\libwebp\WebPAnimDecoderGetInfo(dec info)
  ```

  Calling `run` yields a `WEBP_NODISCARD_int` value that another method of the same input type can receive.

  **C implementation:** [anim_decode.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=en#line-153)

  Source: [demux.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-307) · [LMX adapter: image.lm2:69851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69851) · [demux.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-313) · [LMX adapter: image.lm2:69851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69851)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_02dde58c9e069586).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPAnimDecoderNew`](../../docs/core_catalog/bindings/image.lm2#L69995)

  Creates and initializes a WebPAnimDecoder object. Parameters: webp_data - (in) WebP bitstream. This should remain unchanged during the lifetime of the output WebPAnimDecoder object. dec_options - (in) decoding options. Can be passed NULL to choose reasonable defaults (in particular, color mode MODE_RGBA will be picked).

  **Result:** A pointer to the newly created WebPAnimDecoder object, or NULL in case of
  parsing error, invalid option or memory error.

  **Call shape [`WebPAnimDecoderNew`](../../docs/core_catalog/bindings/image.lm2#L69995):**

  ```lm2
  image\libwebp\WebPAnimDecoderNew(input_webp_data input_dec_options)
  ```

  **Implementation in header:** [demux.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-291) · [LMX adapter: image.lm2:69981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69981)

  Source: [demux.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-281) · [LMX adapter: image.lm2:69981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69981) · [demux.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-291) · [LMX adapter: image.lm2:69981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69981)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_95db820e57ddacec).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPAnimDecoderNewInternal`](../../docs/core_catalog/bindings/image.lm2#L70011)

  Internal, version-checked, entry point.

  **Call shape [`WebPAnimDecoderNewInternal`](../../docs/core_catalog/bindings/image.lm2#L70011):**

  ```lm2
  image\libwebp\WebPAnimDecoderNewInternal(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [anim_decode.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=en#line-99)

  Source: [demux.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-277) · [LMX adapter: image.lm2:70000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70000) · [demux.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-278) · [LMX adapter: image.lm2:70000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70000)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_e22a86c2433a1f0e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPAnimDecoderReset`](../../docs/core_catalog/bindings/image.lm2#L70474)

  Resets the WebPAnimDecoder object, so that next call to WebPAnimDecoderGetNext() will restart decoding from 1st frame. This would be helpful when all frames need to be decoded multiple times (e.g. info.loop_count times) without destroying and recreating the 'dec' object. Parameters: dec - (in/out) decoder instance to be reset

  **Call shape [`WebPAnimDecoderReset`](../../docs/core_catalog/bindings/image.lm2#L70474):**

  ```lm2
  image\libwebp\WebPAnimDecoderReset(input_dec)
  ```

  **C implementation:** [anim_decode.c:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=en#line-458)

  Source: [demux.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-341) · [LMX adapter: image.lm2:70461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70461) · [demux.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-347) · [LMX adapter: image.lm2:70461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70461)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_98afffb434fd0f73).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPGetFeatures`](../../docs/core_catalog/bindings/image.lm2#L68838)

  Retrieve features from the bitstream. The *features structure is filled with information gathered from the bitstream. Returns VP8_STATUS_OK when the features are successfully retrieved. Returns VP8_STATUS_NOT_ENOUGH_DATA when more data is needed to retrieve the features from headers. Returns error in other cases.

  **Upstream usage excerpt:**

  ```c
  static WebPInfoStatus ProcessImageChunk(const ChunkData* const chunk_data,
                                          WebPInfo* const webp_info) {
    const uint8_t* data = chunk_data->payload - CHUNK_HEADER_SIZE;
    WebPBitstreamFeatures features;
    const VP8StatusCode vp8_status =
        WebPGetFeatures(data, chunk_data->size, &features);
    if (vp8_status != VP8_STATUS_OK) {
      LOG_ERROR("VP8/VP8L bitstream error.");
      return WEBP_INFO_BITSTREAM_ERROR;
    }
    if (!webp_info->quiet) {
      assert(features.format >= 0 && features.format <= 2);
      printf("  Width: %d\n  Height: %d\n  Alpha: %d\n  Animation: %d\n"
  ```

  Specify the WebP images and output filenames as command arguments. Example license — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Call shape [`WebPGetFeatures`](../../docs/core_catalog/bindings/image.lm2#L68838):**

  ```lm2
  image\libwebp\WebPGetFeatures(input_data input_data_size input_features)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Retrieve features from the bitstream. The *features structure is filled with information gathered from the bitstream. Returns VP8_STATUS_OK when the features are successfully retrieved. Returns VP8_STATUS_NOT_ENOUGH_DATA when more data is needed to retrieve the features from headers. Returns error in other cases.

  Note: The following chunk sequences (before the raw VP8/VP8L data) are considered valid by this function: RIFF + VP8(L) RIFF + VP8X + (optional chunks) + VP8(L) ALPH + VP8 <-- Not a valid WebP format: only allowed for internal purpose. VP8(L) <-- Not a valid WebP format: only allowed for internal purpose.

  </details>

  **Implementation in header:** [decode.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-440) · [LMX adapter: image.lm2:68824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68824)

  Source: [decode.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-429) · [LMX adapter: image.lm2:68824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68824) · [decode.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-440) · [LMX adapter: image.lm2:68824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68824)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_c741ecf142d92c30).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPGetFeaturesInternal`](../../docs/core_catalog/bindings/image.lm2#L68856)

  Internal, version-checked, entry point

  **Call shape [`WebPGetFeaturesInternal`](../../docs/core_catalog/bindings/image.lm2#L68856):**

  ```lm2
  image\libwebp\WebPGetFeaturesInternal(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [webp_dec.c:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-810)

  Source: [decode.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-425) · [LMX adapter: image.lm2:68843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68843) · [decode.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-426) · [LMX adapter: image.lm2:68843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68843)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_16104e47d61a86fa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPGetInfo`](../../docs/core_catalog/bindings/image.lm2#L68926)

  Retrieve basic header information: width, height. This function will also validate the header, returning true on success, false otherwise. '*width' and '*height' are only valid on successful return. Pointers 'width' and 'height' can be passed NULL if deemed irrelevant.

  **Call shape [`WebPGetInfo`](../../docs/core_catalog/bindings/image.lm2#L68926):**

  ```lm2
  image\libwebp\WebPGetInfo(input_data input_data_size input_width input_height)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Retrieve basic header information: width, height. This function will also validate the header, returning true on success, false otherwise. '*width' and '*height' are only valid on successful return. Pointers 'width' and 'height' can be passed NULL if deemed irrelevant.

  Note: The following chunk sequences (before the raw VP8/VP8L data) are considered valid by this function: RIFF + VP8(L) RIFF + VP8X + (optional chunks) + VP8(L) ALPH + VP8 <-- Not a valid WebP format: only allowed for internal purpose. VP8(L) <-- Not a valid WebP format: only allowed for internal purpose.

  ------------------------------------------------------------------------------
  WebPGetInfo()

  </details>

  **C implementation:** [webp_dec.c:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-718)

  Source: [webp_dec.c:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-715) · [decode.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-43) · [LMX adapter: image.lm2:68911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68911)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_7c1bbc2db18b2bae).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPIDecGetRGB`](../../docs/core_catalog/bindings/image.lm2#L70088)

  Returns the RGB/A image decoded so far. Returns NULL if output params are not initialized yet. The RGB/A output type corresponds to the colorspace specified during call to WebPINewDecoder() or WebPINewRGB(). *last_y is the index of last decoded row in raster scan order. Some pointers (*last_y, *width etc.) can be NULL if corresponding information is not needed. The values in these pointers are only valid on successful (non-NULL) return.

  **Call shape [`WebPIDecGetRGB`](../../docs/core_catalog/bindings/image.lm2#L70088):**

  ```lm2
  image\libwebp\WebPIDecGetRGB(input_idec input_last_y input_width input_height input_stride)
  ```

  **C implementation:** [idec_dec.c:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=en#line-877)

  Source: [decode.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-344) · [LMX adapter: image.lm2:70071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70071) · [decode.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-351) · [LMX adapter: image.lm2:70071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70071)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_c2c085d0415ee669).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPIDecGetYUV`](../../docs/core_catalog/bindings/image.lm2#L70165)

  Deprecated alpha-less version of WebPIDecGetYUVA(): it will ignore the alpha information (if present). Kept for backward compatibility.

  **Call shape [`WebPIDecGetYUV`](../../docs/core_catalog/bindings/image.lm2#L70165):**

  ```lm2
  image\libwebp\WebPIDecGetYUV(input_idec input_last_y input_u input_v input_width input_height input_stride input_uv_stride)
  ```

  **Implementation in header:** [decode.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-365) · [LMX adapter: image.lm2:70144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70144)

  Source: [decode.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-363) · [LMX adapter: image.lm2:70144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70144) · [decode.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-365) · [LMX adapter: image.lm2:70144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70144)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_b2d698f8b40eca13).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPIDecGetYUVA`](../../docs/core_catalog/bindings/image.lm2#L70139)

  Same as above function to get a YUVA image. Returns pointer to the luma plane or NULL in case of error. If there is no alpha information the alpha pointer '*a' will be returned NULL.

  **Call shape [`WebPIDecGetYUVA`](../../docs/core_catalog/bindings/image.lm2#L70139):**

  ```lm2
  image\libwebp\WebPIDecGetYUVA(input_idec input_last_y input_u input_v input_a input_width input_height input_stride input_uv_stride input_a_stride)
  ```

  **C implementation:** [idec_dec.c:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=en#line-893)

  Source: [decode.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-355) · [LMX adapter: image.lm2:70114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70114) · [decode.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-358) · [LMX adapter: image.lm2:70114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70114)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_40d124326ab6c82f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\stbi_zlib_decode_malloc_guesssize_headerflag`](../../docs/core_catalog/bindings/image.lm2#L76934)

  **Call shape [`stbi_zlib_decode_malloc_guesssize_headerflag`](../../docs/core_catalog/bindings/image.lm2#L76934):**

  ```lm2
  image\stb\stbi_zlib_decode_malloc_guesssize_headerflag(input_buffer input_len input_initial_size input_outlen input_parse_header)
  ```

  **Implementation in header:** [stb_image.h:4621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-4621) · [LMX adapter: image.lm2:76921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76921)

  Source: [stb_image.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-594) · [LMX adapter: image.lm2:76921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76921) · [stb_image.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-594) · [LMX adapter: image.lm2:76921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76921)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_c66a0c5218e9642b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:594 (stb: stbi_zlib_decode_malloc_guesssize_headerflag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-594) · [LMX adapter: image.lm2:76921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76921)

- [`image\stbi_zlib_decode_noheader_buffer`](../../docs/core_catalog/bindings/image.lm2#L77586)

  **Call shape [`stbi_zlib_decode_noheader_buffer`](../../docs/core_catalog/bindings/image.lm2#L77586):**

  ```lm2
  image\stb\stbi_zlib_decode_noheader_buffer(input_obuffer input_olen input_ibuffer input_ilen)
  ```

  **Implementation in header:** [stb_image.h:4664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-4664) · [LMX adapter: image.lm2:77567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77567)

  Source: [stb_image.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-599) · [LMX adapter: image.lm2:77567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77567) · [stb_image.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-599) · [LMX adapter: image.lm2:77567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77567)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_8762bef6a229dccd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:599 (stb: stbi_zlib_decode_noheader_buffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-599) · [LMX adapter: image.lm2:77567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77567)

- [`image\stbi_zlib_decode_noheader_malloc`](../../docs/core_catalog/bindings/image.lm2#L76955)

  **Call shape [`stbi_zlib_decode_noheader_malloc`](../../docs/core_catalog/bindings/image.lm2#L76955):**

  ```lm2
  image\stb\stbi_zlib_decode_noheader_malloc(input_buffer input_len input_outlen)
  ```

  Source: [stb_image.h:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-598) · [LMX adapter: image.lm2:76939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76939) · [stb_image.h:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-598) · [LMX adapter: image.lm2:76939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76939)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_c9689ef6f7256d9e).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:598 (stb: stbi_zlib_decode_noheader_malloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-598) · [LMX adapter: image.lm2:76939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76939)

<a id="family-decoding-incremental"></a>
### Frame and incremental decoding

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `output_buffer` | For WebPINewDecoder, a WebPDecBuffer description; for WebPINewRGB, pixel storage with the specified capacity and row stride. |
| `ctx`, `dec`, `idec`, `config` | Decoder state, settings or output image description. Init prepares settings; Decode uses prepared state. |
| `data`, `data_size` | For Append, new bytes; for Update, the entire available stream prefix. data_size is its current length. |
| `buffer`, `len` | For stbi_load_gif_from_memory, GIF bytes and length. WebPInitDecBuffer initializes buffer; spng_decode_row/scanline len is output-row capacity. |
| `buf`, `timestamp` | WebPAnimDecoderGetNext returns the frame address and end-of-frame display time in milliseconds. The decoder owns the buffer. |
| `left`, `top`, `width`, `height` | Output position and dimensions of the decoded region. |
| `x`, `y`, `z`, `delays`, `comp`, `req_comp` | For stbi_load_gif_from_memory: output width, height, frame count and millisecond frame delays; comp reports source channels and req_comp selects output channels. |
| `out`, `output_buffer_size`, `luma`, `luma_size`, `u`, `u_size`, `v`, `v_size`, `a`, `a_size` | Decoded result: supplied storage or an output pointer to allocated memory. Into/New *_size and olen bounds supplied storage in bytes; outsize/outlen returns allocated result size. |
| `csp`, `mode` | Output channel count/layout. stbi channels_in_file/comp returns source-file channels; desired_channels/req_comp requests output channels. bitdepth gives bits per component. |
| `output_stride`, `luma_stride`, `u_stride`, `v_stride`, `a_stride` | Byte row stride of pixels or a plane. GetRGB/GetYUV returns stride with decoded-data addresses; Into/New takes supplied-storage stride. |
| `arg1`, `arg2` | In WebPInitDecBufferInternal/WebPInitDecoderConfigInternal, arg1 receives the buffer/configuration description; arg2 is the decoder ABI version. |

- [`image\WebPAnimDecoderGetNext`](../../docs/core_catalog/bindings/image.lm2#L69274)

  Fetch the next frame from 'dec' based on options supplied to WebPAnimDecoderNew(). This will be a fully reconstructed canvas of size 'canvas_width * 4 * canvas_height', and not just the frame sub-rectangle. The returned buffer 'buf' is valid only until the next call to WebPAnimDecoderGetNext(), WebPAnimDecoderReset() or WebPAnimDecoderDelete(). Parameters: dec - (in/out) decoder instance from which the next frame is to be fetched. buf - (out) decoded frame. timestamp - (out) timestamp of the frame in milliseconds.

  **Result:** False if any of the arguments are NULL, or if there is a parsing or
  decoding error, or if there are no more frames. Otherwise, returns true.

  **Call shape [`WebPAnimDecoderGetNext`](../../docs/core_catalog/bindings/image.lm2#L69274):**

  ```lm2
  image\libwebp\WebPAnimDecoderGetNext(input_dec input_buf input_timestamp)
  ```

  **C implementation:** [anim_decode.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=en#line-331)

  Source: [demux.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-316) · [LMX adapter: image.lm2:69259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69259) · [demux.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-328) · [LMX adapter: image.lm2:69259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69259)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_13a135dceeaaa027).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPAnimDecoderHasMoreFrames`](../../docs/core_catalog/bindings/image.lm2#L70781)

  Check if there are more frames left to decode. Parameters: dec - (in) decoder instance to be checked.

  **Result:** True if 'dec' is not NULL and some frames are yet to be decoded.
  Otherwise, returns false.

  **Call shape [`WebPAnimDecoderHasMoreFrames`](../../docs/core_catalog/bindings/image.lm2#L70781):**

  ```lm2
  image\libwebp\WebPAnimDecoderHasMoreFrames(input_dec)
  ```

  <a id="worked-capi_dfcac8f66bb386c1"></a>
  **LMX example · `WebPAnimDecoderHasMoreFrames`**

  Collect the inputs of `WebPAnimDecoderHasMoreFrames` in one method description.

  ```lm2
  ReadWebPAnimDecoderHasMoreFrames:
      const: @image\libwebp\WebPAnimDecoder: dec
      return: image\libwebp\WEBP_NODISCARD_int
      run:
          return: image\libwebp\WebPAnimDecoderHasMoreFrames(dec)
  ```

  Calling `run` yields a `WEBP_NODISCARD_int` value that another method of the same input type can receive.

  **C implementation:** [anim_decode.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=en#line-453)

  Source: [demux.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-332) · [LMX adapter: image.lm2:70774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70774) · [demux.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-338) · [LMX adapter: image.lm2:70774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70774)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_dfcac8f66bb386c1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPIAppend`](../../docs/core_catalog/bindings/image.lm2#L69460)

  Copies and decodes the next available data. Returns VP8_STATUS_OK when the image is successfully decoded. Returns VP8_STATUS_SUSPENDED when more data is expected. Returns error in other cases.

  **Call shape [`WebPIAppend`](../../docs/core_catalog/bindings/image.lm2#L69460):**

  ```lm2
  image\libwebp\WebPIAppend(input_idec input_data input_data_size)
  ```

  **C implementation:** [idec_dec.c:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=en#line-804)

  Source: [decode.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-330) · [LMX adapter: image.lm2:69449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69449) · [decode.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-333) · [LMX adapter: image.lm2:69449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69449)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_bf53114ed94e0da4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPIDecode`](../../docs/core_catalog/bindings/image.lm2#L68890)

  Instantiate a new incremental decoder object with the requested configuration.

  **Call shape [`WebPIDecode`](../../docs/core_catalog/bindings/image.lm2#L68890):**

  ```lm2
  image\libwebp\WebPIDecode(input_data input_data_size input_config)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Instantiate a new incremental decoder object with the requested configuration. The bitstream can be passed using 'data' and 'data_size' parameter, in which case the features will be parsed and stored into config->input. Otherwise, 'data' can be NULL and no parsing will occur. Note that 'config' can be NULL too, in which case a default configuration is used. If 'config' is not NULL, it must outlive the WebPIDecoder object as some references to its fields will be used. No internal copy of 'config' is made. The return WebPIDecoder object must always be deleted calling WebPIDelete(). Returns NULL in case of error (and config->status will then reflect the error condition, if available).

  </details>

  **C implementation:** [idec_dec.c:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=en#line-665)

  Source: [decode.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-491) · [LMX adapter: image.lm2:68877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68877) · [decode.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-502) · [LMX adapter: image.lm2:68877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68877)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_b7074d203398c28e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPIDecodedArea`](../../docs/core_catalog/bindings/image.lm2#L70109)

  Generic call to retrieve information about the displayable area. If non NULL, the left/right/width/height pointers are filled with the visible rectangular area so far. Returns NULL in case the incremental decoder object is in an invalid state. Otherwise returns the pointer to the internal representation. This structure is read-only, tied to WebPIDecoder's lifespan and should not be modified.

  **Call shape [`WebPIDecodedArea`](../../docs/core_catalog/bindings/image.lm2#L70109):**

  ```lm2
  image\libwebp\WebPIDecodedArea(input_idec input_left input_top input_width input_height)
  ```

  **C implementation:** [idec_dec.c:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=en#line-861)

  Source: [decode.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-372) · [LMX adapter: image.lm2:70092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70092) · [decode.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-378) · [LMX adapter: image.lm2:70092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70092)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_3decc44ce71f3c18).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPIDelete`](../../docs/core_catalog/bindings/image.lm2#L70650)

  Deletes the WebPIDecoder object and associated memory. Must always be called if WebPINewDecoder, WebPINewRGB or WebPINewYUV succeeded.

  **Call shape [`WebPIDelete`](../../docs/core_catalog/bindings/image.lm2#L70650):**

  ```lm2
  image\libwebp\WebPIDelete(input_idec)
  ```

  **C implementation:** [idec_dec.c:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=en#line-693)

  Source: [decode.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-326) · [LMX adapter: image.lm2:70644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70644) · [decode.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-328) · [LMX adapter: image.lm2:70644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70644)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_bce7062b00b5902f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPINewDecoder`](../../docs/core_catalog/bindings/image.lm2#L70617)

  Creates a new incremental decoder with the supplied buffer parameter. This output_buffer can be passed NULL, in which case a default output buffer is used (with MODE_RGB). Otherwise, an internal reference to 'output_buffer' is kept, which means that the lifespan of 'output_buffer' must be larger than that of the returned WebPIDecoder object.

  **Call shape [`WebPINewDecoder`](../../docs/core_catalog/bindings/image.lm2#L70617):**

  ```lm2
  image\libwebp\WebPINewDecoder(input_output_buffer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Creates a new incremental decoder with the supplied buffer parameter. This output_buffer can be passed NULL, in which case a default output buffer is used (with MODE_RGB). Otherwise, an internal reference to 'output_buffer' is kept, which means that the lifespan of 'output_buffer' must be larger than that of the returned WebPIDecoder object.

  The supplied 'output_buffer' content MUST NOT be changed between calls to WebPIAppend() or WebPIUpdate() unless 'output_buffer.is_external_memory' is not set to 0. In such a case, it is allowed to modify the pointers, size and stride of output_buffer.u.RGBA or output_buffer.u.YUVA, provided they remain within valid bounds. All other fields of WebPDecBuffer MUST remain constant between calls.

  Returns NULL if the allocation failed.

  ------------------------------------------------------------------------------
  Public functions

  </details>

  **C implementation:** [idec_dec.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=en#line-661)

  Source: [idec_dec.c:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=en#line-658) · [decode.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-273) · [LMX adapter: image.lm2:70608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70608)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_0c211d5c4434c924).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPINewRGB`](../../docs/core_catalog/bindings/image.lm2#L68636)

  This function allocates and initializes an incremental-decoder object, which will output the RGB/A samples specified by 'csp' into a preallocated buffer 'output_buffer'.

  **Call shape [`WebPINewRGB`](../../docs/core_catalog/bindings/image.lm2#L68636):**

  ```lm2
  image\libwebp\WebPINewRGB(input_csp input_output_buffer input_output_buffer_size input_output_stride)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function allocates and initializes an incremental-decoder object, which will output the RGB/A samples specified by 'csp' into a preallocated buffer 'output_buffer'. The size of this buffer is at least 'output_buffer_size' and the stride (distance in bytes between two scanlines) is specified by 'output_stride'. Additionally, output_buffer can be passed NULL in which case the output buffer will be allocated automatically when the decoding starts. The colorspace 'csp' is taken into account for allocating this buffer. All other parameters are ignored. Returns NULL if the allocation failed, or if some parameters are invalid.

  ------------------------------------------------------------------------------
  Wrapper toward WebPINewDecoder

  </details>

  **C implementation:** [idec_dec.c:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=en#line-715)

  Source: [idec_dec.c:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=en#line-712) · [decode.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-288) · [LMX adapter: image.lm2:68620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68620)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_7ff7f15c485b24fd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPINewYUV`](../../docs/core_catalog/bindings/image.lm2#L70400)

  Deprecated version of the above, without the alpha plane. Kept for backward compatibility.

  **Call shape [`WebPINewYUV`](../../docs/core_catalog/bindings/image.lm2#L70400):**

  ```lm2
  image\libwebp\WebPINewYUV(input_luma input_luma_size input_luma_stride input_u input_u_size input_u_stride input_v input_v_size input_v_stride)
  ```

  **C implementation:** [idec_dec.c:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=en#line-782)

  Source: [decode.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-319) · [LMX adapter: image.lm2:70378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70378) · [decode.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-321) · [LMX adapter: image.lm2:70378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70378)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_0059a7469d5b820e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPINewYUVA`](../../docs/core_catalog/bindings/image.lm2#L70373)

  This function allocates and initializes an incremental-decoder object, which will output the raw luma/chroma samples into a preallocated planes if supplied. The luma plane is specified by its pointer 'luma', its size 'luma_size' and its stride 'luma_stride'. Similarly, the chroma-u plane is specified by the 'u', 'u_size' and 'u_stride' parameters, and the chroma-v plane by 'v' and 'v_size'.

  **Call shape [`WebPINewYUVA`](../../docs/core_catalog/bindings/image.lm2#L70373):**

  ```lm2
  image\libwebp\WebPINewYUVA(input_luma input_luma_size input_luma_stride input_u input_u_size input_u_stride input_v input_v_size input_v_stride input_a input_a_size input_a_stride)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function allocates and initializes an incremental-decoder object, which will output the raw luma/chroma samples into a preallocated planes if supplied. The luma plane is specified by its pointer 'luma', its size 'luma_size' and its stride 'luma_stride'. Similarly, the chroma-u plane is specified by the 'u', 'u_size' and 'u_stride' parameters, and the chroma-v plane by 'v' and 'v_size'.

  And same for the alpha-plane. The 'a' pointer can be pass NULL in case one is not interested in the transparency plane. Conversely, 'luma' can be passed NULL if no preallocated planes are supplied.

  In this case, the output buffer will be automatically allocated (using MODE_YUVA) when decoding starts. All parameters are then ignored. Returns NULL if the allocation failed or if a parameter is invalid.

  </details>

  **C implementation:** [idec_dec.c:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=en#line-739)

  Source: [decode.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-302) · [LMX adapter: image.lm2:70343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70343) · [decode.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-313) · [LMX adapter: image.lm2:70343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70343)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_2cee5b557c32f941).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPIUpdate`](../../docs/core_catalog/bindings/image.lm2#L69470)

  A variant of the above function to be used when data buffer contains partial data from the beginning. In this case data buffer is not copied to the internal memory. Note that the value of the 'data' pointer can change between calls to WebPIUpdate, for instance when the data buffer is resized to fit larger data.

  **Call shape [`WebPIUpdate`](../../docs/core_catalog/bindings/image.lm2#L69470):**

  ```lm2
  image\libwebp\WebPIUpdate(input_idec input_data input_data_size)
  ```

  **C implementation:** [idec_dec.c:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=en#line-825)

  Source: [decode.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-336) · [LMX adapter: image.lm2:69449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69449) · [decode.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-341) · [LMX adapter: image.lm2:69449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69449)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_ef922be3d8759220).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPInitDecBuffer`](../../docs/core_catalog/bindings/image.lm2#L70594)

  Initialize the structure as empty. Must be called before any other use. Returns false in case of version mismatch

  **Call shape [`WebPInitDecBuffer`](../../docs/core_catalog/bindings/image.lm2#L70594):**

  ```lm2
  image\libwebp\WebPInitDecBuffer(input_buffer)
  ```

  **Implementation in header:** [decode.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-224) · [LMX adapter: image.lm2:70587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70587)

  Source: [decode.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-222) · [LMX adapter: image.lm2:70587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70587) · [decode.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-224) · [LMX adapter: image.lm2:70587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70587)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_1b850d7d394cb499).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPInitDecBufferInternal`](../../docs/core_catalog/bindings/image.lm2#L69431)

  Internal, version-checked, entry point

  **Call shape [`WebPInitDecBufferInternal`](../../docs/core_catalog/bindings/image.lm2#L69431):**

  ```lm2
  image\libwebp\WebPInitDecBufferInternal(input_arg1 input_arg2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ------------------------------------------------------------------------------
  constructors / destructors

  </details>

  **C implementation:** [buffer_dec.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fbuffer_dec.c&lang=en#line-233)

  Source: [buffer_dec.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fbuffer_dec.c&lang=en#line-230) · [decode.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-219) · [LMX adapter: image.lm2:69423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69423)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_75c532d2ee127464).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPInitDecoderConfig`](../../docs/core_catalog/bindings/image.lm2#L70629)

  Initialize the configuration as empty. This function must always be called first, unless WebPGetFeatures() is to be called. Returns false in case of mismatched version.

  **Call shape [`WebPInitDecoderConfig`](../../docs/core_catalog/bindings/image.lm2#L70629):**

  ```lm2
  image\libwebp\WebPInitDecoderConfig(input_config)
  ```

  **Implementation in header:** [decode.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-481) · [LMX adapter: image.lm2:70622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70622)

  Source: [decode.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-478) · [LMX adapter: image.lm2:70622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70622) · [decode.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-481) · [LMX adapter: image.lm2:70622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70622)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_f5a5d54ac7373102).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPInitDecoderConfigInternal`](../../docs/core_catalog/bindings/image.lm2#L69444)

  Internal, version-checked, entry point

  **Call shape [`WebPInitDecoderConfigInternal`](../../docs/core_catalog/bindings/image.lm2#L69444):**

  ```lm2
  image\libwebp\WebPInitDecoderConfigInternal(input_arg1 input_arg2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ------------------------------------------------------------------------------
  Advance decoding API

  </details>

  **C implementation:** [webp_dec.c:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-739)

  Source: [webp_dec.c:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-736) · [decode.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-474) · [LMX adapter: image.lm2:69436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69436)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_a70d581cb47c50cf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPIsAlphaMode`](../../docs/core_catalog/bindings/image.lm2#L68204)

  **Call shape [`WebPIsAlphaMode`](../../docs/core_catalog/bindings/image.lm2#L68204):**

  ```lm2
  image\libwebp\WebPIsAlphaMode(input_mode)
  ```

  **Implementation in header:** [decode.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-171) · [LMX adapter: image.lm2:68199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68199)

  Source: [decode.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-171) · [LMX adapter: image.lm2:68199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68199)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_f6024dfd2dc0da83).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPIsPremultipliedMode`](../../docs/core_catalog/bindings/image.lm2#L68210)

  Some useful macros:

  **Call shape [`WebPIsPremultipliedMode`](../../docs/core_catalog/bindings/image.lm2#L68210):**

  ```lm2
  image\libwebp\WebPIsPremultipliedMode(input_mode)
  ```

  **Implementation in header:** [decode.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-166) · [LMX adapter: image.lm2:68199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68199)

  Source: [decode.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-165) · [LMX adapter: image.lm2:68199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68199) · [decode.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-166) · [LMX adapter: image.lm2:68199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68199)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_488d43f9ec949f60).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPIsRGBMode`](../../docs/core_catalog/bindings/image.lm2#L68215)

  **Call shape [`WebPIsRGBMode`](../../docs/core_catalog/bindings/image.lm2#L68215):**

  ```lm2
  image\libwebp\WebPIsRGBMode(input_mode)
  ```

  **Implementation in header:** [decode.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-177) · [LMX adapter: image.lm2:68199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68199)

  Source: [decode.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-177) · [LMX adapter: image.lm2:68199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68199)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_2dee8587081f65cc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\spng_decode_row`](../../docs/core_catalog/bindings/image.lm2#L67258)

  **Upstream usage excerpt:**

  ```c
  do
  {
      ret = spng_get_row_info(ctx, &row_info);
      if(ret) break;

      ret = spng_decode_row(ctx, image + row_info.row_num * image_width, image_width);
  }
  while(!ret);

  if(ret != SPNG_EOI)
  {
      printf("progressive decode error: %s\n", spng_strerror(ret));

  ```

  Supply a PNG image. Example license — BSD-2-Clause.

  **Call shape [`spng_decode_row`](../../docs/core_catalog/bindings/image.lm2#L67258):**

  ```lm2
  image\libspng\spng_decode_row(input_ctx input_out input_len)
  ```

  **C implementation:** [spng.c:3551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-3551)

  Source: [spng.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-470) · [LMX adapter: image.lm2:67249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67249) · [example.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=en#line-200)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_9b1d4c0ba9c35ee1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:470 (libspng: spng_decode_row)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-470) · [LMX adapter: image.lm2:67249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67249)

- [`image\spng_decode_scanline`](../../docs/core_catalog/bindings/image.lm2#L67266)

  Progressive decode

  **Call shape [`spng_decode_scanline`](../../docs/core_catalog/bindings/image.lm2#L67266):**

  ```lm2
  image\libspng\spng_decode_scanline(input_ctx input_out input_len)
  ```

  **C implementation:** [spng.c:3289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-3289)

  Source: [spng.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-468) · [LMX adapter: image.lm2:67249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67249) · [spng.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-469) · [LMX adapter: image.lm2:67249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67249)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_ec227e9e25325ecb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:469 (libspng: spng_decode_scanline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-469) · [LMX adapter: image.lm2:67249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67249)

- [`image\stbi_load_gif_from_memory`](../../docs/core_catalog/bindings/image.lm2#L78056)

  for stbi_load_from_file, file pointer is left pointing immediately after image

  **Call shape [`stbi_load_gif_from_memory`](../../docs/core_catalog/bindings/image.lm2#L78056):**

  ```lm2
  image\stb\stbi_load_gif_from_memory(input_buffer input_len input_delays input_x input_y input_z input_comp input_req_comp)
  ```

  **Implementation in header:** [stb_image.h:1502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1502) · [LMX adapter: image.lm2:78036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78036)

  Source: [stb_image.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-471) · [LMX adapter: image.lm2:78036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78036) · [stb_image.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-475) · [LMX adapter: image.lm2:78036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78036)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_b5b10c442ca2b571).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:475 (stb: stbi_load_gif_from_memory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-475) · [LMX adapter: image.lm2:78036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78036)

<a id="family-decoding-files"></a>
### Reading files and streams

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `f`, `file`, `filename`, `src`, `clbk`, `user`, `closeio` | File, stream or read callbacks; user is passed to callbacks, and closeio controls closing the stream after loading. |
| `jd` | Decoder state, settings or output image description. Init prepares settings; Decode uses prepared state. |
| `out`, `outsize` | Decoded result: supplied storage or an output pointer to allocated memory. Into/New *_size and olen bounds supplied storage in bytes; outsize/outlen returns allocated result size. |
| `w`, `h` | Pixel width/height: information queries and decoding fill them; cp_load_blank takes desired blank-image dimensions. |
| `channels_in_file`, `desired_channels`, `bitdepth`, `colortype` | Output channel count/layout. stbi channels_in_file/comp returns source-file channels; desired_channels/req_comp requests output channels. bitdepth gives bits per component. |
| `x`, `y` | Output image dimensions in stbi_load*. |
| `infunc`, `dev`, `pool`, `sz_pool` | JPEG input callback, its context and workspace with byte size. Keep pool alive while decoder jd uses it. |

- [`image\LoadBMP`](../../docs/core_catalog/bindings/image.lm2#L74443)

  Load a BMP image from a file.

  **Result:** a pointer to a new SDL_Surface structure or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_LoadBMP`](../../docs/core_catalog/bindings/image.lm2#L74443):**

  ```lm2
  image\sdl\LoadBMP(input_file)
  ```

  <a id="worked-capi_3a7bce868151416f"></a>
  **LMX example · `SDL_LoadBMP`**

  Save the address returned by `LoadBMP` and check it before accessing the data.

  ```lm2
  @image\sdl\SDL_Surface: address := image\sdl\LoadBMP(file)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  The new surface should be freed with SDL_DestroySurface(). Not doing so
  will result in a memory leak.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_DestroySurface
  sa: SDL_LoadBMP_IO
  sa: SDL_SaveBMP

  </details>

  **C implementation:** [SDL_bmp.c:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_bmp.c&lang=en#line-676)

  Source: [SDL_surface.h:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-574) · [LMX adapter: image.lm2:74436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74436) · [SDL_surface.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-592) · [LMX adapter: image.lm2:74436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74436)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3a7bce868151416f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_LoadBMP](https://wiki.libsdl.org/SDL3/SDL_LoadBMP) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\LoadBMP_IO`](../../docs/core_catalog/bindings/image.lm2#L74696)

  Load a BMP image from a seekable SDL data stream.

  **Result:** a pointer to a new SDL_Surface structure or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_LoadBMP_IO`](../../docs/core_catalog/bindings/image.lm2#L74696):**

  ```lm2
  image\sdl\LoadBMP_IO(input_src input_closeio)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The new surface should be freed with SDL_DestroySurface(). Not doing so
  will result in a memory leak.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_DestroySurface
  sa: SDL_LoadBMP
  sa: SDL_SaveBMP_IO

  </details>

  **C implementation:** [SDL_bmp.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_bmp.c&lang=en#line-210)

  Source: [SDL_surface.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-552) · [LMX adapter: image.lm2:74687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74687) · [SDL_surface.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-572) · [LMX adapter: image.lm2:74687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74687)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_39fc47f9b0415e49).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_LoadBMP_IO](https://wiki.libsdl.org/SDL3/SDL_LoadBMP_IO) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\LoadPNG`](../../docs/core_catalog/bindings/image.lm2#L74450)

  Load a PNG image from a file.

  **Result:** a pointer to a new SDL_Surface structure or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_LoadPNG`](../../docs/core_catalog/bindings/image.lm2#L74450):**

  ```lm2
  image\sdl\LoadPNG(input_file)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is intended as a convenience function for loading images from trusted
  sources. If you want to load arbitrary images you should use libpng or
  another image loading library designed with security in mind.

  The new surface should be freed with SDL_DestroySurface(). Not doing so
  will result in a memory leak.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.4.0.

  sa: SDL_DestroySurface
  sa: SDL_LoadPNG_IO
  sa: SDL_SavePNG

  </details>

  **C implementation:** [SDL_stb.c:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_stb.c&lang=en#line-416)

  Source: [SDL_surface.h:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-670) · [LMX adapter: image.lm2:74436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74436) · [SDL_surface.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-692) · [LMX adapter: image.lm2:74436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74436)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f1608d6c1b448c77).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_LoadPNG](https://wiki.libsdl.org/SDL3/SDL_LoadPNG) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\LoadPNG_IO`](../../docs/core_catalog/bindings/image.lm2#L74704)

  Load a PNG image from a seekable SDL data stream.

  **Result:** a pointer to a new SDL_Surface structure or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_LoadPNG_IO`](../../docs/core_catalog/bindings/image.lm2#L74704):**

  ```lm2
  image\sdl\LoadPNG_IO(input_src input_closeio)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is intended as a convenience function for loading images from trusted
  sources. If you want to load arbitrary images you should use libpng or
  another image loading library designed with security in mind.

  The new surface should be freed with SDL_DestroySurface(). Not doing so
  will result in a memory leak.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.4.0.

  sa: SDL_DestroySurface
  sa: SDL_LoadPNG
  sa: SDL_SavePNG_IO

  </details>

  **C implementation:** [SDL_stb.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_stb.c&lang=en#line-389)

  Source: [SDL_surface.h:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-644) · [LMX adapter: image.lm2:74687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74687) · [SDL_surface.h:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-668) · [LMX adapter: image.lm2:74687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74687)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_439de9e0bb774c60).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_LoadPNG_IO](https://wiki.libsdl.org/SDL3/SDL_LoadPNG_IO) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\LoadSurface`](../../docs/core_catalog/bindings/image.lm2#L74457)

  Load a BMP or PNG image from a file.

  **Result:** a pointer to a new SDL_Surface structure or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_LoadSurface`](../../docs/core_catalog/bindings/image.lm2#L74457):**

  ```lm2
  image\sdl\LoadSurface(input_file)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The new surface should be freed with SDL_DestroySurface(). Not doing so
  will result in a memory leak.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.4.0.

  sa: SDL_DestroySurface
  sa: SDL_LoadSurface_IO

  </details>

  **C implementation:** [SDL_surface.c:3134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-3134)

  Source: [SDL_surface.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-533) · [LMX adapter: image.lm2:74436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74436) · [SDL_surface.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-550) · [LMX adapter: image.lm2:74436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74436)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7a69859430d1651d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_LoadSurface](https://wiki.libsdl.org/SDL3/SDL_LoadSurface) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\LoadSurface_IO`](../../docs/core_catalog/bindings/image.lm2#L74712)

  Load a BMP or PNG image from a seekable SDL data stream.

  **Result:** a pointer to a new SDL_Surface structure or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_LoadSurface_IO`](../../docs/core_catalog/bindings/image.lm2#L74712):**

  ```lm2
  image\sdl\LoadSurface_IO(input_src input_closeio)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The new surface should be freed with SDL_DestroySurface(). Not doing so
  will result in a memory leak.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.4.0.

  sa: SDL_DestroySurface
  sa: SDL_LoadSurface

  </details>

  **C implementation:** [SDL_surface.c:3114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-3114)

  Source: [SDL_surface.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-512) · [LMX adapter: image.lm2:74687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74687) · [SDL_surface.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-531) · [LMX adapter: image.lm2:74687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74687)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_255061f3065f7ac7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_LoadSurface_IO](https://wiki.libsdl.org/SDL3/SDL_LoadSurface_IO) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\jd_prepare`](../../docs/core_catalog/bindings/image.lm2#L82596)

  TJpgDec API functions

  **Call shape [`jd_prepare`](../../docs/core_catalog/bindings/image.lm2#L82596):**

  ```lm2
  image\tjpgdec\jd_prepare(input_jd input_infunc input_pool input_sz_pool input_dev)
  ```

  **C implementation:** [tjpgd.c:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.c&lang=en#line-962)

  Source: [tjpgd.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.h&lang=en#line-93) · [LMX adapter: image.lm2:82582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-82582) · [tjpgd.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.h&lang=en#line-94) · [LMX adapter: image.lm2:82582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-82582)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_tjpgdec.md#method-capi_2d369764c2d816c7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: JPEG](https://en.wikipedia.org/wiki/JPEG) · [Author's source: tjpgdec](https://elm-chan.org/fsw/tjpgd/00index.html)

  <a id="scenario-more_systems_jpeg_blocks"></a>
  **Receive decoded JPEG blocks**

  Give TJpgDec workspace and two callbacks: one supplies encoded bytes and the other receives rectangles of RGB pixels.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/graphics_tjpgdec.lm2"

  MoreSystemsJpegBlocks:
      return: int
      run:
          image\tjpgdec\JDEC: decoder
          [4096]uchar: workspace
          TjpgNative\Transfer: io
          io\offset := 0
          io\pixels := 0
          Standard\assert(image\tjpgdec\jd_prepare(@decoder TjpgNative\inputCallback() @workspace[0] 4096 @io) = TjpgNative\JDR_OK())
          Standard\assert(decoder\width = 8 && decoder\height = 8)
          Standard\assert(image\tjpgdec\jd_decomp(@decoder TjpgNative\outputCallback() 0) = TjpgNative\JDR_OK())
          Standard\assert(io\pixels = 64)
          Standard\puts("TJpgDec: 64 RGB pixels received")
          return: 0
  ```

  Decoding the 8 × 8 image delivers 64 pixels. The output callback checks that all three channels of every pixel equal 128.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_jpeg_blocks.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_jpeg_blocks.lm3&lang=en&ref=main#line-1)

- [`image\lodepng_decode24_file`](../../docs/core_catalog/bindings/image.lm2#L71803)

  Same as lodepng_decode_file, but always decodes to 24-bit RGB raw image.

  **Call shape [`lodepng_decode24_file`](../../docs/core_catalog/bindings/image.lm2#L71803):**

  ```lm2
  image\lodepng\lodepng_decode24_file(input_out input_w input_h input_filename)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: Wide-character filenames are not supported, you can use an external method
  to handle such files and decode in-memory.

  </details>

  **C implementation in original .cpp:** [lodepng.cpp:5621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-5621)

  Source: [lodepng.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-181) · [LMX adapter: image.lm2:71791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71791) · [lodepng.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-185) · [LMX adapter: image.lm2:71791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71791)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_4ef60fb082640e25).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:185 (lodepng: lodepng_decode24_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-185) · [LMX adapter: image.lm2:71791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71791)

- [`image\lodepng_decode32_file`](../../docs/core_catalog/bindings/image.lm2#L71812)

  Same as lodepng_decode_file, but always decodes to 32-bit RGBA raw image.

  **Upstream usage excerpt:**

  ```c
  void decodeOneStep(const char* filename) {
    unsigned error;
    unsigned char* image = 0;
    unsigned width, height;

    error = lodepng_decode32_file(&image, &width, &height, filename);
    if(error) printf("error %u: %s\n", error, lodepng_error_text(error));

    /*use image here*/

    free(image);
  }

  ```

  Pass input and output filenames as command arguments. Example license — zlib.

  **Call shape [`lodepng_decode32_file`](../../docs/core_catalog/bindings/image.lm2#L71812):**

  ```lm2
  image\lodepng\lodepng_decode32_file(input_out input_w input_h input_filename)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: Wide-character filenames are not supported, you can use an external method
  to handle such files and decode in-memory.

  </details>

  **C implementation in original .cpp:** [lodepng.cpp:5617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-5617)

  Source: [lodepng.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-174) · [LMX adapter: image.lm2:71791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71791) · [lodepng.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-178) · [LMX adapter: image.lm2:71791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71791)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_a957778a973168d6).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:178 (lodepng: lodepng_decode32_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-178) · [LMX adapter: image.lm2:71791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71791)

- [`image\lodepng_decode_file`](../../docs/core_catalog/bindings/image.lm2#L71834)

  Load PNG from disk, from file with given name. Same as the other decode functions, but instead takes a filename as input.

  **Call shape [`lodepng_decode_file`](../../docs/core_catalog/bindings/image.lm2#L71834):**

  ```lm2
  image\lodepng\lodepng_decode_file(input_out input_w input_h input_filename input_colortype input_bitdepth)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: Wide-character filenames are not supported, you can use an external method
  to handle such files and decode in-memory.

  </details>

  **C implementation in original .cpp:** [lodepng.cpp:5603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-5603)

  Source: [lodepng.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-164) · [LMX adapter: image.lm2:71817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71817) · [lodepng.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-170) · [LMX adapter: image.lm2:71817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71817)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_0727a498dc88b698).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:170 (lodepng: lodepng_decode_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-170) · [LMX adapter: image.lm2:71817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71817)

- [`image\lodepng_load_file`](../../docs/core_catalog/bindings/image.lm2#L71609)

  Load a file from disk into buffer. The function allocates the out buffer, and after usage you should free it.

  **Result:** error code (0 means ok)

  NOTE: Wide-character filenames are not supported, you can use an external method
  to handle such files and decode in-memory.

  **Upstream usage excerpt:**

  ```c
  unsigned char* image = 0;
  unsigned width, height;
  unsigned char* png = 0;
  size_t pngsize;

  error = lodepng_load_file(&png, &pngsize, filename);
  if(!error) error = lodepng_decode32(&image, &width, &height, png, pngsize);
  if(error) printf("error %u: %s\n", error, lodepng_error_text(error));

  free(png);

  /*use image here*/

  ```

  Pass input and output filenames as command arguments. Example license — zlib.

  **Call shape [`lodepng_load_file`](../../docs/core_catalog/bindings/image.lm2#L71609):**

  ```lm2
  image\lodepng\lodepng_load_file(input_out input_outsize input_filename)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-377)

  Source: [lodepng.h:1168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1168) · [LMX adapter: image.lm2:71597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71597) · [lodepng.h:1179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1179) · [LMX adapter: image.lm2:71597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71597)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_849b11263f6983ce).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1179 (lodepng: lodepng_load_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1179) · [LMX adapter: image.lm2:71597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71597)

- [`image\stbi_load_16_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L77922)

  **Call shape [`stbi_load_16_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L77922):**

  ```lm2
  image\stb\stbi_load_16_from_callbacks(input_clbk input_user input_x input_y input_channels_in_file input_desired_channels)
  ```

  **Implementation in header:** [stb_image.h:1474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1474) · [LMX adapter: image.lm2:77907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77907)

  Source: [stb_image.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-488) · [LMX adapter: image.lm2:77907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77907)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_52b404e7dfec095c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:488 (stb: stbi_load_16_from_callbacks)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-488) · [LMX adapter: image.lm2:77907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77907)

- [`image\stbi_load_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L77903)

  **Call shape [`stbi_load_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L77903):**

  ```lm2
  image\stb\stbi_load_from_callbacks(input_clbk input_user input_x input_y input_channels_in_file input_desired_channels)
  ```

  **Implementation in header:** [stb_image.h:1491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1491) · [LMX adapter: image.lm2:77888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77888)

  Source: [stb_image.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-466) · [LMX adapter: image.lm2:77888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77888)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_63f4398042afd023).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:466 (stb: stbi_load_from_callbacks)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-466) · [LMX adapter: image.lm2:77888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77888)

- [`image\stbi_load_from_file`](../../docs/core_catalog/bindings/image.lm2#L77210)

  **Call shape [`stbi_load_from_file`](../../docs/core_catalog/bindings/image.lm2#L77210):**

  ```lm2
  image\stb\stbi_load_from_file(input_f input_x input_y input_channels_in_file input_desired_channels)
  ```

  **Implementation in header:** [stb_image.h:1434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1434) · [LMX adapter: image.lm2:77197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77197)

  Source: [stb_image.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-470) · [LMX adapter: image.lm2:77197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77197)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_89715e7a5d12f9cc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:470 (stb: stbi_load_from_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-470) · [LMX adapter: image.lm2:77197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77197)

- [`image\stbi_load_from_file_16`](../../docs/core_catalog/bindings/image.lm2#L77227)

  **Call shape [`stbi_load_from_file_16`](../../docs/core_catalog/bindings/image.lm2#L77227):**

  ```lm2
  image\stb\stbi_load_from_file_16(input_f input_x input_y input_channels_in_file input_desired_channels)
  ```

  **Implementation in header:** [stb_image.h:1444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1444) · [LMX adapter: image.lm2:77214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77214)

  Source: [stb_image.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-492) · [LMX adapter: image.lm2:77214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77214)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_93e91ba8166864dd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:492 (stb: stbi_load_from_file_16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-492) · [LMX adapter: image.lm2:77214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77214)

- [`image\stbi_loadf_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L77884)

  **Call shape [`stbi_loadf_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L77884):**

  ```lm2
  image\stb\stbi_loadf_from_callbacks(input_clbk input_user input_x input_y input_channels_in_file input_desired_channels)
  ```

  **Implementation in header:** [stb_image.h:1540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1540) · [LMX adapter: image.lm2:77869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77869)

  Source: [stb_image.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-501) · [LMX adapter: image.lm2:77869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77869)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_16e530e2fafb691d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:501 (stb: stbi_loadf_from_callbacks)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-501) · [LMX adapter: image.lm2:77869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77869)

- [`image\stbi_loadf_from_file`](../../docs/core_catalog/bindings/image.lm2#L77193)

  **Call shape [`stbi_loadf_from_file`](../../docs/core_catalog/bindings/image.lm2#L77193):**

  ```lm2
  image\stb\stbi_loadf_from_file(input_f input_x input_y input_channels_in_file input_desired_channels)
  ```

  **Implementation in header:** [stb_image.h:1561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1561) · [LMX adapter: image.lm2:77180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77180)

  Source: [stb_image.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-505) · [LMX adapter: image.lm2:77180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77180)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_8e39fc20fea207ce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:505 (stb: stbi_loadf_from_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-505) · [LMX adapter: image.lm2:77180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77180)

<a id="example-capi_2d369764c2d816c7"></a>
#### LMX example · `jd_prepare`

The source contains 16 zero bytes. Supply a fresh decoder, a 4096-byte workspace and a `readBytes` callback returning 0 at end of input.

```lm2
ReadJpegHeader:
    @image\tjpgdec\JDEC: decoder
    image\tjpgdec\jd_prepare_infunc_callback: readBytes
    @: pool
    @: source
    return: image\tjpgdec\JRESULT
    run:
        size_t: capacity := 4096
        return: image\tjpgdec\jd_prepare(decoder readBytes pool capacity source)
```

The stream ends before a JPEG start marker is found. Code `JDR_INP` (2) prevents further decoding.

[`jd_prepare`](../../docs/core_catalog/bindings/help/graphics_tjpgdec.md#method-capi_2d369764c2d816c7) · [Reference inputs](../../docs/core_catalog/bindings/graphics_tjpgdec.help.lm2#L64) · [Call check](../../docs/core_catalog/bindings/graphics_tjpgdec.help.lm2#L81)

**Practical examples**

- [Receive decoded JPEG blocks](../../docs/core_catalog/bindings/help/graphics_tjpgdec.md#scenario-more_systems_jpeg_blocks)

<a id="family-decoding-memory"></a>
### Decoding memory and reading pixels

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ctx`, `state`, `dec`, `jd`, `bmp`, `gif`, `config`, `dec_options`, `desc`, `settings` | Decoder state, settings or output image description. Init prepares settings; Decode uses prepared state. |
| `data`, `data_size`, `buffer`, `len`, `in`, `insize`, `ibuffer`, `ilen`, `jpeg`, `png_data`, `png_length`, `in_bytes`, `size` | Encoded input bytes and length. For spng_decode_image/row, len is output capacity; spng_decoded_image_size writes the required size there. |
| `out`, `outsize`, `outlen`, `obuffer`, `olen`, `output_buffer`, `output_buffer_size`, `out_bytes`, `luma`, `luma_size`, `u`, `u_size`, `v`, `v_size`, `a`, `bitmap` | Decoded result: supplied storage or an output pointer to allocated memory. Into/New *_size and olen bounds supplied storage in bytes; outsize/outlen returns allocated result size. |
| `width`, `height`, `w`, `h` | Pixel width/height: information queries and decoding fill them; cp_load_blank takes desired blank-image dimensions. |
| `channels`, `channels_in_file`, `desired_channels`, `bitdepth`, `colortype`, `fmt` | Output channel count/layout. stbi channels_in_file/comp returns source-file channels; desired_channels/req_comp requests output channels. bitdepth gives bits per component. |
| `stride`, `output_stride`, `luma_stride`, `u_stride`, `v_stride`, `uv_stride` | Byte row stride of pixels or a plane. GetRGB/GetYUV returns stride with decoded-data addresses; Into/New takes supplied-storage stride. |
| `filename`, `file_name` | File, stream or read callbacks; user is passed to callbacks, and closeio controls closing the stream after loading. |
| `initial_size` | Initial allocation capacity and whether a zlib header is present. |
| `surface`, `r`, `g`, `b` | SDL surface and output pixel components; a receives alpha. |
| `x`, `y` | In SDL_ReadSurfacePixel, pixel coordinates; in stbi_load*, output image width and height. |
| `frame`, `transparent_colour` | GIF frame index to decode or color used for transparent BMP pixels. |
| `outfunc`, `scale` | JPEG-block output callback and decoded-image downscaling factor. |
| `flags`, `flag_true_if_should_flip`, `flag_true_if_should_unpremultiply` | Decode flags and stb_image vertical-flip/unpremultiply settings. |
| `arg1`, `arg2` | In WebPAnimDecoderOptionsInitInternal: arg1 receives animation options; arg2 is the ABI version. |

- [`image\ReadSurfacePixel`](../../docs/core_catalog/bindings/image.lm2#L75023)

  Retrieves a single pixel from a surface.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_ReadSurfacePixel`](../../docs/core_catalog/bindings/image.lm2#L75023):**

  ```lm2
  image\sdl\ReadSurfacePixel(input_surface input_x input_y input_r input_g input_b input_a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function prioritizes correctness over speed: it is suitable for unit
  tests, but is not intended for use in a game engine.

  Like SDL_GetRGBA, this uses the entire 0..255 range when converting color
  components from pixel formats with less than 8 bits per RGB component.

  threadsafety: This function can be called on different threads with
  different surfaces.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_surface.c:2760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-2760)

  Source: [SDL_surface.h:1657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1657) · [LMX adapter: image.lm2:75004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75004) · [SDL_surface.h:1685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1685) · [LMX adapter: image.lm2:75004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75004)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1f49c37b8c186e64).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ReadSurfacePixel](https://wiki.libsdl.org/SDL3/SDL_ReadSurfacePixel) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\ReadSurfacePixelFloat`](../../docs/core_catalog/bindings/image.lm2#L75051)

  Retrieves a single pixel from a surface.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_ReadSurfacePixelFloat`](../../docs/core_catalog/bindings/image.lm2#L75051):**

  ```lm2
  image\sdl\ReadSurfacePixelFloat(input_surface input_x input_y input_r input_g input_b input_a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function prioritizes correctness over speed: it is suitable for unit
  tests, but is not intended for use in a game engine.

  threadsafety: This function can be called on different threads with
  different surfaces.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_surface.c:2850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-2850)

  Source: [SDL_surface.h:1687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1687) · [LMX adapter: image.lm2:75028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75028) · [SDL_surface.h:1712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1712) · [LMX adapter: image.lm2:75028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75028)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c90578d59c7e9bab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ReadSurfacePixelFloat](https://wiki.libsdl.org/SDL3/SDL_ReadSurfacePixelFloat) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\WebPAnimDecoderGetDemuxer`](../../docs/core_catalog/bindings/image.lm2#L70793)

  Grab the internal demuxer object. Getting the demuxer object can be useful if one wants to use operations only available through demuxer; e.g. to get XMP/EXIF/ICC metadata. The returned demuxer object is owned by 'dec' and is valid only until the next call to WebPAnimDecoderDelete().

  **Call shape [`WebPAnimDecoderGetDemuxer`](../../docs/core_catalog/bindings/image.lm2#L70793):**

  ```lm2
  image\libwebp\WebPAnimDecoderGetDemuxer(input_dec)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameters:
  dec - (in) decoder instance from which the demuxer object is to be fetched.

  </details>

  **C implementation:** [anim_decode.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=en#line-468)

  Source: [demux.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-349) · [LMX adapter: image.lm2:70785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70785) · [demux.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-357) · [LMX adapter: image.lm2:70785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70785)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_18d57f56c95fea96).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPAnimDecoderOptionsInit`](../../docs/core_catalog/bindings/image.lm2#L70488)

  Should always be called, to initialize a fresh WebPAnimDecoderOptions structure before modification. Returns false in case of version mismatch. WebPAnimDecoderOptionsInit() must have succeeded before using the 'dec_options' object.

  **Call shape [`WebPAnimDecoderOptionsInit`](../../docs/core_catalog/bindings/image.lm2#L70488):**

  ```lm2
  image\libwebp\WebPAnimDecoderOptionsInit(input_dec_options)
  ```

  **Implementation in header:** [demux.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-271) · [LMX adapter: image.lm2:70479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70479)

  Source: [demux.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-267) · [LMX adapter: image.lm2:70479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70479) · [demux.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-271) · [LMX adapter: image.lm2:70479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70479)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_942e9c1c9740dc84).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPAnimDecoderOptionsInitInternal`](../../docs/core_catalog/bindings/image.lm2#L69254)

  Internal, version-checked, entry point.

  **Call shape [`WebPAnimDecoderOptionsInitInternal`](../../docs/core_catalog/bindings/image.lm2#L69254):**

  ```lm2
  image\libwebp\WebPAnimDecoderOptionsInitInternal(input_arg1 input_arg2)
  ```

  **C implementation:** [anim_decode.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=en#line-64)

  Source: [demux.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-263) · [LMX adapter: image.lm2:69245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69245) · [demux.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-264) · [LMX adapter: image.lm2:69245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69245)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_30b8d87f1888b07c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDecode`](../../docs/core_catalog/bindings/image.lm2#L68873)

  Non-incremental version. This version decodes the full data at once, taking 'config' into account. Returns decoding status (which should be VP8_STATUS_OK if the decoding was successful). Note that 'config' cannot be NULL.

  **Call shape [`WebPDecode`](../../docs/core_catalog/bindings/image.lm2#L68873):**

  ```lm2
  image\libwebp\WebPDecode(input_data input_data_size input_config)
  ```

  **C implementation:** [webp_dec.c:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-822)

  Source: [decode.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-505) · [LMX adapter: image.lm2:68861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68861) · [decode.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-508) · [LMX adapter: image.lm2:68861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68861)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_591f64bd91e96981).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDecodeARGB`](../../docs/core_catalog/bindings/image.lm2#L68942)

  Same as WebPDecodeRGBA, but returning A, R, G, B, A, R, G, B... ordered data.

  **Call shape [`WebPDecodeARGB`](../../docs/core_catalog/bindings/image.lm2#L68942):**

  ```lm2
  image\libwebp\WebPDecodeARGB(input_data input_data_size input_width input_height)
  ```

  **C implementation:** [webp_dec.c:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-656)

  Source: [decode.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-64) · [LMX adapter: image.lm2:68930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68930) · [decode.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-65) · [LMX adapter: image.lm2:68930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68930)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_cc476b7a228e3ee0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDecodeARGBInto`](../../docs/core_catalog/bindings/image.lm2#L69028)

  **Call shape [`WebPDecodeARGBInto`](../../docs/core_catalog/bindings/image.lm2#L69028):**

  ```lm2
  image\libwebp\WebPDecodeARGBInto(input_data input_data_size input_output_buffer input_output_buffer_size input_output_stride)
  ```

  **C implementation:** [webp_dec.c:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-570)

  Source: [decode.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-106) · [LMX adapter: image.lm2:69014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69014)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_7050e504f2cc5009).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDecodeBGR`](../../docs/core_catalog/bindings/image.lm2#L68951)

  Same as WebPDecodeRGB, but returning B, G, R, B, G, R... ordered data.

  **Call shape [`WebPDecodeBGR`](../../docs/core_catalog/bindings/image.lm2#L68951):**

  ```lm2
  image\libwebp\WebPDecodeBGR(input_data input_data_size input_width input_height)
  ```

  **C implementation:** [webp_dec.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-661)

  Source: [decode.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-77) · [LMX adapter: image.lm2:68930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68930) · [decode.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-78) · [LMX adapter: image.lm2:68930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68930)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_acf44acd46b24af9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDecodeBGRA`](../../docs/core_catalog/bindings/image.lm2#L68960)

  Same as WebPDecodeRGBA, but returning B, G, R, A, B, G, R, A... ordered data.

  **Call shape [`WebPDecodeBGRA`](../../docs/core_catalog/bindings/image.lm2#L68960):**

  ```lm2
  image\libwebp\WebPDecodeBGRA(input_data input_data_size input_width input_height)
  ```

  **C implementation:** [webp_dec.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-666)

  Source: [decode.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-68) · [LMX adapter: image.lm2:68930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68930) · [decode.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-69) · [LMX adapter: image.lm2:68930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68930)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_02837e3b1257497e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDecodeBGRAInto`](../../docs/core_catalog/bindings/image.lm2#L69038)

  **Call shape [`WebPDecodeBGRAInto`](../../docs/core_catalog/bindings/image.lm2#L69038):**

  ```lm2
  image\libwebp\WebPDecodeBGRAInto(input_data input_data_size input_output_buffer input_output_buffer_size input_output_stride)
  ```

  **C implementation:** [webp_dec.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-580)

  Source: [decode.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-109) · [LMX adapter: image.lm2:69014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69014)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_c82e687311322e00).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDecodeBGRInto`](../../docs/core_catalog/bindings/image.lm2#L69048)

  **Call shape [`WebPDecodeBGRInto`](../../docs/core_catalog/bindings/image.lm2#L69048):**

  ```lm2
  image\libwebp\WebPDecodeBGRInto(input_data input_data_size input_output_buffer input_output_buffer_size input_output_stride)
  ```

  **C implementation:** [webp_dec.c:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-575)

  Source: [decode.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-118) · [LMX adapter: image.lm2:69014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69014)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_dfc8b2d3fbe836af).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDecodeRGB`](../../docs/core_catalog/bindings/image.lm2#L68970)

  Same as WebPDecodeRGBA, but returning R, G, B, R, G, B... ordered data. If the bitstream contains transparency, it is ignored.

  **Call shape [`WebPDecodeRGB`](../../docs/core_catalog/bindings/image.lm2#L68970):**

  ```lm2
  image\libwebp\WebPDecodeRGB(input_data input_data_size input_width input_height)
  ```

  **C implementation:** [webp_dec.c:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-646)

  Source: [decode.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-72) · [LMX adapter: image.lm2:68930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68930) · [decode.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-74) · [LMX adapter: image.lm2:68930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68930)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_4b9f63238488dda1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDecodeRGBA`](../../docs/core_catalog/bindings/image.lm2#L68981)

  Decodes WebP images pointed to by 'data' and returns RGBA samples, along with the dimensions in *width and *height. The ordering of samples in memory is R, G, B, A, R, G, B, A... in scan order (endian-independent). The returned pointer should be deleted calling WebPFree(). Returns NULL in case of error.

  **Call shape [`WebPDecodeRGBA`](../../docs/core_catalog/bindings/image.lm2#L68981):**

  ```lm2
  image\libwebp\WebPDecodeRGBA(input_data input_data_size input_width input_height)
  ```

  **C implementation:** [webp_dec.c:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-651)

  Source: [decode.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-56) · [LMX adapter: image.lm2:68930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68930) · [decode.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-61) · [LMX adapter: image.lm2:68930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68930)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_bc8d3e78c0477a13).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDecodeRGBAInto`](../../docs/core_catalog/bindings/image.lm2#L69061)

  These five functions are variants of the above ones, that decode the image directly into a pre-allocated buffer 'output_buffer'. The maximum storage available in this buffer is indicated by 'output_buffer_size'. If this storage is not sufficient (or an error occurred), NULL is returned. Otherwise, output_buffer is returned, for convenience. The parameter 'output_stride' specifies the distance (in bytes) between scanlines. Hence, output_buffer_size is expected to be at least output_stride x picture-height.

  **Call shape [`WebPDecodeRGBAInto`](../../docs/core_catalog/bindings/image.lm2#L69061):**

  ```lm2
  image\libwebp\WebPDecodeRGBAInto(input_data input_data_size input_output_buffer input_output_buffer_size input_output_stride)
  ```

  **C implementation:** [webp_dec.c:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-565)

  Source: [decode.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-95) · [LMX adapter: image.lm2:69014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69014) · [decode.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-103) · [LMX adapter: image.lm2:69014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69014)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_c1b65e9bbb83cc6d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDecodeRGBInto`](../../docs/core_catalog/bindings/image.lm2#L69072)

  RGB and BGR variants. Here too the transparency information, if present, will be dropped and ignored.

  **Call shape [`WebPDecodeRGBInto`](../../docs/core_catalog/bindings/image.lm2#L69072):**

  ```lm2
  image\libwebp\WebPDecodeRGBInto(input_data input_data_size input_output_buffer input_output_buffer_size input_output_stride)
  ```

  **C implementation:** [webp_dec.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-560)

  Source: [decode.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-113) · [LMX adapter: image.lm2:69014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69014) · [decode.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-115) · [LMX adapter: image.lm2:69014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69014)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_45e3764ce25cc545).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDecodeYUV`](../../docs/core_catalog/bindings/image.lm2#L69009)

  Decode WebP images pointed to by 'data' to Y'UV format(*).

  **Call shape [`WebPDecodeYUV`](../../docs/core_catalog/bindings/image.lm2#L69009):**

  ```lm2
  image\libwebp\WebPDecodeYUV(input_data input_data_size input_width input_height input_u input_v input_stride input_uv_stride)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Decode WebP images pointed to by 'data' to Y'UV format(*). The pointer returned is the Y samples buffer. Upon return, *u and *v will point to the U and V chroma data. These U and V buffers need NOT be passed to WebPFree(), unlike the returned Y luma one. The dimension of the U and V planes are both (*width + 1) / 2 and (*height + 1) / 2. Upon return, the Y buffer has a stride returned as '*stride', while U and V have a common stride returned as '*uv_stride'. 'width' and 'height' may be NULL, the other pointers must not be. Returns NULL in case of error. (*) Also named Y'CbCr. See: https://en.wikipedia.org/wiki/YCbCr

  </details>

  **C implementation:** [webp_dec.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-671)

  Source: [decode.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-81) · [LMX adapter: image.lm2:68986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68986) · [decode.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-91) · [LMX adapter: image.lm2:68986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68986)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_fc1103b16018c4f2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDecodeYUVInto`](../../docs/core_catalog/bindings/image.lm2#L69106)

  WebPDecodeYUVInto() is a variant of WebPDecodeYUV() that operates directly into pre-allocated luma/chroma plane buffers. This function requires the strides to be passed: one for the luma plane and one for each of the chroma ones. The size of each plane buffer is passed as 'luma_size', 'u_size' and 'v_size' respectively. Pointer to the luma plane ('*luma') is returned or NULL if an error occurred during decoding (or because some buffers were found to be too small).

  **Call shape [`WebPDecodeYUVInto`](../../docs/core_catalog/bindings/image.lm2#L69106):**

  ```lm2
  image\libwebp\WebPDecodeYUVInto(input_data input_data_size input_luma input_luma_size input_luma_stride input_u input_u_size input_u_stride input_v input_v_size input_v_stride)
  ```

  **C implementation:** [webp_dec.c:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-585)

  Source: [decode.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-122) · [LMX adapter: image.lm2:69077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69077) · [decode.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-129) · [LMX adapter: image.lm2:69077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69077)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_2a8dbbe51df85a97).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPGetDecoderVersion`](../../docs/core_catalog/bindings/image.lm2#L70417)

  Return the decoder's version number, packed in hexadecimal using 8bits for each of major/minor/revision. E.g: v2.5.7 is 0x020507.

  **Upstream usage excerpt:**

  ```c
    } else if (!strcmp(argv[c], "-summary")) {
      show_summary = 1;
    } else if (!strcmp(argv[c], "-bitstream_info")) {
      parse_bitstream = 1;
    } else if (!strcmp(argv[c], "-version")) {
      const int version = WebPGetDecoderVersion();
      printf("WebP Decoder version: %d.%d.%d\n",
             (version >> 16) & 0xff, (version >> 8) & 0xff, version & 0xff);
      FREE_WARGV_AND_RETURN(EXIT_SUCCESS);
    } else {  // Assume the remaining are all input files.
      break;
    }
  }
  ```

  Specify the WebP images and output filenames as command arguments. Example license — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Call shape [`WebPGetDecoderVersion`](../../docs/core_catalog/bindings/image.lm2#L70417):**

  ```lm2
  image\libwebp\WebPGetDecoderVersion()
  ```

  **C implementation:** [vp8_dec.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fvp8_dec.c&lang=en#line-36)

  Source: [decode.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-39) · [LMX adapter: image.lm2:70404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70404) · [decode.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-41) · [LMX adapter: image.lm2:70404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70404)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_b4fa37c89c11a23d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPValidateDecoderConfig`](../../docs/core_catalog/bindings/image.lm2#L70827)

  Returns true if 'config' is non-NULL and all configuration parameters are within their valid ranges.

  **Call shape [`WebPValidateDecoderConfig`](../../docs/core_catalog/bindings/image.lm2#L70827):**

  ```lm2
  image\libwebp\WebPValidateDecoderConfig(input_config)
  ```

  **C implementation:** [webp_dec.c:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-759)

  Source: [decode.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-486) · [LMX adapter: image.lm2:70821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70821) · [decode.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-488) · [LMX adapter: image.lm2:70821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70821)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_08225e06c96dde3f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\bmp_decode`](../../docs/core_catalog/bindings/image.lm2#L66729)

  Decode a BMP

  **Result:** BMP_OK on success

  **Call shape [`bmp_decode`](../../docs/core_catalog/bindings/image.lm2#L66729):**

  ```lm2
  image\libnsbmp\bmp_decode(input_bmp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function decodes the BMP data such that bmp->bitmap is a valid
  image. The state of bmp->decoded is set to TRUE on exit such that it
  can easily be identified which BMPs are in a fully decoded state.

  exported interface documented in libnsbmp.h

  </details>

  **C implementation:** [libnsbmp.c:1276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=en#line-1276)

  Source: [libnsbmp.c:1275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=en#line-1275) · [libnsbmp.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=en#line-192) · [LMX adapter: image.lm2:66722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66722)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.md#method-capi_61e3e1c3a25bfd45).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: BMP file format](https://en.wikipedia.org/wiki/BMP_file_format) · [C source: libnsbmp.h:202 (libnsbmp: bmp_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=en#line-202) · [LMX adapter: image.lm2:66722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66722)

  <a id="scenario-more_data_nsbmp_pixel"></a>
  **Decode a BMP pixel to RGBA**

  Read an embedded one-pixel BMP. Callbacks allocate the bitmap buffer; the decoder converts file color ordering to RGBA.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/netsurf_extra_libnsbmp.lm2"
  include: "fixtures/more_data_nsbmp_pixel.lm3"

  NsbmpPixel:
      return: int
      run:
          image\libnsbmp\bmp_bitmap_callback_vt: callbacks := NsBmpNative\bitmapCallbacks()
          image\libnsbmp\bmp_image: bitmapImage
          Standard\assert(image\bmp_create(@bitmapImage, @callbacks) = NsBmpNative\BMP_OK())
          Standard\assert(image\bmp_analyse(@bitmapImage, 58, @BmpPixelFixture\bytes[0]) = NsBmpNative\BMP_OK())
          Standard\assert(bitmapImage\width = 1 && bitmapImage\height = 1)
          Standard\assert(image\bmp_decode(@bitmapImage) = NsBmpNative\BMP_OK())
          @uint8_t: pixel := NsBmpNative\pixelBuffer(bitmapImage\bitmap)
          Standard\assert(pixel[0] = 255 && pixel[1] = 0 && pixel[2] = 0 && pixel[3] = 255)
          image\bmp_finalise(@bitmapImage)
          Standard\puts("BMP 1 x 1: RGBA 255, 0, 0, 255")
          return: 0
  ```

  Analysis reports 1×1 and the decoded pixel is opaque red: 255, 0, 0, 255. Finalizing the decoder releases its bitmap through the destroy callback.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_nsbmp_pixel.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_nsbmp_pixel.lm3&lang=en&ref=main#line-1)

- [`image\bmp_decode_trans`](../../docs/core_catalog/bindings/image.lm2#L66672)

  Decode a BMP using "limited transparency"

  **Result:** BMP_OK on success

  **Call shape [`bmp_decode_trans`](../../docs/core_catalog/bindings/image.lm2#L66672):**

  ```lm2
  image\libnsbmp\bmp_decode_trans(input_bmp input_transparent_colour)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Bitmaps do not have native transparency support.  However, there is a
  "trick" that is used in some instances in which the first pixel of the
  bitmap becomes the "transparency index".  The decoding application can
  replace this index with whatever background colour it chooses to
  create the illusion of transparency.

  When to use transparency is at the discretion of the decoding
  application.

  exported interface documented in libnsbmp.h

  </details>

  **C implementation:** [libnsbmp.c:1343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=en#line-1343)

  Source: [libnsbmp.c:1342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=en#line-1342) · [libnsbmp.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=en#line-204) · [LMX adapter: image.lm2:66662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66662)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.md#method-capi_a70ae5a64bd1bfb3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: BMP file format](https://en.wikipedia.org/wiki/BMP_file_format) · [C source: libnsbmp.h:220 (libnsbmp: bmp_decode_trans)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=en#line-220) · [LMX adapter: image.lm2:66662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66662)

- [`image\cp_inflate`](../../docs/core_catalog/bindings/image.lm2#L2469)

  return 1 for success, 0 for failures

  **Call shape [`cp_inflate`](../../docs/core_catalog/bindings/image.lm2#L2469):**

  ```lm2
  image\cute_png\cp_inflate(input_in input_in_bytes input_out input_out_bytes)
  ```

  **Implementation in header:** [cute_png.h:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-661) · [LMX adapter: image.lm2:2457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2457)

  Source: [cute_png.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-141) · [LMX adapter: image.lm2:2457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2457) · [cute_png.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-142) · [LMX adapter: image.lm2:2457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2457)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#method-capi_aaeba1d4aaa853bc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)

- [`image\cp_load_blank`](../../docs/core_catalog/bindings/image.lm2#L2356)

  **Call shape [`cp_load_blank`](../../docs/core_catalog/bindings/image.lm2#L2356):**

  ```lm2
  image\cute_png\cp_load_blank(input_w input_h)
  ```

  **Implementation in header:** [cute_png.h:1332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1332) · [LMX adapter: image.lm2:2349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2349)

  Source: [cute_png.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-171) · [LMX adapter: image.lm2:2349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2349)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#method-capi_c045a2adb353bc95).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)

- [`image\cp_load_indexed_png`](../../docs/core_catalog/bindings/image.lm2#L2304)

  loads indexed (paletted) pngs, but does not depalette the image into RGBA pixels these two functions return cp_indexed_image_t::pix as 0 in event of errors call free on cp_indexed_image_t::pix when done, or call cp_free_indexed_png

  **Call shape [`cp_load_indexed_png`](../../docs/core_catalog/bindings/image.lm2#L2304):**

  ```lm2
  image\cute_png\cp_load_indexed_png(input_file_name)
  ```

  **Implementation in header:** [cute_png.h:1407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1407) · [LMX adapter: image.lm2:2296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2296)

  Source: [cute_png.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-178) · [LMX adapter: image.lm2:2296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2296) · [cute_png.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-181) · [LMX adapter: image.lm2:2296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2296)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#method-capi_d6624ab61d095213).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)

- [`image\cp_load_indexed_png_mem`](../../docs/core_catalog/bindings/image.lm2#L2413)

  **Call shape [`cp_load_indexed_png_mem`](../../docs/core_catalog/bindings/image.lm2#L2413):**

  ```lm2
  image\cute_png\cp_load_indexed_png_mem(input_png_data input_png_length)
  ```

  **Implementation in header:** [cute_png.h:1445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1445) · [LMX adapter: image.lm2:2406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2406)

  Source: [cute_png.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-182) · [LMX adapter: image.lm2:2406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2406)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#method-capi_91c3e3dc9376e220).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)

- [`image\cp_load_png`](../../docs/core_catalog/bindings/image.lm2#L2292)

  these two functions return cp_image_t::pix as 0 in event of errors call free on cp_image_t::pix when done, or call cp_free_png

  **Call shape [`cp_load_png`](../../docs/core_catalog/bindings/image.lm2#L2292):**

  ```lm2
  image\cute_png\cp_load_png(input_file_name)
  ```

  **Implementation in header:** [cute_png.h:1341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1341) · [LMX adapter: image.lm2:2285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2285)

  Source: [cute_png.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-167) · [LMX adapter: image.lm2:2285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2285) · [cute_png.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-169) · [LMX adapter: image.lm2:2285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2285)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#method-capi_c45af86eae44e39f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)

- [`image\cp_load_png_mem`](../../docs/core_catalog/bindings/image.lm2#L2402)

  **Call shape [`cp_load_png_mem`](../../docs/core_catalog/bindings/image.lm2#L2402):**

  ```lm2
  image\cute_png\cp_load_png_mem(input_png_data input_png_length)
  ```

  **Implementation in header:** [cute_png.h:1217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1217) · [LMX adapter: image.lm2:2395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2395)

  Source: [cute_png.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-170) · [LMX adapter: image.lm2:2395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2395)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#method-capi_45d4b590b141bf91).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)

  <a id="scenario-more_systems_cute_png_alpha"></a>
  **Premultiply PNG colour by opacity**

  Decode a two-pixel PNG and multiply its colour channels by alpha. This representation is useful for subsequent image compositing.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"
  include: "fixtures/more_systems_media.lm3"

  MoreSystemsCutePngAlpha:
      return: int
      run:
          image\cute_png\cp_image_t: pixels := image\cute_png\cp_load_png_mem(@SystemsFixtures\png[0] length(SystemsFixtures\png))
          Standard\assert(pixels\pix != 0 && pixels\w = 2 && pixels\h = 1)
          image\cute_png\cp_premultiply(@pixels)
          Standard\assert(pixels\pix[0]\r = 255 && pixels\pix[0]\a = 255)
          Standard\assert(pixels\pix[1]\g = 128 && pixels\pix[1]\a = 128)
          image\cute_png\cp_saved_png_t: encoded := image\cute_png\cp_save_png_to_memory(@pixels)
          Standard\assert(encoded\data != 0 && encoded\size > 0)
          image\cute_png\cp_image_t: restored := image\cute_png\cp_load_png_mem(encoded\data encoded\size)
          Standard\assert(restored\pix != 0 && restored\w = 2 && restored\h = 1)
          Standard\assert(Standard\memcmp(restored\pix pixels\pix 8) = 0)
          image\cute_png\cp_free_png(@restored)
          Standard\free(encoded\data)
          image\cute_png\cp_free_png(@pixels)
          Standard\puts("premultiplied green = 128; alpha = 128")
          return: 0
  ```

  The translucent pixel’s green channel changes from 255 to 128 while alpha stays 128. Encoding and decoding PNG preserves these bytes.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cute_png_alpha.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cute_png_alpha.lm3&lang=en&ref=main#line-1)

- [`image\cp_load_png_wh`](../../docs/core_catalog/bindings/image.lm2#L2429)

  Reads the w/h of the png without doing any other decompression or parsing.

  **Call shape [`cp_load_png_wh`](../../docs/core_catalog/bindings/image.lm2#L2429):**

  ```lm2
  image\cute_png\cp_load_png_wh(input_png_data input_png_length input_w input_h)
  ```

  **Implementation in header:** [cute_png.h:1380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1380) · [LMX adapter: image.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2418)

  Source: [cute_png.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-175) · [LMX adapter: image.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2418) · [cute_png.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-176) · [LMX adapter: image.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2418)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#method-capi_1f6c5ef8d872f001).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)

- [`image\jd_decomp`](../../docs/core_catalog/bindings/image.lm2#L82577)

  **Call shape [`jd_decomp`](../../docs/core_catalog/bindings/image.lm2#L82577):**

  ```lm2
  image\tjpgdec\jd_decomp(input_jd input_outfunc input_scale)
  ```

  **C implementation:** [tjpgd.c:1118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.c&lang=en#line-1118)

  Source: [tjpgd.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.h&lang=en#line-95) · [LMX adapter: image.lm2:82568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-82568) · [tjpgd.c:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.c&lang=en#line-1119)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_tjpgdec.md#method-capi_ad25fd77f65640fe).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: JPEG](https://en.wikipedia.org/wiki/JPEG) · [Author's source: tjpgdec](https://elm-chan.org/fsw/tjpgd/00index.html)

- [`image\lodepng_decode`](../../docs/core_catalog/bindings/image.lm2#L71912)

  Same as lodepng_decode_memory, but uses a LodePNGState to allow custom settings and getting much more information about the PNG image and color mode.

  **Upstream usage excerpt:**

  ```c

  lodepng_state_init(&state);
  /*optionally customize the state*/

  error = lodepng_load_file(&png, &pngsize, filename);
  if(!error) error = lodepng_decode(&image, &width, &height, &state, png, pngsize);
  if(error) printf("error %u: %s\n", error, lodepng_error_text(error));

  free(png);

  /*use image here*/
  /*state contains extra information about the PNG such as text chunks, ...*/

  ```

  Pass input and output filenames as command arguments. Example license — zlib.

  **Call shape [`lodepng_decode`](../../docs/core_catalog/bindings/image.lm2#L71912):**

  ```lm2
  image\lodepng\lodepng_decode(input_out input_w input_h input_state input_in input_insize)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:5532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-5532)

  Source: [lodepng.h:980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-980) · [LMX adapter: image.lm2:71895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71895) · [lodepng.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-984) · [LMX adapter: image.lm2:71895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71895)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_35d8146afdd8698b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:984 (lodepng: lodepng_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-984) · [LMX adapter: image.lm2:71895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71895)

- [`image\lodepng_decode24`](../../docs/core_catalog/bindings/image.lm2#L71853)

  Same as lodepng_decode_memory, but always decodes to 24-bit RGB raw image

  **Call shape [`lodepng_decode24`](../../docs/core_catalog/bindings/image.lm2#L71853):**

  ```lm2
  image\lodepng\lodepng_decode24(input_out input_w input_h input_in input_insize)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:5598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-5598)

  Source: [lodepng.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-159) · [LMX adapter: image.lm2:71839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71839) · [lodepng.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-160) · [LMX adapter: image.lm2:71839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71839)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_a3f6bf3e99e19775).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:160 (lodepng: lodepng_decode24)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-160) · [LMX adapter: image.lm2:71839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71839)

- [`image\lodepng_decode32`](../../docs/core_catalog/bindings/image.lm2#L71863)

  Same as lodepng_decode_memory, but always decodes to 32-bit RGBA raw image

  **Upstream usage excerpt:**

  ```c
  unsigned width, height;
  unsigned char* png = 0;
  size_t pngsize;

  error = lodepng_load_file(&png, &pngsize, filename);
  if(!error) error = lodepng_decode32(&image, &width, &height, png, pngsize);
  if(error) printf("error %u: %s\n", error, lodepng_error_text(error));

  free(png);

  /*use image here*/

  free(image);
  ```

  Pass input and output filenames as command arguments. Example license — zlib.

  **Call shape [`lodepng_decode32`](../../docs/core_catalog/bindings/image.lm2#L71863):**

  ```lm2
  image\lodepng\lodepng_decode32(input_out input_w input_h input_in input_insize)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:5594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-5594)

  Source: [lodepng.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-155) · [LMX adapter: image.lm2:71839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71839) · [lodepng.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-156) · [LMX adapter: image.lm2:71839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71839)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_caf3978dd36bb36a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:156 (lodepng: lodepng_decode32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-156) · [LMX adapter: image.lm2:71839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71839)

- [`image\lodepng_decode_memory`](../../docs/core_catalog/bindings/image.lm2#L71890)

  Converts PNG data in memory to raw pixel data. After decoding, its size is w * h * (bytes per pixel) bytes larger than initially. Bytes per pixel depends on colortype and bitdepth. Must be freed after usage with free(*out).

  **Result:** LodePNG error code (0 means no error).

  **Call shape [`lodepng_decode_memory`](../../docs/core_catalog/bindings/image.lm2#L71890):**

  ```lm2
  image\lodepng\lodepng_decode_memory(input_out input_w input_h input_in input_insize input_colortype input_bitdepth)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Converts PNG data in memory to raw pixel data. After decoding, its size is w * h * (bytes per pixel) bytes larger than initially. Bytes per pixel depends on colortype and bitdepth. Must be freed after usage with free(*out).

  Note: for 16-bit per channel colors, uses big endian format like PNG does.

  </details>

  **C implementation in original .cpp:** [lodepng.cpp:5577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-5577)

  Source: [lodepng.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-136) · [LMX adapter: image.lm2:71868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71868) · [lodepng.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-151) · [LMX adapter: image.lm2:71868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71868)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_61b08626f94e1fb0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:151 (lodepng: lodepng_decode_memory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-151) · [LMX adapter: image.lm2:71868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71868)

- [`image\lodepng_decoder_settings_init`](../../docs/core_catalog/bindings/image.lm2#L72051)

  **Call shape [`lodepng_decoder_settings_init`](../../docs/core_catalog/bindings/image.lm2#L72051):**

  ```lm2
  image\lodepng\lodepng_decoder_settings_init(input_settings)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:5626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-5626)

  Source: [lodepng.h:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-848) · [LMX adapter: image.lm2:72047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72047) · [lodepng.h:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-848) · [LMX adapter: image.lm2:72047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72047)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_55d09ab62f1b7a04).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:848 (lodepng: lodepng_decoder_settings_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-848) · [LMX adapter: image.lm2:72047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72047)

- [`image\lodepng_inflate`](../../docs/core_catalog/bindings/image.lm2#L71676)

  Inflate a buffer. Inflate is the decompression step of deflate. Out buffer must be freed after use.

  **Call shape [`lodepng_inflate`](../../docs/core_catalog/bindings/image.lm2#L71676):**

  ```lm2
  image\lodepng\lodepng_inflate(input_out input_outsize input_in input_insize input_settings)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:1399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-1399)

  Source: [lodepng.h:1124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1124) · [LMX adapter: image.lm2:71661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71661) · [lodepng.h:1125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1125) · [LMX adapter: image.lm2:71661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71661)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_68eb03b9f9913253).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1125 (lodepng: lodepng_inflate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1125) · [LMX adapter: image.lm2:71661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71661)

- [`image\njDecode`](../../docs/core_catalog/bindings/image.lm2#L72516)

  njDecode: Decode a JPEG image. Decodes a memory dump of a JPEG file into internal buffers. Parameters: jpeg = The pointer to the memory dump. size = The size of the JPEG file.

  **Result:** The error code in case of failure, or NJ_OK (zero) on success.

  **Call shape [`njDecode`](../../docs/core_catalog/bindings/image.lm2#L72516):**

  ```lm2
  image\nanojpeg\njDecode(input_jpeg input_size)
  ```

  **C implementation:** [nanojpeg.c:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-881)

  Source: [nanojpeg.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-132) · [nanojpeg.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-138)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nanojpeg.md#method-capi_1fe68c07d348c766).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: JPEG](https://en.wikipedia.org/wiki/JPEG) · [Repository: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)

- [`image\nsgif_frame_decode`](../../docs/core_catalog/bindings/image.lm2#L66916)

  Decodes a GIF frame.

  **Result:** NSGIF_OK on success, or appropriate error otherwise.

  **Call shape [`nsgif_frame_decode`](../../docs/core_catalog/bindings/image.lm2#L66916):**

  ```lm2
  image\libnsgif\nsgif_frame_decode(input_gif input_frame input_bitmap)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  exported function documented in nsgif.h

  </details>

  **C implementation:** [gif.c:1951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1951)

  Source: [gif.c:1950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1950) · [nsgif.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-348) · [LMX adapter: image.lm2:66904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66904)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.md#method-capi_bf297ee77f7bb39e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [C source: nsgif.h:358 (libnsgif: nsgif_frame_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-358) · [LMX adapter: image.lm2:66904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66904)

  <a id="scenario-more_data_nsgif_frame"></a>
  **Decode a GIF frame**

  Give the decoder an embedded GIF and explicitly mark the end of input. Scanning exposes dimensions and frame count before a frame bitmap is decoded.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/netsurf_extra_libnsgif.lm2"
  include: "fixtures/more_data_nsgif_frame.lm3"

  NsgifFrame:
      return: int
      run:
          NsGifNative\BitmapCallbacks: callbacks := NsGifNative\bitmapCallbacks()
          @image\libnsgif\nsgif_t: decoder
          @image\libnsgif\nsgif_bitmap_t: bitmap
          Standard\assert(image\nsgif_create(@callbacks, NsGifNative\NSGIF_BITMAP_FMT_R8G8B8A8(), @decoder) = NsGifNative\NSGIF_OK())
          Standard\assert(image\nsgif_data_scan(decoder, 35, @GifFrameFixture\bytes[0]) = NsGifNative\NSGIF_OK())
          image\nsgif_data_complete(decoder)
          const: @image\libnsgif\nsgif_info_t: info := image\nsgif_get_info(decoder)
          Standard\assert(info != 0 && info\width = 1 && info\height = 1 && info\frame_count = 1)
          Standard\assert(image\nsgif_frame_decode(decoder, 0, @bitmap) = NsGifNative\NSGIF_OK())
          @uint8_t: pixel := NsGifNative\pixelBuffer(bitmap)
          Standard\assert(pixel[0] = 255 && pixel[1] = 0 && pixel[2] = 0 && pixel[3] = 255)
          image\nsgif_destroy(decoder)
          Standard\puts("GIF frame 0: RGBA 255, 0, 0, 255")
          return: 0
  ```

  The GIF has one 1×1 frame containing an opaque red pixel. The decoder owns its frame buffer and releases it through the supplied callbacks.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_nsgif_frame.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_nsgif_frame.lm3&lang=en&ref=main#line-1)

- [`image\qoi_decode`](../../docs/core_catalog/bindings/image.lm2#L73193)

  Decode a QOI image from memory.

  **Call shape [`qoi_decode`](../../docs/core_catalog/bindings/image.lm2#L73193):**

  ```lm2
  image\qoi\qoi_decode(input_data input_size input_desc input_channels)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The function either returns NULL on failure (invalid parameters or malloc
  failed) or a pointer to the decoded pixels. On success, the qoi_desc struct
  is filled with the description from the file header.

  The returned pixel data should be free()d after use.

  </details>

  **Implementation in header:** [qoi.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-488) · [LMX adapter: image.lm2:73181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73181)

  Source: [qoi.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-281) · [LMX adapter: image.lm2:73181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73181) · [qoi.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-289) · [LMX adapter: image.lm2:73181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73181)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_qoi.md#method-capi_3d56ff4bdb00c6eb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QOI (image format)](https://en.wikipedia.org/wiki/QOI_%28image_format%29) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [C source: qoi.h:289 (qoi: qoi_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-289) · [LMX adapter: image.lm2:73181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73181)

- [`image\spng_decode_chunks`](../../docs/core_catalog/bindings/image.lm2#L67796)

  **Call shape [`spng_decode_chunks`](../../docs/core_catalog/bindings/image.lm2#L67796):**

  ```lm2
  image\libspng\spng_decode_chunks(input_ctx)
  ```

  **C implementation:** [spng.c:3608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-3608)

  Source: [spng.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-471) · [LMX adapter: image.lm2:67791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67791)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_8713fcb90bc83a7c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:471 (libspng: spng_decode_chunks)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-471) · [LMX adapter: image.lm2:67791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67791)

- [`image\spng_decode_image`](../../docs/core_catalog/bindings/image.lm2#L67285)

  Decode

  **Upstream usage excerpt:**

  ```c
      goto error;
  }*/

  /* Alternatively you can decode the image progressively,
     this requires an initialization step. */
  ret = spng_decode_image(ctx, NULL, 0, fmt, SPNG_DECODE_PROGRESSIVE);

  if(ret)
  {
      printf("progressive spng_decode_image() error: %s\n", spng_strerror(ret));
      goto error;
  }

  ```

  Supply a PNG image. Example license — BSD-2-Clause.

  **Call shape [`spng_decode_image`](../../docs/core_catalog/bindings/image.lm2#L67285):**

  ```lm2
  image\libspng\spng_decode_image(input_ctx input_out input_len input_fmt input_flags)
  ```

  **C implementation:** [spng.c:3618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-3618)

  Source: [spng.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-465) · [LMX adapter: image.lm2:67271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67271) · [spng.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-466) · [LMX adapter: image.lm2:67271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67271)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_ff43f251bf1564b7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:466 (libspng: spng_decode_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-466) · [LMX adapter: image.lm2:67271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67271)

- [`image\spng_decoded_image_size`](../../docs/core_catalog/bindings/image.lm2#L67232)

  **Upstream usage excerpt:**

  ```c

  /* With SPNG_FMT_PNG indexed color images are output as palette indices,
     pick another format to expand them. */
  if(ihdr.color_type == SPNG_COLOR_TYPE_INDEXED) fmt = SPNG_FMT_RGB8;

  ret = spng_decoded_image_size(ctx, fmt, &image_size);

  if(ret) goto error;

  image = malloc(image_size);

  if(image == NULL) goto error;

  ```

  Supply a PNG image. Example license — BSD-2-Clause.

  **Call shape [`spng_decoded_image_size`](../../docs/core_catalog/bindings/image.lm2#L67232):**

  ```lm2
  image\libspng\spng_decoded_image_size(input_ctx input_fmt input_len)
  ```

  **C implementation:** [spng.c:5360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5360)

  Source: [spng.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-463) · [LMX adapter: image.lm2:67223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67223) · [example.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=en#line-163)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_990f3d70ee3bd816).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:463 (libspng: spng_decoded_image_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-463) · [LMX adapter: image.lm2:67223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67223)

- [`image\stbi_load`](../../docs/core_catalog/bindings/image.lm2#L77028)

  **Call shape [`stbi_load`](../../docs/core_catalog/bindings/image.lm2#L77028):**

  ```lm2
  image\stb\stbi_load(input_filename input_x input_y input_channels_in_file input_desired_channels)
  ```

  **Implementation in header:** [stb_image.h:1424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1424) · [LMX adapter: image.lm2:77015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77015)

  Source: [stb_image.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-469) · [LMX adapter: image.lm2:77015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77015)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_ef4d228ee73a8300).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:469 (stb: stbi_load)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-469) · [LMX adapter: image.lm2:77015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77015)

- [`image\stbi_load_16`](../../docs/core_catalog/bindings/image.lm2#L77045)

  **Call shape [`stbi_load_16`](../../docs/core_catalog/bindings/image.lm2#L77045):**

  ```lm2
  image\stb\stbi_load_16(input_filename input_x input_y input_channels_in_file input_desired_channels)
  ```

  **Implementation in header:** [stb_image.h:1454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1454) · [LMX adapter: image.lm2:77032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77032)

  Source: [stb_image.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-491) · [LMX adapter: image.lm2:77032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77032)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_f3d1c88d30a1d8ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:491 (stb: stbi_load_16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-491) · [LMX adapter: image.lm2:77032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77032)

- [`image\stbi_load_16_from_memory`](../../docs/core_catalog/bindings/image.lm2#L78031)

  /////////////////////////////////

  **Call shape [`stbi_load_16_from_memory`](../../docs/core_catalog/bindings/image.lm2#L78031):**

  ```lm2
  image\stb\stbi_load_16_from_memory(input_buffer input_len input_x input_y input_channels_in_file input_desired_channels)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  16-bits-per-channel interface

  </details>

  **Implementation in header:** [stb_image.h:1467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1467) · [LMX adapter: image.lm2:78015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78015)

  Source: [stb_image.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-482) · [LMX adapter: image.lm2:78015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78015) · [stb_image.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-487) · [LMX adapter: image.lm2:78015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78015)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_1a22a48a124f22b0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:487 (stb: stbi_load_16_from_memory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-487) · [LMX adapter: image.lm2:78015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78015)

- [`image\stbi_load_from_memory`](../../docs/core_catalog/bindings/image.lm2#L78011)

  /////////////////////////////////

  **Call shape [`stbi_load_from_memory`](../../docs/core_catalog/bindings/image.lm2#L78011):**

  ```lm2
  image\stb\stbi_load_from_memory(input_buffer input_len input_x input_y input_channels_in_file input_desired_channels)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  8-bits-per-channel interface

  </details>

  **Implementation in header:** [stb_image.h:1484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1484) · [LMX adapter: image.lm2:77995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77995)

  Source: [stb_image.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-460) · [LMX adapter: image.lm2:77995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77995) · [stb_image.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-465) · [LMX adapter: image.lm2:77995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77995)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_063ce5573bf961ee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:465 (stb: stbi_load_from_memory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-465) · [LMX adapter: image.lm2:77995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77995)

- [`image\stbi_loadf`](../../docs/core_catalog/bindings/image.lm2#L77011)

  **Call shape [`stbi_loadf`](../../docs/core_catalog/bindings/image.lm2#L77011):**

  ```lm2
  image\stb\stbi_loadf(input_filename input_x input_y input_channels_in_file input_desired_channels)
  ```

  **Implementation in header:** [stb_image.h:1551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1551) · [LMX adapter: image.lm2:76998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76998)

  Source: [stb_image.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-504) · [LMX adapter: image.lm2:76998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76998)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_e47d197b591ac2dc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:504 (stb: stbi_loadf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-504) · [LMX adapter: image.lm2:76998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76998)

- [`image\stbi_loadf_from_memory`](../../docs/core_catalog/bindings/image.lm2#L77991)

  /////////////////////////////////

  **Call shape [`stbi_loadf_from_memory`](../../docs/core_catalog/bindings/image.lm2#L77991):**

  ```lm2
  image\stb\stbi_loadf_from_memory(input_buffer input_len input_x input_y input_channels_in_file input_desired_channels)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  float-per-channel interface

  </details>

  **Implementation in header:** [stb_image.h:1533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1533) · [LMX adapter: image.lm2:77975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77975)

  Source: [stb_image.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-495) · [LMX adapter: image.lm2:77975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77975) · [stb_image.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-500) · [LMX adapter: image.lm2:77975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77975)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_2ecb151984dd9342).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:500 (stb: stbi_loadf_from_memory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-500) · [LMX adapter: image.lm2:77975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77975)

- [`image\stbi_set_flip_vertically_on_load`](../../docs/core_catalog/bindings/image.lm2#L76583)

  flip the image vertically, so the first pixel in the output array is the bottom left

  **Call shape [`stbi_set_flip_vertically_on_load`](../../docs/core_catalog/bindings/image.lm2#L76583):**

  ```lm2
  image\stb\stbi_set_flip_vertically_on_load(input_flag_true_if_should_flip)
  ```

  **Implementation in header:** [stb_image.h:1179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1179) · [LMX adapter: image.lm2:76578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76578)

  Source: [stb_image.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-581) · [LMX adapter: image.lm2:76578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76578) · [stb_image.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-582) · [LMX adapter: image.lm2:76578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76578)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_f6a8bf57c199493f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:582 (stb: stbi_set_flip_vertically_on_load)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-582) · [LMX adapter: image.lm2:76578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76578)

- [`image\stbi_set_flip_vertically_on_load_thread`](../../docs/core_catalog/bindings/image.lm2#L76588)

  **Call shape [`stbi_set_flip_vertically_on_load_thread`](../../docs/core_catalog/bindings/image.lm2#L76588):**

  ```lm2
  image\stb\stbi_set_flip_vertically_on_load_thread(input_flag_true_if_should_flip)
  ```

  **Implementation in header:** [stb_image.h:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1189) · [LMX adapter: image.lm2:76578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76578)

  Source: [stb_image.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-589) · [LMX adapter: image.lm2:76578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76578) · [stb_image.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-589) · [LMX adapter: image.lm2:76578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76578)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_8aaf4d9f0d959019).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:589 (stb: stbi_set_flip_vertically_on_load_thread)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-589) · [LMX adapter: image.lm2:76578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76578)

- [`image\stbi_set_unpremultiply_on_load`](../../docs/core_catalog/bindings/image.lm2#L76599)

  for image formats that explicitly notate that they have premultiplied alpha, we just return the colors as stored in the file. set this flag to force unpremultiplication. results are undefined if the unpremultiply overflow.

  **Call shape [`stbi_set_unpremultiply_on_load`](../../docs/core_catalog/bindings/image.lm2#L76599):**

  ```lm2
  image\stb\stbi_set_unpremultiply_on_load(input_flag_true_if_should_unpremultiply)
  ```

  **Implementation in header:** [stb_image.h:5077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-5077) · [LMX adapter: image.lm2:76592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76592)

  Source: [stb_image.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-572) · [LMX adapter: image.lm2:76592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76592) · [stb_image.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-575) · [LMX adapter: image.lm2:76592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76592)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_fe812cfdf83974c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:575 (stb: stbi_set_unpremultiply_on_load)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-575) · [LMX adapter: image.lm2:76592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76592)

- [`image\stbi_set_unpremultiply_on_load_thread`](../../docs/core_catalog/bindings/image.lm2#L76608)

  as above, but only applies to images loaded on the thread that calls the function this function is only available if your compiler supports thread-local variables; calling it will fail to link if your compiler doesn't

  **Call shape [`stbi_set_unpremultiply_on_load_thread`](../../docs/core_catalog/bindings/image.lm2#L76608):**

  ```lm2
  image\stb\stbi_set_unpremultiply_on_load_thread(input_flag_true_if_should_unpremultiply)
  ```

  **Implementation in header:** [stb_image.h:5094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-5094) · [LMX adapter: image.lm2:76592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76592)

  Source: [stb_image.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-584) · [LMX adapter: image.lm2:76592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76592) · [stb_image.h:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-587) · [LMX adapter: image.lm2:76592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76592)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_ef438d1748b09964).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:587 (stb: stbi_set_unpremultiply_on_load_thread)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-587) · [LMX adapter: image.lm2:76592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76592)

- [`image\stbi_zlib_decode_buffer`](../../docs/core_catalog/bindings/image.lm2#L77578)

  **Call shape [`stbi_zlib_decode_buffer`](../../docs/core_catalog/bindings/image.lm2#L77578):**

  ```lm2
  image\stb\stbi_zlib_decode_buffer(input_obuffer input_olen input_ibuffer input_ilen)
  ```

  Source: [stb_image.h:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-596) · [LMX adapter: image.lm2:77567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77567) · [stb_image.h:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-596) · [LMX adapter: image.lm2:77567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77567)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_a9e633ae3dc3039a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:596 (stb: stbi_zlib_decode_buffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-596) · [LMX adapter: image.lm2:77567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77567)

- [`image\stbi_zlib_decode_malloc`](../../docs/core_catalog/bindings/image.lm2#L76948)

  **Call shape [`stbi_zlib_decode_malloc`](../../docs/core_catalog/bindings/image.lm2#L76948):**

  ```lm2
  image\stb\stbi_zlib_decode_malloc(input_buffer input_len input_outlen)
  ```

  Source: [stb_image.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-595) · [LMX adapter: image.lm2:76939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76939) · [stb_image.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-595) · [LMX adapter: image.lm2:76939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76939)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_6769853cc17a587f).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:595 (stb: stbi_zlib_decode_malloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-595) · [LMX adapter: image.lm2:76939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76939)

- [`image\stbi_zlib_decode_malloc_guesssize`](../../docs/core_catalog/bindings/image.lm2#L76916)

  ZLIB client - used by PNG, available for other purposes

  **Call shape [`stbi_zlib_decode_malloc_guesssize`](../../docs/core_catalog/bindings/image.lm2#L76916):**

  ```lm2
  image\stb\stbi_zlib_decode_malloc_guesssize(input_buffer input_len input_initial_size input_outlen)
  ```

  <a id="worked-capi_ea955e0063a4c42e"></a>
  **LMX example · `stbi_zlib_decode_malloc_guesssize`**

  Save the address returned by `stbi_zlib_decode_malloc_guesssize` and check it before accessing the data.

  ```lm2
  @char: address := image\stb\stbi_zlib_decode_malloc_guesssize(buffer len initial_size outlen)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **Implementation in header:** [stb_image.h:4600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-4600) · [LMX adapter: image.lm2:76904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76904)

  Source: [stb_image.h:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-591) · [LMX adapter: image.lm2:76904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76904) · [stb_image.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-593) · [LMX adapter: image.lm2:76904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76904)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_ea955e0063a4c42e).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:593 (stb: stbi_zlib_decode_malloc_guesssize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-593) · [LMX adapter: image.lm2:76904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76904)

<a id="example-capi_b4fa37c89c11a23d"></a>
#### LMX example · `WebPGetDecoderVersion`

WebP encodes its decoder version in three bytes. For example, 1.6.0 is `0x010600`.

```lm2
WebpMajorVersion:
    return: int
    run:
        int: version := image\libwebp\WebPGetDecoderVersion()
        return: version >> 16
```

Shifting right by two bytes leaves 1, identifying the major decoder series.

[`WebPGetDecoderVersion`](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_b4fa37c89c11a23d) · [Reference inputs](../../docs/core_catalog/bindings/media_libwebp.help.lm2#L42) · [Call check](../../docs/core_catalog/bindings/media_libwebp.help.lm2#L54)

**Practical examples**

- [Preserve RGBA losslessly in WebP](../../docs/core_catalog/bindings/help/media_libwebp.md#scenario-more_systems_webp_lossless)

<a id="example-capi_aaeba1d4aaa853bc"></a>
#### LMX example · `cp_inflate`

The DEFLATE block contains the hexadecimal bytes `01 03 00 FC FF 61 62 63`. Reserve three bytes for the output.

```lm2
UnpackLetters:
    @: block
    @: letters
    return: int
    run:
        int: packedBytes := 8
        int: capacity := 3
        return: image\cute_png\cp_inflate(block packedBytes letters capacity)
```

On a return value of 1, `letters` contains `abc`. The first five input bytes described the block and its length.

[`cp_inflate`](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#method-capi_aaeba1d4aaa853bc) · [Reference inputs](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lm2#L66) · [Call check](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lm2#L88)

**Practical examples**

- [Premultiply PNG colour by opacity](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#scenario-more_systems_cute_png_alpha)

<a id="example-capi_3d56ff4bdb00c6eb"></a>
#### LMX example · `qoi_decode`

Supply the QOI decoder with 22 zero bytes, space for an image descriptor and a request for four output channels.

```lm2
DecodeInvalidHeader:
    const: @: data
    @image\qoi\qoi_desc: descriptor
    return: @
    run:
        int: size := 22
        int: channels := 4
        return: image\qoi\qoi_decode(data size descriptor channels)
```

With no QOI signature, decoding returns a null pointer. Discard the descriptor fields on this error path.

[`qoi_decode`](../../docs/core_catalog/bindings/help/graphics_qoi.md#method-capi_3d56ff4bdb00c6eb) · [Reference inputs](../../docs/core_catalog/bindings/graphics_qoi.help.lm2#L60) · [Call check](../../docs/core_catalog/bindings/graphics_qoi.help.lm2#L76)

**Practical examples**

- [Preserve transparent pixels in QOI](../../docs/core_catalog/bindings/help/graphics_qoi.md#scenario-more_systems_qoi_pixels)

<a id="example-capi_990f3d70ee3bd816"></a>
#### LMX example · `spng_decoded_image_size`

Load a 1 × 1 PNG into the decoder. Select RGBA8 (code 1), which uses four bytes for colour and opacity. Reserve a size field.

```lm2
PixelStorage:
    @image\libspng\spng_ctx: decoder
    @size_t: byteCount
    return: int
    run:
        int: format := 1
        return: image\libspng\spng_decoded_image_size(decoder format byteCount)
```

On success the function returns 0 and writes 4 to `byteCount`. Read the output size only after checking the status.

[`spng_decoded_image_size`](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_990f3d70ee3bd816) · [Reference inputs](../../docs/core_catalog/bindings/graphics_libspng.help.lm2#L61) · [Call check](../../docs/core_catalog/bindings/graphics_libspng.help.lm2#L82)

**Practical examples**

- [Size a buffer and decode PNG with libspng](../../docs/core_catalog/bindings/help/graphics_libspng.md#scenario-more_systems_spng_decode)

<a id="family-decoding-container"></a>
### Image setup and buffer release

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `bmp`, `ico` | BMP or ICO-container description filled by input analysis. |
| `data`, `size` | BMP/ICO input bytes and length. |
| `fname`, `filename` | GIF/QOI filename to load. |
| `desc`, `channels` | Output QOI description and requested channel count. |
| `buffer` | Decoded-buffer description whose storage WebPFreeDecBuffer releases. |

- [`image\WebPFreeDecBuffer`](../../docs/core_catalog/bindings/image.lm2#L70604)

  Free any memory associated with the buffer. Must always be called last.

  **Call shape [`WebPFreeDecBuffer`](../../docs/core_catalog/bindings/image.lm2#L70604):**

  ```lm2
  image\libwebp\WebPFreeDecBuffer(input_buffer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Free any memory associated with the buffer. Must always be called last.

  Note: doesn't free the 'buffer' structure itself.

  </details>

  **C implementation:** [buffer_dec.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fbuffer_dec.c&lang=en#line-242)

  Source: [decode.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-228) · [LMX adapter: image.lm2:70598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70598) · [decode.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-230) · [LMX adapter: image.lm2:70598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70598)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_d20537252f8d2b7d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\bmp_analyse`](../../docs/core_catalog/bindings/image.lm2#L66657)

  Analyse a BMP prior to decoding.

  **Result:** BMP_OK on success or error code on faliure.

  **Call shape [`bmp_analyse`](../../docs/core_catalog/bindings/image.lm2#L66657):**

  ```lm2
  image\libnsbmp\bmp_analyse(input_bmp input_size input_data)
  ```

  <a id="worked-capi_8759baff11e227d5"></a>
  **LMX example · `bmp_analyse`**

  Collect the inputs of `bmp_analyse` in one method description.

  ```lm2
  ReadBmpAnalyse:
      @image\libnsbmp\bmp_image: bmp
      size_t: size
      @uint8_t: data
      return: image\libnsbmp\bmp_result
      run:
          return: image\libnsbmp\bmp_analyse(bmp size data)
  ```

  Calling `run` yields a `bmp_result` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  This will scan the data provided and perform checks to ensure the data is a
  valid BMP and prepare the bitmap image structure ready for decode.

  This function must be called and resturn BMP_OK before bmp_decode() as it
  prepares the bmp internal state for the decode process.

  exported interface documented in libnsbmp.h

  </details>

  **C implementation:** [libnsbmp.c:1239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=en#line-1239)

  Source: [libnsbmp.c:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=en#line-1238) · [libnsbmp.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=en#line-161) · [LMX adapter: image.lm2:66646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66646)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.md#method-capi_8759baff11e227d5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: BMP file format](https://en.wikipedia.org/wiki/BMP_file_format) · [C source: libnsbmp.h:175 (libnsbmp: bmp_analyse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=en#line-175) · [LMX adapter: image.lm2:66646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66646)

- [`image\gd_open_gif`](../../docs/core_catalog/bindings/image.lm2#L2561)

  **Call shape [`gd_open_gif`](../../docs/core_catalog/bindings/image.lm2#L2561):**

  ```lm2
  image\gifdec\gd_open_gif(input_fname)
  ```

  **C implementation:** [gifdec.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=en#line-41)

  Source: [gifdec.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=en#line-45) · [LMX adapter: image.lm2:2556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2556) · [gifdec.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=en#line-45) · [LMX adapter: image.lm2:2556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2556)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_gifdec.md#method-capi_3f53eb9c0fa1f275).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [C source: gifdec.h:45 (gifdec: gd_open_gif)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=en#line-45) · [LMX adapter: image.lm2:2556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2556)

  <a id="scenario-more_systems_gif_single_frame"></a>
  **Read a GIF frame and rewind**

  Write a minimal one-red-pixel GIF to a temporary file. gifdec reads frames sequentially and expands its palette into RGB.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"
  include: "fixtures/more_systems_media.lm3"

  MoreSystemsGifSingleFrame:
      return: int
      run:
          @Standard\File: file := Standard\fopen("pixel.gif" "wb")
          Standard\assert(file != 0 && Standard\fwrite(@SystemsFixtures\gif[0] 1 length(SystemsFixtures\gif) file) = length(SystemsFixtures\gif))
          Standard\assert(Standard\fclose(file) = 0)
          @image\gifdec\gd_GIF: gif := image\gifdec\gd_open_gif("pixel.gif")
          Standard\assert(gif != 0 && gif\width = 1 && gif\height = 1)
          [3]uchar: rgb
          Standard\assert(image\gifdec\gd_get_frame(gif) = 1)
          image\gifdec\gd_render_frame(gif @rgb[0])
          Standard\assert(rgb[0] = 255 && rgb[1] = 0 && rgb[2] = 0)
          Standard\assert(image\gifdec\gd_get_frame(gif) = 0)
          image\gifdec\gd_rewind(gif)
          Standard\assert(image\gifdec\gd_get_frame(gif) = 1)
          image\gifdec\gd_close_gif(gif)
          Standard\assert(Standard\remove("pixel.gif") = 0)
          Standard\puts("GIF: red frame, end, rewind")
          return: 0
  ```

  The first frame produces (255, 0, 0), followed by end of stream. Rewinding makes that frame available again.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_gif_single_frame.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_gif_single_frame.lm3&lang=en&ref=main#line-1)

- [`image\ico_analyse`](../../docs/core_catalog/bindings/image.lm2#L66702)

  Analyse an ICO prior to decoding.

  **Result:** BMP_OK on success

  **Call shape [`ico_analyse`](../../docs/core_catalog/bindings/image.lm2#L66702):**

  ```lm2
  image\libnsbmp\ico_analyse(input_ico input_size input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function will scan the data provided and perform checks to ensure the
  data is a valid ICO.

  This function must be called before ico_find().

  exported interface documented in libnsbmp.h

  </details>

  **C implementation:** [libnsbmp.c:1261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=en#line-1261)

  Source: [libnsbmp.c:1260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=en#line-1260) · [libnsbmp.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=en#line-177) · [LMX adapter: image.lm2:66691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66691)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.md#method-capi_2baf7620b7ee73b3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: BMP file format](https://en.wikipedia.org/wiki/BMP_file_format) · [C source: libnsbmp.h:190 (libnsbmp: ico_analyse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=en#line-190) · [LMX adapter: image.lm2:66691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66691)

- [`image\qoi_read`](../../docs/core_catalog/bindings/image.lm2#L73176)

  Read and decode a QOI image from the file system. If channels is 0, the number of channels from the file header is used. If channels is 3 or 4 the output format will be forced into this number of channels.

  **Upstream usage excerpt:**

  ```c

          pixels = (void *)stbi_load(argv[1], &w, &h, NULL, channels);
  }
  else if (STR_ENDS_WITH(argv[1], ".qoi")) {
          qoi_desc desc;
          pixels = qoi_read(argv[1], &desc, 0);
          channels = desc.channels;
          w = desc.width;
          h = desc.height;
  }

  if (pixels == NULL) {
          printf("Couldn't load/decode %s\n", argv[1]);
  ```

  Supply a PNG or QOI input and an output filename ending in .png or .qoi. Example license — MIT.

  **Call shape [`qoi_read`](../../docs/core_catalog/bindings/image.lm2#L73176):**

  ```lm2
  image\qoi\qoi_read(input_filename input_desc input_channels)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The function either returns NULL on failure (invalid data, or malloc or fopen
  failed) or a pointer to the decoded pixels. On success, the qoi_desc struct
  will be filled with the description from the file header.

  The returned pixel data should be free()d after use.

  </details>

  **Implementation in header:** [qoi.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-619) · [LMX adapter: image.lm2:73165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73165)

  Source: [qoi.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-255) · [LMX adapter: image.lm2:73165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73165) · [qoi.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-265) · [LMX adapter: image.lm2:73165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73165)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_qoi.md#method-capi_0f9e4e5c78e5c435).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QOI (image format)](https://en.wikipedia.org/wiki/QOI_%28image_format%29) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [C source: qoi.h:265 (qoi: qoi_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-265) · [LMX adapter: image.lm2:73165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73165)

[All operator groups](../operators.en.md) · [Images](image.en.md)
