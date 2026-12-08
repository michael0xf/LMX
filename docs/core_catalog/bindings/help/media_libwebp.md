# media:libwebp — method reference

Pinned source version: `1.6.0`. License: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_17429466862cc877"></a>
## `SharpYuvComputeConversionMatrix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `yuv_color_space` | `@const_SharpYuvColorSpace` | YUV colour-space definition containing luma coefficients, sample depth and range. † |
| `matrix` | `@SharpYuvConversionMatrix` | Destination for the calculated RGB-to-YUV conversion coefficients. † |

```c
SHARPYUV_EXTERN void SharpYuvComputeConversionMatrix ( const SharpYuvColorSpace * yuv_color_space , SharpYuvConversionMatrix * matrix )
```

Fills in 'matrix' for the given YUVColorSpace.

**Native result:** `void`.

**Call shape [`SharpYuvComputeConversionMatrix`](../image.lm2#L70466):**

```lm2
image\libwebp\SharpYuvComputeConversionMatrix(input_yuv_color_space input_matrix)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sharpyuv_csp.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv_csp.c&lang=en#line-22)

Source: [sharpyuv_csp.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv_csp.h#L37) · [sharpyuv_csp.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv_csp.h#L38)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_aa936809a761bd06"></a>
## `SharpYuvConvert`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r_ptr` | `const_void_ptr` | pointers to the source r, g and b channels. Should point to uint8_t buffers if rgb_bit_depth is 8, or uint16_t buffers otherwise. (argument 1 of the source group `r_ptr, g_ptr, b_ptr`). |
| `g_ptr` | `const_void_ptr` | pointers to the source r, g and b channels. Should point to uint8_t buffers if rgb_bit_depth is 8, or uint16_t buffers otherwise. (argument 2 of the source group `r_ptr, g_ptr, b_ptr`). |
| `b_ptr` | `const_void_ptr` | pointers to the source r, g and b channels. Should point to uint8_t buffers if rgb_bit_depth is 8, or uint16_t buffers otherwise. (argument 3 of the source group `r_ptr, g_ptr, b_ptr`). |
| `rgb_step` | `int` | distance in bytes between two horizontally adjacent pixels on the |
| `rgb_stride` | `int` | distance in bytes between two vertically adjacent pixels on the |
| `rgb_bit_depth` | `int` | number of bits for each r/g/b value. One of: 8, 10, 12, 16. |
| `y_ptr` | `@` | pointers to the destination y, u and v channels. Should point to uint8_t buffers if yuv_bit_depth is 8, or uint16_t buffers otherwise. (argument 1 of the source group `y_ptr, u_ptr, v_ptr`). |
| `y_stride` | `int` | distance in bytes between two vertically adjacent pixels on the y, u and v channels. If yuv_bit_depth > 8, they should be multiples of 2. (argument 1 of the source group `y_stride, u_stride, v_stride`). |
| `u_ptr` | `@` | pointers to the destination y, u and v channels. Should point to uint8_t buffers if yuv_bit_depth is 8, or uint16_t buffers otherwise. (argument 2 of the source group `y_ptr, u_ptr, v_ptr`). |
| `u_stride` | `int` | distance in bytes between two vertically adjacent pixels on the y, u and v channels. If yuv_bit_depth > 8, they should be multiples of 2. (argument 2 of the source group `y_stride, u_stride, v_stride`). |
| `v_ptr` | `@` | pointers to the destination y, u and v channels. Should point to uint8_t buffers if yuv_bit_depth is 8, or uint16_t buffers otherwise. (argument 3 of the source group `y_ptr, u_ptr, v_ptr`). |
| `v_stride` | `int` | distance in bytes between two vertically adjacent pixels on the y, u and v channels. If yuv_bit_depth > 8, they should be multiples of 2. (argument 3 of the source group `y_stride, u_stride, v_stride`). |
| `yuv_bit_depth` | `int` | number of bits for each y/u/v value. One of: 8, 10, 12. |
| `width` | `int` | width and height of the image in pixels (argument 1 of the source group `width, height`). |
| `height` | `int` | width and height of the image in pixels (argument 2 of the source group `width, height`). |
| `yuv_matrix` | `@const_SharpYuvConversionMatrix` | RGB to YUV conversion matrix. The matrix values typically |

**LMX result type:** `int`.

```c
SHARPYUV_EXTERN int SharpYuvConvert ( const void * r_ptr , const void * g_ptr , const void * b_ptr , int rgb_step , int rgb_stride , int rgb_bit_depth , void * y_ptr , int y_stride , void * u_ptr , int u_stride , void * v_ptr , int v_stride , int yuv_bit_depth , int width , int height , const SharpYuvConversionMatrix * yuv_matrix )
```

Converts RGB to YUV420 using a downsampling algorithm that minimizes artefacts caused by chroma subsampling. This is slower than standard downsampling (averaging of 4 UV values). Assumes that the image will be upsampled using a bilinear filter. If nearest neighbor is used instead, the upsampled image might look worse than with standard downsampling. r_ptr, g_ptr, b_ptr: pointers to the source r, g and b channels. Should point to uint8_t buffers if rgb_bit_depth is 8, or uint16_t buffers otherwise. r, g and b channels. If rgb_bit_depth is > 8, it should be a multiple of 2. r, g, and b channels. If rgb_bit_depth is > 8, it should be a multiple of 2. Note: 16 bit input is truncated to 14 bits before conversion to yuv. y_ptr, u_ptr, v_ptr: pointers to the destination y, u and v channels. Should point to uint8_t buffers if yuv_bit_depth is 8, or uint16_t buffers otherwise. y_stride, u_stride, v_stride: distance in bytes between two vertically adjacent pixels on the y, u and v channels. If yuv_bit_depth > 8, they should be multiples of 2. width, height: width and height of the image in pixels depend on the input's rgb_bit_depth. This function calls SharpYuvConvertWithOptions with a default transfer function of kSharpYuvTransferFunctionSrgb.

**Native result:** `int`.

**Call shape [`SharpYuvConvert`](../image.lm2#L69821):**

```lm2
image\libwebp\SharpYuvConvert(input_r_ptr input_g_ptr input_b_ptr input_rgb_step input_rgb_stride input_rgb_bit_depth input_y_ptr input_y_stride input_u_ptr input_u_stride input_v_ptr input_v_stride input_yuv_bit_depth input_width input_height input_yuv_matrix)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sharpyuv.c:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.c&lang=en#line-482)

Source: [sharpyuv.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L113) · [sharpyuv.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L141) · [sharpyuv.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L119) · [sharpyuv.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L136) · [sharpyuv.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L130) · [sharpyuv.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L133)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_a3f16b6895972261"></a>
## `SharpYuvConvertWithOptions`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r_ptr` | `const_void_ptr` | Input red-channel samples, stored as 8-bit or 16-bit elements according to rgb_bit_depth. † |
| `g_ptr` | `const_void_ptr` | Input green-channel samples, stored as 8-bit or 16-bit elements according to rgb_bit_depth. † |
| `b_ptr` | `const_void_ptr` | Input blue-channel samples, stored as 8-bit or 16-bit elements according to rgb_bit_depth. † |
| `rgb_step` | `int` | Byte distance between horizontally adjacent input pixels for each RGB channel. † |
| `rgb_stride` | `int` | Byte distance between consecutive input rows for each RGB channel. † |
| `rgb_bit_depth` | `int` | Bit depth of an input RGB component: 8, 10, 12 or 16 bits. † |
| `y_ptr` | `@` | Destination luma samples, stored according to yuv_bit_depth. † |
| `y_stride` | `int` | Byte distance between rows of the output luma plane. † |
| `u_ptr` | `@` | Destination U chroma samples, stored according to yuv_bit_depth. † |
| `u_stride` | `int` | Byte distance between rows of the output U chroma plane. † |
| `v_ptr` | `@` | Destination V chroma samples, stored according to yuv_bit_depth. † |
| `v_stride` | `int` | Byte distance between rows of the output V chroma plane. † |
| `yuv_bit_depth` | `int` | Bit depth of an output YUV component: 8, 10 or 12 bits. † |
| `width` | `int` | Image width in pixels before chroma subsampling. † |
| `height` | `int` | Image height in pixels before chroma subsampling. † |
| `options` | `@const_SharpYuvOptions` | Conversion settings selecting the RGB-to-YUV matrix and transfer function. † |

**LMX result type:** `int`.

```c
SHARPYUV_EXTERN int SharpYuvConvertWithOptions ( const void * r_ptr , const void * g_ptr , const void * b_ptr , int rgb_step , int rgb_stride , int rgb_bit_depth , void * y_ptr , int y_stride , void * u_ptr , int u_stride , void * v_ptr , int v_stride , int yuv_bit_depth , int width , int height , const SharpYuvOptions * options )
```

**Native result:** `int`.

**Call shape [`SharpYuvConvertWithOptions`](../image.lm2#L69861):**

```lm2
image\libwebp\SharpYuvConvertWithOptions(input_r_ptr input_g_ptr input_b_ptr input_rgb_step input_rgb_stride input_rgb_bit_depth input_y_ptr input_y_stride input_u_ptr input_u_stride input_v_ptr input_v_stride input_yuv_bit_depth input_width input_height input_options)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sharpyuv.c:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.c&lang=en#line-510)

Source: [sharpyuv.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L168)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_5306b2a0a522c21d"></a>
## `SharpYuvGetConversionMatrix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `matrix_type` | `SharpYuvMatrixType` | Identifier of the predefined YUV colour-space matrix to select. † |

**LMX result type:** `@const_SharpYuvConversionMatrix`.

```c
SHARPYUV_EXTERN const SharpYuvConversionMatrix * SharpYuvGetConversionMatrix ( SharpYuvMatrixType matrix_type )
```

Returns a pointer to a matrix for one of the predefined colorspaces.

**Native result:** `const SharpYuvConversionMatrix *`.

**Call shape [`SharpYuvGetConversionMatrix`](../image.lm2#L68662):**

```lm2
image\libwebp\SharpYuvGetConversionMatrix(input_matrix_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sharpyuv_csp.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv_csp.c&lang=en#line-99)

Source: [sharpyuv_csp.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv_csp.h#L57) · [sharpyuv_csp.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv_csp.h#L58)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_923c374bd2f7b612"></a>
## `SharpYuvGetVersion`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
SHARPYUV_EXTERN int SharpYuvGetVersion ( void )
```

Returns the library's version number, packed in hexadecimal. See SHARPYUV_VERSION.

**Native result:** `int`.

**Call shape [`SharpYuvGetVersion`](../image.lm2#L71056):**

```lm2
image\libwebp\SharpYuvGetVersion()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [sharpyuv.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.c&lang=en#line-29)

Source: [sharpyuv.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L64) · [sharpyuv.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L66)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_59aa25eea6cdbcaa"></a>
## `SharpYuvOptionsInit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `yuv_matrix` | `@const_SharpYuvConversionMatrix` | RGB-to-YUV coefficient matrix retained in the conversion options. † |
| `options` | `@SharpYuvOptions` | Destination options object initialized with the matrix and default transfer function. † |

**LMX result type:** `int`.

```c
static SHARPYUV_INLINE int SharpYuvOptionsInit ( const SharpYuvConversionMatrix * yuv_matrix , SharpYuvOptions * options )
```

Should always be called, to initialize a fresh SharpYuvOptions structure before modification. SharpYuvOptionsInit() must have succeeded before using the 'options' object.

**Native result:** `SHARPYUV_INLINE int`.

**Call shape [`SharpYuvOptionsInit`](../image.lm2#L70480):**

```lm2
image\libwebp\SharpYuvOptionsInit(input_yuv_matrix input_options)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sharpyuv.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=en#line-163)

Source: [sharpyuv.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L160) · [sharpyuv.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L163)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_ec3ae1364141ef06"></a>
## `SharpYuvOptionsInitInternal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_SharpYuvConversionMatrix` | RGB-to-YUV coefficient matrix retained in the conversion options. † |
| `arg2` | `@SharpYuvOptions` | Destination options object initialized with the matrix and default transfer function. † |
| `arg3` | `int` | Caller ABI version used to check compatibility with the linked SharpYuv library. † |

**LMX result type:** `int`.

```c
SHARPYUV_EXTERN int SharpYuvOptionsInitInternal ( const SharpYuvConversionMatrix * , SharpYuvOptions * , int )
```

Internal, version-checked, entry point

**Native result:** `int`.

**Call shape [`SharpYuvOptionsInitInternal`](../image.lm2#L70495):**

```lm2
image\libwebp\SharpYuvOptionsInitInternal(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sharpyuv.c:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.c&lang=en#line-495)

Source: [sharpyuv.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L156) · [sharpyuv.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L157) · [sharpyuv.c:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.c#L495)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_66075bf45dd6b172"></a>
## `WebPAnimDecoderDelete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@WebPAnimDecoder` | (in/out) decoder instance to be deleted |

```c
WEBP_EXTERN void WebPAnimDecoderDelete ( WebPAnimDecoder * dec )
```

Deletes the WebPAnimDecoder object. Parameters: dec - (in/out) decoder instance to be deleted

**Native result:** `void`.

**Call shape [`WebPAnimDecoderDelete`](../image.lm2#L71112):**

```lm2
image\libwebp\WebPAnimDecoderDelete(input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [anim_decode.c:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=en#line-473)

Source: [demux.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L360) · [demux.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L363) · [demux.h:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L362)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_18d57f56c95fea96"></a>
## `WebPAnimDecoderGetDemuxer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_WebPAnimDecoder` | (in) decoder instance from which the demuxer object is to be fetched. |

**LMX result type:** `@WEBP_NODISCARD_const_WebPDemuxer`.

```c
WEBP_NODISCARD WEBP_EXTERN const WebPDemuxer * WebPAnimDecoderGetDemuxer ( const WebPAnimDecoder * dec )
```

Grab the internal demuxer object. Getting the demuxer object can be useful if one wants to use operations only available through demuxer; e.g. to get XMP/EXIF/ICC metadata. The returned demuxer object is owned by 'dec' and is valid only until the next call to WebPAnimDecoderDelete().

Parameters:
dec - (in) decoder instance from which the demuxer object is to be fetched.

**Native result:** `WEBP_NODISCARD const WebPDemuxer *`.

**Call shape [`WebPAnimDecoderGetDemuxer`](../image.lm2#L71435):**

```lm2
image\libwebp\WebPAnimDecoderGetDemuxer(input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [anim_decode.c:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=en#line-468)

Source: [demux.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L349) · [demux.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L357) · [demux.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L356)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_02dde58c9e069586"></a>
## `WebPAnimDecoderGetInfo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_WebPAnimDecoder` | (in) decoder instance to get information from. |
| `info` | `@WebPAnimInfo` | (out) global information fetched from the animation. |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPAnimDecoderGetInfo ( const WebPAnimDecoder * dec , WebPAnimInfo * info )
```

Get global information about the animation. Parameters: dec - (in) decoder instance to get information from. info - (out) global information fetched from the animation.

**Result:** True on success.

**Call shape [`WebPAnimDecoderGetInfo`](../image.lm2#L70510):**

```lm2
image\libwebp\WebPAnimDecoderGetInfo(input_dec input_info)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [anim_decode.c:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=en#line-153)

Source: [demux.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L307) · [demux.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L313) · [demux.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L309) · [demux.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L310)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_13a135dceeaaa027"></a>
## `WebPAnimDecoderGetNext`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@WebPAnimDecoder` | (in/out) decoder instance from which the next frame is to be fetched. |
| `buf` | `@@uint8_t` | (out) decoded frame. |
| `timestamp` | `@int` | (out) timestamp of the frame in milliseconds. |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPAnimDecoderGetNext ( WebPAnimDecoder * dec , uint8_t * * buf , int * timestamp )
```

Fetch the next frame from 'dec' based on options supplied to WebPAnimDecoderNew(). This will be a fully reconstructed canvas of size 'canvas_width * 4 * canvas_height', and not just the frame sub-rectangle. The returned buffer 'buf' is valid only until the next call to WebPAnimDecoderGetNext(), WebPAnimDecoderReset() or WebPAnimDecoderDelete(). Parameters: dec - (in/out) decoder instance from which the next frame is to be fetched. buf - (out) decoded frame. timestamp - (out) timestamp of the frame in milliseconds.

**Result:** False if any of the arguments are NULL, or if there is a parsing or
decoding error, or if there are no more frames. Otherwise, returns true.

**Call shape [`WebPAnimDecoderGetNext`](../image.lm2#L69929):**

```lm2
image\libwebp\WebPAnimDecoderGetNext(input_dec input_buf input_timestamp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [anim_decode.c:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=en#line-331)

Source: [demux.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L316) · [demux.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L328) · [demux.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L323) · [demux.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L322) · [demux.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L324)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_dfcac8f66bb386c1"></a>
## `WebPAnimDecoderHasMoreFrames`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_WebPAnimDecoder` | (in) decoder instance to be checked. |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPAnimDecoderHasMoreFrames ( const WebPAnimDecoder * dec )
```

Check if there are more frames left to decode. Parameters: dec - (in) decoder instance to be checked.

**Result:** True if 'dec' is not NULL and some frames are yet to be decoded.
Otherwise, returns false.

**Call shape [`WebPAnimDecoderHasMoreFrames`](../image.lm2#L71423):**

```lm2
image\libwebp\WebPAnimDecoderHasMoreFrames(input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [anim_decode.c:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=en#line-453)

Source: [demux.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L332) · [demux.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L338) · [demux.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L334)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_95db820e57ddacec"></a>
## `WebPAnimDecoderNew`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `webp_data` | `@const_WebPData` | (in) WebP bitstream. This should remain unchanged during the lifetime of the output WebPAnimDecoder object. |
| `dec_options` | `@const_WebPAnimDecoderOptions` | (in) decoding options. Can be passed NULL to choose reasonable defaults (in particular, color mode MODE_RGBA will be picked). |

**LMX result type:** `@WEBP_NODISCARD_WEBP_INLINE_WebPAnimDecoder`.

```c
WEBP_NODISCARD static WEBP_INLINE WebPAnimDecoder * WebPAnimDecoderNew ( const WebPData * webp_data , const WebPAnimDecoderOptions * dec_options )
```

Creates and initializes a WebPAnimDecoder object. Parameters: webp_data - (in) WebP bitstream. This should remain unchanged during the lifetime of the output WebPAnimDecoder object. dec_options - (in) decoding options. Can be passed NULL to choose reasonable defaults (in particular, color mode MODE_RGBA will be picked).

**Result:** A pointer to the newly created WebPAnimDecoder object, or NULL in case of
parsing error, invalid option or memory error.

**Call shape [`WebPAnimDecoderNew`](../image.lm2#L70643):**

```lm2
image\libwebp\WebPAnimDecoderNew(input_webp_data input_dec_options)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [demux.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-291)

Source: [demux.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L281) · [demux.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L291) · [demux.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L285) · [demux.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L283)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_e22a86c2433a1f0e"></a>
## `WebPAnimDecoderNewInternal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_WebPData` | WebP byte-buffer descriptor containing data and its length. † |
| `arg2` | `@const_WebPAnimDecoderOptions` | Animation decoder settings, including output colour mode and threading choice. † |
| `arg3` | `int` | Caller ABI version checked against the linked WebP library. † |

**LMX result type:** `@WEBP_NODISCARD_WebPAnimDecoder`.

```c
WEBP_NODISCARD WEBP_EXTERN WebPAnimDecoder * WebPAnimDecoderNewInternal ( const WebPData * , const WebPAnimDecoderOptions * , int )
```

Internal, version-checked, entry point.

**Native result:** `WEBP_NODISCARD WebPAnimDecoder *`.

**Call shape [`WebPAnimDecoderNewInternal`](../image.lm2#L70658):**

```lm2
image\libwebp\WebPAnimDecoderNewInternal(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [anim_decode.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=en#line-99)

Source: [demux.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L277) · [demux.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L278) · [anim_decode.c:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/demux/anim_decode.c#L99)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_942e9c1c9740dc84"></a>
## `WebPAnimDecoderOptionsInit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec_options` | `@WebPAnimDecoderOptions` | Animation decoder settings, including output colour mode and threading choice. † |

**LMX result type:** `WEBP_NODISCARD_WEBP_INLINE_int`.

```c
WEBP_NODISCARD static WEBP_INLINE int WebPAnimDecoderOptionsInit ( WebPAnimDecoderOptions * dec_options )
```

Should always be called, to initialize a fresh WebPAnimDecoderOptions structure before modification. Returns false in case of version mismatch. WebPAnimDecoderOptionsInit() must have succeeded before using the 'dec_options' object.

**Native result:** `WEBP_NODISCARD WEBP_INLINE int`.

**Call shape [`WebPAnimDecoderOptionsInit`](../image.lm2#L71133):**

```lm2
image\libwebp\WebPAnimDecoderOptionsInit(input_dec_options)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [demux.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-271)

Source: [demux.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L267) · [demux.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L271)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_30b8d87f1888b07c"></a>
## `WebPAnimDecoderOptionsInitInternal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@WebPAnimDecoderOptions` | Animation decoder settings, including output colour mode and threading choice. † |
| `arg2` | `int` | Caller ABI version checked against the linked WebP library. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPAnimDecoderOptionsInitInternal ( WebPAnimDecoderOptions * , int )
```

Internal, version-checked, entry point.

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPAnimDecoderOptionsInitInternal`](../image.lm2#L69909):**

```lm2
image\libwebp\WebPAnimDecoderOptionsInitInternal(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [anim_decode.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=en#line-64)

Source: [demux.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L263) · [demux.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L264) · [anim_decode.c:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/demux/anim_decode.c#L64)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_98afffb434fd0f73"></a>
## `WebPAnimDecoderReset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@WebPAnimDecoder` | (in/out) decoder instance to be reset |

```c
WEBP_EXTERN void WebPAnimDecoderReset ( WebPAnimDecoder * dec )
```

Resets the WebPAnimDecoder object, so that next call to WebPAnimDecoderGetNext() will restart decoding from 1st frame. This would be helpful when all frames need to be decoded multiple times (e.g. info.loop_count times) without destroying and recreating the 'dec' object. Parameters: dec - (in/out) decoder instance to be reset

**Native result:** `void`.

**Call shape [`WebPAnimDecoderReset`](../image.lm2#L71120):**

```lm2
image\libwebp\WebPAnimDecoderReset(input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [anim_decode.c:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=en#line-458)

Source: [demux.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L341) · [demux.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L347) · [demux.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L346)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_8ac153563341d092"></a>
## `WebPAnimEncoderAdd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enc` | `@WebPAnimEncoder` | (in/out) object to which the frame is to be added. |
| `frame` | `@struct_WebPPicture` | (in/out) frame data in ARGB or YUV(A) format. If it is in YUV(A) format, it will be converted to ARGB, which incurs a small loss. |
| `timestamp_ms` | `int` | (in) timestamp of this frame in milliseconds. Duration of a frame would be calculated as "timestamp of next frame - timestamp of this frame". Hence, timestamps should be in non-decreasing order. |
| `config` | `@const_struct_WebPConfig` | (in) encoding options; can be passed NULL to pick reasonable defaults. |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPAnimEncoderAdd ( WebPAnimEncoder * enc , struct WebPPicture * frame , int timestamp_ms , const struct WebPConfig * config )
```

Optimize the given frame for WebP, encode it and add it to the WebPAnimEncoder object. The last call to 'WebPAnimEncoderAdd' should be with frame = NULL, which indicates that no more frames are to be added. This call is also used to determine the duration of the last frame. Parameters: enc - (in/out) object to which the frame is to be added. frame - (in/out) frame data in ARGB or YUV(A) format. If it is in YUV(A) format, it will be converted to ARGB, which incurs a small loss. timestamp_ms - (in) timestamp of this frame in milliseconds. Duration of a frame would be calculated as "timestamp of next frame - timestamp of this frame". Hence, timestamps should be in non-decreasing order. config - (in) encoding options; can be passed NULL to pick reasonable defaults.

**Result:** On error, returns false and frame->error_code is set appropriately.
Otherwise, returns true.

**Call shape [`WebPAnimEncoderAdd`](../image.lm2#L70022):**

```lm2
image\libwebp\WebPAnimEncoderAdd(input_enc input_frame input_timestamp_ms input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [anim_encode.c:1340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-1340)

Source: [mux.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L485) · [mux.h:503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L503) · [mux.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L498) · [mux.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L491) · [mux.h:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L492) · [mux.h:494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L494)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_331ec3ec049d6de6"></a>
## `WebPAnimEncoderAssemble`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enc` | `@WebPAnimEncoder` | (in/out) object from which the frames are to be assembled. |
| `webp_data` | `@WebPData` | (out) generated WebP bitstream. |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPAnimEncoderAssemble ( WebPAnimEncoder * enc , WebPData * webp_data )
```

Assemble all frames added so far into a WebP bitstream. This call should be preceded by a call to 'WebPAnimEncoderAdd' with frame = NULL; if not, the duration of the last frame will be internally estimated. Parameters: enc - (in/out) object from which the frames are to be assembled. webp_data - (out) generated WebP bitstream.

**Result:** True on success.

**Call shape [`WebPAnimEncoderAssemble`](../image.lm2#L69999):**

```lm2
image\libwebp\WebPAnimEncoderAssemble(input_enc input_webp_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [anim_encode.c:1532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-1532)

Source: [mux.h:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L507) · [mux.h:516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L516) · [mux.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L512) · [mux.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L513)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_77e7f4934113d429"></a>
## `WebPAnimEncoderDelete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enc` | `@WebPAnimEncoder` | (in/out) object to be deleted |

```c
WEBP_EXTERN void WebPAnimEncoderDelete ( WebPAnimEncoder * enc )
```

Deletes the WebPAnimEncoder object. Parameters: enc - (in/out) object to be deleted

**Native result:** `void`.

**Call shape [`WebPAnimEncoderDelete`](../image.lm2#L71157):**

```lm2
image\libwebp\WebPAnimEncoderDelete(input_enc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [anim_encode.c:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-321)

Source: [mux.h:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L529) · [mux.h:532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L532) · [mux.h:531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L531)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_dc7c09c5d15e6571"></a>
## `WebPAnimEncoderDeleteChunk`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enc` | `@WebPAnimEncoder` | (in/out) object from which the chunk is to be deleted |
| `fourcc` | `const_char_array_4_parameter` | (in) a character array containing the fourcc of the chunk; e.g., "ICCP", "XMP ", "EXIF", etc. |

**LMX result type:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPAnimEncoderDeleteChunk ( WebPAnimEncoder * enc , const char fourcc [ 4 ] )
```

Deletes the chunk with the given 'fourcc' from the enc object. Parameters: enc - (in/out) object from which the chunk is to be deleted fourcc - (in) a character array containing the fourcc of the chunk; e.g., "ICCP", "XMP ", "EXIF", etc.

**Result:** WEBP_MUX_INVALID_ARGUMENT - if enc or fourcc is NULL.
WEBP_MUX_NOT_FOUND - If enc does not contain a chunk with the given fourcc.
WEBP_MUX_OK - on success.

**Call shape [`WebPAnimEncoderDeleteChunk`](../image.lm2#L69960):**

```lm2
image\libwebp\WebPAnimEncoderDeleteChunk(input_enc input_fourcc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [anim_encode.c:1608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-1608)

Source: [mux.h:573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L573) · [mux.h:582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L582) · [mux.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L575) · [mux.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L576)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_47df5d34aefabc8f"></a>
## `WebPAnimEncoderGetChunk`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enc` | `@const_WebPAnimEncoder` | (in) object from which the chunk data is to be fetched |
| `fourcc` | `const_char_array_4_parameter` | (in) a character array containing the fourcc of the chunk; e.g., "ICCP", "XMP ", "EXIF", etc. |
| `chunk_data` | `@WebPData` | (out) returned chunk data |

**LMX result type:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPAnimEncoderGetChunk ( const WebPAnimEncoder * enc , const char fourcc [ 4 ] , WebPData * chunk_data )
```

Gets a reference to the data of the chunk with id 'fourcc' in the enc object. The caller should NOT free the returned data. Parameters: enc - (in) object from which the chunk data is to be fetched fourcc - (in) a character array containing the fourcc of the chunk; e.g., "ICCP", "XMP ", "EXIF", etc. chunk_data - (out) returned chunk data

**Result:** WEBP_MUX_INVALID_ARGUMENT - if enc, fourcc or chunk_data is NULL.
WEBP_MUX_NOT_FOUND - If enc does not contain a chunk with the given id.
WEBP_MUX_OK - on success.

**Call shape [`WebPAnimEncoderGetChunk`](../image.lm2#L70531):**

```lm2
image\libwebp\WebPAnimEncoderGetChunk(input_enc input_fourcc input_chunk_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [anim_encode.c:1602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-1602)

Source: [mux.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L559) · [mux.h:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L570) · [mux.h:565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L565) · [mux.h:562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L562) · [mux.h:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L563)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_32e7b163ed690ccb"></a>
## `WebPAnimEncoderGetError`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enc` | `@WebPAnimEncoder` | (in/out) object from which the error string is to be fetched. |

**LMX result type:** `const_char_ptr`.

```c
WEBP_EXTERN const char * WebPAnimEncoderGetError ( WebPAnimEncoder * enc )
```

Get error string corresponding to the most recent call using 'enc'. The returned string is owned by 'enc' and is valid only until the next call to WebPAnimEncoderAdd() or WebPAnimEncoderAssemble() or WebPAnimEncoderDelete(). Parameters: enc - (in/out) object from which the error string is to be fetched.

**Result:** NULL if 'enc' is NULL. Otherwise, returns the error string if the last call
to 'enc' had an error, or an empty string if the last call was a success.

**Call shape [`WebPAnimEncoderGetError`](../image.lm2#L71148):**

```lm2
image\libwebp\WebPAnimEncoderGetError(input_enc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [anim_encode.c:1590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-1590)

Source: [mux.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L519) · [mux.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L527) · [mux.h:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L523)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_eddeea7843a4610a"></a>
## `WebPAnimEncoderNew`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `width` | `int` | Width of the WebP image. † |
| `height` | `int` | Height of the WebP image. † |
| `enc_options` | `@const_WebPAnimEncoderOptions` | (in) encoding options; can be passed NULL to pick reasonable defaults. |

**LMX result type:** `@WebPAnimEncoder`.

```c
static WEBP_INLINE WebPAnimEncoder * WebPAnimEncoderNew ( int width , int height , const WebPAnimEncoderOptions * enc_options )
```

Creates and initializes a WebPAnimEncoder object. Parameters: width/height - (in) canvas width and height of the animation. enc_options - (in) encoding options; can be passed NULL to pick reasonable defaults.

**Result:** A pointer to the newly created WebPAnimEncoder object.
Or NULL in case of memory error.

**Call shape [`WebPAnimEncoderNew`](../image.lm2#L69879):**

```lm2
image\libwebp\WebPAnimEncoderNew(input_width input_height input_enc_options)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mux.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-479)

Source: [mux.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L471) · [mux.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L479) · [mux.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L474)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_d730e3cbc79234f2"></a>
## `WebPAnimEncoderNewInternal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Width of the WebP image. † |
| `arg2` | `int` | Height of the WebP image. † |
| `arg3` | `@const_WebPAnimEncoderOptions` | Animation encoder settings controlling loop behaviour, key frames, compression and verbosity. † |
| `arg4` | `int` | Caller ABI version checked against the linked WebP library. † |

**LMX result type:** `@WebPAnimEncoder`.

```c
WEBP_EXTERN WebPAnimEncoder * WebPAnimEncoderNewInternal ( int , int , const WebPAnimEncoderOptions * , int )
```

Internal, version-checked, entry point.

**Native result:** `WebPAnimEncoder *`.

**Call shape [`WebPAnimEncoderNewInternal`](../image.lm2#L69896):**

```lm2
image\libwebp\WebPAnimEncoderNewInternal(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [anim_encode.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-240)

Source: [mux.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L467) · [mux.h:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L468) · [anim_encode.c:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/mux/anim_encode.c#L240)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_1f31a2390d092af0"></a>
## `WebPAnimEncoderOptionsInit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enc_options` | `@WebPAnimEncoderOptions` | Animation encoder settings controlling loop behaviour, key frames, compression and verbosity. † |

**LMX result type:** `WEBP_NODISCARD_WEBP_INLINE_int`.

```c
WEBP_NODISCARD static WEBP_INLINE int WebPAnimEncoderOptionsInit ( WebPAnimEncoderOptions * enc_options )
```

Should always be called, to initialize a fresh WebPAnimEncoderOptions structure before modification. Returns false in case of version mismatch. WebPAnimEncoderOptionsInit() must have succeeded before using the 'enc_options' object.

**Native result:** `WEBP_NODISCARD WEBP_INLINE int`.

**Call shape [`WebPAnimEncoderOptionsInit`](../image.lm2#L71170):**

```lm2
image\libwebp\WebPAnimEncoderOptionsInit(input_enc_options)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mux.h:462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-462)

Source: [mux.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L458) · [mux.h:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L462)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_a11af4e57cb8981c"></a>
## `WebPAnimEncoderOptionsInitInternal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@WebPAnimEncoderOptions` | Animation encoder settings controlling loop behaviour, key frames, compression and verbosity. † |
| `arg2` | `int` | Caller ABI version checked against the linked WebP library. † |

**LMX result type:** `int`.

```c
WEBP_EXTERN int WebPAnimEncoderOptionsInitInternal ( WebPAnimEncoderOptions * , int )
```

Internal, version-checked, entry point.

**Native result:** `int`.

**Call shape [`WebPAnimEncoderOptionsInitInternal`](../image.lm2#L69942):**

```lm2
image\libwebp\WebPAnimEncoderOptionsInitInternal(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [anim_encode.c:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-186)

Source: [mux.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L454) · [mux.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L455) · [anim_encode.c:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/mux/anim_encode.c#L186)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_19887ada13b0669f"></a>
## `WebPAnimEncoderSetChunk`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enc` | `@WebPAnimEncoder` | (in/out) object to which the chunk is to be added |
| `fourcc` | `const_char_array_4_parameter` | (in) a character array containing the fourcc of the given chunk; e.g., "ICCP", "XMP ", "EXIF", etc. |
| `chunk_data` | `@const_WebPData` | (in) the chunk data to be added |
| `copy_data` | `int` | (in) value 1 indicates given data WILL be copied to the enc object and value 0 indicates data will NOT be copied. If the data is not copied, it must exist until a call to WebPAnimEncoderAssemble() is made. |

**LMX result type:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPAnimEncoderSetChunk ( WebPAnimEncoder * enc , const char fourcc [ 4 ] , const WebPData * chunk_data , int copy_data )
```

------------------------------------------------------------------------------ Non-image chunks.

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

**Result:** WEBP_MUX_INVALID_ARGUMENT - if enc, fourcc or chunk_data is NULL.
WEBP_MUX_MEMORY_ERROR - on memory allocation error.
WEBP_MUX_OK - on success.

**Call shape [`WebPAnimEncoderSetChunk`](../image.lm2#L69982):**

```lm2
image\libwebp\WebPAnimEncoderSetChunk(input_enc input_fourcc input_chunk_data input_copy_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [anim_encode.c:1595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-1595)

Source: [mux.h:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L534) · [mux.h:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L555) · [mux.h:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L546) · [mux.h:547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L547) · [mux.h:543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L543) · [mux.h:544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L544)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_9f8553d3d6c17151"></a>
## `WebPBlendAlpha`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `picture` | `@WebPPicture` | WebP image picture descriptor used by the encoder. † |
| `background_rgb` | `uint32_t` | Background colour packed as a 24-bit RGB triplet for compositing transparent pixels. † |

```c
WEBP_EXTERN void WebPBlendAlpha ( WebPPicture * picture , uint32_t background_rgb )
```

Remove the transparency information (if present) by blending the color with the background color 'background_rgb' (specified as 24bit RGB triplet). After this call, all alpha values are reset to 0xff.

**Native result:** `void`.

**Call shape [`WebPBlendAlpha`](../image.lm2#L70454):**

```lm2
image\libwebp\WebPBlendAlpha(input_picture input_background_rgb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [picture_tools_enc.c:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_tools_enc.c&lang=en#line-198)

Source: [encode.h:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L533) · [encode.h:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L536)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_0660ce97ef65a01f"></a>
## `WebPCleanupTransparentArea`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `picture` | `@WebPPicture` | WebP image picture descriptor used by the encoder. † |

```c
WEBP_EXTERN void WebPCleanupTransparentArea ( WebPPicture * picture )
```

Helper function: given a width x height plane of RGBA or YUV(A) samples clean-up or smoothen the YUV or RGB samples under fully transparent area, to help compressibility (no guarantee, though).

**Native result:** `void`.

**Call shape [`WebPCleanupTransparentArea`](../image.lm2#L71403):**

```lm2
image\libwebp\WebPCleanupTransparentArea(input_picture)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [picture_tools_enc.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_tools_enc.c&lang=en#line-104)

Source: [encode.h:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L523) · [encode.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L526)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_bcedf8aa6239e448"></a>
## `WebPConfigInit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `@WebPConfig` | WebP encoding options and quality settings. † |

**LMX result type:** `WEBP_NODISCARD_WEBP_INLINE_int`.

```c
WEBP_NODISCARD static WEBP_INLINE int WebPConfigInit ( WebPConfig * config )
```

Should always be called, to initialize a fresh WebPConfig structure before modification. Returns false in case of version mismatch. WebPConfigInit() must have succeeded before using the 'config' object. Note that the default values are lossless=0 and quality=75.

**Native result:** `WEBP_NODISCARD WEBP_INLINE int`.

**Call shape [`WebPConfigInit`](../image.lm2#L71210):**

```lm2
image\libwebp\WebPConfigInit(input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [encode.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-176)

Source: [encode.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L172) · [encode.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L176)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_6ff3241037a0669c"></a>
## `WebPConfigInitInternal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@WebPConfig` | WebP encoding options and quality settings. † |
| `arg2` | `WebPPreset` | Image-content preset used to initialize encoder parameters. † |
| `arg3` | `float` | Initial encoding quality factor for the chosen preset. † |
| `arg4` | `int` | Caller ABI version checked against the linked WebP library. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPConfigInitInternal ( WebPConfig * , WebPPreset , float , int )
```

Internal, version-checked, entry point

------------------------------------------------------------------------------
WebPConfig
------------------------------------------------------------------------------

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPConfigInitInternal`](../image.lm2#L70056):**

```lm2
image\libwebp\WebPConfigInitInternal(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [config_enc.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fconfig_enc.c&lang=en#line-27)

Source: [config_enc.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/enc/config_enc.c#L23) · [encode.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L168) · [encode.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L169) · [config_enc.c:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/enc/config_enc.c#L27)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_282e1e9e6eda26bd"></a>
## `WebPConfigLosslessPreset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `@WebPConfig` | WebP encoding options and quality settings. † |
| `level` | `int` | Lossless effort level from 0 for fastest encoding to 9 for strongest compression. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPConfigLosslessPreset ( WebPConfig * config , int level )
```

Activate the lossless compression mode with the desired efficiency level between 0 (fastest, lowest compression) and 9 (slower, best compression). A good default level is '6', providing a fair tradeoff between compression speed and final compressed size. This function will overwrite several fields from config: 'method', 'quality' and 'lossless'. Returns false in case of parameter error.

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPConfigLosslessPreset`](../image.lm2#L70072):**

```lm2
image\libwebp\WebPConfigLosslessPreset(input_config input_level)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [config_enc.c:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fconfig_enc.c&lang=en#line-148)

Source: [encode.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L192) · [encode.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L198)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_3645636bbc685ea3"></a>
## `WebPConfigPreset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `@WebPConfig` | WebP encoding options and quality settings. † |
| `preset` | `WebPPreset` | Image-content preset used to initialize encoder parameters. † |
| `quality` | `float` | Initial encoding quality factor for the chosen preset. † |

**LMX result type:** `WEBP_NODISCARD_WEBP_INLINE_int`.

```c
WEBP_NODISCARD static WEBP_INLINE int WebPConfigPreset ( WebPConfig * config , WebPPreset preset , float quality )
```

This function will initialize the configuration according to a predefined set of parameters (referred to by 'preset') and a given quality factor. This function can be called as a replacement to WebPConfigInit(). Will return false in case of error.

**Native result:** `WEBP_NODISCARD WEBP_INLINE int`.

**Call shape [`WebPConfigPreset`](../image.lm2#L70039):**

```lm2
image\libwebp\WebPConfigPreset(input_config input_preset input_quality)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [encode.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-185)

Source: [encode.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L181) · [encode.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L185)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_33279b1754e93e04"></a>
## `WebPDataClear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `webp_data` | `@WebPData` | WebP byte-buffer descriptor containing data and its length. † |

```c
static WEBP_INLINE void WebPDataClear ( WebPData * webp_data )
```

Clears the contents of the 'webp_data' object by calling WebPFree(). Does not deallocate the object itself.

**Native result:** `WEBP_INLINE void`.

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

**Call shape [`WebPDataClear`](../image.lm2#L71220):**

```lm2
image\libwebp\WebPDataClear(input_webp_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mux_types.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=en#line-74)

Source: [mux_types.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux_types.h#L72) · [mux_types.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux_types.h#L74) · [example_util.c:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/example_util.c#L80)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_7144bfcf73b1bf73"></a>
## `WebPDataCopy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `@const_WebPData` | WebP byte-buffer descriptor containing data and its length. † |
| `dst` | `@WebPData` | WebP byte-buffer descriptor containing data and its length. † |

**LMX result type:** `WEBP_NODISCARD_WEBP_INLINE_int`.

```c
WEBP_NODISCARD static WEBP_INLINE int WebPDataCopy ( const WebPData * src , WebPData * dst )
```

Allocates necessary storage for 'dst' and copies the contents of 'src'. Returns true on success.

**Native result:** `WEBP_NODISCARD WEBP_INLINE int`.

**Call shape [`WebPDataCopy`](../image.lm2#L70608):**

```lm2
image\libwebp\WebPDataCopy(input_src input_dst)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mux_types.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=en#line-83)

Source: [mux_types.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux_types.h#L81) · [mux_types.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux_types.h#L83)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_ed404817c844e0d8"></a>
## `WebPDataInit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `webp_data` | `@WebPData` | WebP byte-buffer descriptor containing data and its length. † |

```c
static WEBP_INLINE void WebPDataInit ( WebPData * webp_data )
```

Initializes the contents of the 'webp_data' object with default values.

**Native result:** `WEBP_INLINE void`.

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

**Call shape [`WebPDataInit`](../image.lm2#L71226):**

```lm2
image\libwebp\WebPDataInit(input_webp_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mux_types.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=en#line-66)

Source: [mux_types.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux_types.h#L65) · [mux_types.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux_types.h#L66) · [example_util.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/example_util.c#L73)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_591f64bd91e96981"></a>
## `WebPDecode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_uint8_t_ptr` | Encoded WebP image data. † |
| `data_size` | `size_t` | Length or extent of the data referenced by `data`. † |
| `config` | `@WebPDecoderConfig` | WebP decoder configuration and output description. † |

**LMX result type:** `VP8StatusCode`.

```c
WEBP_EXTERN VP8StatusCode WebPDecode ( const uint8_t * data , size_t data_size , WebPDecoderConfig * config )
```

Non-incremental version. This version decodes the full data at once, taking 'config' into account. Returns decoding status (which should be VP8_STATUS_OK if the decoding was successful). Note that 'config' cannot be NULL.

**Native result:** `VP8StatusCode`.

**Call shape [`WebPDecode`](../image.lm2#L69538):**

```lm2
image\libwebp\WebPDecode(input_data input_data_size input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [webp_dec.c:822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-822)

Source: [decode.h:505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L505) · [decode.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L508)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_cc476b7a228e3ee0"></a>
## `WebPDecodeARGB`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_uint8_t_ptr` | Encoded WebP image data. † |
| `data_size` | `size_t` | Length or extent of the data referenced by `data`. † |
| `width` | `@int` | Width of the WebP image. † |
| `height` | `@int` | Height of the WebP image. † |

**LMX result type:** `@WEBP_NODISCARD_uint8_t`.

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeARGB ( const uint8_t * data , size_t data_size , int * width , int * height )
```

Same as WebPDecodeRGBA, but returning A, R, G, B, A, R, G, B... ordered data.

**Native result:** `WEBP_NODISCARD uint8_t *`.

**Call shape [`WebPDecodeARGB`](../image.lm2#L69607):**

```lm2
image\libwebp\WebPDecodeARGB(input_data input_data_size input_width input_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [webp_dec.c:656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-656)

Source: [decode.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L64) · [decode.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L65)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_7050e504f2cc5009"></a>
## `WebPDecodeARGBInto`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_uint8_t_ptr` | Encoded WebP image data. † |
| `data_size` | `size_t` | Length or extent of the data referenced by `data`. † |
| `output_buffer` | `@uint8_t` | Caller-allocated destination for decoded pixels in the function's specified channel order. † |
| `output_buffer_size` | `size_t` | Length or extent of the data referenced by `output_buffer`. † |
| `output_stride` | `int` | Byte distance between consecutive rows in the output pixel buffer. † |

**LMX result type:** `@WEBP_NODISCARD_uint8_t`.

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeARGBInto ( const uint8_t * data , size_t data_size , uint8_t * output_buffer , size_t output_buffer_size , int output_stride )
```

**Native result:** `WEBP_NODISCARD uint8_t *`.

**Call shape [`WebPDecodeARGBInto`](../image.lm2#L69692):**

```lm2
image\libwebp\WebPDecodeARGBInto(input_data input_data_size input_output_buffer input_output_buffer_size input_output_stride)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [webp_dec.c:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-570)

Source: [decode.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L106)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_acf44acd46b24af9"></a>
## `WebPDecodeBGR`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_uint8_t_ptr` | Encoded WebP image data. † |
| `data_size` | `size_t` | Length or extent of the data referenced by `data`. † |
| `width` | `@int` | Width of the WebP image. † |
| `height` | `@int` | Height of the WebP image. † |

**LMX result type:** `@WEBP_NODISCARD_uint8_t`.

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeBGR ( const uint8_t * data , size_t data_size , int * width , int * height )
```

Same as WebPDecodeRGB, but returning B, G, R, B, G, R... ordered data.

**Native result:** `WEBP_NODISCARD uint8_t *`.

**Call shape [`WebPDecodeBGR`](../image.lm2#L69616):**

```lm2
image\libwebp\WebPDecodeBGR(input_data input_data_size input_width input_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [webp_dec.c:661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-661)

Source: [decode.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L77) · [decode.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L78)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_02837e3b1257497e"></a>
## `WebPDecodeBGRA`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_uint8_t_ptr` | Encoded WebP image data. † |
| `data_size` | `size_t` | Length or extent of the data referenced by `data`. † |
| `width` | `@int` | Width of the WebP image. † |
| `height` | `@int` | Height of the WebP image. † |

**LMX result type:** `@WEBP_NODISCARD_uint8_t`.

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeBGRA ( const uint8_t * data , size_t data_size , int * width , int * height )
```

Same as WebPDecodeRGBA, but returning B, G, R, A, B, G, R, A... ordered data.

**Native result:** `WEBP_NODISCARD uint8_t *`.

**Call shape [`WebPDecodeBGRA`](../image.lm2#L69625):**

```lm2
image\libwebp\WebPDecodeBGRA(input_data input_data_size input_width input_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [webp_dec.c:666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-666)

Source: [decode.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L68) · [decode.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L69)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_c82e687311322e00"></a>
## `WebPDecodeBGRAInto`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_uint8_t_ptr` | Encoded WebP image data. † |
| `data_size` | `size_t` | Length or extent of the data referenced by `data`. † |
| `output_buffer` | `@uint8_t` | Caller-allocated destination for decoded pixels in the function's specified channel order. † |
| `output_buffer_size` | `size_t` | Length or extent of the data referenced by `output_buffer`. † |
| `output_stride` | `int` | Byte distance between consecutive rows in the output pixel buffer. † |

**LMX result type:** `@WEBP_NODISCARD_uint8_t`.

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeBGRAInto ( const uint8_t * data , size_t data_size , uint8_t * output_buffer , size_t output_buffer_size , int output_stride )
```

**Native result:** `WEBP_NODISCARD uint8_t *`.

**Call shape [`WebPDecodeBGRAInto`](../image.lm2#L69701):**

```lm2
image\libwebp\WebPDecodeBGRAInto(input_data input_data_size input_output_buffer input_output_buffer_size input_output_stride)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [webp_dec.c:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-580)

Source: [decode.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L109)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_dfc8b2d3fbe836af"></a>
## `WebPDecodeBGRInto`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_uint8_t_ptr` | Encoded WebP image data. † |
| `data_size` | `size_t` | Length or extent of the data referenced by `data`. † |
| `output_buffer` | `@uint8_t` | Caller-allocated destination for decoded pixels in the function's specified channel order. † |
| `output_buffer_size` | `size_t` | Length or extent of the data referenced by `output_buffer`. † |
| `output_stride` | `int` | Byte distance between consecutive rows in the output pixel buffer. † |

**LMX result type:** `@WEBP_NODISCARD_uint8_t`.

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeBGRInto ( const uint8_t * data , size_t data_size , uint8_t * output_buffer , size_t output_buffer_size , int output_stride )
```

**Native result:** `WEBP_NODISCARD uint8_t *`.

**Call shape [`WebPDecodeBGRInto`](../image.lm2#L69710):**

```lm2
image\libwebp\WebPDecodeBGRInto(input_data input_data_size input_output_buffer input_output_buffer_size input_output_stride)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [webp_dec.c:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-575)

Source: [decode.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L118)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_4b9f63238488dda1"></a>
## `WebPDecodeRGB`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_uint8_t_ptr` | Encoded WebP image data. † |
| `data_size` | `size_t` | Length or extent of the data referenced by `data`. † |
| `width` | `@int` | Width of the WebP image. † |
| `height` | `@int` | Height of the WebP image. † |

**LMX result type:** `@WEBP_NODISCARD_uint8_t`.

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeRGB ( const uint8_t * data , size_t data_size , int * width , int * height )
```

Same as WebPDecodeRGBA, but returning R, G, B, R, G, B... ordered data. If the bitstream contains transparency, it is ignored.

**Native result:** `WEBP_NODISCARD uint8_t *`.

**Call shape [`WebPDecodeRGB`](../image.lm2#L69635):**

```lm2
image\libwebp\WebPDecodeRGB(input_data input_data_size input_width input_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [webp_dec.c:646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-646)

Source: [decode.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L72) · [decode.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L74)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_bc8d3e78c0477a13"></a>
## `WebPDecodeRGBA`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_uint8_t_ptr` | Encoded WebP image data. † |
| `data_size` | `size_t` | Length or extent of the data referenced by `data`. † |
| `width` | `@int` | Width of the WebP image. † |
| `height` | `@int` | Height of the WebP image. † |

**LMX result type:** `@WEBP_NODISCARD_uint8_t`.

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeRGBA ( const uint8_t * data , size_t data_size , int * width , int * height )
```

Decodes WebP images pointed to by 'data' and returns RGBA samples, along with the dimensions in *width and *height. The ordering of samples in memory is R, G, B, A, R, G, B, A... in scan order (endian-independent). The returned pointer should be deleted calling WebPFree(). Returns NULL in case of error.

**Native result:** `WEBP_NODISCARD uint8_t *`.

**Call shape [`WebPDecodeRGBA`](../image.lm2#L69646):**

```lm2
image\libwebp\WebPDecodeRGBA(input_data input_data_size input_width input_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [webp_dec.c:651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-651)

Source: [decode.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L56) · [decode.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L61)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_c1b65e9bbb83cc6d"></a>
## `WebPDecodeRGBAInto`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_uint8_t_ptr` | Encoded WebP image data. † |
| `data_size` | `size_t` | Length or extent of the data referenced by `data`. † |
| `output_buffer` | `@uint8_t` | Caller-allocated destination for decoded pixels in the function's specified channel order. † |
| `output_buffer_size` | `size_t` | Length or extent of the data referenced by `output_buffer`. † |
| `output_stride` | `int` | Byte distance between consecutive rows in the output pixel buffer. † |

**LMX result type:** `@WEBP_NODISCARD_uint8_t`.

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeRGBAInto ( const uint8_t * data , size_t data_size , uint8_t * output_buffer , size_t output_buffer_size , int output_stride )
```

These five functions are variants of the above ones, that decode the image directly into a pre-allocated buffer 'output_buffer'. The maximum storage available in this buffer is indicated by 'output_buffer_size'. If this storage is not sufficient (or an error occurred), NULL is returned. Otherwise, output_buffer is returned, for convenience. The parameter 'output_stride' specifies the distance (in bytes) between scanlines. Hence, output_buffer_size is expected to be at least output_stride x picture-height.

**Native result:** `WEBP_NODISCARD uint8_t *`.

**Call shape [`WebPDecodeRGBAInto`](../image.lm2#L69722):**

```lm2
image\libwebp\WebPDecodeRGBAInto(input_data input_data_size input_output_buffer input_output_buffer_size input_output_stride)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [webp_dec.c:565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-565)

Source: [decode.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L95) · [decode.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L103)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_45e3764ce25cc545"></a>
## `WebPDecodeRGBInto`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_uint8_t_ptr` | Encoded WebP image data. † |
| `data_size` | `size_t` | Length or extent of the data referenced by `data`. † |
| `output_buffer` | `@uint8_t` | Caller-allocated destination for decoded pixels in the function's specified channel order. † |
| `output_buffer_size` | `size_t` | Length or extent of the data referenced by `output_buffer`. † |
| `output_stride` | `int` | Byte distance between consecutive rows in the output pixel buffer. † |

**LMX result type:** `@WEBP_NODISCARD_uint8_t`.

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeRGBInto ( const uint8_t * data , size_t data_size , uint8_t * output_buffer , size_t output_buffer_size , int output_stride )
```

RGB and BGR variants. Here too the transparency information, if present, will be dropped and ignored.

**Native result:** `WEBP_NODISCARD uint8_t *`.

**Call shape [`WebPDecodeRGBInto`](../image.lm2#L69732):**

```lm2
image\libwebp\WebPDecodeRGBInto(input_data input_data_size input_output_buffer input_output_buffer_size input_output_stride)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [webp_dec.c:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-560)

Source: [decode.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L113) · [decode.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L115)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_fc1103b16018c4f2"></a>
## `WebPDecodeYUV`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_uint8_t_ptr` | Encoded WebP image data. † |
| `data_size` | `size_t` | Length or extent of the data referenced by `data`. † |
| `width` | `@int` | Width of the WebP image. † |
| `height` | `@int` | Height of the WebP image. † |
| `u` | `@@uint8_t` | U chrominance plane of the decoded image. † |
| `v` | `@@uint8_t` | V chrominance plane of the decoded image. † |
| `stride` | `@int` | Receives the byte distance between consecutive rows of the decoded luma plane. † |
| `uv_stride` | `@int` | Receives the shared byte distance between consecutive rows in the U and V chroma planes. † |

**LMX result type:** `@WEBP_NODISCARD_uint8_t`.

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeYUV ( const uint8_t * data , size_t data_size , int * width , int * height , uint8_t * * u , uint8_t * * v , int * stride , int * uv_stride )
```

Decode WebP images pointed to by 'data' to Y'UV format(*). The pointer returned is the Y samples buffer. Upon return, *u and *v will point to the U and V chroma data. These U and V buffers need NOT be passed to WebPFree(), unlike the returned Y luma one. The dimension of the U and V planes are both (*width + 1) / 2 and (*height + 1) / 2. Upon return, the Y buffer has a stride returned as '*stride', while U and V have a common stride returned as '*uv_stride'. 'width' and 'height' may be NULL, the other pointers must not be. Returns NULL in case of error. (*) Also named Y'CbCr. See: https://en.wikipedia.org/wiki/YCbCr

**Native result:** `WEBP_NODISCARD uint8_t *`.

**Call shape [`WebPDecodeYUV`](../image.lm2#L69674):**

```lm2
image\libwebp\WebPDecodeYUV(input_data input_data_size input_width input_height input_u input_v input_stride input_uv_stride)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [webp_dec.c:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-671)

Source: [decode.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L81) · [decode.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L91)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_2a8dbbe51df85a97"></a>
## `WebPDecodeYUVInto`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_uint8_t_ptr` | Encoded WebP image data. † |
| `data_size` | `size_t` | Length or extent of the data referenced by `data`. † |
| `luma` | `@uint8_t` | Luminance plane of the decoded image. † |
| `luma_size` | `size_t` | Length or extent of the data referenced by `luma`. † |
| `luma_stride` | `int` | Byte distance between rows in the destination luma plane. † |
| `u` | `@uint8_t` | U chrominance plane of the decoded image. † |
| `u_size` | `size_t` | Length or extent of the data referenced by `u`. † |
| `u_stride` | `int` | Byte distance between rows of the destination U chroma plane. † |
| `v` | `@uint8_t` | V chrominance plane of the decoded image. † |
| `v_size` | `size_t` | Length or extent of the data referenced by `v`. † |
| `v_stride` | `int` | Byte distance between rows of the destination V chroma plane. † |

**LMX result type:** `@WEBP_NODISCARD_uint8_t`.

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeYUVInto ( const uint8_t * data , size_t data_size , uint8_t * luma , size_t luma_size , int luma_stride , uint8_t * u , size_t u_size , int u_stride , uint8_t * v , size_t v_size , int v_stride )
```

WebPDecodeYUVInto() is a variant of WebPDecodeYUV() that operates directly into pre-allocated luma/chroma plane buffers. This function requires the strides to be passed: one for the luma plane and one for each of the chroma ones. The size of each plane buffer is passed as 'luma_size', 'u_size' and 'v_size' respectively. Pointer to the luma plane ('*luma') is returned or NULL if an error occurred during decoding (or because some buffers were found to be too small).

**Native result:** `WEBP_NODISCARD uint8_t *`.

**Call shape [`WebPDecodeYUVInto`](../image.lm2#L69766):**

```lm2
image\libwebp\WebPDecodeYUVInto(input_data input_data_size input_luma input_luma_size input_luma_stride input_u input_u_size input_u_stride input_v input_v_size input_v_stride)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [webp_dec.c:585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-585)

Source: [decode.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L122) · [decode.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L129)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_3204c87f4198c840"></a>
## `WebPDemux`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@const_WebPData` | WebP byte-buffer descriptor containing data and its length. † |

**LMX result type:** `@WEBP_NODISCARD_WEBP_INLINE_WebPDemuxer`.

```c
WEBP_NODISCARD static WEBP_INLINE WebPDemuxer * WebPDemux ( const WebPData * data )
```

Parses the full WebP file given by 'data'. For single images the WebP file header alone or the file header and the chunk header may be absent. Returns a WebPDemuxer object on successful parse, NULL otherwise.

**Native result:** `WEBP_NODISCARD WEBP_INLINE WebPDemuxer *`.

**Call shape [`WebPDemux`](../image.lm2#L71458):**

```lm2
image\libwebp\WebPDemux(input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [demux.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-97)

Source: [demux.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L94) · [demux.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L97)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_fdd599e080b05f82"></a>
## `WebPDemuxDelete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dmux` | `@WebPDemuxer` | WebP container demultiplexer state. † |

```c
WEBP_EXTERN void WebPDemuxDelete ( WebPDemuxer * dmux )
```

Frees memory associated with 'dmux'.

**Native result:** `void`.

**Call shape [`WebPDemuxDelete`](../image.lm2#L71283):**

```lm2
image\libwebp\WebPDemuxDelete(input_dmux)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [demux.c:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-767)

Source: [demux.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L114) · [demux.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L115)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_b6c544d4c0221619"></a>
## `WebPDemuxGetChunk`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dmux` | `@const_WebPDemuxer` | WebP container demultiplexer state. † |
| `fourcc` | `const_char_array_4_parameter` | Four-byte chunk identifier, such as ICCP, EXIF or XMP followed by a space. † |
| `chunk_number` | `int` | One-based occurrence number of the requested chunk, or zero for its last occurrence. † |
| `iter` | `@WebPChunkIterator` | Iterator over chunks in a WebP container. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPDemuxGetChunk ( const WebPDemuxer * dmux , const char fourcc [ 4 ] , int chunk_number , WebPChunkIterator * iter )
```

Retrieves the 'chunk_number' instance of the chunk with id 'fourcc' from 'dmux'. 'fourcc' is a character array containing the fourcc of the chunk to return, e.g., "ICCP", "XMP ", "EXIF", etc. Setting 'chunk_number' equal to 0 will return the last chunk in a set. Returns true if the chunk is found, false otherwise. Image related chunk payloads are accessed through WebPDemuxGetFrame() and related functions. Call WebPDemuxReleaseChunkIterator() when use of the iterator is complete. NOTE: 'dmux' must persist for the lifetime of the iterator.

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPDemuxGetChunk`](../image.lm2#L70694):**

```lm2
image\libwebp\WebPDemuxGetChunk(input_dmux input_fourcc input_chunk_number input_iter)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [demux.c:947](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-947)

Source: [demux.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L199) · [demux.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L208)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_91749a3286fe859c"></a>
## `WebPDemuxGetFrame`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dmux` | `@const_WebPDemuxer` | WebP container demultiplexer state. † |
| `frame_number` | `int` | One-based animation-frame number, or zero for the last frame. † |
| `iter` | `@WebPIterator` | Iterator over frames in a WebP image container. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPDemuxGetFrame ( const WebPDemuxer * dmux , int frame_number , WebPIterator * iter )
```

Retrieves frame 'frame_number' from 'dmux'. 'iter->fragment' points to the frame on return from this function. Setting 'frame_number' equal to 0 will return the last frame of the image. Returns false if 'dmux' is NULL or frame 'frame_number' is not present. Call WebPDemuxReleaseIterator() when use of the iterator is complete. NOTE: 'dmux' must persist for the lifetime of 'iter'.

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPDemuxGetFrame`](../image.lm2#L70712):**

```lm2
image\libwebp\WebPDemuxGetFrame(input_dmux input_frame_number input_iter)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [demux.c:875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-875)

Source: [demux.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L164) · [demux.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L170)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_299a4f1be02a42b0"></a>
## `WebPDemuxGetI`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dmux` | `@const_WebPDemuxer` | WebP container demultiplexer state. † |
| `feature` | `WebPFormatFeature` | Container feature to query, such as canvas dimensions, loop count or format flags. † |

**LMX result type:** `uint32_t`.

```c
WEBP_EXTERN uint32_t WebPDemuxGetI ( const WebPDemuxer * dmux , WebPFormatFeature feature )
```

Get the 'feature' value from the 'dmux'. NOTE: values are only valid if WebPDemux() was used or WebPDemuxPartial() returned a state > WEBP_DEMUX_PARSING_HEADER. If 'feature' is WEBP_FF_FORMAT_FLAGS, the returned value is a bit-wise combination of WebPFeatureFlags values. If 'feature' is WEBP_FF_LOOP_COUNT, WEBP_FF_BACKGROUND_COLOR, the returned value is only meaningful if the bitstream is animated.

**Native result:** `uint32_t`.

**Call shape [`WebPDemuxGetI`](../image.lm2#L70674):**

```lm2
image\libwebp\WebPDemuxGetI(input_dmux input_feature)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [demux.c:787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-787)

Source: [demux.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L133) · [demux.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L140)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_7d7641b573db065d"></a>
## `WebPDemuxInternal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_WebPData` | WebP byte-buffer descriptor containing data and its length. † |
| `arg2` | `int` | Nonzero permits creating a demuxer from incomplete container data. † |
| `arg3` | `@WebPDemuxState` | Receives the demuxing state indicating header progress, complete parsing or an error. † |
| `arg4` | `int` | Caller ABI version checked against the linked WebP library. † |

**LMX result type:** `@WEBP_NODISCARD_WebPDemuxer`.

```c
WEBP_NODISCARD WEBP_EXTERN WebPDemuxer * WebPDemuxInternal ( const WebPData * , int , WebPDemuxState * , int )
```

Internal, version-checked, entry point

**Native result:** `WEBP_NODISCARD WebPDemuxer *`.

**Call shape [`WebPDemuxInternal`](../image.lm2#L70595):**

```lm2
image\libwebp\WebPDemuxInternal(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [demux.c:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-708)

Source: [demux.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L90) · [demux.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L91) · [demux.c:708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/demux/demux.c#L708)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_10a1fda2e3ec0ba4"></a>
## `WebPDemuxNextChunk`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `iter` | `@WebPChunkIterator` | Iterator over chunks in a WebP container. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPDemuxNextChunk ( WebPChunkIterator * iter )
```

Sets 'iter->chunk' to point to the next ('iter->chunk_num' + 1) or previous ('iter->chunk_num' - 1) chunk. These functions do not loop. Returns true on success, false otherwise.

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPDemuxNextChunk`](../image.lm2#L71182):**

```lm2
image\libwebp\WebPDemuxNextChunk(input_iter)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [demux.c:957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-957)

Source: [demux.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L213) · [demux.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L216)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_5524db8ae23c92ae"></a>
## `WebPDemuxNextFrame`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `iter` | `@WebPIterator` | Iterator over frames in a WebP image container. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPDemuxNextFrame ( WebPIterator * iter )
```

Sets 'iter->fragment' to point to the next ('iter->frame_num' + 1) or previous ('iter->frame_num' - 1) frame. These functions do not loop. Returns true on success, false otherwise.

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPDemuxNextFrame`](../image.lm2#L71306):**

```lm2
image\libwebp\WebPDemuxNextFrame(input_iter)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [demux.c:883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-883)

Source: [demux.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L173) · [demux.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L176)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_8fd0075f38566ecf"></a>
## `WebPDemuxPartial`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@const_WebPData` | WebP byte-buffer descriptor containing data and its length. † |
| `state` | `@WebPDemuxState` | Receives the demuxing state indicating header progress, complete parsing or an error. † |

**LMX result type:** `@WEBP_NODISCARD_WEBP_INLINE_WebPDemuxer`.

```c
WEBP_NODISCARD static WEBP_INLINE WebPDemuxer * WebPDemuxPartial ( const WebPData * data , WebPDemuxState * state )
```

Parses the possibly incomplete WebP file given by 'data'. If 'state' is non-NULL it will be set to indicate the status of the demuxer. Returns NULL in case of error or if there isn't enough data to start parsing; and a WebPDemuxer object on successful parse. Note that WebPDemuxer keeps internal pointers to 'data' memory segment. If this data is volatile, the demuxer object should be deleted (by calling WebPDemuxDelete()) and WebPDemuxPartial() called again on the new data. This is usually an inexpensive operation.

**Native result:** `WEBP_NODISCARD WEBP_INLINE WebPDemuxer *`.

**Call shape [`WebPDemuxPartial`](../image.lm2#L70624):**

```lm2
image\libwebp\WebPDemuxPartial(input_data input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [demux.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-109)

Source: [demux.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L101) · [demux.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L109)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_698356ffdf68dc4a"></a>
## `WebPDemuxPrevChunk`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `iter` | `@WebPChunkIterator` | Iterator over chunks in a WebP container. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPDemuxPrevChunk ( WebPChunkIterator * iter )
```

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPDemuxPrevChunk`](../image.lm2#L71187):**

```lm2
image\libwebp\WebPDemuxPrevChunk(input_iter)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [demux.c:966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-966)

Source: [demux.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L217)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_76f0738567f8ad79"></a>
## `WebPDemuxPrevFrame`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `iter` | `@WebPIterator` | Iterator over frames in a WebP image container. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPDemuxPrevFrame ( WebPIterator * iter )
```

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPDemuxPrevFrame`](../image.lm2#L71311):**

```lm2
image\libwebp\WebPDemuxPrevFrame(input_iter)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [demux.c:888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-888)

Source: [demux.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L177)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_20a1b105fc736cfa"></a>
## `WebPDemuxReleaseChunkIterator`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `iter` | `@WebPChunkIterator` | Iterator over chunks in a WebP container. † |

```c
WEBP_EXTERN void WebPDemuxReleaseChunkIterator ( WebPChunkIterator * iter )
```

Releases any memory associated with 'iter'. Must be called before destroying the associated WebPDemuxer with WebPDemuxDelete().

**Native result:** `void`.

**Call shape [`WebPDemuxReleaseChunkIterator`](../image.lm2#L71197):**

```lm2
image\libwebp\WebPDemuxReleaseChunkIterator(input_iter)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [demux.c:975](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-975)

Source: [demux.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L219) · [demux.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L222)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_ad8121c5f1924fc7"></a>
## `WebPDemuxReleaseIterator`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `iter` | `@WebPIterator` | Iterator over frames in a WebP image container. † |

```c
WEBP_EXTERN void WebPDemuxReleaseIterator ( WebPIterator * iter )
```

Releases any memory associated with 'iter'. Must be called before any subsequent calls to WebPDemuxGetChunk() on the same iter. Also, must be called before destroying the associated WebPDemuxer with WebPDemuxDelete().

**Native result:** `void`.

**Call shape [`WebPDemuxReleaseIterator`](../image.lm2#L71321):**

```lm2
image\libwebp\WebPDemuxReleaseIterator(input_iter)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [demux.c:894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-894)

Source: [demux.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L179) · [demux.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L183)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_3a66edfca53c289c"></a>
## `WebPEncode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `@const_WebPConfig` | WebP encoding options and quality settings. † |
| `picture` | `@WebPPicture` | WebP image picture descriptor used by the encoder. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPEncode ( const WebPConfig * config , WebPPicture * picture )
```

------------------------------------------------------------------------------ Main call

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

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPEncode`](../image.lm2#L70544):**

```lm2
image\libwebp\WebPEncode(input_config input_picture)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [webp_enc.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fwebp_enc.c&lang=en#line-334)

Source: [encode.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L538) · [encode.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L551)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_11353bcd24426031"></a>
## `WebPEncodeBGR`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bgr` | `const_uint8_t_ptr` | Input pixels packed in BGR channel order. † |
| `width` | `int` | Width of the WebP image. † |
| `height` | `int` | Height of the WebP image. † |
| `stride` | `int` | Byte distance between consecutive rows of the input pixels. † |
| `quality_factor` | `float` | Lossy encoding quality from 0 to 100, with larger values retaining more detail. † |
| `output` | `@@uint8_t` | Storage for the result produced by the operation. † |

**LMX result type:** `size_t`.

```c
WEBP_EXTERN size_t WebPEncodeBGR ( const uint8_t * bgr , int width , int height , int stride , float quality_factor , uint8_t * * output )
```

**Native result:** `size_t`.

**Call shape [`WebPEncodeBGR`](../image.lm2#L69323):**

```lm2
image\libwebp\WebPEncodeBGR(input_bgr input_width input_height input_stride input_quality_factor input_output)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [picture_enc.c:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-284) · [macro body: picture_enc.c:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-275)

Source: [encode.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L54)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_21425cae84b9447b"></a>
## `WebPEncodeBGRA`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bgra` | `const_uint8_t_ptr` | Input pixels packed in BGRA channel order. † |
| `width` | `int` | Width of the WebP image. † |
| `height` | `int` | Height of the WebP image. † |
| `stride` | `int` | Byte distance between consecutive rows of the input pixels. † |
| `quality_factor` | `float` | Lossy encoding quality from 0 to 100, with larger values retaining more detail. † |
| `output` | `@@uint8_t` | Storage for the result produced by the operation. † |

**LMX result type:** `size_t`.

```c
WEBP_EXTERN size_t WebPEncodeBGRA ( const uint8_t * bgra , int width , int height , int stride , float quality_factor , uint8_t * * output )
```

**Native result:** `size_t`.

**Call shape [`WebPEncodeBGRA`](../image.lm2#L69342):**

```lm2
image\libwebp\WebPEncodeBGRA(input_bgra input_width input_height input_stride input_quality_factor input_output)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [picture_enc.c:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-285) · [macro body: picture_enc.c:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-275)

Source: [encode.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L60)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_a034e6bffe8912dd"></a>
## `WebPEncodeLosslessBGR`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bgr` | `const_uint8_t_ptr` | Input pixels packed in BGR channel order. † |
| `width` | `int` | Width of the WebP image. † |
| `height` | `int` | Height of the WebP image. † |
| `stride` | `int` | Byte distance between consecutive rows of the input pixels. † |
| `output` | `@@uint8_t` | Storage for the result produced by the operation. † |

**LMX result type:** `size_t`.

```c
WEBP_EXTERN size_t WebPEncodeLosslessBGR ( const uint8_t * bgr , int width , int height , int stride , uint8_t * * output )
```

**Native result:** `size_t`.

**Call shape [`WebPEncodeLosslessBGR`](../image.lm2#L69400):**

```lm2
image\libwebp\WebPEncodeLosslessBGR(input_bgr input_width input_height input_stride input_output)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [picture_enc.c:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-299) · [macro body: picture_enc.c:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-291)

Source: [encode.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L74)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_e5a390aaaab8bf80"></a>
## `WebPEncodeLosslessBGRA`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bgra` | `const_uint8_t_ptr` | Input pixels packed in BGRA channel order. † |
| `width` | `int` | Width of the WebP image. † |
| `height` | `int` | Height of the WebP image. † |
| `stride` | `int` | Byte distance between consecutive rows of the input pixels. † |
| `output` | `@@uint8_t` | Storage for the result produced by the operation. † |

**LMX result type:** `size_t`.

```c
WEBP_EXTERN size_t WebPEncodeLosslessBGRA ( const uint8_t * bgra , int width , int height , int stride , uint8_t * * output )
```

**Native result:** `size_t`.

**Call shape [`WebPEncodeLosslessBGRA`](../image.lm2#L69417):**

```lm2
image\libwebp\WebPEncodeLosslessBGRA(input_bgra input_width input_height input_stride input_output)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [picture_enc.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-300) · [macro body: picture_enc.c:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-291)

Source: [encode.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L80)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_8f3f71e28ae90bc4"></a>
## `WebPEncodeLosslessRGB`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rgb` | `const_uint8_t_ptr` | Input pixels packed in RGB channel order. † |
| `width` | `int` | Width of the WebP image. † |
| `height` | `int` | Height of the WebP image. † |
| `stride` | `int` | Byte distance between consecutive rows of the input pixels. † |
| `output` | `@@uint8_t` | Storage for the result produced by the operation. † |

**LMX result type:** `size_t`.

```c
WEBP_EXTERN size_t WebPEncodeLosslessRGB ( const uint8_t * rgb , int width , int height , int stride , uint8_t * * output )
```

These functions are the equivalent of the above, but compressing in a lossless manner. Files are usually larger than lossy format, but will not suffer any compression loss. Note these functions, like the lossy versions, use the library's default settings. For lossless this means 'exact' is disabled. RGB values in transparent areas will be modified to improve compression. To avoid this, use WebPEncode() and set WebPConfig::exact to 1.

**Native result:** `size_t`.

**Call shape [`WebPEncodeLosslessRGB`](../image.lm2#L69437):**

```lm2
image\libwebp\WebPEncodeLosslessRGB(input_rgb input_width input_height input_stride input_output)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [picture_enc.c:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-296) · [macro body: picture_enc.c:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-291)

Source: [encode.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L64) · [encode.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L71)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_9c0f880d78e94f4e"></a>
## `WebPEncodeLosslessRGBA`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rgba` | `const_uint8_t_ptr` | Input pixels packed in RGBA channel order. † |
| `width` | `int` | Width of the WebP image. † |
| `height` | `int` | Height of the WebP image. † |
| `stride` | `int` | Byte distance between consecutive rows of the input pixels. † |
| `output` | `@@uint8_t` | Storage for the result produced by the operation. † |

**LMX result type:** `size_t`.

```c
WEBP_EXTERN size_t WebPEncodeLosslessRGBA ( const uint8_t * rgba , int width , int height , int stride , uint8_t * * output )
```

**Native result:** `size_t`.

**Call shape [`WebPEncodeLosslessRGBA`](../image.lm2#L69454):**

```lm2
image\libwebp\WebPEncodeLosslessRGBA(input_rgba input_width input_height input_stride input_output)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [picture_enc.c:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-297) · [macro body: picture_enc.c:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-291)

Source: [encode.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L77)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_4e3a9aecffd47348"></a>
## `WebPEncodeRGB`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rgb` | `const_uint8_t_ptr` | Input pixels packed in RGB channel order. † |
| `width` | `int` | Width of the WebP image. † |
| `height` | `int` | Height of the WebP image. † |
| `stride` | `int` | Byte distance between consecutive rows of the input pixels. † |
| `quality_factor` | `float` | Lossy encoding quality from 0 to 100, with larger values retaining more detail. † |
| `output` | `@@uint8_t` | Storage for the result produced by the operation. † |

**LMX result type:** `size_t`.

```c
WEBP_EXTERN size_t WebPEncodeRGB ( const uint8_t * rgb , int width , int height , int stride , float quality_factor , uint8_t * * output )
```

------------------------------------------------------------------------------ One-stop-shop call! No questions asked:

Returns the size of the compressed data (pointed to by *output), or 0 if
an error occurred. The compressed data must be released by the caller
using the call 'WebPFree(*output)'.
These functions compress using the lossy format, and the quality_factor
can go from 0 (smaller output, lower quality) to 100 (best quality,
larger output).

**Native result:** `size_t`.

**Call shape [`WebPEncodeRGB`](../image.lm2#L69363):**

```lm2
image\libwebp\WebPEncodeRGB(input_rgb input_width input_height input_stride input_quality_factor input_output)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [picture_enc.c:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-281) · [macro body: picture_enc.c:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-275)

Source: [encode.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L42) · [encode.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L51)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_7a9b281277c1c9f6"></a>
## `WebPEncodeRGBA`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rgba` | `const_uint8_t_ptr` | Input pixels packed in RGBA channel order. † |
| `width` | `int` | Width of the WebP image. † |
| `height` | `int` | Height of the WebP image. † |
| `stride` | `int` | Byte distance between consecutive rows of the input pixels. † |
| `quality_factor` | `float` | Lossy encoding quality from 0 to 100, with larger values retaining more detail. † |
| `output` | `@@uint8_t` | Storage for the result produced by the operation. † |

**LMX result type:** `size_t`.

```c
WEBP_EXTERN size_t WebPEncodeRGBA ( const uint8_t * rgba , int width , int height , int stride , float quality_factor , uint8_t * * output )
```

**Native result:** `size_t`.

**Call shape [`WebPEncodeRGBA`](../image.lm2#L69382):**

```lm2
image\libwebp\WebPEncodeRGBA(input_rgba input_width input_height input_stride input_quality_factor input_output)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [picture_enc.c:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-282) · [macro body: picture_enc.c:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-275)

Source: [encode.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L57)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_3cb9e938104f69fa"></a>
## `WebPFree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ptr` | `@` | Buffer allocated by a WebP allocation or decoding function to release. † |

```c
WEBP_EXTERN void WebPFree ( void * ptr )
```

Releases memory returned by the WebPDecode*() functions (from decode.h).

**Native result:** `void`.

**Upstream usage excerpt:**

```c
}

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
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Execution: NOT_RUN.

**Call shape [`WebPFree`](../image.lm2#L71102):**

```lm2
image\libwebp\WebPFree(input_ptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [utils.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Futils%2Futils.c&lang=en#line-230)

Source: [types.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/types.h#L86) · [types.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/types.h#L87) · [example_util.c:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/example_util.c#L79)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_d20537252f8d2b7d"></a>
## `WebPFreeDecBuffer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@WebPDecBuffer` | Decoded WebP pixel-buffer descriptor. † |

```c
WEBP_EXTERN void WebPFreeDecBuffer ( WebPDecBuffer * buffer )
```

Free any memory associated with the buffer. Must always be called last. Note: doesn't free the 'buffer' structure itself.

**Native result:** `void`.

**Call shape [`WebPFreeDecBuffer`](../image.lm2#L71248):**

```lm2
image\libwebp\WebPFreeDecBuffer(input_buffer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [buffer_dec.c:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fbuffer_dec.c&lang=en#line-242)

Source: [decode.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L228) · [decode.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L230)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_b4fa37c89c11a23d"></a>
## `WebPGetDecoderVersion`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
WEBP_EXTERN int WebPGetDecoderVersion ( void )
```

Return the decoder's version number, packed in hexadecimal using 8bits for each of major/minor/revision. E.g: v2.5.7 is 0x020507.

**Native result:** `int`.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Execution: NOT_RUN. Source prerequisites: WebP-файл(ы) пользователя, параметры CLI; выходные файлы по явным аргументам.

**LMX example:**

```lm2
image\libwebp\WebPGetDecoderVersion()
```

Source-grounded example from the component help. Expected result: 67072. Execution: NOT_RUN.

**Call shape [`WebPGetDecoderVersion`](../image.lm2#L71063):**

```lm2
image\libwebp\WebPGetDecoderVersion()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [vp8_dec.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fvp8_dec.c&lang=en#line-36)

Source: [decode.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L39) · [decode.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L41) · [webpinfo.c:1155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/webpinfo.c#L1155)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_63dd141c89e87558"></a>
## `WebPGetDemuxVersion`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
WEBP_EXTERN int WebPGetDemuxVersion ( void )
```

------------------------------------------------------------------------------

Returns the version number of the demux library, packed in hexadecimal using
8bits for each of major/minor/revision. E.g: v2.5.7 is 0x020507.

**Native result:** `int`.

**Call shape [`WebPGetDemuxVersion`](../image.lm2#L71069):**

```lm2
image\libwebp\WebPGetDemuxVersion()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [demux.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-105)

Source: [demux.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L73) · [demux.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L77)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_c90284965b3412c7"></a>
## `WebPGetEncoderVersion`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
WEBP_EXTERN int WebPGetEncoderVersion ( void )
```

Return the encoder's version number, packed in hexadecimal using 8bits for each of major/minor/revision. E.g: v2.5.7 is 0x020507.

**Native result:** `int`.

**Call shape [`WebPGetEncoderVersion`](../image.lm2#L71076):**

```lm2
image\libwebp\WebPGetEncoderVersion()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [webp_enc.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fwebp_enc.c&lang=en#line-36)

Source: [encode.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L38) · [encode.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L40)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_c741ecf142d92c30"></a>
## `WebPGetFeatures`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_uint8_t_ptr` | Encoded WebP image data. † |
| `data_size` | `size_t` | Length or extent of the data referenced by `data`. † |
| `features` | `@WebPBitstreamFeatures` | Receives bitstream properties such as image dimensions, alpha presence, animation and format. † |

**LMX result type:** `VP8StatusCode`.

```c
static WEBP_INLINE VP8StatusCode WebPGetFeatures ( const uint8_t * data , size_t data_size , WebPBitstreamFeatures * features )
```

Retrieve features from the bitstream. The *features structure is filled with information gathered from the bitstream. Returns VP8_STATUS_OK when the features are successfully retrieved. Returns VP8_STATUS_NOT_ENOUGH_DATA when more data is needed to retrieve the features from headers. Returns error in other cases. Note: The following chunk sequences (before the raw VP8/VP8L data) are considered valid by this function: RIFF + VP8(L) RIFF + VP8X + (optional chunks) + VP8(L) ALPH + VP8 <-- Not a valid WebP format: only allowed for internal purpose. VP8(L) <-- Not a valid WebP format: only allowed for internal purpose.

**Native result:** `WEBP_INLINE VP8StatusCode`.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Execution: NOT_RUN. Source prerequisites: WebP-файл(ы) пользователя, параметры CLI; выходные файлы по явным аргументам.

**Call shape [`WebPGetFeatures`](../image.lm2#L69504):**

```lm2
image\libwebp\WebPGetFeatures(input_data input_data_size input_features)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [decode.h:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-440)

Source: [decode.h:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L429) · [decode.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L440) · [webpinfo.c:800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/webpinfo.c#L800)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_16104e47d61a86fa"></a>
## `WebPGetFeaturesInternal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const_uint8_t_ptr` | Encoded WebP image data. † |
| `arg2` | `size_t` | Length or extent of the data referenced by `data`. † |
| `arg3` | `@WebPBitstreamFeatures` | Receives bitstream properties such as image dimensions, alpha presence, animation and format. † |
| `arg4` | `int` | Caller ABI version checked against the linked WebP library. † |

**LMX result type:** `VP8StatusCode`.

```c
WEBP_EXTERN VP8StatusCode WebPGetFeaturesInternal ( const uint8_t * , size_t , WebPBitstreamFeatures * , int )
```

Internal, version-checked, entry point

**Native result:** `VP8StatusCode`.

**Call shape [`WebPGetFeaturesInternal`](../image.lm2#L69521):**

```lm2
image\libwebp\WebPGetFeaturesInternal(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [webp_dec.c:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-810)

Source: [decode.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L425) · [decode.h:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L426) · [webp_dec.c:810](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/dec/webp_dec.c#L810)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_7c1bbc2db18b2bae"></a>
## `WebPGetInfo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_uint8_t_ptr` | Encoded WebP image data. † |
| `data_size` | `size_t` | Length or extent of the data referenced by `data`. † |
| `width` | `@int` | Width of the WebP image. † |
| `height` | `@int` | Height of the WebP image. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPGetInfo ( const uint8_t * data , size_t data_size , int * width , int * height )
```

Retrieve basic header information: width, height. This function will also validate the header, returning true on success, false otherwise. '*width' and '*height' are only valid on successful return. Pointers 'width' and 'height' can be passed NULL if deemed irrelevant. Note: The following chunk sequences (before the raw VP8/VP8L data) are considered valid by this function: RIFF + VP8(L) RIFF + VP8X + (optional chunks) + VP8(L) ALPH + VP8 <-- Not a valid WebP format: only allowed for internal purpose. VP8(L) <-- Not a valid WebP format: only allowed for internal purpose.

------------------------------------------------------------------------------
WebPGetInfo()

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPGetInfo`](../image.lm2#L69591):**

```lm2
image\libwebp\WebPGetInfo(input_data input_data_size input_width input_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [webp_dec.c:718](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-718)

Source: [webp_dec.c:715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/dec/webp_dec.c#L715) · [decode.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L43) · [decode.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L53)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_876e6ad063c417b6"></a>
## `WebPGetMuxVersion`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
WEBP_EXTERN int WebPGetMuxVersion ( void )
```

------------------------------------------------------------------------------

Returns the version number of the mux library, packed in hexadecimal using
8bits for each of major/minor/revision. E.g: v2.5.7 is 0x020507.

**Native result:** `int`.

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

**Call shape [`WebPGetMuxVersion`](../image.lm2#L71082):**

```lm2
image\libwebp\WebPGetMuxVersion()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [muxinternal.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxinternal.c&lang=en#line-45)

Source: [mux.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L98) · [mux.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L102) · [webpmux.c:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/webpmux.c#L741)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_bf53114ed94e0da4"></a>
## `WebPIAppend`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `idec` | `@WebPIDecoder` | Incremental WebP decoder state. † |
| `data` | `const_uint8_t_ptr` | Encoded WebP image data. † |
| `data_size` | `size_t` | Length or extent of the data referenced by `data`. † |

**LMX result type:** `VP8StatusCode`.

```c
WEBP_EXTERN VP8StatusCode WebPIAppend ( WebPIDecoder * idec , const uint8_t * data , size_t data_size )
```

Copies and decodes the next available data. Returns VP8_STATUS_OK when the image is successfully decoded. Returns VP8_STATUS_SUSPENDED when more data is expected. Returns error in other cases.

**Native result:** `VP8StatusCode`.

**Call shape [`WebPIAppend`](../image.lm2#L70114):**

```lm2
image\libwebp\WebPIAppend(input_idec input_data input_data_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [idec_dec.c:804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=en#line-804)

Source: [decode.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L330) · [decode.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L333)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_c2c085d0415ee669"></a>
## `WebPIDecGetRGB`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `idec` | `@const_WebPIDecoder` | Incremental WebP decoder state. † |
| `last_y` | `@int` | Receives the last row reached by the incremental decoder. † |
| `width` | `@int` | Width of the WebP image. † |
| `height` | `@int` | Height of the WebP image. † |
| `stride` | `@int` | Receives the byte distance between rows of the decoded RGB pixel buffer. † |

**LMX result type:** `@WEBP_NODISCARD_uint8_t`.

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPIDecGetRGB ( const WebPIDecoder * idec , int * last_y , int * width , int * height , int * stride )
```

Returns the RGB/A image decoded so far. Returns NULL if output params are not initialized yet. The RGB/A output type corresponds to the colorspace specified during call to WebPINewDecoder() or WebPINewRGB(). *last_y is the index of last decoded row in raster scan order. Some pointers (*last_y, *width etc.) can be NULL if corresponding information is not needed. The values in these pointers are only valid on successful (non-NULL) return.

**Native result:** `WEBP_NODISCARD uint8_t *`.

**Call shape [`WebPIDecGetRGB`](../image.lm2#L70734):**

```lm2
image\libwebp\WebPIDecGetRGB(input_idec input_last_y input_width input_height input_stride)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [idec_dec.c:877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=en#line-877)

Source: [decode.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L344) · [decode.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L351)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_b2d698f8b40eca13"></a>
## `WebPIDecGetYUV`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `idec` | `@const_WebPIDecoder` | Incremental WebP decoder state. † |
| `last_y` | `@int` | Receives the last row reached by the incremental decoder. † |
| `u` | `@@uint8_t` | U chrominance plane of the decoded image. † |
| `v` | `@@uint8_t` | V chrominance plane of the decoded image. † |
| `width` | `@int` | Width of the WebP image. † |
| `height` | `@int` | Height of the WebP image. † |
| `stride` | `@int` | Receives the byte distance between consecutive rows of the decoded luma plane. † |
| `uv_stride` | `@int` | Receives the shared byte distance between consecutive rows in the U and V chroma planes. † |

**LMX result type:** `@WEBP_NODISCARD_WEBP_INLINE_uint8_t`.

```c
WEBP_NODISCARD static WEBP_INLINE uint8_t * WebPIDecGetYUV ( const WebPIDecoder * idec , int * last_y , uint8_t * * u , uint8_t * * v , int * width , int * height , int * stride , int * uv_stride )
```

Deprecated alpha-less version of WebPIDecGetYUVA(): it will ignore the alpha information (if present). Kept for backward compatibility.

**Native result:** `WEBP_NODISCARD WEBP_INLINE uint8_t *`.

**Call shape [`WebPIDecGetYUV`](../image.lm2#L70811):**

```lm2
image\libwebp\WebPIDecGetYUV(input_idec input_last_y input_u input_v input_width input_height input_stride input_uv_stride)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [decode.h:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-365)

Source: [decode.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L363) · [decode.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L365)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_40d124326ab6c82f"></a>
## `WebPIDecGetYUVA`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `idec` | `@const_WebPIDecoder` | Incremental WebP decoder state. † |
| `last_y` | `@int` | Receives the last row reached by the incremental decoder. † |
| `u` | `@@uint8_t` | U chrominance plane of the decoded image. † |
| `v` | `@@uint8_t` | V chrominance plane of the decoded image. † |
| `a` | `@@uint8_t` | Receives the alpha-plane pointer, or a null pointer when no alpha information is present. † |
| `width` | `@int` | Width of the WebP image. † |
| `height` | `@int` | Height of the WebP image. † |
| `stride` | `@int` | Receives the byte distance between consecutive rows of the decoded luma plane. † |
| `uv_stride` | `@int` | Receives the shared byte distance between consecutive rows in the U and V chroma planes. † |
| `a_stride` | `@int` | Receives the byte distance between rows of the alpha plane. † |

**LMX result type:** `@WEBP_NODISCARD_uint8_t`.

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPIDecGetYUVA ( const WebPIDecoder * idec , int * last_y , uint8_t * * u , uint8_t * * v , uint8_t * * a , int * width , int * height , int * stride , int * uv_stride , int * a_stride )
```

Same as above function to get a YUVA image. Returns pointer to the luma plane or NULL in case of error. If there is no alpha information the alpha pointer '*a' will be returned NULL.

**Native result:** `WEBP_NODISCARD uint8_t *`.

**Call shape [`WebPIDecGetYUVA`](../image.lm2#L70785):**

```lm2
image\libwebp\WebPIDecGetYUVA(input_idec input_last_y input_u input_v input_a input_width input_height input_stride input_uv_stride input_a_stride)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [idec_dec.c:893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=en#line-893)

Source: [decode.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L355) · [decode.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L358)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_b7074d203398c28e"></a>
## `WebPIDecode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_uint8_t_ptr` | Encoded WebP image data. † |
| `data_size` | `size_t` | Length or extent of the data referenced by `data`. † |
| `config` | `@WebPDecoderConfig` | WebP decoder configuration and output description. † |

**LMX result type:** `@WEBP_NODISCARD_WebPIDecoder`.

```c
WEBP_NODISCARD WEBP_EXTERN WebPIDecoder * WebPIDecode ( const uint8_t * data , size_t data_size , WebPDecoderConfig * config )
```

Instantiate a new incremental decoder object with the requested configuration. The bitstream can be passed using 'data' and 'data_size' parameter, in which case the features will be parsed and stored into config->input. Otherwise, 'data' can be NULL and no parsing will occur. Note that 'config' can be NULL too, in which case a default configuration is used. If 'config' is not NULL, it must outlive the WebPIDecoder object as some references to its fields will be used. No internal copy of 'config' is made. The return WebPIDecoder object must always be deleted calling WebPIDelete(). Returns NULL in case of error (and config->status will then reflect the error condition, if available).

**Native result:** `WEBP_NODISCARD WebPIDecoder *`.

**Call shape [`WebPIDecode`](../image.lm2#L69555):**

```lm2
image\libwebp\WebPIDecode(input_data input_data_size input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [idec_dec.c:665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=en#line-665)

Source: [decode.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L491) · [decode.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L502)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_3decc44ce71f3c18"></a>
## `WebPIDecodedArea`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `idec` | `@const_WebPIDecoder` | Incremental WebP decoder state. † |
| `left` | `@int` | Receives the left pixel coordinate of the currently displayable rectangle. † |
| `top` | `@int` | Receives the top pixel coordinate of the currently displayable rectangle. † |
| `width` | `@int` | Width of the WebP image. † |
| `height` | `@int` | Height of the WebP image. † |

**LMX result type:** `@WEBP_NODISCARD_const_WebPDecBuffer`.

```c
WEBP_NODISCARD WEBP_EXTERN const WebPDecBuffer * WebPIDecodedArea ( const WebPIDecoder * idec , int * left , int * top , int * width , int * height )
```

Generic call to retrieve information about the displayable area. If non NULL, the left/right/width/height pointers are filled with the visible rectangular area so far. Returns NULL in case the incremental decoder object is in an invalid state. Otherwise returns the pointer to the internal representation. This structure is read-only, tied to WebPIDecoder's lifespan and should not be modified.

**Native result:** `WEBP_NODISCARD const WebPDecBuffer *`.

**Call shape [`WebPIDecodedArea`](../image.lm2#L70755):**

```lm2
image\libwebp\WebPIDecodedArea(input_idec input_left input_top input_width input_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [idec_dec.c:861](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=en#line-861)

Source: [decode.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L372) · [decode.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L378)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_bce7062b00b5902f"></a>
## `WebPIDelete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `idec` | `@WebPIDecoder` | Incremental WebP decoder state. † |

```c
WEBP_EXTERN void WebPIDelete ( WebPIDecoder * idec )
```

Deletes the WebPIDecoder object and associated memory. Must always be called if WebPINewDecoder, WebPINewRGB or WebPINewYUV succeeded.

**Native result:** `void`.

**Call shape [`WebPIDelete`](../image.lm2#L71294):**

```lm2
image\libwebp\WebPIDelete(input_idec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [idec_dec.c:693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=en#line-693)

Source: [decode.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L326) · [decode.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L328)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_0c211d5c4434c924"></a>
## `WebPINewDecoder`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `output_buffer` | `@WebPDecBuffer` | Decoded WebP pixel-buffer descriptor. † |

**LMX result type:** `@WEBP_NODISCARD_WebPIDecoder`.

```c
WEBP_NODISCARD WEBP_EXTERN WebPIDecoder * WebPINewDecoder ( WebPDecBuffer * output_buffer )
```

Creates a new incremental decoder with the supplied buffer parameter. This output_buffer can be passed NULL, in which case a default output buffer is used (with MODE_RGB). Otherwise, an internal reference to 'output_buffer' is kept, which means that the lifespan of 'output_buffer' must be larger than that of the returned WebPIDecoder object. The supplied 'output_buffer' content MUST NOT be changed between calls to WebPIAppend() or WebPIUpdate() unless 'output_buffer.is_external_memory' is not set to 0. In such a case, it is allowed to modify the pointers, size and stride of output_buffer.u.RGBA or output_buffer.u.YUVA, provided they remain within valid bounds. All other fields of WebPDecBuffer MUST remain constant between calls. Returns NULL if the allocation failed.

------------------------------------------------------------------------------
Public functions

**Native result:** `WEBP_NODISCARD WebPIDecoder *`.

**Call shape [`WebPINewDecoder`](../image.lm2#L71261):**

```lm2
image\libwebp\WebPINewDecoder(input_output_buffer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [idec_dec.c:661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=en#line-661)

Source: [idec_dec.c:658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/dec/idec_dec.c#L658) · [decode.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L273) · [decode.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L285)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_7ff7f15c485b24fd"></a>
## `WebPINewRGB`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `csp` | `WEBP_CSP_MODE` | Output colour mode selecting channel order, alpha handling and sample packing. † |
| `output_buffer` | `@uint8_t` | Optional preallocated pixel destination, or null to request internal allocation when decoding starts. † |
| `output_buffer_size` | `size_t` | Length or extent of the data referenced by `output_buffer`. † |
| `output_stride` | `int` | Byte distance between consecutive rows in the output pixel buffer. † |

**LMX result type:** `@WEBP_NODISCARD_WebPIDecoder`.

```c
WEBP_NODISCARD WEBP_EXTERN WebPIDecoder * WebPINewRGB ( WEBP_CSP_MODE csp , uint8_t * output_buffer , size_t output_buffer_size , int output_stride )
```

This function allocates and initializes an incremental-decoder object, which will output the RGB/A samples specified by 'csp' into a preallocated buffer 'output_buffer'. The size of this buffer is at least 'output_buffer_size' and the stride (distance in bytes between two scanlines) is specified by 'output_stride'. Additionally, output_buffer can be passed NULL in which case the output buffer will be allocated automatically when the decoding starts. The colorspace 'csp' is taken into account for allocating this buffer. All other parameters are ignored. Returns NULL if the allocation failed, or if some parameters are invalid.

------------------------------------------------------------------------------
Wrapper toward WebPINewDecoder

**Native result:** `WEBP_NODISCARD WebPIDecoder *`.

**Call shape [`WebPINewRGB`](../image.lm2#L69303):**

```lm2
image\libwebp\WebPINewRGB(input_csp input_output_buffer input_output_buffer_size input_output_stride)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [idec_dec.c:715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=en#line-715)

Source: [idec_dec.c:712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/dec/idec_dec.c#L712) · [decode.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L288) · [decode.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L298)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_0059a7469d5b820e"></a>
## `WebPINewYUV`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `luma` | `@uint8_t` | Luminance plane of the decoded image. † |
| `luma_size` | `size_t` | Length or extent of the data referenced by `luma`. † |
| `luma_stride` | `int` | Byte distance between rows in the destination luma plane. † |
| `u` | `@uint8_t` | U chrominance plane of the decoded image. † |
| `u_size` | `size_t` | Length or extent of the data referenced by `u`. † |
| `u_stride` | `int` | Byte distance between rows of the destination U chroma plane. † |
| `v` | `@uint8_t` | V chrominance plane of the decoded image. † |
| `v_size` | `size_t` | Length or extent of the data referenced by `v`. † |
| `v_stride` | `int` | Byte distance between rows of the destination V chroma plane. † |

**LMX result type:** `@WEBP_NODISCARD_WebPIDecoder`.

```c
WEBP_NODISCARD WEBP_EXTERN WebPIDecoder * WebPINewYUV ( uint8_t * luma , size_t luma_size , int luma_stride , uint8_t * u , size_t u_size , int u_stride , uint8_t * v , size_t v_size , int v_stride )
```

Deprecated version of the above, without the alpha plane. Kept for backward compatibility.

**Native result:** `WEBP_NODISCARD WebPIDecoder *`.

**Call shape [`WebPINewYUV`](../image.lm2#L71046):**

```lm2
image\libwebp\WebPINewYUV(input_luma input_luma_size input_luma_stride input_u input_u_size input_u_stride input_v input_v_size input_v_stride)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [idec_dec.c:782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=en#line-782)

Source: [decode.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L319) · [decode.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L321)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_2cee5b557c32f941"></a>
## `WebPINewYUVA`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `luma` | `@uint8_t` | Luminance plane of the decoded image. † |
| `luma_size` | `size_t` | Length or extent of the data referenced by `luma`. † |
| `luma_stride` | `int` | Byte distance between rows in the destination luma plane. † |
| `u` | `@uint8_t` | U chrominance plane of the decoded image. † |
| `u_size` | `size_t` | Length or extent of the data referenced by `u`. † |
| `u_stride` | `int` | Byte distance between rows of the destination U chroma plane. † |
| `v` | `@uint8_t` | V chrominance plane of the decoded image. † |
| `v_size` | `size_t` | Length or extent of the data referenced by `v`. † |
| `v_stride` | `int` | Byte distance between rows of the destination V chroma plane. † |
| `a` | `@uint8_t` | Optional destination alpha plane, or null when no caller-provided alpha buffer is supplied. † |
| `a_size` | `size_t` | Length or extent of the data referenced by `a`. † |
| `a_stride` | `int` | Byte distance between rows of the caller-provided alpha plane. † |

**LMX result type:** `@WEBP_NODISCARD_WebPIDecoder`.

```c
WEBP_NODISCARD WEBP_EXTERN WebPIDecoder * WebPINewYUVA ( uint8_t * luma , size_t luma_size , int luma_stride , uint8_t * u , size_t u_size , int u_stride , uint8_t * v , size_t v_size , int v_stride , uint8_t * a , size_t a_size , int a_stride )
```

This function allocates and initializes an incremental-decoder object, which will output the raw luma/chroma samples into a preallocated planes if supplied. The luma plane is specified by its pointer 'luma', its size 'luma_size' and its stride 'luma_stride'. Similarly, the chroma-u plane is specified by the 'u', 'u_size' and 'u_stride' parameters, and the chroma-v plane by 'v' and 'v_size'. And same for the alpha-plane. The 'a' pointer can be pass NULL in case one is not interested in the transparency plane. Conversely, 'luma' can be passed NULL if no preallocated planes are supplied. In this case, the output buffer will be automatically allocated (using MODE_YUVA) when decoding starts. All parameters are then ignored. Returns NULL if the allocation failed or if a parameter is invalid.

**Native result:** `WEBP_NODISCARD WebPIDecoder *`.

**Call shape [`WebPINewYUVA`](../image.lm2#L71019):**

```lm2
image\libwebp\WebPINewYUVA(input_luma input_luma_size input_luma_stride input_u input_u_size input_u_stride input_v input_v_size input_v_stride input_a input_a_size input_a_stride)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [idec_dec.c:739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=en#line-739)

Source: [decode.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L302) · [decode.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L313)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_ef922be3d8759220"></a>
## `WebPIUpdate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `idec` | `@WebPIDecoder` | Incremental WebP decoder state. † |
| `data` | `const_uint8_t_ptr` | Encoded WebP image data. † |
| `data_size` | `size_t` | Length or extent of the data referenced by `data`. † |

**LMX result type:** `VP8StatusCode`.

```c
WEBP_EXTERN VP8StatusCode WebPIUpdate ( WebPIDecoder * idec , const uint8_t * data , size_t data_size )
```

A variant of the above function to be used when data buffer contains partial data from the beginning. In this case data buffer is not copied to the internal memory. Note that the value of the 'data' pointer can change between calls to WebPIUpdate, for instance when the data buffer is resized to fit larger data.

**Native result:** `VP8StatusCode`.

**Call shape [`WebPIUpdate`](../image.lm2#L70124):**

```lm2
image\libwebp\WebPIUpdate(input_idec input_data input_data_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [idec_dec.c:825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=en#line-825)

Source: [decode.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L336) · [decode.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L341)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_1b850d7d394cb499"></a>
## `WebPInitDecBuffer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@WebPDecBuffer` | Decoded WebP pixel-buffer descriptor. † |

**LMX result type:** `WEBP_NODISCARD_WEBP_INLINE_int`.

```c
WEBP_NODISCARD static WEBP_INLINE int WebPInitDecBuffer ( WebPDecBuffer * buffer )
```

Initialize the structure as empty. Must be called before any other use. Returns false in case of version mismatch

**Native result:** `WEBP_NODISCARD WEBP_INLINE int`.

**Call shape [`WebPInitDecBuffer`](../image.lm2#L71238):**

```lm2
image\libwebp\WebPInitDecBuffer(input_buffer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [decode.h:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-224)

Source: [decode.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L222) · [decode.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L224)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_75c532d2ee127464"></a>
## `WebPInitDecBufferInternal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@WebPDecBuffer` | Decoded WebP pixel-buffer descriptor. † |
| `arg2` | `int` | Caller ABI version checked against the linked WebP library. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPInitDecBufferInternal ( WebPDecBuffer * , int )
```

Internal, version-checked, entry point

------------------------------------------------------------------------------
constructors / destructors

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPInitDecBufferInternal`](../image.lm2#L70085):**

```lm2
image\libwebp\WebPInitDecBufferInternal(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [buffer_dec.c:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fbuffer_dec.c&lang=en#line-233)

Source: [buffer_dec.c:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/dec/buffer_dec.c#L230) · [decode.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L219) · [decode.h:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L220) · [buffer_dec.c:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/dec/buffer_dec.c#L233)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_f5a5d54ac7373102"></a>
## `WebPInitDecoderConfig`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `@WebPDecoderConfig` | WebP decoder configuration and output description. † |

**LMX result type:** `WEBP_NODISCARD_WEBP_INLINE_int`.

```c
WEBP_NODISCARD static WEBP_INLINE int WebPInitDecoderConfig ( WebPDecoderConfig * config )
```

Initialize the configuration as empty. This function must always be called first, unless WebPGetFeatures() is to be called. Returns false in case of mismatched version.

**Native result:** `WEBP_NODISCARD WEBP_INLINE int`.

**Call shape [`WebPInitDecoderConfig`](../image.lm2#L71273):**

```lm2
image\libwebp\WebPInitDecoderConfig(input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [decode.h:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-481)

Source: [decode.h:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L478) · [decode.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L481)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_a70d581cb47c50cf"></a>
## `WebPInitDecoderConfigInternal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@WebPDecoderConfig` | WebP decoder configuration and output description. † |
| `arg2` | `int` | Caller ABI version checked against the linked WebP library. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPInitDecoderConfigInternal ( WebPDecoderConfig * , int )
```

Internal, version-checked, entry point

------------------------------------------------------------------------------
Advance decoding API

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPInitDecoderConfigInternal`](../image.lm2#L70098):**

```lm2
image\libwebp\WebPInitDecoderConfigInternal(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [webp_dec.c:739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-739)

Source: [webp_dec.c:736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/dec/webp_dec.c#L736) · [decode.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L474) · [decode.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L475) · [webp_dec.c:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/dec/webp_dec.c#L739)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_f6024dfd2dc0da83"></a>
## `WebPIsAlphaMode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mode` | `WEBP_CSP_MODE` | Colour mode tested for alpha support, premultiplied components or RGB representation. † |

**LMX result type:** `int`.

```c
static WEBP_INLINE int WebPIsAlphaMode ( WEBP_CSP_MODE mode )
```

**Native result:** `WEBP_INLINE int`.

**Call shape [`WebPIsAlphaMode`](../image.lm2#L68702):**

```lm2
image\libwebp\WebPIsAlphaMode(input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [decode.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-171)

Source: [decode.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L171)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_488d43f9ec949f60"></a>
## `WebPIsPremultipliedMode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mode` | `WEBP_CSP_MODE` | Colour mode tested for alpha support, premultiplied components or RGB representation. † |

**LMX result type:** `int`.

```c
static WEBP_INLINE int WebPIsPremultipliedMode ( WEBP_CSP_MODE mode )
```

Some useful macros:

**Native result:** `WEBP_INLINE int`.

**Call shape [`WebPIsPremultipliedMode`](../image.lm2#L68708):**

```lm2
image\libwebp\WebPIsPremultipliedMode(input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [decode.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-166)

Source: [decode.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L165) · [decode.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L166)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_2dee8587081f65cc"></a>
## `WebPIsRGBMode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mode` | `WEBP_CSP_MODE` | Colour mode tested for alpha support, premultiplied components or RGB representation. † |

**LMX result type:** `int`.

```c
static WEBP_INLINE int WebPIsRGBMode ( WEBP_CSP_MODE mode )
```

**Native result:** `WEBP_INLINE int`.

**Call shape [`WebPIsRGBMode`](../image.lm2#L68713):**

```lm2
image\libwebp\WebPIsRGBMode(input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [decode.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-177)

Source: [decode.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L177)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_07bd0548b060a900"></a>
## `WebPMalloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `size` | `size_t` | Number of bytes to allocate for a buffer later released with WebPFree. † |

**LMX result type:** `@WEBP_NODISCARD_void`.

```c
WEBP_NODISCARD WEBP_EXTERN void * WebPMalloc ( size_t size )
```

Allocates 'size' bytes of memory. Returns NULL upon error. Memory must be deallocated by calling WebPFree(). This function is made available by the core 'libwebp' library.

Public API functions.

**Native result:** `WEBP_NODISCARD void *`.

**Upstream usage excerpt:**

```c

if (!ExUtilReadFileToWebPData(argv[0], &args->argv_data)) {
  return 0;
}
args->own_argv = 1;
args->argv = (const char**)WebPMalloc(MAX_ARGC * sizeof(*args->argv));
if (args->argv == NULL) {
  ExUtilDeleteCommandLineArguments(args);
  return 0;
}

argc = 0;
for (cur = strtok((char*)args->argv_data.bytes, sep);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Execution: NOT_RUN.

**Call shape [`WebPMalloc`](../image.lm2#L71499):**

```lm2
image\libwebp\WebPMalloc(input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [utils.c:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Futils%2Futils.c&lang=en#line-226)

Source: [utils.c:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/utils/utils.c#L224) · [types.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/types.h#L81) · [types.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/types.h#L84) · [example_util.c:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/example_util.c#L106)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_338aa5b20e2e9a84"></a>
## `WebPMemoryWrite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_uint8_t_ptr` | Next block of encoded WebP bytes to append to the memory writer. † |
| `data_size` | `size_t` | Length or extent of the data referenced by `data`. † |
| `picture` | `@const_WebPPicture` | WebP image picture descriptor used by the encoder. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPMemoryWrite ( const uint8_t * data , size_t data_size , const WebPPicture * picture )
```

The custom writer to be used with WebPMemoryWriter as custom_ptr. Upon completion, writer.mem and writer.size will hold the coded data. writer.mem must be freed by calling WebPMemoryWriterClear.

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPMemoryWrite`](../image.lm2#L69571):**

```lm2
image\libwebp\WebPMemoryWrite(input_data input_data_size input_picture)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [picture_enc.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-197)

Source: [encode.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L261) · [encode.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L264)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_112432d11545be18"></a>
## `WebPMemoryWriterClear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@WebPMemoryWriter` | Memory-writer state containing the accumulated encoded buffer, its size and capacity. † |

```c
WEBP_EXTERN void WebPMemoryWriterClear ( WebPMemoryWriter * writer )
```

The following must be called to deallocate writer->mem memory. The 'writer' object itself is not deallocated.

**Native result:** `void`.

**Call shape [`WebPMemoryWriterClear`](../image.lm2#L71331):**

```lm2
image\libwebp\WebPMemoryWriterClear(input_writer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [picture_enc.c:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-229)

Source: [encode.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L258) · [encode.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L260)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_d1f8d903f7ae051a"></a>
## `WebPMemoryWriterInit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@WebPMemoryWriter` | Memory-writer state containing the accumulated encoded buffer, its size and capacity. † |

```c
WEBP_EXTERN void WebPMemoryWriterInit ( WebPMemoryWriter * writer )
```

The following must be called first before any use.

------------------------------------------------------------------------------
WebPMemoryWriter: Write-to-memory

**Native result:** `void`.

**Call shape [`WebPMemoryWriterInit`](../image.lm2#L71337):**

```lm2
image\libwebp\WebPMemoryWriterInit(input_writer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [picture_enc.c:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-191)

Source: [picture_enc.c:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/enc/picture_enc.c#L188) · [encode.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L255) · [encode.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L256)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_92cd8b0256c94397"></a>
## `WebPMuxAssemble`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mux` | `@WebPMux` | (in/out) object whose chunks are to be assembled |
| `assembled_data` | `@WebPData` | (out) assembled WebP data |

**LMX result type:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPMuxAssemble ( WebPMux * mux , WebPData * assembled_data )
```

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

**Call shape [`WebPMuxAssemble`](../image.lm2#L70198):**

```lm2
image\libwebp\WebPMuxAssemble(input_mux input_assembled_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [muxedit.c:610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-610)

Source: [mux.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L386) · [mux.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L401) · [webpmux.c:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/webpmux.c#L434) · [mux.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L395) · [mux.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L394)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_4e495e7a65bdb14b"></a>
## `WebPMuxCreate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bitstream` | `@const_WebPData` | (in) the bitstream data in WebP RIFF format |
| `copy_data` | `int` | (in) value 1 indicates given data WILL be copied to the mux object and value 0 indicates data will NOT be copied. If the data is not copied, it must exist for the lifetime of the mux object. |

**LMX result type:** `@WEBP_NODISCARD_WEBP_INLINE_WebPMux`.

```c
WEBP_NODISCARD static WEBP_INLINE WebPMux * WebPMuxCreate ( const WebPData * bitstream , int copy_data )
```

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

**Call shape [`WebPMuxCreate`](../image.lm2#L70562):**

```lm2
image\libwebp\WebPMuxCreate(input_bitstream input_copy_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mux.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-140)

Source: [mux.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L130) · [mux.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L140) · [webpmux.c:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/webpmux.c#L403) · [mux.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L132) · [mux.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L133)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_c67f2c99f5ae8dc2"></a>
## `WebPMuxCreateInternal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_WebPData` | WebP byte-buffer descriptor containing data and its length. † |
| `arg2` | `int` | Nonzero copies the supplied WebP data, while zero allows the mux object to reference it. † |
| `arg3` | `int` | Caller ABI version checked against the linked WebP library. † |

**LMX result type:** `@WEBP_NODISCARD_WebPMux`.

```c
WEBP_NODISCARD WEBP_EXTERN WebPMux * WebPMuxCreateInternal ( const WebPData * , int , int )
```

------------------------------------------------------------------------------ Create a mux object from WebP-RIFF data.

**Native result:** `WEBP_NODISCARD WebPMux *`.

**Call shape [`WebPMuxCreateInternal`](../image.lm2#L70578):**

```lm2
image\libwebp\WebPMuxCreateInternal(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [muxread.c:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=en#line-187)

Source: [muxread.c:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/mux/muxread.c#L184) · [mux.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L127) · [muxread.c:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/mux/muxread.c#L187)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_4ae08005508cae8b"></a>
## `WebPMuxDelete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mux` | `@WebPMux` | (in/out) object to be deleted |

```c
WEBP_EXTERN void WebPMuxDelete ( WebPMux * mux )
```

Deletes the mux object. Parameters: mux - (in/out) object to be deleted

**Native result:** `void`.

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

**Call shape [`WebPMuxDelete`](../image.lm2#L71347):**

```lm2
image\libwebp\WebPMuxDelete(input_mux)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [muxedit.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-65)

Source: [mux.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L118) · [mux.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L121) · [webpmux.c:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/webpmux.c#L478) · [mux.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L120)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_7b617a39a3d0712a"></a>
## `WebPMuxDeleteChunk`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mux` | `@WebPMux` | (in/out) object from which the chunk is to be deleted |
| `fourcc` | `const_char_array_4_parameter` | (in) a character array containing the fourcc of the chunk; e.g., "ICCP", "XMP ", "EXIF" etc. |

**LMX result type:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPMuxDeleteChunk ( WebPMux * mux , const char fourcc [ 4 ] )
```

Deletes the chunk with the given 'fourcc' from the mux object. Parameters: mux - (in/out) object from which the chunk is to be deleted fourcc - (in) a character array containing the fourcc of the chunk; e.g., "ICCP", "XMP ", "EXIF" etc.

------------------------------------------------------------------------------
Delete API(s).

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

**Call shape [`WebPMuxDeleteChunk`](../image.lm2#L70142):**

```lm2
image\libwebp\WebPMuxDeleteChunk(input_mux input_fourcc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [muxedit.c:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-386)

Source: [muxedit.c:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/mux/muxedit.c#L383) · [mux.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L188) · [mux.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L198) · [webpmux.c:1213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/webpmux.c#L1213) · [mux.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L191) · [mux.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L190)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_b1f340c9d7d08b34"></a>
## `WebPMuxDeleteFrame`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mux` | `@WebPMux` | (in/out) object from which a frame is to be deleted |
| `nth` | `uint32_t` | (in) The position from which the frame is to be deleted |

**LMX result type:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPMuxDeleteFrame ( WebPMux * mux , uint32_t nth )
```

Deletes a frame from the mux object. nth=0 has a special meaning - last position. Parameters: mux - (in/out) object from which a frame is to be deleted nth - (in) The position from which the frame is to be deleted

**Result:** WEBP_MUX_INVALID_ARGUMENT - if mux is NULL.
WEBP_MUX_NOT_FOUND - If there are less than nth frames in the mux object
before deletion.
WEBP_MUX_OK - on success.

**Call shape [`WebPMuxDeleteFrame`](../image.lm2#L70272):**

```lm2
image\libwebp\WebPMuxDeleteFrame(input_mux input_nth)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [muxedit.c:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-391)

Source: [mux.h:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L275) · [mux.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L285) · [mux.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L278) · [mux.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L279)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_0d295b5817b0c8a5"></a>
## `WebPMuxGetAnimationParams`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mux` | `@const_WebPMux` | (in) object from which the animation parameters to be fetched |
| `params` | `@WebPMuxAnimParams` | (out) animation parameters extracted from the ANIM chunk |

**LMX result type:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPMuxGetAnimationParams ( const WebPMux * mux , WebPMuxAnimParams * params )
```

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

**Call shape [`WebPMuxGetAnimationParams`](../image.lm2#L70866):**

```lm2
image\libwebp\WebPMuxGetAnimationParams(input_mux input_params)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [muxread.c:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=en#line-515)

Source: [mux.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L312) · [mux.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L320) · [webpmux.c:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/webpmux.c#L223) · [mux.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L314) · [mux.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L315)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_2e8cb8d63b3f2d90"></a>
## `WebPMuxGetCanvasSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mux` | `@const_WebPMux` | (in) object from which the canvas size is to be fetched |
| `width` | `@int` | (out) canvas width |
| `height` | `@int` | (out) canvas height |

**LMX result type:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPMuxGetCanvasSize ( const WebPMux * mux , int * width , int * height )
```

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

**Call shape [`WebPMuxGetCanvasSize`](../image.lm2#L70885):**

```lm2
image\libwebp\WebPMuxGetCanvasSize(input_mux input_width input_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [muxread.c:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=en#line-374)

Source: [mux.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L344) · [mux.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L356) · [webpmux.c:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/webpmux.c#L196) · [mux.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L351) · [mux.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L349) · [mux.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L350)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_52e3cd93051553c8"></a>
## `WebPMuxGetChunk`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mux` | `@const_WebPMux` | (in) object from which the chunk data is to be fetched |
| `fourcc` | `const_char_array_4_parameter` | (in) a character array containing the fourcc of the chunk; e.g., "ICCP", "XMP ", "EXIF" etc. |
| `chunk_data` | `@WebPData` | (out) returned chunk data |

**LMX result type:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPMuxGetChunk ( const WebPMux * mux , const char fourcc [ 4 ] , WebPData * chunk_data )
```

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

**Call shape [`WebPMuxGetChunk`](../image.lm2#L70850):**

```lm2
image\libwebp\WebPMuxGetChunk(input_mux input_fourcc input_chunk_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [muxread.c:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=en#line-437)

Source: [mux.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L173) · [mux.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L185) · [webpmux.c:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/webpmux.c#L270) · [mux.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L179) · [mux.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L177) · [mux.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L176)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_8f8c59b620975263"></a>
## `WebPMuxGetFeatures`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mux` | `@const_WebPMux` | (in) object from which the features are to be fetched |
| `flags` | `@uint32_t` | (out) the flags specifying which features are present in the mux object. This will be an OR of various flag values. Enum 'WebPFeatureFlags' can be used to test individual flag values. |

**LMX result type:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPMuxGetFeatures ( const WebPMux * mux , uint32_t * flags )
```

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

**Call shape [`WebPMuxGetFeatures`](../image.lm2#L70904):**

```lm2
image\libwebp\WebPMuxGetFeatures(input_mux input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [muxread.c:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=en#line-381)

Source: [mux.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L359) · [mux.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L372) · [webpmux.c:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/webpmux.c#L200) · [mux.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L365) · [mux.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L364)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_546caf516e3a1cb7"></a>
## `WebPMuxGetFrame`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mux` | `@const_WebPMux` | (in) object from which the info is to be fetched |
| `nth` | `uint32_t` | (in) index of the frame in the mux object |
| `frame` | `@WebPMuxFrameInfo` | (out) data of the returned frame |

**LMX result type:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPMuxGetFrame ( const WebPMux * mux , uint32_t nth , WebPMuxFrameInfo * frame )
```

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

**Call shape [`WebPMuxGetFrame`](../image.lm2#L70925):**

```lm2
image\libwebp\WebPMuxGetFrame(input_mux input_nth input_frame)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [muxread.c:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=en#line-494)

Source: [mux.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L257) · [mux.h:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L272) · [webpmux.c:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/webpmux.c#L239) · [mux.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L265) · [mux.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L263) · [mux.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L264)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_98e2050dd796478f"></a>
## `WebPMuxNew`

### Arguments

No arguments.

**LMX result type:** `@WEBP_NODISCARD_WEBP_INLINE_WebPMux`.

```c
WEBP_NODISCARD static WEBP_INLINE WebPMux * WebPMuxNew ( void )
```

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

**Call shape [`WebPMuxNew`](../image.lm2#L71092):**

```lm2
image\libwebp\WebPMuxNew()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [mux.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-114)

Source: [mux.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L110) · [mux.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L114) · [webpmux.c:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/webpmux.c#L445)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_553417cff9b70485"></a>
## `WebPMuxNumChunks`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mux` | `@const_WebPMux` | (in) object from which the info is to be fetched |
| `id` | `WebPChunkId` | (in) chunk id specifying the type of chunk |
| `num_elements` | `@int` | (out) number of chunks with the given chunk id |

**LMX result type:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPMuxNumChunks ( const WebPMux * mux , WebPChunkId id , int * num_elements )
```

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

**Call shape [`WebPMuxNumChunks`](../image.lm2#L70829):**

```lm2
image\libwebp\WebPMuxNumChunks(input_mux input_id input_num_elements)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [muxread.c:553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=en#line-553)

Source: [mux.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L375) · [mux.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L383) · [webpmux.c:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/webpmux.c#L228) · [mux.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L378) · [mux.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L377) · [mux.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L379)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_b86c576fa2d14c62"></a>
## `WebPMuxPushFrame`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mux` | `@WebPMux` | (in/out) object to which the frame is to be added |
| `frame` | `@const_WebPMuxFrameInfo` | (in) frame data. |
| `copy_data` | `int` | (in) value 1 indicates given data WILL be copied to the mux object and value 0 indicates data will NOT be copied. If the data is not copied, it must exist until a call to WebPMuxAssemble() is made. |

**LMX result type:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPMuxPushFrame ( WebPMux * mux , const WebPMuxFrameInfo * frame , int copy_data )
```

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

**Call shape [`WebPMuxPushFrame`](../image.lm2#L70256):**

```lm2
image\libwebp\WebPMuxPushFrame(input_mux input_frame input_copy_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [muxedit.c:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-275)

Source: [mux.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L236) · [mux.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L254) · [webpmux.c:1031](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/webpmux.c#L1031) · [mux.h:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L245) · [mux.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L244) · [mux.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L243)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_e2f8107d9aa69ed5"></a>
## `WebPMuxSetAnimationParams`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mux` | `@WebPMux` | (in/out) object in which ANIM chunk is to be set/added |
| `params` | `@const_WebPMuxAnimParams` | (in) animation parameters. |

**LMX result type:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPMuxSetAnimationParams ( WebPMux * mux , const WebPMuxAnimParams * params )
```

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

**Call shape [`WebPMuxSetAnimationParams`](../image.lm2#L70235):**

```lm2
image\libwebp\WebPMuxSetAnimationParams(input_mux input_params)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [muxedit.c:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-336)

Source: [mux.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L300) · [mux.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L309) · [webpmux.c:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/webpmux.c#L455) · [mux.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L303) · [mux.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L304)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_71108fe4dc023c97"></a>
## `WebPMuxSetCanvasSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mux` | `@WebPMux` | (in) object to which the canvas size is to be set |
| `width` | `int` | (in) canvas width |
| `height` | `int` | (in) canvas height |

**LMX result type:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPMuxSetCanvasSize ( WebPMux * mux , int width , int height )
```

------------------------------------------------------------------------------ Misc Utilities.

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

**Result:** WEBP_MUX_INVALID_ARGUMENT - if mux is NULL; or
width or height are invalid or out of bounds
WEBP_MUX_OK - on success.

**Call shape [`WebPMuxSetCanvasSize`](../image.lm2#L70180):**

```lm2
image\libwebp\WebPMuxSetCanvasSize(input_mux input_width input_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [muxedit.c:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-357)

Source: [mux.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L323) · [mux.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L341) · [mux.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L336) · [mux.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L334) · [mux.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L335)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_55e09cd02e043d3a"></a>
## `WebPMuxSetChunk`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mux` | `@WebPMux` | (in/out) object to which the chunk is to be added |
| `fourcc` | `const_char_array_4_parameter` | (in) a character array containing the fourcc of the given chunk; e.g., "ICCP", "XMP ", "EXIF" etc. |
| `chunk_data` | `@const_WebPData` | (in) the chunk data to be added |
| `copy_data` | `int` | (in) value 1 indicates given data WILL be copied to the mux object and value 0 indicates data will NOT be copied. If the data is not copied, it must exist until a call to WebPMuxAssemble() is made. |

**LMX result type:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPMuxSetChunk ( WebPMux * mux , const char fourcc [ 4 ] , const WebPData * chunk_data , int copy_data )
```

------------------------------------------------------------------------------ Non-image chunks.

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

**Call shape [`WebPMuxSetChunk`](../image.lm2#L70163):**

```lm2
image\libwebp\WebPMuxSetChunk(input_mux input_fourcc input_chunk_data input_copy_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [muxedit.c:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-189)

Source: [muxedit.c:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/mux/muxedit.c#L186) · [mux.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L145) · [mux.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L169) · [webpmux.c:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/webpmux.c#L468) · [mux.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L159) · [mux.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L160) · [mux.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L157) · [mux.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L156)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_7d7fc335f32bad84"></a>
## `WebPMuxSetImage`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mux` | `@WebPMux` | (in/out) object in which the image is to be set |
| `bitstream` | `@const_WebPData` | (in) can be a raw VP8/VP8L bitstream or a single-image WebP file (non-animated) |
| `copy_data` | `int` | (in) value 1 indicates given data WILL be copied to the mux object and value 0 indicates data will NOT be copied. If the data is not copied, it must exist until a call to WebPMuxAssemble() is made. |

**LMX result type:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPMuxSetImage ( WebPMux * mux , const WebPData * bitstream , int copy_data )
```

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

**Call shape [`WebPMuxSetImage`](../image.lm2#L70219):**

```lm2
image\libwebp\WebPMuxSetImage(input_mux input_bitstream input_copy_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [muxedit.c:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-244)

Source: [mux.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L219) · [mux.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L233) · [webpmux.c:934](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libwebp/examples/webpmux.c#L934) · [mux.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L223) · [mux.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L225) · [mux.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L222)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_5e113a2544a5e9d5"></a>
## `WebPNewInternal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Caller ABI version checked against the linked WebP library. † |

**LMX result type:** `@WEBP_NODISCARD_WebPMux`.

```c
WEBP_NODISCARD WEBP_EXTERN WebPMux * WebPNewInternal ( int )
```

**Native result:** `WEBP_NODISCARD WebPMux *`.

**Call shape [`WebPNewInternal`](../image.lm2#L69283):**

```lm2
image\libwebp\WebPNewInternal(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [muxedit.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-37)

Source: [mux.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L108) · [muxedit.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/mux/muxedit.c#L37)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_3855bbfb12460cb1"></a>
## `WebPPictureARGBToYUVA`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `picture` | `@WebPPicture` | WebP image picture descriptor used by the encoder. † |
| `arg2` | `WebPEncCSP` | colorspace = WEBP_YUV420 |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureARGBToYUVA ( WebPPicture * picture , WebPEncCSP )
```

Converts picture->argb data to the YUV420A format. The 'colorspace' parameter is deprecated and should be equal to WEBP_YUV420. Upon return, picture->use_argb is set to false. The presence of real non-opaque transparent values is detected, and 'colorspace' will be adjusted accordingly. Note that this method is lossy. Returns false in case of error.

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPPictureARGBToYUVA`](../image.lm2#L70288):**

```lm2
image\libwebp\WebPPictureARGBToYUVA(input_picture input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [picture_csp_enc.c:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-657)

Source: [encode.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L490) · [encode.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L496) · [encode.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L497)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_efc7ce8b34c5de44"></a>
## `WebPPictureARGBToYUVADithered`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `picture` | `@WebPPicture` | WebP image picture descriptor used by the encoder. † |
| `colorspace` | `WebPEncCSP` | Target YUV colour-space and alpha-mode selection. † |
| `dithering` | `float` | Dither strength from 0 for none to 1 for the maximum. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureARGBToYUVADithered ( WebPPicture * picture , WebPEncCSP colorspace , float dithering )
```

Same as WebPPictureARGBToYUVA(), but the conversion is done using pseudo-random dithering with a strength 'dithering' between 0.0 (no dithering) and 1.0 (maximum dithering). This is useful for photographic picture.

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPPictureARGBToYUVADithered`](../image.lm2#L70304):**

```lm2
image\libwebp\WebPPictureARGBToYUVADithered(input_picture input_colorspace input_dithering)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [picture_csp_enc.c:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-652)

Source: [encode.h:499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L499) · [encode.h:503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L503)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_c6293a0054d472f3"></a>
## `WebPPictureAlloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `picture` | `@WebPPicture` | WebP image picture descriptor used by the encoder. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureAlloc ( WebPPicture * picture )
```

------------------------------------------------------------------------------ WebPPicture utils

Convenience allocation / deallocation based on picture->width/height:
Allocate y/u/v buffers as per colorspace/width/height specification.
Note! This function will free the previous buffer if needed.
Returns false in case of memory error.

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPPictureAlloc`](../image.lm2#L71370):**

```lm2
image\libwebp\WebPPictureAlloc(input_picture)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [picture_enc.c:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-167)

Source: [encode.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L383) · [encode.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L390)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_b0af5fbd0891501e"></a>
## `WebPPictureCopy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `@const_WebPPicture` | WebP image picture descriptor used by the encoder. † |
| `dst` | `@WebPPicture` | WebP image picture descriptor used by the encoder. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureCopy ( const WebPPicture * src , WebPPicture * dst )
```

Copy the pixels of *src into *dst, using WebPPictureAlloc. Upon return, *dst will fully own the copied pixels (this is not a view). The 'dst' picture need not be initialized as its content is overwritten. Returns false in case of memory allocation error.

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPPictureCopy`](../image.lm2#L70964):**

```lm2
image\libwebp\WebPPictureCopy(input_src input_dst)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [picture_rescale_enc.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=en#line-63) · [picture_rescale_enc.c:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=en#line-284)

Source: [encode.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L399) · [encode.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L403)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_554798a652cb77cd"></a>
## `WebPPictureCrop`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `picture` | `@WebPPicture` | WebP image picture descriptor used by the encoder. † |
| `left` | `int` | Left coordinate in source-image pixels of the requested rectangle. † |
| `top` | `int` | Top coordinate in source-image pixels of the requested rectangle. † |
| `width` | `int` | Width of the WebP image. † |
| `height` | `int` | Height of the WebP image. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureCrop ( WebPPicture * picture , int left , int top , int width , int height )
```

self-crops a picture to the rectangle defined by top/left/width/height. Returns false in case of memory allocation error, or if the rectangle is outside of the source picture. The rectangle for the view is defined by the top-left corner pixel coordinates (left, top) as well as its width and height. This rectangle must be fully be comprised inside the 'src' source picture. If the source picture uses the YUV420 colorspace, the top and left coordinates will be snapped to even values.

------------------------------------------------------------------------------
Picture cropping

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPPictureCrop`](../image.lm2#L70441):**

```lm2
image\libwebp\WebPPictureCrop(input_picture input_left input_top input_width input_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [picture_rescale_enc.c:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=en#line-132) · [picture_rescale_enc.c:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=en#line-290)

Source: [picture_rescale_enc.c:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/enc/picture_rescale_enc.c#L129) · [encode.h:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L429) · [encode.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L437)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_2e616f07a958eee0"></a>
## `WebPPictureDistortion`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `@const_WebPPicture` | WebP image picture descriptor used by the encoder. † |
| `ref` | `@const_WebPPicture` | WebP image picture descriptor used by the encoder. † |
| `metric_type` | `int` | 0 = PSNR, 1 = SSIM, 2 = LSIM |
| `result` | `float_array_5_parameter` | Five output distortion values in decibels, ordered B, G, R, alpha and all channels. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureDistortion ( const WebPPicture * src , const WebPPicture * ref , int metric_type , float result [ 5 ] )
```

Compute PSNR, SSIM or LSIM distortion metric between two pictures. Results are in dB, stored in result[] in the B/G/R/A/All order. The distortion is always performed using ARGB samples. Hence if the input is YUV(A), the picture will be internally converted to ARGB (just for the measurement). Warning: this function is rather CPU-intensive.

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPPictureDistortion`](../image.lm2#L70984):**

```lm2
image\libwebp\WebPPictureDistortion(input_src input_ref input_metric_type input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [picture_psnr_enc.c:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_psnr_enc.c&lang=en#line-180) · [picture_psnr_enc.c:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_psnr_enc.c&lang=en#line-248)

Source: [encode.h:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L419) · [encode.h:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L424) · [encode.h:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L426)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_d68dbbff80857238"></a>
## `WebPPictureFree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `picture` | `@WebPPicture` | WebP image picture descriptor used by the encoder. † |

```c
WEBP_EXTERN void WebPPictureFree ( WebPPicture * picture )
```

Release the memory allocated by WebPPictureAlloc() or WebPPictureImport*(). Note that this function does _not_ free the memory used by the 'picture' object itself. Besides memory (which is reclaimed) all other fields of 'picture' are preserved.

**Native result:** `void`.

**Call shape [`WebPPictureFree`](../image.lm2#L71411):**

```lm2
image\libwebp\WebPPictureFree(input_picture)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [picture_enc.c:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-180)

Source: [encode.h:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L392) · [encode.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L397)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_82525eb4e2140649"></a>
## `WebPPictureHasTransparency`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `picture` | `@const_WebPPicture` | WebP image picture descriptor used by the encoder. † |

**LMX result type:** `int`.

```c
WEBP_EXTERN int WebPPictureHasTransparency ( const WebPPicture * picture )
```

Scan the picture 'picture' for the presence of non fully opaque alpha values. Returns true in such case. Otherwise returns false (indicating that the alpha plane can be ignored altogether e.g.).

Checking for the presence of non-opaque alpha.

**Native result:** `int`.

**Call shape [`WebPPictureHasTransparency`](../image.lm2#L71481):**

```lm2
image\libwebp\WebPPictureHasTransparency(input_picture)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [picture_csp_enc.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-72)

Source: [picture_csp_enc.c:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/enc/picture_csp_enc.c#L71) · [encode.h:528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L528) · [encode.h:531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L531)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_9b6600820a66fa70"></a>
## `WebPPictureImportBGR`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `picture` | `@WebPPicture` | WebP image picture descriptor used by the encoder. † |
| `bgr` | `const_uint8_t_ptr` | Input pixels packed in BGR channel order. † |
| `bgr_stride` | `int` | Byte distance between rows of the input BGR pixels. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureImportBGR ( WebPPicture * picture , const uint8_t * bgr , int bgr_stride )
```

Variants of the above, but taking BGR(A|X) input.

Public API

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPPictureImportBGR`](../image.lm2#L70319):**

```lm2
image\libwebp\WebPPictureImportBGR(input_picture input_bgr input_bgr_stride)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [picture_csp_enc.c:804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-804)

Source: [picture_csp_enc.c:800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/enc/picture_csp_enc.c#L800) · [encode.h:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L482) · [encode.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L483)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_3fabaaadcf2b9009"></a>
## `WebPPictureImportBGRA`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `picture` | `@WebPPicture` | WebP image picture descriptor used by the encoder. † |
| `bgra` | `const_uint8_t_ptr` | Input pixels packed in BGRA channel order. † |
| `bgra_stride` | `int` | Byte distance between rows of the input BGRA pixels. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureImportBGRA ( WebPPicture * picture , const uint8_t * bgra , int bgra_stride )
```

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPPictureImportBGRA`](../image.lm2#L70332):**

```lm2
image\libwebp\WebPPictureImportBGRA(input_picture input_bgra input_bgra_stride)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [picture_csp_enc.c:811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-811)

Source: [encode.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L485)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_0b4ffb27024b6476"></a>
## `WebPPictureImportBGRX`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `picture` | `@WebPPicture` | WebP image picture descriptor used by the encoder. † |
| `bgrx` | `const_uint8_t_ptr` | Input pixels packed in BGRX channel order, with the X component ignored. † |
| `bgrx_stride` | `int` | Byte distance between rows of the input BGRX pixels. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureImportBGRX ( WebPPicture * picture , const uint8_t * bgrx , int bgrx_stride )
```

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPPictureImportBGRX`](../image.lm2#L70345):**

```lm2
image\libwebp\WebPPictureImportBGRX(input_picture input_bgrx input_bgrx_stride)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [picture_csp_enc.c:819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-819)

Source: [encode.h:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L487)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_ef4ae24ae06a305d"></a>
## `WebPPictureImportRGB`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `picture` | `@WebPPicture` | WebP image picture descriptor used by the encoder. † |
| `rgb` | `const_uint8_t_ptr` | Input pixels packed in RGB channel order. † |
| `rgb_stride` | `int` | Byte distance between rows of the input RGB pixels. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureImportRGB ( WebPPicture * picture , const uint8_t * rgb , int rgb_stride )
```

Colorspace conversion function to import RGB samples. Previous buffer will be free'd, if any. *rgb buffer should have a size of at least height * rgb_stride. Returns false in case of memory error.

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPPictureImportRGB`](../image.lm2#L70360):**

```lm2
image\libwebp\WebPPictureImportRGB(input_picture input_rgb input_rgb_stride)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [picture_csp_enc.c:828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-828)

Source: [encode.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L467) · [encode.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L471)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_46fff7a4c70ddf21"></a>
## `WebPPictureImportRGBA`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `picture` | `@WebPPicture` | WebP image picture descriptor used by the encoder. † |
| `rgba` | `const_uint8_t_ptr` | Input pixels packed in RGBA channel order. † |
| `rgba_stride` | `int` | Byte distance between rows of the input RGBA pixels. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureImportRGBA ( WebPPicture * picture , const uint8_t * rgba , int rgba_stride )
```

Same, but for RGBA buffer.

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPPictureImportRGBA`](../image.lm2#L70374):**

```lm2
image\libwebp\WebPPictureImportRGBA(input_picture input_rgba input_rgba_stride)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [picture_csp_enc.c:835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-835)

Source: [encode.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L473) · [encode.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L474)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_a920d631d26adc6b"></a>
## `WebPPictureImportRGBX`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `picture` | `@WebPPicture` | WebP image picture descriptor used by the encoder. † |
| `rgbx` | `const_uint8_t_ptr` | Input pixels packed in RGBX channel order, with the X component ignored. † |
| `rgbx_stride` | `int` | Byte distance between rows of the input RGBX pixels. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureImportRGBX ( WebPPicture * picture , const uint8_t * rgbx , int rgbx_stride )
```

Same, but for RGBA buffer. Imports the RGB direct from the 32-bit format input buffer ignoring the alpha channel. Avoids needing to copy the data to a temporary 24-bit RGB buffer to import the RGB only.

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPPictureImportRGBX`](../image.lm2#L70389):**

```lm2
image\libwebp\WebPPictureImportRGBX(input_picture input_rgbx input_rgbx_stride)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [picture_csp_enc.c:842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-842)

Source: [encode.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L476) · [encode.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L479)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_363ed8a9161e8e96"></a>
## `WebPPictureInit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `picture` | `@WebPPicture` | WebP image picture descriptor used by the encoder. † |

**LMX result type:** `WEBP_NODISCARD_WEBP_INLINE_int`.

```c
WEBP_NODISCARD static WEBP_INLINE int WebPPictureInit ( WebPPicture * picture )
```

Should always be called, to initialize the structure. Returns false in case of version mismatch. WebPPictureInit() must have succeeded before using the 'picture' object. Note that, by default, use_argb is false and colorspace is WEBP_YUV420.

**Native result:** `WEBP_NODISCARD WEBP_INLINE int`.

**Call shape [`WebPPictureInit`](../image.lm2#L71360):**

```lm2
image\libwebp\WebPPictureInit(input_picture)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [encode.h:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-379)

Source: [encode.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L375) · [encode.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L379)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_e5338d740ac471af"></a>
## `WebPPictureInitInternal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@WebPPicture` | WebP image picture descriptor used by the encoder. † |
| `arg2` | `int` | Caller ABI version checked against the linked WebP library. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureInitInternal ( WebPPicture * , int )
```

Internal, version-checked, entry point

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPPictureInitInternal`](../image.lm2#L70402):**

```lm2
image\libwebp\WebPPictureInitInternal(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [picture_enc.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-37)

Source: [encode.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L372) · [encode.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L373) · [picture_enc.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/enc/picture_enc.c#L37)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_b0d4e07f72c1625e"></a>
## `WebPPictureIsView`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `picture` | `@const_WebPPicture` | WebP image picture descriptor used by the encoder. † |

**LMX result type:** `int`.

```c
WEBP_EXTERN int WebPPictureIsView ( const WebPPicture * picture )
```

Returns true if the 'picture' is actually a view and therefore does not own the memory for pixels.

**Native result:** `int`.

**Call shape [`WebPPictureIsView`](../image.lm2#L71487):**

```lm2
image\libwebp\WebPPictureIsView(input_picture)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [picture_rescale_enc.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=en#line-90)

Source: [encode.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L455) · [encode.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L457)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_26c23d0e50a69b94"></a>
## `WebPPictureRescale`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `picture` | `@WebPPicture` | WebP image picture descriptor used by the encoder. † |
| `width` | `int` | Width of the WebP image. † |
| `height` | `int` | Height of the WebP image. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureRescale ( WebPPicture * picture , int width , int height )
```

Rescale a picture to new dimension width x height. If either 'width' or 'height' (but not both) is 0 the corresponding dimension will be calculated preserving the aspect ratio. No gamma correction is applied. Returns false in case of error (invalid parameter or insufficient memory).

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPPictureRescale`](../image.lm2#L70419):**

```lm2
image\libwebp\WebPPictureRescale(input_picture input_width input_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [picture_rescale_enc.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=en#line-209) · [picture_rescale_enc.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=en#line-300)

Source: [encode.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L459) · [encode.h:464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L464)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_fadabf15267dc761"></a>
## `WebPPictureSharpARGBToYUVA`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `picture` | `@WebPPicture` | WebP image picture descriptor used by the encoder. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureSharpARGBToYUVA ( WebPPicture * picture )
```

Performs 'sharp' RGBA->YUVA420 downsampling and colorspace conversion Downsampling is handled with extra care in case of color clipping. This method is roughly 2x slower than WebPPictureARGBToYUVA() but produces better and sharper YUV representation. Returns false in case of error.

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPPictureSharpARGBToYUVA`](../image.lm2#L71378):**

```lm2
image\libwebp\WebPPictureSharpARGBToYUVA(input_picture)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [picture_csp_enc.c:661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-661)

Source: [encode.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L506) · [encode.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L511)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_6dde8040c7426fc4"></a>
## `WebPPictureSmartARGBToYUVA`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `picture` | `@WebPPicture` | WebP image picture descriptor used by the encoder. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureSmartARGBToYUVA ( WebPPicture * picture )
```

kept for backward compatibility:

for backward compatibility

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPPictureSmartARGBToYUVA`](../image.lm2#L71384):**

```lm2
image\libwebp\WebPPictureSmartARGBToYUVA(input_picture)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [picture_csp_enc.c:665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-665)

Source: [picture_csp_enc.c:664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/enc/picture_csp_enc.c#L664) · [encode.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L512) · [encode.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L513)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_21241bef99fb79c2"></a>
## `WebPPictureView`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `@const_WebPPicture` | WebP image picture descriptor used by the encoder. † |
| `left` | `int` | Left coordinate in source-image pixels of the requested rectangle. † |
| `top` | `int` | Top coordinate in source-image pixels of the requested rectangle. † |
| `width` | `int` | Width of the WebP image. † |
| `height` | `int` | Height of the WebP image. † |
| `dst` | `@WebPPicture` | WebP image picture descriptor used by the encoder. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureView ( const WebPPicture * src , int left , int top , int width , int height , WebPPicture * dst )
```

Extracts a view from 'src' picture into 'dst'. The rectangle for the view is defined by the top-left corner pixel coordinates (left, top) as well as its width and height. This rectangle must be fully be comprised inside the 'src' source picture. If the source picture uses the YUV420 colorspace, the top and left coordinates will be snapped to even values. Picture 'src' must out-live 'dst' picture. Self-extraction of view is allowed ('src' equal to 'dst') as a mean of fast-cropping (but note that doing so, the original dimension will be lost). Picture 'dst' need not be initialized with WebPPictureInit() if it is different from 'src', since its content will be overwritten. Returns false in case of invalid parameters.

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPPictureView`](../image.lm2#L70949):**

```lm2
image\libwebp\WebPPictureView(input_src input_left input_top input_width input_height input_dst)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [picture_rescale_enc.c:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=en#line-98)

Source: [encode.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L440) · [encode.h:451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L451)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_d49fe368a3e3a503"></a>
## `WebPPictureYUVAToARGB`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `picture` | `@WebPPicture` | WebP image picture descriptor used by the encoder. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureYUVAToARGB ( WebPPicture * picture )
```

Converts picture->yuv to picture->argb and sets picture->use_argb to true. The input format must be YUV_420 or YUV_420A. The conversion from YUV420 to ARGB incurs a small loss too. Note that the use of this colorspace is discouraged if one has access to the raw ARGB samples, since using YUV420 is comparatively lossy. Returns false in case of error.

------------------------------------------------------------------------------
call for YUVA -> ARGB conversion

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPPictureYUVAToARGB`](../image.lm2#L71393):**

```lm2
image\libwebp\WebPPictureYUVAToARGB(input_picture)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [picture_csp_enc.c:672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-672)

Source: [picture_csp_enc.c:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/enc/picture_csp_enc.c#L669) · [encode.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L515) · [encode.h:521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L521)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_efc409fc96fe2be2"></a>
## `WebPPlaneDistortion`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const_uint8_t_ptr` | Source image-plane samples to compare with the reference. † |
| `src_stride` | `size_t` | Byte distance between rows of the corresponding source or reference plane. † |
| `ref` | `const_uint8_t_ptr` | Reference image-plane samples used by the distortion calculation. † |
| `ref_stride` | `size_t` | Byte distance between rows of the corresponding source or reference plane. † |
| `width` | `int` | Width of the WebP image. † |
| `height` | `int` | Height of the WebP image. † |
| `x_step` | `size_t` | Byte distance between horizontally adjacent samples in the compared planes. † |
| `type` | `int` | 0 = PSNR, 1 = SSIM, 2 = LSIM |
| `distortion` | `@float` | Receives the raw accumulated distortion before conversion to the reporting metric. † |
| `result` | `@float` | Receives the refined logarithmic distortion metric. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPlaneDistortion ( const uint8_t * src , size_t src_stride , const uint8_t * ref , size_t ref_stride , int width , int height , size_t x_step , int type , float * distortion , float * result )
```

Compute the single distortion for packed planes of samples. 'src' will be compared to 'ref', and the raw distortion stored into '*distortion'. The refined metric (log(MSE), log(1 - ssim),...' will be stored in '*result'. 'x_step' is the horizontal stride (in bytes) between samples. 'src/ref_stride' is the byte distance between rows. Returns false in case of error (bad parameter, memory allocation error, ...).

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPPlaneDistortion`](../image.lm2#L69486):**

```lm2
image\libwebp\WebPPlaneDistortion(input_src input_src_stride input_ref input_ref_stride input_width input_height input_x_step input_type input_distortion input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [picture_psnr_enc.c:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_psnr_enc.c&lang=en#line-133) · [picture_psnr_enc.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_psnr_enc.c&lang=en#line-230)

Source: [encode.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L406) · [encode.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L413) · [encode.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L416)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_c415a924a107d3a6"></a>
## `WebPValidateConfig`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `@const_WebPConfig` | WebP encoding options and quality settings. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPValidateConfig ( const WebPConfig * config )
```

Returns true if 'config' is non-NULL and all configuration parameters are within their valid ranges.

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPValidateConfig`](../image.lm2#L71446):**

```lm2
image\libwebp\WebPValidateConfig(input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [config_enc.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fconfig_enc.c&lang=en#line-100)

Source: [encode.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L201) · [encode.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L203)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_08225e06c96dde3f"></a>
## `WebPValidateDecoderConfig`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `@const_WebPDecoderConfig` | WebP decoder configuration and output description. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPValidateDecoderConfig ( const WebPDecoderConfig * config )
```

Returns true if 'config' is non-NULL and all configuration parameters are within their valid ranges.

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPValidateDecoderConfig`](../image.lm2#L71469):**

```lm2
image\libwebp\WebPValidateDecoderConfig(input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [webp_dec.c:759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-759)

Source: [decode.h:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L486) · [decode.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L488)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)
