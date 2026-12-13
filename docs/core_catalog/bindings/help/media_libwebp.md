# media:libwebp — method reference

Pinned source version: `1.6.0`. License: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

<a id="example"></a>
## LMX example · `WebPGetDecoderVersion`

WebP encodes its decoder version in three bytes. For example, 1.6.0 is `0x010600`.

```lm2
WebpMajorVersion:
    return: int
    run:
        int: version := image\libwebp\WebPGetDecoderVersion()
        return: version >> 16
```

Shifting right by two bytes leaves 1, identifying the major decoder series.

[`WebPGetDecoderVersion`](#method-capi_b4fa37c89c11a23d)

## Practical examples

- [Preserve RGBA losslessly in WebP](#scenario-more_systems_webp_lossless)

## Function examples

[`SharpYuvGetConversionMatrix`](#worked-capi_5306b2a0a522c21d) · [`WebPAnimDecoderGetInfo`](#worked-capi_02dde58c9e069586) · [`WebPAnimDecoderHasMoreFrames`](#worked-capi_dfcac8f66bb386c1) · [`WebPAnimEncoderGetError`](#worked-capi_32e7b163ed690ccb)

[`WebPBlendAlpha`](#worked-capi_9f8553d3d6c17151) · [`WebPDataInit`](#worked-capi_ed404817c844e0d8) · [`WebPFree`](#worked-capi_3cb9e938104f69fa) · [`WebPGetDemuxVersion`](#worked-capi_63dd141c89e87558)

[`WebPGetEncoderVersion`](#worked-capi_c90284965b3412c7) · [`WebPMuxSetCanvasSize`](#worked-capi_71108fe4dc023c97) · [`WebPValidateConfig`](#worked-capi_c415a924a107d3a6)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_17429466862cc877"></a>
## `SharpYuvComputeConversionMatrix`

Fills in 'matrix' for the given YUVColorSpace.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `yuv_color_space` | `const: @SharpYuvColorSpace` | YUV colour-space definition containing luma coefficients, sample depth and range. † |
| `matrix` | `@SharpYuvConversionMatrix` | Destination for the calculated RGB-to-YUV conversion coefficients. † |

```c
SHARPYUV_EXTERN void SharpYuvComputeConversionMatrix ( const SharpYuvColorSpace * yuv_color_space , SharpYuvConversionMatrix * matrix )
```

**Native result:** `void`.

**Call shape [`SharpYuvComputeConversionMatrix`](../image.lm2#L69196):**

```lm2
image\libwebp\SharpYuvComputeConversionMatrix(input_yuv_color_space input_matrix)
```

**C implementation:** [sharpyuv_csp.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv_csp.c&lang=en#line-22)

Source: [sharpyuv_csp.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv_csp.h&lang=en#line-37) · [LMX adapter: image.lm2:69188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69188) · [sharpyuv_csp.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv_csp.h&lang=en#line-38) · [LMX adapter: image.lm2:69188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69188)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_aa936809a761bd06"></a>
## `SharpYuvConvert`

Converts RGB to YUV420 using a downsampling algorithm that minimizes artefacts caused by chroma subsampling.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r_ptr` | `const: @` | pointers to the source r, g and b channels. Should point to uint8_t buffers if rgb_bit_depth is 8, or uint16_t buffers otherwise. (argument 1 of the source group `r_ptr, g_ptr, b_ptr`). |
| `g_ptr` | `const: @` | pointers to the source r, g and b channels. Should point to uint8_t buffers if rgb_bit_depth is 8, or uint16_t buffers otherwise. (argument 2 of the source group `r_ptr, g_ptr, b_ptr`). |
| `b_ptr` | `const: @` | pointers to the source r, g and b channels. Should point to uint8_t buffers if rgb_bit_depth is 8, or uint16_t buffers otherwise. (argument 3 of the source group `r_ptr, g_ptr, b_ptr`). |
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
| `yuv_matrix` | `const: @SharpYuvConversionMatrix` | RGB to YUV conversion matrix. The matrix values typically |

**LMX result type:** `int`.

```c
SHARPYUV_EXTERN int SharpYuvConvert ( const void * r_ptr , const void * g_ptr , const void * b_ptr , int rgb_step , int rgb_stride , int rgb_bit_depth , void * y_ptr , int y_stride , void * u_ptr , int u_stride , void * v_ptr , int v_stride , int yuv_bit_depth , int width , int height , const SharpYuvConversionMatrix * yuv_matrix )
```

**Native result:** `int`.

**Call shape [`SharpYuvConvert`](../image.lm2#L68557):**

```lm2
image\libwebp\SharpYuvConvert(input_r_ptr input_g_ptr input_b_ptr input_rgb_step input_rgb_stride input_rgb_bit_depth input_y_ptr input_y_stride input_u_ptr input_u_stride input_v_ptr input_v_stride input_yuv_bit_depth input_width input_height input_yuv_matrix)
```

<details>
<summary>Details from the library documentation</summary>

Converts RGB to YUV420 using a downsampling algorithm that minimizes artefacts caused by chroma subsampling. This is slower than standard downsampling (averaging of 4 UV values). Assumes that the image will be upsampled using a bilinear filter. If nearest neighbor is used instead, the upsampled image might look worse than with standard downsampling. r_ptr, g_ptr, b_ptr: pointers to the source r, g and b channels. Should point to uint8_t buffers if rgb_bit_depth is 8, or uint16_t buffers otherwise. r, g and b channels. If rgb_bit_depth is > 8, it should be a multiple of 2. r, g, and b channels. If rgb_bit_depth is > 8, it should be a multiple of 2.

Note: 16 bit input is truncated to 14 bits before conversion to yuv. y_ptr, u_ptr, v_ptr: pointers to the destination y, u and v channels. Should point to uint8_t buffers if yuv_bit_depth is 8, or uint16_t buffers otherwise. y_stride, u_stride, v_stride: distance in bytes between two vertically adjacent pixels on the y, u and v channels. If yuv_bit_depth > 8, they should be multiples of 2. width, height: width and height of the image in pixels depend on the input's rgb_bit_depth. This function calls SharpYuvConvertWithOptions with a default transfer function of kSharpYuvTransferFunctionSrgb.

</details>

**C implementation:** [sharpyuv.c:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.c&lang=en#line-482)

Source: [sharpyuv.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=en#line-113) · [LMX adapter: image.lm2:68514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68514) · [sharpyuv.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=en#line-141) · [LMX adapter: image.lm2:68514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68514) · [sharpyuv.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=en#line-119) · [LMX adapter: image.lm2:68514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68514) · [sharpyuv.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=en#line-136) · [LMX adapter: image.lm2:68514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68514) · [sharpyuv.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=en#line-130) · [LMX adapter: image.lm2:68514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68514) · [sharpyuv.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=en#line-133) · [LMX adapter: image.lm2:68514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68514)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_a3f16b6895972261"></a>
## `SharpYuvConvertWithOptions`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r_ptr` | `const: @` | Input red-channel samples, stored as 8-bit or 16-bit elements according to rgb_bit_depth. † |
| `g_ptr` | `const: @` | Input green-channel samples, stored as 8-bit or 16-bit elements according to rgb_bit_depth. † |
| `b_ptr` | `const: @` | Input blue-channel samples, stored as 8-bit or 16-bit elements according to rgb_bit_depth. † |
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
| `options` | `const: @SharpYuvOptions` | Conversion settings selecting the RGB-to-YUV matrix and transfer function. † |

**LMX result type:** `int`.

```c
SHARPYUV_EXTERN int SharpYuvConvertWithOptions ( const void * r_ptr , const void * g_ptr , const void * b_ptr , int rgb_step , int rgb_stride , int rgb_bit_depth , void * y_ptr , int y_stride , void * u_ptr , int u_stride , void * v_ptr , int v_stride , int yuv_bit_depth , int width , int height , const SharpYuvOptions * options )
```

**Native result:** `int`.

**Call shape [`SharpYuvConvertWithOptions`](../image.lm2#L68593):**

```lm2
image\libwebp\SharpYuvConvertWithOptions(input_r_ptr input_g_ptr input_b_ptr input_rgb_step input_rgb_stride input_rgb_bit_depth input_y_ptr input_y_stride input_u_ptr input_u_stride input_v_ptr input_v_stride input_yuv_bit_depth input_width input_height input_options)
```

**C implementation:** [sharpyuv.c:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.c&lang=en#line-510)

Source: [sharpyuv.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=en#line-168) · [LMX adapter: image.lm2:68562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68562)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_5306b2a0a522c21d"></a>
## `SharpYuvGetConversionMatrix`

Returns a pointer to a matrix for one of the predefined colorspaces.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `matrix_type` | `SharpYuvMatrixType` | Identifier of the predefined YUV colour-space matrix to select. † |

**LMX result type:** `const: @SharpYuvConversionMatrix`.

```c
SHARPYUV_EXTERN const SharpYuvConversionMatrix * SharpYuvGetConversionMatrix ( SharpYuvMatrixType matrix_type )
```

**Native result:** `const SharpYuvConversionMatrix *`.

**Call shape [`SharpYuvGetConversionMatrix`](../image.lm2#L67506):**

```lm2
image\libwebp\SharpYuvGetConversionMatrix(input_matrix_type)
```

<a id="worked-capi_5306b2a0a522c21d"></a>
**LMX example · `SharpYuvGetConversionMatrix`**

Save the address returned by `SharpYuvGetConversionMatrix` and check it before accessing the data.

```lm2
const: @image\libwebp\SharpYuvConversionMatrix: address := image\libwebp\SharpYuvGetConversionMatrix(matrix_type)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [sharpyuv_csp.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv_csp.c&lang=en#line-99)

Source: [sharpyuv_csp.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv_csp.h&lang=en#line-57) · [LMX adapter: image.lm2:67500](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67500) · [sharpyuv_csp.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv_csp.h&lang=en#line-58) · [LMX adapter: image.lm2:67500](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67500)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_923c374bd2f7b612"></a>
## `SharpYuvGetVersion`

Returns the library's version number, packed in hexadecimal. See SHARPYUV_VERSION.

### Arguments

No arguments.

**LMX result type:** `int`.

```c
SHARPYUV_EXTERN int SharpYuvGetVersion ( void )
```

**Native result:** `int`.

**Call shape [`SharpYuvGetVersion`](../image.lm2#L69770):**

```lm2
image\libwebp\SharpYuvGetVersion()
```

**C implementation:** [sharpyuv.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.c&lang=en#line-29)

Source: [sharpyuv.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=en#line-64) · [LMX adapter: image.lm2:69764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69764) · [sharpyuv.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=en#line-66) · [LMX adapter: image.lm2:69764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69764)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_59aa25eea6cdbcaa"></a>
## `SharpYuvOptionsInit`

Should always be called, to initialize a fresh SharpYuvOptions structure before modification. SharpYuvOptionsInit() must have succeeded before using the 'options' object.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `yuv_matrix` | `const: @SharpYuvConversionMatrix` | RGB-to-YUV coefficient matrix retained in the conversion options. † |
| `options` | `@SharpYuvOptions` | Destination options object initialized with the matrix and default transfer function. † |

**LMX result type:** `int`.

```c
static SHARPYUV_INLINE int SharpYuvOptionsInit ( const SharpYuvConversionMatrix * yuv_matrix , SharpYuvOptions * options )
```

**Native result:** `SHARPYUV_INLINE int`.

**Call shape [`SharpYuvOptionsInit`](../image.lm2#L69212):**

```lm2
image\libwebp\SharpYuvOptionsInit(input_yuv_matrix input_options)
```

**Implementation in header:** [sharpyuv.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=en#line-163) · [LMX adapter: image.lm2:69201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69201)

Source: [sharpyuv.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=en#line-160) · [LMX adapter: image.lm2:69201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69201) · [sharpyuv.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=en#line-163) · [LMX adapter: image.lm2:69201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69201)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_ec3ae1364141ef06"></a>
## `SharpYuvOptionsInitInternal`

Internal, version-checked, entry point

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @SharpYuvConversionMatrix` | RGB-to-YUV coefficient matrix retained in the conversion options. † |
| `arg2` | `@SharpYuvOptions` | Destination options object initialized with the matrix and default transfer function. † |
| `arg3` | `int` | Caller ABI version used to check compatibility with the linked SharpYuv library. † |

**LMX result type:** `int`.

```c
SHARPYUV_EXTERN int SharpYuvOptionsInitInternal ( const SharpYuvConversionMatrix * , SharpYuvOptions * , int )
```

**Native result:** `int`.

**Call shape [`SharpYuvOptionsInitInternal`](../image.lm2#L69228):**

```lm2
image\libwebp\SharpYuvOptionsInitInternal(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [sharpyuv.c:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.c&lang=en#line-495)

Source: [sharpyuv.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=en#line-156) · [LMX adapter: image.lm2:69217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69217) · [sharpyuv.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=en#line-157) · [LMX adapter: image.lm2:69217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69217) · [sharpyuv.c:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.c&lang=en#line-495)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_66075bf45dd6b172"></a>
## `WebPAnimDecoderDelete`

Deletes the WebPAnimDecoder object. Parameters: dec - (in/out) decoder instance to be deleted

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@WebPAnimDecoder` | (in/out) decoder instance to be deleted |

```c
WEBP_EXTERN void WebPAnimDecoderDelete ( WebPAnimDecoder * dec )
```

**Native result:** `void`.

**Call shape [`WebPAnimDecoderDelete`](../image.lm2#L69826):**

```lm2
image\libwebp\WebPAnimDecoderDelete(input_dec)
```

**C implementation:** [anim_decode.c:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=en#line-473)

Source: [demux.h:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-360) · [LMX adapter: image.lm2:69821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69821) · [demux.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-363) · [LMX adapter: image.lm2:69821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69821) · [demux.h:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-362) · [LMX adapter: image.lm2:69821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69821)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_18d57f56c95fea96"></a>
## `WebPAnimDecoderGetDemuxer`

Grab the internal demuxer object. Getting the demuxer object can be useful if one wants to use operations only available through demuxer; e.g. to get XMP/EXIF/ICC metadata. The returned demuxer object is owned by 'dec' and is valid only until the next call to WebPAnimDecoderDelete().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @WebPAnimDecoder` | (in) decoder instance from which the demuxer object is to be fetched. |

**LMX result type:** `@WEBP_NODISCARD_const_WebPDemuxer`.

```c
WEBP_NODISCARD WEBP_EXTERN const WebPDemuxer * WebPAnimDecoderGetDemuxer ( const WebPAnimDecoder * dec )
```

**Native result:** `WEBP_NODISCARD const WebPDemuxer *`.

**Call shape [`WebPAnimDecoderGetDemuxer`](../image.lm2#L70153):**

```lm2
image\libwebp\WebPAnimDecoderGetDemuxer(input_dec)
```

<details>
<summary>Details from the library documentation</summary>

Parameters:
dec - (in) decoder instance from which the demuxer object is to be fetched.

</details>

**C implementation:** [anim_decode.c:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=en#line-468)

Source: [demux.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-349) · [LMX adapter: image.lm2:70145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70145) · [demux.h:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-357) · [LMX adapter: image.lm2:70145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70145) · [demux.h:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-356) · [LMX adapter: image.lm2:70145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70145)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_02dde58c9e069586"></a>
## `WebPAnimDecoderGetInfo`

Get global information about the animation. Parameters: dec - (in) decoder instance to get information from. info - (out) global information fetched from the animation.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @WebPAnimDecoder` | (in) decoder instance to get information from. |
| `info` | `@WebPAnimInfo` | (out) global information fetched from the animation. |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPAnimDecoderGetInfo ( const WebPAnimDecoder * dec , WebPAnimInfo * info )
```

**Result:** True on success.

**Call shape [`WebPAnimDecoderGetInfo`](../image.lm2#L69243):**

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

**C implementation:** [anim_decode.c:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=en#line-153)

Source: [demux.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-307) · [LMX adapter: image.lm2:69233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69233) · [demux.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-313) · [LMX adapter: image.lm2:69233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69233) · [demux.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-309) · [LMX adapter: image.lm2:69233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69233) · [demux.h:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-310) · [LMX adapter: image.lm2:69233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69233)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_13a135dceeaaa027"></a>
## `WebPAnimDecoderGetNext`

Fetch the next frame from 'dec' based on options supplied to WebPAnimDecoderNew(). This will be a fully reconstructed canvas of size 'canvas_width * 4 * canvas_height', and not just the frame sub-rectangle. The returned buffer 'buf' is valid only until the next call to WebPAnimDecoderGetNext(), WebPAnimDecoderReset() or WebPAnimDecoderDelete(). Parameters: dec - (in/out) decoder instance from which the next frame is to be fetched. buf - (out) decoded frame. timestamp - (out) timestamp of the frame in milliseconds.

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

**Result:** False if any of the arguments are NULL, or if there is a parsing or
decoding error, or if there are no more frames. Otherwise, returns true.

**Call shape [`WebPAnimDecoderGetNext`](../image.lm2#L68661):**

```lm2
image\libwebp\WebPAnimDecoderGetNext(input_dec input_buf input_timestamp)
```

**C implementation:** [anim_decode.c:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=en#line-331)

Source: [demux.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-316) · [LMX adapter: image.lm2:68646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68646) · [demux.h:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-328) · [LMX adapter: image.lm2:68646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68646) · [demux.h:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-323) · [LMX adapter: image.lm2:68646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68646) · [demux.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-322) · [LMX adapter: image.lm2:68646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68646) · [demux.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-324) · [LMX adapter: image.lm2:68646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68646)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_dfcac8f66bb386c1"></a>
## `WebPAnimDecoderHasMoreFrames`

Check if there are more frames left to decode. Parameters: dec - (in) decoder instance to be checked.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @WebPAnimDecoder` | (in) decoder instance to be checked. |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPAnimDecoderHasMoreFrames ( const WebPAnimDecoder * dec )
```

**Result:** True if 'dec' is not NULL and some frames are yet to be decoded.
Otherwise, returns false.

**Call shape [`WebPAnimDecoderHasMoreFrames`](../image.lm2#L70141):**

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

**C implementation:** [anim_decode.c:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=en#line-453)

Source: [demux.h:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-332) · [LMX adapter: image.lm2:70134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70134) · [demux.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-338) · [LMX adapter: image.lm2:70134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70134) · [demux.h:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-334) · [LMX adapter: image.lm2:70134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70134)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_95db820e57ddacec"></a>
## `WebPAnimDecoderNew`

Creates and initializes a WebPAnimDecoder object. Parameters: webp_data - (in) WebP bitstream. This should remain unchanged during the lifetime of the output WebPAnimDecoder object. dec_options - (in) decoding options. Can be passed NULL to choose reasonable defaults (in particular, color mode MODE_RGBA will be picked).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `webp_data` | `const: @WebPData` | (in) WebP bitstream. This should remain unchanged during the lifetime of the output WebPAnimDecoder object. |
| `dec_options` | `const: @WebPAnimDecoderOptions` | (in) decoding options. Can be passed NULL to choose reasonable defaults (in particular, color mode MODE_RGBA will be picked). |

**LMX result type:** `@WEBP_NODISCARD_WEBP_INLINE_WebPAnimDecoder`.

```c
WEBP_NODISCARD static WEBP_INLINE WebPAnimDecoder * WebPAnimDecoderNew ( const WebPData * webp_data , const WebPAnimDecoderOptions * dec_options )
```

**Result:** A pointer to the newly created WebPAnimDecoder object, or NULL in case of
parsing error, invalid option or memory error.

**Call shape [`WebPAnimDecoderNew`](../image.lm2#L69376):**

```lm2
image\libwebp\WebPAnimDecoderNew(input_webp_data input_dec_options)
```

**Implementation in header:** [demux.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-291) · [LMX adapter: image.lm2:69362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69362)

Source: [demux.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-281) · [LMX adapter: image.lm2:69362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69362) · [demux.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-291) · [LMX adapter: image.lm2:69362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69362) · [demux.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-285) · [LMX adapter: image.lm2:69362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69362) · [demux.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-283) · [LMX adapter: image.lm2:69362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69362)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_e22a86c2433a1f0e"></a>
## `WebPAnimDecoderNewInternal`

Internal, version-checked, entry point.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @WebPData` | WebP byte-buffer descriptor containing data and its length. † |
| `arg2` | `const: @WebPAnimDecoderOptions` | Animation decoder settings, including output colour mode and threading choice. † |
| `arg3` | `int` | Caller ABI version checked against the linked WebP library. † |

**LMX result type:** `@WEBP_NODISCARD_WebPAnimDecoder`.

```c
WEBP_NODISCARD WEBP_EXTERN WebPAnimDecoder * WebPAnimDecoderNewInternal ( const WebPData * , const WebPAnimDecoderOptions * , int )
```

**Native result:** `WEBP_NODISCARD WebPAnimDecoder *`.

**Call shape [`WebPAnimDecoderNewInternal`](../image.lm2#L69392):**

```lm2
image\libwebp\WebPAnimDecoderNewInternal(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [anim_decode.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=en#line-99)

Source: [demux.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-277) · [LMX adapter: image.lm2:69381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69381) · [demux.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-278) · [LMX adapter: image.lm2:69381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69381) · [anim_decode.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=en#line-99)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_942e9c1c9740dc84"></a>
## `WebPAnimDecoderOptionsInit`

Should always be called, to initialize a fresh WebPAnimDecoderOptions structure before modification. Returns false in case of version mismatch. WebPAnimDecoderOptionsInit() must have succeeded before using the 'dec_options' object.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec_options` | `@WebPAnimDecoderOptions` | Animation decoder settings, including output colour mode and threading choice. † |

**LMX result type:** `WEBP_NODISCARD_WEBP_INLINE_int`.

```c
WEBP_NODISCARD static WEBP_INLINE int WebPAnimDecoderOptionsInit ( WebPAnimDecoderOptions * dec_options )
```

**Native result:** `WEBP_NODISCARD WEBP_INLINE int`.

**Call shape [`WebPAnimDecoderOptionsInit`](../image.lm2#L69848):**

```lm2
image\libwebp\WebPAnimDecoderOptionsInit(input_dec_options)
```

**Implementation in header:** [demux.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-271) · [LMX adapter: image.lm2:69839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69839)

Source: [demux.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-267) · [LMX adapter: image.lm2:69839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69839) · [demux.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-271) · [LMX adapter: image.lm2:69839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69839)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_30b8d87f1888b07c"></a>
## `WebPAnimDecoderOptionsInitInternal`

Internal, version-checked, entry point.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@WebPAnimDecoderOptions` | Animation decoder settings, including output colour mode and threading choice. † |
| `arg2` | `int` | Caller ABI version checked against the linked WebP library. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPAnimDecoderOptionsInitInternal ( WebPAnimDecoderOptions * , int )
```

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPAnimDecoderOptionsInitInternal`](../image.lm2#L68641):**

```lm2
image\libwebp\WebPAnimDecoderOptionsInitInternal(input_arg1 input_arg2)
```

**C implementation:** [anim_decode.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=en#line-64)

Source: [demux.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-263) · [LMX adapter: image.lm2:68632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68632) · [demux.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-264) · [LMX adapter: image.lm2:68632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68632) · [anim_decode.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=en#line-64)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_98afffb434fd0f73"></a>
## `WebPAnimDecoderReset`

Resets the WebPAnimDecoder object, so that next call to WebPAnimDecoderGetNext() will restart decoding from 1st frame. This would be helpful when all frames need to be decoded multiple times (e.g. info.loop_count times) without destroying and recreating the 'dec' object. Parameters: dec - (in/out) decoder instance to be reset

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@WebPAnimDecoder` | (in/out) decoder instance to be reset |

```c
WEBP_EXTERN void WebPAnimDecoderReset ( WebPAnimDecoder * dec )
```

**Native result:** `void`.

**Call shape [`WebPAnimDecoderReset`](../image.lm2#L69834):**

```lm2
image\libwebp\WebPAnimDecoderReset(input_dec)
```

**C implementation:** [anim_decode.c:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=en#line-458)

Source: [demux.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-341) · [LMX adapter: image.lm2:69821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69821) · [demux.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-347) · [LMX adapter: image.lm2:69821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69821) · [demux.h:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-346) · [LMX adapter: image.lm2:69821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69821)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_8ac153563341d092"></a>
## `WebPAnimEncoderAdd`

Optimize the given frame for WebP, encode it and add it to the WebPAnimEncoder object. The last call to 'WebPAnimEncoderAdd' should be with frame = NULL, which indicates that no more frames are to be added. This call is also used to determine the duration of the last frame.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enc` | `@WebPAnimEncoder` | (in/out) object to which the frame is to be added. |
| `frame` | `@struct_WebPPicture` | (in/out) frame data in ARGB or YUV(A) format. If it is in YUV(A) format, it will be converted to ARGB, which incurs a small loss. |
| `timestamp_ms` | `int` | (in) timestamp of this frame in milliseconds. Duration of a frame would be calculated as "timestamp of next frame - timestamp of this frame". Hence, timestamps should be in non-decreasing order. |
| `config` | `const: @struct_WebPConfig` | (in) encoding options; can be passed NULL to pick reasonable defaults. |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPAnimEncoderAdd ( WebPAnimEncoder * enc , struct WebPPicture * frame , int timestamp_ms , const struct WebPConfig * config )
```

**Result:** On error, returns false and frame->error_code is set appropriately.
Otherwise, returns true.

**Call shape [`WebPAnimEncoderAdd`](../image.lm2#L68755):**

```lm2
image\libwebp\WebPAnimEncoderAdd(input_enc input_frame input_timestamp_ms input_config)
```

<details>
<summary>Details from the library documentation</summary>

Optimize the given frame for WebP, encode it and add it to the WebPAnimEncoder object. The last call to 'WebPAnimEncoderAdd' should be with frame = NULL, which indicates that no more frames are to be added. This call is also used to determine the duration of the last frame.

Parameters: enc - (in/out) object to which the frame is to be added. frame - (in/out) frame data in ARGB or YUV(A) format. If it is in YUV(A) format, it will be converted to ARGB, which incurs a small loss. timestamp_ms - (in) timestamp of this frame in milliseconds. Duration of a frame would be calculated as "timestamp of next frame - timestamp of this frame".

Hence, timestamps should be in non-decreasing order. config - (in) encoding options; can be passed NULL to pick reasonable defaults.

</details>

**C implementation:** [anim_encode.c:1340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-1340)

Source: [mux.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-485) · [LMX adapter: image.lm2:68737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68737) · [mux.h:503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-503) · [LMX adapter: image.lm2:68737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68737) · [mux.h:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-498) · [LMX adapter: image.lm2:68737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68737) · [mux.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-491) · [LMX adapter: image.lm2:68737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68737) · [mux.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-492) · [LMX adapter: image.lm2:68737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68737) · [mux.h:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-494) · [LMX adapter: image.lm2:68737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68737)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_331ec3ec049d6de6"></a>
## `WebPAnimEncoderAssemble`

Assemble all frames added so far into a WebP bitstream. This call should be preceded by a call to 'WebPAnimEncoderAdd' with frame = NULL; if not, the duration of the last frame will be internally estimated. Parameters: enc - (in/out) object from which the frames are to be assembled. webp_data - (out) generated WebP bitstream.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enc` | `@WebPAnimEncoder` | (in/out) object from which the frames are to be assembled. |
| `webp_data` | `@WebPData` | (out) generated WebP bitstream. |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPAnimEncoderAssemble ( WebPAnimEncoder * enc , WebPData * webp_data )
```

**Result:** True on success.

**Call shape [`WebPAnimEncoderAssemble`](../image.lm2#L68732):**

```lm2
image\libwebp\WebPAnimEncoderAssemble(input_enc input_webp_data)
```

**C implementation:** [anim_encode.c:1532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-1532)

Source: [mux.h:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-507) · [LMX adapter: image.lm2:68720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68720) · [mux.h:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-516) · [LMX adapter: image.lm2:68720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68720) · [mux.h:512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-512) · [LMX adapter: image.lm2:68720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68720) · [mux.h:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-513) · [LMX adapter: image.lm2:68720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68720)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_77e7f4934113d429"></a>
## `WebPAnimEncoderDelete`

Deletes the WebPAnimEncoder object. Parameters: enc - (in/out) object to be deleted

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enc` | `@WebPAnimEncoder` | (in/out) object to be deleted |

```c
WEBP_EXTERN void WebPAnimEncoderDelete ( WebPAnimEncoder * enc )
```

**Native result:** `void`.

**Call shape [`WebPAnimEncoderDelete`](../image.lm2#L69872):**

```lm2
image\libwebp\WebPAnimEncoderDelete(input_enc)
```

**C implementation:** [anim_encode.c:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-321)

Source: [mux.h:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-529) · [LMX adapter: image.lm2:69867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69867) · [mux.h:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-532) · [LMX adapter: image.lm2:69867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69867) · [mux.h:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-531) · [LMX adapter: image.lm2:69867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69867)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_dc7c09c5d15e6571"></a>
## `WebPAnimEncoderDeleteChunk`

Deletes the chunk with the given 'fourcc' from the enc object. Parameters: enc - (in/out) object from which the chunk is to be deleted fourcc - (in) a character array containing the fourcc of the chunk; e.g., "ICCP", "XMP ", "EXIF", etc.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enc` | `@WebPAnimEncoder` | (in/out) object from which the chunk is to be deleted |
| `fourcc` | `const: @[]char` | (in) a character array containing the fourcc of the chunk; e.g., "ICCP", "XMP ", "EXIF", etc. |

**LMX result type:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPAnimEncoderDeleteChunk ( WebPAnimEncoder * enc , const char fourcc [ 4 ] )
```

**Result:** WEBP_MUX_INVALID_ARGUMENT - if enc or fourcc is NULL.
WEBP_MUX_NOT_FOUND - If enc does not contain a chunk with the given fourcc.
WEBP_MUX_OK - on success.

**Call shape [`WebPAnimEncoderDeleteChunk`](../image.lm2#L68693):**

```lm2
image\libwebp\WebPAnimEncoderDeleteChunk(input_enc input_fourcc)
```

**C implementation:** [anim_encode.c:1608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-1608)

Source: [mux.h:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-573) · [LMX adapter: image.lm2:68680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68680) · [mux.h:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-582) · [LMX adapter: image.lm2:68680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68680) · [mux.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-575) · [LMX adapter: image.lm2:68680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68680) · [mux.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-576) · [LMX adapter: image.lm2:68680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68680)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_47df5d34aefabc8f"></a>
## `WebPAnimEncoderGetChunk`

Gets a reference to the data of the chunk with id 'fourcc' in the enc object. The caller should NOT free the returned data. Parameters: enc - (in) object from which the chunk data is to be fetched fourcc - (in) a character array containing the fourcc of the chunk; e.g., "ICCP", "XMP ", "EXIF", etc. chunk_data - (out) returned chunk data

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enc` | `const: @WebPAnimEncoder` | (in) object from which the chunk data is to be fetched |
| `fourcc` | `const: @[]char` | (in) a character array containing the fourcc of the chunk; e.g., "ICCP", "XMP ", "EXIF", etc. |
| `chunk_data` | `@WebPData` | (out) returned chunk data |

**LMX result type:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPAnimEncoderGetChunk ( const WebPAnimEncoder * enc , const char fourcc [ 4 ] , WebPData * chunk_data )
```

**Result:** WEBP_MUX_INVALID_ARGUMENT - if enc, fourcc or chunk_data is NULL.
WEBP_MUX_NOT_FOUND - If enc does not contain a chunk with the given id.
WEBP_MUX_OK - on success.

**Call shape [`WebPAnimEncoderGetChunk`](../image.lm2#L69264):**

```lm2
image\libwebp\WebPAnimEncoderGetChunk(input_enc input_fourcc input_chunk_data)
```

**C implementation:** [anim_encode.c:1602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-1602)

Source: [mux.h:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-559) · [LMX adapter: image.lm2:69248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69248) · [mux.h:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-570) · [LMX adapter: image.lm2:69248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69248) · [mux.h:565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-565) · [LMX adapter: image.lm2:69248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69248) · [mux.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-562) · [LMX adapter: image.lm2:69248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69248) · [mux.h:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-563) · [LMX adapter: image.lm2:69248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69248)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_32e7b163ed690ccb"></a>
## `WebPAnimEncoderGetError`

Get error string corresponding to the most recent call using 'enc'. The returned string is owned by 'enc' and is valid only until the next call to WebPAnimEncoderAdd() or WebPAnimEncoderAssemble() or WebPAnimEncoderDelete(). Parameters: enc - (in/out) object from which the error string is to be fetched.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enc` | `@WebPAnimEncoder` | (in/out) object from which the error string is to be fetched. |

**LMX result type:** `const: @char`.

```c
WEBP_EXTERN const char * WebPAnimEncoderGetError ( WebPAnimEncoder * enc )
```

**Result:** NULL if 'enc' is NULL. Otherwise, returns the error string if the last call
to 'enc' had an error, or an empty string if the last call was a success.

**Call shape [`WebPAnimEncoderGetError`](../image.lm2#L69863):**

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

**C implementation:** [anim_encode.c:1590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-1590)

Source: [mux.h:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-519) · [LMX adapter: image.lm2:69853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69853) · [mux.h:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-527) · [LMX adapter: image.lm2:69853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69853) · [mux.h:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-523) · [LMX adapter: image.lm2:69853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69853)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_eddeea7843a4610a"></a>
## `WebPAnimEncoderNew`

Creates and initializes a WebPAnimEncoder object. Parameters: width/height - (in) canvas width and height of the animation. enc_options - (in) encoding options; can be passed NULL to pick reasonable defaults.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `width` | `int` | Width of the WebP image. † |
| `height` | `int` | Height of the WebP image. † |
| `enc_options` | `const: @WebPAnimEncoderOptions` | (in) encoding options; can be passed NULL to pick reasonable defaults. |

**LMX result type:** `@WebPAnimEncoder`.

```c
static WEBP_INLINE WebPAnimEncoder * WebPAnimEncoderNew ( int width , int height , const WebPAnimEncoderOptions * enc_options )
```

**Result:** A pointer to the newly created WebPAnimEncoder object.
Or NULL in case of memory error.

**Call shape [`WebPAnimEncoderNew`](../image.lm2#L68610):**

```lm2
image\libwebp\WebPAnimEncoderNew(input_width input_height input_enc_options)
```

**Implementation in header:** [mux.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-479) · [LMX adapter: image.lm2:68598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68598)

Source: [mux.h:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-471) · [LMX adapter: image.lm2:68598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68598) · [mux.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-479) · [LMX adapter: image.lm2:68598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68598) · [mux.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-474) · [LMX adapter: image.lm2:68598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68598)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_d730e3cbc79234f2"></a>
## `WebPAnimEncoderNewInternal`

Internal, version-checked, entry point.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Width of the WebP image. † |
| `arg2` | `int` | Height of the WebP image. † |
| `arg3` | `const: @WebPAnimEncoderOptions` | Animation encoder settings controlling loop behaviour, key frames, compression and verbosity. † |
| `arg4` | `int` | Caller ABI version checked against the linked WebP library. † |

**LMX result type:** `@WebPAnimEncoder`.

```c
WEBP_EXTERN WebPAnimEncoder * WebPAnimEncoderNewInternal ( int , int , const WebPAnimEncoderOptions * , int )
```

**Native result:** `WebPAnimEncoder *`.

**Call shape [`WebPAnimEncoderNewInternal`](../image.lm2#L68627):**

```lm2
image\libwebp\WebPAnimEncoderNewInternal(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [anim_encode.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-240)

Source: [mux.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-467) · [LMX adapter: image.lm2:68615](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68615) · [mux.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-468) · [LMX adapter: image.lm2:68615](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68615) · [anim_encode.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-240)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_1f31a2390d092af0"></a>
## `WebPAnimEncoderOptionsInit`

Should always be called, to initialize a fresh WebPAnimEncoderOptions structure before modification. Returns false in case of version mismatch. WebPAnimEncoderOptionsInit() must have succeeded before using the 'enc_options' object.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enc_options` | `@WebPAnimEncoderOptions` | Animation encoder settings controlling loop behaviour, key frames, compression and verbosity. † |

**LMX result type:** `WEBP_NODISCARD_WEBP_INLINE_int`.

```c
WEBP_NODISCARD static WEBP_INLINE int WebPAnimEncoderOptionsInit ( WebPAnimEncoderOptions * enc_options )
```

**Native result:** `WEBP_NODISCARD WEBP_INLINE int`.

**Call shape [`WebPAnimEncoderOptionsInit`](../image.lm2#L69886):**

```lm2
image\libwebp\WebPAnimEncoderOptionsInit(input_enc_options)
```

**Implementation in header:** [mux.h:462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-462) · [LMX adapter: image.lm2:69877](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69877)

Source: [mux.h:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-458) · [LMX adapter: image.lm2:69877](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69877) · [mux.h:462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-462) · [LMX adapter: image.lm2:69877](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69877)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_a11af4e57cb8981c"></a>
## `WebPAnimEncoderOptionsInitInternal`

Internal, version-checked, entry point.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@WebPAnimEncoderOptions` | Animation encoder settings controlling loop behaviour, key frames, compression and verbosity. † |
| `arg2` | `int` | Caller ABI version checked against the linked WebP library. † |

**LMX result type:** `int`.

```c
WEBP_EXTERN int WebPAnimEncoderOptionsInitInternal ( WebPAnimEncoderOptions * , int )
```

**Native result:** `int`.

**Call shape [`WebPAnimEncoderOptionsInitInternal`](../image.lm2#L68675):**

```lm2
image\libwebp\WebPAnimEncoderOptionsInitInternal(input_arg1 input_arg2)
```

**C implementation:** [anim_encode.c:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-186)

Source: [mux.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-454) · [LMX adapter: image.lm2:68666](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68666) · [mux.h:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-455) · [LMX adapter: image.lm2:68666](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68666) · [anim_encode.c:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-186)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_19887ada13b0669f"></a>
## `WebPAnimEncoderSetChunk`

------------------------------------------------------------------------------ Non-image chunks.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enc` | `@WebPAnimEncoder` | (in/out) object to which the chunk is to be added |
| `fourcc` | `const: @[]char` | (in) a character array containing the fourcc of the given chunk; e.g., "ICCP", "XMP ", "EXIF", etc. |
| `chunk_data` | `const: @WebPData` | (in) the chunk data to be added |
| `copy_data` | `int` | (in) value 1 indicates given data WILL be copied to the enc object and value 0 indicates data will NOT be copied. If the data is not copied, it must exist until a call to WebPAnimEncoderAssemble() is made. |

**LMX result type:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPAnimEncoderSetChunk ( WebPAnimEncoder * enc , const char fourcc [ 4 ] , const WebPData * chunk_data , int copy_data )
```

**Result:** WEBP_MUX_INVALID_ARGUMENT - if enc, fourcc or chunk_data is NULL.
WEBP_MUX_MEMORY_ERROR - on memory allocation error.
WEBP_MUX_OK - on success.

**Call shape [`WebPAnimEncoderSetChunk`](../image.lm2#L68715):**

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

**C implementation:** [anim_encode.c:1595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=en#line-1595)

Source: [mux.h:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-534) · [LMX adapter: image.lm2:68698](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68698) · [mux.h:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-555) · [LMX adapter: image.lm2:68698](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68698) · [mux.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-546) · [LMX adapter: image.lm2:68698](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68698) · [mux.h:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-547) · [LMX adapter: image.lm2:68698](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68698) · [mux.h:543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-543) · [LMX adapter: image.lm2:68698](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68698) · [mux.h:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-544) · [LMX adapter: image.lm2:68698](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68698)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_9f8553d3d6c17151"></a>
## `WebPBlendAlpha`

Remove the transparency information (if present) by blending the color with the background color 'background_rgb' (specified as 24bit RGB triplet). After this call, all alpha values are reset to 0xff.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `picture` | `@WebPPicture` | WebP image picture descriptor used by the encoder. † |
| `background_rgb` | `uint32_t` | Background colour packed as a 24-bit RGB triplet for compositing transparent pixels. † |

```c
WEBP_EXTERN void WebPBlendAlpha ( WebPPicture * picture , uint32_t background_rgb )
```

**Native result:** `void`.

**Call shape [`WebPBlendAlpha`](../image.lm2#L69183):**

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

**C implementation:** [picture_tools_enc.c:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_tools_enc.c&lang=en#line-198)

Source: [encode.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-533) · [LMX adapter: image.lm2:69174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69174) · [encode.h:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-536) · [LMX adapter: image.lm2:69174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69174)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_0660ce97ef65a01f"></a>
## `WebPCleanupTransparentArea`

Helper function: given a width x height plane of RGBA or YUV(A) samples clean-up or smoothen the YUV or RGB samples under fully transparent area, to help compressibility (no guarantee, though).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `picture` | `@WebPPicture` | WebP image picture descriptor used by the encoder. † |

```c
WEBP_EXTERN void WebPCleanupTransparentArea ( WebPPicture * picture )
```

**Native result:** `void`.

**Call shape [`WebPCleanupTransparentArea`](../image.lm2#L70121):**

```lm2
image\libwebp\WebPCleanupTransparentArea(input_picture)
```

**C implementation:** [picture_tools_enc.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_tools_enc.c&lang=en#line-104)

Source: [encode.h:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-523) · [LMX adapter: image.lm2:70115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70115) · [encode.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-526) · [LMX adapter: image.lm2:70115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70115)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_bcedf8aa6239e448"></a>
## `WebPConfigInit`

Should always be called, to initialize a fresh WebPConfig structure before modification. Returns false in case of version mismatch. WebPConfigInit() must have succeeded before using the 'config' object. Note that the default values are lossless=0 and quality=75.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `@WebPConfig` | WebP encoding options and quality settings. † |

**LMX result type:** `WEBP_NODISCARD_WEBP_INLINE_int`.

```c
WEBP_NODISCARD static WEBP_INLINE int WebPConfigInit ( WebPConfig * config )
```

**Native result:** `WEBP_NODISCARD WEBP_INLINE int`.

**Call shape [`WebPConfigInit`](../image.lm2#L69926):**

```lm2
image\libwebp\WebPConfigInit(input_config)
```

**Implementation in header:** [encode.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-176) · [LMX adapter: image.lm2:69918](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69918)

Source: [encode.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-172) · [LMX adapter: image.lm2:69918](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69918) · [encode.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-176) · [LMX adapter: image.lm2:69918](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69918)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_6ff3241037a0669c"></a>
## `WebPConfigInitInternal`

Internal, version-checked, entry point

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

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPConfigInitInternal`](../image.lm2#L68789):**

```lm2
image\libwebp\WebPConfigInitInternal(input_arg1 input_arg2 input_arg3 input_arg4)
```

<details>
<summary>Details from the library documentation</summary>

------------------------------------------------------------------------------
WebPConfig
------------------------------------------------------------------------------

</details>

**C implementation:** [config_enc.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fconfig_enc.c&lang=en#line-27)

Source: [config_enc.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fconfig_enc.c&lang=en#line-23) · [encode.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-168) · [LMX adapter: image.lm2:68777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68777) · [encode.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-169) · [LMX adapter: image.lm2:68777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68777) · [config_enc.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fconfig_enc.c&lang=en#line-27)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_282e1e9e6eda26bd"></a>
## `WebPConfigLosslessPreset`

Activate the lossless compression mode with the desired efficiency level between 0 (fastest, lowest compression) and 9 (slower, best compression). A good default level is '6', providing a fair tradeoff between compression speed and final compressed size. This function will overwrite several fields from config: 'method', 'quality' and 'lossless'. Returns false in case of parameter error.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `@WebPConfig` | WebP encoding options and quality settings. † |
| `level` | `int` | Lossless effort level from 0 for fastest encoding to 9 for strongest compression. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPConfigLosslessPreset ( WebPConfig * config , int level )
```

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPConfigLosslessPreset`](../image.lm2#L68805):**

```lm2
image\libwebp\WebPConfigLosslessPreset(input_config input_level)
```

**C implementation:** [config_enc.c:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fconfig_enc.c&lang=en#line-148)

Source: [encode.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-192) · [LMX adapter: image.lm2:68794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68794) · [encode.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-198) · [LMX adapter: image.lm2:68794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68794)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_3645636bbc685ea3"></a>
## `WebPConfigPreset`

This function will initialize the configuration according to a predefined set of parameters (referred to by 'preset') and a given quality factor. This function can be called as a replacement to WebPConfigInit(). Will return false in case of error.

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

**Native result:** `WEBP_NODISCARD WEBP_INLINE int`.

**Call shape [`WebPConfigPreset`](../image.lm2#L68772):**

```lm2
image\libwebp\WebPConfigPreset(input_config input_preset input_quality)
```

**Implementation in header:** [encode.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-185) · [LMX adapter: image.lm2:68760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68760)

Source: [encode.h:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-181) · [LMX adapter: image.lm2:68760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68760) · [encode.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-185) · [LMX adapter: image.lm2:68760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68760)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_33279b1754e93e04"></a>
## `WebPDataClear`

Clears the contents of the 'webp_data' object by calling WebPFree(). Does not deallocate the object itself.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `webp_data` | `@WebPData` | WebP byte-buffer descriptor containing data and its length. † |

```c
static WEBP_INLINE void WebPDataClear ( WebPData * webp_data )
```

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

Example license — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

**Call shape [`WebPDataClear`](../image.lm2#L69936):**

```lm2
image\libwebp\WebPDataClear(input_webp_data)
```

**Implementation in header:** [mux_types.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=en#line-74) · [LMX adapter: image.lm2:69931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69931)

Source: [mux_types.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=en#line-72) · [LMX adapter: image.lm2:69931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69931) · [mux_types.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=en#line-74) · [LMX adapter: image.lm2:69931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69931) · [example_util.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fexample_util.c&lang=en#line-80)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_7144bfcf73b1bf73"></a>
## `WebPDataCopy`

Allocates necessary storage for 'dst' and copies the contents of 'src'. Returns true on success.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const: @WebPData` | WebP byte-buffer descriptor containing data and its length. † |
| `dst` | `@WebPData` | WebP byte-buffer descriptor containing data and its length. † |

**LMX result type:** `WEBP_NODISCARD_WEBP_INLINE_int`.

```c
WEBP_NODISCARD static WEBP_INLINE int WebPDataCopy ( const WebPData * src , WebPData * dst )
```

**Native result:** `WEBP_NODISCARD WEBP_INLINE int`.

**Call shape [`WebPDataCopy`](../image.lm2#L69340):**

```lm2
image\libwebp\WebPDataCopy(input_src input_dst)
```

**Implementation in header:** [mux_types.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=en#line-83) · [LMX adapter: image.lm2:69332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69332)

Source: [mux_types.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=en#line-81) · [LMX adapter: image.lm2:69332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69332) · [mux_types.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=en#line-83) · [LMX adapter: image.lm2:69332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69332)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_ed404817c844e0d8"></a>
## `WebPDataInit`

Initializes the contents of the 'webp_data' object with default values.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `webp_data` | `@WebPData` | WebP byte-buffer descriptor containing data and its length. † |

```c
static WEBP_INLINE void WebPDataInit ( WebPData * webp_data )
```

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

Example license — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

**Call shape [`WebPDataInit`](../image.lm2#L69942):**

```lm2
image\libwebp\WebPDataInit(input_webp_data)
```

<a id="worked-capi_ed404817c844e0d8"></a>
**LMX example · `WebPDataInit`**

Call `WebPDataInit` only after a settings change.

```lm2
if: settingsChanged
    image\libwebp\WebPDataInit(webp_data)
    settingsChanged := 0
```

The next pass skips the call. Set the flag again when the settings change.

**Implementation in header:** [mux_types.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=en#line-66) · [LMX adapter: image.lm2:69931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69931)

Source: [mux_types.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=en#line-65) · [LMX adapter: image.lm2:69931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69931) · [mux_types.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=en#line-66) · [LMX adapter: image.lm2:69931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69931) · [example_util.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fexample_util.c&lang=en#line-73)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_591f64bd91e96981"></a>
## `WebPDecode`

Non-incremental version. This version decodes the full data at once, taking 'config' into account. Returns decoding status (which should be VP8_STATUS_OK if the decoding was successful). Note that 'config' cannot be NULL.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @uint8_t` | Encoded WebP image data. † |
| `data_size` | `size_t` | Length or extent of the data referenced by `data`. † |
| `config` | `@WebPDecoderConfig` | WebP decoder configuration and output description. † |

**LMX result type:** `VP8StatusCode`.

```c
WEBP_EXTERN VP8StatusCode WebPDecode ( const uint8_t * data , size_t data_size , WebPDecoderConfig * config )
```

**Native result:** `VP8StatusCode`.

**Call shape [`WebPDecode`](../image.lm2#L68281):**

```lm2
image\libwebp\WebPDecode(input_data input_data_size input_config)
```

**C implementation:** [webp_dec.c:822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-822)

Source: [decode.h:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-505) · [LMX adapter: image.lm2:68269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68269) · [decode.h:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-508) · [LMX adapter: image.lm2:68269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68269)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_cc476b7a228e3ee0"></a>
## `WebPDecodeARGB`

Same as WebPDecodeRGBA, but returning A, R, G, B, A, R, G, B... ordered data.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @uint8_t` | Encoded WebP image data. † |
| `data_size` | `size_t` | Length or extent of the data referenced by `data`. † |
| `width` | `@int` | Width of the WebP image. † |
| `height` | `@int` | Height of the WebP image. † |

**LMX result type:** `@WEBP_NODISCARD_uint8_t`.

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeARGB ( const uint8_t * data , size_t data_size , int * width , int * height )
```

**Native result:** `WEBP_NODISCARD uint8_t *`.

**Call shape [`WebPDecodeARGB`](../image.lm2#L68348):**

```lm2
image\libwebp\WebPDecodeARGB(input_data input_data_size input_width input_height)
```

**C implementation:** [webp_dec.c:656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-656)

Source: [decode.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-64) · [LMX adapter: image.lm2:68337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68337) · [decode.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-65) · [LMX adapter: image.lm2:68337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68337)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_7050e504f2cc5009"></a>
## `WebPDecodeARGBInto`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @uint8_t` | Encoded WebP image data. † |
| `data_size` | `size_t` | Length or extent of the data referenced by `data`. † |
| `output_buffer` | `@uint8_t` | Caller-allocated destination for decoded pixels in the function's specified channel order. † |
| `output_buffer_size` | `size_t` | Length or extent of the data referenced by `output_buffer`. † |
| `output_stride` | `int` | Byte distance between consecutive rows in the output pixel buffer. † |

**LMX result type:** `@WEBP_NODISCARD_uint8_t`.

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeARGBInto ( const uint8_t * data , size_t data_size , uint8_t * output_buffer , size_t output_buffer_size , int output_stride )
```

**Native result:** `WEBP_NODISCARD uint8_t *`.

**Call shape [`WebPDecodeARGBInto`](../image.lm2#L68431):**

```lm2
image\libwebp\WebPDecodeARGBInto(input_data input_data_size input_output_buffer input_output_buffer_size input_output_stride)
```

**C implementation:** [webp_dec.c:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-570)

Source: [decode.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-106) · [LMX adapter: image.lm2:68417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68417)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_acf44acd46b24af9"></a>
## `WebPDecodeBGR`

Same as WebPDecodeRGB, but returning B, G, R, B, G, R... ordered data.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @uint8_t` | Encoded WebP image data. † |
| `data_size` | `size_t` | Length or extent of the data referenced by `data`. † |
| `width` | `@int` | Width of the WebP image. † |
| `height` | `@int` | Height of the WebP image. † |

**LMX result type:** `@WEBP_NODISCARD_uint8_t`.

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeBGR ( const uint8_t * data , size_t data_size , int * width , int * height )
```

**Native result:** `WEBP_NODISCARD uint8_t *`.

**Call shape [`WebPDecodeBGR`](../image.lm2#L68357):**

```lm2
image\libwebp\WebPDecodeBGR(input_data input_data_size input_width input_height)
```

**C implementation:** [webp_dec.c:661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-661)

Source: [decode.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-77) · [LMX adapter: image.lm2:68337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68337) · [decode.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-78) · [LMX adapter: image.lm2:68337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68337)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_02837e3b1257497e"></a>
## `WebPDecodeBGRA`

Same as WebPDecodeRGBA, but returning B, G, R, A, B, G, R, A... ordered data.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @uint8_t` | Encoded WebP image data. † |
| `data_size` | `size_t` | Length or extent of the data referenced by `data`. † |
| `width` | `@int` | Width of the WebP image. † |
| `height` | `@int` | Height of the WebP image. † |

**LMX result type:** `@WEBP_NODISCARD_uint8_t`.

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeBGRA ( const uint8_t * data , size_t data_size , int * width , int * height )
```

**Native result:** `WEBP_NODISCARD uint8_t *`.

**Call shape [`WebPDecodeBGRA`](../image.lm2#L68366):**

```lm2
image\libwebp\WebPDecodeBGRA(input_data input_data_size input_width input_height)
```

**C implementation:** [webp_dec.c:666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-666)

Source: [decode.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-68) · [LMX adapter: image.lm2:68337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68337) · [decode.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-69) · [LMX adapter: image.lm2:68337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68337)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_c82e687311322e00"></a>
## `WebPDecodeBGRAInto`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @uint8_t` | Encoded WebP image data. † |
| `data_size` | `size_t` | Length or extent of the data referenced by `data`. † |
| `output_buffer` | `@uint8_t` | Caller-allocated destination for decoded pixels in the function's specified channel order. † |
| `output_buffer_size` | `size_t` | Length or extent of the data referenced by `output_buffer`. † |
| `output_stride` | `int` | Byte distance between consecutive rows in the output pixel buffer. † |

**LMX result type:** `@WEBP_NODISCARD_uint8_t`.

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeBGRAInto ( const uint8_t * data , size_t data_size , uint8_t * output_buffer , size_t output_buffer_size , int output_stride )
```

**Native result:** `WEBP_NODISCARD uint8_t *`.

**Call shape [`WebPDecodeBGRAInto`](../image.lm2#L68441):**

```lm2
image\libwebp\WebPDecodeBGRAInto(input_data input_data_size input_output_buffer input_output_buffer_size input_output_stride)
```

**C implementation:** [webp_dec.c:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-580)

Source: [decode.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-109) · [LMX adapter: image.lm2:68417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68417)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_dfc8b2d3fbe836af"></a>
## `WebPDecodeBGRInto`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @uint8_t` | Encoded WebP image data. † |
| `data_size` | `size_t` | Length or extent of the data referenced by `data`. † |
| `output_buffer` | `@uint8_t` | Caller-allocated destination for decoded pixels in the function's specified channel order. † |
| `output_buffer_size` | `size_t` | Length or extent of the data referenced by `output_buffer`. † |
| `output_stride` | `int` | Byte distance between consecutive rows in the output pixel buffer. † |

**LMX result type:** `@WEBP_NODISCARD_uint8_t`.

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeBGRInto ( const uint8_t * data , size_t data_size , uint8_t * output_buffer , size_t output_buffer_size , int output_stride )
```

**Native result:** `WEBP_NODISCARD uint8_t *`.

**Call shape [`WebPDecodeBGRInto`](../image.lm2#L68451):**

```lm2
image\libwebp\WebPDecodeBGRInto(input_data input_data_size input_output_buffer input_output_buffer_size input_output_stride)
```

**C implementation:** [webp_dec.c:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-575)

Source: [decode.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-118) · [LMX adapter: image.lm2:68417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68417)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_4b9f63238488dda1"></a>
## `WebPDecodeRGB`

Same as WebPDecodeRGBA, but returning R, G, B, R, G, B... ordered data. If the bitstream contains transparency, it is ignored.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @uint8_t` | Encoded WebP image data. † |
| `data_size` | `size_t` | Length or extent of the data referenced by `data`. † |
| `width` | `@int` | Width of the WebP image. † |
| `height` | `@int` | Height of the WebP image. † |

**LMX result type:** `@WEBP_NODISCARD_uint8_t`.

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeRGB ( const uint8_t * data , size_t data_size , int * width , int * height )
```

**Native result:** `WEBP_NODISCARD uint8_t *`.

**Call shape [`WebPDecodeRGB`](../image.lm2#L68376):**

```lm2
image\libwebp\WebPDecodeRGB(input_data input_data_size input_width input_height)
```

**C implementation:** [webp_dec.c:646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-646)

Source: [decode.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-72) · [LMX adapter: image.lm2:68337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68337) · [decode.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-74) · [LMX adapter: image.lm2:68337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68337)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_bc8d3e78c0477a13"></a>
## `WebPDecodeRGBA`

Decodes WebP images pointed to by 'data' and returns RGBA samples, along with the dimensions in *width and *height. The ordering of samples in memory is R, G, B, A, R, G, B, A... in scan order (endian-independent). The returned pointer should be deleted calling WebPFree(). Returns NULL in case of error.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @uint8_t` | Encoded WebP image data. † |
| `data_size` | `size_t` | Length or extent of the data referenced by `data`. † |
| `width` | `@int` | Width of the WebP image. † |
| `height` | `@int` | Height of the WebP image. † |

**LMX result type:** `@WEBP_NODISCARD_uint8_t`.

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeRGBA ( const uint8_t * data , size_t data_size , int * width , int * height )
```

**Native result:** `WEBP_NODISCARD uint8_t *`.

**Call shape [`WebPDecodeRGBA`](../image.lm2#L68387):**

```lm2
image\libwebp\WebPDecodeRGBA(input_data input_data_size input_width input_height)
```

**C implementation:** [webp_dec.c:651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-651)

Source: [decode.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-56) · [LMX adapter: image.lm2:68337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68337) · [decode.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-61) · [LMX adapter: image.lm2:68337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68337)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_c1b65e9bbb83cc6d"></a>
## `WebPDecodeRGBAInto`

These five functions are variants of the above ones, that decode the image directly into a pre-allocated buffer 'output_buffer'. The maximum storage available in this buffer is indicated by 'output_buffer_size'. If this storage is not sufficient (or an error occurred), NULL is returned. Otherwise, output_buffer is returned, for convenience. The parameter 'output_stride' specifies the distance (in bytes) between scanlines. Hence, output_buffer_size is expected to be at least output_stride x picture-height.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @uint8_t` | Encoded WebP image data. † |
| `data_size` | `size_t` | Length or extent of the data referenced by `data`. † |
| `output_buffer` | `@uint8_t` | Caller-allocated destination for decoded pixels in the function's specified channel order. † |
| `output_buffer_size` | `size_t` | Length or extent of the data referenced by `output_buffer`. † |
| `output_stride` | `int` | Byte distance between consecutive rows in the output pixel buffer. † |

**LMX result type:** `@WEBP_NODISCARD_uint8_t`.

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeRGBAInto ( const uint8_t * data , size_t data_size , uint8_t * output_buffer , size_t output_buffer_size , int output_stride )
```

**Native result:** `WEBP_NODISCARD uint8_t *`.

**Call shape [`WebPDecodeRGBAInto`](../image.lm2#L68464):**

```lm2
image\libwebp\WebPDecodeRGBAInto(input_data input_data_size input_output_buffer input_output_buffer_size input_output_stride)
```

**C implementation:** [webp_dec.c:565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-565)

Source: [decode.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-95) · [LMX adapter: image.lm2:68417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68417) · [decode.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-103) · [LMX adapter: image.lm2:68417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68417)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_45e3764ce25cc545"></a>
## `WebPDecodeRGBInto`

RGB and BGR variants. Here too the transparency information, if present, will be dropped and ignored.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @uint8_t` | Encoded WebP image data. † |
| `data_size` | `size_t` | Length or extent of the data referenced by `data`. † |
| `output_buffer` | `@uint8_t` | Caller-allocated destination for decoded pixels in the function's specified channel order. † |
| `output_buffer_size` | `size_t` | Length or extent of the data referenced by `output_buffer`. † |
| `output_stride` | `int` | Byte distance between consecutive rows in the output pixel buffer. † |

**LMX result type:** `@WEBP_NODISCARD_uint8_t`.

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeRGBInto ( const uint8_t * data , size_t data_size , uint8_t * output_buffer , size_t output_buffer_size , int output_stride )
```

**Native result:** `WEBP_NODISCARD uint8_t *`.

**Call shape [`WebPDecodeRGBInto`](../image.lm2#L68475):**

```lm2
image\libwebp\WebPDecodeRGBInto(input_data input_data_size input_output_buffer input_output_buffer_size input_output_stride)
```

**C implementation:** [webp_dec.c:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-560)

Source: [decode.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-113) · [LMX adapter: image.lm2:68417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68417) · [decode.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-115) · [LMX adapter: image.lm2:68417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68417)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_fc1103b16018c4f2"></a>
## `WebPDecodeYUV`

Decode WebP images pointed to by 'data' to Y'UV format(*).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @uint8_t` | Encoded WebP image data. † |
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

**Native result:** `WEBP_NODISCARD uint8_t *`.

**Call shape [`WebPDecodeYUV`](../image.lm2#L68412):**

```lm2
image\libwebp\WebPDecodeYUV(input_data input_data_size input_width input_height input_u input_v input_stride input_uv_stride)
```

<details>
<summary>Details from the library documentation</summary>

Decode WebP images pointed to by 'data' to Y'UV format(*). The pointer returned is the Y samples buffer. Upon return, *u and *v will point to the U and V chroma data. These U and V buffers need NOT be passed to WebPFree(), unlike the returned Y luma one. The dimension of the U and V planes are both (*width + 1) / 2 and (*height + 1) / 2. Upon return, the Y buffer has a stride returned as '*stride', while U and V have a common stride returned as '*uv_stride'. 'width' and 'height' may be NULL, the other pointers must not be. Returns NULL in case of error. (*) Also named Y'CbCr. See: https://en.wikipedia.org/wiki/YCbCr

</details>

**C implementation:** [webp_dec.c:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-671)

Source: [decode.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-81) · [LMX adapter: image.lm2:68392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68392) · [decode.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-91) · [LMX adapter: image.lm2:68392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68392)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_2a8dbbe51df85a97"></a>
## `WebPDecodeYUVInto`

WebPDecodeYUVInto() is a variant of WebPDecodeYUV() that operates directly into pre-allocated luma/chroma plane buffers. This function requires the strides to be passed: one for the luma plane and one for each of the chroma ones. The size of each plane buffer is passed as 'luma_size', 'u_size' and 'v_size' respectively. Pointer to the luma plane ('*luma') is returned or NULL if an error occurred during decoding (or because some buffers were found to be too small).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @uint8_t` | Encoded WebP image data. † |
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

**Native result:** `WEBP_NODISCARD uint8_t *`.

**Call shape [`WebPDecodeYUVInto`](../image.lm2#L68509):**

```lm2
image\libwebp\WebPDecodeYUVInto(input_data input_data_size input_luma input_luma_size input_luma_stride input_u input_u_size input_u_stride input_v input_v_size input_v_stride)
```

**C implementation:** [webp_dec.c:585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-585)

Source: [decode.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-122) · [LMX adapter: image.lm2:68480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68480) · [decode.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-129) · [LMX adapter: image.lm2:68480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68480)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_3204c87f4198c840"></a>
## `WebPDemux`

Parses the full WebP file given by 'data'. For single images the WebP file header alone or the file header and the chunk header may be absent. Returns a WebPDemuxer object on successful parse, NULL otherwise.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @WebPData` | WebP byte-buffer descriptor containing data and its length. † |

**LMX result type:** `@WEBP_NODISCARD_WEBP_INLINE_WebPDemuxer`.

```c
WEBP_NODISCARD static WEBP_INLINE WebPDemuxer * WebPDemux ( const WebPData * data )
```

**Native result:** `WEBP_NODISCARD WEBP_INLINE WebPDemuxer *`.

**Call shape [`WebPDemux`](../image.lm2#L70176):**

```lm2
image\libwebp\WebPDemux(input_data)
```

**Implementation in header:** [demux.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-97) · [LMX adapter: image.lm2:70169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70169)

Source: [demux.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-94) · [LMX adapter: image.lm2:70169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70169) · [demux.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-97) · [LMX adapter: image.lm2:70169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70169)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_fdd599e080b05f82"></a>
## `WebPDemuxDelete`

Frees memory associated with 'dmux'.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dmux` | `@WebPDemuxer` | WebP container demultiplexer state. † |

```c
WEBP_EXTERN void WebPDemuxDelete ( WebPDemuxer * dmux )
```

**Native result:** `void`.

**Call shape [`WebPDemuxDelete`](../image.lm2#L69999):**

```lm2
image\libwebp\WebPDemuxDelete(input_dmux)
```

**C implementation:** [demux.c:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-767)

Source: [demux.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-114) · [LMX adapter: image.lm2:69994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69994) · [demux.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-115) · [LMX adapter: image.lm2:69994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69994)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_b6c544d4c0221619"></a>
## `WebPDemuxGetChunk`

Retrieves the 'chunk_number' instance of the chunk with id 'fourcc' from 'dmux'. 'fourcc' is a character array containing the fourcc of the chunk to return, e.g., "ICCP", "XMP ", "EXIF", etc. Setting 'chunk_number' equal to 0 will return the last chunk in a set. Returns true if the chunk is found, false otherwise. Image related chunk payloads are accessed through WebPDemuxGetFrame() and related functions. Call WebPDemuxReleaseChunkIterator() when use of the iterator is complete. NOTE: 'dmux' must persist for the lifetime of the iterator.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dmux` | `const: @WebPDemuxer` | WebP container demultiplexer state. † |
| `fourcc` | `const: @[]char` | Four-byte chunk identifier, such as ICCP, EXIF or XMP followed by a space. † |
| `chunk_number` | `int` | One-based occurrence number of the requested chunk, or zero for its last occurrence. † |
| `iter` | `@WebPChunkIterator` | Iterator over chunks in a WebP container. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPDemuxGetChunk ( const WebPDemuxer * dmux , const char fourcc [ 4 ] , int chunk_number , WebPChunkIterator * iter )
```

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPDemuxGetChunk`](../image.lm2#L69429):**

```lm2
image\libwebp\WebPDemuxGetChunk(input_dmux input_fourcc input_chunk_number input_iter)
```

**C implementation:** [demux.c:947](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-947)

Source: [demux.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-199) · [LMX adapter: image.lm2:69414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69414) · [demux.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-208) · [LMX adapter: image.lm2:69414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69414)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_91749a3286fe859c"></a>
## `WebPDemuxGetFrame`

Retrieves frame 'frame_number' from 'dmux'. 'iter->fragment' points to the frame on return from this function. Setting 'frame_number' equal to 0 will return the last frame of the image. Returns false if 'dmux' is NULL or frame 'frame_number' is not present. Call WebPDemuxReleaseIterator() when use of the iterator is complete. NOTE: 'dmux' must persist for the lifetime of 'iter'.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dmux` | `const: @WebPDemuxer` | WebP container demultiplexer state. † |
| `frame_number` | `int` | One-based animation-frame number, or zero for the last frame. † |
| `iter` | `@WebPIterator` | Iterator over frames in a WebP image container. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPDemuxGetFrame ( const WebPDemuxer * dmux , int frame_number , WebPIterator * iter )
```

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPDemuxGetFrame`](../image.lm2#L69447):**

```lm2
image\libwebp\WebPDemuxGetFrame(input_dmux input_frame_number input_iter)
```

**C implementation:** [demux.c:875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-875)

Source: [demux.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-164) · [LMX adapter: image.lm2:69434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69434) · [demux.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-170) · [LMX adapter: image.lm2:69434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69434)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_299a4f1be02a42b0"></a>
## `WebPDemuxGetI`

Get the 'feature' value from the 'dmux'. NOTE: values are only valid if WebPDemux() was used or WebPDemuxPartial() returned a state > WEBP_DEMUX_PARSING_HEADER. If 'feature' is WEBP_FF_FORMAT_FLAGS, the returned value is a bit-wise combination of WebPFeatureFlags values. If 'feature' is WEBP_FF_LOOP_COUNT, WEBP_FF_BACKGROUND_COLOR, the returned value is only meaningful if the bitstream is animated.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dmux` | `const: @WebPDemuxer` | WebP container demultiplexer state. † |
| `feature` | `WebPFormatFeature` | Container feature to query, such as canvas dimensions, loop count or format flags. † |

**LMX result type:** `uint32_t`.

```c
WEBP_EXTERN uint32_t WebPDemuxGetI ( const WebPDemuxer * dmux , WebPFormatFeature feature )
```

**Native result:** `uint32_t`.

**Call shape [`WebPDemuxGetI`](../image.lm2#L69409):**

```lm2
image\libwebp\WebPDemuxGetI(input_dmux input_feature)
```

**C implementation:** [demux.c:787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-787)

Source: [demux.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-133) · [LMX adapter: image.lm2:69397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69397) · [demux.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-140) · [LMX adapter: image.lm2:69397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69397)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_7d7641b573db065d"></a>
## `WebPDemuxInternal`

Internal, version-checked, entry point

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @WebPData` | WebP byte-buffer descriptor containing data and its length. † |
| `arg2` | `int` | Nonzero permits creating a demuxer from incomplete container data. † |
| `arg3` | `@WebPDemuxState` | Receives the demuxing state indicating header progress, complete parsing or an error. † |
| `arg4` | `int` | Caller ABI version checked against the linked WebP library. † |

**LMX result type:** `@WEBP_NODISCARD_WebPDemuxer`.

```c
WEBP_NODISCARD WEBP_EXTERN WebPDemuxer * WebPDemuxInternal ( const WebPData * , int , WebPDemuxState * , int )
```

**Native result:** `WEBP_NODISCARD WebPDemuxer *`.

**Call shape [`WebPDemuxInternal`](../image.lm2#L69327):**

```lm2
image\libwebp\WebPDemuxInternal(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [demux.c:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-708)

Source: [demux.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-90) · [LMX adapter: image.lm2:69315](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69315) · [demux.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-91) · [LMX adapter: image.lm2:69315](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69315) · [demux.c:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-708)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_10a1fda2e3ec0ba4"></a>
## `WebPDemuxNextChunk`

Sets 'iter->chunk' to point to the next ('iter->chunk_num' + 1) or previous ('iter->chunk_num' - 1) chunk. These functions do not loop. Returns true on success, false otherwise.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `iter` | `@WebPChunkIterator` | Iterator over chunks in a WebP container. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPDemuxNextChunk ( WebPChunkIterator * iter )
```

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPDemuxNextChunk`](../image.lm2#L69898):**

```lm2
image\libwebp\WebPDemuxNextChunk(input_iter)
```

**C implementation:** [demux.c:957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-957)

Source: [demux.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-213) · [LMX adapter: image.lm2:69891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69891) · [demux.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-216) · [LMX adapter: image.lm2:69891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69891)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_5524db8ae23c92ae"></a>
## `WebPDemuxNextFrame`

Sets 'iter->fragment' to point to the next ('iter->frame_num' + 1) or previous ('iter->frame_num' - 1) frame. These functions do not loop. Returns true on success, false otherwise.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `iter` | `@WebPIterator` | Iterator over frames in a WebP image container. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPDemuxNextFrame ( WebPIterator * iter )
```

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPDemuxNextFrame`](../image.lm2#L70022):**

```lm2
image\libwebp\WebPDemuxNextFrame(input_iter)
```

**C implementation:** [demux.c:883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-883)

Source: [demux.h:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-173) · [LMX adapter: image.lm2:70015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70015) · [demux.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-176) · [LMX adapter: image.lm2:70015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70015)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_8fd0075f38566ecf"></a>
## `WebPDemuxPartial`

Parses the possibly incomplete WebP file given by 'data'. If 'state' is non-NULL it will be set to indicate the status of the demuxer. Returns NULL in case of error or if there isn't enough data to start parsing; and a WebPDemuxer object on successful parse. Note that WebPDemuxer keeps internal pointers to 'data' memory segment. If this data is volatile, the demuxer object should be deleted (by calling WebPDemuxDelete()) and WebPDemuxPartial() called again on the new data. This is usually an inexpensive operation.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @WebPData` | WebP byte-buffer descriptor containing data and its length. † |
| `state` | `@WebPDemuxState` | Receives the demuxing state indicating header progress, complete parsing or an error. † |

**LMX result type:** `@WEBP_NODISCARD_WEBP_INLINE_WebPDemuxer`.

```c
WEBP_NODISCARD static WEBP_INLINE WebPDemuxer * WebPDemuxPartial ( const WebPData * data , WebPDemuxState * state )
```

**Native result:** `WEBP_NODISCARD WEBP_INLINE WebPDemuxer *`.

**Call shape [`WebPDemuxPartial`](../image.lm2#L69357):**

```lm2
image\libwebp\WebPDemuxPartial(input_data input_state)
```

**Implementation in header:** [demux.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-109) · [LMX adapter: image.lm2:69345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69345)

Source: [demux.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-101) · [LMX adapter: image.lm2:69345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69345) · [demux.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-109) · [LMX adapter: image.lm2:69345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69345)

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

**Call shape [`WebPDemuxPrevChunk`](../image.lm2#L69903):**

```lm2
image\libwebp\WebPDemuxPrevChunk(input_iter)
```

**C implementation:** [demux.c:966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-966)

Source: [demux.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-217) · [LMX adapter: image.lm2:69891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69891)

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

**Call shape [`WebPDemuxPrevFrame`](../image.lm2#L70027):**

```lm2
image\libwebp\WebPDemuxPrevFrame(input_iter)
```

**C implementation:** [demux.c:888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-888)

Source: [demux.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-177) · [LMX adapter: image.lm2:70015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70015)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_20a1b105fc736cfa"></a>
## `WebPDemuxReleaseChunkIterator`

Releases any memory associated with 'iter'. Must be called before destroying the associated WebPDemuxer with WebPDemuxDelete().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `iter` | `@WebPChunkIterator` | Iterator over chunks in a WebP container. † |

```c
WEBP_EXTERN void WebPDemuxReleaseChunkIterator ( WebPChunkIterator * iter )
```

**Native result:** `void`.

**Call shape [`WebPDemuxReleaseChunkIterator`](../image.lm2#L69913):**

```lm2
image\libwebp\WebPDemuxReleaseChunkIterator(input_iter)
```

**C implementation:** [demux.c:975](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-975)

Source: [demux.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-219) · [LMX adapter: image.lm2:69907](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69907) · [demux.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-222) · [LMX adapter: image.lm2:69907](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69907)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_ad8121c5f1924fc7"></a>
## `WebPDemuxReleaseIterator`

Releases any memory associated with 'iter'. Must be called before any subsequent calls to WebPDemuxGetChunk() on the same iter. Also, must be called before destroying the associated WebPDemuxer with WebPDemuxDelete().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `iter` | `@WebPIterator` | Iterator over frames in a WebP image container. † |

```c
WEBP_EXTERN void WebPDemuxReleaseIterator ( WebPIterator * iter )
```

**Native result:** `void`.

**Call shape [`WebPDemuxReleaseIterator`](../image.lm2#L70037):**

```lm2
image\libwebp\WebPDemuxReleaseIterator(input_iter)
```

**C implementation:** [demux.c:894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-894)

Source: [demux.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-179) · [LMX adapter: image.lm2:70031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70031) · [demux.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-183) · [LMX adapter: image.lm2:70031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70031)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_3a66edfca53c289c"></a>
## `WebPEncode`

------------------------------------------------------------------------------ Main call

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `const: @WebPConfig` | WebP encoding options and quality settings. † |
| `picture` | `@WebPPicture` | WebP image picture descriptor used by the encoder. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPEncode ( const WebPConfig * config , WebPPicture * picture )
```

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPEncode`](../image.lm2#L69277):**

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

**C implementation:** [webp_enc.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fwebp_enc.c&lang=en#line-334)

Source: [encode.h:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-538) · [LMX adapter: image.lm2:69269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69269) · [encode.h:551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-551) · [LMX adapter: image.lm2:69269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69269)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_11353bcd24426031"></a>
## `WebPEncodeBGR`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bgr` | `const: @uint8_t` | Input pixels packed in BGR channel order. † |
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

**Call shape [`WebPEncodeBGR`](../image.lm2#L68080):**

```lm2
image\libwebp\WebPEncodeBGR(input_bgr input_width input_height input_stride input_quality_factor input_output)
```

**Macro-generated implementation:** [picture_enc.c:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-284) · [macro body: picture_enc.c:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-275)

Source: [encode.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-54) · [LMX adapter: image.lm2:68067](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68067)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_21425cae84b9447b"></a>
## `WebPEncodeBGRA`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bgra` | `const: @uint8_t` | Input pixels packed in BGRA channel order. † |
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

**Call shape [`WebPEncodeBGRA`](../image.lm2#L68097):**

```lm2
image\libwebp\WebPEncodeBGRA(input_bgra input_width input_height input_stride input_quality_factor input_output)
```

**Macro-generated implementation:** [picture_enc.c:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-285) · [macro body: picture_enc.c:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-275)

Source: [encode.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-60) · [LMX adapter: image.lm2:68084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68084)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_a034e6bffe8912dd"></a>
## `WebPEncodeLosslessBGR`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bgr` | `const: @uint8_t` | Input pixels packed in BGR channel order. † |
| `width` | `int` | Width of the WebP image. † |
| `height` | `int` | Height of the WebP image. † |
| `stride` | `int` | Byte distance between consecutive rows of the input pixels. † |
| `output` | `@@uint8_t` | Storage for the result produced by the operation. † |

**LMX result type:** `size_t`.

```c
WEBP_EXTERN size_t WebPEncodeLosslessBGR ( const uint8_t * bgr , int width , int height , int stride , uint8_t * * output )
```

**Native result:** `size_t`.

**Call shape [`WebPEncodeLosslessBGR`](../image.lm2#L68149):**

```lm2
image\libwebp\WebPEncodeLosslessBGR(input_bgr input_width input_height input_stride input_output)
```

**Macro-generated implementation:** [picture_enc.c:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-299) · [macro body: picture_enc.c:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-291)

Source: [encode.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-74) · [LMX adapter: image.lm2:68138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68138)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_e5a390aaaab8bf80"></a>
## `WebPEncodeLosslessBGRA`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bgra` | `const: @uint8_t` | Input pixels packed in BGRA channel order. † |
| `width` | `int` | Width of the WebP image. † |
| `height` | `int` | Height of the WebP image. † |
| `stride` | `int` | Byte distance between consecutive rows of the input pixels. † |
| `output` | `@@uint8_t` | Storage for the result produced by the operation. † |

**LMX result type:** `size_t`.

```c
WEBP_EXTERN size_t WebPEncodeLosslessBGRA ( const uint8_t * bgra , int width , int height , int stride , uint8_t * * output )
```

**Native result:** `size_t`.

**Call shape [`WebPEncodeLosslessBGRA`](../image.lm2#L68164):**

```lm2
image\libwebp\WebPEncodeLosslessBGRA(input_bgra input_width input_height input_stride input_output)
```

**Macro-generated implementation:** [picture_enc.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-300) · [macro body: picture_enc.c:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-291)

Source: [encode.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-80) · [LMX adapter: image.lm2:68153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68153)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_8f3f71e28ae90bc4"></a>
## `WebPEncodeLosslessRGB`

These functions are the equivalent of the above, but compressing in a lossless manner. Files are usually larger than lossy format, but will not suffer any compression loss. Note these functions, like the lossy versions, use the library's default settings. For lossless this means 'exact' is disabled. RGB values in transparent areas will be modified to improve compression. To avoid this, use WebPEncode() and set WebPConfig::exact to 1.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rgb` | `const: @uint8_t` | Input pixels packed in RGB channel order. † |
| `width` | `int` | Width of the WebP image. † |
| `height` | `int` | Height of the WebP image. † |
| `stride` | `int` | Byte distance between consecutive rows of the input pixels. † |
| `output` | `@@uint8_t` | Storage for the result produced by the operation. † |

**LMX result type:** `size_t`.

```c
WEBP_EXTERN size_t WebPEncodeLosslessRGB ( const uint8_t * rgb , int width , int height , int stride , uint8_t * * output )
```

**Native result:** `size_t`.

**Call shape [`WebPEncodeLosslessRGB`](../image.lm2#L68182):**

```lm2
image\libwebp\WebPEncodeLosslessRGB(input_rgb input_width input_height input_stride input_output)
```

**Macro-generated implementation:** [picture_enc.c:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-296) · [macro body: picture_enc.c:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-291)

Source: [encode.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-64) · [LMX adapter: image.lm2:68168](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68168) · [encode.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-71) · [LMX adapter: image.lm2:68168](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68168)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_9c0f880d78e94f4e"></a>
## `WebPEncodeLosslessRGBA`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rgba` | `const: @uint8_t` | Input pixels packed in RGBA channel order. † |
| `width` | `int` | Width of the WebP image. † |
| `height` | `int` | Height of the WebP image. † |
| `stride` | `int` | Byte distance between consecutive rows of the input pixels. † |
| `output` | `@@uint8_t` | Storage for the result produced by the operation. † |

**LMX result type:** `size_t`.

```c
WEBP_EXTERN size_t WebPEncodeLosslessRGBA ( const uint8_t * rgba , int width , int height , int stride , uint8_t * * output )
```

**Native result:** `size_t`.

**Call shape [`WebPEncodeLosslessRGBA`](../image.lm2#L68197):**

```lm2
image\libwebp\WebPEncodeLosslessRGBA(input_rgba input_width input_height input_stride input_output)
```

**Macro-generated implementation:** [picture_enc.c:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-297) · [macro body: picture_enc.c:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-291)

Source: [encode.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-77) · [LMX adapter: image.lm2:68186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68186)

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

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_webp_lossless.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_webp_lossless.lm3&lang=en&ref=main#line-1)


<a id="method-capi_4e3a9aecffd47348"></a>
## `WebPEncodeRGB`

------------------------------------------------------------------------------ One-stop-shop call! No questions asked:

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rgb` | `const: @uint8_t` | Input pixels packed in RGB channel order. † |
| `width` | `int` | Width of the WebP image. † |
| `height` | `int` | Height of the WebP image. † |
| `stride` | `int` | Byte distance between consecutive rows of the input pixels. † |
| `quality_factor` | `float` | Lossy encoding quality from 0 to 100, with larger values retaining more detail. † |
| `output` | `@@uint8_t` | Storage for the result produced by the operation. † |

**LMX result type:** `size_t`.

```c
WEBP_EXTERN size_t WebPEncodeRGB ( const uint8_t * rgb , int width , int height , int stride , float quality_factor , uint8_t * * output )
```

**Native result:** `size_t`.

**Call shape [`WebPEncodeRGB`](../image.lm2#L68116):**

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

**Macro-generated implementation:** [picture_enc.c:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-281) · [macro body: picture_enc.c:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-275)

Source: [encode.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-42) · [LMX adapter: image.lm2:68101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68101) · [encode.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-51) · [LMX adapter: image.lm2:68101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68101)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_7a9b281277c1c9f6"></a>
## `WebPEncodeRGBA`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rgba` | `const: @uint8_t` | Input pixels packed in RGBA channel order. † |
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

**Call shape [`WebPEncodeRGBA`](../image.lm2#L68133):**

```lm2
image\libwebp\WebPEncodeRGBA(input_rgba input_width input_height input_stride input_quality_factor input_output)
```

**Macro-generated implementation:** [picture_enc.c:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-282) · [macro body: picture_enc.c:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-275)

Source: [encode.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-57) · [LMX adapter: image.lm2:68120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68120)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_3cb9e938104f69fa"></a>
## `WebPFree`

Releases memory returned by the WebPDecode*() functions (from decode.h).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ptr` | `@` | Buffer allocated by a WebP allocation or decoding function to release. † |

```c
WEBP_EXTERN void WebPFree ( void * ptr )
```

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

Example license — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

**Call shape [`WebPFree`](../image.lm2#L69816):**

```lm2
image\libwebp\WebPFree(input_ptr)
```

<a id="worked-capi_3cb9e938104f69fa"></a>
**LMX example · `WebPFree`**

Finish using the resource once, even when control reaches this code repeatedly.

```lm2
if: releasePending
    image\libwebp\WebPFree(ptr)
    releasePending := 0
```

The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `WebPFree`.

**C implementation:** [utils.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Futils%2Futils.c&lang=en#line-230)

Source: [types.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Ftypes.h&lang=en#line-86) · [LMX adapter: image.lm2:69811](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69811) · [types.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Ftypes.h&lang=en#line-87) · [LMX adapter: image.lm2:69811](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69811) · [example_util.c:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fexample_util.c&lang=en#line-79)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_d20537252f8d2b7d"></a>
## `WebPFreeDecBuffer`

Free any memory associated with the buffer. Must always be called last.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@WebPDecBuffer` | Decoded WebP pixel-buffer descriptor. † |

```c
WEBP_EXTERN void WebPFreeDecBuffer ( WebPDecBuffer * buffer )
```

**Native result:** `void`.

**Call shape [`WebPFreeDecBuffer`](../image.lm2#L69964):**

```lm2
image\libwebp\WebPFreeDecBuffer(input_buffer)
```

<details>
<summary>Details from the library documentation</summary>

Free any memory associated with the buffer. Must always be called last.

Note: doesn't free the 'buffer' structure itself.

</details>

**C implementation:** [buffer_dec.c:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fbuffer_dec.c&lang=en#line-242)

Source: [decode.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-228) · [LMX adapter: image.lm2:69958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69958) · [decode.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-230) · [LMX adapter: image.lm2:69958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69958)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_b4fa37c89c11a23d"></a>
## `WebPGetDecoderVersion`

Return the decoder's version number, packed in hexadecimal using 8bits for each of major/minor/revision. E.g: v2.5.7 is 0x020507.

### Arguments

No arguments.

**LMX result type:** `int`.

```c
WEBP_EXTERN int WebPGetDecoderVersion ( void )
```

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

Specify the WebP images and output filenames as command arguments. Example license — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

**LMX example:**

```lm2
image\libwebp\WebPGetDecoderVersion()
```

Expected result — `67072`.

**Call shape [`WebPGetDecoderVersion`](../image.lm2#L69777):**

```lm2
image\libwebp\WebPGetDecoderVersion()
```

**C implementation:** [vp8_dec.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fvp8_dec.c&lang=en#line-36)

Source: [decode.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-39) · [LMX adapter: image.lm2:69764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69764) · [decode.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-41) · [LMX adapter: image.lm2:69764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69764) · [webpinfo.c:1155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fwebpinfo.c&lang=en#line-1155)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_63dd141c89e87558"></a>
## `WebPGetDemuxVersion`

------------------------------------------------------------------------------

### Arguments

No arguments.

**LMX result type:** `int`.

```c
WEBP_EXTERN int WebPGetDemuxVersion ( void )
```

**Native result:** `int`.

**Call shape [`WebPGetDemuxVersion`](../image.lm2#L69783):**

```lm2
image\libwebp\WebPGetDemuxVersion()
```

<a id="worked-capi_63dd141c89e87558"></a>
**LMX example · `WebPGetDemuxVersion`**

Compare the version number with a previously recorded `expectedVersion`.

```lm2
int:
    versionCode := image\libwebp\WebPGetDemuxVersion()
    sameVersion := versionCode = expectedVersion
```

If they differ, both numbers remain available for display.

<details>
<summary>Details from the library documentation</summary>

Returns the version number of the demux library, packed in hexadecimal using
8bits for each of major/minor/revision. E.g: v2.5.7 is 0x020507.

</details>

**C implementation:** [demux.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=en#line-105)

Source: [demux.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-73) · [LMX adapter: image.lm2:69764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69764) · [demux.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=en#line-77) · [LMX adapter: image.lm2:69764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69764)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_c90284965b3412c7"></a>
## `WebPGetEncoderVersion`

Return the encoder's version number, packed in hexadecimal using 8bits for each of major/minor/revision. E.g: v2.5.7 is 0x020507.

### Arguments

No arguments.

**LMX result type:** `int`.

```c
WEBP_EXTERN int WebPGetEncoderVersion ( void )
```

**Native result:** `int`.

**Call shape [`WebPGetEncoderVersion`](../image.lm2#L69790):**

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

**C implementation:** [webp_enc.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fwebp_enc.c&lang=en#line-36)

Source: [encode.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-38) · [LMX adapter: image.lm2:69764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69764) · [encode.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-40) · [LMX adapter: image.lm2:69764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69764)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_c741ecf142d92c30"></a>
## `WebPGetFeatures`

Retrieve features from the bitstream. The *features structure is filled with information gathered from the bitstream. Returns VP8_STATUS_OK when the features are successfully retrieved. Returns VP8_STATUS_NOT_ENOUGH_DATA when more data is needed to retrieve the features from headers. Returns error in other cases.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @uint8_t` | Encoded WebP image data. † |
| `data_size` | `size_t` | Length or extent of the data referenced by `data`. † |
| `features` | `@WebPBitstreamFeatures` | Receives bitstream properties such as image dimensions, alpha presence, animation and format. † |

**LMX result type:** `VP8StatusCode`.

```c
static WEBP_INLINE VP8StatusCode WebPGetFeatures ( const uint8_t * data , size_t data_size , WebPBitstreamFeatures * features )
```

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

Specify the WebP images and output filenames as command arguments. Example license — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

**Call shape [`WebPGetFeatures`](../image.lm2#L68246):**

```lm2
image\libwebp\WebPGetFeatures(input_data input_data_size input_features)
```

<details>
<summary>Details from the library documentation</summary>

Retrieve features from the bitstream. The *features structure is filled with information gathered from the bitstream. Returns VP8_STATUS_OK when the features are successfully retrieved. Returns VP8_STATUS_NOT_ENOUGH_DATA when more data is needed to retrieve the features from headers. Returns error in other cases.

Note: The following chunk sequences (before the raw VP8/VP8L data) are considered valid by this function: RIFF + VP8(L) RIFF + VP8X + (optional chunks) + VP8(L) ALPH + VP8 <-- Not a valid WebP format: only allowed for internal purpose. VP8(L) <-- Not a valid WebP format: only allowed for internal purpose.

</details>

**Implementation in header:** [decode.h:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-440) · [LMX adapter: image.lm2:68232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68232)

Source: [decode.h:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-429) · [LMX adapter: image.lm2:68232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68232) · [decode.h:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-440) · [LMX adapter: image.lm2:68232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68232) · [webpinfo.c:800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fwebpinfo.c&lang=en#line-800)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_16104e47d61a86fa"></a>
## `WebPGetFeaturesInternal`

Internal, version-checked, entry point

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @uint8_t` | Encoded WebP image data. † |
| `arg2` | `size_t` | Length or extent of the data referenced by `data`. † |
| `arg3` | `@WebPBitstreamFeatures` | Receives bitstream properties such as image dimensions, alpha presence, animation and format. † |
| `arg4` | `int` | Caller ABI version checked against the linked WebP library. † |

**LMX result type:** `VP8StatusCode`.

```c
WEBP_EXTERN VP8StatusCode WebPGetFeaturesInternal ( const uint8_t * , size_t , WebPBitstreamFeatures * , int )
```

**Native result:** `VP8StatusCode`.

**Call shape [`WebPGetFeaturesInternal`](../image.lm2#L68264):**

```lm2
image\libwebp\WebPGetFeaturesInternal(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [webp_dec.c:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-810)

Source: [decode.h:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-425) · [LMX adapter: image.lm2:68251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68251) · [decode.h:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-426) · [LMX adapter: image.lm2:68251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68251) · [webp_dec.c:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-810)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_7c1bbc2db18b2bae"></a>
## `WebPGetInfo`

Retrieve basic header information: width, height. This function will also validate the header, returning true on success, false otherwise. '*width' and '*height' are only valid on successful return. Pointers 'width' and 'height' can be passed NULL if deemed irrelevant.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @uint8_t` | Encoded WebP image data. † |
| `data_size` | `size_t` | Length or extent of the data referenced by `data`. † |
| `width` | `@int` | Width of the WebP image. † |
| `height` | `@int` | Height of the WebP image. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPGetInfo ( const uint8_t * data , size_t data_size , int * width , int * height )
```

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPGetInfo`](../image.lm2#L68333):**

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

**C implementation:** [webp_dec.c:718](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-718)

Source: [webp_dec.c:715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-715) · [decode.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-43) · [LMX adapter: image.lm2:68319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68319) · [decode.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-53) · [LMX adapter: image.lm2:68319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68319)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_876e6ad063c417b6"></a>
## `WebPGetMuxVersion`

------------------------------------------------------------------------------

### Arguments

No arguments.

**LMX result type:** `int`.

```c
WEBP_EXTERN int WebPGetMuxVersion ( void )
```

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

Specify the WebP images and output filenames as command arguments. Example license — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

**Call shape [`WebPGetMuxVersion`](../image.lm2#L69796):**

```lm2
image\libwebp\WebPGetMuxVersion()
```

<details>
<summary>Details from the library documentation</summary>

Returns the version number of the mux library, packed in hexadecimal using
8bits for each of major/minor/revision. E.g: v2.5.7 is 0x020507.

</details>

**C implementation:** [muxinternal.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxinternal.c&lang=en#line-45)

Source: [mux.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-98) · [LMX adapter: image.lm2:69764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69764) · [mux.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-102) · [LMX adapter: image.lm2:69764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69764) · [webpmux.c:741](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fwebpmux.c&lang=en#line-741)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_bf53114ed94e0da4"></a>
## `WebPIAppend`

Copies and decodes the next available data. Returns VP8_STATUS_OK when the image is successfully decoded. Returns VP8_STATUS_SUSPENDED when more data is expected. Returns error in other cases.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `idec` | `@WebPIDecoder` | Incremental WebP decoder state. † |
| `data` | `const: @uint8_t` | Encoded WebP image data. † |
| `data_size` | `size_t` | Length or extent of the data referenced by `data`. † |

**LMX result type:** `VP8StatusCode`.

```c
WEBP_EXTERN VP8StatusCode WebPIAppend ( WebPIDecoder * idec , const uint8_t * data , size_t data_size )
```

**Native result:** `VP8StatusCode`.

**Call shape [`WebPIAppend`](../image.lm2#L68847):**

```lm2
image\libwebp\WebPIAppend(input_idec input_data input_data_size)
```

**C implementation:** [idec_dec.c:804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=en#line-804)

Source: [decode.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-330) · [LMX adapter: image.lm2:68836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68836) · [decode.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-333) · [LMX adapter: image.lm2:68836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68836)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_c2c085d0415ee669"></a>
## `WebPIDecGetRGB`

Returns the RGB/A image decoded so far. Returns NULL if output params are not initialized yet. The RGB/A output type corresponds to the colorspace specified during call to WebPINewDecoder() or WebPINewRGB(). *last_y is the index of last decoded row in raster scan order. Some pointers (*last_y, *width etc.) can be NULL if corresponding information is not needed. The values in these pointers are only valid on successful (non-NULL) return.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `idec` | `const: @WebPIDecoder` | Incremental WebP decoder state. † |
| `last_y` | `@int` | Receives the last row reached by the incremental decoder. † |
| `width` | `@int` | Width of the WebP image. † |
| `height` | `@int` | Height of the WebP image. † |
| `stride` | `@int` | Receives the byte distance between rows of the decoded RGB pixel buffer. † |

**LMX result type:** `@WEBP_NODISCARD_uint8_t`.

```c
WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPIDecGetRGB ( const WebPIDecoder * idec , int * last_y , int * width , int * height , int * stride )
```

**Native result:** `WEBP_NODISCARD uint8_t *`.

**Call shape [`WebPIDecGetRGB`](../image.lm2#L69466):**

```lm2
image\libwebp\WebPIDecGetRGB(input_idec input_last_y input_width input_height input_stride)
```

**C implementation:** [idec_dec.c:877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=en#line-877)

Source: [decode.h:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-344) · [LMX adapter: image.lm2:69452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69452) · [decode.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-351) · [LMX adapter: image.lm2:69452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69452)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_b2d698f8b40eca13"></a>
## `WebPIDecGetYUV`

Deprecated alpha-less version of WebPIDecGetYUVA(): it will ignore the alpha information (if present). Kept for backward compatibility.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `idec` | `const: @WebPIDecoder` | Incremental WebP decoder state. † |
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

**Native result:** `WEBP_NODISCARD WEBP_INLINE uint8_t *`.

**Call shape [`WebPIDecGetYUV`](../image.lm2#L69530):**

```lm2
image\libwebp\WebPIDecGetYUV(input_idec input_last_y input_u input_v input_width input_height input_stride input_uv_stride)
```

**Implementation in header:** [decode.h:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-365) · [LMX adapter: image.lm2:69513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69513)

Source: [decode.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-363) · [LMX adapter: image.lm2:69513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69513) · [decode.h:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-365) · [LMX adapter: image.lm2:69513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69513)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_40d124326ab6c82f"></a>
## `WebPIDecGetYUVA`

Same as above function to get a YUVA image. Returns pointer to the luma plane or NULL in case of error. If there is no alpha information the alpha pointer '*a' will be returned NULL.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `idec` | `const: @WebPIDecoder` | Incremental WebP decoder state. † |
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

**Native result:** `WEBP_NODISCARD uint8_t *`.

**Call shape [`WebPIDecGetYUVA`](../image.lm2#L69508):**

```lm2
image\libwebp\WebPIDecGetYUVA(input_idec input_last_y input_u input_v input_a input_width input_height input_stride input_uv_stride input_a_stride)
```

**C implementation:** [idec_dec.c:893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=en#line-893)

Source: [decode.h:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-355) · [LMX adapter: image.lm2:69489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69489) · [decode.h:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-358) · [LMX adapter: image.lm2:69489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69489)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_b7074d203398c28e"></a>
## `WebPIDecode`

Instantiate a new incremental decoder object with the requested configuration.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @uint8_t` | Encoded WebP image data. † |
| `data_size` | `size_t` | Length or extent of the data referenced by `data`. † |
| `config` | `@WebPDecoderConfig` | WebP decoder configuration and output description. † |

**LMX result type:** `@WEBP_NODISCARD_WebPIDecoder`.

```c
WEBP_NODISCARD WEBP_EXTERN WebPIDecoder * WebPIDecode ( const uint8_t * data , size_t data_size , WebPDecoderConfig * config )
```

**Native result:** `WEBP_NODISCARD WebPIDecoder *`.

**Call shape [`WebPIDecode`](../image.lm2#L68298):**

```lm2
image\libwebp\WebPIDecode(input_data input_data_size input_config)
```

<details>
<summary>Details from the library documentation</summary>

Instantiate a new incremental decoder object with the requested configuration. The bitstream can be passed using 'data' and 'data_size' parameter, in which case the features will be parsed and stored into config->input. Otherwise, 'data' can be NULL and no parsing will occur. Note that 'config' can be NULL too, in which case a default configuration is used. If 'config' is not NULL, it must outlive the WebPIDecoder object as some references to its fields will be used. No internal copy of 'config' is made. The return WebPIDecoder object must always be deleted calling WebPIDelete(). Returns NULL in case of error (and config->status will then reflect the error condition, if available).

</details>

**C implementation:** [idec_dec.c:665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=en#line-665)

Source: [decode.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-491) · [LMX adapter: image.lm2:68285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68285) · [decode.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-502) · [LMX adapter: image.lm2:68285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68285)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_3decc44ce71f3c18"></a>
## `WebPIDecodedArea`

Generic call to retrieve information about the displayable area. If non NULL, the left/right/width/height pointers are filled with the visible rectangular area so far. Returns NULL in case the incremental decoder object is in an invalid state. Otherwise returns the pointer to the internal representation. This structure is read-only, tied to WebPIDecoder's lifespan and should not be modified.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `idec` | `const: @WebPIDecoder` | Incremental WebP decoder state. † |
| `left` | `@int` | Receives the left pixel coordinate of the currently displayable rectangle. † |
| `top` | `@int` | Receives the top pixel coordinate of the currently displayable rectangle. † |
| `width` | `@int` | Width of the WebP image. † |
| `height` | `@int` | Height of the WebP image. † |

**LMX result type:** `@WEBP_NODISCARD_const_WebPDecBuffer`.

```c
WEBP_NODISCARD WEBP_EXTERN const WebPDecBuffer * WebPIDecodedArea ( const WebPIDecoder * idec , int * left , int * top , int * width , int * height )
```

**Native result:** `WEBP_NODISCARD const WebPDecBuffer *`.

**Call shape [`WebPIDecodedArea`](../image.lm2#L69484):**

```lm2
image\libwebp\WebPIDecodedArea(input_idec input_left input_top input_width input_height)
```

**C implementation:** [idec_dec.c:861](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=en#line-861)

Source: [decode.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-372) · [LMX adapter: image.lm2:69470](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69470) · [decode.h:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-378) · [LMX adapter: image.lm2:69470](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69470)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_bce7062b00b5902f"></a>
## `WebPIDelete`

Deletes the WebPIDecoder object and associated memory. Must always be called if WebPINewDecoder, WebPINewRGB or WebPINewYUV succeeded.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `idec` | `@WebPIDecoder` | Incremental WebP decoder state. † |

```c
WEBP_EXTERN void WebPIDelete ( WebPIDecoder * idec )
```

**Native result:** `void`.

**Call shape [`WebPIDelete`](../image.lm2#L70010):**

```lm2
image\libwebp\WebPIDelete(input_idec)
```

**C implementation:** [idec_dec.c:693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=en#line-693)

Source: [decode.h:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-326) · [LMX adapter: image.lm2:70004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70004) · [decode.h:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-328) · [LMX adapter: image.lm2:70004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70004)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_0c211d5c4434c924"></a>
## `WebPINewDecoder`

Creates a new incremental decoder with the supplied buffer parameter. This output_buffer can be passed NULL, in which case a default output buffer is used (with MODE_RGB). Otherwise, an internal reference to 'output_buffer' is kept, which means that the lifespan of 'output_buffer' must be larger than that of the returned WebPIDecoder object.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `output_buffer` | `@WebPDecBuffer` | Decoded WebP pixel-buffer descriptor. † |

**LMX result type:** `@WEBP_NODISCARD_WebPIDecoder`.

```c
WEBP_NODISCARD WEBP_EXTERN WebPIDecoder * WebPINewDecoder ( WebPDecBuffer * output_buffer )
```

**Native result:** `WEBP_NODISCARD WebPIDecoder *`.

**Call shape [`WebPINewDecoder`](../image.lm2#L69977):**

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

**C implementation:** [idec_dec.c:661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=en#line-661)

Source: [idec_dec.c:658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=en#line-658) · [decode.h:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-273) · [LMX adapter: image.lm2:69968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69968) · [decode.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-285) · [LMX adapter: image.lm2:69968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69968)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_7ff7f15c485b24fd"></a>
## `WebPINewRGB`

This function allocates and initializes an incremental-decoder object, which will output the RGB/A samples specified by 'csp' into a preallocated buffer 'output_buffer'.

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

**Native result:** `WEBP_NODISCARD WebPIDecoder *`.

**Call shape [`WebPINewRGB`](../image.lm2#L68062):**

```lm2
image\libwebp\WebPINewRGB(input_csp input_output_buffer input_output_buffer_size input_output_stride)
```

<details>
<summary>Details from the library documentation</summary>

This function allocates and initializes an incremental-decoder object, which will output the RGB/A samples specified by 'csp' into a preallocated buffer 'output_buffer'. The size of this buffer is at least 'output_buffer_size' and the stride (distance in bytes between two scanlines) is specified by 'output_stride'. Additionally, output_buffer can be passed NULL in which case the output buffer will be allocated automatically when the decoding starts. The colorspace 'csp' is taken into account for allocating this buffer. All other parameters are ignored. Returns NULL if the allocation failed, or if some parameters are invalid.

------------------------------------------------------------------------------
Wrapper toward WebPINewDecoder

</details>

**C implementation:** [idec_dec.c:715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=en#line-715)

Source: [idec_dec.c:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=en#line-712) · [decode.h:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-288) · [LMX adapter: image.lm2:68046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68046) · [decode.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-298) · [LMX adapter: image.lm2:68046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68046)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_0059a7469d5b820e"></a>
## `WebPINewYUV`

Deprecated version of the above, without the alpha plane. Kept for backward compatibility.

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

**Native result:** `WEBP_NODISCARD WebPIDecoder *`.

**Call shape [`WebPINewYUV`](../image.lm2#L69760):**

```lm2
image\libwebp\WebPINewYUV(input_luma input_luma_size input_luma_stride input_u input_u_size input_u_stride input_v input_v_size input_v_stride)
```

**C implementation:** [idec_dec.c:782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=en#line-782)

Source: [decode.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-319) · [LMX adapter: image.lm2:69738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69738) · [decode.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-321) · [LMX adapter: image.lm2:69738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69738)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_2cee5b557c32f941"></a>
## `WebPINewYUVA`

This function allocates and initializes an incremental-decoder object, which will output the raw luma/chroma samples into a preallocated planes if supplied. The luma plane is specified by its pointer 'luma', its size 'luma_size' and its stride 'luma_stride'. Similarly, the chroma-u plane is specified by the 'u', 'u_size' and 'u_stride' parameters, and the chroma-v plane by 'v' and 'v_size'.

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

**Native result:** `WEBP_NODISCARD WebPIDecoder *`.

**Call shape [`WebPINewYUVA`](../image.lm2#L69733):**

```lm2
image\libwebp\WebPINewYUVA(input_luma input_luma_size input_luma_stride input_u input_u_size input_u_stride input_v input_v_size input_v_stride input_a input_a_size input_a_stride)
```

<details>
<summary>Details from the library documentation</summary>

This function allocates and initializes an incremental-decoder object, which will output the raw luma/chroma samples into a preallocated planes if supplied. The luma plane is specified by its pointer 'luma', its size 'luma_size' and its stride 'luma_stride'. Similarly, the chroma-u plane is specified by the 'u', 'u_size' and 'u_stride' parameters, and the chroma-v plane by 'v' and 'v_size'.

And same for the alpha-plane. The 'a' pointer can be pass NULL in case one is not interested in the transparency plane. Conversely, 'luma' can be passed NULL if no preallocated planes are supplied.

In this case, the output buffer will be automatically allocated (using MODE_YUVA) when decoding starts. All parameters are then ignored. Returns NULL if the allocation failed or if a parameter is invalid.

</details>

**C implementation:** [idec_dec.c:739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=en#line-739)

Source: [decode.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-302) · [LMX adapter: image.lm2:69703](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69703) · [decode.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-313) · [LMX adapter: image.lm2:69703](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69703)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_ef922be3d8759220"></a>
## `WebPIUpdate`

A variant of the above function to be used when data buffer contains partial data from the beginning. In this case data buffer is not copied to the internal memory. Note that the value of the 'data' pointer can change between calls to WebPIUpdate, for instance when the data buffer is resized to fit larger data.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `idec` | `@WebPIDecoder` | Incremental WebP decoder state. † |
| `data` | `const: @uint8_t` | Encoded WebP image data. † |
| `data_size` | `size_t` | Length or extent of the data referenced by `data`. † |

**LMX result type:** `VP8StatusCode`.

```c
WEBP_EXTERN VP8StatusCode WebPIUpdate ( WebPIDecoder * idec , const uint8_t * data , size_t data_size )
```

**Native result:** `VP8StatusCode`.

**Call shape [`WebPIUpdate`](../image.lm2#L68857):**

```lm2
image\libwebp\WebPIUpdate(input_idec input_data input_data_size)
```

**C implementation:** [idec_dec.c:825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=en#line-825)

Source: [decode.h:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-336) · [LMX adapter: image.lm2:68836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68836) · [decode.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-341) · [LMX adapter: image.lm2:68836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68836)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_1b850d7d394cb499"></a>
## `WebPInitDecBuffer`

Initialize the structure as empty. Must be called before any other use. Returns false in case of version mismatch

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@WebPDecBuffer` | Decoded WebP pixel-buffer descriptor. † |

**LMX result type:** `WEBP_NODISCARD_WEBP_INLINE_int`.

```c
WEBP_NODISCARD static WEBP_INLINE int WebPInitDecBuffer ( WebPDecBuffer * buffer )
```

**Native result:** `WEBP_NODISCARD WEBP_INLINE int`.

**Call shape [`WebPInitDecBuffer`](../image.lm2#L69954):**

```lm2
image\libwebp\WebPInitDecBuffer(input_buffer)
```

**Implementation in header:** [decode.h:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-224) · [LMX adapter: image.lm2:69947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69947)

Source: [decode.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-222) · [LMX adapter: image.lm2:69947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69947) · [decode.h:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-224) · [LMX adapter: image.lm2:69947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69947)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_75c532d2ee127464"></a>
## `WebPInitDecBufferInternal`

Internal, version-checked, entry point

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@WebPDecBuffer` | Decoded WebP pixel-buffer descriptor. † |
| `arg2` | `int` | Caller ABI version checked against the linked WebP library. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPInitDecBufferInternal ( WebPDecBuffer * , int )
```

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPInitDecBufferInternal`](../image.lm2#L68818):**

```lm2
image\libwebp\WebPInitDecBufferInternal(input_arg1 input_arg2)
```

<details>
<summary>Details from the library documentation</summary>

------------------------------------------------------------------------------
constructors / destructors

</details>

**C implementation:** [buffer_dec.c:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fbuffer_dec.c&lang=en#line-233)

Source: [buffer_dec.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fbuffer_dec.c&lang=en#line-230) · [decode.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-219) · [LMX adapter: image.lm2:68810](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68810) · [decode.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-220) · [LMX adapter: image.lm2:68810](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68810) · [buffer_dec.c:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fbuffer_dec.c&lang=en#line-233)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_f5a5d54ac7373102"></a>
## `WebPInitDecoderConfig`

Initialize the configuration as empty. This function must always be called first, unless WebPGetFeatures() is to be called. Returns false in case of mismatched version.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `@WebPDecoderConfig` | WebP decoder configuration and output description. † |

**LMX result type:** `WEBP_NODISCARD_WEBP_INLINE_int`.

```c
WEBP_NODISCARD static WEBP_INLINE int WebPInitDecoderConfig ( WebPDecoderConfig * config )
```

**Native result:** `WEBP_NODISCARD WEBP_INLINE int`.

**Call shape [`WebPInitDecoderConfig`](../image.lm2#L69989):**

```lm2
image\libwebp\WebPInitDecoderConfig(input_config)
```

**Implementation in header:** [decode.h:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-481) · [LMX adapter: image.lm2:69982](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69982)

Source: [decode.h:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-478) · [LMX adapter: image.lm2:69982](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69982) · [decode.h:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-481) · [LMX adapter: image.lm2:69982](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69982)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_a70d581cb47c50cf"></a>
## `WebPInitDecoderConfigInternal`

Internal, version-checked, entry point

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@WebPDecoderConfig` | WebP decoder configuration and output description. † |
| `arg2` | `int` | Caller ABI version checked against the linked WebP library. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPInitDecoderConfigInternal ( WebPDecoderConfig * , int )
```

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPInitDecoderConfigInternal`](../image.lm2#L68831):**

```lm2
image\libwebp\WebPInitDecoderConfigInternal(input_arg1 input_arg2)
```

<details>
<summary>Details from the library documentation</summary>

------------------------------------------------------------------------------
Advance decoding API

</details>

**C implementation:** [webp_dec.c:739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-739)

Source: [webp_dec.c:736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-736) · [decode.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-474) · [LMX adapter: image.lm2:68823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68823) · [decode.h:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-475) · [LMX adapter: image.lm2:68823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68823) · [webp_dec.c:739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-739)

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

**Call shape [`WebPIsAlphaMode`](../image.lm2#L67552):**

```lm2
image\libwebp\WebPIsAlphaMode(input_mode)
```

**Implementation in header:** [decode.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-171) · [LMX adapter: image.lm2:67547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67547)

Source: [decode.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-171) · [LMX adapter: image.lm2:67547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67547)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_488d43f9ec949f60"></a>
## `WebPIsPremultipliedMode`

Some useful macros:

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mode` | `WEBP_CSP_MODE` | Colour mode tested for alpha support, premultiplied components or RGB representation. † |

**LMX result type:** `int`.

```c
static WEBP_INLINE int WebPIsPremultipliedMode ( WEBP_CSP_MODE mode )
```

**Native result:** `WEBP_INLINE int`.

**Call shape [`WebPIsPremultipliedMode`](../image.lm2#L67558):**

```lm2
image\libwebp\WebPIsPremultipliedMode(input_mode)
```

**Implementation in header:** [decode.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-166) · [LMX adapter: image.lm2:67547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67547)

Source: [decode.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-165) · [LMX adapter: image.lm2:67547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67547) · [decode.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-166) · [LMX adapter: image.lm2:67547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67547)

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

**Call shape [`WebPIsRGBMode`](../image.lm2#L67563):**

```lm2
image\libwebp\WebPIsRGBMode(input_mode)
```

**Implementation in header:** [decode.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-177) · [LMX adapter: image.lm2:67547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67547)

Source: [decode.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-177) · [LMX adapter: image.lm2:67547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67547)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_07bd0548b060a900"></a>
## `WebPMalloc`

Allocates 'size' bytes of memory. Returns NULL upon error. Memory must be deallocated by calling WebPFree(). This function is made available by the core 'libwebp' library.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `size` | `size_t` | Number of bytes to allocate for a buffer later released with WebPFree. † |

**LMX result type:** `@WEBP_NODISCARD_void`.

```c
WEBP_NODISCARD WEBP_EXTERN void * WebPMalloc ( size_t size )
```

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

Example license — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

**Call shape [`WebPMalloc`](../image.lm2#L70217):**

```lm2
image\libwebp\WebPMalloc(input_size)
```

<details>
<summary>Details from the library documentation</summary>

Public API functions.

</details>

**C implementation:** [utils.c:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Futils%2Futils.c&lang=en#line-226)

Source: [utils.c:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Futils%2Futils.c&lang=en#line-224) · [types.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Ftypes.h&lang=en#line-81) · [LMX adapter: image.lm2:70210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70210) · [types.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Ftypes.h&lang=en#line-84) · [LMX adapter: image.lm2:70210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70210) · [example_util.c:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fexample_util.c&lang=en#line-106)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_338aa5b20e2e9a84"></a>
## `WebPMemoryWrite`

The custom writer to be used with WebPMemoryWriter as custom_ptr. Upon completion, writer.mem and writer.size will hold the coded data. writer.mem must be freed by calling WebPMemoryWriterClear.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @uint8_t` | Next block of encoded WebP bytes to append to the memory writer. † |
| `data_size` | `size_t` | Length or extent of the data referenced by `data`. † |
| `picture` | `const: @WebPPicture` | WebP image picture descriptor used by the encoder. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPMemoryWrite ( const uint8_t * data , size_t data_size , const WebPPicture * picture )
```

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPMemoryWrite`](../image.lm2#L68314):**

```lm2
image\libwebp\WebPMemoryWrite(input_data input_data_size input_picture)
```

**C implementation:** [picture_enc.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-197)

Source: [encode.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-261) · [LMX adapter: image.lm2:68303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68303) · [encode.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-264) · [LMX adapter: image.lm2:68303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68303)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_112432d11545be18"></a>
## `WebPMemoryWriterClear`

The following must be called to deallocate writer->mem memory. The 'writer' object itself is not deallocated.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@WebPMemoryWriter` | Memory-writer state containing the accumulated encoded buffer, its size and capacity. † |

```c
WEBP_EXTERN void WebPMemoryWriterClear ( WebPMemoryWriter * writer )
```

**Native result:** `void`.

**Call shape [`WebPMemoryWriterClear`](../image.lm2#L70048):**

```lm2
image\libwebp\WebPMemoryWriterClear(input_writer)
```

**C implementation:** [picture_enc.c:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-229)

Source: [encode.h:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-258) · [LMX adapter: image.lm2:70042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70042) · [encode.h:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-260) · [LMX adapter: image.lm2:70042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70042)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_d1f8d903f7ae051a"></a>
## `WebPMemoryWriterInit`

The following must be called first before any use.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@WebPMemoryWriter` | Memory-writer state containing the accumulated encoded buffer, its size and capacity. † |

```c
WEBP_EXTERN void WebPMemoryWriterInit ( WebPMemoryWriter * writer )
```

**Native result:** `void`.

**Call shape [`WebPMemoryWriterInit`](../image.lm2#L70055):**

```lm2
image\libwebp\WebPMemoryWriterInit(input_writer)
```

<details>
<summary>Details from the library documentation</summary>

------------------------------------------------------------------------------
WebPMemoryWriter: Write-to-memory

</details>

**C implementation:** [picture_enc.c:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-191)

Source: [picture_enc.c:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-188) · [encode.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-255) · [LMX adapter: image.lm2:70042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70042) · [encode.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-256) · [LMX adapter: image.lm2:70042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70042)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_92cd8b0256c94397"></a>
## `WebPMuxAssemble`

Assembles all chunks in WebP RIFF format and returns in 'assembled_data'. This function also validates the mux object.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mux` | `@WebPMux` | (in/out) object whose chunks are to be assembled |
| `assembled_data` | `@WebPData` | (out) assembled WebP data |

**LMX result type:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPMuxAssemble ( WebPMux * mux , WebPData * assembled_data )
```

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

**Call shape [`WebPMuxAssemble`](../image.lm2#L68930):**

```lm2
image\libwebp\WebPMuxAssemble(input_mux input_assembled_data)
```

<details>
<summary>Details from the library documentation</summary>

Assembles all chunks in WebP RIFF format and returns in 'assembled_data'. This function also validates the mux object.

Note: The content of 'assembled_data' will be ignored and overwritten. Also, the content of 'assembled_data' is allocated using WebPMalloc(), and NOT owned by the 'mux' object. It MUST be deallocated by the caller by calling WebPDataClear(). It's always safe to call WebPDataClear() upon return, even in case of error. Parameters: mux - (in/out) object whose chunks are to be assembled assembled_data - (out) assembled WebP data

</details>

**C implementation:** [muxedit.c:610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-610)

Source: [mux.h:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-386) · [LMX adapter: image.lm2:68917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68917) · [mux.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-401) · [LMX adapter: image.lm2:68917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68917) · [webpmux.c:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fwebpmux.c&lang=en#line-434) · [mux.h:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-395) · [LMX adapter: image.lm2:68917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68917) · [mux.h:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-394) · [LMX adapter: image.lm2:68917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68917)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_4e495e7a65bdb14b"></a>
## `WebPMuxCreate`

Creates a mux object from raw data given in WebP RIFF format. Parameters: bitstream - (in) the bitstream data in WebP RIFF format copy_data - (in) value 1 indicates given data WILL be copied to the mux object and value 0 indicates data will NOT be copied. If the data is not copied, it must exist for the lifetime of the mux object.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bitstream` | `const: @WebPData` | (in) the bitstream data in WebP RIFF format |
| `copy_data` | `int` | (in) value 1 indicates given data WILL be copied to the mux object and value 0 indicates data will NOT be copied. If the data is not copied, it must exist for the lifetime of the mux object. |

**LMX result type:** `@WEBP_NODISCARD_WEBP_INLINE_WebPMux`.

```c
WEBP_NODISCARD static WEBP_INLINE WebPMux * WebPMuxCreate ( const WebPData * bitstream , int copy_data )
```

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

**Call shape [`WebPMuxCreate`](../image.lm2#L69295):**

```lm2
image\libwebp\WebPMuxCreate(input_bitstream input_copy_data)
```

**Implementation in header:** [mux.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-140) · [LMX adapter: image.lm2:69282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69282)

Source: [mux.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-130) · [LMX adapter: image.lm2:69282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69282) · [mux.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-140) · [LMX adapter: image.lm2:69282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69282) · [webpmux.c:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fwebpmux.c&lang=en#line-403) · [mux.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-132) · [LMX adapter: image.lm2:69282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69282) · [mux.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-133) · [LMX adapter: image.lm2:69282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69282)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_c67f2c99f5ae8dc2"></a>
## `WebPMuxCreateInternal`

------------------------------------------------------------------------------ Create a mux object from WebP-RIFF data.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @WebPData` | WebP byte-buffer descriptor containing data and its length. † |
| `arg2` | `int` | Nonzero copies the supplied WebP data, while zero allows the mux object to reference it. † |
| `arg3` | `int` | Caller ABI version checked against the linked WebP library. † |

**LMX result type:** `@WEBP_NODISCARD_WebPMux`.

```c
WEBP_NODISCARD WEBP_EXTERN WebPMux * WebPMuxCreateInternal ( const WebPData * , int , int )
```

**Native result:** `WEBP_NODISCARD WebPMux *`.

**Call shape [`WebPMuxCreateInternal`](../image.lm2#L69310):**

```lm2
image\libwebp\WebPMuxCreateInternal(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [muxread.c:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=en#line-187)

Source: [muxread.c:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=en#line-184) · [mux.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-127) · [LMX adapter: image.lm2:69300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69300) · [muxread.c:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=en#line-187)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_4ae08005508cae8b"></a>
## `WebPMuxDelete`

Deletes the mux object. Parameters: mux - (in/out) object to be deleted

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mux` | `@WebPMux` | (in/out) object to be deleted |

```c
WEBP_EXTERN void WebPMuxDelete ( WebPMux * mux )
```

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

Specify the WebP images and output filenames as command arguments. Example license — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

**Call shape [`WebPMuxDelete`](../image.lm2#L70065):**

```lm2
image\libwebp\WebPMuxDelete(input_mux)
```

**C implementation:** [muxedit.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-65)

Source: [mux.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-118) · [LMX adapter: image.lm2:70060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70060) · [mux.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-121) · [LMX adapter: image.lm2:70060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70060) · [webpmux.c:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fwebpmux.c&lang=en#line-478) · [mux.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-120) · [LMX adapter: image.lm2:70060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70060)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_7b617a39a3d0712a"></a>
## `WebPMuxDeleteChunk`

Deletes the chunk with the given 'fourcc' from the mux object. Parameters: mux - (in/out) object from which the chunk is to be deleted fourcc - (in) a character array containing the fourcc of the chunk; e.g., "ICCP", "XMP ", "EXIF" etc.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mux` | `@WebPMux` | (in/out) object from which the chunk is to be deleted |
| `fourcc` | `const: @[]char` | (in) a character array containing the fourcc of the chunk; e.g., "ICCP", "XMP ", "EXIF" etc. |

**LMX result type:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPMuxDeleteChunk ( WebPMux * mux , const char fourcc [ 4 ] )
```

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

**Call shape [`WebPMuxDeleteChunk`](../image.lm2#L68875):**

```lm2
image\libwebp\WebPMuxDeleteChunk(input_mux input_fourcc)
```

<details>
<summary>Details from the library documentation</summary>

------------------------------------------------------------------------------
Delete API(s).

</details>

**C implementation:** [muxedit.c:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-386)

Source: [muxedit.c:383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-383) · [mux.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-188) · [LMX adapter: image.lm2:68862](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68862) · [mux.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-198) · [LMX adapter: image.lm2:68862](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68862) · [webpmux.c:1213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fwebpmux.c&lang=en#line-1213) · [mux.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-191) · [LMX adapter: image.lm2:68862](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68862) · [mux.h:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-190) · [LMX adapter: image.lm2:68862](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68862)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_b1f340c9d7d08b34"></a>
## `WebPMuxDeleteFrame`

Deletes a frame from the mux object. nth=0 has a special meaning - last position. Parameters: mux - (in/out) object from which a frame is to be deleted nth - (in) The position from which the frame is to be deleted

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mux` | `@WebPMux` | (in/out) object from which a frame is to be deleted |
| `nth` | `uint32_t` | (in) The position from which the frame is to be deleted |

**LMX result type:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPMuxDeleteFrame ( WebPMux * mux , uint32_t nth )
```

**Result:** WEBP_MUX_INVALID_ARGUMENT - if mux is NULL.
WEBP_MUX_NOT_FOUND - If there are less than nth frames in the mux object
before deletion.
WEBP_MUX_OK - on success.

**Call shape [`WebPMuxDeleteFrame`](../image.lm2#L69004):**

```lm2
image\libwebp\WebPMuxDeleteFrame(input_mux input_nth)
```

**C implementation:** [muxedit.c:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-391)

Source: [mux.h:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-275) · [LMX adapter: image.lm2:68993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68993) · [mux.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-285) · [LMX adapter: image.lm2:68993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68993) · [mux.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-278) · [LMX adapter: image.lm2:68993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68993) · [mux.h:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-279) · [LMX adapter: image.lm2:68993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68993)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_0d295b5817b0c8a5"></a>
## `WebPMuxGetAnimationParams`

Gets the animation parameters from the mux object. Parameters: mux - (in) object from which the animation parameters to be fetched params - (out) animation parameters extracted from the ANIM chunk

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mux` | `const: @WebPMux` | (in) object from which the animation parameters to be fetched |
| `params` | `@WebPMuxAnimParams` | (out) animation parameters extracted from the ANIM chunk |

**LMX result type:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPMuxGetAnimationParams ( const WebPMux * mux , WebPMuxAnimParams * params )
```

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

**Call shape [`WebPMuxGetAnimationParams`](../image.lm2#L69585):**

```lm2
image\libwebp\WebPMuxGetAnimationParams(input_mux input_params)
```

**C implementation:** [muxread.c:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=en#line-515)

Source: [mux.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-312) · [LMX adapter: image.lm2:69574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69574) · [mux.h:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-320) · [LMX adapter: image.lm2:69574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69574) · [webpmux.c:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fwebpmux.c&lang=en#line-223) · [mux.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-314) · [LMX adapter: image.lm2:69574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69574) · [mux.h:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-315) · [LMX adapter: image.lm2:69574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69574)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_2e8cb8d63b3f2d90"></a>
## `WebPMuxGetCanvasSize`

Gets the canvas size from the mux object.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mux` | `const: @WebPMux` | (in) object from which the canvas size is to be fetched |
| `width` | `@int` | (out) canvas width |
| `height` | `@int` | (out) canvas height |

**LMX result type:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPMuxGetCanvasSize ( const WebPMux * mux , int * width , int * height )
```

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

**Call shape [`WebPMuxGetCanvasSize`](../image.lm2#L69603):**

```lm2
image\libwebp\WebPMuxGetCanvasSize(input_mux input_width input_height)
```

<details>
<summary>Details from the library documentation</summary>

Gets the canvas size from the mux object.

Note: This method assumes that the VP8X chunk, if present, is up-to-date. That is, the mux object hasn't been modified since the last call to WebPMuxAssemble() or WebPMuxCreate(). Parameters: mux - (in) object from which the canvas size is to be fetched width - (out) canvas width height - (out) canvas height

</details>

**C implementation:** [muxread.c:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=en#line-374)

Source: [mux.h:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-344) · [LMX adapter: image.lm2:69590](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69590) · [mux.h:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-356) · [LMX adapter: image.lm2:69590](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69590) · [webpmux.c:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fwebpmux.c&lang=en#line-196) · [mux.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-351) · [LMX adapter: image.lm2:69590](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69590) · [mux.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-349) · [LMX adapter: image.lm2:69590](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69590) · [mux.h:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-350) · [LMX adapter: image.lm2:69590](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69590)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_52e3cd93051553c8"></a>
## `WebPMuxGetChunk`

Gets a reference to the data of the chunk with id 'fourcc' in the mux object. The caller should NOT free the returned data. Parameters: mux - (in) object from which the chunk data is to be fetched fourcc - (in) a character array containing the fourcc of the chunk; e.g., "ICCP", "XMP ", "EXIF" etc. chunk_data - (out) returned chunk data

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mux` | `const: @WebPMux` | (in) object from which the chunk data is to be fetched |
| `fourcc` | `const: @[]char` | (in) a character array containing the fourcc of the chunk; e.g., "ICCP", "XMP ", "EXIF" etc. |
| `chunk_data` | `@WebPData` | (out) returned chunk data |

**LMX result type:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPMuxGetChunk ( const WebPMux * mux , const char fourcc [ 4 ] , WebPData * chunk_data )
```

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

**Call shape [`WebPMuxGetChunk`](../image.lm2#L69569):**

```lm2
image\libwebp\WebPMuxGetChunk(input_mux input_fourcc input_chunk_data)
```

**C implementation:** [muxread.c:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=en#line-437)

Source: [mux.h:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-173) · [LMX adapter: image.lm2:69553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69553) · [mux.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-185) · [LMX adapter: image.lm2:69553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69553) · [webpmux.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fwebpmux.c&lang=en#line-270) · [mux.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-179) · [LMX adapter: image.lm2:69553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69553) · [mux.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-177) · [LMX adapter: image.lm2:69553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69553) · [mux.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-176) · [LMX adapter: image.lm2:69553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69553)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_8f8c59b620975263"></a>
## `WebPMuxGetFeatures`

Gets the feature flags from the mux object.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mux` | `const: @WebPMux` | (in) object from which the features are to be fetched |
| `flags` | `@uint32_t` | (out) the flags specifying which features are present in the mux object. This will be an OR of various flag values. Enum 'WebPFeatureFlags' can be used to test individual flag values. |

**LMX result type:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPMuxGetFeatures ( const WebPMux * mux , uint32_t * flags )
```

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

**Call shape [`WebPMuxGetFeatures`](../image.lm2#L69622):**

```lm2
image\libwebp\WebPMuxGetFeatures(input_mux input_flags)
```

<details>
<summary>Details from the library documentation</summary>

Gets the feature flags from the mux object.

Note: This method assumes that the VP8X chunk, if present, is up-to-date. That is, the mux object hasn't been modified since the last call to WebPMuxAssemble() or WebPMuxCreate(). Parameters: mux - (in) object from which the features are to be fetched flags - (out) the flags specifying which features are present in the mux object. This will be an OR of various flag values. Enum 'WebPFeatureFlags' can be used to test individual flag values.

</details>

**C implementation:** [muxread.c:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=en#line-381)

Source: [mux.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-359) · [LMX adapter: image.lm2:69608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69608) · [mux.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-372) · [LMX adapter: image.lm2:69608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69608) · [webpmux.c:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fwebpmux.c&lang=en#line-200) · [mux.h:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-365) · [LMX adapter: image.lm2:69608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69608) · [mux.h:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-364) · [LMX adapter: image.lm2:69608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69608)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_546caf516e3a1cb7"></a>
## `WebPMuxGetFrame`

Gets the nth frame from the mux object. The content of 'frame->bitstream' is allocated using WebPMalloc(), and NOT owned by the 'mux' object. It MUST be deallocated by the caller by calling WebPDataClear(). nth=0 has a special meaning - last position. Parameters: mux - (in) object from which the info is to be fetched nth - (in) index of the frame in the mux object frame - (out) data of the returned frame

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mux` | `const: @WebPMux` | (in) object from which the info is to be fetched |
| `nth` | `uint32_t` | (in) index of the frame in the mux object |
| `frame` | `@WebPMuxFrameInfo` | (out) data of the returned frame |

**LMX result type:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPMuxGetFrame ( const WebPMux * mux , uint32_t nth , WebPMuxFrameInfo * frame )
```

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

**Call shape [`WebPMuxGetFrame`](../image.lm2#L69643):**

```lm2
image\libwebp\WebPMuxGetFrame(input_mux input_nth input_frame)
```

**C implementation:** [muxread.c:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=en#line-494)

Source: [mux.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-257) · [LMX adapter: image.lm2:69627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69627) · [mux.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-272) · [LMX adapter: image.lm2:69627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69627) · [webpmux.c:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fwebpmux.c&lang=en#line-239) · [mux.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-265) · [LMX adapter: image.lm2:69627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69627) · [mux.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-263) · [LMX adapter: image.lm2:69627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69627) · [mux.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-264) · [LMX adapter: image.lm2:69627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69627)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_98e2050dd796478f"></a>
## `WebPMuxNew`

Creates an empty mux object.

### Arguments

No arguments.

**LMX result type:** `@WEBP_NODISCARD_WEBP_INLINE_WebPMux`.

```c
WEBP_NODISCARD static WEBP_INLINE WebPMux * WebPMuxNew ( void )
```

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

**Call shape [`WebPMuxNew`](../image.lm2#L69806):**

```lm2
image\libwebp\WebPMuxNew()
```

**Implementation in header:** [mux.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-114) · [LMX adapter: image.lm2:69799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69799)

Source: [mux.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-110) · [LMX adapter: image.lm2:69799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69799) · [mux.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-114) · [LMX adapter: image.lm2:69799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69799) · [webpmux.c:445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fwebpmux.c&lang=en#line-445)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_553417cff9b70485"></a>
## `WebPMuxNumChunks`

Gets number of chunks with the given 'id' in the mux object. Parameters: mux - (in) object from which the info is to be fetched id - (in) chunk id specifying the type of chunk num_elements - (out) number of chunks with the given chunk id

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mux` | `const: @WebPMux` | (in) object from which the info is to be fetched |
| `id` | `WebPChunkId` | (in) chunk id specifying the type of chunk |
| `num_elements` | `@int` | (out) number of chunks with the given chunk id |

**LMX result type:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPMuxNumChunks ( const WebPMux * mux , WebPChunkId id , int * num_elements )
```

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

**Call shape [`WebPMuxNumChunks`](../image.lm2#L69548):**

```lm2
image\libwebp\WebPMuxNumChunks(input_mux input_id input_num_elements)
```

**C implementation:** [muxread.c:553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=en#line-553)

Source: [mux.h:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-375) · [LMX adapter: image.lm2:69535](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69535) · [mux.h:383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-383) · [LMX adapter: image.lm2:69535](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69535) · [webpmux.c:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fwebpmux.c&lang=en#line-228) · [mux.h:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-378) · [LMX adapter: image.lm2:69535](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69535) · [mux.h:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-377) · [LMX adapter: image.lm2:69535](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69535) · [mux.h:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-379) · [LMX adapter: image.lm2:69535](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69535)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_b86c576fa2d14c62"></a>
## `WebPMuxPushFrame`

Adds a frame at the end of the mux object.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mux` | `@WebPMux` | (in/out) object to which the frame is to be added |
| `frame` | `const: @WebPMuxFrameInfo` | (in) frame data. |
| `copy_data` | `int` | (in) value 1 indicates given data WILL be copied to the mux object and value 0 indicates data will NOT be copied. If the data is not copied, it must exist until a call to WebPMuxAssemble() is made. |

**LMX result type:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPMuxPushFrame ( WebPMux * mux , const WebPMuxFrameInfo * frame , int copy_data )
```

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

**Call shape [`WebPMuxPushFrame`](../image.lm2#L68988):**

```lm2
image\libwebp\WebPMuxPushFrame(input_mux input_frame input_copy_data)
```

<details>
<summary>Details from the library documentation</summary>

Adds a frame at the end of the mux object. Notes: (1) frame.id should be WEBP_CHUNK_ANMF (2) For setting a non-animated image, use WebPMuxSetImage() instead. (3) Type of frame being pushed must be same as the frames in mux. (4) As WebP only supports even offsets, any odd offset will be snapped to an even location using: offset &= ~1 Parameters: mux - (in/out) object to which the frame is to be added frame - (in) frame data. copy_data - (in) value 1 indicates given data WILL be copied to the mux object and value 0 indicates data will NOT be copied. If the data is not copied, it must exist until a call to WebPMuxAssemble() is made.

</details>

**C implementation:** [muxedit.c:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-275)

Source: [mux.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-236) · [LMX adapter: image.lm2:68972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68972) · [mux.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-254) · [LMX adapter: image.lm2:68972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68972) · [webpmux.c:1031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fwebpmux.c&lang=en#line-1031) · [mux.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-245) · [LMX adapter: image.lm2:68972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68972) · [mux.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-244) · [LMX adapter: image.lm2:68972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68972) · [mux.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-243) · [LMX adapter: image.lm2:68972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68972)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_e2f8107d9aa69ed5"></a>
## `WebPMuxSetAnimationParams`

Sets the animation parameters in the mux object. Any existing ANIM chunks will be removed. Parameters: mux - (in/out) object in which ANIM chunk is to be set/added params - (in) animation parameters.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mux` | `@WebPMux` | (in/out) object in which ANIM chunk is to be set/added |
| `params` | `const: @WebPMuxAnimParams` | (in) animation parameters. |

**LMX result type:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPMuxSetAnimationParams ( WebPMux * mux , const WebPMuxAnimParams * params )
```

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

**Call shape [`WebPMuxSetAnimationParams`](../image.lm2#L68967):**

```lm2
image\libwebp\WebPMuxSetAnimationParams(input_mux input_params)
```

**C implementation:** [muxedit.c:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-336)

Source: [mux.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-300) · [LMX adapter: image.lm2:68956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68956) · [mux.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-309) · [LMX adapter: image.lm2:68956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68956) · [webpmux.c:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fwebpmux.c&lang=en#line-455) · [mux.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-303) · [LMX adapter: image.lm2:68956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68956) · [mux.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-304) · [LMX adapter: image.lm2:68956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68956)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_71108fe4dc023c97"></a>
## `WebPMuxSetCanvasSize`

------------------------------------------------------------------------------ Misc Utilities.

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

**Result:** WEBP_MUX_INVALID_ARGUMENT - if mux is NULL; or
width or height are invalid or out of bounds
WEBP_MUX_OK - on success.

**Call shape [`WebPMuxSetCanvasSize`](../image.lm2#L68912):**

```lm2
image\libwebp\WebPMuxSetCanvasSize(input_mux input_width input_height)
```

<a id="worked-capi_71108fe4dc023c97"></a>
**LMX example · `WebPMuxSetCanvasSize`**

Collect the inputs of `WebPMuxSetCanvasSize` in one method description.

```lm2
ReadWebPMuxSetCanvasSize:
    @image\libwebp\WebPMux: mux
    int: width height
    return: image\libwebp\WebPMuxError
    run:
        return: image\libwebp\WebPMuxSetCanvasSize(mux width height)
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

**C implementation:** [muxedit.c:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-357)

Source: [mux.h:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-323) · [LMX adapter: image.lm2:68901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68901) · [mux.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-341) · [LMX adapter: image.lm2:68901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68901) · [mux.h:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-336) · [LMX adapter: image.lm2:68901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68901) · [mux.h:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-334) · [LMX adapter: image.lm2:68901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68901) · [mux.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-335) · [LMX adapter: image.lm2:68901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68901)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_55e09cd02e043d3a"></a>
## `WebPMuxSetChunk`

------------------------------------------------------------------------------ Non-image chunks.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mux` | `@WebPMux` | (in/out) object to which the chunk is to be added |
| `fourcc` | `const: @[]char` | (in) a character array containing the fourcc of the given chunk; e.g., "ICCP", "XMP ", "EXIF" etc. |
| `chunk_data` | `const: @WebPData` | (in) the chunk data to be added |
| `copy_data` | `int` | (in) value 1 indicates given data WILL be copied to the mux object and value 0 indicates data will NOT be copied. If the data is not copied, it must exist until a call to WebPMuxAssemble() is made. |

**LMX result type:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPMuxSetChunk ( WebPMux * mux , const char fourcc [ 4 ] , const WebPData * chunk_data , int copy_data )
```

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

**Call shape [`WebPMuxSetChunk`](../image.lm2#L68896):**

```lm2
image\libwebp\WebPMuxSetChunk(input_mux input_fourcc input_chunk_data input_copy_data)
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

**C implementation:** [muxedit.c:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-189)

Source: [muxedit.c:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-186) · [mux.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-145) · [LMX adapter: image.lm2:68880](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68880) · [mux.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-169) · [LMX adapter: image.lm2:68880](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68880) · [webpmux.c:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fwebpmux.c&lang=en#line-468) · [mux.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-159) · [LMX adapter: image.lm2:68880](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68880) · [mux.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-160) · [LMX adapter: image.lm2:68880](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68880) · [mux.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-157) · [LMX adapter: image.lm2:68880](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68880) · [mux.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-156) · [LMX adapter: image.lm2:68880](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68880)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_7d7fc335f32bad84"></a>
## `WebPMuxSetImage`

Sets the (non-animated) image in the mux object.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mux` | `@WebPMux` | (in/out) object in which the image is to be set |
| `bitstream` | `const: @WebPData` | (in) can be a raw VP8/VP8L bitstream or a single-image WebP file (non-animated) |
| `copy_data` | `int` | (in) value 1 indicates given data WILL be copied to the mux object and value 0 indicates data will NOT be copied. If the data is not copied, it must exist until a call to WebPMuxAssemble() is made. |

**LMX result type:** `WebPMuxError`.

```c
WEBP_EXTERN WebPMuxError WebPMuxSetImage ( WebPMux * mux , const WebPData * bitstream , int copy_data )
```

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

**Call shape [`WebPMuxSetImage`](../image.lm2#L68951):**

```lm2
image\libwebp\WebPMuxSetImage(input_mux input_bitstream input_copy_data)
```

<details>
<summary>Details from the library documentation</summary>

Sets the (non-animated) image in the mux object.

Note: Any existing images (including frames) will be removed. Parameters: mux - (in/out) object in which the image is to be set bitstream - (in) can be a raw VP8/VP8L bitstream or a single-image WebP file (non-animated) copy_data - (in) value 1 indicates given data WILL be copied to the mux object and value 0 indicates data will NOT be copied. If the data is not copied, it must exist until a call to WebPMuxAssemble() is made.

</details>

**C implementation:** [muxedit.c:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-244)

Source: [mux.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-219) · [LMX adapter: image.lm2:68935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68935) · [mux.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-233) · [LMX adapter: image.lm2:68935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68935) · [webpmux.c:934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibwebp%2Fexamples%2Fwebpmux.c&lang=en#line-934) · [mux.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-223) · [LMX adapter: image.lm2:68935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68935) · [mux.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-225) · [LMX adapter: image.lm2:68935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68935) · [mux.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-222) · [LMX adapter: image.lm2:68935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68935)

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

**Call shape [`WebPNewInternal`](../image.lm2#L68041):**

```lm2
image\libwebp\WebPNewInternal(input_arg1)
```

**C implementation:** [muxedit.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-37)

Source: [mux.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=en#line-108) · [LMX adapter: image.lm2:68036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68036) · [muxedit.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=en#line-37)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_3855bbfb12460cb1"></a>
## `WebPPictureARGBToYUVA`

Converts picture->argb data to the YUV420A format. The 'colorspace' parameter is deprecated and should be equal to WEBP_YUV420. Upon return, picture->use_argb is set to false. The presence of real non-opaque transparent values is detected, and 'colorspace' will be adjusted accordingly. Note that this method is lossy. Returns false in case of error.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `picture` | `@WebPPicture` | WebP image picture descriptor used by the encoder. † |
| `arg2` | `WebPEncCSP` | colorspace = WEBP_YUV420 |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureARGBToYUVA ( WebPPicture * picture , WebPEncCSP )
```

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPPictureARGBToYUVA`](../image.lm2#L69020):**

```lm2
image\libwebp\WebPPictureARGBToYUVA(input_picture input_arg2)
```

**C implementation:** [picture_csp_enc.c:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-657)

Source: [encode.h:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-490) · [LMX adapter: image.lm2:69009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69009) · [encode.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-496) · [LMX adapter: image.lm2:69009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69009) · [encode.h:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-497) · [LMX adapter: image.lm2:69009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69009)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_efc7ce8b34c5de44"></a>
## `WebPPictureARGBToYUVADithered`

Same as WebPPictureARGBToYUVA(), but the conversion is done using pseudo-random dithering with a strength 'dithering' between 0.0 (no dithering) and 1.0 (maximum dithering). This is useful for photographic picture.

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

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPPictureARGBToYUVADithered`](../image.lm2#L69036):**

```lm2
image\libwebp\WebPPictureARGBToYUVADithered(input_picture input_colorspace input_dithering)
```

**C implementation:** [picture_csp_enc.c:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-652)

Source: [encode.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-499) · [LMX adapter: image.lm2:69025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69025) · [encode.h:503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-503) · [LMX adapter: image.lm2:69025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69025)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_c6293a0054d472f3"></a>
## `WebPPictureAlloc`

------------------------------------------------------------------------------ WebPPicture utils

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `picture` | `@WebPPicture` | WebP image picture descriptor used by the encoder. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureAlloc ( WebPPicture * picture )
```

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPPictureAlloc`](../image.lm2#L70088):**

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

**C implementation:** [picture_enc.c:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-167)

Source: [encode.h:383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-383) · [LMX adapter: image.lm2:70082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70082) · [encode.h:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-390) · [LMX adapter: image.lm2:70082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70082)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_b0af5fbd0891501e"></a>
## `WebPPictureCopy`

Copy the pixels of *src into *dst, using WebPPictureAlloc. Upon return, *dst will fully own the copied pixels (this is not a view). The 'dst' picture need not be initialized as its content is overwritten. Returns false in case of memory allocation error.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const: @WebPPicture` | WebP image picture descriptor used by the encoder. † |
| `dst` | `@WebPPicture` | WebP image picture descriptor used by the encoder. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureCopy ( const WebPPicture * src , WebPPicture * dst )
```

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPPictureCopy`](../image.lm2#L69679):**

```lm2
image\libwebp\WebPPictureCopy(input_src input_dst)
```

**C implementation — source variants:** [picture_rescale_enc.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=en#line-63) · [picture_rescale_enc.c:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=en#line-284)

Source: [encode.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-399) · [LMX adapter: image.lm2:69669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69669) · [encode.h:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-403) · [LMX adapter: image.lm2:69669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69669)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_554798a652cb77cd"></a>
## `WebPPictureCrop`

self-crops a picture to the rectangle defined by top/left/width/height. Returns false in case of memory allocation error, or if the rectangle is outside of the source picture. The rectangle for the view is defined by the top-left corner pixel coordinates (left, top) as well as its width and height. This rectangle must be fully be comprised inside the 'src' source picture. If the source picture uses the YUV420 colorspace, the top and left coordinates will be snapped to even values.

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

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPPictureCrop`](../image.lm2#L69169):**

```lm2
image\libwebp\WebPPictureCrop(input_picture input_left input_top input_width input_height)
```

<details>
<summary>Details from the library documentation</summary>

------------------------------------------------------------------------------
Picture cropping

</details>

**C implementation — source variants:** [picture_rescale_enc.c:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=en#line-132) · [picture_rescale_enc.c:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=en#line-290)

Source: [picture_rescale_enc.c:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=en#line-129) · [encode.h:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-429) · [LMX adapter: image.lm2:69155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69155) · [encode.h:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-437) · [LMX adapter: image.lm2:69155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69155)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_2e616f07a958eee0"></a>
## `WebPPictureDistortion`

Compute PSNR, SSIM or LSIM distortion metric between two pictures. Results are in dB, stored in result[] in the B/G/R/A/All order. The distortion is always performed using ARGB samples. Hence if the input is YUV(A), the picture will be internally converted to ARGB (just for the measurement).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const: @WebPPicture` | WebP image picture descriptor used by the encoder. † |
| `ref` | `const: @WebPPicture` | WebP image picture descriptor used by the encoder. † |
| `metric_type` | `int` | 0 = PSNR, 1 = SSIM, 2 = LSIM |
| `result` | `@[]float` | Five output distortion values in decibels, ordered B, G, R, alpha and all channels. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureDistortion ( const WebPPicture * src , const WebPPicture * ref , int metric_type , float result [ 5 ] )
```

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPPictureDistortion`](../image.lm2#L69698):**

```lm2
image\libwebp\WebPPictureDistortion(input_src input_ref input_metric_type input_result)
```

<details>
<summary>Details from the library documentation</summary>

Compute PSNR, SSIM or LSIM distortion metric between two pictures. Results are in dB, stored in result[] in the B/G/R/A/All order. The distortion is always performed using ARGB samples. Hence if the input is YUV(A), the picture will be internally converted to ARGB (just for the measurement).

Warning: this function is rather CPU-intensive.

</details>

**C implementation — source variants:** [picture_psnr_enc.c:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_psnr_enc.c&lang=en#line-180) · [picture_psnr_enc.c:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_psnr_enc.c&lang=en#line-248)

Source: [encode.h:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-419) · [LMX adapter: image.lm2:69684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69684) · [encode.h:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-424) · [LMX adapter: image.lm2:69684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69684) · [encode.h:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-426) · [LMX adapter: image.lm2:69684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69684)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_d68dbbff80857238"></a>
## `WebPPictureFree`

Release the memory allocated by WebPPictureAlloc() or WebPPictureImport*(). Note that this function does _not_ free the memory used by the 'picture' object itself. Besides memory (which is reclaimed) all other fields of 'picture' are preserved.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `picture` | `@WebPPicture` | WebP image picture descriptor used by the encoder. † |

```c
WEBP_EXTERN void WebPPictureFree ( WebPPicture * picture )
```

**Native result:** `void`.

**Call shape [`WebPPictureFree`](../image.lm2#L70129):**

```lm2
image\libwebp\WebPPictureFree(input_picture)
```

**C implementation:** [picture_enc.c:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-180)

Source: [encode.h:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-392) · [LMX adapter: image.lm2:70115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70115) · [encode.h:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-397) · [LMX adapter: image.lm2:70115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70115)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_82525eb4e2140649"></a>
## `WebPPictureHasTransparency`

Scan the picture 'picture' for the presence of non fully opaque alpha values. Returns true in such case. Otherwise returns false (indicating that the alpha plane can be ignored altogether e.g.).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `picture` | `const: @WebPPicture` | WebP image picture descriptor used by the encoder. † |

**LMX result type:** `int`.

```c
WEBP_EXTERN int WebPPictureHasTransparency ( const WebPPicture * picture )
```

**Native result:** `int`.

**Call shape [`WebPPictureHasTransparency`](../image.lm2#L70199):**

```lm2
image\libwebp\WebPPictureHasTransparency(input_picture)
```

<details>
<summary>Details from the library documentation</summary>

Checking for the presence of non-opaque alpha.

</details>

**C implementation:** [picture_csp_enc.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-72)

Source: [picture_csp_enc.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-71) · [encode.h:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-528) · [LMX adapter: image.lm2:70192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70192) · [encode.h:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-531) · [LMX adapter: image.lm2:70192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70192)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_9b6600820a66fa70"></a>
## `WebPPictureImportBGR`

Variants of the above, but taking BGR(A|X) input.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `picture` | `@WebPPicture` | WebP image picture descriptor used by the encoder. † |
| `bgr` | `const: @uint8_t` | Input pixels packed in BGR channel order. † |
| `bgr_stride` | `int` | Byte distance between rows of the input BGR pixels. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureImportBGR ( WebPPicture * picture , const uint8_t * bgr , int bgr_stride )
```

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPPictureImportBGR`](../image.lm2#L69051):**

```lm2
image\libwebp\WebPPictureImportBGR(input_picture input_bgr input_bgr_stride)
```

<details>
<summary>Details from the library documentation</summary>

Public API

</details>

**C implementation:** [picture_csp_enc.c:804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-804)

Source: [picture_csp_enc.c:800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-800) · [encode.h:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-482) · [LMX adapter: image.lm2:69041](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69041) · [encode.h:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-483) · [LMX adapter: image.lm2:69041](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69041)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_3fabaaadcf2b9009"></a>
## `WebPPictureImportBGRA`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `picture` | `@WebPPicture` | WebP image picture descriptor used by the encoder. † |
| `bgra` | `const: @uint8_t` | Input pixels packed in BGRA channel order. † |
| `bgra_stride` | `int` | Byte distance between rows of the input BGRA pixels. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureImportBGRA ( WebPPicture * picture , const uint8_t * bgra , int bgra_stride )
```

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPPictureImportBGRA`](../image.lm2#L69064):**

```lm2
image\libwebp\WebPPictureImportBGRA(input_picture input_bgra input_bgra_stride)
```

**C implementation:** [picture_csp_enc.c:811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-811)

Source: [encode.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-485) · [LMX adapter: image.lm2:69055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69055)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_0b4ffb27024b6476"></a>
## `WebPPictureImportBGRX`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `picture` | `@WebPPicture` | WebP image picture descriptor used by the encoder. † |
| `bgrx` | `const: @uint8_t` | Input pixels packed in BGRX channel order, with the X component ignored. † |
| `bgrx_stride` | `int` | Byte distance between rows of the input BGRX pixels. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureImportBGRX ( WebPPicture * picture , const uint8_t * bgrx , int bgrx_stride )
```

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPPictureImportBGRX`](../image.lm2#L69077):**

```lm2
image\libwebp\WebPPictureImportBGRX(input_picture input_bgrx input_bgrx_stride)
```

**C implementation:** [picture_csp_enc.c:819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-819)

Source: [encode.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-487) · [LMX adapter: image.lm2:69068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69068)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_ef4ae24ae06a305d"></a>
## `WebPPictureImportRGB`

Colorspace conversion function to import RGB samples. Previous buffer will be free'd, if any. *rgb buffer should have a size of at least height * rgb_stride. Returns false in case of memory error.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `picture` | `@WebPPicture` | WebP image picture descriptor used by the encoder. † |
| `rgb` | `const: @uint8_t` | Input pixels packed in RGB channel order. † |
| `rgb_stride` | `int` | Byte distance between rows of the input RGB pixels. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureImportRGB ( WebPPicture * picture , const uint8_t * rgb , int rgb_stride )
```

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPPictureImportRGB`](../image.lm2#L69092):**

```lm2
image\libwebp\WebPPictureImportRGB(input_picture input_rgb input_rgb_stride)
```

**C implementation:** [picture_csp_enc.c:828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-828)

Source: [encode.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-467) · [LMX adapter: image.lm2:69081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69081) · [encode.h:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-471) · [LMX adapter: image.lm2:69081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69081)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_46fff7a4c70ddf21"></a>
## `WebPPictureImportRGBA`

Same, but for RGBA buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `picture` | `@WebPPicture` | WebP image picture descriptor used by the encoder. † |
| `rgba` | `const: @uint8_t` | Input pixels packed in RGBA channel order. † |
| `rgba_stride` | `int` | Byte distance between rows of the input RGBA pixels. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureImportRGBA ( WebPPicture * picture , const uint8_t * rgba , int rgba_stride )
```

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPPictureImportRGBA`](../image.lm2#L69106):**

```lm2
image\libwebp\WebPPictureImportRGBA(input_picture input_rgba input_rgba_stride)
```

**C implementation:** [picture_csp_enc.c:835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-835)

Source: [encode.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-473) · [LMX adapter: image.lm2:69096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69096) · [encode.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-474) · [LMX adapter: image.lm2:69096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69096)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_a920d631d26adc6b"></a>
## `WebPPictureImportRGBX`

Same, but for RGBA buffer. Imports the RGB direct from the 32-bit format input buffer ignoring the alpha channel. Avoids needing to copy the data to a temporary 24-bit RGB buffer to import the RGB only.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `picture` | `@WebPPicture` | WebP image picture descriptor used by the encoder. † |
| `rgbx` | `const: @uint8_t` | Input pixels packed in RGBX channel order, with the X component ignored. † |
| `rgbx_stride` | `int` | Byte distance between rows of the input RGBX pixels. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureImportRGBX ( WebPPicture * picture , const uint8_t * rgbx , int rgbx_stride )
```

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPPictureImportRGBX`](../image.lm2#L69121):**

```lm2
image\libwebp\WebPPictureImportRGBX(input_picture input_rgbx input_rgbx_stride)
```

**C implementation:** [picture_csp_enc.c:842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-842)

Source: [encode.h:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-476) · [LMX adapter: image.lm2:69110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69110) · [encode.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-479) · [LMX adapter: image.lm2:69110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69110)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_363ed8a9161e8e96"></a>
## `WebPPictureInit`

Should always be called, to initialize the structure. Returns false in case of version mismatch. WebPPictureInit() must have succeeded before using the 'picture' object. Note that, by default, use_argb is false and colorspace is WEBP_YUV420.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `picture` | `@WebPPicture` | WebP image picture descriptor used by the encoder. † |

**LMX result type:** `WEBP_NODISCARD_WEBP_INLINE_int`.

```c
WEBP_NODISCARD static WEBP_INLINE int WebPPictureInit ( WebPPicture * picture )
```

**Native result:** `WEBP_NODISCARD WEBP_INLINE int`.

**Call shape [`WebPPictureInit`](../image.lm2#L70078):**

```lm2
image\libwebp\WebPPictureInit(input_picture)
```

**Implementation in header:** [encode.h:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-379) · [LMX adapter: image.lm2:70070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70070)

Source: [encode.h:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-375) · [LMX adapter: image.lm2:70070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70070) · [encode.h:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-379) · [LMX adapter: image.lm2:70070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70070)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_e5338d740ac471af"></a>
## `WebPPictureInitInternal`

Internal, version-checked, entry point

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@WebPPicture` | WebP image picture descriptor used by the encoder. † |
| `arg2` | `int` | Caller ABI version checked against the linked WebP library. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureInitInternal ( WebPPicture * , int )
```

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPPictureInitInternal`](../image.lm2#L69134):**

```lm2
image\libwebp\WebPPictureInitInternal(input_arg1 input_arg2)
```

**C implementation:** [picture_enc.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-37)

Source: [encode.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-372) · [LMX adapter: image.lm2:69126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69126) · [encode.h:373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-373) · [LMX adapter: image.lm2:69126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69126) · [picture_enc.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=en#line-37)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_b0d4e07f72c1625e"></a>
## `WebPPictureIsView`

Returns true if the 'picture' is actually a view and therefore does not own the memory for pixels.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `picture` | `const: @WebPPicture` | WebP image picture descriptor used by the encoder. † |

**LMX result type:** `int`.

```c
WEBP_EXTERN int WebPPictureIsView ( const WebPPicture * picture )
```

**Native result:** `int`.

**Call shape [`WebPPictureIsView`](../image.lm2#L70205):**

```lm2
image\libwebp\WebPPictureIsView(input_picture)
```

**C implementation:** [picture_rescale_enc.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=en#line-90)

Source: [encode.h:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-455) · [LMX adapter: image.lm2:70192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70192) · [encode.h:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-457) · [LMX adapter: image.lm2:70192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70192)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_26c23d0e50a69b94"></a>
## `WebPPictureRescale`

Rescale a picture to new dimension width x height. If either 'width' or 'height' (but not both) is 0 the corresponding dimension will be calculated preserving the aspect ratio. No gamma correction is applied. Returns false in case of error (invalid parameter or insufficient memory).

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

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPPictureRescale`](../image.lm2#L69150):**

```lm2
image\libwebp\WebPPictureRescale(input_picture input_width input_height)
```

**C implementation — source variants:** [picture_rescale_enc.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=en#line-209) · [picture_rescale_enc.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=en#line-300)

Source: [encode.h:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-459) · [LMX adapter: image.lm2:69139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69139) · [encode.h:464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-464) · [LMX adapter: image.lm2:69139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69139)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_fadabf15267dc761"></a>
## `WebPPictureSharpARGBToYUVA`

Performs 'sharp' RGBA->YUVA420 downsampling and colorspace conversion Downsampling is handled with extra care in case of color clipping. This method is roughly 2x slower than WebPPictureARGBToYUVA() but produces better and sharper YUV representation. Returns false in case of error.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `picture` | `@WebPPicture` | WebP image picture descriptor used by the encoder. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureSharpARGBToYUVA ( WebPPicture * picture )
```

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPPictureSharpARGBToYUVA`](../image.lm2#L70096):**

```lm2
image\libwebp\WebPPictureSharpARGBToYUVA(input_picture)
```

**C implementation:** [picture_csp_enc.c:661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-661)

Source: [encode.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-506) · [LMX adapter: image.lm2:70082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70082) · [encode.h:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-511) · [LMX adapter: image.lm2:70082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70082)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_6dde8040c7426fc4"></a>
## `WebPPictureSmartARGBToYUVA`

kept for backward compatibility:

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `picture` | `@WebPPicture` | WebP image picture descriptor used by the encoder. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureSmartARGBToYUVA ( WebPPicture * picture )
```

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPPictureSmartARGBToYUVA`](../image.lm2#L70102):**

```lm2
image\libwebp\WebPPictureSmartARGBToYUVA(input_picture)
```

<details>
<summary>Details from the library documentation</summary>

for backward compatibility

</details>

**C implementation:** [picture_csp_enc.c:665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-665)

Source: [picture_csp_enc.c:664](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-664) · [encode.h:512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-512) · [LMX adapter: image.lm2:70082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70082) · [encode.h:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-513) · [LMX adapter: image.lm2:70082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70082)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_21241bef99fb79c2"></a>
## `WebPPictureView`

Extracts a view from 'src' picture into 'dst'. The rectangle for the view is defined by the top-left corner pixel coordinates (left, top) as well as its width and height. This rectangle must be fully be comprised inside the 'src' source picture.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const: @WebPPicture` | WebP image picture descriptor used by the encoder. † |
| `left` | `int` | Left coordinate in source-image pixels of the requested rectangle. † |
| `top` | `int` | Top coordinate in source-image pixels of the requested rectangle. † |
| `width` | `int` | Width of the WebP image. † |
| `height` | `int` | Height of the WebP image. † |
| `dst` | `@WebPPicture` | WebP image picture descriptor used by the encoder. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureView ( const WebPPicture * src , int left , int top , int width , int height , WebPPicture * dst )
```

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPPictureView`](../image.lm2#L69664):**

```lm2
image\libwebp\WebPPictureView(input_src input_left input_top input_width input_height input_dst)
```

<details>
<summary>Details from the library documentation</summary>

Extracts a view from 'src' picture into 'dst'. The rectangle for the view is defined by the top-left corner pixel coordinates (left, top) as well as its width and height. This rectangle must be fully be comprised inside the 'src' source picture.

If the source picture uses the YUV420 colorspace, the top and left coordinates will be snapped to even values. Picture 'src' must out-live 'dst' picture. Self-extraction of view is allowed ('src' equal to 'dst') as a mean of fast-cropping (but note that doing so, the original dimension will be lost).

Picture 'dst' need not be initialized with WebPPictureInit() if it is different from 'src', since its content will be overwritten. Returns false in case of invalid parameters.

</details>

**C implementation:** [picture_rescale_enc.c:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=en#line-98)

Source: [encode.h:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-440) · [LMX adapter: image.lm2:69648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69648) · [encode.h:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-451) · [LMX adapter: image.lm2:69648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69648)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_d49fe368a3e3a503"></a>
## `WebPPictureYUVAToARGB`

Converts picture->yuv to picture->argb and sets picture->use_argb to true. The input format must be YUV_420 or YUV_420A. The conversion from YUV420 to ARGB incurs a small loss too. Note that the use of this colorspace is discouraged if one has access to the raw ARGB samples, since using YUV420 is comparatively lossy. Returns false in case of error.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `picture` | `@WebPPicture` | WebP image picture descriptor used by the encoder. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPPictureYUVAToARGB ( WebPPicture * picture )
```

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPPictureYUVAToARGB`](../image.lm2#L70111):**

```lm2
image\libwebp\WebPPictureYUVAToARGB(input_picture)
```

<details>
<summary>Details from the library documentation</summary>

------------------------------------------------------------------------------
call for YUVA -> ARGB conversion

</details>

**C implementation:** [picture_csp_enc.c:672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-672)

Source: [picture_csp_enc.c:669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=en#line-669) · [encode.h:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-515) · [LMX adapter: image.lm2:70082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70082) · [encode.h:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-521) · [LMX adapter: image.lm2:70082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70082)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_efc409fc96fe2be2"></a>
## `WebPPlaneDistortion`

Compute the single distortion for packed planes of samples. 'src' will be compared to 'ref', and the raw distortion stored into '*distortion'. The refined metric (log(MSE), log(1 - ssim),...' will be stored in '*result'. 'x_step' is the horizontal stride (in bytes) between samples. 'src/ref_stride' is the byte distance between rows. Returns false in case of error (bad parameter, memory allocation error, ...).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const: @uint8_t` | Source image-plane samples to compare with the reference. † |
| `src_stride` | `size_t` | Byte distance between rows of the corresponding source or reference plane. † |
| `ref` | `const: @uint8_t` | Reference image-plane samples used by the distortion calculation. † |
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

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPPlaneDistortion`](../image.lm2#L68227):**

```lm2
image\libwebp\WebPPlaneDistortion(input_src input_src_stride input_ref input_ref_stride input_width input_height input_x_step input_type input_distortion input_result)
```

**C implementation — source variants:** [picture_psnr_enc.c:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_psnr_enc.c&lang=en#line-133) · [picture_psnr_enc.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_psnr_enc.c&lang=en#line-230)

Source: [encode.h:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-406) · [LMX adapter: image.lm2:68202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68202) · [encode.h:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-413) · [LMX adapter: image.lm2:68202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68202) · [encode.h:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-416) · [LMX adapter: image.lm2:68202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68202)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_c415a924a107d3a6"></a>
## `WebPValidateConfig`

Returns true if 'config' is non-NULL and all configuration parameters are within their valid ranges.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `const: @WebPConfig` | WebP encoding options and quality settings. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPValidateConfig ( const WebPConfig * config )
```

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPValidateConfig`](../image.lm2#L70164):**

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

**C implementation:** [config_enc.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fconfig_enc.c&lang=en#line-100)

Source: [encode.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-201) · [LMX adapter: image.lm2:70158](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70158) · [encode.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=en#line-203) · [LMX adapter: image.lm2:70158](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70158)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)


<a id="method-capi_08225e06c96dde3f"></a>
## `WebPValidateDecoderConfig`

Returns true if 'config' is non-NULL and all configuration parameters are within their valid ranges.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `const: @WebPDecoderConfig` | WebP decoder configuration and output description. † |

**LMX result type:** `WEBP_NODISCARD_int`.

```c
WEBP_NODISCARD WEBP_EXTERN int WebPValidateDecoderConfig ( const WebPDecoderConfig * config )
```

**Native result:** `WEBP_NODISCARD int`.

**Call shape [`WebPValidateDecoderConfig`](../image.lm2#L70187):**

```lm2
image\libwebp\WebPValidateDecoderConfig(input_config)
```

**C implementation:** [webp_dec.c:759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=en#line-759)

Source: [decode.h:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-486) · [LMX adapter: image.lm2:70181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70181) · [decode.h:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=en#line-488) · [LMX adapter: image.lm2:70181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70181)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)
